#!/usr/bin/env python3
"""Builds the static pages of ezraanderson.org from site.config.json.
Any config value still holding a {{TOKEN}} counts as missing, and the part of the page that needs it is left out."""
import json, datetime, html, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cfg = json.load(open(os.path.join(ROOT, "site.config.json")))
F = cfg["flags"]
def has(v): return bool(v) and "{{" not in str(v)
E = html.escape
SITE = "https://ezraanderson.org"
NAME = cfg["displayName"]
MIN = cfg["callMinutes"]
CSS = open(os.path.join(ROOT, "assets/css/site.css")).read()
CSS = re.sub(r"/\*.*?\*/", "", CSS)
CSS = re.sub(r"\s*\n\s*", "", CSS)
BUILD_DATE = datetime.date.today().isoformat()

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
def ico(path): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg>'
I_PHONE = ico('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>')
I_CHECK = ico('<path d="M20 6 9 17l-5-5"/>')
I_DOC = ico('<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M9 13h6M9 17h6"/>')
I_HOME = ico('<path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/>')
I_COIN = ico('<circle cx="12" cy="12" r="9"/><path d="M15 9.5c-.5-1-1.6-1.5-3-1.5-1.7 0-3 .9-3 2s1 1.7 3 2 3 .9 3 2-1.3 2-3 2c-1.4 0-2.5-.5-3-1.5M12 6v2M12 16v2"/>')
I_CLOUD = ico('<path d="M17.5 19H9a7 7 0 1 1 6.7-9h1.8a4.5 4.5 0 0 1 0 9z"/>')

def head(title, desc, path, robots="index,follow", extra=""):
    url = SITE + path
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0d1410">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{E(NAME)}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Sell fiber door to door this summer. Book a 10-minute call with Ezra Anderson-Wyche.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(desc)}">
<meta name="twitter:image" content="{SITE}/og-image.png">
<link rel="preload" href="/assets/fonts/dmsans-var-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/oswald-600-latin.woff2" as="font" type="font/woff2" crossorigin>
{extra}<style>{CSS}</style>
</head>
'''

def header(cta=True, nav=True, home=False):
    p = "" if home else "/"
    links = f'<nav class="nav" aria-label="Main"><a href="{p}#how">How it works</a><a href="{p}#pay">Pay</a><a href="{p}#faq">FAQ</a></nav>' if nav else ""
    btn = (f'<a class="btn btn-sm" href="/book/" data-cta="header"><span class="label-long">Book a {MIN}-min call</span><span class="label-short">Book a call</span></a>') if cta else ""
    return f'''<body{' class="has-sticky"' if home else ''}>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap"><a class="brand" href="/">{E(NAME)}</a><div class="head-right">{links}{btn}</div></div></header>
'''

def footer(scripts=("/assets/js/site.js",)):
    contact = []
    if has(cfg["email"]): contact.append(f'<li><a href="mailto:{E(cfg["email"])}">Contact</a></li>')
    if has(cfg["phone"]): contact.append(f'<li><a href="tel:{E(cfg["phone"])}">{E(cfg["phone"])}</a></li>')
    if has(cfg["instagram"]): contact.append(f'<li><a href="{E(cfg["instagram"])}" rel="noopener">Instagram</a></li>')
    if has(cfg["tiktok"]): contact.append(f'<li><a href="{E(cfg["tiktok"])}" rel="noopener">TikTok</a></li>')
    disc = f'<p class="small" style="width:100%;margin:0">{E(cfg["cspireFooterDisclosure"])}</p>' if has(cfg["cspireFooterDisclosure"]) else ""
    js = "".join(f'<script src="{s}" defer></script>' for s in scripts)
    return f'''<footer class="site-footer"><div class="wrap"><span>&copy; <span id="year">{datetime.date.today().year}</span> {E(NAME)} · The Winning Team</span>
<ul><li><a href="/privacy/">Privacy</a></li><li><a href="/sms-terms/">Call &amp; text terms</a></li><li><a href="/earnings-disclaimer/">Earnings disclaimer</a></li>{"".join(contact)}</ul>{disc}</div></footer>
{js}
</body>
</html>
'''

def cta(loc, size="btn-lg", micro=True, attr=""):
    m = f'<p class="micro">{MIN} minutes · I call you · No resume, no pressure</p>' if micro else ""
    return f'<div class="cta-block"><a class="btn {size}" href="/book/" data-cta="{loc}"{attr}>Book a {MIN}-min call {ARROW}</a>{m}</div>'

# ---------- FAQ data (only items whose answers use facts we have) ----------
faqs = [
  ("Is this legit?", "You'd sell C Spire fiber internet to homeowners, door to door. Ask me anything on the call, including how I'm connected to C Spire."),
  ("Do I need experience?", "No experience is needed. I train you, and what matters is that you're coachable and willing to talk to people."),
  ("Is it commission-only?", "Pay is commission-based: you're paid on what you sell. I'll walk you through exactly how it works on the call."),
  ("What do I need to start?", "You need to be 18 or older. We'll talk about transportation, availability and anything else on the call."),
  ("What happens on the call?", f"It's {MIN} minutes. I call the number you give me. I'll ask what you're looking for, tell you honestly what the job is, and answer questions. If it's a fit, we set up the next step. If not, I'll say so."),
]
if F.get("showOtherPaths"):
  faqs.append(("Do you only sell fiber?", "This page is about the C Spire fiber team for summer 2027. The Winning Team also works with pest control, high-ticket B2B and insurance sales; ask me on the call."))
faqs.append(("What if I can't make my call time?", "Use the reschedule link in your confirmation email. No problem, just move it."))

def home():
    region = f' · {E(cfg["cityRegion"])}' if has(cfg["cityRegion"]) else ""
    ld = {"@context":"https://schema.org","@graph":[
        {"@type":"WebSite","name":NAME,"url":SITE+"/"},
        {"@type":"Person","name":NAME,"url":SITE+"/","image":SITE+"/assets/img/ezra-hero-800.jpg","worksFor":{"@type":"Organization","name":"The Winning Team"},
         **({"sameAs":[u for u in (cfg["instagram"],cfg["tiktok"]) if has(u)]} if any(has(u) for u in (cfg["instagram"],cfg["tiktok"])) else {})},
        {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}]}
    extra = ('<link rel="preload" as="image" href="/assets/img/ezra-hero-800.webp" imagesrcset="/assets/img/ezra-hero-800.webp 800w, /assets/img/ezra-hero-1200.webp 1200w" imagesizes="(min-width:900px) 40vw, 92vw" fetchpriority="high">\n'
             f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n')
    faq_html = "".join(f'<details{" open" if i==0 else ""}><summary>{E(q)}</summary><p>{E(a)}</p></details>' for i,(q,a) in enumerate(faqs))
    return head(f"Fiber Sales Jobs, Summer 2027 | {NAME}",
                "Join my door-to-door fiber sales team for summer 2027. Commission-based pay, training, honest answers. Book a 10-minute call with me.",
                "/", extra=extra) + header(home=True) + f'''<main id="main">
<section class="hero" id="top" aria-labelledby="hero-h"><div class="wrap hero-grid">
<div class="hero-copy">
<p class="eyebrow">Now hiring · Summer 2027{region}</p>
<h1 id="hero-h">Sell fiber door to door this summer. <span class="accent">Get paid on what you sell.</span></h1>
<p class="lead">I'm Ezra. I'm building a team to sell C Spire fiber for summer 2027, with training and commission pay. Book a {MIN}-minute call and we'll see if it's a fit.</p>
{cta("hero", attr=' data-hero-cta')}
<a class="text-link" href="#how">See how it works &darr;</a>
<ul class="trust"><li>{I_PHONE}Real person, real calls</li><li>{I_COIN}Straight answers on pay</li><li>{I_DOC}No resume needed</li></ul>
</div>
<figure class="portrait"><picture><source type="image/webp" srcset="/assets/img/ezra-hero-800.webp 800w, /assets/img/ezra-hero-1200.webp 1200w" sizes="(min-width:900px) 40vw, 92vw"><img src="/assets/img/ezra-hero-800.jpg" width="800" height="1000" alt="Portrait of Ezra Anderson-Wyche" fetchpriority="high" decoding="async"></picture><figcaption>Ezra Anderson-Wyche, The Winning Team</figcaption></figure>
</div></section>
<div class="proof" aria-label="About this team"><div class="wrap"><ul><li>Sales team led by Ezra Anderson-Wyche</li><li>Selling C Spire fiber internet</li><li>Hiring for summer 2027</li></ul></div></div>
<section class="band cream" id="how" aria-labelledby="how-h"><div class="wrap">
<div class="sec-head"><p class="eyebrow">The job</p><h2 id="how-h">What the job actually is.</h2><p class="lead">Door-to-door fiber sales is real work. Here's the straight version before you spend any time on it.</p></div>
<div class="cards">
<article class="card"><div class="ico">{I_HOME}</div><h3>The work</h3><p>You knock on doors in a set area, talk with homeowners about fiber internet, and help them decide if it's right for them. Hours, territory and training: I'll go through all of it on the call.</p></article>
<article class="card"><div class="ico">{I_COIN}</div><h3>The pay</h3><p>Pay is commission-based: you're paid on what you sell. <a href="#pay">See how pay works below.</a></p></article>
<article class="card"><div class="ico">{I_CLOUD}</div><h3>The reality</h3><p>Expect a lot of "no." You'll deal with weather, long days on your feet, and a ramp-up period before sales come steady.</p></article>
</div>
<p class="filter">This probably isn't for you if you need a guaranteed paycheck every week, or you don't want to talk to strangers.</p>
</div></section>
<section class="band" id="pay" aria-labelledby="pay-h"><div class="wrap">
<div class="sec-head"><p class="eyebrow">Pay</p><h2 id="pay-h">How you get paid.</h2><p class="lead">Straight answer, because this is the first thing people want to know.</p></div>
<p class="pay-statement">Pay is commission-based. You earn when you make sales.</p>
<p>Commission per sale, bonuses, when you're paid and any costs you cover: <a class="text-link" href="/book/" data-cta="pay">ask me on the call</a> and I'll walk you through the full breakdown.</p>
<p class="disclaimer">Results vary. Pay depends on your sales. <a href="/earnings-disclaimer/">Earnings disclaimer</a></p>
</div></section>
<section class="band cream" id="process" aria-labelledby="process-h"><div class="wrap">
<div class="sec-head"><p class="eyebrow">How it works</p><h2 id="process-h">From here to your first day.</h2></div>
<ol class="steps">
<li><h3>Book a {MIN}-minute call</h3><p>Pick a time. I call you. We talk about the job and about you.</p></li>
<li><h3>Next step, if it's a fit</h3><p>If we both want to keep going, we set it up on the call.</p></li>
<li><h3>Start training</h3><p>You learn the job before you're on your own.</p></li>
</ol>
{cta("steps", micro=False)}
</div></section>
<section class="band" id="about" aria-labelledby="about-h"><div class="wrap about-grid">
<picture><source type="image/webp" srcset="/assets/img/ezra-about-480.webp"><img src="/assets/img/ezra-about-480.jpg" width="480" height="640" alt="Ezra Anderson-Wyche seated at a table" loading="lazy" decoding="async"></picture>
<div class="about-copy"><p class="eyebrow">Who you'd work with</p><h2 id="about-h">I've worked the doors. Now I lead a team.</h2>
<p>My background is in direct sales, from door-to-door pest control to conversations that help people take the next step. It taught me to listen, stay consistent, and take ownership of the outcome.</p>
<p>Today I'm building The Winning Team and growing as a leader. My job is to train you, be honest about the work, and help you find a sales role where you can succeed.</p></div>
</div></section>
<section class="band cream" id="faq" aria-labelledby="faq-h"><div class="wrap">
<div class="sec-head"><p class="eyebrow">FAQ</p><h2 id="faq-h">Straight answers.</h2></div>
<div class="faq">{faq_html}</div>
</div></section>
<section class="final" aria-labelledby="final-h"><div class="wrap">
<h2 id="final-h">Ten minutes. If it's not for you, we'll both know.</h2>
<p class="lead">Pick a time that works for you. I'll call you.</p>
{cta("final")}
<p class="sub-link">Not ready yet? <a href="/stay-in-touch/">That's okay Not ready? <a href="/stay-in-touch/">Get a short overview &rarr;</a>rarr;</a></p>
</div></section>
</main>
<div class="sticky-cta" aria-hidden="true"><a class="btn" href="/book/" data-cta="sticky" tabindex="-1">Book a {MIN}-min call</a><small>I call you · No pressure</small></div>
''' + footer()

def book():
    return head(f"Book a 10-Minute Call | {NAME}", f"Two quick questions, then pick a time for a {MIN}-minute intro call about the fiber sales team. Ezra calls you.", "/book/") + header(cta=False) + f'''<main id="main" class="book-main"><div class="narrow">
<p class="progress" id="step-label">Step 1 of 2: Two quick questions</p>
<h1>Book your {MIN}-minute call.</h1>
<p class="lead">Two quick questions, then pick a time. I'll call you.</p>
<p class="consent">By choosing a time, you agree to be contacted by call or text by {E(NAME)} about this opportunity at the number you enter. Msg &amp; data rates may apply. Reply STOP to stop texts. See <a href="/sms-terms/">Call &amp; text terms</a>.</p>
<form id="qualify" novalidate>
<fieldset><legend>Are you 18 or older?</legend><div class="choices two">
<label class="choice"><input type="radio" name="q1" value="yes"><span>Yes</span></label>
<label class="choice"><input type="radio" name="q1" value="no"><span>No</span></label></div></fieldset>
<fieldset><legend>This job is paid on commission: you earn when you make sales. Are you okay with that?</legend><div class="choices three">
<label class="choice"><input type="radio" name="q2" value="yes"><span>Yes</span></label>
<label class="choice"><input type="radio" name="q2" value="questions"><span>I have questions</span></label>
<label class="choice"><input type="radio" name="q2" value="no"><span>No</span></label></div></fieldset>
</form>
<section class="cal-section" id="cal" hidden aria-labelledby="cal-heading">
<h2 id="cal-heading" tabindex="-1">Step 2 of 2: Pick a time</h2>
<p class="small">Times are shown in your time zone (<span id="tz">detected automatically</span>).</p>
<p class="note" id="q-note" hidden>Great: bring them to the call.</p>
<div class="cal-box" id="cal-box"><div class="cal-loading" id="cal-loading">Loading times…</div></div>
<div class="cal-fallback" id="cal-fallback" hidden><p class="small">If the calendar doesn't show up, open the booking page directly:</p><a class="btn" href="{E(cfg["calendlyUrl"])}" target="_blank" rel="noopener">Open booking page {ARROW}</a></div>
<div class="booked-panel" id="booked-panel" hidden><h2>What happens next</h2><ol><li>I'll call you at the number you gave, at the time you picked.</li><li>Your confirmation email has the details and a calendar invite.</li><li>Have one question ready, and a quiet spot if you can.</li></ol><p class="small">Can't make it? Reschedule or cancel from your confirmation email.</p></div>
</section>
<p class="small" style="margin-top:32px"><a href="/">&larr; Back to the job details</a></p>
</div></main>
''' + footer(("/assets/js/site.js", "/assets/js/book.js"))

def booked():
    return head(f"You're Booked | {NAME}", "Your intro call is booked. Here's what happens next.", "/booked/", robots="noindex,follow") + header(cta=False, nav=False) + f'''<main id="main" class="book-main"><div class="narrow">
<div class="booked-panel" style="margin-top:0">
<p class="small" id="hi"></p>
<h1 style="font-size:40px;margin-bottom:8px">You're booked.</h1>
<p id="when" style="font-size:20px;font-weight:600">Check your email for the exact time.</p>
<p><a class="btn btn-dark" id="add-cal" download="intro-call-ezra.ics" hidden>Add to calendar</a></p>
<h2>What happens next</h2>
<ol><li>I'll call you at the number you gave, at the time you picked.</li><li>Your confirmation email has the details and a calendar invite.</li><li>Have one question ready, and a quiet spot if you can.</li></ol>
<p class="small">Can't make it? Reschedule or cancel from your confirmation email.</p>
</div>
<p class="small" style="margin-top:32px"><a href="/">&larr; Back to the job details</a></p>
</div></main>
''' + footer(("/assets/js/site.js", "/assets/js/booked.js"))

def stay():
    body = {
      "age": ("Thanks for being honest.", "This role is for people 18 and older. When you're 18, come back and book a call."),
      "pay": ("That's fair.", 'This job is paid on commission, so it\'s not for everyone. If you want to see how pay works first, <a href="/#pay">read it here</a>.'),
    }
    variants = "".join(f'<div data-reason="{k}" hidden><h1>{E(h)}</h1><p class="lead">{b}</p></div>' for k,(h,b) in body.items())
    return head(f"Stay in Touch | {NAME}", "Not ready to book yet? That's okay.", "/stay-in-touch/", robots="noindex,follow") + header(cta=False) + f'''<main id="main" class="book-main"><div class="narrow">
{variants}<div data-reason="default"><h1>Not ready yet? That's okay.</h1><p class="lead">Take your time. Read through <a href="/#how">what the job is</a> and <a href="/#pay">how pay works</a>, and book a call whenever you're ready. It's {MIN} minutes and I call you.</p></div>
<p style="margin-top:24px"><a class="btn" href="/book/" data-cta="stay">Changed your mind? Book a call {ARROW}</a></p>
<p class="small" style="margin-top:32px"><a href="/">&larr; Back to the job details</a></p>
</div></main>
<script src="/assets/js/stay.js" defer></script>
''' + footer()

def legal(path, title, h1, paras):
    return head(f"{title} | {NAME}", f"{title} for ezraanderson.org.", path) + header() + f'''<main id="main" class="legal"><div class="narrow">
<h1>{E(h1)}</h1>{paras}
<p class="small" style="margin-top:32px"><a href="/">&larr; Back home</a></p>
</div></main>
''' + footer()

def notfound():
    return head(f"Page Not Found | {NAME}", "That page isn't here.", "/404.html", robots="noindex,follow") + header() + f'''<main id="main" class="book-main"><div class="narrow">
<p class="eyebrow">404</p><h1>That page isn't here.</h1>
<p class="lead" style="margin:16px 0 24px">The link may be old or mistyped. If you came to talk about the fiber sales team, you're in the right place.</p>
{cta("404", micro=False)}
<p style="margin-top:16px"><a class="text-link" href="/">Go to the home page</a></p>
</div></main>
''' + footer()

pages = {
  "index.html": home(),
  "book/index.html": book(),
  "booked/index.html": booked(),
  "stay-in-touch/index.html": stay(),
  "privacy/index.html": legal("/privacy/", "Privacy", "Privacy",
     '<p class="notice">A full privacy policy is being prepared. Until then, here is how this site works today.</p>'
     '<ul><li>This site doesn\'t set its own cookies and doesn\'t run analytics or ad trackers. The booking calendar on the Book a call page is provided by Calendly, which may use its own cookies.</li>'
     '<li>When you book a call, the name, email and phone number you enter go to Calendly, the scheduling tool, and are handled under <a href="https://calendly.com/legal/privacy-notice" rel="noopener">Calendly\'s privacy notice</a>. Ezra uses them to call you about this opportunity.</li>'
     '<li>Questions about your information: ask on your call, or reply to your Calendly confirmation email.</li></ul>'),
  "sms-terms/index.html": legal("/sms-terms/", "Call & Text Terms", "Call & text terms",
     '<p class="notice">Full call and text terms are being prepared.</p>'
     f'<p>When you book a call, you agree to be contacted by call or text by {E(NAME)} about this opportunity at the number you enter. Msg &amp; data rates may apply. Reply STOP to any text to stop texts.</p>'
     '<p>To cancel or move your call, use the link in your Calendly confirmation email.</p>'),
  "earnings-disclaimer/index.html": legal("/earnings-disclaimer/", "Earnings Disclaimer", "Earnings disclaimer",
     '<p>Pay for this role is commission-based: you earn when you make sales. What you earn depends on your own sales, and results vary from person to person.</p>'
     '<p>This site does not promise or project any level of income and does not show typical, average or top earnings.</p>'),
  "404.html": notfound(),
}
for rel, content in pages.items():
    p = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(content)
urls = ["/", "/book/", "/privacy/", "/sms-terms/", "/earnings-disclaimer/"]
open(os.path.join(ROOT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{BUILD_DATE}</lastmod></url>\n" for u in urls) + "</urlset>\n")
open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /booked/\n\nSitemap: {SITE}/sitemap.xml\n")
print("built", len(pages), "pages")
