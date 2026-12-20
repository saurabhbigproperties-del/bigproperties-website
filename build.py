#!/usr/bin/env python3
"""Builds the BIG PROPERTIES website (static HTML) into this folder."""
import random, html, json, os

PHONE = "+91 99117 82003"; TEL = "+919911782003"; WA = "919911782003"
EMAIL = "saurabh@bigproperties.in"
ADDR = "J1-77, First Floor, Vatika Sector 83, Gurugram 122004, Haryana"
IG = "https://www.instagram.com/bigproperties.gurgaon/"
SITE = "https://bigproperties.in"

PROJECTS = [
 dict(slug="godrej-air", name="Godrej Air", sector="Sector 85", builder="Godrej Properties",
  tag="Homes designed around cleaner air", style="tower", towers=6,
  intro="Godrej Air is Godrej Properties' Sector 85 community on the Dwarka Expressway side of New Gurgaon, planned around air quality — landscaping, layouts and amenities chosen to keep the air at home fresher.",
  facts=[("Developer","Godrej Properties"),("Land","About 10 acres"),("Homes","2, 3 & 4 BHK"),("Status","Ready & under-construction phases")],
  cfg=[("2 BHK","Approx. 1,400 sq ft super area"),("3 BHK","Approx. 1,800 – 2,130 sq ft"),("3 BHK + Utility","Approx. 2,130 sq ft"),("4 BHK","Up to approx. 2,600 sq ft")],
  amen=["Low-chlorine swimming pool","Multipurpose play court","Clubhouse & banquet hall","Squash & badminton courts","Gym and yoga deck","Children's play areas","Jogging track & landscaped greens","24×7 gated security"],
  loc=["About 1.5 km from Dwarka Expressway","Quick link to NH-48 and Sohna Road","St. Andrews World School and DPS Sector 84 nearby","Hospitals and daily shopping within minutes"],
  rera="GGM/300/2018/32 (Phase I); other phases registered separately",
  why="A trusted national brand, a mature neighbourhood and a strong resale and rental market — Godrej Air suits both end users and investors who want an established address."),
 dict(slug="smartworld-gems", name="Smartworld Gems", sector="Sector 89", builder="Smartworld Developers",
  tag="Low-rise floors with private terraces", style="lowrise", towers=9,
  intro="Smartworld Gems is a large low-rise community of independent floors in Sector 89 — the privacy of a builder floor with the security, greens and clubhouse of a gated township.",
  facts=[("Developer","Smartworld Developers"),("Land","About 52 acres"),("Homes","2.5 & 3.5 BHK floors"),("Status","Ready to move")],
  cfg=[("2.5 BHK floor","Approx. 1,067 sq ft"),("3.5 BHK floor","Approx. 1,423 – 1,500 sq ft")],
  amen=["Low-rise G+3 floors","Private terraces / work nooks","Clubhouse & swimming pool","Gym and community hall","Cycling & jogging track","Children's play zones","Landscaped central greens","24×7 gated security"],
  loc=["Near Dwarka Expressway and NH-48","Close to Vatika INXT / Town Square","St. Xavier's and DPS Sector 84 nearby","Easy reach to IT hubs of Gurugram"],
  rera="GGM/502/234/2021/70",
  why="Ready homes, low density and steady rental demand make Gems one of the most liquid resale options in New Gurgaon."),
 dict(slug="ss-cendana", name="SS Cendana", sector="Sector 83", builder="SS Group",
  tag="Tall living with 85% open greens", style="tower", towers=4,
  intro="SS Cendana Residences by SS Group rises in Sector 83, right next to the Dwarka Expressway — premium high-rise homes set in a campus where most of the land is kept open and green.",
  facts=[("Developer","SS Group"),("Land","About 12.6 acres"),("Homes","3 & 3.5 BHK"),("Possession","As per RERA, 2029")],
  cfg=[("3 BHK","Approx. 1,450 sq ft super area"),("3.5 BHK","Approx. 1,800 sq ft super area")],
  amen=["About 85% open greens & organic garden","Clubhouse with reading lounge","Swimming pool & sauna","Amphitheatre and gazebos","Badminton & basketball courts","Barbecue area","Reflexology park","24×7 security & fire safety"],
  loc=["On the Dwarka Expressway / NH-48 corridor","Euro International School, Sector 84 nearby","Apollo Cradle / Spectra hospitals close by","Sapphire 83 mall next door"],
  rera="RC/REP/HARERA/GGM/733/465/2023/77",
  why="An under-construction launch on the Expressway with strong buyer interest — a good fit for investors with a 2029 horizon and families planning ahead."),
 dict(slug="krisumi-waterfall-residences", name="Krisumi Waterfall Residences", sector="Sector 36A", builder="Krisumi Corporation",
  tag="Japanese design, Indian address", style="waterfall", towers=3,
  intro="Krisumi Waterfall Residences is the Indo-Japanese venture of Krishna Group and Sumitomo Corporation in Sector 36A on the Dwarka Expressway — homes built to Japanese standards of design, finish and quiet living.",
  facts=[("Developer","Krishna Group × Sumitomo"),("Location","Sector 36A, Dwarka Expy"),("Homes","2, 3 & 4 BHK"),("Status","Possession started")],
  cfg=[("2 BHK","From approx. 1,450 sq ft super area"),("3 BHK","Approx. 1,950 – 2,530 sq ft"),("4 BHK & larger","Up to approx. 6,350 sq ft")],
  amen=["Japanese-inspired landscape & water features","Grand clubhouse","Indoor games room","Swimming pool & gym","Zen gardens","Concierge services","Children's play area","24×7 security"],
  loc=["On the Dwarka Expressway, close to NH-48","IGI Airport about 25 km","Hyatt Regency Gurgaon nearby","Quick access to Cyber City and Udyog Vihar"],
  rera="RC/REP/HARERA/GGM/2018/03",
  why="A rare international developer with a ready product — Krisumi appeals to buyers who value build quality and a distinctive, calm design."),
 dict(slug="ashiana-amarah", name="Ashiana Amarah", sector="Sector 93", builder="Ashiana Housing",
  tag="Kid-centric homes — less screens, more greens", style="kids", towers=5,
  intro="Ashiana Amarah is Ashiana Housing's kid-centric community in Sector 93 — a campus designed so children grow up outdoors, with learning hubs, play and sports spaces planned right into everyday life.",
  facts=[("Developer","Ashiana Housing"),("Land","About 22 acres, 80% open"),("Homes","3 & 4 BHK"),("Possession","Phase-wise, from 2027")],
  cfg=[("3 BHK + 2T","Approx. 1,000 sq ft carpet"),("3 BHK + 3T","Approx. 1,205 sq ft carpet"),("4 BHK + 4T + Deck","Approx. 1,444 sq ft carpet")],
  amen=["Learning hub for hobbies & reading","Adventure play areas & swings","Lawn tennis court","Swimming pool","Amphitheatre & party hall","Gym and yoga / meditation area","Cycling & jogging track","Water cascade, canopy & gazebos"],
  loc=["About 15 minutes from NH-48","RPS International School close by","Hospitals within a few minutes","Growing New Gurgaon social infrastructure"],
  rera="Registered phase-wise, e.g. RC/REP/HARERA/GGM/845/577/2024/72 and GGM/912/644/2025/15",
  why="Ashiana sells on carpet area and is known for timely delivery and resident-friendly maintenance — Amarah has seen strong demand phase after phase."),
 dict(slug="m3m-golf-hills", name="M3M Golf Hills", sector="Sector 79", builder="M3M India",
  tag="Golf-view luxury on Golf Course Extension", style="golf", towers=5,
  intro="M3M Golf Hills is a luxury high-rise community in Sector 79, close to the Golden Greens golf course and the Aravalli green belt — large homes, a resort-style clubhouse and open views.",
  facts=[("Developer","M3M India"),("Land","About 16.5 acres, 11 towers"),("Homes","2.5, 3.5 & 4.5 BHK"),("Possession","As per RERA, 2031")],
  cfg=[("2.5 BHK","Approx. 1,420 sq ft"),("3.5 BHK","Approx. 1,900 – 2,260 sq ft"),("4.5 BHK","Approx. 2,400 – 2,700 sq ft")],
  amen=["Resort-style clubhouse with rooftop dining","Swimming pool","Tennis & basketball courts","Business centre & meeting rooms","Barbecue lawns","Kids' play zones","Landscaped greens with golf views","24×7 security"],
  loc=["Near Golden Greens Golf & Resort","Quick access to NH-48 via sector roads","Mount Olympus School and DPS Sector 84 nearby","IGI Airport about 30 km"],
  rera="RERA-GRG-PROJ-1331-2023 (Phase 1); GGM/809/541/2024/36 (Phase 2)",
  why="Large luxury formats from a big brand at a price below Golf Course Road — Golf Hills suits buyers looking for space and long-term appreciation."),
]

SERVICES = [
 ("Resale homes","Verified ready and near-ready resale flats across New Gurgaon, priced on real market data — not inflated asks."),
 ("Fresh bookings","New launches with DLF, Emaar, M3M, Godrej, Smartworld, Sobha, Signature Global and more, with the best available payment plans."),
 ("Leasing","Residential and commercial leasing for owners and tenants, with agreements, renewals and handover handled for you."),
 ("Investment advisory","Project, location and timing advice for long-term wealth — which sector, which tower, which exit."),
 ("Seller marketing","Professional listing, pricing and buyer outreach to sell your property faster at the right price."),
 ("End-to-end support","Site visits, negotiation, home-loan coordination, documentation and registration — one point of contact."),
]

def esc(s): return html.escape(s, quote=True)
def U(pid, w=1600): return f"https://images.unsplash.com/photo-{pid}?auto=format&fit=crop&w={w}&q=75"
IMG_MEET="1714974528348-de4b304b5011"; IMG_HAND="1521791136064-7986c2920216"; IMG_KEYS="1733244766159-f58f4184fd38"; IMG_DEAL="1758599543152-a73184816eba"

# ---------- SVG art (original illustrations, no builder images) ----------
def art(p, w=640, h=360, ident=""):
    rnd = random.Random(p["slug"])
    gid = "g" + p["slug"].replace("-", "") + ident
    s = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Illustration of {esc(p["name"])}">',
         f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0A1F44"/><stop offset="1" stop-color="#1C3F7A"/></linearGradient></defs>',
         f'<rect width="{w}" height="{h}" fill="url(#{gid})"/>']
    # sun / moon
    s.append(f'<circle cx="{w*0.8:.0f}" cy="{h*0.24:.0f}" r="{h*0.09:.0f}" fill="#E9D9A6" opacity=".9"/>')
    ground = h * 0.78
    st = p["style"]
    if st == "golf":
        s.append(f'<path d="M0 {ground-10} C {w*.3} {ground-60}, {w*.6} {ground+10}, {w} {ground-40} L {w} {h} L 0 {h} Z" fill="#2E6B4A"/>')
        s.append(f'<path d="M0 {ground+18} C {w*.35} {ground-20}, {w*.65} {ground+40}, {w} {ground} L {w} {h} L 0 {h} Z" fill="#3F8A5F"/>')
        fx, fy = w*.72, ground+20
        s.append(f'<line x1="{fx}" y1="{fy}" x2="{fx}" y2="{fy-46}" stroke="#fff" stroke-width="2"/><path d="M{fx} {fy-46} l22 7 l-22 7 z" fill="#C9A227"/>')
    else:
        s.append(f'<rect y="{ground}" width="{w}" height="{h-ground}" fill="#0B2550"/>')
    n = p["towers"]
    if st == "lowrise":
        bw = w / (n + 1.5)
        for i in range(n):
            x = bw * 0.4 + i * bw * 1.12
            bh = h * rnd.uniform(.22, .28)
            s.append(f'<rect x="{x:.0f}" y="{ground-bh:.0f}" width="{bw*.95:.0f}" height="{bh:.0f}" fill="#F4F6FA"/>')
            s.append(f'<rect x="{x-4:.0f}" y="{ground-bh-6:.0f}" width="{bw*.95+8:.0f}" height="6" fill="#C9A227"/>')
            for r in range(4):
                for c in range(2):
                    s.append(f'<rect x="{x+bw*.12+c*bw*.42:.0f}" y="{ground-bh+10+r*bh/4.3:.0f}" width="{bw*.3:.0f}" height="{bh/8:.0f}" fill="#1C4E9E" opacity=".75"/>')
            tx = x + bw*.1
            s.append(f'<circle cx="{tx:.0f}" cy="{ground-6:.0f}" r="9" fill="#2E6B4A"/>')
    else:
        span = w * (0.9 if st != "waterfall" else 0.62)
        x0 = w * 0.05
        bw = span / (n * 1.35)
        for i in range(n):
            x = x0 + i * bw * 1.35
            top = h * rnd.uniform(.16, .34) if st != "kids" else h * rnd.uniform(.28, .40)
            bh = ground - top
            fill = "#F4F6FA" if i % 2 == 0 else "#DCE4F2"
            s.append(f'<rect x="{x:.0f}" y="{top:.0f}" width="{bw:.0f}" height="{bh:.0f}" fill="{fill}"/>')
            s.append(f'<rect x="{x:.0f}" y="{top:.0f}" width="{bw:.0f}" height="5" fill="#C9A227"/>')
            rows = int(bh / 16)
            for r in range(1, rows):
                if rnd.random() < .82:
                    s.append(f'<rect x="{x+bw*.14:.0f}" y="{top+r*16:.0f}" width="{bw*.72:.0f}" height="6" fill="#1C4E9E" opacity="{rnd.choice([.55,.7,.85])}"/>')
                if rnd.random() < .12:
                    s.append(f'<rect x="{x+bw*.14:.0f}" y="{top+r*16:.0f}" width="{bw*.3:.0f}" height="6" fill="#E9D9A6"/>')
        if st == "waterfall":
            wx = w * 0.74
            s.append(f'<rect x="{wx-40}" y="{h*.42:.0f}" width="80" height="{ground-h*.42:.0f}" fill="#123064"/>')
            for k in range(7):
                s.append(f'<line x1="{wx-30+k*10}" y1="{h*.44:.0f}" x2="{wx-30+k*10}" y2="{ground:.0f}" stroke="#8EC5FF" stroke-width="2" opacity="{.4+.08*k:.2f}"/>')
            s.append(f'<ellipse cx="{wx}" cy="{ground+12:.0f}" rx="70" ry="9" fill="#8EC5FF" opacity=".5"/>')
        if st == "kids":
            for k in range(6):
                cx = w*.1 + k*w*.16
                s.append(f'<circle cx="{cx:.0f}" cy="{ground+24:.0f}" r="{rnd.randint(8,14)}" fill="{rnd.choice(["#C9A227","#3F8A5F","#8EC5FF","#E9D9A6"])}"/>')
            s.append(f'<path d="M{w*.62:.0f} {ground+40:.0f} q 40 -50 80 0" stroke="#E9D9A6" stroke-width="4" fill="none"/>')
        if p["slug"] == "godrej-air":
            for k in range(3):
                y = h*.16 + k*20
                s.append(f'<path d="M{w*.52:.0f} {y:.0f} q 30 -12 60 0 t 60 0" stroke="#E9D9A6" stroke-width="2" fill="none" opacity=".7"/>')
        for k in range(8):
            tx = rnd.uniform(0, w)
            s.append(f'<circle cx="{tx:.0f}" cy="{ground+4:.0f}" r="{rnd.randint(7,12)}" fill="#2E6B4A"/>')
    s.append('</svg>')
    return "".join(s)

MAP = '''<svg viewBox="0 0 520 380" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Schematic map of New Gurgaon showing the six featured projects">
<rect width="520" height="380" fill="#071631"/>
<g stroke="#1E3258" stroke-width="1">''' + "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="380"/>' for x in range(0,521,40)) + "".join(f'<line x1="0" y1="{y}" x2="520" y2="{y}"/>' for y in range(0,381,40)) + '''</g>
<path d="M500 30 L330 170 L40 350" stroke="#C9A227" stroke-width="7" fill="none" stroke-linecap="round"/>
<text x="418" y="72" fill="#E9D9A6" font-family="Manrope,sans-serif" font-size="12" font-weight="700" transform="rotate(-39 418 72)">NH-48 → Delhi</text>
<path d="M300 10 C 300 80, 315 130, 330 170" stroke="#8EC5FF" stroke-width="5" fill="none" stroke-linecap="round"/>
<text x="248" y="40" fill="#8EC5FF" font-family="Manrope,sans-serif" font-size="12" font-weight="700">Dwarka Expressway</text>
<path d="M330 170 C 260 160, 190 150, 120 120" stroke="#5C7BB0" stroke-width="3" fill="none" stroke-dasharray="6 5"/>
<text x="120" y="108" fill="#8C9AB8" font-family="Manrope,sans-serif" font-size="11">Southern Peripheral Rd</text>
'''
PINS = [("krisumi-waterfall-residences","36A",352,150,"right"),("ss-cendana","83",250,205,"left"),("godrej-air","85",205,170,"left"),
        ("smartworld-gems","89",150,235,"left"),("ashiana-amarah","93",125,285,"left"),("m3m-golf-hills","79",345,250,"right")]
names = {p["slug"]: p["name"] for p in PROJECTS}
short = {"krisumi-waterfall-residences": "Krisumi Waterfall"}
for slug, sec, x, y, side in PINS:
    tx = x + 14 if side == "right" else x - 14
    anchor = "start" if side == "right" else "end"
    MAP += (f'<a href="projects/{slug}.html"><circle cx="{x}" cy="{y}" r="9" fill="#C9A227" stroke="#fff" stroke-width="2"/>'
            f'<text x="{tx}" y="{y-2}" text-anchor="{anchor}" fill="#fff" font-family="Manrope,sans-serif" font-size="13" font-weight="700">{esc(short.get(slug, names[slug]))}</text>'
            f'<text x="{tx}" y="{y+14}" text-anchor="{anchor}" fill="#9FB0CF" font-family="Manrope,sans-serif" font-size="11">Sector {sec}</text></a>')
MAP += '</svg>'

ICON_WA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.6.3-.2.2-.8.8-.8 1.9s.8 2.2.9 2.4c.1.2 1.6 2.5 4 3.5 1.5.6 2 .7 2.8.6.4-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.1-1.2l-.5-.2z"/></svg>'
ICON_CALL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1l-2.3 2.2z"/></svg>'

def head(title, desc, path, root):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="claude:search" content="BIG PROPERTIES real estate advisory website for New Gurgaon, Gurugram. Visitors browse featured residential projects, read project details and send an enquiry on WhatsApp. Navy and gold design with an illustrated sector map.">
<link rel="canonical" href="{SITE}/{path}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:image" content="{SITE}/assets/logo-sm.png">
<meta name="theme-color" content="#0A1F44">
<link rel="icon" href="{root}assets/icon.png">
<link rel="stylesheet" href="{root}assets/site.css?v=5">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"RealEstateAgent","@id":"{SITE}/#business","name":"BIG PROPERTIES","alternateName":"Big Properties Gurgaon","legalName":"Star Shape & Structure Pvt. Ltd.","url":"{SITE}/","logo":"{SITE}/assets/logo-sm.png","image":"{SITE}/assets/logo-sm.png","telephone":"+91-9911782003","email":"saurabh@bigproperties.in","founder":{{"@type":"Person","name":"Saurabh Shah"}},"address":{{"@type":"PostalAddress","streetAddress":"J1-77, First Floor, Vatika Sector 83","addressLocality":"Gurugram","addressRegion":"Haryana","postalCode":"122004","addressCountry":"IN"}},"areaServed":["New Gurgaon","Gurugram","Dwarka Expressway","Sohna Road"],"priceRange":"₹₹₹","sameAs":["https://www.instagram.com/bigproperties.gurgaon/"]}}</script>
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="{root}index.html" aria-label="BIG PROPERTIES home"><img src="{root}assets/logo-sm.png" alt="BIG PROPERTIES — a unit of Star Shape &amp; Structure Pvt. Ltd." width="100" height="54"></a>
<button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="nav" id="nav">
<a href="{root}index.html#services">Services</a>
<a href="{root}index.html#projects">Projects</a>
<a href="{root}index.html#about">About</a>
<a href="{root}index.html#contact">Contact</a>
<a class="btn btn-gold" href="tel:{TEL}">Call {PHONE}</a>
</nav>
</div></header>
<div id="site-banner" class="site-banner" hidden></div>
'''

def form(project=None, root=""):
    opts = "".join(f'<option{" selected" if project and p["name"]==project else ""}>{esc(p["name"])}</option>' for p in PROJECTS)
    title = f"Get {esc(project)} details" if project else "Talk to an advisor"
    sub = "Price list, floor plans, available units and a site visit — on WhatsApp within minutes." if project else "Tell us what you are looking for. Saurabh replies personally on WhatsApp."
    return f'''<form class="formbox" data-enquiry novalidate>
<h3>{title}</h3>
<p class="small">{sub}</p>
<div class="row2">
<div><label for="f-name">Your name</label><input id="f-name" name="name" autocomplete="name" required></div>
<div><label for="f-phone">Mobile number</label><input id="f-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required></div>
</div>
<div class="row2">
<div><label for="f-want">I want to</label><select id="f-want" name="want"><option>Buy</option><option>Sell</option><option>Rent / Lease</option><option>Invest</option></select></div>
<div><label for="f-proj">Project</label><select id="f-proj" name="project"><option>Any / not sure</option>{opts}</select></div>
</div>
<label for="f-budget">Budget (optional)</label><input id="f-budget" name="budget" placeholder="e.g. 2 – 2.5 Cr, or 50k rent">
<label for="f-msg">Message (optional)</label><textarea id="f-msg" name="msg" placeholder="BHK, timeline, anything else"></textarea>
<p class="err" role="alert"></p>
<button class="btn btn-navy" type="submit">{ICON_WA.replace('<svg','<svg width="20" height="20" fill="currentColor"')} Send on WhatsApp</button>
<p class="form-note">Opens WhatsApp with your details filled in. We never share your number.</p>
</form>'''

def footer(root):
    plinks = "".join(f'<li><a href="{root}projects/{p["slug"]}.html">{esc(p["name"])}, {p["sector"]}</a></li>' for p in PROJECTS)
    return f'''<footer><div class="wrap">
<div class="cols">
<div><img src="{root}assets/logo-light.png" alt="BIG PROPERTIES" width="107" height="58">
<p>Strategic real estate advisory for New Gurgaon — resale, fresh bookings, leasing and investment. Every transaction begins with trust and ends with customer satisfaction.</p></div>
<div><h4>Projects</h4><ul>{plinks}</ul></div>
<div><h4>Contact</h4><ul>
<li><a href="tel:{TEL}">{PHONE}</a></li>
<li><a href="https://wa.me/{WA}">WhatsApp us</a></li>
<li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li><a href="{IG}" rel="noopener">Instagram @bigproperties.gurgaon</a></li>
<li>{esc(ADDR)}</li></ul></div>
</div>
<div class="base"><span>© <span data-year>2026</span> BIG PROPERTIES · A unit of Star Shape &amp; Structure Pvt. Ltd.</span><span>Lifestyle photos: Unsplash. Project details are indicative; please verify with the developer and Haryana RERA before booking.</span></div>
</div></footer>
<div class="float">
<a class="wa" href="https://wa.me/{WA}?text={esc('Hello BIG PROPERTIES, I would like to know more.').replace(' ','%20')}" aria-label="Chat on WhatsApp">{ICON_WA}</a>
<a class="call" href="tel:{TEL}" aria-label="Call {PHONE}">{ICON_CALL}</a>
</div>
<script>
(function(){{
var b=document.querySelector('.menu-btn'),n=document.getElementById('nav');
if(b)b.addEventListener('click',function(){{var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)}});
n&&n.querySelectorAll('a').forEach(function(a){{a.addEventListener('click',function(){{n.classList.remove('open');b.setAttribute('aria-expanded','false')}})}});
document.querySelectorAll('.gal-sec').forEach(function(g){{var t=g.querySelector('.gallery');if(!t)return;var st=function(d){{t.scrollBy({{left:d*t.clientWidth*0.8,behavior:'smooth'}})}};g.querySelector('.gprev').addEventListener('click',function(){{st(-1)}});g.querySelector('.gnext').addEventListener('click',function(){{st(1)}});t.addEventListener('keydown',function(e){{if(e.key==='ArrowRight')st(1);if(e.key==='ArrowLeft')st(-1)}})}});

(function(){{
var SB='https://rzkwgkkndqapqcevzqeq.supabase.co',K='sb_publishable_SJ_ZAG2ooLxxRC8aKsrQQQ_LNBsCqIq';
var fmt=function(n){{return '₹'+n.toLocaleString('en-IN')}},cr=function(v){{return v>=1e7?'₹'+(v/1e7).toFixed(2).replace(/0$/,'')+' Cr':'₹'+(v/1e5).toFixed(0)+' L'}};
var esc=function(t){{var d=document.createElement('div');d.textContent=t;return d.innerHTML}};
fetch(SB+'/rest/v1/website_content?select=slug,field,value',{{headers:{{apikey:K,Authorization:'Bearer '+K}}}}).then(function(r){{return r.ok?r.json():[]}}).then(function(rows){{
var pd=document.getElementById('pdata'),slug=pd?pd.dataset.slug:null;
rows.forEach(function(r){{
if(r.slug==='site'&&r.field==='banner'){{var b=document.getElementById('site-banner');if(b){{b.textContent=r.value.text;b.hidden=false}}}}
if(!slug||r.slug!==slug)return;
if(r.field==='note'){{var n=document.getElementById('pnote');n.innerHTML='<b>Latest update</b> '+esc(r.value.text);n.hidden=false}}
if(r.field==='rate'){{var v=r.value;document.getElementById('now-rate').textContent=fmt(v.min)+(v.max>v.min?' – '+fmt(v.max):'')+' per sq ft';
document.querySelector('#now-card .bdg').innerHTML='<span class="badge">BIG PROPERTIES market rate</span>';
document.getElementById('now-note').textContent=v.note||'Current resale market rate, updated by BIG PROPERTIES.';
if(pd.dataset.carpet!=='1')document.querySelectorAll('tr[data-size]').forEach(function(tr){{var nums=(tr.dataset.size.match(/[0-9,]{{3,}}/g)||[]).map(function(x){{return +x.replace(/,/g,'')}}).filter(function(x){{return x>=400}});if(!nums.length)return;var lo=Math.min.apply(null,nums)*v.min,hi=Math.max.apply(null,nums)*v.max;tr.querySelector('.exp').textContent='≈ '+cr(lo)+(hi-lo>2e5?' – '+cr(hi).replace('₹',''):'')}});}}
if(r.field==='rent'){{var h='<h3 style="margin-top:34px">Monthly rent</h3><table class="cfg"><tbody>'+r.value.map(function(x){{return '<tr><td><b>'+esc(x.bhk)+'</b></td><td>'+esc(x.amount)+' per month</td></tr>'}}).join('')+'</tbody></table>';var t=document.getElementById('rent-t');if(t){{t.outerHTML=h.replace('<h3 style="margin-top:34px">Monthly rent</h3>','');}}else{{var sl=document.getElementById('rent-slot');if(sl)sl.innerHTML=h}}}}
}});
}}).catch(function(){{}});
}})();

var y=document.querySelector('[data-year]');if(y)y.textContent=new Date().getFullYear();
document.querySelectorAll('form[data-enquiry]').forEach(function(f){{
f.addEventListener('submit',function(e){{e.preventDefault();
var g=function(k){{return (f.elements[k].value||'').trim()}},err=f.querySelector('.err');
var ph=g('phone').replace(/[^0-9+]/g,'');
if(!g('name')){{err.textContent='Please enter your name.';f.elements.name.focus();return}}
if(ph.replace(/\\D/g,'').length<10){{err.textContent='Please enter a valid 10-digit mobile number.';f.elements.phone.focus();return}}
err.textContent='';
var t='New enquiry from bigproperties.in%0A%0AName: '+encodeURIComponent(g('name'))+'%0AMobile: '+encodeURIComponent(ph)+'%0AWants to: '+encodeURIComponent(g('want'))+'%0AProject: '+encodeURIComponent(g('project'))+(g('budget')?'%0ABudget: '+encodeURIComponent(g('budget')):'')+(g('msg')?'%0AMessage: '+encodeURIComponent(g('msg')):'');
var u='https://wa.me/{WA}?text='+t,w=null;try{{w=window.open(u,'_blank','noopener')}}catch(x){{}}if(!w){{err.innerHTML='';var a=document.createElement('a');a.href=u;a.target='_blank';a.rel='noopener';a.className='btn btn-gold';a.textContent='Tap to open WhatsApp';a.style.marginTop='8px';err.appendChild(a)}}
}});}});
}})();
</script>
</body></html>'''

def pc_art(p, root):
    from projectdata import EXTRA
    im = EXTRA[p["slug"]]["imgs"]
    return f'<img src="{root}assets/projects/{p["slug"]}/{im[0]}" alt="{esc(p["name"])}" loading="lazy">' if im else art(p, ident="c")

def pcard(p, root):
    return f'''<a class="pcard" href="{root}projects/{p["slug"]}.html">
<div class="art">{pc_art(p, root)}</div>
<div class="body"><div class="where">{p["sector"]} · {esc(p["builder"])}</div>
<h3>{esc(p["name"])}</h3>
<ul><li>{esc(p["facts"][2][1])}</li><li>{esc(p["facts"][3][0])}: {esc(p["facts"][3][1])}</li></ul>
<span class="more">View project details</span></div></a>'''

def index():
    root = ""
    svc = "".join(f'<div class="service"><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for t, d in SERVICES)
    cards = "".join(pcard(p, root) for p in PROJECTS)
    ld = {"@context":"https://schema.org","@type":"RealEstateAgent","name":"BIG PROPERTIES","url":SITE,"telephone":PHONE,"email":EMAIL,
          "image":SITE+"/assets/logo-sm.png","address":{"@type":"PostalAddress","streetAddress":"J1-77, First Floor, Vatika Sector 83","addressLocality":"Gurugram","postalCode":"122004","addressRegion":"Haryana","addressCountry":"IN"},
          "founder":{"@type":"Person","name":"Saurabh Shah"},"areaServed":"New Gurgaon, Gurugram","sameAs":[IG]}
    return head("BIG PROPERTIES — Real Estate Advisory in New Gurgaon | Resale, New Booking, Leasing",
                "BIG PROPERTIES, Gurugram: trusted advice for buying, selling, renting and investing in New Gurgaon — Godrej Air, Smartworld Gems, SS Cendana, Krisumi, Ashiana Amarah, M3M Golf Hills.", "", root) + f'''
<script type="application/ld+json">{json.dumps(ld)}</script>
<main>
<section class="photo-hero" aria-labelledby="hero-h" style="--img:url('{U(IMG_MEET)}')"><div class="wrap">
<div class="ph-copy">
<h1 id="hero-h">New Gurgaon,<br><span>advised with care.</span></h1>
<p class="lead">Buy, sell, rent or invest with a local advisor who has worked these sectors for over 15 years — honest pricing, verified homes and one person with you from the first coffee to the final handshake.</p>
<div class="actions"><a class="btn btn-gold" href="#contact">Book a free consultation</a><a class="btn btn-line" href="#projects">Explore projects</a></div>
<div class="trust"><span><b>15+ years</b> in New Gurgaon</span><span><b>DLF · Emaar · M3M · Godrej · Sobha</b> and more</span><span><b>Resale, new booking &amp; leasing</b></span></div>
</div>
</div></section>

<section id="services" aria-labelledby="svc-h"><div class="wrap">
<div class="sec-head"><h2 id="svc-h">What we do for you</h2><p class="lead">Advice first, transaction second. We help you decide what is right for your money — then we make it happen smoothly.</p></div>
<div class="grid3">{svc}</div>
</div></section>

<section class="deal" aria-labelledby="deal-h"><div class="wrap deal-grid">
<figure class="deal-img"><img src="{U(IMG_HAND,1200)}" alt="Two people shaking hands after closing a property deal" loading="lazy" width="1200" height="800"></figure>
<div>
<h2 id="deal-h">From the first conversation to a deal you feel good about</h2>
<p class="lead">Most of our clients come back — for their next home, a rental or an investment. That happens only when the first deal is done right.</p>
<ul class="promises">
<li><b>Verified homes only</b><span>Every unit is checked with the owner before we show it to you.</span></li>
<li><b>Real market price</b><span>We quote what flats actually sell for, not inflated asking prices.</span></li>
<li><b>Paperwork handled</b><span>Agreements, loan coordination, registration and possession support.</span></li>
</ul>
<a class="btn btn-navy" href="#contact">Talk to Saurabh</a>
</div>
</div></section>

<section id="projects" class="alt" aria-labelledby="pr-h"><div class="wrap">
<div class="sec-head"><h2 id="pr-h">Featured projects</h2><p class="lead">Communities we know inside out — layouts, towers, resale prices and what each one is best for. Ask us for the live price list and available units.</p></div>
<div class="grid3">{cards}</div>
</div></section>

<section class="where" aria-labelledby="wh-h"><div class="wrap grid2" style="align-items:center">
<div><h2 id="wh-h">Where we work</h2><p class="lead">Dwarka Expressway, NH-48 and the sectors of New Gurgaon — from Sector 36A to Sector 93. We know the towers, the layouts and the real resale prices, society by society.</p><p>Tap a project on the map to see its details.</p></div>
<figure class="hero-map">{MAP}<figcaption>Featured projects across New Gurgaon. Schematic, not to scale.</figcaption></figure>
</div></section>

<section id="about" aria-labelledby="ab-h"><div class="wrap grid2">
<div>
<h2 id="ab-h">A wealth-building partner, not just a broker</h2>
<p class="lead">BIG PROPERTIES is a real estate advisory firm in Vatika Sector 83, a unit of Star Shape &amp; Structure Pvt. Ltd. We work with reputed developers known for quality construction and timely delivery, and with hundreds of owners and families across New Gurgaon.</p>
<p>Our aim is simple: to be the most trusted real estate consultant in New Gurgaon. That means telling you the real market price, showing you only verified homes, and staying with you long after the deal — for renewals, resale and your next investment.</p>
<figure class="about-img"><img src="{U(IMG_DEAL,1200)}" alt="Advisor greeting a client outside a modern office building" loading="lazy" width="1200" height="800"></figure>
<div class="founder"><div class="mono" aria-hidden="true">SS</div><div><b>Saurabh Shah</b><span>Founder &amp; Executive Director · 15+ years in New Gurgaon real estate</span></div></div>
</div>
<div>
<h3>How we work</h3>
<ol class="steps">
<li><b>Understand your goal</b><span>Home, rental income or long-term growth — budget, timeline and must-haves.</span></li>
<li><b>Shortlist with real numbers</b><span>Two or three options with actual market prices, not inflated asks.</span></li>
<li><b>Visit and compare</b><span>Guided site visits, tower and floor advice, honest pros and cons.</span></li>
<li><b>Negotiate and close</b><span>Price negotiation, loan coordination, documents and registration.</span></li>
<li><b>Stay with you</b><span>Leasing, renewals and resale when you are ready.</span></li>
</ol>
</div>
</div></section>

<section id="contact" class="alt" aria-labelledby="ct-h"><div class="wrap grid2">
<div>
<figure class="keys"><img src="{U(IMG_KEYS,1000)}" alt="Keys to a new home being handed over" loading="lazy" width="1000" height="667"><figcaption>Your keys, without the stress.</figcaption></figure>
<h2 id="ct-h">Let's talk about your property</h2>
<p class="lead">Call, WhatsApp or visit our office. Free consultation, no obligation.</p>
<ul class="contact-list">
<li><span>Phone</span><a href="tel:{TEL}">{PHONE}</a></li>
<li><span>WhatsApp</span><a href="https://wa.me/{WA}">Chat now</a></li>
<li><span>Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li><span>Office</span><a href="https://www.google.com/maps/search/?api=1&amp;query={esc(ADDR).replace(' ','+')}" rel="noopener">{esc(ADDR)}</a></li>
<li><span>Instagram</span><a href="{IG}" rel="noopener">@bigproperties.gurgaon</a></li>
</ul>
</div>
{form(root=root)}
</div></section>
</main>
''' + footer(root)

from projectdata import EXTRA

def rupee(n): return "₹" + f"{n:,}".replace(",", ",")

def project_page(p):
    root = "../"
    x = EXTRA[p["slug"]]
    base = f'{root}assets/projects/{p["slug"]}/'
    facts = "".join(f'<div><span>{esc(k)}</span><b>{esc(v)}</b></div>' for k, v in p["facts"])
    cfg = "".join(f'<tr data-size="{esc(b)}"><td><b>{esc(a)}</b></td><td>{esc(b)}</td><td class="exp">{esc(c)}</td></tr>' for a, b, c in x["examples"])
    amen = "".join(f"<li>{esc(a)}</li>" for a in p["amen"])
    loc = "".join(f"<li>{esc(a)}</li>" for a in p["loc"])
    others = "".join(pcard(o, root) for o in PROJECTS if o["slug"] != p["slug"])
    area_note = "Ashiana sells on carpet area; the prices shown are Phase 5 launch prices." if p["slug"] == "ashiana-amarah" else "Sizes are super areas. Price examples use the current market rate above; the final price depends on floor, facing and condition."
    # hero
    if x["imgs"]:
        hero_style = f' style="--img:url(\'{base}{x["imgs"][0]}\')"'; hero_cls = "phero photo"
        hero_art = ""
    else:
        hero_style = ""; hero_cls = "phero"
        hero_art = f'<div class="art">{art(p, ident="h")}</div>'
    # gallery
    if x["imgs"]:
        slides = "".join(f'<figure class="slide"><img src="{base}{f}" alt="{esc(p["name"])} — {esc(c)}" loading="lazy"><figcaption>{esc(c)}</figcaption></figure>' for f, c in zip(x["imgs"], x["caps"]))
        gallery = f"""<section class="gal-sec" aria-labelledby="gal-h"><div class="wrap">
<div class="gal-head"><h2 id="gal-h">Inside {esc(p["name"])}</h2><div class="gal-btns"><button type="button" class="gprev" aria-label="Previous photo">‹</button><button type="button" class="gnext" aria-label="Next photo">›</button></div></div>
<div class="gallery" tabindex="0">{slides}</div>
<p class="form-note">Artist's impressions from the developer's brochure, for representation only. Ask us for actual site photos and videos of available units.</p>
</div></section>"""
    else:
        gallery = f"""<section class="gal-sec" aria-labelledby="gal-h"><div class="wrap"><div class="nophoto"><h2 id="gal-h">Photos &amp; walkthrough videos</h2><p>We share the developer's brochure and actual photos and videos of available {esc(p["name"])} homes on WhatsApp.</p><a class="btn btn-gold" href="https://wa.me/{WA}?text={('Please share photos and brochure of ' + p['name']).replace(' ','%20')}">Get photos on WhatsApp</a></div></div></section>"""
    # price trend bars
    mx = max(v for _, v, _ in x["bars"])
    bars = "".join(f'<div class="bar"><span class="bl">{esc(l)}</span><span class="bt"><i style="width:{v/mx*100:.0f}%"></i></span><b>{rupee(v)}</b><em>{esc(n)}</em></div>' for l, v, n in x["bars"])
    now_rate, src, now_note = x["now"]
    badge = '<span class="badge">BIG PROPERTIES market rate</span>' if src == "bp" else '<span class="badge web">Indicative market range</span>'
    rent = ""
    if x["rent"]:
        rent = '<h3 style="margin-top:34px">Monthly rent</h3><table class="cfg" id="rent-t"><tbody>' + "".join(f'<tr><td><b>{esc(a)}</b></td><td>{esc(b)} per month</td></tr>' for a, b in x["rent"]) + '</tbody></table>'
    growth = "".join(f'<li><b>{esc(t)}</b><span>{esc(d)}</span></li>' for t, d in x["growth"])
    mapimg = f'<figure class="loc-map"><img src="{base}{x["map"]}" alt="Location map of {esc(p["name"])}" ><figcaption>Location map from the developer, not to scale.</figcaption></figure>' if x["map"] else ""
    title = f'{p["name"]} {p["sector"]} Gurgaon — Price Trend, Floor Plans & Resale | BIG PROPERTIES'
    desc = f'{p["name"]}, {p["sector"]} Gurugram by {p["builder"]}: sizes, launch price, current market rate, price trend, future growth and available units — from BIG PROPERTIES.'
    return head(title, desc, f'projects/{p["slug"]}.html', root) + f"""
<main>
<section class="{hero_cls}"{hero_style} aria-labelledby="ph"><div class="wrap">
<div>
<div class="crumb"><a href="../index.html">Home</a> / <a href="../index.html#projects">Projects</a> / {esc(p["name"])}</div>
<h1 id="ph">{esc(p["name"])}</h1>
<p class="lead tagline">{esc(p["tag"])} · {p["sector"]}, Gurugram</p>
<p class="lead">{esc(p["intro"])}</p>
<div class="actions"><a class="btn btn-gold" href="#enquire">Get price list &amp; floor plans</a><a class="btn btn-line" href="https://wa.me/{WA}?text={('Hello, please share details of ' + p['name'] + ' ' + p['sector']).replace(' ','%20')}">WhatsApp</a></div>
</div>
{hero_art}
</div></section>

<div class="wrap"><div class="facts">{facts}</div></div>
<div id="pdata" data-slug="{p["slug"]}" data-carpet="{1 if p["slug"]=="ashiana-amarah" else 0}" hidden></div>
<div class="wrap"><div id="pnote" class="pnote" hidden></div></div>
<nav class="pnav wrap" aria-label="On this page"><a href="#gal-h">Photos</a><a href="#price-h">Price &amp; trend</a><a href="#cfg-h">Sizes</a><a href="#loc-h">Location</a><a href="#grow-h">Future growth</a><a href="#am-h">Amenities</a><a href="#enquire">Enquire</a></nav>

{gallery}

<section aria-labelledby="price-h" class="price-sec"><div class="wrap grid2">
<div>
<h2 id="price-h">Price: launch to today</h2>
<div class="pcards">
<div class="pc"><span>Launched</span><b>{esc(x["launch"][0])}</b><p>{esc(x["launch"][1])}</p></div>
<div class="pc now" id="now-card"><span>Current market price <span class="bdg">{badge}</span></span><b id="now-rate">{esc(now_rate)}</b><p id="now-note">{esc(now_note)}</p></div>
</div>
<h3 style="margin-top:34px">Price trend (per sq ft)</h3>
<div class="bars">{bars}</div>
<p class="trendnote">{esc(x["trend"])}</p>

<h3 id="cfg-h" style="margin-top:40px">Homes, sizes &amp; prices</h3>
<table class="cfg"><thead><tr><th>Type</th><th>Size</th><th>Price</th></tr></thead><tbody>{cfg}</tbody></table>
<p class="form-note">{area_note}</p>
{rent if rent else '<div id="rent-slot"></div>'}

<h3 id="loc-h" style="margin-top:40px">Location advantages</h3>
<ul class="ticks">{loc}</ul>
{mapimg}

<h3 id="grow-h" style="margin-top:40px">Future growth: what is coming next</h3>
<ul class="growth">{growth}</ul>

<h3 id="am-h" style="margin-top:40px">Amenities</h3>
<ul class="ticks">{amen}</ul>

<div class="why" style="margin-top:40px"><h3>Our view</h3><p>{esc(p["why"])}</p></div>
<p class="disclaimer">RERA: {esc(p["rera"])}. Developer: {esc(p["builder"])}. Price trends and market ranges are compiled from BIG PROPERTIES deal data and public portal / news sources and are indicative only; launch prices, sizes, possession dates, amenities and government projects may change. Please verify with the developer and on haryanarera.gov.in before booking. BIG PROPERTIES is an independent real estate advisor and not the developer.</p>
</div>
<div id="enquire" class="sticky-form">{form(p["name"], root)}</div>
</div></section>

<section class="alt" aria-labelledby="more-h"><div class="wrap">
<div class="sec-head"><h2 id="more-h">Compare with other projects</h2></div>
<div class="grid3">{others}</div>
</div></section>
</main>
""" + footer(root)

def write(path, txt):
    with open(path, "w") as f: f.write(txt)

write("index.html", index())
for p in PROJECTS:
    write(f"projects/{p['slug']}.html", project_page(p))
write("404.html", head("Page not found | BIG PROPERTIES", "Page not found", "404.html", "/") + '<main><section><div class="wrap"><h1>Page not found</h1><p class="lead">This page has moved. Go to the <a href="/">home page</a> or call us on ' + PHONE + '.</p></div></section></main>' + footer("/"))
urls = [SITE + "/"] + [f"{SITE}/projects/{p['slug']}.html" for p in PROJECTS]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{u}</loc></url>" for u in urls) + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
print("built", len(PROJECTS) + 1, "pages")
