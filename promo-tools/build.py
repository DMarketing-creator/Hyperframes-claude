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


def tighten(x, max_gap=0.2, thresh=0.012):
    """shorten silent gaps longer than ~0.28 s down to max_gap (crisper delivery, no pitch change)"""
    hop = int(0.01 * SR); n = len(x) // hop
    if n < 4: return x
    rms = np.sqrt(np.mean(x[:n * hop].reshape(n, hop) ** 2, axis=1)); sil = rms < thresh
    out = []; i = 0; keep = int(max_gap * 100)
    while i < n:
        if sil[i]:
            j = i
            while j < n and sil[j]: j += 1
            run = j - i
            if run > 28 and i > 0 and j < n:   # interior gap only
                out.append(x[i * hop:(i + keep) * hop])
            else: out.append(x[i * hop:j * hop])
            i = j
        else:
            j = i
            while j < n and not sil[j]: j += 1
            out.append(x[i * hop:j * hop]); i = j
    out.append(x[n * hop:])
    return np.concatenate(out)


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
    if spec.get('reuse_vo_from'):
        for f_ in os.listdir(os.path.join(ROOT, spec['reuse_vo_from'], 'assets', 'vo')):
            if re.match(r's\d\d\.wav$', f_) and not os.path.exists(os.path.join(V, f_)): shutil.copy(os.path.join(ROOT, spec['reuse_vo_from'], 'assets', 'vo', f_), os.path.join(V, f_))
    scenes = spec['scenes']

    # ---- 1. voice-over per scene
    vo_off = spec.get('vo_offset', 0.35)
    clips = []
    for i, sc in enumerate(scenes):
        wavp = os.path.join(V, 's%02d.wav' % (i + 1))
        win = 1e9 if spec.get('auto_time') else (sc['t1'] - sc['t0']) - vo_off + 0.2
        sp = spec.get('speed', 1.0)
        txt = spoken(sc.get('tts', sc['vo']))
        for attempt in range(3):
            if (REUSE or spec.get('reuse_vo_from')) and os.path.exists(wavp):
                d = len(read_wav(wavp)) / SR; break
            run(['npx', 'hyperframes', 'tts', txt, '-v', spec['voice'], '-s', '%.3f' % sp, '-o', wavp])
            d = len(read_wav(wavp)) / SR
            if d <= win or sp >= 1.28: break
            sp = min(1.3, sp * d / win * 1.02)
        if spec.get('auto_time'):
            xt = tighten(read_wav(wavp)); write_wav(wavp, xt); d = len(xt) / SR
        sc['_vo_dur'] = d
        print('scene', i + 1, 'vo %.2fs window %.2fs speed %.2f' % (d, win, sp), flush=True)
        clips.append(wavp)

    if spec.get('auto_time'):   # scene lengths follow the narration: no overlaps, no dead air
        at = spec['auto_time']; cur = 0.0
        for sc in scenes:
            need = vo_off + sc['_vo_dur'] + at.get('tail', 0.6)
            dur = max(at.get('min', 4.0), need)
            if sc.get('end'): dur = max(at.get('end_hold', 7.0), need + 1.5)
            sc['t0'] = round(cur, 2); sc['t1'] = round(cur + dur, 2); cur += dur
        DUR = round(cur, 2); spec['duration'] = DUR
        print('auto_time total %.1fs' % DUR, [(s_['t0'], s_['t1']) for s_ in scenes], flush=True)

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

    # ---- 3. word timings: speech spans from the audio itself, script words laid across them
    def speech_spans(x):
        hop = int(0.01 * SR); nfr = len(x) // hop
        rms = np.sqrt(np.mean(x[:nfr * hop].reshape(nfr, hop) ** 2, axis=1))
        on = rms > 0.04 * rms.max()
        spans = []; s = None
        for i, v in enumerate(on):
            if v and s is None: s = i
            if not v and s is not None:
                spans.append([s * 0.01, i * 0.01]); s = None
        if s is not None: spans.append([s * 0.01, nfr * 0.01])
        merged = []
        for sp in spans:
            if merged and sp[0] - merged[-1][1] < 0.16: merged[-1][1] = sp[1]
            else: merged.append(sp)
        return [m for m in merged if m[1] - m[0] > 0.05]
    words = []  # [text,start,end,scene]
    for i, sc in enumerate(scenes):
        toks = sc['vo'].split(); x = read_wav(clips[i]); spans = speech_spans(x)
        v0 = sc['_vo_start']
        durs = [e - s for s, e in spans]; T = sum(durs)
        cum = np.concatenate([[0], np.cumsum(durs)])
        wts = np.array([len(t_) + 2 for t_ in toks], dtype=float)
        E = np.concatenate([[0], np.cumsum(wts)]) / wts.sum() * T          # edge positions in speech time
        gaps = [cum[j] for j in range(1, len(spans))]                        # pause positions in speech time
        anchors = {0: 0.0, len(toks): T}; last = 0
        for gp in gaps:
            best, bc = None, 1e9
            for m in range(last + 1, len(toks)):
                pen = 0 if re.search(r'[.,;:?!]$', toks[m - 1]) else 0.35 * T / len(toks) * 3
                c = abs(E[m] - gp) + pen
                if c < bc: best, bc = m, c
            if best is not None and best not in anchors and abs(E[best] - gp) < T * 0.25: anchors[best] = gp; last = best
        ks = sorted(anchors); E2 = E.copy()
        for a_, b_ in zip(ks[:-1], ks[1:]):
            for m in range(a_, b_ + 1):
                E2[m] = anchors[a_] + (E[m] - E[a_]) / max(1e-9, (E[b_] - E[a_])) * (anchors[b_] - anchors[a_])
        def real(tau, side):
            for j in range(len(spans)):
                lo_, hi_ = cum[j], cum[j + 1]
                if (side == 'start' and lo_ - 1e-9 <= tau < hi_ - 1e-9) or (side == 'end' and lo_ + 1e-9 < tau <= hi_ + 1e-9):
                    return spans[j][0] + (tau - lo_)
            return spans[-1][1] if side == 'end' else spans[0][0]
        for k, t_ in enumerate(toks):
            words.append([t_, v0 + real(E2[k], 'start'), v0 + real(E2[k + 1], 'end'), i])
    for w in words:
        w[2] = max(w[2], w[1] + 0.08)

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
            nchar = len(' '.join(x_[0] for x_ in cur))
            nxt = len(ws[j + 1][0]) + 1 if j + 1 < len(ws) else 0
            if len(cur) >= cap['max_words'] or (end_p and len(cur) >= cap['min_words']) or dur > cap.get('max_dur', 2.9) or nchar + nxt > cap.get('max_chars', 34):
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
    def movavg(x, k):
        c = np.cumsum(np.concatenate([np.zeros(k // 2 + 1), x, np.zeros(k - k // 2)]))
        return ((c[k:] - c[:-k]) / k)[:len(x)]
    env_v = np.clip(movavg(env_v, int(0.25 * SR)) * 3, 0, 1)
    env_v = movavg(env_v, int(0.5 * SR))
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

    if spec.get('motion'):
        keep = ('t0', 't1', 'h1', 'sub', 'tag', 'vis', 'kw', 'vy', 'end', 'fn')
        data = {'dur': DUR, 'scenes': [{k: v for k, v in sc.items() if k in keep} for sc in scenes], 'chunks': chunks,
                'logo': spec.get('logo'), 'end': spec.get('end_card'), 'capY': spec.get('capY', 1530), 'note': spec.get('note')}
        tpl = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'motion.html')).read()
        html = tpl.replace('__TITLE__', spec['name']).replace('__ID__', spec['id']).replace('__DUR__', '%.2f' % DUR).replace('__DATA__', json.dumps(data))
        open(os.path.join(P, 'index.html'), 'w').write(html)
        open(os.path.join(P, 'FOOTAGE_NEEDED.md'), 'w').write('# %s\n\nDesigned (illustrative) motion-graphic version: no live footage is used or needed.\n' % spec['name'])
        print('built', P, flush=True)
        if do_render:
            out = os.path.join('renders', spec['name'] + '.mp4')
            subprocess.run(['npx', 'hyperframes', 'render', '--fps', '30', '--quality', 'high', '--output', out], cwd=P, check=True)
            run('ffmpeg -v error -y -i %s -vf scale=720:-2 -c:v libx264 -crf 24 -c:a aac -b:a 128k %s' % (os.path.join(P, out), os.path.join(P, out.replace('.mp4', '_share.mp4'))))
        return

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
