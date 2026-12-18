#!/usr/bin/env python3
"""Generates the static pages of the portfolio into ../portfolio. Edit the CONFIG and copy below, then re-run."""
from pathlib import Path
import hashlib
import re

OUT = Path(__file__).resolve().parent.parent


def ver(path):
    """Short hash of a file, added to its link so browsers fetch the new copy after every change."""
    return hashlib.md5((OUT / path).read_bytes()).hexdigest()[:8]


CSS_V = ver('assets/css/style.css')
JS_V = ver('assets/js/main.js')
LOGO_V = ver('assets/img/logo.svg')
OG_V = ver('assets/img/og.jpg')
CV_V = ver('assets/Ali_Hassan_CV.pdf')  # CV download; regenerate with tools/cv.sh  # link preview image; regenerate with tools/og.sh
PHOTO_V = ver('assets/img/ali.jpg')

# ---------------- CONFIG: edit these ----------------
NAME = 'Ali Hassan'
EMAIL = 'alihassan.pk.dev@gmail.com'
SITE = 'https://latest-portfolio-snowy-phi.vercel.app'
UPWORK = 'https://www.upwork.com/freelancers/~01c5f8f79ad003cd3e?mp_source=share'
LINKEDIN = 'https://www.linkedin.com/in/alihassan-dev'
GITHUB = 'https://github.com/alihassan1221'
WHATSAPP_NUMBER = '923016244948'
WHATSAPP_LABEL = '+92 301 6244948'
# Store links for the mobile apps. Leave '' until you have them; filled links show as buttons on the Work page.
PLAYFOOTBALL_PLAY = ''
PLAYFOOTBALL_IOS = ''
RJLAWS_PLAY = ''
RJLAWS_IOS = ''
FORM_KEY = 'deaf06ff-2de8-4d51-952a-a75ba90a5825'  # Web3Forms access key (public by design; messages go to the email it was created with)
# ----------------------------------------------------

MOCKS = {
    'kanban': '<div class="mock" data-id="kanban"><div class="mock-bar"><i></i><i></i><i></i><b></b></div><div class="mk-kanban">'
              '<div><em class="s"></em><em></em><em class="m"></em></div><div><em class="m"></em><em class="s"></em></div>'
              '<div><em></em><em class="m"></em><em></em></div><div><em class="s"></em></div></div></div>',
    'table': '<div class="mock" data-id="table"><div class="mock-bar"><i></i><i></i><i></i><b></b></div><div class="mk-table">'
             + '<div><span></span><span></span><span></span><span></span></div>' * 9 + '</div></div>',
    'cal': '<div class="mock" data-id="cal"><div class="mock-bar"><i></i><i></i><i></i><b></b></div><div class="mk-cal">'
           + ''.join(f'<span class="{c}"></span>' for c in
                     ['', '', 'm', '', '', 'o', '', 's', '', '', 'm', '', '', '', '', 'o', 's', '', '', 'm', '', '', '', 'm', '', '', 's', '', 'o', '', '', '', 'm', '', ''])
           + '</div></div>',
    'web': '<div class="mock" data-id="web"><div class="mock-bar"><i></i><i></i><i></i><b></b></div><div class="mk-web">'
           '<div class="mk-hero"><em class="t"></em><em class="s"></em><em class="b"></em></div>'
           '<div class="cards"><span></span><span></span><span></span></div></div></div>',
    'dash': '<div class="mock" data-id="dash"><div class="mock-bar"><i></i><i></i><i></i><b></b></div><div class="mk-dash">'
            '<div class="tiles"><span class="s"></span><span class="m"></span><span></span></div>'
            '<div class="chart">' + ''.join(f'<i style="--h:{h}%"></i>' for h in (45, 70, 55, 85, 60, 92, 75)) + '</div></div></div>',
    'haleema': '<div class="mock mock--shot" data-id="haleema"><div class="mock-bar"><i></i><i></i><i></i><b></b></div>'
               '<div class="shot"><img src="assets/img/haleema/home.webp" alt="" loading="lazy" decoding="async"></div></div>',
    'phone': '<div class="mock" data-id="phone"><div class="mock-bar"><i></i><i></i><i></i><b></b></div><div class="mk-phone">'
             + '<div><em class="h"></em><em class="s"></em><em></em><em></em><em class="m"></em></div>' * 2 + '</div></div>',
}

HALEEMA_SHOTS = [
    ('home', 'Homepage', 'Homepage with hero slider, impact numbers and community work'),
    ('about', 'About', 'About page with the journey timeline and SECP registration'),
    ('services', 'Services', 'Services page listing every programme'),
    ('gallery', 'Gallery', 'Gallery of field work with category filters'),
    ('zakat', 'Zakat calculator', 'Zakat calculator that works out what is due'),
    ('contact', 'Contact', 'Contact page with a working form and map'),
]
AIMU_SHOTS = [
    ('dashboard', 'Dashboard', 'Dashboard with quick actions, pipeline status and monthly workload'),
    ('applications', 'Applications', 'Underwriting applications with scores, grades, sorting and column controls'),
    ('overview', 'Deal overview', 'Deal overview: outcome, risk score, latest AI suggestion and key factors'),
    ('ai-suggestions', 'AI suggestions', 'AI suggestions with offer terms, notes, strengths and top risks'),
]

ADV_SHOTS = [
    ('overview', 'Deal underwriting', 'Deal underwriting: positions, suggested offer with fees and schedule, daily balance and AI notes'),
    ('funding', 'Funded deal', 'Funded deal: payment calendar, syndication split, paybacks, fees and transactions'),
    ('transactions', 'Transactions', 'Transactions across the portfolio, filtered by type and reconciliation'),
    ('disbursements', 'Reports', 'Disbursement report with totals, monthly chart, status split and rows'),
    ('bank-statement', 'Bank statements', 'Bank statement processor: daily balance, revenue and debt trends, monthly summary'),
    ('settings', 'Theme settings', 'App settings: theme presets, custom colours and background patterns'),
]


def gallery(folder, bar, shots, alt):
    import json
    return (
        '<div class="hb-show">'
        f'<div class="mock mock--shot mock--case"><div class="mock-bar"><i></i><i></i><i></i><b>{bar}</b></div>'
        f'<div class="shot"><img src="assets/img/{folder}/{shots[0][0]}.webp" alt="{alt}" loading="lazy" decoding="async"></div></div>'
        f'<ul class="shots shots--{len(shots)}">' + ''.join(
            f'<li><button type="button" class="shot-thumb" data-lb="{i}" aria-label="Open screenshot: {label}">'
            f'<img src="assets/img/{folder}/{f}.webp" alt="" loading="lazy" decoding="async"><span>{label}</span></button></li>'
            for i, (f, label, _) in enumerate(shots)) + '</ul>'
        '<dialog class="lb" aria-label="Screenshot viewer">'
        '<div class="lb-top"><p class="lb-cap"></p><span class="lb-count"></span><button type="button" class="lb-close" aria-label="Close"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>'
        '<div class="lb-img"><img alt=""></div>'
        '<button type="button" class="lb-nav lb-prev" aria-label="Previous screenshot"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button>'
        '<button type="button" class="lb-nav lb-next" aria-label="Next screenshot"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button>'
        '<script type="application/json" class="lb-data">' + json.dumps([{'src': f'assets/img/{folder}/{f}.webp', 'cap': cap} for f, _, cap in shots]) + '</script>'
        '</dialog></div>')


MOCKS['haleema_case'] = gallery('haleema', 'haleemabibifoundation.org', HALEEMA_SHOTS, 'Haleema Bibi Welfare Foundation homepage, full page')

# ---------------- Playfootball Me: real phone screenshots (status bar removed, other players blurred) ----------------
PF_SHOTS = [
    ('matches', 'Matches', 'Home: pick a day and join an upcoming match, or its waiting list'),
    ('welcome', 'Welcome', 'Welcome screen: register, sign in or continue as a guest, in English or Arabic'),
    ('player-card', 'Player card', 'Player card with match stats, level progress and PF+ plans'),
    ('leaderboard', 'Leaderboard', 'Monthly leaderboard, unlocked with the PF+ subscription (other players blurred)'),
    ('settings', 'Settings', 'Settings: language, country, FAQs, legal pages and social links'),
]


def pf_img(f, alt=''):
    return f'<img src="assets/img/playfootball/{f}.webp" alt="{alt}" loading="lazy" decoding="async">'


def phone_gallery(folder, shots):
    """Three phones on a stage; any of them, or the link below, opens a viewer with every screen."""
    lb = gallery(folder, '', shots, '')
    dialog = lb[lb.index('<dialog'):lb.index('</dialog>') + len('</dialog>')].replace('class="lb"', 'class="lb lb--phone"', 1)
    left, centre, right = 1, 0, 2
    ph = lambda i, pos: (f'<button type="button" class="shot-thumb pf-ph pf-ph--{pos}" data-lb="{i}" aria-label="Open screenshot: {shots[i][1]}">'
                         f'{pf_img(shots[i][0], shots[i][2])}</button>')
    return ('<div class="hb-show pf-show"><div class="pf-stage">'
            + ph(left, 'l') + ph(right, 'r') + ph(centre, 'c') +
            f'</div><button type="button" class="shot-thumb pf-all" data-lb="0">View all {len(shots)} screens</button>{dialog}</div>')


MOCKS['pf_case'] = phone_gallery('playfootball', PF_SHOTS)
MOCKS['pf'] = ('<div class="mock mock--phones" data-id="pf">'
               + pf_img('welcome') + pf_img('player-card') + pf_img('matches') + '</div>')
MOCKS['aimu_case'] = gallery('aimyunderwriting', 'AI My Underwriting', AIMU_SHOTS, 'AI My Underwriting dashboard')
MOCKS['adv_case'] = gallery('aimyadvance', 'AI My Advance', ADV_SHOTS, 'AI My Advance deal underwriting screen')
MOCKS['adv'] = ('<div class="mock mock--shot" data-id="adv"><div class="mock-bar"><i></i><i></i><i></i><b></b></div>'
                '<div class="shot"><img src="assets/img/aimyadvance/overview.webp" alt="" loading="lazy" decoding="async"></div></div>')
MOCKS['aimu'] = ('<div class="mock mock--shot" data-id="aimu"><div class="mock-bar"><i></i><i></i><i></i><b></b></div>'
                 '<div class="shot"><img src="assets/img/aimyunderwriting/dashboard.webp" alt="" loading="lazy" decoding="async"></div></div>')

PAGES = [('index.html', 'Home', ''), ('projects.html', 'Work', 'work'), ('about.html', 'About', 'about'),
         ('services.html', 'Services', 'services'), ('contact.html', 'Contact', 'contact')]
NAV = [('index.html', 'Home'), ('projects.html', 'Work'), ('about.html', 'About'), ('services.html', 'Services'), ('contact.html', 'Contact')]


def lines(*texts):
    return ''.join(f'<span class="line"><span>{t}</span></span>' for t in texts)


def head(title, desc, fname):
    return f'''<!doctype html>
<html lang="en" data-bs-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0b1020">
<link rel="canonical" href="{SITE}/{'' if fname == 'index.html' else fname}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}/{'' if fname == 'index.html' else fname}">
<meta property="og:site_name" content="{NAME}">
<meta property="og:image" content="{SITE}/assets/img/og.jpg?v={OG_V}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{NAME}, Software Engineer: CRMs, web and mobile apps">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}/assets/img/og.jpg?v={OG_V}">
<link rel="icon" type="image/svg+xml" href="assets/img/logo.svg?v={LOGO_V}">
<script>document.documentElement.classList.add('js')</script>
<link rel="preload" href="assets/fonts/bricolage-grotesque-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/vendor/bootstrap.min.css">
<link rel="stylesheet" href="assets/css/style.css?v={CSS_V}">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Person","name":"{NAME}","jobTitle":"Full-stack software engineer","worksFor":{{"@type":"Organization","name":"SimpleCode AI"}},"alumniOf":{{"@type":"CollegeOrUniversity","name":"University of Engineering and Technology"}},"url":"{SITE}","sameAs":["{LINKEDIN}","{GITHUB}"]}}</script>
</head>
<body id="top" class="page-{fname.rsplit('.', 1)[0]}">
<a class="skip" href="#main">Skip to content</a>
'''


DL_ICON = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 10.5l5 5 5-5M5 19.5h14"/></svg>'


def cv_button(label='Download CV', extra=''):
    return f'<a class="btn-x btn-line btn-cv{extra}" href="assets/Ali_Hassan_CV.pdf?v={CV_V}" download="Ali_Hassan_CV.pdf" title="Download CV (PDF)" aria-label="{label} (PDF)">{DL_ICON}<span>{label}</span></a>'


def nav(current):
    items = ''.join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a></li>' for h, t in NAV)
    return f'''<header class="site-nav">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="{NAME}, home"><img class="brand-logo" src="assets/img/logo.svg?v={LOGO_V}" width="40" height="40" alt=""><span class="brand-text"><span class="brand-name">{NAME}</span><span class="brand-tag">Software engineer</span></span></a>
    <button class="nav-toggle" aria-label="Menu" aria-expanded="false" aria-controls="nav-panel"><span></span><span></span></button>
    <div class="nav-panel" id="nav-panel">
      <ul class="nav-links">{items}</ul>
      <div class="nav-actions">{cv_button()}<a class="btn-x btn-signal" href="contact.html">Start a project</a></div>
    </div>
  </div>
</header>
<main id="main">
'''


FI = {
    'mail': '<path d="M3 6.5h18v11H3z"/><path d="m3.5 7 8.5 6.5L20.5 7"/>',
    'pin': '<path d="M12 21s-6.5-6-6.5-11a6.5 6.5 0 0 1 13 0c0 5-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>',
    'in': '<rect x="3.5" y="3.5" width="17" height="17" rx="3"/><path d="M8 10.5V16M8 7.8v.1M11.5 16v-3.2a2.2 2.2 0 0 1 4.4 0V16M11.5 10.5V16"/>',
    'up': '<path d="M12 19V5M6 11l6-6 6 6"/>',
}
WA_D = 'M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z'


def wa_icon(size=20):
    """The standard WhatsApp logo, used everywhere the number appears."""
    return f'<svg class="wa-ic" viewBox="0 0 24 24" width="{size}" height="{size}" fill="currentColor" aria-hidden="true"><path d="{WA_D}"/></svg>'


def fi(name):
    return f'<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{FI[name]}</svg>'


def footer(with_cta=True, mobile_cta=True, me=False):
    me_html = (f'<div class="cta-me"><img src="assets/img/ali.jpg?v={PHOTO_V}" width="56" height="56" alt="Ali Hassan" loading="lazy">'
               f'<span><b>Talk to me directly</b><small>Ali Hassan · I reply within one working day</small></span></div>') if me else ''
    cta = f'''<section class="cta-wrap">
  <div class="wrap">
    <div class="cta-card">
      <img class="cta-mark" src="assets/img/logo.svg?v={LOGO_V}" width="48" height="48" alt="" aria-hidden="true">
      <div class="cta-main">
        <p class="eyebrow-x" data-fade>Let's work together</p>
        <h2 class="reveal">{lines('Have a system that', '<em class="hl">needs building?</em>')}</h2>
        <p class="cta-lede" data-fade>Tell me what you need built. I'll come back with questions, a rough plan and a timeline.</p>
        <div class="cta-actions" data-fade>
          <a class="btn-x btn-signal" href="contact.html">Start a project<span aria-hidden="true">{ARROW}</span></a>
          <a class="btn-x btn-line" href="https://wa.me/{WHATSAPP_NUMBER}" target="_blank" rel="noopener">{wa_icon(20)}Chat on WhatsApp</a>
        </div>
      </div>
      <div class="cta-side">{me_html}<ul class="cta-contacts">
        <li><span class="cc-ic">{fi('mail')}</span><span><small>Email</small><a href="mailto:{EMAIL}">{EMAIL}</a></span><button class="cc-copy" type="button" data-copy="{EMAIL}">Copy</button></li>
        <li><span class="cc-ic cc-ic--wa">{wa_icon(20)}</span><span><small>WhatsApp</small><a href="https://wa.me/{WHATSAPP_NUMBER}" target="_blank" rel="noopener">{WHATSAPP_LABEL}</a></span></li>
        <li><span class="cc-ic">{fi('in')}</span><span><small>LinkedIn</small><a href="{LINKEDIN}" target="_blank" rel="noopener">alihassan-dev</a></span></li>
      </ul></div>
    </div>
  </div>
</section>
''' if with_cta else ''
    pages = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)
    # Phones only: a "Start a project" button pinned to the bottom of the screen (every page but Contact).
    sticky = (f'<div class="m-cta"><a class="btn-x btn-signal" href="contact.html">Start a project<span aria-hidden="true">{ARROW}</span></a></div>\n'
              if mobile_cta else '')
    return f'''{cta}</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="sf-top">
      <div class="sf-brand">
        <a class="brand" href="index.html" aria-label="{NAME}, home"><img class="brand-logo" src="assets/img/logo.svg?v={LOGO_V}" width="40" height="40" alt=""><span class="brand-text"><span class="brand-name">{NAME}</span><span class="brand-tag">Software engineer</span></span></a>
        <p>Full-stack engineer building CRMs, web apps and mobile apps for businesses.</p>
      </div>
      <nav class="sf-col" aria-label="Footer"><h3>Pages</h3><ul>{pages}</ul></nav>
      <div class="sf-col"><h3>Find me on</h3><ul>
        <li><a href="{UPWORK}" rel="noopener" target="_blank">Upwork</a></li>
        <li><a href="{LINKEDIN}" rel="noopener" target="_blank">LinkedIn</a></li>
        <li><a href="{GITHUB}" rel="noopener" target="_blank">GitHub</a></li>
      </ul></div>
      <div class="sf-col"><h3>Contact</h3><ul>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><a href="https://wa.me/{WHATSAPP_NUMBER}" rel="noopener" target="_blank">{WHATSAPP_LABEL}</a></li>
      </ul></div>
    </div>
    <div class="sf-bottom">
      <span>&copy; <span data-year>2026</span> {NAME}. All rights reserved.</span>
      <a class="sf-top-btn" href="#top">Back to top{fi('up')}</a>
    </div>
  </div>
</footer>
{sticky}<a class="wa-float li-float" href="{LINKEDIN}" target="_blank" rel="noopener" aria-label="Connect with Ali on LinkedIn"><svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true" fill="#fff"><path d="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56v11.45z"/></svg></a>
<a class="wa-float" href="https://wa.me/{WHATSAPP_NUMBER}?text=Hi%20Ali%2C%20I%20found%20your%20portfolio%20and%20would%20like%20to%20discuss%20a%20project." target="_blank" rel="noopener" aria-label="Chat with Ali on WhatsApp"><svg viewBox="0 0 24 24" width="30" height="30" aria-hidden="true" fill="#fff"><path d="{WA_D}"/></svg></a>
<script src="assets/vendor/gsap.min.js"></script>
<script src="assets/vendor/ScrollTrigger.min.js"></script>
<script src="assets/vendor/bootstrap.bundle.min.js"></script>
<script src="assets/js/main.js?v={JS_V}"></script>
</body>
</html>
'''


def write(fname, html):
    (OUT / fname).write_text(html, encoding='utf-8')


STACK = ['React', 'Next.js', 'TypeScript', 'Vite', 'React Native', 'JavaScript', 'Node.js', 'Express.js', 'Redux', 'TanStack', 'MongoDB', 'PostgreSQL',
         'Tailwind CSS', 'Material UI', 'Firebase', 'AWS', 'Stripe', 'Hyperpay', 'REST APIs', 'Figma', 'GitHub']
marquee_set = ''.join(f'<span>{s}</span>' for s in STACK)

# ---------------- HOME: project cards ----------------
# (anchor, number and category, colour, badge, title, one short line or '', tags, preview)
CARD_COLOURS = {'amber': '255, 181, 71', 'mint': '86, 214, 196', 'blue': '122, 162, 255', 'pink': '255, 122, 182'}
CARDS = [
    ('aimyadvance', '01 · CRM', 'amber', 'AI powered', 'AI My Advance CRM', 'Deals, offers and AI underwriting in one CRM.', ['Next.js', 'TypeScript', 'AI'], 'adv'),
    ('aimyunderwriting', '02 · CRM', 'pink', 'AI powered', 'AI My Underwriting', 'AI-powered underwriting CRM, designed in Figma and coded from scratch.', ['React', 'TypeScript', 'Figma', 'AI'], 'aimu'),
    ('haleemabibi', '03 · Website', 'mint', 'Live', 'Haleema Bibi Foundation', 'Bilingual charity website built from scratch, from domain to SEO.', ['MERN', 'Vercel', 'SEO'], 'haleema'),
    ('playfootball', '04 · Mobile', 'blue', 'Live', 'Playfootball Me', 'Football booking app for iOS and Android, with Hyperpay payments.', ['React Native', 'iOS', 'Android', 'Hyperpay'], 'pf'),
    ('rjlaws', '05 · Mobile', 'blue', 'Live', 'RJ Laws &amp; Sons', 'Cross-platform app built and released on the App Store and Play Store.', ['React Native', 'iOS', 'Android'], 'phone'),
    ('dropshipping', '06 · Automation', 'amber', '', 'Dropshipping automation', 'Keeps products and orders in sync between AliExpress and Walmart.', ['MERN', 'Walmart API', 'AliExpress API'], 'table'),
]
ARROW = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def project_card(i, c):
    anchor, cat, colour, badge, title, line, tags, mock = c
    kind = 'ai' if badge.startswith('AI') else 'live'
    badge_html = f'<span class="pc-badge pc-badge--{kind}">{badge}</span>' if badge else ''
    line_html = f'<p class="pc-desc">{line}</p>' if line else ''
    tag_html = ''.join(f'<li>{t}</li>' for t in tags)
    preview = MOCKS[mock].replace(f' data-id="{mock}"', '')
    return (f'<a class="pcard{" pcard--feat" if i == 0 else ""}" href="projects.html#{anchor}" style="--ac: rgb({CARD_COLOURS[colour]}); --ac-rgb: {CARD_COLOURS[colour]}">'
            f'<span class="pc-spot" aria-hidden="true"></span>'
            f'<div class="pc-preview" aria-hidden="true">{preview}</div>'
            f'<div class="pc-body"><div class="pc-meta"><span class="pc-cat">{cat}</span>{badge_html}</div>'
            f'<h3 class="pc-title">{title}<span class="pc-arrow">{ARROW}</span></h3>{line_html}'
            f'<ul class="pc-tags">{tag_html}</ul></div></a>')


project_cards = ''.join(project_card(i, c) for i, c in enumerate(CARDS))

# Home carousel card: browser-style top bar, big full-bleed screenshot, name and link along the bottom
HOME_CARD_MEDIA = {
    'adv': ('Web app', 'assets/img/aimyadvance/overview.webp'),
    'aimu': ('Web app', 'assets/img/aimyunderwriting/dashboard.webp'),
    'haleema': ('haleemabibifoundation.org', 'assets/img/haleema/home.webp'),
    'pf': ('iOS &amp; Android app', None),
    'phone': ('iOS &amp; Android app', None),
    'table': ('Automation tool', None),
}


def home_card(i, c):
    anchor, cat, colour, badge, title, line, tags, mock = c
    label, img = HOME_CARD_MEDIA[mock]
    kind = 'ai' if badge.startswith('AI') else 'live'
    badge_html = f'<span class="hc-badge hc-badge--{kind}">{badge}</span>' if badge else ''
    if img:
        media = f'<img src="{img}" alt="" loading="lazy" decoding="async">'
        media_cls = 'hc-media hc-media--shot' + (' hc-media--long' if mock == 'haleema' else '')
    else:
        # drawn mock: drop its own fake browser bar, the card already has one
        media = re.sub(r'<div class="mock-bar">.*?</div>', '', MOCKS[mock].replace(f' data-id="{mock}"', ''), count=1)
        media_cls = 'hc-media pc-preview'
    kind_txt = cat.split(' · ')[1]
    num = f'{i + 1:02d}'
    feat = ' hcard--feat' if i == 0 else ''
    return (f'<a class="pcard hcard{feat}" href="projects.html#{anchor}">'
            f'<div class="hc-bar" aria-hidden="true"><i></i><i></i><i></i><span>{label}</span>{badge_html}</div>'
            f'<div class="{media_cls}" aria-hidden="true">{media}'
            f'<span class="hc-view">View project<span>{ARROW}</span></span></div>'
            f'<div class="hc-foot"><div class="hc-name"><small><b>{num}</b>{kind_txt}</small><h3>{title}</h3></div>'
            f'<ul class="hc-stack">{"".join(f"<li>{t}</li>" for t in tags)}</ul></div></a>')

# Home: projects as a carousel (swipe on phones, arrow buttons everywhere, side cards peek in)
CAR_PREV = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M19 12H6M11 6l-6 6 6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
# Home shows three projects (one CRM, one website, one app); the rest are on the Work page
HOME_PICKS = ['aimyadvance', 'haleemabibi', 'playfootball']
HOME_CARDS = [c for c in CARDS if c[0] in HOME_PICKS]
home_grid = ''.join(home_card(i, c) for i, c in enumerate(HOME_CARDS))
SEE_ALL = (f'<a class="pcard hcard hcard--all" href="projects.html"><span class="hc-all-n">{len(CARDS)}</span>'
           f'<span class="hc-all-t">projects in total</span><span class="hc-all-l">CRMs, websites, mobile apps and automation</span>'
           f'<span class="btn-x btn-signal">See all projects<span aria-hidden="true">{ARROW}</span></span></a>')
car_slides = [home_card(i, c) for i, c in enumerate(HOME_CARDS)] + [SEE_ALL]
project_carousel = (
    '<div class="pcar">'
    '<div class="pcar-track" role="region" aria-roledescription="carousel" aria-label="Projects" tabindex="0">'
    + ''.join(f'<div class="pcar-slide" role="group" aria-roledescription="slide" aria-label="{i + 1} of {len(car_slides)}">{c}</div>'
              for i, c in enumerate(car_slides)) +
    '</div>'
    '<div class="pcar-nav">'
    f'<button type="button" class="pcar-btn pcar-prev" aria-label="Previous project">{CAR_PREV}</button>'
    f'<span class="pcar-count" aria-live="polite"><b>1</b> / {len(car_slides)}</span>'
    f'<button type="button" class="pcar-btn pcar-next" aria-label="Next project">{ARROW}</button>'
    '</div></div>')

# ---------------- HOME: service cards ----------------
# Line icons; each draws itself when the card comes into view.
ICONS = {
    'kanban': 'M3 6a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2zM9 4v16M15 4v16M5.5 8h1.5M11.5 8h1.5M17.5 8h1.5',
    'calendar': 'M4 7a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2zM16 3v4M8 3v4M4 11h16M9 16l2 2 4-4',
    'plug': 'M7 12l5 5-1.5 1.5a3.5 3.5 0 0 1-5-5zM17 12l-5-5 1.5-1.5a3.5 3.5 0 0 1 5 5zM3 21l2.5-2.5M18.5 5.5L21 3M10 11l-2 2M13 14l-2 2',
    'phone': 'M6 5a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2zM11 4h2M12 17v.01',
}
# (number, colour, icon, title, one line, tags, proof project anchor, proof label)
SERVICES = [
    ('01', 'amber', 'kanban', 'CRMs and internal tools', 'Pipelines and reports built around your team.', ['Next.js', 'Node'], 'aimyadvance', 'See AI My Advance'),
    ('02', 'mint', 'calendar', 'Booking and payments', 'Bookings, checkout and every record stored.', ['Stripe', 'Hyperpay'], 'playfootball', 'See Playfootball Me'),
    ('03', 'pink', 'plug', 'APIs and automation', 'Connect your tools so manual work disappears.', ['Express.js', 'REST APIs'], 'dropshipping', 'See the dropshipping tool'),
    ('04', 'blue', 'phone', 'iOS and Android apps', 'One codebase, live on both app stores.', ['React Native', 'Firebase'], 'rjlaws', 'See RJ Laws &amp; Sons'),
]
# What each service includes (home page list, keyed by number)
SERVICE_POINTS = {
    '01': ['Deal pipelines and live dashboards', 'Roles so each person sees the right data', 'Reports and exports your team actually uses'],
    '02': ['Slot booking and calendars', 'Card payments with Stripe or Hyperpay', 'Every booking and payment on record'],
    '03': ['Connect the tools you already pay for', 'Scheduled syncs instead of copy and paste', 'Clean REST APIs other apps can use'],
    '04': ['One React Native codebase', 'Sign-in, push notifications and payments', 'Published to the App Store and Google Play'],
}


def service_card(s):
    num, colour, icon, title, line, tags, anchor, proof = s
    tag_html = ''.join(f'<li>{t}</li>' for t in tags)
    svg = (f'<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path pathLength="1" d="{ICONS[icon]}" fill="none" '
           f'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    return (f'<div class="scard" style="--ac: rgb({CARD_COLOURS[colour]}); --ac-rgb: {CARD_COLOURS[colour]}">'
            f'<span class="pc-spot" aria-hidden="true"></span>'
            f'<div class="sc-top"><span class="sc-icon">{svg}</span><span class="sc-num">{num}</span></div>'
            f'<h3 class="sc-title">{title}</h3><p class="sc-desc">{line}</p>'
            f'<ul class="sc-points">{"".join(f"<li>{CHECK}<span>{p}</span></li>" for p in SERVICE_POINTS[num])}</ul>'
            f'<ul class="pc-tags">{tag_html}</ul>'
            f'<a class="sc-proof" href="projects.html#{anchor}">{proof}<span aria-hidden="true">{ARROW}</span></a></div>')



# ---------------- HOME: how I work, habits and stats ----------------
CHECK = '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path pathLength="1" d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
service_cards = ''.join(service_card(s) for s in SERVICES)


def service_row(s):
    """Home: one service as a step on a vertical line, laid out like the About page's experience list."""
    num, colour, icon, title, line, tags, anchor, proof = s
    svg = (f'<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="{ICONS[icon]}" fill="none" '
           f'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    points = ''.join(f'<li>{CHECK}<span>{p}</span></li>' for p in SERVICE_POINTS[num])
    return f'''<li class="svx" data-fade>
  <span class="svx-dot" aria-hidden="true"></span>
  <div class="svx-card">
    <div class="svx-bar"><span class="svx-ic" aria-hidden="true">{svg}</span><span class="svx-num">{num}</span><span class="svx-kind">Service</span></div>
    <div class="svx-body">
      <div class="svx-title"><h3>{title}</h3><p>{line}</p></div>
      <ul class="wk-points svx-points">{points}</ul>
    </div>
    <a class="svx-proof" href="projects.html#{anchor}"><span><small>Example project</small>{proof.replace('See ', '')}</span><span class="svx-proof-go" aria-hidden="true">{ARROW}</span></a>
  </div>
</li>'''


service_rows = ''.join(service_row(s) for s in SERVICES)
HABITS = ['Plan written down', 'Progress shown early', 'Honest about bad ideas']
habit_chips = ''.join(f'<li><span class="hb-check">{CHECK}</span>{h}</li>' for h in HABITS)

ICONS.update({
    'clock': 'M12 3a9 9 0 1 0 0 18a9 9 0 0 0 0-18zM12 7v5l3 2',
    'apps': 'M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h6v6h-6z',
    'done': 'M12 3a9 9 0 1 0 0 18a9 9 0 0 0 0-18zM8.5 12.5l2.5 2.5 4.5-5',
    'parallel': 'M7 20V4M4 7l3-3 3 3M17 4v16M14 17l3 3 3-3',
})
# (number to count to, suffix, label, colour, icon)
STATS = [
    (3, '+', 'Years building production software', 'amber', 'clock'),
    (5, '+', 'Live web and mobile apps', 'mint', 'apps'),
    (4, '', 'Client projects built and handed over', 'blue', 'done'),
    (2, '', 'Projects led in parallel', 'pink', 'parallel'),
]


def stat_card(s):
    n, suffix, label, colour, icon = s
    svg = (f'<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path pathLength="1" d="{ICONS[icon]}" fill="none" '
           f'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    return (f'<div class="stat" style="--ac: rgb({CARD_COLOURS[colour]}); --ac-rgb: {CARD_COLOURS[colour]}">'
            f'<span class="pc-spot" aria-hidden="true"></span><span class="sc-icon">{svg}</span>'
            f'<p class="stat-num"><span data-count="{n}">{n}</span><b>{suffix}</b></p><p class="stat-label">{label}</p></div>')


stat_cards = ''.join(stat_card(s) for s in STATS)

# ---------------- HOME ----------------
home = head(f'{NAME} | Full-stack software engineer for web and mobile apps',
            'Full-stack software engineer and frontend team lead. CRMs and web apps in React, TypeScript and Node, plus React Native mobile apps. 5+ live applications. Available for remote projects.', 'index.html')
home += nav('index.html')
home += f'''<section class="hero">
  <div class="hero-glow"></div>
  <div class="hero-canvas-holder" aria-hidden="true"><canvas></canvas></div>
  <div class="wrap">
    <div class="row"><div class="col-lg-9 col-xl-7">
<p class="avail avail--me" data-fade><b class="av-me" aria-hidden="true"><img src="assets/img/ali.jpg?v={PHOTO_V}" width="28" height="28" alt=""><i></i></b>Available for projects<span>Frontend lead at SimpleCode AI</span></p>
      <h1>{lines('I build the <span class="rot"><span class="rot-w">systems</span></span>', 'businesses run on.')}</h1>
      <p class="lede" data-fade>Full-stack engineer shipping web and mobile apps that work from day one.</p>
      <div class="hero-actions" data-fade>
        <a class="btn-x btn-signal" href="contact.html">Start a project</a>
        <a class="btn-x btn-line" href="projects.html">See the work</a>
      </div>
      <div class="hero-trust" data-fade>
        <ul class="ht-stats">
          <li><b><span data-count="3">3</span><i>+</i></b>years</li>
          <li><b><span data-count="5">5</span><i>+</i></b>live apps</li>
          <li><b><span data-count="4">4</span></b>clients</li>
        </ul>
        <p class="ht-with"><span>Worked with</span><strong>SimpleCode AI</strong><strong>Focusteck</strong><strong>SeeBiz</strong></p>
      </div>
    </div></div>
    <div class="hero-frames" aria-hidden="true">
      <div class="hf hf-crm"><div class="hf-in">
        <div class="hf-bar"><i></i><i></i><i></i><span>AI My Advance</span><b>CRM</b></div>
        <div class="hf-body shot"><img src="assets/img/aimyadvance/overview.webp" alt="" decoding="async"></div>
      </div></div>
      <div class="hf hf-web"><div class="hf-in">
        <div class="hf-bar"><i></i><i></i><i></i><span>Haleema Bibi Foundation</span></div>
        <div class="hf-body shot"><img src="assets/img/haleema/home.webp" alt="" decoding="async"></div>
      </div></div>
      <div class="hf hf-phone"><div class="hf-in">
        <i class="hf-btn hf-btn--a"></i><i class="hf-btn hf-btn--b"></i><i class="hf-btn hf-btn--c"></i>
        <div class="hf-body pf-cycle"><img src="assets/img/playfootball/matches.webp" alt="" decoding="async"><img src="assets/img/playfootball/player-card.webp" alt="" decoding="async"><img src="assets/img/playfootball/welcome.webp" alt="" decoding="async"></div>
        <i class="hf-island"></i>
      </div></div>
    </div>
  </div>
  <div class="marquee marquee--hero" aria-label="Technologies I work with">
    <div class="marquee-track">{marquee_set}{marquee_set}</div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head">
      <h2 class="reveal">{lines('Recent work')}</h2>
      <p data-fade>CRMs, websites and mobile apps, built for real businesses.</p>
      <a class="btn-x btn-line sec-more" href="projects.html" data-fade>View all {len(CARDS)} projects<span aria-hidden="true">{ARROW}</span></a>
    </div>
    <div class="hgrid home-desk">{home_grid}</div>
    {project_carousel}
  </div>
</section>

<section class="section pt-0">
  <div class="wrap">
    <div class="sec-head">
      <h2 class="reveal">{lines('What I can build for you')}</h2>
      <p data-fade>Four things I do best.</p>
      <a class="btn-x btn-line sec-more" href="services.html" data-fade>How I work<span aria-hidden="true">{ARROW}</span></a>
    </div>
    <div class="sgrid home-desk">{service_cards}</div>
    <ol class="svxs">{service_rows}</ol>
    <p class="mt-4 sec-more-m"><a class="link-u" href="services.html">How I work</a></p>
  </div>
</section>

<section class="section pt-0">
  <div class="wrap">
    <div class="proof">
      <div class="proof-head">
        <h2 class="reveal">{lines('Clear scope. <em class="hl">Working software</em> at every milestone.')}</h2>
        <p class="proof-lede" data-fade>I lead the frontend at SimpleCode AI. Your project gets the same habits:</p>
      </div>
      <div class="proof-copy">
        <ul class="habits">{habit_chips}</ul>
        <a class="btn-x btn-line proof-cta" href="about.html">More about me<span aria-hidden="true">{ARROW}</span></a>
      </div>
      <div class="stats">{stat_cards}</div>
    </div>
  </div>
</section>
'''
home += footer(me=True)
write('index.html', home)

# ---------------- WORK ----------------
CHECK = '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
EXT = '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def store_links(play, ios):
    return [(u, t) for u, t in ((play, 'Google Play'), (ios, 'App Store')) if u]


def accent(colour):
    return f'--ac: rgb({CARD_COLOURS[colour]}); --ac-rgb: {CARD_COLOURS[colour]}'


# (id, number, category, colour, badge, title, summary, facts, highlights, stack, mock, links)
WORK = [
    ('aimyadvance', '01', 'CRM · Lending', 'amber', 'AI powered', 'AI My Advance CRM',
     'A lending CRM where every deal moves from submission to funded, with AI help for underwriters.',
     [('Company', 'SimpleCode AI'), ('Role', 'Frontend team lead'), ('App', 'Funder app')],
     ['Deal pipeline, offers and send-to-funder flows',
      'AI suggestions with live feedback in underwriting forms',
      'Template emails with configurable BCC recipients'],
     ['Next.js', 'TypeScript', 'REST APIs', 'AI'], 'adv_case', []),
    ('aimyunderwriting', '02', 'CRM · Underwriting', 'pink', 'AI powered', 'AI My Underwriting',
     'An AI-powered underwriting CRM I designed in Figma and built from a blank page.',
     [('Company', 'SimpleCode AI'), ('Role', 'Sole designer &amp; frontend dev'), ('Today', 'Merged into AI My Advance')],
     ['Every screen designed in Figma',
      'Whole React and TypeScript frontend written from scratch',
      'AI suggestions, scoring and risk notes for each deal'],
     ['React', 'Vite', 'TypeScript', 'Figma', 'AI'], 'aimu_case', []),
    ('haleemabibi', '03', 'Website · Charity', 'mint', 'Live', 'Haleema Bibi Foundation',
     'A bilingual website for an SECP-registered welfare charity in Pakistan.',
     [('Client', 'Freelance'), ('Role', 'Everything, end to end'), ('Languages', 'English &amp; Urdu')],
     ['Design, build, domain, hosting and SEO',
      'Zakat calculator, gallery, donate and 10+ pages',
      'Node.js, Express.js and MongoDB backend'],
     ['React', 'Vite', 'Node.js', 'MongoDB', 'Vercel'], 'haleema_case',
     [('https://www.haleemabibifoundation.org', 'Visit the live site')]),
    ('playfootball', '04', 'Mobile · Booking', 'blue', 'Live', 'Playfootball Me',
     'A football booking app for iOS and Android, with a web portal for venue owners.',
     [('Company', 'Focusteck'), ('Platforms', 'iOS &amp; Android'), ('Payments', 'Hyperpay')],
     ['One React Native codebase, released to both stores',
      'Secure in-app card payments with the Hyperpay SDK',
      'React portal for bookings, availability and payments'],
     ['React Native', 'React', 'Hyperpay', 'AWS', 'Strapi'], 'pf_case', store_links(PLAYFOOTBALL_PLAY, PLAYFOOTBALL_IOS)),
]

# (id, category, colour, title, one line, stack, mock, links)
MORE = [
    ('rjlaws', 'Mobile', 'blue', 'RJ Laws &amp; Sons', 'Cross-platform app released on the App Store and Play Store.',
     ['React Native', 'iOS', 'Android'], 'phone', store_links(RJLAWS_PLAY, RJLAWS_IOS)),
    ('dropshipping', 'Automation', 'amber', 'Dropshipping automation', 'Keeps products and orders in sync between AliExpress and Walmart.',
     ['React', 'Node.js', 'MongoDB', 'APIs'], 'table', []),
    ('inventory', 'Internal tool', 'mint', 'Inventory management', 'Internal web app the team uses to track and manage stock.',
     ['React', 'Node.js'], 'kanban', []),
]


def link_btns(links, cls='wk-links'):
    if not links:
        return ''
    return f'<p class="{cls}">' + ''.join(
        f'<a class="wk-link" href="{u}" target="_blank" rel="noopener">{t}{EXT}</a>' for u, t in links) + '</p>'


def work_case(c):
    id_, num, cat, colour, badge, title, summary, facts, points, stack, mock, links = c
    kind = 'ai' if badge.startswith('AI') else 'live'
    return f'''<article class="wk" id="{id_}" style="{accent(colour)}">
  <div class="wk-text">
    <div class="wk-top"><span class="wk-num">{num}</span><span class="wk-cat">{cat}</span><span class="pc-badge pc-badge--{kind}">{badge}</span></div>
    <h2>{title}</h2>
    <p class="wk-sum">{summary}</p>
    <ul class="wk-facts">{''.join(f'<li><span>{k}</span><b>{v}</b></li>' for k, v in facts)}</ul>
    <ul class="wk-points">{''.join(f'<li>{CHECK}<span>{p}</span></li>' for p in points)}</ul>
    <ul class="wk-stack">{''.join(f'<li>{t}</li>' for t in stack)}</ul>
    {link_btns(links)}
  </div>
  <div class="wk-visual">{MOCKS[mock].replace(' data-id="' + mock + '"', '')}</div>
</article>
'''


def more_card(c):
    id_, cat, colour, title, line, stack, mock, links = c
    return f'''<article class="mcard" id="{id_}" style="{accent(colour)}">
  <div class="mcard-prev" aria-hidden="true">{MOCKS[mock].replace(' data-id="' + mock + '"', '')}</div>
  <div class="mcard-body"><span class="wk-cat">{cat}</span><h3>{title}</h3><p>{line}</p>
  <ul class="wk-stack">{''.join(f'<li>{t}</li>' for t in stack)}</ul>{link_btns(links)}</div>
</article>
'''


index = ''.join(f'<li><a href="#{c[0]}" style="{accent(c[3])}"><i>{c[1]}</i>{c[5]}</a></li>' for c in WORK) + \
        '<li><a href="#more" class="wk-index-more"><i>+3</i>More projects</a></li>'

work = head(f'Work | {NAME}', 'Selected projects: AI My Advance CRM, AI My Underwriting, Haleema Bibi Welfare Foundation, Playfootball Me, RJ Laws & Sons, a dropshipping automation tool and an inventory management system.', 'projects.html')
work += nav('projects.html')
work += f'''<section class="page-head page-head--work"><div class="wrap">
  <h1>{lines('Live apps, on the web', 'and in the stores.')}</h1>
  <p class="lede" data-fade>Seven projects, from AI-powered CRMs to apps live on both stores.</p>
  <ul class="wk-index" data-fade>{index}</ul>
</div></section>
<section class="wk-list"><div class="wrap">
{''.join(work_case(c) for c in WORK)}
  <div class="wk-more" id="more">
    <div class="wk-more-head"><h2>More projects</h2><p>Smaller builds from my time at Focusteck.</p></div>
    <div class="mgrid">{''.join(more_card(c) for c in MORE)}</div>
  </div>
  <p class="wk-note">Some names and figures are withheld under client agreements. Happy to walk you through any of these on a call.</p>
</div></section>
'''
work += footer()
write('projects.html', work)

# ---------------- ABOUT ----------------
def ico(d, size=18):
    return (f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" aria-hidden="true"><path d="{d}" fill="none" stroke="currentColor" '
            f'stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>')


AB_ICONS = {
    'pin': 'M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21zM12 12a2.5 2.5 0 1 0 0-5a2.5 2.5 0 0 0 0 5z',
    'globe': 'M12 3a9 9 0 1 0 0 18a9 9 0 0 0 0-18zM3 12h18M12 3c2.5 2.7 3.6 5.7 3.6 9s-1.1 6.3-3.6 9c-2.5-2.7-3.6-5.7-3.6-9S9.5 5.7 12 3z',
    'cap': 'M2 9l10-5 10 5-10 5zM6 11v5c0 1.5 2.7 3 6 3s6-1.5 6-3v-5M22 9v6',
    'note': 'M6 3h9l4 4v14H6zM14 3v5h5M9 13h7M9 17h5',
    'eye': 'M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12zM12 15a3 3 0 1 0 0-6a3 3 0 0 0 0 6z',
    'flag': 'M12 3.5l9 16H3zM12 10v4.2M12 17.2v.01',
}

# (company, role, dates, colour, current, highlights)
EXPERIENCE = [
    ('SimpleCode AI', 'Software Engineer &amp; Frontend Team Lead', 'Sep 2025 – Present · Remote', 'amber', True,
     ['Lead the frontend and manage two projects in parallel',
      'Designed and built the AI My Underwriting frontend from scratch',
      'Built the AI suggestion features in the AI My Advance funder app']),
    ('Focusteck', 'Software Engineer', 'Oct 2023 – Aug 2025', 'blue', False,
     ['Built 3–4 React Native apps, including Playfootball Me and RJ Laws &amp; Sons',
      'Full-stack React tools: dropshipping automation and inventory management',
      'In-app card payments with the Hyperpay Mobile SDK']),
    ('SeeBiz', 'Software Engineer Trainee', 'Jul 2023 – Sep 2023', 'mint', False,
     ['Frontend and backend logic, JavaScript problem-solving',
      'Turned designs into pixel-perfect interfaces']),
    ('DEV&amp;MARK', 'Frontend Intern', 'May 2022 – Jul 2022', 'pink', False,
     ['Turned PSD and image designs into responsive landing pages',
      'Worked night shifts alongside full-time university']),
]

# (group, colour, items)
SKILLS = [
    ('Frontend &amp; mobile', 'amber', ['React', 'Next.js', 'TypeScript', 'React Native', 'Vite', 'Redux', 'TanStack', 'Material UI', 'Tailwind CSS']),
    ('Backend &amp; data', 'mint', ['Node.js', 'Express.js', 'MongoDB', 'PostgreSQL', 'Sequelize', 'REST APIs']),
    ('Deploy &amp; cloud', 'blue', ['Production deploys', 'AWS', 'Firebase', 'Google Cloud', 'Domains &amp; SSL']),
    ('Design &amp; tools', 'pink', ['Figma to UI', 'Android Studio', 'Xcode', 'GitHub']),
    ('Languages', 'mint', ['JavaScript', 'TypeScript', 'HTML', 'CSS']),
    ('Practice', 'amber', ['Team leadership', 'Code review', 'Stripe &amp; Hyperpay', 'App Store &amp; Play Store releases']),
]

HOW = [('note', 'amber', 'I write things down', 'A short summary after every call, so nothing depends on memory.'),
       ('eye', 'mint', 'I show work early', 'A staging link as soon as there is something to click.'),
       ('flag', 'pink', 'I flag bad ideas', 'If something will cost you later, I say so now.')]


def exp_item(e):
    company, role, dates, colour, current, points = e
    now = '<span class="pc-badge pc-badge--live">Now</span>' if current else ''
    return f'''<li class="xp" style="{accent(colour)}">
  <span class="xp-dot" aria-hidden="true"></span>
  <div class="xp-card">
    <div class="xp-head"><div><h3>{company}{now}</h3><p class="xp-role">{role}</p></div><span class="xp-date">{dates}</span></div>
    <ul class="wk-points">{''.join(f'<li>{CHECK}<span>{p}</span></li>' for p in points)}</ul>
  </div>
</li>'''


skill_cards = ''.join(
    f'<div class="skc" style="{accent(c)}"><h3>{g}</h3><ul class="wk-stack">{"".join(f"<li>{i}</li>" for i in items)}</ul></div>'
    for g, c, items in SKILLS)
how_cards = ''.join(
    f'<li class="how" style="{accent(c)}"><span class="how-ic">{ico(AB_ICONS[i], 20)}</span><h3>{t}</h3><p>{d}</p></li>'
    for i, c, t, d in HOW)

# Animated tech orbit for the middle of the About hero (wide screens only).
ORBIT_INNER = [('React', 'blue'), ('TypeScript', 'amber'), ('Node.js', 'mint')]
ORBIT_OUTER = [('Next.js', 'pink'), ('React Native', 'blue'), ('MongoDB', 'mint'), ('Figma', 'pink'), ('AWS', 'amber')]


def orbit_ring(items, cls):
    step = 360 / len(items)
    return (f'<div class="ob-ring {cls}">' + ''.join(
        f'<span style="--a: {i * step:.0f}deg; {accent(c)}"><b><i>{t}</i></b></span>' for i, (t, c) in enumerate(items)) + '</div>')


orbit = ('<div class="ab-orbit" aria-hidden="true"><div class="ob-glow"></div>'
         + orbit_ring(ORBIT_OUTER, 'ob-ring--outer') + orbit_ring(ORBIT_INNER, 'ob-ring--inner')
         + '<div class="ob-core"><svg viewBox="0 0 24 24" width="34" height="34"><path d="M8 7l-5 5 5 5M16 7l5 5-5 5M13.5 5l-3 14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></div></div>')

about = head(f'About | {NAME}', 'Full-stack software engineer and frontend team lead with 3+ years of experience in React, React Native and Node. Computer Science graduate of UET.', 'about.html')
about += nav('about.html')
about += f'''<section class="page-head ab-hero"><div class="wrap">
  <div class="ab-grid">
    <div class="ab-intro">
      <p class="avail" data-fade><i aria-hidden="true"></i>Available for projects<span>Frontend lead at SimpleCode AI</span></p>
      <h1>{lines('Hello, I&rsquo;m Ali.')}</h1>
      <p class="lede" data-fade>A full-stack engineer building the web and mobile apps businesses run on.</p>
      <p class="ab-sub" data-fade>3+ years shipping React and React Native to production. I lead a frontend team by day and take on client projects of my own.</p>
      <ul class="ab-chips" data-fade>
        <li>{ico(AB_ICONS['globe'])}Remote, worldwide</li>
      </ul>
      <p class="ab-cta" data-fade><a class="btn-x btn-signal" href="contact.html">Start a project</a><a class="btn-x btn-line" href="projects.html">See my work</a></p>
    </div>
    {orbit}
    <figure class="ab-photo" data-fade>
      <img src="assets/img/ali.jpg?v={PHOTO_V}" width="720" height="900" alt="Portrait of Ali Hassan" loading="eager">
      <figcaption><b>Ali Hassan</b><span>Software engineer</span></figcaption>
    </figure>
  </div>
</div></section>
<section class="section--tight pt-0"><div class="wrap">
  <div class="stats stats--row">{stat_cards}</div>
</div></section>
<section class="section" id="experience"><div class="wrap">
  <div class="sec-head"><h2 class="reveal">{lines('Experience')}</h2><p data-fade>Where I have worked, most recent first.</p></div>
  <ol class="xps">{''.join(exp_item(e) for e in EXPERIENCE)}</ol>
  <p class="xps-cv" data-fade>{cv_button('Download full CV')}</p>
</div></section>
<section class="section pt-0"><div class="wrap">
  <div class="ab-two">
    <div>
      <div class="sec-head"><h2 class="reveal">{lines('Education')}</h2><p></p></div>
      <div class="edu" style="{accent('blue')}">
        <span class="how-ic">{ico(AB_ICONS['cap'], 22)}</span>
        <h3>BSc Computer Science</h3>
        <p>University of Engineering and Technology</p>
        <ul class="wk-stack"><li>2019 – 2023</li><li>GPA 3.19 / 4.0</li></ul>
      </div>
    </div>
    <div>
      <div class="sec-head"><h2 class="reveal">{lines('How I work')}</h2><p></p></div>
      <ul class="hows">{how_cards}</ul>
    </div>
  </div>
</div></section>
<section class="section pt-0" id="skills"><div class="wrap">
  <div class="sec-head"><h2 class="reveal">{lines('What I work with')}</h2><p data-fade>The tools I use most, grouped by what they are for.</p></div>
  <div class="skcs">{skill_cards}</div>
</div></section>
'''
about += footer()
write('about.html', about)

# ---------------- SERVICES ----------------
SV_ICONS = {
    'kanban': 'M3 6a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2zM9 4v16M15 4v16',
    'calendar': 'M4 7a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2zM16 3v4M8 3v4M4 11h16M9 16l2 2 4-4',
    'plug': 'M7 12l5 5-1.5 1.5a3.5 3.5 0 0 1-5-5zM17 12l-5-5 1.5-1.5a3.5 3.5 0 0 1 5 5zM3 21l2.5-2.5M18.5 5.5L21 3M10 11l-2 2M13 14l-2 2',
    'phone': 'M6 5a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2zM11 4h2M12 17v.01',
    'web': 'M3 6a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2zM3 9h18M6.5 6.5h.01M9 6.5h.01M8 13h8M8 16h5',
    'cloud': 'M7 18a4 4 0 0 1-.6-7.96A6 6 0 0 1 18 9.5a4.25 4.25 0 0 1-.5 8.5zM12 11.5v5M9.6 13.8L12 11.5l2.4 2.3',
    'tag': 'M3 12V4h8l10 10-8 8zM7.5 7.5h.01',
    'link': 'M10 14a4 4 0 0 0 5.66 0l3-3a4 4 0 0 0-5.66-5.66l-1 1M14 10a4 4 0 0 0-5.66 0l-3 3a4 4 0 0 0 5.66 5.66l1-1',
    'key': 'M14 10a4 4 0 1 0-3.5 3.97L9 15.5V18h2.5v2.5H14l.5-.5v-2.5l1.6-1.6A4 4 0 0 0 14 10zM15.5 8.5h.01',
}

# (number, colour, icon, title, one line, stack, proof anchor, proof label)
SV = [
    ('01', 'amber', 'kanban', 'CRMs &amp; web apps', 'Pipelines, records, roles and reports shaped around your team, with AI where it helps.',
     ['React', 'Next.js', 'TypeScript', 'Node.js', 'PostgreSQL'], 'aimyadvance', 'See AI My Advance'),
    ('02', 'mint', 'calendar', 'Booking &amp; payments', 'Customers book and pay in the app. You run it all from one portal.',
     ['React Native', 'Stripe', 'Hyperpay'], 'playfootball', 'See Playfootball Me'),
    ('03', 'pink', 'plug', 'APIs &amp; automation', 'Connect your tools so orders, products and data sync on their own.',
     ['Node.js', 'Express.js', 'REST APIs', 'AWS'], 'dropshipping', 'See the dropshipping tool'),
    ('04', 'blue', 'phone', 'iOS &amp; Android apps', 'One React Native codebase, released to both app stores for you.',
     ['React Native', 'Firebase', 'Xcode'], 'rjlaws', 'See RJ Laws &amp; Sons'),
    ('05', 'mint', 'web', 'Websites &amp; landing pages', 'Fast, responsive pages built pixel-perfect from your designs.',
     ['Figma', 'Next.js', 'Tailwind CSS'], 'haleemabibi', 'See Haleema Bibi Foundation'),
    ('06', 'amber', 'cloud', 'Deployment &amp; going live', 'Hosting, domain, SSL and an end-to-end test once it is live.',
     ['AWS', 'Firebase', 'Google Cloud'], '', ''),
]

PROMISES = [('tag', 'amber', 'Fixed price per milestone'), ('link', 'mint', 'Staging link at every step'), ('key', 'blue', 'You own the code')]

STEPS = [('amber', 'Brief', 'A call and a one-page scope: what it does and what done looks like.'),
         ('mint', 'Plan', 'Milestones, a price for each and a delivery date, agreed up front.'),
         ('blue', 'Build', 'A staging link at every milestone, so changes stay cheap.'),
         ('pink', 'Launch', 'I deploy, test the full flow and hand over a short guide.')]

faq = [('How do you price a project?', 'Defined scope is a fixed price, split into milestones you approve one at a time. Open-ended work is hourly. Either way you get the number before I start.'),
       ('What do you need from me to start?', 'A short description of what it should do, who will use it, and any examples you like. Send a domain, brand files or an existing site if you have them.'),
       ('Can you work on an existing codebase?', 'Yes. I read it first, tell you what I find, and agree what to change before touching anything.'),
       ('When can we talk?', 'I work remotely on UTC+5. Most updates are written, and I schedule calls at times that suit your timezone.'),
       ('Who owns the code?', 'You own what you pay for: the repository, deployment details and a short handover guide.')]
acc = ''.join(f'''<div class="accordion-item"><h3 class="accordion-header"><button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#f{i}" aria-expanded="false" aria-controls="f{i}">{q}</button></h3>
<div id="f{i}" class="accordion-collapse collapse" data-bs-parent="#faq"><div class="accordion-body">{a}</div></div></div>''' for i, (q, a) in enumerate(faq))


def sv_card(s):
    num, colour, icon, title, line, stack, anchor, label = s
    proof = (f'<a class="sv-proof" href="projects.html#{anchor}">{label}{ARROW}</a>' if anchor
             else '<span class="sv-proof sv-proof--none">Included with every build</span>')
    return f'''<article class="sv" style="{accent(colour)}">
  <div class="sv-top"><span class="how-ic">{ico(SV_ICONS[icon], 22)}</span><span class="sv-num">{num}</span></div>
  <h2>{title}</h2>
  <p>{line}</p>
  <ul class="wk-stack">{''.join(f'<li>{t}</li>' for t in stack)}</ul>
  {proof}
</article>'''


promise_chips = ''.join(f'<li style="{accent(c)}">{ico(SV_ICONS[i], 16)}{t}</li>' for i, c, t in PROMISES)
step_items = ''.join(f'<li style="{accent(c)}"><span class="pr-num">{n}</span><h3>{t}</h3><p>{d}</p></li>'
                     for n, (c, t, d) in enumerate(STEPS, 1))

services = head(f'Services | {NAME}', 'Custom CRMs and web apps, booking and payment systems, API integrations and mobile apps for iOS and Android. How I price and run projects.', 'services.html')
services += nav('services.html')
services += f'''<section class="page-head page-head--work"><div class="wrap">
  <h1>{lines('What I build,', 'and how.')}</h1>
  <p class="lede" data-fade>Software for small teams and growing businesses, delivered in milestones you can see.</p>
  <ul class="sv-promises" data-fade>{promise_chips}</ul>
</div></section>
<section class="pb-5"><div class="wrap">
  <div class="svs">{''.join(sv_card(s) for s in SV)}</div>
</div></section>
<section class="section"><div class="wrap">
  <div class="sec-head"><h2 class="reveal">{lines('How a project runs')}</h2><p data-fade>Four steps, in this order.</p></div>
  <ol class="process">{step_items}</ol>
</div></section>
<section class="section pt-0"><div class="wrap">
  <div class="faq-grid">
    <div class="faq-side">
      <div class="sec-head"><h2 class="reveal">{lines('Questions people ask')}</h2><p></p></div>
      <div class="faq-ask">
        <h3>Still wondering about something?</h3>
        <p>Send me a message and I will answer it directly.</p>
        <a class="btn-x btn-line" href="https://wa.me/{WHATSAPP_NUMBER}" target="_blank" rel="noopener">{wa_icon(20)}Ask on WhatsApp</a>
      </div>
    </div>
    <div class="accordion faq-list" id="faq">{acc}</div>
  </div>
</div></section>
'''
services += footer()
write('services.html', services)

# ---------------- CONTACT ----------------
CT_ICONS = {
    'mail': 'M3 6.5h18v11H3zM3.5 7l8.5 6.5L20.5 7',
    'in': 'M4 4h16v16H4zM8 10.5V16M8 7.8v.1M11.5 16v-3.2a2.2 2.2 0 0 1 4.4 0V16M11.5 10.5V16',
    'bag': 'M4 8h16v11H4zM9 8V5h6v3M4 13h16',
    'git': 'M9 19c-4.3 1.4-4.3-2.5-6-3m12 5v-3.5c0-1 .1-1.4-.5-2 2.8-.3 5.5-1.4 5.5-6a4.6 4.6 0 0 0-1.3-3.2 4.2 4.2 0 0 0-.1-3.2s-1.1-.3-3.5 1.3a12.3 12.3 0 0 0-6.2 0C6.5 2.8 5.4 3.1 5.4 3.1a4.2 4.2 0 0 0-.1 3.2A4.6 4.6 0 0 0 4 9.5c0 4.6 2.7 5.7 5.5 6-.6.6-.6 1.2-.5 2V21',
    'clock': 'M12 3a9 9 0 1 0 0 18a9 9 0 0 0 0-18zM12 7v5l3 2',
}
NEXT = [('amber', 'I reply', 'Within one working day, with any questions.'),
        ('mint', 'We talk', 'A short call at a time that suits you.'),
        ('blue', 'You get a plan', 'Written scope, milestones and a price.')]

ct_links = ''.join(
    f'<a class="ct-link" href="{u}" target="_blank" rel="noopener" style="{accent(c)}"><span class="how-ic">{ico(CT_ICONS[i], 20)}</span><span><small>{k}</small>{v}</span></a>'
    for i, c, k, v, u in [('in', 'blue', 'LinkedIn', 'alihassan-dev', LINKEDIN), ('bag', 'mint', 'Upwork', 'View profile', UPWORK), ('git', 'pink', 'GitHub', 'See code', GITHUB)])
next_items = ''.join(f'<li style="{accent(c)}"><span class="pr-num">{n}</span><div><h3>{t}</h3><p>{d}</p></div></li>'
                     for n, (c, t, d) in enumerate(NEXT, 1))

contact = head(f'Contact | {NAME}', 'Tell me about your project. I reply within one working day.', 'contact.html')
contact += nav('contact.html')
contact += f'''<section class="page-head page-head--work"><div class="wrap">
  <p class="avail" data-fade><i aria-hidden="true"></i>Available for projects<span>Replies within one working day</span></p>
  <h1>{lines('Tell me what you', 'need built.')}</h1>
  <p class="lede" data-fade>A few lines is enough. Use the form, or reach me directly.</p>
</div></section>
<section class="pb-5"><div class="wrap"><div class="ct-grid">
  <div class="ct-card ct-form">
    <div class="ct-card-head"><h2>Project details</h2><span class="req-note"><span class="req">*</span> Required</span></div>
    <form id="contact-form" action="https://api.web3forms.com/submit" method="post" data-email="{EMAIL}" novalidate>
      <input type="hidden" name="access_key" value="{FORM_KEY}">
      <input type="hidden" name="subject" value="New project enquiry from the portfolio">
      <input type="checkbox" name="botcheck" class="d-none" tabindex="-1" autocomplete="off">
      <fieldset class="ct-fields"><div class="row g-3">
        <div class="col-md-6 field"><label for="name">Your name<span class="req" aria-hidden="true">*</span></label><input class="form-control" id="name" name="name" autocomplete="name" placeholder="Jane Smith" required></div>
        <div class="col-md-6 field"><label for="email">Email<span class="req" aria-hidden="true">*</span></label><input class="form-control" id="email" name="email" type="email" autocomplete="email" placeholder="jane@company.com" required></div>
        <div class="col-md-6 field"><label for="type">Project type</label>
          <select class="form-select" id="type" name="type"><option>CRM or web app</option><option>Booking and payments</option><option>API integration or automation</option><option>Mobile app</option><option>Website</option><option>Something else</option></select></div>
        <div class="col-md-6 field"><label for="budget">Budget</label>
          <select class="form-select" id="budget" name="budget"><option>Not sure yet</option><option>Under $1,000</option><option>$1,000 to $5,000</option><option>$5,000 to $15,000</option><option>$15,000 or more</option></select></div>
        <div class="col-12 field"><label for="message">About the project<span class="req" aria-hidden="true">*</span></label><textarea class="form-control" id="message" name="message" rows="6" placeholder="What should it do, and who will use it?" required></textarea></div>
      </div></fieldset>
      <div class="ct-submit"><button class="btn-x btn-signal btn-send" type="submit"><span class="btn-spin" aria-hidden="true"></span><span class="btn-label">Send message</span>{ARROW}</button><span>Replies within one working day</span></div>
      <p class="form-msg" role="status" aria-live="polite"></p>
    </form>
  </div>
  <aside class="ct-side">
    <a class="ct-wa" href="https://wa.me/{WHATSAPP_NUMBER}" target="_blank" rel="noopener">
      <span class="ct-wa-ic">{wa_icon(26)}</span>
      <span><small>Prefer to chat?</small><b>Chat on WhatsApp</b><em>{WHATSAPP_LABEL}</em></span>
    </a>
    <div class="ct-card ct-mail" style="{accent('amber')}">
      <span class="how-ic">{ico(CT_ICONS['mail'], 20)}</span>
      <span class="ct-mail-txt"><small>Email</small><a href="mailto:{EMAIL}">{EMAIL}</a></span>
      <button class="cc-copy" type="button" data-copy="{EMAIL}">Copy</button>
    </div>
    <div class="ct-links">{ct_links}</div>
    <div class="ct-card ct-time" style="{accent('mint')}">
      <span class="how-ic">{ico(CT_ICONS['clock'], 20)}</span>
      <span><small>My local time · UTC+5</small><b data-local-time>Remote, worldwide</b></span>
    </div>
  </aside>
</div></div></section>
<section class="section pt-0"><div class="wrap">
  <div class="sec-head"><h2 class="reveal">{lines('What happens next')}</h2><p></p></div>
  <ol class="ct-next">{next_items}</ol>
</div></section>
'''
contact += footer(with_cta=False, mobile_cta=False)
write('contact.html', contact)
print('built', [p[0] for p in PAGES])
