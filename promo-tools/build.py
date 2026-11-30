#!/usr/bin/env python3
"""Spec-driven HyperFrames promo builder.

usage: python3 promo-tools/build.py promo-tools/specs/<name>.json [--render]

For every scene it: speaks the voice-over (Kokoro TTS via `hyperframes tts`), builds one VO track,
transcribes it for word timings, synthesises a ducked instrumental bed, writes word-synced captions
(+ .srt), and generates the HyperFrames project.  Footage is picked up automatically from
<project>/assets/footage/sNN[a|b].mp4 -- missing slots are drawn as clearly labelled placeholders
and listed in FOOTAGE_NEEDED.md.  Re-run after dropping clips in.
"""
import json, os, re, subprocess, sys, shutil, difflib, wave, math
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 48000
REUSE = '--reuse' in sys.argv
PRON = [(r'\bSAP\b', 'S A P'), (r'\bIMDA\b', 'I M D A'), (r'\bERP\b', 'E R P'), (r'\bHR\b', 'H R'),
        (r'\bAI\b', 'A I'), (r'\bIT\b', 'I T'), (r'\bRICOH\b', 'Ricoh'), (r'\bSMILE\b', 'Smile'),
        (r'McLink', 'Mac Link'), (r'FollowMe', 'Follow Me'), (r'\bCVs\b', 'C Vs'), (r'\bSMEs?\b', 'S M Es'),
        (r'Php 4,000', 'four thousand pesos'), (r'mpssolutions\.com\.sg', 'm p s solutions dot com dot s g')]


def run(cmd, **kw):
    return subprocess.run(cmd, shell=isinstance(cmd, str), check=True, capture_output=True, text=True, **kw)


def spoken(t):
    for a, b in PRON:
        t = re.sub(a, b, t)
    return t


def read_wav(p):
    w = wave.open(p)
    n = w.getnframes(); ch = w.getnchannels(); sr = w.getframerate()
    x = np.frombuffer(w.readframes(n), dtype='<i2').astype(np.float32) / 32768
    if ch > 1: x = x.reshape(-1, ch).mean(1)
    if sr != SR:
        t = np.arange(int(len(x) * SR / sr)) / SR
        x = np.interp(t, np.arange(len(x)) / sr, x)
    return x


def write_wav(p, x, sr=SR):
    w = wave.open(p, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes()); w.close()


def norm_tok(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())


def build(specpath, do_render=False):
    spec = json.load(open(specpath))
    P = os.path.join(ROOT, spec['dir'])
    A = os.path.join(P, 'assets'); V = os.path.join(A, 'vo'); os.makedirs(V, exist_ok=True)
    os.makedirs(os.path.join(A, 'footage'), exist_ok=True); os.makedirs(os.path.join(P, 'renders'), exist_ok=True)
    src = os.path.join(ROOT, 'smile-recruiter-9x16')
    for f in ('vendor', 'package.json', 'hyperframes.json', 'AGENTS.md', 'CLAUDE.md'):
        d = os.path.join(P, f)
        if not os.path.exists(d):
            (shutil.copytree if os.path.isdir(os.path.join(src, f)) else shutil.copy)(os.path.join(src, f), d)
    json.dump({'id': spec['id'], 'name': spec['id'], 'createdAt': '2026-11-30T00:00:00.000Z'}, open(os.path.join(P, 'meta.json'), 'w'))
    for k, v in spec.get('copy_assets', {}).items():
        shutil.copy(os.path.join(ROOT, v), os.path.join(A, k))
    DUR = spec['duration']
    scenes = spec['scenes']

    # ---- 1. voice-over per scene
    vo_off = spec.get('vo_offset', 0.35)
    clips = []
    for i, sc in enumerate(scenes):
        wavp = os.path.join(V, 's%02d.wav' % (i + 1))
        win = (sc['t1'] - sc['t0']) - vo_off + 0.2
        sp = spec.get('speed', 1.0)
        txt = spoken(sc.get('tts', sc['vo']))
        for attempt in range(3):
            if REUSE and os.path.exists(wavp):
                d = len(read_wav(wavp)) / SR; break
            run(['npx', 'hyperframes', 'tts', txt, '-v', spec['voice'], '-s', '%.3f' % sp, '-o', wavp])
            d = len(read_wav(wavp)) / SR
            if d <= win or sp >= 1.28: break
            sp = min(1.3, sp * d / win * 1.02)
        sc['_vo_dur'] = d
        print('scene', i + 1, 'vo %.2fs window %.2fs speed %.2f' % (d, win, sp), flush=True)
        clips.append(wavp)

    # ---- 2. one VO track, level-matched
    vo = np.zeros(int(DUR * SR) + SR)
    for i, sc in enumerate(scenes):
        x = read_wav(clips[i])
        act = np.abs(x) > 0.02
        rms = math.sqrt(np.mean(x[act] ** 2)) if act.any() else 0.1
        x = x * (0.105 / rms)
        s0 = int((sc['t0'] + vo_off) * SR)
        vo[s0:s0 + len(x)] += x[:len(vo) - s0]
        sc['_vo_start'] = sc['t0'] + vo_off
    vo = np.clip(vo, -0.95, 0.95)
    write_wav(os.path.join(V, 'vo.wav'), vo)
    run('ffmpeg -v error -y -i %s -c:a libmp3lame -b:a 192k %s' % (os.path.join(V, 'vo.wav'), os.path.join(V, 'vo.mp3')))

    # ---- 3. word timings (ASR anchors + script words)
    tmp = os.path.join(V, 'vo16.wav')
    run('ffmpeg -v error -y -i %s -ar 16000 -ac 1 %s' % (os.path.join(V, 'vo.wav'), tmp))
    out = subprocess.run(['npx', 'hyperframes', 'transcribe', tmp, '--json'], capture_output=True, text=True)
    asr = []
    for line in (out.stdout + out.stderr).splitlines():
        if line.startswith('{"type":"words"'):
            asr += json.loads(line)['words']
    os.remove(tmp)
    for f in ('transcript.json',):
        for d_ in (V, os.getcwd()):
            if os.path.exists(os.path.join(d_, f)): os.remove(os.path.join(d_, f))
    print('asr words', len(asr), flush=True)
    words = []  # [text,start,end,scene]
    for i, sc in enumerate(scenes):
        toks = sc['vo'].split()
        lo, hi = sc['_vo_start'] - 0.5, sc['_vo_start'] + sc['_vo_dur'] + 0.3
        aw = [w for w in asr if lo <= (w['start'] + w['end']) / 2 <= hi]
        for w in aw:
            w['start'] = max(w['start'], sc['_vo_start']); w['end'] = min(max(w['end'], w['start'] + 0.08), sc['_vo_start'] + sc['_vo_dur'] + 0.05)
        a_n = [norm_tok(w['text']) for w in aw]
        s_n = [norm_tok(t) for t in toks]
        sm = difflib.SequenceMatcher(None, s_n, a_n, autojunk=False)
        st = [None] * len(toks); en = [None] * len(toks)
        for blk in sm.get_matching_blocks():
            for k in range(blk.size):
                st[blk.a + k] = aw[blk.b + k]['start']; en[blk.a + k] = aw[blk.b + k]['end']
        t_a, t_b = sc['_vo_start'], sc['_vo_start'] + sc['_vo_dur']
        if aw: t_a, t_b = aw[0]['start'], aw[-1]['end']
        # interpolate unmatched words by character weight between anchors
        idx = [k for k in range(len(toks)) if st[k] is not None]
        bounds = [(-1, t_a)] + [(k, en[k]) for k in idx] + [(len(toks), t_b)]
        # fill gaps
        k = 0
        pts = [(-1, t_a, t_a)] + [(k, st[k], en[k]) for k in idx] + [(len(toks), t_b, t_b)]
        for (ka, sa, ea), (kb, sb, eb) in zip(pts[:-1], pts[1:]):
            gap = list(range(ka + 1, kb))
            if not gap: continue
            wts = [len(toks[g]) + 2 for g in gap]; tot = sum(wts); cur = ea if ka >= 0 else sa
            span = max(0.05, sb - cur)
            for g, wt in zip(gap, wts):
                st[g] = cur; cur += span * wt / tot; en[g] = cur
        for k, t in enumerate(toks):
            words.append([t, st[k], max(en[k], st[k] + 0.08), i])

    # ---- 4. caption chunks
    cap = spec['captions']; chunks = []
    for i, sc in enumerate(scenes):
        ws = [w for w in words if w[3] == i]
        cur = []
        def flush():
            if cur:
                chunks.append([cur[0][1] - 0.04, cur[-1][2] + 0.12, ' '.join(w[0] for w in cur), i])
        for j, w in enumerate(ws):
            cur.append(w)
            end_p = re.search(r'[.,;:?!]$', w[0]) is not None
            dur = cur[-1][2] - cur[0][1]
            if len(cur) >= cap['max_words'] or (end_p and len(cur) >= cap['min_words']) or dur > cap.get('max_dur', 2.9):
                if j + 1 < len(ws) and len(ws) - j - 1 == 1 and len(cur) < cap['max_words']:
                    continue  # avoid one-word orphan
                flush(); cur.clear()
        flush(); cur.clear()
    for k in range(len(chunks) - 1):  # no overlaps, small gap
        if chunks[k][1] > chunks[k + 1][0] - 0.02: chunks[k][1] = max(chunks[k][0] + 0.3, chunks[k + 1][0] - 0.02)
    def ts(t):
        h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
        return ('%02d:%02d:%06.3f' % (h, m, s)).replace('.', ',')
    with open(os.path.join(P, 'renders', spec['name'] + '.srt'), 'w') as f:
        for n, c in enumerate(chunks, 1):
            f.write('%d\n%s --> %s\n%s\n\n' % (n, ts(c[0]), ts(c[1]), c[2]))

    # ---- 5. music bed (ducked under VO)
    m = spec['music']; n = int(DUR * SR); t = np.arange(n) / SR
    env_v = np.zeros(n)
    for c in clips:
        pass
    env_v = (np.abs(vo[:n]) > 0.01).astype(np.float32)
    k_ = int(0.25 * SR); env_v = np.convolve(env_v, np.ones(k_) / k_, 'same'); env_v = np.clip(env_v * 3, 0, 1)
    k_ = int(0.5 * SR); env_v = np.convolve(env_v, np.ones(k_) / k_, 'same')
    bed = np.zeros(n); beat = 60 / m['bpm']; bar = beat * 4
    root = m['root']; prog = m['prog']; ch_i = [0, 4, 7, 11]
    for b in range(int(DUR / bar) + 2):
        r = root * 2 ** (prog[b % len(prog)] / 12)
        s0 = int(b * bar * SR); L = int((bar + 1.2) * SR)
        if s0 >= n: break
        tt = np.arange(min(L, n - s0)) / SR
        env = np.minimum(tt / 0.9, 1) * np.exp(-np.maximum(tt - bar, 0) / 0.5)
        pad = sum(np.sin(2 * np.pi * r * 2 ** (c / 12) * tt) + 0.3 * np.sin(2 * np.pi * r * 2 ** (c / 12) * 2 * tt) for c in ch_i)
        pad += 0.7 * np.sin(2 * np.pi * (r / 2) * tt)
        bed[s0:s0 + len(tt)] += pad * env * 0.05
        for q, c in enumerate([0, 7, 12, 7, 4, 11, 12, 7]):
            p0 = int((b * bar + q * beat / 2) * SR)
            if p0 >= n: break
            pt = np.arange(min(int(0.9 * SR), n - p0)) / SR
            bed[p0:p0 + len(pt)] += np.sin(2 * np.pi * r * 2 ** ((c + 12) / 12) * pt) * np.exp(-pt * 5) * 0.035 * (0.6 + 0.4 * ((q % 2) == 0))
    d_ = int(0.23 * SR); bed += 0.35 * np.concatenate([np.zeros(d_), bed[:-d_]]) + 0.2 * np.concatenate([np.zeros(2 * d_), bed[:-2 * d_]])
    gain = 1 - m.get('duck', 0.6) * env_v
    bed = bed * gain
    fade = np.minimum(t / 1.5, 1) * np.clip((DUR - t) / 2.0, 0, 1)
    bed = bed * fade
    bed = bed / (math.sqrt(np.mean(bed ** 2)) + 1e-9) * m.get('rms', 0.032)
    write_wav(os.path.join(A, 'music.wav'), bed)
    run('ffmpeg -v error -y -i %s -c:a libmp3lame -b:a 192k %s' % (os.path.join(A, 'music.wav'), os.path.join(A, 'music.mp3')))
    os.remove(os.path.join(A, 'music.wav'))

    # ---- 6. segments / footage detection
    segs = []; needed = []
    for i, sc in enumerate(scenes):
        if sc.get('end'): continue
        sl = sc.get('segs') or [{'kind': 'plate', 'desc': sc.get('desc', '')}]
        total = sc['t1'] - sc['t0']
        fixed = sum(s.get('dur', 0) for s in sl); free = [s for s in sl if 'dur' not in s]
        for s in sl:
            if 'dur' not in s: s['dur'] = (total - fixed) / max(1, len(free))
        cur = sc['t0']
        for j, s in enumerate(sl):
            e = dict(s); e['t0'] = cur; e['t1'] = cur + s['dur'] if (j < len(sl) - 1) else sc['t1']; cur = e['t1']
            e['scene'] = i + 1; e['id'] = 'g%d_%d' % (i + 1, j)
            fn = 's%02d%s.mp4' % (i + 1, 'abc'[j] if len(sl) > 1 else '')
            fpath = os.path.join(A, 'footage', fn)
            if os.path.exists(fpath):
                e['kind'] = 'footage'; e['src'] = 'assets/footage/' + fn
            else:
                if e['kind'] == 'plate': needed.append('| %s | %s | %s |' % (fn, sc['t0'] if len(sl) == 1 else '%.0f-%.0fs' % (e['t0'], e['t1']), e.get('desc', '')))
                elif e['kind'] == 'still': needed.append('| %s | %.0f-%.0fs | (using still %s; replace with footage: %s) |' % (fn, e['t0'], e['t1'], e['src'], e.get('desc', '')))
                if e['kind'] == 'still': shutil.copy(os.path.join(ROOT, e['src']), os.path.join(A, os.path.basename(e['src']))); e['src'] = 'assets/' + os.path.basename(e['src'])
            if e['kind'] == 'plate': e.setdefault('hue', sc.get('hue', 215))
            segs.append(e)
    with open(os.path.join(P, 'FOOTAGE_NEEDED.md'), 'w') as f:
        f.write('# %s - footage still needed\n\nDrop MP4 clips (vertical or any crop, any length >= the slot) into `assets/footage/` using the file names below,\nthen re-run `python3 promo-tools/build.py promo-tools/specs/%s --render`. Until then the slot is a labelled placeholder.\n\n| file | scene time | shot |\n|---|---|---|\n%s\n'
                % (spec['name'], os.path.basename(specpath), '\n'.join(needed) or '| (all slots filled) | | |'))

    # ---- 7. html
    data = {'style': spec['style'], 'dur': DUR, 'segs': segs, 'scenes': [{k: v for k, v in sc.items() if not k.startswith('_') and k not in ('vo', 'tts')} for sc in scenes],
            'chunks': chunks, 'logo': spec.get('logo'), 'end': spec.get('end'), 'accent': spec.get('accent', '#35d6ff'),
            'showTag': spec.get('placeholder_tag', True), 'note': spec.get('note')}
    els = []
    for k, e in enumerate(segs):
        st = e['t0'] - (0.2 if k else 0); du = e['t1'] - e['t0'] + (0.2 if k else 0) + (0.2 if k < len(segs) - 1 else 0)
        if e['kind'] == 'footage':
            els.append('<video id="%s" class="clip seg" src="%s" muted playsinline data-start="%.2f" data-duration="%.2f" data-track-index="%d"></video>' % (e['id'], e['src'], st, du, k % 2))
        else:
            els.append('<div id="%s" class="clip seg" data-start="%.2f" data-duration="%.2f" data-track-index="%d"></div>' % (e['id'], st, du, k % 2))
    tpl = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'template.html')).read()
    html = (tpl.replace('__TITLE__', spec['name']).replace('__ID__', spec['id']).replace('__DUR__', '%.2f' % DUR)
            .replace('__SEGS__', '\n  '.join(els)).replace('__DATA__', json.dumps(data)))
    open(os.path.join(P, 'index.html'), 'w').write(html)
    for fn_ in ('vo', 'music'):
        pass
    print('built', P, flush=True)
    if do_render:
        out = os.path.join('renders', spec['name'] + '.mp4')
        subprocess.run(['npx', 'hyperframes', 'render', '--fps', '30', '--quality', 'high', '--output', out], cwd=P, check=True)
        run('ffmpeg -v error -y -i %s -vf scale=720:-2 -c:v libx264 -crf 24 -c:a aac -b:a 128k %s' % (os.path.join(P, out), os.path.join(P, out.replace('.mp4', '_share.mp4'))))


if __name__ == '__main__':
    build(sys.argv[1], '--render' in sys.argv)
