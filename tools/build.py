#!/usr/bin/env python3
"""Kapori sitesini üretir: 4 dilde ana sayfa + fiyat hesaplayıcı, llms.txt, sitemap.xml.

Kullanım (repo kökünde):  python3 tools/build.py
privacy.html ve store/ dosyalarına dokunmaz.
"""
import html
import json
import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import BASE, CURRENCIES, EXAMPLE, LANGS, PLAY_ID, PLAY_LIVE  # noqa: E402
from tour import TOUR  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = date.today().isoformat()
ORDER = ["en", "pt", "tr", "es"]
HREFLANG = {"en": "en", "pt": "pt-BR", "tr": "tr", "es": "es"}
e = html.escape


def home_path(lang):
    return LANGS[lang]["prefix"]


def calc_path(lang):
    return LANGS[lang]["prefix"] + LANGS[lang]["calc_slug"] + "/"


def rel(from_path, to_path):
    """Sayfalar arası göreli bağlantı (GitHub Pages alt dizininde de çalışsın)."""
    depth = from_path.count("/")
    return ("../" * depth + to_path) or "./"


def play_url(campaign):
    ref = f"utm_source%3Dsite%26utm_medium%3Dweb%26utm_campaign%3D{campaign}"
    return f"https://play.google.com/store/apps/details?id={PLAY_ID}&referrer={ref}"


def head(lang, path, title, desc, kind, jsonld):
    L = LANGS[lang]
    paths = {k: (home_path(k) if kind == "home" else calc_path(k)) for k in ORDER}
    alts = "".join(
        f'<link rel="alternate" hreflang="{HREFLANG[k]}" href="{BASE}{paths[k]}">' for k in ORDER
    ) + f'<link rel="alternate" hreflang="x-default" href="{BASE}{paths["en"]}">'
    ld = "".join(
        f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in jsonld
    )
    a = rel(path, "assets/")
    return f"""<!DOCTYPE html>
<html lang="{L['html_lang']}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{BASE}{path}">{alts}
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}store/feature.png"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#142842">
<link rel="icon" href="{a}icon-192.png"><link rel="preload" href="{a}poppins-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{a}site.css">{ld}
</head><body>"""


def header(lang, path, kind):
    L = LANGS[lang]
    hp, cp = rel(path, home_path(lang)), rel(path, calc_path(lang))
    other = {k: (home_path(k) if kind == "home" else calc_path(k)) for k in ORDER}
    langs = "".join(
        f'<a href="{rel(path, other[k])}" lang="{LANGS[k]["html_lang"]}"'
        + (' aria-current="true"' if k == lang else "")
        + f">{k.upper()}</a>"
        for k in ORDER
    )
    a = rel(path, "assets/")
    return f"""<header class="top"><div class="wrap bar">
<a class="brand" href="{hp}"><img src="{a}icon-192.png" alt="" width="36" height="36">Kapori</a>
<nav class="nav"><a href="{hp}#features">{e(L['nav'][0])}</a><a href="{cp}">{e(L['nav'][1])}</a><a href="{hp}#faq">{e(L['nav'][2])}</a></nav>
<div class="langs">{langs}</div></div></header>"""


def store_cta(lang, campaign, light=False):
    L = LANGS[lang]
    cls = "store" + (" light" if light else "")
    if PLAY_LIVE:
        return f'<a class="{cls} live" href="{play_url(campaign)}">{e(L["get"])}</a>'
    return f'<div class="{cls}"><span class="pill">{e(L["soon"])}</span><small>{e(L["soon_note"])}</small></div>'


def footer(lang, path):
    L = LANGS[lang]
    return f"""<footer class="foot"><div class="wrap">
<p><strong>Kapori</strong> · <a href="{rel(path, 'privacy.html')}">{e(L['privacy'])}</a> · <a href="{rel(path, home_path(lang))}">{e(L['back'])}</a></p>
<p class="muted">{e(L['by'])}</p></div></footer></body></html>"""


def faq_html(items):
    return "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in items)


def faq_ld(items):
    return {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items
        ],
    }


def app_ld(lang):
    L = LANGS[lang]
    return {
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Kapori",
        "operatingSystem": "Android", "applicationCategory": "BusinessApplication",
        "description": L["home_desc"], "url": BASE + home_path(lang),
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "screenshot": [f"{BASE}assets/shots/{r[0]}-{lang}.webp" for r in TOUR[lang]["rows"]],
        "inLanguage": ["en", "pt", "es", "tr", "de", "fr"],
    }


def build_home(lang):
    L = LANGS[lang]
    path = home_path(lang)
    a = rel(path, "assets/")
    T = TOUR[lang]
    rows = ""
    for n, h, p, li in T["rows"]:
        hgt = 401 if n == "calculator" else 480
        rows += (
            f'<div class="tour"><img src="{a}shots/{n}-{lang}.webp" alt="Kapori: {e(h)}" width="270" height="{hgt}" loading="lazy">'
            f'<div><h3>{e(h)}</h3><p>{e(p)}</p><ul class="plain">{"".join(f"<li>{e(x)}</li>" for x in li)}</ul></div></div>'
        )
    more = "".join(f"<li><h3>{e(t)}</h3><p>{e(p)}</p></li>" for t, p in T["more"])
    nots = "".join(f"<li>{e(x)}</li>" for x in L["not"])
    badges = "".join(f"<li>{e(b)}</li>" for b in L["badges"])
    if L["shots"] == lang or lang == "en":
        # Mağaza görseli kendi telefon çerçevesini taşıyor; ikinci çerçeve eklenmez.
        hero_img = f'<div class="phone promo"><img src="{a}shots/today-{L["shots"]}.webp" alt="{e(L["shot_alt"][0])}" width="270" height="480"></div>'
    elif L["calc_shot"] == lang:
        # Bu dilde mağaza görseli yok; o dildeki gerçek uygulama ekranı (hesaplayıcı) gösterilir.
        hero_img = f'<div class="phone"><img src="{a}shots/calculator-{lang}.webp" alt="{e(L["calc_h1"])}: Kapori" width="270" height="401"></div>'
    else:
        hero_img = f'<div class="phone promo"><img src="{a}shots/today-{L["shots"]}.webp" alt="{e(L["shot_alt"][0])}" width="270" height="480"></div>'
    body = f"""{header(lang, path, 'home')}
<main>
<section class="hero"><div class="wrap hero-grid">
<div><h1>{e(L['h1'])}</h1><p class="lead">{e(L['sub'])}</p>
<ul class="badges">{badges}</ul>
{store_cta(lang, 'home-' + lang)}
<p><a class="btn ghost" href="{rel(path, calc_path(lang))}">{e(L['cta_calc'])} →</a></p></div>
{hero_img}
</div></section>
<section class="wrap sec narrow"><h2>{e(T['what_h'])}</h2><p>{e(T['what'])}</p></section>
<section id="features" class="band"><div class="wrap sec"><h2>{e(L['features_h'])}</h2>{rows}</div></section>
<section class="wrap sec"><h2>{e(T['more_h'])}</h2><ul class="grid">{more}</ul></section>
<section class="wrap sec narrow"><h2>{e(L['not_h'])}</h2><ul class="plain">{nots}</ul></section>
<section id="faq" class="wrap sec narrow"><h2>{e(L['faq_h'])}</h2>{faq_html(L['faq'])}</section>
<section class="cta-band"><div class="wrap sec center"><h2>{e(L['nav'][1])}</h2>
<p><a class="btn" href="{rel(path, calc_path(lang))}">{e(L['cta_calc'])} →</a></p></div></section>
</main>
{footer(lang, path)}"""
    write(path + "index.html", head(lang, path, L["home_title"], L["home_desc"], "home", [app_ld(lang), faq_ld(L["faq"])]) + body)


def build_calc(lang):
    L = LANGS[lang]
    path = calc_path(lang)
    a = rel(path, "assets/")
    ing, pack, hours, rate = EXAMPLE[lang]
    opts = "".join(
        f'<option value="{c}"' + (" selected" if c == L["currency"] else "") + f">{c}</option>" for c in CURRENCIES
    )

    def field(i, label, val, step="0.01"):
        return (
            f'<label for="{i}">{e(label)}<input id="{i}" name="{i}" type="text" inputmode="decimal" '
            f'autocomplete="off" value="{val}"></label>'
        )

    rows = "".join(
        f'<div class="row"><dt>{e(L[k])}</dt><dd id="{i}">–</dd></div>'
        for k, i in (("r_labor", "o-labor"), ("r_cost", "o-cost"), ("r_over", "o-over"), ("r_real", "o-real"), ("r_profit", "o-profit"))
    )
    how = "".join(f"<li>{e(x)}</li>" for x in L["how"])
    miss = "".join(f"<li>{e(x)}</li>" for x in L["miss"])
    body = f"""{header(lang, path, 'calc')}
<main>
<section class="hero slim"><div class="wrap narrow"><h1>{e(L['calc_h1'])}</h1><p class="lead">{e(L['calc_lead'])}</p></div></section>
<section class="wrap sec narrow">
<form class="calc" id="calc" data-locale="{L['locale']}" onsubmit="return false">
<div class="fields">
{field('ing', L['f_ing'], ing)}{field('pack', L['f_pack'], pack)}{field('hours', L['f_hours'], hours)}{field('rate', L['f_rate'], rate)}{field('over', L['f_over'], 10)}{field('profit', L['f_profit'], 20)}
<label for="cur">{e(L['f_cur'])}<select id="cur" name="cur">{opts}</select></label>
</div>
<div class="result" aria-live="polite"><dl>{rows}</dl>
<p class="price"><span>{e(L['r_price'])}</span><strong id="o-price">–</strong></p></div>
</form>
<p class="muted">{e(L['example_note'])}</p>
<h2>{e(L['how_h'])}</h2><ol class="steps">{how}</ol>
<h2>{e(L['ex_h'])}</h2><p>{e(L['ex'])}</p>
<h2>{e(L['miss_h'])}</h2><ul class="plain">{miss}</ul>
<h2>{e(L['faq_h'])}</h2>{faq_html(L['calc_faq'])}
</section>
<section class="band"><div class="wrap sec app-row">
<img src="{a}shots/calculator-{L['calc_shot']}.webp" alt="{e(L['calc_h1'])}: Kapori" width="270" height="401" loading="lazy">
<div><h2>{e(L['app_h'])}</h2><p>{e(L['app_p'])}</p>{store_cta(lang, 'calc-' + lang, light=True)}
<p><a class="btn ghost dark" href="{rel(path, home_path(lang))}">{e(L['back'])} →</a></p></div>
</div></section>
</main>
<script src="{a}calc.js" defer></script>
{footer(lang, path)}"""
    web_app = {
        "@context": "https://schema.org", "@type": "WebApplication", "name": L["calc_h1"],
        "url": BASE + path, "applicationCategory": "BusinessApplication", "operatingSystem": "Any",
        "inLanguage": L["html_lang"], "description": L["calc_desc"],
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
    }
    write(path + "index.html", head(lang, path, L["calc_title"], L["calc_desc"], "calc", [web_app, faq_ld(L["calc_faq"])]) + body)


def build_llms():
    L = LANGS["en"]
    feats = "\n".join(f"- {t}: {p}" for t, p in L["features"])
    nots = "\n".join(f"- {x}" for x in L["not"])
    faqs = "\n".join(f"- {q} {a}" for q, a in L["faq"])
    pages = "\n".join(
        f"- [{LANGS[k]['calc_h1']} ({LANGS[k]['name']})]({BASE}{calc_path(k)})" for k in ORDER
    )
    homes = "\n".join(f"- [Kapori ({LANGS[k]['name']})]({BASE}{home_path(k)})" for k in ORDER)
    write("llms.txt", f"""# Kapori

> Kapori is an Android order book app for home bakers and small makers: orders, deposits, delivery dates, quotes, receipts and a price calculator. It works offline, needs no account and shows no ads. Status ({TODAY}): in testing, not yet public on Google Play.

## What it does
{feats}

## What it does not do
{nots}

## Price and availability
{faqs}

## Price calculator formula
cost = ingredients + packaging + (hours × hourly rate); real cost = cost + overhead % of cost; price = real cost + profit % of real cost. Defaults: overhead 10%, profit 20%. These defaults are starting values, not advice.

## Pages
{homes}
{pages}
- [Privacy policy]({BASE}privacy.html)
""")


def build_sitemap():
    urls = []
    for kind in ("home", "calc"):
        paths = {k: (home_path(k) if kind == "home" else calc_path(k)) for k in ORDER}
        for k in ORDER:
            alts = "".join(
                f'<xhtml:link rel="alternate" hreflang="{HREFLANG[j]}" href="{BASE}{paths[j]}"/>' for j in ORDER
            )
            urls.append(f"<url><loc>{BASE}{paths[k]}</loc><lastmod>{TODAY}</lastmod>{alts}</url>")
    urls.append(f"<url><loc>{BASE}privacy.html</loc></url>")
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full) or ROOT, exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote", path)


if __name__ == "__main__":
    for k in ORDER:
        build_home(k)
        build_calc(k)
    build_llms()
    build_sitemap()
