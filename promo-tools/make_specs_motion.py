#!/usr/bin/env python3
"""Designed (motion-graphic) specs in the style of the SMILE / AI Solutions / InvoiceNow creatives.
Writes promo-tools/specs/*-motion.json. Voice-over text and scene timing are identical to the first set."""
import json, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'specs')
LG = 'promo-tools/logos/'

def S(t0, t1, vo, h1=None, **kw):
    d = {'t0': t0, 't1': t1, 'vo': vo}
    if h1: d['h1'] = h1
    d.update(kw); return d

def save(name, spec):
    json.dump(spec, open(os.path.join(OUT, name + '-motion.json'), 'w'), indent=1)

def old(name): return json.load(open(os.path.join(OUT, name + '.json')))
def ct(name):  # scenes from the first set (vo text, timing)
    return old(name)['scenes']

CTA_PH = [['phone', '(02) 8801 4491'], ['mail', 'csph@mclinkgroup.com'], ['globe', 'www.mclinkphil.com']]
CTA_SG = [['phone', '+65 6846 8589'], ['mail', 'sales@mclinkgroup.com'], ['globe', 'www.mclink.com.sg']]
CTA_MPS = [['phone', '+65 6846 9109'], ['mail', 'salesmps@mpssolutions.com.sg'], ['globe', 'www.mpssolutions.com.sg']]
MUS = lambda root, bpm, prog: {'root': root, 'bpm': bpm, 'prog': prog, 'rms': 0.032, 'duck': 0.62}
CAP = {'max_words': 5, 'min_words': 2, 'max_dur': 2.7, 'max_chars': 34}
CAPW = {'max_words': 6, 'min_words': 2, 'max_dur': 3.0, 'max_chars': 34}

def base(src, id_, dir_, name, voice, music, cap, **kw):
    o = old(src); d = {'id': id_, 'dir': dir_, 'name': name, 'motion': True, 'duration': o['duration'], 'voice': voice, 'speed': 1.0,
         'vo_offset': o.get('vo_offset', 0.35), 'music': music, 'captions': cap, 'reuse_vo_from': o['dir']}
    d.update(kw); return d

# =============================================================== 1. McLink PH - brand
v = ct('mclink-ph-brand')
logo = {'src': 'assets/mclink-ph@5x.png', 'chip': True, 'w': 150}
save('mclink-ph-brand', base('mclink-ph-brand', 'mclink-ph-brand-motion', 'mclink-ph-brand-motion-9x16', 'McLink_PH_Brand_Motion_9x16_66s', 'af_heart', MUS(196, 72, [0, 9, 5, 7]), CAP,
 copy_assets={'mclink-ph@5x.png': LG + 'mclink-ph@5x.png'}, logo=logo,
 end_card={'logo': {'src': 'assets/mclink-ph@5x.png', 'chip': True, 'w': 520}, 'title': 'Ready to get **started?**', 'button': 'Enquire Today!', 'contacts': CTA_PH, 'skyTop': 1480, 'skyH': 330, 'title_h': 130},
 scenes=[
  S(0, 6, v[0]['vo'], 'Every business runs on **documents.**', kw=['documents'], vis=[{'type': 'ring', 'icon': 'doc', 'sky': True, 'skyTop': 1180, 'skyH': 330, 'dy': 300, 'r': 270, 'label': 'Keep your office moving'}]),
  S(6, 14, v[1]['vo'], 'Contracts. Invoices. **Reports.**', kw=['contracts', 'invoices', 'reports', 'copier'], vis=[{'type': 'pile', 'n': 12, 'badges': [['PDF', '#d64545'], ['@', '#2f7de0'], ['XLS', '#1f9d55']]}]),
  S(14, 23, v[2]['vo'], 'One-stop for **copy, print, scan.**', sub='McLink Copy Services Philippines', kw=['McLink', 'one-stop', 'printing', 'copying', 'scanning'],
    vis=[{'type': 'cards', 'cols': 1, 'h': 150, 'items': [{'icon': 'printer', 'title': 'Print'}, {'icon': 'doc', 'title': 'Copy'}, {'icon': 'scan', 'title': 'Scan'}]}]),
  S(23, 33, v[3]['vo'], '**RICOH** machines.', sub='Black and white or colour. For rent or for sale.', kw=['RICOH', 'rent', 'sale', 'Php', '4,000.'],
    vis=[{'type': 'copier', 'dy': 230, 'color': True}, {'type': 'stat', 'y': 540, 'h': 270, 'fs': 112, 'value': 'Php 4,000', 'label': 'Rates starting from as low as'}]),
  S(33, 42, v[4]['vo'], 'Print, copy and scan in **one machine.**', kw=['Print,', 'copy', 'scan'], vis=[{'type': 'copier', 'dy': 250, 'color': True},
    {'type': 'chips', 'items': [{'x': 90, 'y': 580, 't': 'Print', 'icon': 'printer'}, {'x': 380, 'y': 580, 't': 'Copy', 'icon': 'doc'}, {'x': 640, 'y': 580, 't': 'Scan', 'icon': 'scan'}, {'x': 220, 'y': 690, 't': 'Built for a heavy workload', 'icon': 'bolt'}]}]),
  S(42, 53, v[5]['vo'], 'Support that **shows up.**', kw=['onsite', 'two', 'four', 'hours,', 'helpdesk.'],
    vis=[{'type': 'list', 'sp': 200, 'items': [{'icon': 'handshake', 'title': 'We stay with you', 'sub': 'Support after the sale'}, {'icon': 'wrench', 'title': 'Onsite in 2 to 4 hours', 'sub': 'Technicians who show up'}, {'icon': 'headset', 'title': 'Helpdesk', 'sub': 'Remote help when you need it'}]}]),
  S(53, 59, v[6]['vo'], 'Less downtime. More **done.**', kw=['thirty', 'years'], vis=[{'type': 'stat', 'value': 'Almost 30', 'fs': 150, 'label': 'years of experience', 'h': 440}]),
  S(59, 66, v[7]['vo'], end=True)]))

# =============================================================== 2. McLink PH - FollowMe
v = ct('mclink-ph-followme')
save('mclink-ph-followme', base('mclink-ph-followme', 'mclink-ph-followme-motion', 'mclink-ph-followme-motion-9x16', 'McLink_PH_FollowMe_Motion_9x16_66s', 'af_sky', MUS(175, 76, [0, 7, 9, 5]), CAP,
 copy_assets={'mclink-ph@5x.png': LG + 'mclink-ph@5x.png'}, logo=logo,
 end_card={'logo': {'src': 'assets/mclink-ph@5x.png', 'chip': True, 'w': 520}, 'title': 'Ready to try **it?**', 'button': 'Enquire Today!', 'contacts': CTA_PH, 'skyTop': 1480, 'skyH': 330, 'title_h': 130},
 scenes=[
  S(0, 7, v[0]['vo'], "Printing shouldn't be this **risky.**", kw=['confidential', 'printer', 'tray?'], vis=[{'type': 'copier', 'dy': 270, 'color': True}, {'type': 'chips', 'items': [{'x': 150, 'y': 600, 't': 'Confidential pages left behind', 'icon': 'alert'}]}]),
  S(7, 14, v[1]['vo'], 'Payslips. Contracts. **Client records.**', kw=['payslips,', 'contracts,', 'records.', 'protecting'],
    vis=[{'type': 'cards', 'cols': 1, 'h': 140, 'items': [{'icon': 'money', 'title': 'Payslips'}, {'icon': 'doc', 'title': 'Contracts'}, {'icon': 'users', 'title': 'Client records'}]}, {'type': 'chips', 'items': [{'x': 190, 'y': 560, 't': 'Protect what you print', 'icon': 'lock'}]}]),
  S(14, 24, v[2]['vo'], 'Meet **FollowMe Print.**', sub='Print where you want it to be', kw=['FollowMe', 'Print,', 'secure'],
    vis=[{'type': 'flow', 'nodes': [{'x': 190, 'y': 90, 'icon': 'doc', 'label': 'Send a job', 'r': 60}, {'x': 540, 'y': 300, 'icon': 'lock', 'label': 'FollowMe Print', 'r': 86}, {'x': 890, 'y': 90, 'icon': 'printer', 'label': 'Collect it anywhere', 'r': 60}], 'edges': [[0, 1], [1, 2]]},
      {'type': 'chips', 'items': [{'x': 90, 'y': 560, 't': 'Control paper waste', 'icon': 'trend'}, {'x': 90, 'y': 660, 't': 'Secure your documents', 'icon': 'lock'}, {'x': 90, 'y': 760, 't': 'Print where you want to', 'icon': 'printer'}]}]),
  S(24, 32, v[3]['vo'], '**Mobile** printing.', sub='Works with any output device', kw=['any', 'output', 'device'],
    vis=[{'type': 'flow', 'nodes': [{'x': 190, 'y': 120, 'icon': 'mobile', 'label': 'Print from your phone', 'r': 64}, {'x': 540, 'y': 330, 'icon': 'globe', 'label': 'Any output device', 'r': 80}, {'x': 890, 'y': 120, 'icon': 'printer', 'label': 'Collect the pages', 'r': 64}], 'edges': [[0, 1], [1, 2]]},
      {'type': 'chips', 'items': [{'x': 110, 'y': 640, 't': 'Minimal changes to your setup', 'icon': 'sliders'}]}]),
  S(32, 41, v[4]['vo'], 'See where costs **go.**', sub='Usage monitoring and reports', kw=['usage', 'monitoring', 'reports'], vis=[{'type': 'ui', 'kind': 'usage', 'sc': .84}]),
  S(41, 52, v[5]['vo'], 'Support that **shows up.**', kw=['onsite', 'two', 'four', 'hours.', 'helpdesk'],
    vis=[{'type': 'list', 'sp': 200, 'items': [{'icon': 'alert', 'title': 'Machine breakdown', 'sub': 'Our team responds'}, {'icon': 'wrench', 'title': 'Onsite in 2 to 4 hours', 'sub': 'Technicians on the ground'}, {'icon': 'headset', 'title': 'Helpdesk', 'sub': 'Remote assistance too'}]}]),
  S(52, 59, v[6]['vo'], '5-year maintenance **contract service.**', kw=['five-year', 'maintenance', 'free'],
    vis=[{'type': 'cards', 'cols': 1, 'h': 150, 'items': [{'icon': 'gear', 'title': 'Free spare parts'}, {'icon': 'printer', 'title': 'Free toners'}, {'icon': 'wrench', 'title': 'Machine service'}]}]),
  S(59, 66, v[7]['vo'], end=True)]))

# =============================================================== 3. MPS Solutions
v = ct('mps-solutions')
mlogo = {'src': 'assets/mps-white@5x.png', 'chip': False, 'w': 190}
save('mps-solutions', base('mps-solutions', 'mps-solutions-motion', 'mps-solutions-motion-9x16', 'MPS_Solutions_Motion_9x16_74s', 'am_michael', MUS(220, 70, [0, 5, 9, 7]), CAPW,
 copy_assets={'mps-white@5x.png': LG + 'mps-white@5x.png'}, logo=mlogo, note='Illustrative visuals', reuse_vo_from=None, speed=1.25, auto_time={'tail': 0.45, 'min': 4.0, 'end_hold': 7.5},
 end_card={'logo': {'src': 'assets/mps-white@5x.png', 'chip': False, 'w': 440}, 'title': 'Your technology partner for **SMEs.**', 'button': 'Enquire Today!', 'contacts': CTA_MPS, 'mbs': 0.62, 'skyTop': 1480, 'skyH': 330, 'title_h': 250, 'title_fs': 74},
 scenes=[
  S(0, 6, v[0]['vo'], 'Running a business means **juggling.**', sub='Finance, stock, invoices, IT and people', vis=[{'type': 'ring', 'icon': 'building', 'dy': 300, 'r': 230, 'orbit': ['coin', 'box', 'doc', 'server', 'users']}]),
  S(6, 12, v[1]['vo'], 'Meet **MPS Solutions.**', sub='The right technology at the right time', vis=[{'type': 'ring', 'icon': 'cpu', 'sky': True, 'mbs': 0.62, 'skyTop': 1190, 'skyH': 340, 'dy': 300, 'r': 250}]),
  S(12, 27, v[2]['vo'], '**SAP** Business One', sub='One platform. Real-time information.', tag='ERP',
    vis=[{'type': 'cards', 'cols': 2, 'h': 190, 'items': [{'icon': 'coin', 'title': 'Financials'}, {'icon': 'cart', 'title': 'Purchasing'}, {'icon': 'box', 'title': 'Inventory'}, {'icon': 'trend', 'title': 'Sales'}]},
      {'type': 'chips', 'items': [{'x': 60, 'y': 480, 't': 'IMDA pre-approved ERP solution provider', 'icon': 'shield'}, {'x': 60, 'y': 590, 't': 'Grant support may be available for eligible SMEs', 'icon': 'coin'}]}]),
  S(27, 36, v[3]['vo'], '**Peppol** E-Invoicing', sub='A single, streamlined structure', tag='E-invoicing',
    vis=[{'type': 'flow', 'nodes': [{'x': 190, 'y': 90, 'icon': 'building', 'label': 'Sender', 'r': 60}, {'x': 540, 'y': 300, 'icon': 'globe', 'label': 'Peppol', 'r': 88}, {'x': 890, 'y': 90, 'icon': 'building', 'label': 'Receiver', 'r': 60}], 'edges': [[0, 1], [1, 2]]},
      {'type': 'chips', 'items': [{'x': 150, 'y': 600, 't': 'Send invoices in one structure', 'icon': 'doc'}]}]),
  S(36, 46, v[4]['vo'], '**AI** Solutions', sub='Custom AI agents built around your workflows', tag='AI agents',
    vis=[{'type': 'cards', 'cols': 2, 'h': 240, 'items': [{'icon': 'users', 'title': 'HR', 'lines': ['AI agent']}, {'icon': 'trend', 'title': 'Sales', 'lines': ['AI agent']}, {'icon': 'target', 'title': 'Marketing', 'lines': ['AI agent']}, {'icon': 'coin', 'title': 'Accounts', 'lines': ['AI agent']}]},
      {'type': 'chips', 'items': [{'x': 190, 'y': 580, 't': 'Built around your workflows', 'icon': 'gear'}]}]),
  S(46, 54, v[5]['vo'], 'IT Support & **Google Cloud**', sub='Systems running. Ready to grow.', tag='IT services',
    vis=[{'type': 'cards', 'cols': 2, 'h': 240, 'items': [{'icon': 'headset', 'title': 'IT support'}, {'icon': 'cloud', 'title': 'Google Cloud'}, {'icon': 'server', 'title': 'Systems running'}, {'icon': 'trend', 'title': 'Ready to grow'}]}]),
  S(54, 64, v[6]['vo'], 'Technology **tailored to you.**', sub='No cookie-cutter solutions',
    vis=[{'type': 'list', 'sp': 190, 'items': [{'icon': 'handshake', 'title': 'Sincerity and simplicity'}, {'icon': 'target', 'title': 'Our own project approach'}, {'icon': 'eye', 'title': 'In-depth knowledge'}, {'icon': 'headset', 'title': 'Strong after-sales support'}]}]),
  S(64, 74, v[7]['vo'], end=True)]))

# =============================================================== 4. SMILE
v = ct('smile-ai-recruiter')
slogo = {'kind': 'smile', 'src': 'assets/smile-mark.png'}
assets = {'smile-mark.png': LG + 'smile-mark.png', 's1-hr.jpg': LG + 's1-hr.jpg', 's3-jd.jpg': LG + 's3-jd.jpg', 's5-interview.jpg': LG + 's5-interview.jpg', 'team.jpg': LG + 'team.jpg', 'pA.jpg': LG + 'pA.jpg', 'pB.jpg': LG + 'pB.jpg', 'pC.jpg': LG + 'pC.jpg'}
save('smile-ai-recruiter', base('smile-ai-recruiter', 'smile-ai-recruiter-motion', 'smile-ai-recruiter-motion-9x16', 'SMILE_AI_Recruiter_Motion_9x16_75s', 'af_nova', MUS(247, 84, [0, 7, 5, 9]), CAPW,
 copy_assets=assets, logo=slogo, note='Illustrative visuals',
 end_card={'logo': {'kind': 'smile', 'src': 'assets/smile-mark.png'}, 'title': 'Get 25 Free **Credits Today!**', 'button': 'Enquire Today!', 'contacts': CTA_MPS, 'skyTop': 1500, 'skyH': 320, 'mbs': 0.62, 'title_h': 210, 'title_fs': 78},
 scenes=[
  S(0, 7, v[0]['vo'], "Hiring shouldn't be this **complicated.**", vis=[{'type': 'image', 'src': 'assets/s1-hr.jpg', 'w': 980, 'h': 560, 'pos': '50% 40%'}, {'type': 'chips', 'items': [{'x': 70, 'y': 640, 't': 'CVs', 'icon': 'doc'}, {'x': 310, 'y': 640, 't': 'Emails', 'icon': 'mail'}, {'x': 590, 'y': 640, 't': 'Spreadsheets', 'icon': 'chart'}]}]),
  S(7, 14, v[1]['vo'], 'Meet **Smile.**', sub='Your AI-powered recruitment assistant', tag='SMILE | AI Recruitment Assistant', kw=['SMILE'], vis=[{'type': 'ui', 'kind': 'dashboard', 'sc': .8, 'dy': 20}, {'type': 'mascot', 'x': 20, 'y': 640, 'w': 210}]),
  S(14, 24, v[2]['vo'], 'Create Roles **Smarter.**', sub='AI-Assisted Job Setup', vis=[{'type': 'image', 'src': 'assets/s3-jd.jpg', 'w': 980, 'h': 540, 'pos': '50% 40%'}, {'type': 'chips', 'items': [{'x': 70, 'y': 620, 't': 'Screening criteria', 'icon': 'check'}, {'x': 480, 'y': 620, 't': 'Interview questions', 'icon': 'check'}, {'x': 250, 'y': 730, 't': 'With AI assistance', 'icon': 'spark'}]}]),
  S(24, 36, v[3]['vo'], 'Smarter Resume **Screening.**', sub='Clearer Candidate Insights', vis=[{'type': 'cand', 'items': [
     {'img': 'assets/pA.jpg', 'name': 'Alexa Chen', 'tags': [['Strong skill match', 0], ['Relevant experience', 0]], 'score': 87},
     {'img': 'assets/pB.jpg', 'name': 'Daniel Park', 'tags': [['Good skill alignment', 0], ['Gap: leadership', 1]], 'score': 34},
     {'img': 'assets/pC.jpg', 'name': 'Maya Tan', 'tags': [['Portal skill match', 0], ['Gap: certifications', 1]], 'score': 74}]}]),
  S(36, 48, v[4]['vo'], 'AI Voice **Interviews.**', sub='And interactive live avatar interviews', vis=[{'type': 'image', 'src': 'assets/s5-interview.jpg', 'w': 1000, 'h': 560, 'pos': '50% 50%'}, {'type': 'wave', 'y': 600, 'h': 190, 'label': 'Candidates answer by voice'}, {'type': 'chips', 'items': [{'x': 90, 'y': 820, 't': 'Voice interviews', 'icon': 'mic'}, {'x': 520, 'y': 820, 't': 'Live avatar', 'icon': 'user'}]}]),
  S(48, 58, v[5]['vo'], 'More Insights. Better **Decisions.**', vis=[{'type': 'ui', 'kind': 'insights', 'sc': .76}, {'type': 'chips', 'items': [{'x': 160, 'y': 850, 't': 'Every decision stays in human hands', 'icon': 'shield'}]}]),
  S(58, 64, v[6]['vo'], 'One Platform. **One Seamless** Hiring Journey.', vis=[{'type': 'image', 'src': 'assets/team.jpg', 'w': 980, 'h': 520, 'pos': '50% 30%'}, {'type': 'chips', 'items': [{'x': 70, 'y': 600, 't': 'Calendar', 'icon': 'calendar'}, {'x': 370, 'y': 600, 't': 'Candidates', 'icon': 'users'}, {'x': 710, 'y': 600, 't': 'HR team', 'icon': 'user'}]}]),
  S(64, 75, v[7]['vo'], end=True)]))

# =============================================================== 5. McLink Asia - rental
v = ct('mclink-asia-rental')
alogo = {'src': 'assets/mclink-sg@5x.png', 'chip': True, 'w': 150}
aend = lambda t: {'logo': {'src': 'assets/mclink-sg@5x.png', 'chip': True, 'w': 520}, 'title': t, 'button': 'Enquire Today!', 'contacts': CTA_SG, 'mbs': 0.62, 'skyTop': 1480, 'skyH': 330, 'title_h': 130}
save('mclink-asia-rental', base('mclink-asia-rental', 'mclink-asia-rental-motion', 'mclink-asia-rental-motion-9x16', 'McLink_Asia_Rental_Motion_9x16_68s', 'am_michael', MUS(208, 74, [0, 9, 5, 7]), CAP,
 copy_assets={'mclink-sg@5x.png': LG + 'mclink-sg@5x.png'}, logo=alogo, capY=1500, end_card=aend('Affordable copier **rental.**'),
 scenes=[
  S(0, 6, v[0]['vo'], "Copier costs shouldn't **drain** your budget.", vis=[{'type': 'chart', 'title': 'Buying a copier every couple of years', 'vals': [95, 12, 10, 95, 12, 10, 95], 'h': 560}]),
  S(6, 14, v[1]['vo'], 'Copier rental by **McLink Asia**', sub='Affordable photocopier rental in Singapore', vis=[{'type': 'copier', 'dy': 250}, {'type': 'chips', 'items': [{'x': 120, 'y': 590, 't': 'Over 20 years in the industry', 'icon': 'shield'}, {'x': 190, 'y': 700, 't': 'Ricoh copiers', 'icon': 'printer'}]}]),
  S(14, 24, v[2]['vo'], 'One **fixed** monthly rate', fn={'text': 'Additional charges may apply for plan alterations.', 'from': 8.0},
    vis=[{'type': 'cards', 'cols': 1, 'h': 150, 'items': [{'icon': 'coin', 'title': 'One monthly rate', 'lines': ['For the entire rental']}, {'icon': 'shield', 'title': 'No capital expense'}, {'icon': 'calendar', 'title': 'Easy yearly planning'}]}]),
  S(24, 34, v[3]['vo'], '**Ricoh** black-and-white or colour', vis=[{'type': 'copier', 'dy': 250, 'color': True}, {'type': 'chips', 'items': [{'x': 70, 'y': 580, 't': 'Copy', 'icon': 'doc'}, {'x': 290, 'y': 580, 't': 'Print', 'icon': 'printer'}, {'x': 520, 'y': 580, 't': 'Fax', 'icon': 'phone'}, {'x': 70, 'y': 690, 't': 'Scan to email', 'icon': 'mail'}, {'x': 450, 'y': 690, 't': 'Scan to folder', 'icon': 'scan'}]}]),
  S(34, 44, v[4]['vo'], 'Rent for **days** or for years', vis=[{'type': 'list', 'sp': 190, 'items': [{'icon': 'clock', 'title': '3 days', 'sub': 'Short-term'}, {'icon': 'calendar', 'title': '3 years', 'sub': 'Mid-term'}, {'icon': 'building', 'title': '5 years', 'sub': 'Long-term'}]}, {'type': 'chips', 'items': [{'x': 230, 'y': 640, 't': 'You stay in control', 'icon': 'user'}]}]),
  S(44, 54, v[5]['vo'], '**Upgrade** as you grow', vis=[{'type': 'flow', 'nodes': [{'x': 240, 'y': 250, 'icon': 'printer', 'label': 'Your copier today', 'r': 70}, {'x': 840, 'y': 250, 'icon': 'server', 'label': 'A more advanced model', 'r': 96}], 'edges': [[0, 1]]}, {'type': 'chips', 'items': [{'x': 190, 'y': 560, 't': 'No new machine to buy', 'icon': 'check'}]}]),
  S(54, 60, v[6]['vo'], 'Support you can **count on**', fn={'text': 'Response times may vary by location.', 'from': 1.0}, vis=[{'type': 'cards', 'cols': 1, 'h': 170, 'items': [{'icon': 'wrench', 'title': 'Onsite in 2 to 4 hours', 'lines': ['To resolve equipment breakdowns']}, {'icon': 'headset', 'title': 'Friendly, calm technicians'}]}]),
  S(60, 68, v[7]['vo'], end=True)]))

# =============================================================== 6. McLink Asia - solutions
v = ct('mclink-asia-solutions')
save('mclink-asia-solutions', base('mclink-asia-solutions', 'mclink-asia-solutions-motion', 'mclink-asia-solutions-motion-9x16', 'McLink_Asia_Solutions_Motion_9x16_72s', 'am_adam', MUS(233, 78, [0, 5, 7, 9]), CAP,
 copy_assets={'mclink-sg@5x.png': LG + 'mclink-sg@5x.png'}, logo=alogo, capY=1500, end_card=aend('One trusted **partner.**'),
 scenes=[
  S(0, 6, v[0]['vo'], 'One partner. Not **five** vendors.', vis=[{'type': 'ring', 'icon': 'handshake', 'dy': 300, 'r': 230, 'orbit': ['printer', 'chart', 'server', 'lock', 'headset']}]),
  S(6, 14, v[1]['vo'], 'Meet **McLink Asia**', sub='Copier, ERP and IT', vis=[{'type': 'stat', 'value': '2002', 'fs': 190, 'label': 'Incorporated as a photocopier service provider', 'h': 430}, {'type': 'chips', 'items': [{'x': 80, 'y': 560, 't': 'Copier', 'icon': 'printer'}, {'x': 370, 'y': 560, 't': 'ERP', 'icon': 'chart'}, {'x': 600, 'y': 560, 't': 'IT', 'icon': 'server'}]}]),
  S(14, 26, v[2]['vo'], 'Copier **solutions**', vis=[{'type': 'cards', 'cols': 2, 'h': 190, 'items': [{'icon': 'printer', 'title': 'Rent or buy', 'lines': ['Ricoh copiers']}, {'icon': 'box', 'title': 'Consumables', 'lines': ['And spare parts']}, {'icon': 'wrench', 'title': 'Maintenance'}, {'icon': 'headset', 'title': 'Onsite support'}]}]),
  S(26, 38, v[3]['vo'], '**ERP** solutions', vis=[{'type': 'cards', 'cols': 1, 'h': 150, 'items': [{'icon': 'building', 'title': 'SAP Business One'}, {'icon': 'coin', 'title': 'Accounting and financial'}, {'icon': 'users', 'title': 'Customer relationship'}]}, {'type': 'chart', 'y': 560, 'h': 280, 'title': 'Streamline your operations', 'vals': [30, 45, 40, 62, 58, 80, 74, 96]}]),
  S(38, 50, v[4]['vo'], '**IT** solutions', vis=[{'type': 'cards', 'cols': 1, 'h': 150, 'items': [{'icon': 'wrench', 'title': 'IT maintenance'}, {'icon': 'server', 'title': 'Server set-up'}, {'icon': 'shield', 'title': 'Security'}]}, {'type': 'chips', 'items': [{'x': 200, 'y': 560, 't': 'Keep your technology running', 'icon': 'check'}]}]),
  S(50, 58, v[5]['vo'], 'Control your **printing**', sub='Authorised PaperCut reseller', vis=[{'type': 'flow', 'nodes': [{'x': 190, 'y': 90, 'icon': 'badge', 'label': 'Badge in', 'r': 60}, {'x': 540, 'y': 300, 'icon': 'shield', 'label': 'PaperCut', 'r': 86}, {'x': 890, 'y': 90, 'icon': 'printer', 'label': 'Release the job', 'r': 60}], 'edges': [[0, 1], [1, 2]]}, {'type': 'chips', 'items': [{'x': 140, 'y': 600, 't': 'Track and secure office printing', 'icon': 'lock'}]}]),
  S(58, 64, v[6]['vo'], 'Over **20 years** of experience', vis=[{'type': 'stat', 'value': '20+', 'fs': 220, 'label': 'years in the copier industry', 'h': 470}, {'type': 'chips', 'items': [{'x': 240, 'y': 600, 't': 'One trusted partner', 'icon': 'handshake'}]}]),
  S(64, 72, v[7]['vo'], end=True)]))
print('motion specs written')
