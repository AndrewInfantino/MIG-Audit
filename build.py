#!/usr/bin/env python3
"""Generates the three language versions of the MIG Audit & Consulting site.

    python3 build.py

Outputs:  index.html (EN) · es/index.html · fr/index.html
          legal.html · es/legal.html · fr/legal.html
All copy lives in content.py. Edit it, re-run this, commit the generated files.
"""
import os, json
from content import *

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
MAILICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="m3 8 9 6 9-6"/></svg>'
CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'
BANG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" aria-hidden="true"><path d="M12 6v7.5M12 18h.01"/></svg>'
PLANE = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21 15.5v-1.6l-8-5V3.6c0-.9-.7-1.6-1.5-1.6S10 2.7 10 3.6v5.3l-8 5v1.6l8-2.5v5.2l-2 1.5V22l3.5-1 3.5 1v-1.8l-2-1.5V13z"/></svg>'

def hidden(subject, extra=""):
    if WEB3FORMS_KEY:
        return (f'<input type="hidden" name="access_key" value="{WEB3FORMS_KEY}">'
                f'<input type="hidden" name="subject" value="{esc(subject)}">'
                f'<input type="hidden" name="from_name" value="MIG Audit website">' + extra)
    return (f'<input type="hidden" name="_subject" value="{esc(subject)}"><input type="hidden" name="_template" value="table">'
            f'<input type="hidden" name="_captcha" value="false">' + extra)


def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;")


def paths(lang, page):
    d = "" if lang == "en" else lang + "/"
    return d + ("index.html" if page == "home" else "legal.html")


def href_to(cur_lang, lang, page, anchor=""):
    prefix = "" if cur_lang == "en" else "../"
    return prefix + paths(lang, page) + anchor


def head(lang, page, t):
    pre = "" if lang == "en" else "../"
    canon = SITE + "/" + paths(lang, page).replace("index.html", "")
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}/{paths(l, page).replace("index.html", "")}">' for l in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{SITE}/{paths("en", page).replace("index.html", "")}">'
    title = t["title"] if page == "home" else t["legal_title"]
    og = "".join(f'<meta property="og:locale:alternate" content="{LOCALE[l]}">' for l in LANGS if l != lang)
    ld = json.dumps({"@context": "https://schema.org", "@type": "ProfessionalService", "name": "MIG Audit & Consulting",
                     "url": SITE + "/", "email": MAIL, "logo": SITE + "/assets/img/favicon.svg",
                     "description": t["desc"], "areaServed": "Worldwide", "availableLanguage": ["English", "Spanish", "French"]}, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="{t['html_lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(t['desc'])}">
<meta name="theme-color" content="#701c2c">
<link rel="canonical" href="{canon}">
{alts}
<link rel="icon" href="{pre}assets/img/favicon.svg" type="image/svg+xml">
<meta property="og:type" content="website"><meta property="og:site_name" content="MIG Audit &amp; Consulting">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(t['desc'])}">
<meta property="og:url" content="{canon}"><meta property="og:locale" content="{LOCALE[lang]}">{og}
<meta property="og:image" content="{SITE}/assets/img/og-image.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="{pre}assets/fonts/tenor-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{pre}assets/fonts/manrope-500.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}assets/css/style.css">
<script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>
"""


def header(lang, page, t):
    pre = "" if lang == "en" else "../"
    home = href_to(lang, lang, "home")
    a = (lambda x: x) if page == "home" else (lambda x: home + x)
    names = {"en": "English", "es": "Español", "fr": "Français"}
    sw = "".join(
        f'<a href="{href_to(lang, l, page)}" hreflang="{l}" lang="{l}"' + (' aria-current="true"' if l == lang else "") + f' title="{names[l]}">{l.upper()}</a>'
        for l in LANGS)
    n = t["nav"]
    return f"""<header class="hdr"><div class="hdr-in">
<a class="logo" href="{home}" aria-label="MIG Audit &amp; Consulting"><img src="{pre}assets/img/mig-logo.svg" alt="MIG Audit &amp; Consulting" width="128" height="27"></a>
<nav id="nav" class="nav" aria-label="Main">
<a class="l" href="{a('#why')}">{n['why']}</a><a class="l" href="{a('#services')}">{n['services']}</a><a class="l" href="{a('#industries')}">{n['industries']}</a><a class="l" href="{a('#contact')}">{n['contact']}</a>
<a class="btn sm nav-cta" href="{a('#contact')}">{n['cta']}</a>
</nav>
<div class="hdr-r">
<div class="lang" role="group" aria-label="{t['lang_label']}">{sw}</div>
<a class="btn sm hdr-cta" href="{a('#contact')}">{n['cta']}</a>
<button class="burger" type="button" aria-expanded="false" aria-controls="nav" aria-label="{t['menu']}"><i></i><i></i></button>
</div></div></header>
"""


def footer(lang, page, t):
    pre = "" if lang == "en" else "../"
    home = href_to(lang, lang, "home")
    legal = href_to(lang, lang, "legal")
    n = t["nav"]
    return f"""<footer><div class="wrap">
<div class="f-top">
<div class="f-about"><a class="logo" href="{home}"><img src="{pre}assets/img/mig-logo.svg" alt="MIG Audit &amp; Consulting" width="128" height="27"></a><p>{t['foot_about']}</p></div>
<div><h4>{t['foot_nav']}</h4><ul>
<li><a href="{home}#why">{n['why']}</a></li><li><a href="{home}#services">{n['services']}</a></li><li><a href="{home}#industries">{n['industries']}</a></li><li><a href="{home}#contact">{n['contact']}</a></li><li><a href="{legal}">{t['foot_legal']}</a></li></ul></div>
<div class="f-nl"><h4>{t['nl_h']}</h4><p>{t['nl_p']}</p>
<form class="nl" data-ajax data-endpoint="{ENDPOINT}" data-sending="{esc(t['nl_sending'])}" data-ok="{esc(t['nl_ok'])}" data-err="{esc(t['nl_err'])}" data-wait="{esc(t['wait'])}" data-slow="{esc(t['slow'])}">
{hidden(t['subj_nl'], f'<input type="hidden" name="name" value="Newsletter subscriber"><input type="hidden" name="message" value="Please add this email to the newsletter list. Language: {lang.upper()}"><input type="hidden" name="source" value="Newsletter ({lang.upper()})">')}<input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
<label class="sr" for="nl-email-{lang}">{t['nl_ph']}</label>
<input id="nl-email-{lang}" type="email" name="email" placeholder="{esc(t['nl_ph'])}" required autocomplete="email">
<button class="btn sm" type="submit">{t['nl_btn']}</button></form>
<p class="status" role="status" aria-live="polite" id="nl-status"></p></div>
</div>
<div class="f-bot"><p>{t['copy']} · <a href="{legal}">{t['foot_legal']}</a> · <a href="mailto:{MAIL}">{MAIL}</a></p><p>{t['disclaimer']}</p></div>
</div></footer>
<script src="{pre}assets/js/main.js" defer></script>
</body></html>
"""


def home(lang):
    t = T[lang]
    pre = "" if lang == "en" else "../"
    img = lambda n: f"{pre}assets/img/{n}"
    delay = lambda i, s=.08: f' style="--d:{i*s:.2f}s"'

    # hero chips + marquee
    meta = "".join(f'<li>{CHECK}<span>{m}</span></li>' for m in t["meta"])
    mq_items = "".join(f'<li>{x}</li>' for x in t["marquee"])
    marquee = f'<div class="marquee" aria-hidden="true"><ul class="mq-track">{mq_items}{mq_items}</ul></div>'

    # stats
    stats = ""
    for i, (num, suf, label, pfx) in enumerate(t["stats"]):
        p = f'<small>{pfx}</small>' if pfx else ""
        stats += f'<div class="stat rv"{delay(i)}><b>{p}<span data-count="{num}">0</span><em>{suf}</em></b><span class="lbl">{label}</span></div>'

    # eligibility card (illustrative UI that replaces the duplicate photo)
    rows = ""
    for name, kind, status in t["elig_rows"]:
        rows += f'<li class="er {kind}"><span class="eb">{CHECK if kind == "ok" else BANG}</span><span class="en">{name}</span><span class="es">{status}</span></li>'
    ok_n, flag_n = t["elig_foot"]
    elig = f"""<div class="elig rv" style="--d:.12s">
<div class="elig-card">
<div class="elig-head"><span class="ei">{PLANE}</span><div><b>{t['elig_t']}</b><span>{t['elig_s']}</span></div></div>
<ul class="elig-rows">{rows}</ul>
<div class="elig-foot"><span class="chip ok">{CHECK}{ok_n}</span><span class="chip flag">{BANG}{flag_n}</span></div>
</div>
<img class="elig-pass" src="{img('passport.webp')}" alt="" width="132" height="128" loading="lazy">
<p class="elig-cap">{t['elig_cap']}</p>
</div>"""

    # bento benefits
    big = {0, 5}
    bens = ""
    for i, (ic, h, p) in enumerate(t["bens"]):
        cls = "bento-card rv" + (" feat" if i in big else "")
        bens += f'<article class="{cls}"{delay(i % 3, .1)}><div class="bt"><h3>{h}</h3><p>{p}</p></div><div class="bi"><img class="ico" src="{img(ic + ".webp")}" alt="" width="104" height="101" loading="lazy"></div></article>'

    # flight-path services
    svcs = "".join(
        f'<li class="stop rv"{delay(i, .1)}><span class="node">0{i+1}</span><h3>{h}</h3><p>{p}</p></li>'
        for i, (h, p) in enumerate(t["svcs"]))

    inds = "".join(f'<li class="rv"{delay(i, .06)}><span class="ix">0{i+1}</span><span class="in">{x}</span><span class="ia">{ARROW}</span></li>' for i, x in enumerate(t["inds"]))
    checks = "".join(f'<li class="rv"{delay(i)}><span class="cb">{CHECK}</span><span>{c}</span></li>' for i, c in enumerate(t["checks"]))
    f = t["f"]
    return head(lang, "home", t) + header(lang, "home", t) + f"""<main id="main">

<section class="hero" id="top"><div class="wrap">
<div class="hero-top">
<div class="hero-h"><span class="kicker rv"><i></i>{t['kicker']}</span>
<h1 class="rv" style="--d:.06s">{t['h1']}</h1></div>
<div class="hero-side"><p class="lead rv" style="--d:.14s">{t['lead']}</p>
<div class="hero-cta rv" style="--d:.2s"><a class="btn" href="#contact"><span>{t['cta1']}</span>{ARROW}</a><a class="btn ghost" href="#services"><span>{t['cta2']}</span></a></div></div>
</div>
<div class="hero-photo rv" style="--d:.1s">
<img src="{img('hero-wide.webp')}" alt="{esc(t['why_alt'])}" width="2200" height="998" fetchpriority="high">
<ul class="glass chips">{meta}</ul>
<div class="glass badge"><img src="{img('plane.webp')}" alt="" width="44" height="44"><div><b>{t['float_t']}</b><span>{t['float_s']}</span></div></div>
</div>
</div></section>

{marquee}

<section class="stats" aria-label="{esc(t['stat_lbl'])}"><div class="wrap"><div class="stats-row">{stats}</div></div></section>

<section class="sec why" id="why"><div class="wrap why-grid">
<div class="why-copy"><span class="tag rv">{t['why_tag']}</span><h2 class="h2 rv" style="--d:.06s">{t['why_h']}</h2>
{"".join(f'<p class="rv" style="--d:{(i+2)*.07:.2f}s">{p}</p>' for i, p in enumerate(t['why_p']))}
<a class="btn rv" href="#contact" style="--d:.3s"><span>{t['cta1']}</span>{ARROW}</a></div>
{elig}
</div></section>

<section class="sec benefits" id="benefits"><div class="wrap">
<div class="center"><span class="tag rv">{t['ben_tag']}</span><h2 class="h2 rv" style="--d:.06s">{t['ben_h']}</h2><p class="sub rv" style="--d:.12s">{t['ben_sub']}</p></div>
<div class="bento">{bens}</div>
</div></section>

<section class="sec services" id="services"><div class="wrap">
<div class="center"><span class="tag rv">{t['svc_tag']}</span><h2 class="h2 rv" style="--d:.06s">{t['svc_h']}</h2><p class="sub rv" style="--d:.12s">{t['svc_sub']}</p></div>
<ol class="route">{svcs}</ol>
</div></section>

<section class="sec ind" id="industries"><div class="wrap ind-grid">
<div class="ind-photo rv"><img src="{img('plane-bridge.webp')}" alt="{esc(t['ind_alt'])}" width="1400" height="2100" loading="lazy"></div>
<div class="ind-copy"><span class="tag rv">{t['ind_tag']}</span><h2 class="h2 rv" style="--d:.06s">{t['ind_h']}</h2><p class="sub rv" style="--d:.12s">{t['ind_sub']}</p>
<ul class="ilist">{inds}</ul></div>
</div></section>

<section class="sec comp"><div class="wrap comp-grid">
<div class="comp-l"><div class="quote rv"><span class="qm" aria-hidden="true">“</span>{t['quote']}</div><ul class="checks">{checks}</ul></div>
<div class="comp-r"><h2 class="h2 rv">{t['comp_h']}</h2>
{"".join(f'<p class="rv" style="--d:{(i+1)*.06:.2f}s">{p}</p>' for i, p in enumerate(t['comp_p']))}
<span class="pill rv">{PLANE}{t['pill']}</span></div>
</div></section>

<section class="sec contact" id="contact"><div class="wrap c-grid">
<div class="c-left"><span class="tag rv">{t['c_tag']}</span><h2 class="h2 rv" style="--d:.06s">{t['c_h']}</h2>
<div class="big rv" style="--d:.1s">{t['c_big']}</div><p class="rv" style="--d:.16s">{t['c_p']}</p>
<a class="c-mail rv" style="--d:.22s" href="mailto:{MAIL}">{MAILICON}<span>{MAIL}</span></a></div>
<div class="form-card rv" style="--d:.1s"><h3>{t['f_title']}</h3><p class="hint">{t['f_hint']}</p>
<form id="contact-form" data-ajax data-endpoint="{ENDPOINT}" data-sending="{esc(t['sending'])}" data-ok="{esc(t['ok'])}" data-err="{esc(t['err'])}" data-wait="{esc(t['wait'])}" data-slow="{esc(t['slow'])}">
{hidden(t['subj_contact'], f'<input type="hidden" name="language" value="{lang.upper()}">')}<input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
<div class="row2"><div class="field"><label for="c-name-{lang}">{f['name']}</label><input id="c-name-{lang}" name="name" type="text" required autocomplete="name" placeholder="{esc(f['ph_name'])}"></div>
<div class="field"><label for="c-email-{lang}">{f['email']}</label><input id="c-email-{lang}" name="email" type="email" required autocomplete="email" placeholder="name@company.com"></div></div>
<div class="row2"><div class="field"><label for="c-phone-{lang}">{f['phone']}</label><input id="c-phone-{lang}" name="phone" type="tel" autocomplete="tel" placeholder="+1 555 000 0000"></div>
<div class="field"><label for="c-co-{lang}">{f['company']}</label><input id="c-co-{lang}" name="company" type="text" autocomplete="organization" placeholder="{esc(f['ph_company'])}"></div></div>
<div class="field"><label for="c-msg-{lang}">{f['message']}</label><textarea id="c-msg-{lang}" name="message" required placeholder="{esc(f['ph_message'])}"></textarea></div>
<button class="btn block" type="submit">{f['submit']}</button>
<p class="status" role="status" aria-live="polite"></p>
</form></div>
</div></section>

</main>
""" + footer(lang, "home", t)


def legal(lang):
    t = T[lang]
    secs = "".join(f"<h2>{h}</h2>" + "".join(f"<p>{p}</p>" for p in ps) for h, ps in t["legal"])
    return head(lang, "legal", t) + header(lang, "legal", t) + f"""<main id="main" class="legal"><div class="wrap">
<a class="tag" href="{href_to(lang, lang, 'home')}">← {t['back']}</a>
<h1>{t['foot_legal']}</h1><p class="upd">{t['updated']}</p>{secs}
</div></main>
""" + footer(lang, "legal", t)


if __name__ == "__main__":
    root = os.path.dirname(os.path.abspath(__file__))
    for lang in LANGS:
        for page, fn in (("home", home), ("legal", legal)):
            out = os.path.join(root, paths(lang, page))
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, "w", encoding="utf-8") as fh:
                fh.write(fn(lang))
            print("wrote", paths(lang, page))
