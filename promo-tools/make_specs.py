#!/usr/bin/env python3
"""Writes the six promo specs into promo-tools/specs/."""
import json, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'specs'); os.makedirs(OUT, exist_ok=True)

def sc(t0, t1, vo, desc=None, **kw):
    d = {'t0': t0, 't1': t1, 'vo': vo}
    if desc: d['desc'] = desc
    d.update(kw); return d

def save(name, spec):
    json.dump(spec, open(os.path.join(OUT, name + '.json'), 'w'), indent=1)

PH_LOGO = 'mclink-ph-ender-9x16/assets/logo@5x.png'
SG_LOGO = 'mclink-ender-9x16/assets/logo@5x.png'
MPS_LOGO = 'mps-ai-solutions/assets/mps-white.png'
CTA_PH = ['(02) 8801 4491', 'csph@mclinkgroup.com', 'www.mclinkphil.com']
CTA_SG = ['+65 6846 8589', 'sales@mclinkgroup.com', 'www.mclink.com.sg']
CTA_MPS = ['+65 6846 9109', 'salesmps@mpssolutions.com.sg', 'www.mpssolutions.com.sg']

# 1 ------------------------------------------------------------------ McLink PH brand
save('mclink-ph-brand', {
 'id': 'mclink-ph-brand', 'dir': 'mclink-ph-brand-9x16', 'name': 'McLink_PH_Brand_9x16_66s', 'style': 'mclinkph', 'duration': 66,
 'voice': 'af_heart', 'speed': 1.0, 'vo_offset': 0.35, 'logo': None, 'copy_assets': {'logo.png': PH_LOGO},
 'music': {'root': 196, 'bpm': 72, 'prog': [0, 9, 5, 7], 'rms': 0.032, 'duck': 0.62},
 'captions': {'max_words': 5, 'min_words': 2, 'max_dur': 2.7},
 'end': {'logo': 'assets/logo.png', 'logo_chip': True, 'logo_w': 520, 'logo_y': 280, 'title': 'Ready to get started?', 'button': 'Enquire Today!', 'button_style': 'blue', 'contacts': CTA_PH},
 'scenes': [
  sc(0, 6, 'Every business runs on documents.', 'Ortigas Center towers at early morning, push-in to a modern office lobby', headline='Every business runs on **documents.**', tag='Keep your office moving', kw=['documents'], hue=212),
  sc(6, 14, 'Contracts, invoices, reports. When your copier works, your day keeps moving.', 'Filipino office worker feeds papers into a copier; a colleague waits with a folder; close-ups of hands and moving paper', tag='Contracts. Invoices. Reports.', kw=['contracts', 'invoices', 'reports', 'copier'], hue=205),
  sc(14, 23, 'McLink Copy Services Philippines is your one-stop service for all your printing, copying and scanning.', 'Wide shot of a busy, tidy office, copier in the background', headline='One-stop for **copy, print, scan.**', tag='One-stop service for printing, copying and scanning', kw=['McLink', 'one-stop', 'printing', 'copying', 'scanning'], hue=218),
  sc(23, 33, 'Choose black and white or colour RICOH machines, for rent or for sale, with rates starting from as low as Php 4,000.', 'McLink representative shows a business owner a black-and-white and a colour copier in a bright showroom area', headline='**RICOH** machines.', tag='For rent and for sale', kw=['RICOH', 'rent', 'sale', 'Php', '4,000.'], hue=208),
  sc(33, 42, 'Print, copy and scan in one machine, built for a heavy workload.', 'Close-up of a touchscreen being used (blurred, no readable text); a colour printout lands in the tray; a scan appears on a laptop', tag='Print, copy and scan in one machine', kw=['Print,', 'copy', 'scan'], hue=222),
  sc(42, 53, 'And we stay with you after the sale. Our technicians can be onsite within two to four hours, with remote help from our helpdesk.', 'Technician in a plain polo arrives, is greeted by the office manager and checks the copier carefully', headline='Support that **shows up.**', tag='Onsite within 2 to 4 hours', kw=['onsite', 'two', 'four', 'hours,', 'helpdesk.'], hue=204),
  sc(53, 59, 'Less downtime. More done. With almost thirty years of experience behind us.', 'Staff relaxed around the machine, a manager reviewing documents', tag='Almost 30 years of experience', kw=['thirty', 'years'], hue=214),
  sc(59, 66, 'McLink Copy Services Philippines. Enquire today.', end=True),
 ]})

# 2 ------------------------------------------------------------------ McLink PH FollowMe
save('mclink-ph-followme', {
 'id': 'mclink-ph-followme', 'dir': 'mclink-ph-followme-9x16', 'name': 'McLink_PH_FollowMe_9x16_66s', 'style': 'mclinkph', 'duration': 66,
 'voice': 'af_sky', 'speed': 1.0, 'vo_offset': 0.35, 'logo': None, 'copy_assets': {'logo.png': PH_LOGO},
 'music': {'root': 175, 'bpm': 76, 'prog': [0, 7, 9, 5], 'rms': 0.032, 'duck': 0.62},
 'captions': {'max_words': 5, 'min_words': 2, 'max_dur': 2.7},
 'end': {'logo': 'assets/logo.png', 'logo_chip': True, 'logo_w': 520, 'logo_y': 280, 'title': 'Ready to try it?', 'button': 'Enquire Today!', 'button_style': 'blue', 'contacts': CTA_PH},
 'scenes': [
  sc(0, 7, 'Ever left a confidential document sitting in the printer tray?', 'A shared printer with forgotten pages in the tray; a staff member glances at someone else\'s papers', headline='Printing shouldn\'t be this **risky.**', tag='Confidential pages left behind', kw=['confidential', 'printer', 'tray?'], hue=210),
  sc(7, 14, 'Payslips, contracts, client records. Printing is part of everyday work, and so is protecting what you print.', 'An HR officer walks from her desk to the copier and collects a printout (no readable text)', tag='Payslips. Contracts. Client records.', kw=['payslips,', 'contracts,', 'records.', 'protecting'], hue=216),
  sc(14, 24, 'With FollowMe Print, you control how much paper is wasted, secure your documents and print them where you want them to be.', 'A woman sends a job from her laptop, then collects it at a copier across the floor', headline='Meet **FollowMe Print.**', tag='Print where you want it to be', kw=['FollowMe', 'Print,', 'secure'], hue=206),
  sc(24, 32, 'It works with any output device and needs minimal changes to your existing setup.', 'A staff member prints from a smartphone, then collects the pages at the machine (over-the-shoulder)', headline='**Mobile** printing.', tag='Works with any output device', kw=['any', 'output', 'device'], hue=220),
  sc(32, 41, 'Usage monitoring and regular reports help you see where your printing costs go.', 'An office manager reviews a printing usage report on a laptop (screen blurred) and nods', headline='See where costs **go.**', tag='Usage monitoring and reports', kw=['usage', 'monitoring', 'reports'], hue=212),
  sc(41, 52, 'If a machine breaks down, our team can be onsite within two to four hours. Our helpdesk can also assist remotely.', 'A copier shows a fault; a worker looks worried. A technician arrives, shakes hands with the office manager and repairs the machine', headline='Support that **shows up.**', tag='Onsite within 2 to 4 hours', kw=['onsite', 'two', 'four', 'hours.', 'helpdesk'], hue=204),
  sc(52, 59, 'Our five-year maintenance contract service includes free spare parts, toners and machine service.', 'The technician closes the panel; the manager smiles and the team goes back to work', tag='5-year maintenance contract service', kw=['five-year', 'maintenance', 'free'], hue=215),
  sc(59, 66, 'Secure printing. Reliable service. McLink Copy Services Philippines. Enquire today.', end=True),
 ]})

# 3 ------------------------------------------------------------------ MPS Solutions
save('mps-solutions', {
 'id': 'mps-solutions', 'dir': 'mps-solutions-promo-9x16', 'name': 'MPS_Solutions_Promo_9x16_74s', 'style': 'mps', 'duration': 74,
 'voice': 'am_michael', 'speed': 1.0, 'vo_offset': 0.3, 'logo': 'assets/mps-white.png', 'copy_assets': {'mps-white.png': MPS_LOGO},
 'music': {'root': 220, 'bpm': 70, 'prog': [0, 5, 9, 7], 'rms': 0.03, 'duck': 0.62},
 'captions': {'max_words': 6, 'min_words': 3, 'max_dur': 3.2},
 'end': {'logo': 'assets/mps-white.png', 'logo_chip': False, 'logo_w': 460, 'logo_y': 300, 'title': '', 'button': 'Enquire Today!', 'button_style': 'yellow', 'title_y': 720, 'contacts': CTA_MPS, 'contact_fs': 48},
 'scenes': [
  sc(0, 6, 'Running a business in Singapore means juggling finance, stock, invoices, IT and people.', 'Business owner at a desk with paperwork and a laptop', hue=214),
  sc(6, 12, 'MPS Solutions helps small and medium businesses use the right technology at the right time.', 'Singapore SME office, team at work', hue=208),
  sc(12, 27, 'SAP Business One brings your financials, purchasing, inventory and sales into one platform, with real-time information across the business. MPS Solutions is an IMDA pre-approved ERP solution provider, and grant support may be available for eligible SMEs.', label='SAP Business One',
     segs=[{'kind': 'plate', 'desc': 'Warehouse staff checking stock', 'hue': 210, 'dur': 7.5}, {'kind': 'plate', 'desc': 'Finance staff at a laptop', 'hue': 218}]),
  sc(27, 36, 'Simplify e-invoicing with Peppol and send your invoices through a single, streamlined structure.', 'Staff sending an invoice from a laptop', label='Peppol E-Invoicing', hue=222),
  sc(36, 46, 'Custom AI agents for HR, sales, marketing and accounts, built around your workflows.', 'Team using a laptop with a manager reviewing results', label='AI Solutions', hue=206),
  sc(46, 54, 'From IT support to Google Cloud, we help keep your systems running and your business ready to grow.', label='IT Support Services | Google Cloud',
     segs=[{'kind': 'plate', 'desc': 'Helpdesk on a call', 'hue': 212, 'dur': 4}, {'kind': 'plate', 'desc': 'Team collaborating', 'hue': 204}]),
  sc(54, 64, 'Sincerity and simplicity. Our own project approach. In-depth knowledge. And strong after-sales support. No cookie-cutter solutions, only technology tailored to you.',
     segs=[{'kind': 'plate', 'desc': 'Handshake with a client', 'hue': 216, 'dur': 5}, {'kind': 'plate', 'desc': 'Team discussion', 'hue': 208}]),
  sc(64, 74, 'Enquire today. Call or email MPS Solutions, or visit mpssolutions.com.sg.', end=True),
 ]})

# 4 ------------------------------------------------------------------ SMILE
save('smile-ai-recruiter', {
 'id': 'smile-ai-recruiter', 'dir': 'smile-ai-recruiter-75s-9x16', 'name': 'SMILE_AI_Recruiter_9x16_75s', 'style': 'mps', 'duration': 75,
 'voice': 'af_nova', 'speed': 1.0, 'vo_offset': 0.3, 'logo': 'assets/mps-white.png', 'note': 'Illustrative visuals',
 'copy_assets': {'mps-white.png': MPS_LOGO},
 'music': {'root': 247, 'bpm': 84, 'prog': [0, 7, 5, 9], 'rms': 0.03, 'duck': 0.62},
 'captions': {'max_words': 6, 'min_words': 3, 'max_dur': 3.2},
 'end': {'logo': 'assets/mps-white.png', 'logo_chip': False, 'logo_w': 420, 'logo_y': 240, 'title': 'Get 25 Free Credits Today!', 'title_fs': 84, 'title_y': 560, 'title_h': 240, 'button': 'Enquire Today!', 'button_style': 'yellow', 'contacts': CTA_MPS, 'contact_fs': 48},
 'scenes': [
  sc(0, 7, 'Hiring shouldn\'t be this complicated. Time is limited, and managing the process shouldn\'t take over.',
     segs=[{'kind': 'still', 'src': 'smile-stack-final-9x16/assets/shot2.jpg', 'desc': 'HR executive overwhelmed by CVs, emails and spreadsheets'}]),
  sc(7, 14, 'Meet SMILE, your AI-powered recruitment assistant for screening, interviews and insights.', label='SMILE | AI Recruitment Assistant',
     segs=[{'kind': 'screen', 'ui': 'dashboard', 'zx': 30, 'zy': 30, 'desc': 'Screen recording: SMILE dashboard'}]),
  sc(14, 24, 'Create roles smarter. Set up the job, screening criteria and interview questions with AI assistance.', label='AI-Assisted Job Setup',
     segs=[{'kind': 'screen', 'ui': 'job', 'zx': 40, 'zy': 40, 'desc': 'Screen recording: AI-assisted job setup'}]),
  sc(24, 36, 'Add resumes, and SMILE highlights strengths, relevant experience and gaps for each candidate. AI supports, and HR decides.', label='Smarter Resume Screening',
     segs=[{'kind': 'screen', 'ui': 'resume', 'zx': 70, 'zy': 40, 'dur': 7.5, 'desc': 'Screen recording: uploading resumes and match results'}, {'kind': 'still', 'src': 'smile-stack-final-9x16/assets/shot1.jpg', 'desc': 'HR person reviewing results'}]),
  sc(36, 48, 'Candidates can take AI voice interviews or interactive live avatar interviews, designed to engage them.', label='AI Voice and Live Avatar Interviews',
     segs=[{'kind': 'plate', 'desc': 'Candidate taking a voice interview on a phone', 'hue': 214, 'dur': 6}, {'kind': 'plate', 'desc': 'Candidate in an avatar interview on a laptop', 'hue': 206}]),
  sc(48, 58, 'Review interview transcripts, scores and summaries, then shortlist, hold or request a review. Every hiring decision stays in human hands.', label='More Insights. Better Decisions.',
     segs=[{'kind': 'screen', 'ui': 'insights', 'zx': 50, 'zy': 70, 'desc': 'Screen recording: transcript, score and AI summary'}]),
  sc(58, 64, 'One platform for one seamless hiring journey.',
     segs=[{'kind': 'screen', 'ui': 'calendar', 'zx': 50, 'zy': 40, 'dur': 3, 'desc': 'Interview calendar'}, {'kind': 'plate', 'desc': 'HR team meeting a candidate', 'hue': 210}]),
  sc(64, 75, 'Get 25 free credits today. Enquire now with MPS Solutions.', end=True),
 ]})

# 5 ------------------------------------------------------------------ McLink Asia rental
FOOT_A = {'text': 'Additional charges may apply for plan alterations.', 'from': 8.0}
FOOT_B = {'text': 'Response times may vary by location.', 'from': 1.0}
ASIA_END = {'logo': 'assets/logo.png', 'logo_chip': True, 'logo_w': 520, 'logo_y': 280, 'title': '', 'button': 'Enquire Today!', 'button_style': 'yellow', 'title_y': 720, 'contacts': CTA_SG}
save('mclink-asia-rental', {
 'id': 'mclink-asia-rental', 'dir': 'mclink-asia-rental-9x16', 'name': 'McLink_Asia_Rental_9x16_68s', 'style': 'mclinkasia', 'duration': 68,
 'voice': 'am_michael', 'speed': 1.0, 'vo_offset': 0.3, 'logo': 'assets/logo.png', 'copy_assets': {'logo.png': SG_LOGO},
 'music': {'root': 208, 'bpm': 74, 'prog': [0, 9, 5, 7], 'rms': 0.03, 'duck': 0.62},
 'captions': {'max_words': 5, 'min_words': 2, 'max_dur': 2.6},
 'end': ASIA_END,
 'scenes': [
  sc(0, 6, "Paying a few thousand dollars for a copier every couple of years isn't sustainable for your business.", 'Busy office, a staff member waiting at a copier, a stack of invoices', headline="Copier costs shouldn't **drain** your budget.", hue=214),
  sc(6, 14, 'McLink Asia, a copier industry veteran of over 20 years, offers affordable photocopier rental in Singapore.', 'Technician placing a Ricoh multifunction copier in a bright office', headline='Copier rental by **McLink Asia**', hue=206),
  sc(14, 24, 'Your printing is fixed at one monthly rate for the entire rental, with no capital expense, so yearly costs are easy to plan.', 'Office manager calmly reviewing a plan at a desk (screen out of focus)', headline='One **fixed** monthly rate', footnote=FOOT_A, hue=216),
  sc(24, 34, 'Choose Ricoh black-and-white or colour multifunction copiers to copy, print, scan to email, scan to folder and fax.', 'Close-ups of hands at the copier panel, colour pages in the output tray', headline='**Ricoh** black-and-white or colour', hue=210),
  sc(34, 44, 'Need it for three days, three years or even five? You stay in control of your office equipment.', headline='Rent for **days** or for years',
     segs=[{'kind': 'plate', 'desc': 'A small startup office', 'hue': 218, 'dur': 3.4}, {'kind': 'plate', 'desc': 'A project team', 'hue': 208, 'dur': 3.3}, {'kind': 'plate', 'desc': 'An established office', 'hue': 214}]),
  sc(44, 54, 'As your needs change, upgrade to a more advanced model without buying a new machine.', headline='**Upgrade** as you grow',
     segs=[{'kind': 'plate', 'desc': 'Team growing', 'hue': 212, 'dur': 5}, {'kind': 'plate', 'desc': 'A larger machine being installed', 'hue': 204}]),
  sc(54, 60, 'Our technicians can be onsite within two to four hours to resolve equipment breakdowns.', 'Technician at the copier, friendly and calm', headline='Support you can **count on**', footnote=FOOT_B, hue=206),
  sc(60, 68, 'McLink Asia. Enquire today.', end=True),
 ]})

# 6 ------------------------------------------------------------------ McLink Asia solutions
save('mclink-asia-solutions', {
 'id': 'mclink-asia-solutions', 'dir': 'mclink-asia-solutions-9x16', 'name': 'McLink_Asia_Solutions_9x16_72s', 'style': 'mclinkasia', 'duration': 72,
 'voice': 'am_adam', 'speed': 1.0, 'vo_offset': 0.3, 'logo': 'assets/logo.png', 'copy_assets': {'logo.png': SG_LOGO},
 'music': {'root': 233, 'bpm': 78, 'prog': [0, 5, 7, 9], 'rms': 0.03, 'duck': 0.62},
 'captions': {'max_words': 5, 'min_words': 2, 'max_dur': 2.6},
 'end': ASIA_END,
 'scenes': [
  sc(0, 6, "Running a business shouldn't mean juggling a different supplier for every system.", 'Business owner at a desk surrounded by papers and a laptop', headline='One partner. Not **five** vendors.', hue=214),
  sc(6, 14, 'Incorporated in 2002 as a photocopier service provider, McLink Asia has grown into a solutions provider for copier, ERP and IT.', headline='Meet **McLink Asia**',
     segs=[{'kind': 'plate', 'desc': 'Singapore industrial-building exterior', 'hue': 208, 'dur': 3.5}, {'kind': 'plate', 'desc': 'The team at work', 'hue': 214}]),
  sc(14, 26, 'Rent or buy Ricoh copiers, backed by consumables, spare parts, maintenance and onsite support.', headline='Copier **solutions**',
     segs=[{'kind': 'plate', 'desc': 'Copier rental in use', 'hue': 210, 'dur': 4}, {'kind': 'plate', 'desc': 'Technician servicing a machine', 'hue': 204, 'dur': 4}, {'kind': 'plate', 'desc': 'Toner and parts on a shelf', 'hue': 218}]),
  sc(26, 38, 'Streamline your operations with SAP Business One, accounting and financial solutions, and customer relationship solutions.', 'Finance and sales staff working together at laptops (screens out of focus)', headline='**ERP** solutions', hue=216),
  sc(38, 50, 'Keep your technology running with IT maintenance, server set-up and security.', headline='**IT** solutions',
     segs=[{'kind': 'plate', 'desc': 'IT technician at a small server rack', 'hue': 206, 'dur': 6}, {'kind': 'plate', 'desc': 'IT technician at a staff PC', 'hue': 212}]),
  sc(50, 58, 'As an authorised PaperCut reseller, we help you track and secure office printing.', 'Staff member releasing a print job at the copier with an ID badge', headline='Control your **printing**', hue=210),
  sc(58, 64, 'One trusted partner, with over 20 years of experience in the copier industry.', headline='Over **20 years** of experience',
     segs=[{'kind': 'plate', 'desc': 'Team smiling', 'hue': 214, 'dur': 3}, {'kind': 'plate', 'desc': 'Handshake with a client', 'hue': 208}]),
  sc(64, 72, 'McLink Asia. Enquire today.', end=True),
 ]})
print('specs written')
