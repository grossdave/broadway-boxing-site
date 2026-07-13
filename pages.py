# -*- coding: utf-8 -*-
"""Page bodies for Broadway Boxing Gym — rendered from content/*.json."""
import html, os

def e(x):
    return html.escape(str(x if x is not None else ""))


def _write_redirect(page, S, filename, target):
    """Write a lightweight redirect stub (old link / SEO) that forwards to target."""
    doc = (
        '<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">'
        f'<title>Redirecting… — {e(S.get("brand_name", "Broadway Boxing Gym"))}</title>'
        f'<link rel="canonical" href="{e(target)}">'
        f'<meta http-equiv="refresh" content="0; url={e(target)}">'
        f'<meta name="robots" content="noindex"></head>'
        f'<body>Redirecting to <a href="{e(target)}">the schedule</a>…'
        f'<script>location.replace("{e(target)}");</script></body></html>'
    )
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), filename)
    with open(out, "w") as f:
        f.write(doc)
    print("wrote", filename, "(redirect →", target + ")")

# Inline L.A. marks (currentColor so they inherit CSS color)
LA_MONO = ('<svg viewBox="0 0 200 200" fill="none" aria-hidden="true">'
           '<g stroke="currentColor" stroke-width="19" stroke-linecap="round" stroke-linejoin="round">'
           '<path d="M58 40 L58 152 L120 152"/>'
           '<path d="M120 154 L143 52 L166 154"/>'
           '<path d="M128 116 L158 116"/></g></svg>')

LA_HAND = ('<svg viewBox="0 0 200 200" aria-hidden="true">'
           '<g fill="currentColor">'
           '<rect x="74" y="96" width="70" height="78" rx="18"/>'
           '<rect x="99" y="26" width="26" height="86" rx="13"/>'
           '<rect x="16" y="120" width="72" height="27" rx="13"/>'
           '<circle cx="123" cy="100" r="12"/><circle cx="138" cy="104" r="11"/><circle cx="150" cy="112" r="10"/>'
           '</g>'
           '<text x="150" y="70" font-family="UnifrakturCook, \'Old English Text MT\', serif" font-weight="700" font-size="76" fill="currentColor" text-anchor="middle">A</text></svg>')

def la_band():
    # Pure iconography — no color-naming copy. Dodger blue / Lakers purple / gold live
    # as a visual stripe; the LA hand-sign + Old-English "Los Angeles" carry the identity.
    return f"""
<section class="la-band">
  <div class="container" style="text-align:center;padding:clamp(56px,9vw,110px) 0" data-reveal>
    <div class="la-hand" style="width:clamp(84px,12vw,140px);margin:0 auto 6px;color:var(--bone)" aria-hidden="true">{LA_HAND}</div>
    <div class="la la-script" style="font-size:clamp(3.6rem,13vw,8.5rem);color:var(--bone);line-height:.82">Los Angeles</div>
    <div style="display:flex;max-width:300px;margin:30px auto 0;height:6px;border-radius:20px;overflow:hidden">
      <span style="flex:1;background:var(--dodger)"></span>
      <span style="flex:1;background:var(--purple)"></span>
      <span style="flex:1;background:var(--la-gold)"></span>
    </div>
    <div class="eyebrow" style="margin-top:22px;color:var(--bone-mut)">Est. 1977 · South Central</div>
  </div>
</section>"""

def creed(H):
    lines = "".join(
        f'<div style="font-family:var(--f-display);font-size:clamp(1.7rem,4.6vw,3rem);line-height:1.3;letter-spacing:.5px;color:var(--bone-dim)">{e(l)}</div>'
        for l in H.get("creed_cycle", [])
    )
    headline = H.get("creed_headline", "").strip()
    sub = H.get("creed_sub", "").strip()
    head_html = f'<h2 class="display" style="font-size:clamp(2.6rem,8vw,5.4rem);margin:.35em 0 .45em">{e(headline)}</h2>' if headline else ""
    sub_html = f'<p class="lead" style="max-width:660px;margin:0 auto 2.4em">{e(sub)}</p>' if sub else ""
    return f"""
<section class="section creed" style="background:radial-gradient(120% 120% at 50% 0%,#131313,#080808);border-block:1px solid var(--ink-line)">
  <div class="container text-center" style="max-width:920px" data-reveal>
    <span class="kicker center" style="justify-content:center;margin-bottom:1.8em">{e(H.get('creed_kicker','The Creed'))}</span>
    {head_html}{sub_html}
    <div style="display:flex;flex-direction:column;gap:6px;margin:1.2em 0 1.6em">{lines}</div>
    <p style="font-family:var(--f-display);font-size:clamp(2rem,5.4vw,3.4rem);color:var(--gold);letter-spacing:.5px;line-height:1.2">{e(H.get('creed_punch',''))}</p>
  </div>
</section>"""

def creed_page(C):
    CR = C["creed"]
    lines = "".join(
        f'<div style="font-family:var(--f-display);font-size:clamp(2rem,6vw,4rem);line-height:1.3;letter-spacing:.5px;color:var(--bone-dim)">{e(l)}</div>'
        for l in CR.get("cycle", [])
    )
    return f"""
<section class="phero" style="min-height:100svh;display:flex;align-items:center;padding-top:clamp(130px,18vw,200px);padding-bottom:clamp(70px,10vw,120px)">
  <div class="phero-media"><img src="{e(CR['hero_image'])}" alt="Inside the ring at Broadway Boxing"></div>
  <div class="container phero-inner text-center" style="max-width:980px;margin-inline:auto" data-reveal>
    <span class="kicker center" style="justify-content:center;margin-bottom:1.8em">{e(CR.get('kicker','The Creed'))}</span>
    <div style="display:flex;flex-direction:column;gap:8px;margin-bottom:.6em">{lines}</div>
    <p style="font-family:var(--f-display);font-size:clamp(2.4rem,6.8vw,4.6rem);color:var(--gold);letter-spacing:.5px;line-height:1.15;margin-top:.5em">{e(CR.get('punch',''))}</p>
    <div class="btn-row" style="justify-content:center;margin-top:2.6em"><a href="{e(CR.get('cta_link','classes.html#schedule'))}" class="btn lg">{e(CR.get('cta_label','Book Your First Round'))} <span class="arw">→</span></a></div>
  </div>
</section>"""

def marquee(S):
    items = S.get("marquee", [])
    spans = "".join(f"<span>{e(i)}</span>" for i in items)
    return f"""
<div class="marquee" aria-hidden="true">
  <div class="marquee-track">{spans}{spans}</div>
</div>"""

def cta_band():
    return """
<section class="cta-band">
  <div class="bg"><img src="assets/img/ring-interior.jpg" alt="The ring at Broadway Boxing Gym"></div>
  <div class="container inner" data-reveal>
    <span class="kicker center" style="justify-content:center">Your First Round's On Us</span>
    <h2>Come Get<br>This Work</h2>
    <p>No experience, no problem. Pull up ready to work and find out why the whole city trains here. Your first round's on us.</p>
    <div class="btn-row" style="justify-content:center">
      <a href="classes.html#schedule" class="btn lg">Come Get This Work <span class="arw">→</span></a>
      <a href="membership.html" class="btn outline lg">See Membership</a>
    </div>
  </div>
</section>"""

def class_card(item, d=0):
    metas = [item.get("meta1"), item.get("meta2"), item.get("meta3")]
    metas = [m for m in metas if m]
    def m(x):
        # bold the leading number if present
        parts = x.split(" ", 1)
        if parts[0].isdigit() and len(parts) == 2:
            return f"<span><b>{e(parts[0])}</b> {e(parts[1])}</span>"
        return f"<span>{e(x)}</span>"
    meta_html = "".join(m(x) for x in metas)
    dattr = f' data-d="{d}"' if d else ""
    return f"""<article class="class-card" data-reveal{dattr}>
        <img src="{e(item.get('image'))}" alt="{e(item.get('title'))}">
        <span class="lvl">{e(item.get('level'))}</span>
        <h3>{e(item.get('title'))}</h3>
        <p>{e(item.get('desc'))}</p>
        <div class="meta">{meta_html}</div>
      </article>"""

CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><path d="M20 6L9 17l-5-5"/></svg>'

def price_card(plan, link_mode="membership"):
    feat = " feat" if plan.get("featured") else ""
    feats = "".join(f"<li>{CHECK}{e(f)}</li>" for f in plan.get("features", []))
    if link_mode == "join":
        btn = f'<button class="btn {"" if plan.get("featured") else "ghost "}block join-btn" data-plan="{e(plan.get("name"))}" data-price="{e(plan.get("price"))}">Get Started</button>'
    else:
        btn = f'<a href="membership.html" class="btn {"" if plan.get("featured") else "ghost "}block">Choose</a>'
    feats_block = f"<ul>{feats}</ul>" if feats else ""
    return f"""<div class="price-card{feat}">
        <div class="pname">{e(plan.get('name'))}</div>
        <div class="amt">${e(plan.get('price'))}<small>{e(plan.get('period','/mo'))}</small></div>
        <p class="pdesc">{e(plan.get('desc'))}</p>
        {feats_block}
        {btn}
      </div>"""

def testi(item):
    return f"""<div class="testi"><div class="stars">★★★★★</div><p>"{e(item.get('quote'))}"</p><div class="who">{e(item.get('name'))} <span>· {e(item.get('detail'))}</span></div></div>"""

def faq_block(faqs):
    items = "".join(
        f'<div class="faq-item"><button class="faq-q" aria-expanded="false">{e(f["q"])}<span class="pm"></span></button><div class="faq-a"><p>{e(f["a"])}</p></div></div>'
        for f in faqs
    )
    return f'<div class="faq" data-reveal>{items}</div>'


# =====================================================================
def home_body(C):
    S, H = C["settings"], C["home"]
    CL = C["classes"]["items"][:4]
    plans = C["membership"]["plans"][:4]
    testis = C["testimonials"]["items"]
    class_cards = "".join(class_card(it, d=(1 if i % 2 else 0)) for i, it in enumerate(CL))
    price_cards = "".join(price_card(p) for p in plans)
    testi_cards = "".join(testi(t) for t in testis)
    culture_imgs = [c.get("image", "") for c in H.get("culture_images", [])] + ["", "", "", ""]
    founders = "".join(
        f'<div><h3 style="font-size:1.25rem;color:var(--gold)">{e(f["name"])}</h3><p style="font-size:.95rem;margin-top:4px">{e(f["bio"])}</p></div>' +
        ("" if i == len(H["founders"]) - 1 else '<hr class="divider">')
        for i, f in enumerate(H["founders"])
    )
    stats = "".join(
        f'<div class="stat"><div class="num"><span data-count="{e(s["value"])}" data-suffix="{e(s.get("suffix",""))}">0</span></div><div class="lbl">{e(s["label"])}</div></div>'
        for s in H["stats"]
    )
    return f"""
<section class="hero">
  <div class="hero-media"><img src="{e(H['hero_image'])}" alt="Broadway Boxing Gym community" fetchpriority="high"></div>
  <div class="container hero-inner">
    <h1 data-reveal><span class="ln"><span>{e(H['hero_line1'])}</span></span><span class="ln"><span>{e(H['hero_line2'])} <span class="tag">{e(H['hero_accent'])}</span></span></span></h1>
    <p class="hero-sub" data-reveal data-d="2">{e(H['hero_sub'])}</p>
    <div class="hero-cta" data-reveal data-d="3">
      <a href="{e(H['hero_cta1_link'])}" class="btn lg">{e(H['hero_cta1_label'])} <span class="arw">→</span></a>
      <a href="{e(H['hero_cta2_link'])}" class="btn outline lg">{e(H['hero_cta2_label'])}</a>
    </div>
  </div>
  <div class="hero-scroll"><span>Scroll</span><span class="line"></span></div>
</section>
{marquee(S)}
<section class="section">
  <div class="container grid split stretch">
    <div data-reveal>
      <span class="kicker">{e(H['intro_kicker'])}</span>
      <h2 class="sec-head" style="font-size:clamp(2.2rem,5.5vw,4rem);margin:.3em 0 .5em">{e(H['intro_title'])}</h2>
      <p class="lead" style="margin-bottom:1.1em">{e(H['intro_body1'])}</p>
      <p style="margin-bottom:1.1em">{e(H['intro_body2'])}</p>
      <p style="margin-bottom:1.1em">{e(H['intro_body3'])}</p>
      <div class="gold-line"></div>
      <p style="color:var(--bone);font-family:var(--f-cond);text-transform:uppercase;letter-spacing:.06em;font-size:1.15rem">{e(H['intro_close'])}</p>
      <div class="btn-row mt-m"><a href="classes.html" class="textlink">Explore the classes <span class="arw">→</span></a></div>
    </div>
    <div data-reveal data-d="1"><div class="media-frame media-fill"><img src="{e(H['intro_image'])}" alt="Broadway Boxing Gym"><span class="tag-badge">{e(H['intro_image_badge'])}</span></div></div>
  </div>
</section>
<section class="section tight ink2">
  <div class="container">
    <div class="sec-head center" data-reveal><span class="kicker center" style="justify-content:center">The Rundown</span></div>
    <div class="stats" data-reveal>{stats}</div>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="sec-head" data-reveal>
      <span class="kicker">{e(H['classes_kicker'])}</span>
      <h2>{e(H['classes_title'])}</h2>
      <p>{e(H['classes_intro'])}</p>
    </div>
    <div class="class-grid">{class_cards}</div>
    <div class="text-center mt-l" data-reveal><a href="classes.html" class="btn">See All Classes <span class="arw">→</span></a></div>
  </div>
</section>
{la_band()}
<section class="section" style="background:var(--ink)">
  <div class="container grid split stretch">
    <div data-reveal><div class="media-frame media-fill"><img src="{e(H['founders_image'])}" alt="The partners behind Broadway Boxing Gym"><span class="tag-badge">The Crew</span></div></div>
    <div data-reveal data-d="1">
      <span class="kicker">{e(H['founders_kicker'])}</span>
      <h2 class="sec-head" style="font-size:clamp(2rem,5vw,3.4rem);margin:.3em 0 .6em">{e(H['founders_title'])}</h2>
      <p class="lead">{e(H['founders_intro'])}</p>
      <div style="display:flex;flex-direction:column;gap:20px;margin-top:26px">{founders}</div>
    </div>
  </div>
</section>
<section class="section ink2">
  <div class="container">
    <div class="sec-head center" data-reveal>
      <span class="kicker center" style="justify-content:center">{e(H['membership_kicker'])}</span>
      <h2>{e(H['membership_title'])}</h2>
      <p>{e(H['membership_intro'])}</p>
    </div>
    <div class="pricing" data-reveal>{price_cards}</div>
    <p class="text-center mt-m" style="color:var(--bone-mut);font-size:.9rem">Drop-in ${e(C['membership'].get('dropin_price','25'))} · Youth &amp; community scholarships available — <a href="contact.html" class="gold" style="font-weight:600">reach out</a>.</p>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="grid split" style="align-items:center">
      <div data-reveal>
        <span class="kicker">{e(H['shop_kicker'])}</span>
        <h2 class="sec-head" style="font-size:clamp(2rem,5vw,3.4rem);margin:.3em 0 .5em">{e(H['shop_title'])}</h2>
        <p class="lead">{e(H['shop_body'])}</p>
        <a href="shop.html" class="btn mt-m">Shop Merch <span class="arw">→</span></a>
      </div>
      <div data-reveal data-d="1"><div class="cards" style="grid-template-columns:1fr 1fr;gap:14px" id="shopTeaser"></div></div>
    </div>
  </div>
</section>
{cta_band()}"""


# =====================================================================
def story_body(C):
    S, ST = C["settings"], C["story"]
    cards = "".join(
        f'<div class="card"><span class="idx">0{i+1}</span><h3>{e(c["title"])}</h3><p>{e(c["body"])}</p></div>'
        for i, c in enumerate(ST["vision_cards"])
    )
    founders = ""
    for i, f in enumerate(ST["founders"]):
        founders += f'<div><span class="eyebrow" style="color:var(--gold)">{e(f["role"])}</span><h3 style="font-size:1.7rem;margin:.2em 0 .2em">{e(f["name"])}</h3><p>{e(f["bio"])}</p></div>'
        if i != len(ST["founders"]) - 1:
            founders += '<hr class="divider">'
    pstats = "".join(
        f'<div class="stat"><div class="num" style="font-size:clamp(1.6rem,3.5vw,2.4rem)">{e(s["value"])}</div><div class="lbl">{e(s["label"])}</div></div>'
        for s in ST["property_stats"]
    )
    return f"""
<section class="phero">
  <div class="phero-media"><img src="{e(ST['hero_image'])}" alt="Broadway Boxing Gym storefront"></div>
  <div class="container phero-inner" data-reveal>
    <div class="crumbs"><a href="index.html">Home</a> / <span>The Gym</span></div>
    <h1>{e(ST['hero_title_line1'])}<br>{e(ST['hero_title_line2'])}</h1>
    <p>{e(ST['hero_intro'])}</p>
  </div>
</section>
{marquee(S)}
<section class="section">
  <div class="container grid split">
    <div data-reveal>
      <span class="kicker">{e(ST['eastside_kicker'])}</span>
      <h2 class="sec-head" style="font-size:clamp(2rem,5vw,3.4rem);margin:.3em 0 .5em">{e(ST['eastside_title'])}</h2>
      <p class="lead">{e(ST['eastside_body1'])}</p>
      <p>{e(ST['eastside_body2'])}</p>
    </div>
    <div data-reveal data-d="1"><div class="media-frame tall"><img src="{e(ST['eastside_image'])}" alt="East Side portrait"></div></div>
  </div>
</section>
<section class="section ink2">
  <div class="container grid split">
    <div data-reveal data-d="1" style="order:2"><div class="media-frame wide"><img src="{e(ST['mecca_image'])}" alt="Youth training in the ring"></div></div>
    <div data-reveal style="order:1">
      <span class="kicker">{e(ST['mecca_kicker'])}</span>
      <h2 class="sec-head" style="font-size:clamp(2rem,5vw,3.4rem);margin:.3em 0 .5em">{e(ST['mecca_title'])}</h2>
      <p class="lead">{e(ST['mecca_body1'])}</p>
      <p>{e(ST['mecca_body2'])}</p>
    </div>
  </div>
</section>
<section class="section" id="culture">
  <div class="container">
    <div class="sec-head center" data-reveal>
      <span class="kicker center" style="justify-content:center">{e(ST['vision_kicker'])}</span>
      <h2>{e(ST['vision_title'])}</h2>
      <p>{e(ST['vision_intro'])}</p>
    </div>
    <div class="cards" data-reveal>{cards}</div>
  </div>
</section>
<section class="section ink2">
  <div class="container">
    <div class="sec-head center" data-reveal>
      <span class="kicker center" style="justify-content:center">{e(ST['founders_kicker'])}</span>
      <h2>{e(ST['founders_title'])}</h2>
      <p>{e(ST['founders_intro'])}</p>
    </div>
    <div class="grid split" data-reveal>
      <div><div class="media-frame wide"><img src="{e(ST['founders_image'])}" alt="The partners"></div></div>
      <div style="display:flex;flex-direction:column;gap:22px;justify-content:center">{founders}</div>
    </div>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="sec-head center" data-reveal><span class="kicker center" style="justify-content:center">{e(ST['property_kicker'])}</span><h2>{e(ST['property_title'])}</h2></div>
    <div class="stats" data-reveal style="margin-bottom:40px">{pstats}</div>
    <div class="quote-big" data-reveal style="max-width:820px">
      <blockquote style="font-size:clamp(1.4rem,3.2vw,2.4rem)">"{e(ST['property_quote'])}"</blockquote>
      <cite>— {e(ST['property_quote_author'])}</cite>
    </div>
  </div>
</section>
{cta_band()}"""


# =====================================================================
def classes_body(C):
    S, CL, SC = C["settings"], C["classes"], C["schedule"]
    cards = "".join(class_card(it, d=(1 if i % 2 else 0)) for i, it in enumerate(CL["items"]))
    return f"""
<section class="phero">
  <div class="phero-media"><img src="{e(CL['page_hero_image'])}" alt="Inside the ring"></div>
  <div class="container phero-inner" data-reveal>
    <div class="crumbs"><a href="index.html">Home</a> / <span>Classes</span></div>
    <h1>Find Your<br>Round</h1>
    <p>{e(CL['page_intro'])}</p>
    <div class="btn-row mt-m"><a href="#schedule" class="btn">See The Schedule <span class="arw">→</span></a><a href="membership.html" class="btn outline">Membership</a></div>
  </div>
</section>
{marquee(S)}
<section class="section">
  <div class="container"><div class="class-grid">{cards}</div></div>
</section>
<section class="section ink2" id="schedule">
  <div class="container">
    <div class="sec-head center" data-reveal><span class="kicker center" style="justify-content:center">Come Get This Work</span><h2>The Week Ahead</h2><p>{e(SC['page_intro'])}</p></div>
    <div class="filters" id="typeFilters" data-reveal></div>
    <div class="days" id="dayTabs" data-reveal></div>
    <div id="scheduleList" data-reveal></div>
  </div>
</section>
<section class="section">
  <div class="container grid split">
    <div data-reveal>
      <span class="kicker blue">Teachin' Yo Mans How To Squabble</span>
      <h2 class="sec-head" style="font-size:clamp(2rem,5vw,3.2rem);margin:.3em 0 .5em">Your First Round's Free</h2>
      <p class="lead">Never thrown a punch? Perfect. Fundamentals and The 12 Rounds are built for first-timers, and there's always a coach in your corner.</p>
      <ul style="display:flex;flex-direction:column;gap:14px;margin:24px 0">
        <li style="display:flex;gap:12px"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="var(--gold)" stroke-width="2.5" style="flex:none;margin-top:2px"><path d="M20 6L9 17l-5-5"/></svg><span>Wear athletic clothes &amp; sneakers — we'll supply wraps and gloves for your first class.</span></li>
        <li style="display:flex;gap:12px"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="var(--gold)" stroke-width="2.5" style="flex:none;margin-top:2px"><path d="M20 6L9 17l-5-5"/></svg><span>Arrive 15 minutes early to wrap up and meet your coach.</span></li>
        <li style="display:flex;gap:12px"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="var(--gold)" stroke-width="2.5" style="flex:none;margin-top:2px"><path d="M20 6L9 17l-5-5"/></svg><span>Hydrate. Bring a water bottle and a towel. Leave the ego at the door.</span></li>
      </ul>
      <a href="#schedule" class="btn">Book Free Class <span class="arw">→</span></a>
    </div>
    <div data-reveal data-d="1"><div class="media-frame tall"><img src="assets/img/gloves.jpg" alt="Boxing gloves"><span class="tag-badge">Gloves On Us</span></div></div>
  </div>
</section>
<section class="section ink2" id="coaches">
  <div class="container">
    <div class="sec-head center" data-reveal><span class="kicker center" style="justify-content:center">{e(CL['coaches_kicker'])}</span><h2>{e(CL['coaches_title'])}</h2><p>{e(CL['coaches_intro'])}</p></div>
    <div class="coach-grid" data-reveal id="coachGrid"></div>
  </div>
</section>
<section class="section tight">
  <div class="container">
    <div class="sec-head center" data-reveal><span class="kicker center" style="justify-content:center">Good To Know</span><h2>Booking FAQ</h2></div>
    <div class="faq" data-reveal>
      <div class="faq-item"><button class="faq-q" aria-expanded="false">Is my first class really free?<span class="pm"></span></button><div class="faq-a"><p>Yes. Book any beginner-friendly class as your first and it's on us — no card required, no commitment. Just show up 15 minutes early.</p></div></div>
      <div class="faq-item"><button class="faq-q" aria-expanded="false">Do I need my own gear?<span class="pm"></span></button><div class="faq-a"><p>Not for your first class — we provide wraps and gloves. After that, most members grab their own (we sell them in the shop and at the front desk).</p></div></div>
      <div class="faq-item"><button class="faq-q" aria-expanded="false">Can I cancel or reschedule?<span class="pm"></span></button><div class="faq-a"><p>Absolutely. You can cancel or move a class up to 4 hours before start time with no penalty. Life happens — just give us a heads up so someone else can grab the spot.</p></div></div>
      <div class="faq-item"><button class="faq-q" aria-expanded="false">How does sparring work?<span class="pm"></span></button><div class="faq-a"><p>Technical &amp; Sparring is by coach approval. Come to Fundamentals and The 12 Rounds first — when your coach sees you're ready, they'll invite you to step up.</p></div></div>
    </div>
  </div>
</section>
{cta_band()}
<div class="overlay" id="bookOverlay">
  <div class="modal-card" role="dialog" aria-modal="true" aria-labelledby="bookTitle">
    <button class="mclose" id="bookClose" aria-label="Close">✕</button>
    <div id="bookStep1">
      <span class="m-ey">Reserve Your Spot</span>
      <h3 id="bookTitle">Book Class</h3>
      <div class="m-info" id="bookInfo"></div>
      <form id="bookForm">
        <div class="field row"><div><label>First Name</label><input name="first" required></div><div><label>Last Name</label><input name="last" required></div></div>
        <div class="field"><label>Email</label><input type="email" name="email" required></div>
        <div class="field"><label>Phone</label><input type="tel" name="phone" placeholder="(323) 000-0000"></div>
        <div class="field"><label>Experience</label><select name="exp"><option>First time — never boxed</option><option>Beginner</option><option>Intermediate</option><option>Advanced</option></select></div>
        <button class="btn block lg" type="submit">Confirm Booking</button>
        <p class="form-note">This is a demo booking flow, ready to connect to Mindbody, Mariana Tek, or your booking system of choice.</p>
      </form>
    </div>
    <div id="bookStep2" class="hide">
      <div class="success">
        <div class="chk"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><path d="M20 6L9 17l-5-5"/></svg></div>
        <h3>You're Booked!</h3>
        <p id="bookConfirm"></p>
        <button class="btn outline mt-m" id="bookDone">Done</button>
      </div>
    </div>
  </div>
</div>"""


# =====================================================================
def schedule_body(C):
    SC = C["schedule"]
    return f"""
<section class="phero" style="padding-bottom:clamp(30px,5vw,50px)">
  <div class="phero-media"><img src="{e(SC['page_hero_image'])}" alt="The ring"></div>
  <div class="container phero-inner" data-reveal>
    <div class="crumbs"><a href="index.html">Home</a> / <span>Schedule</span></div>
    <h1>Book Your<br>Class</h1>
    <p>{e(SC['page_intro'])}</p>
  </div>
</section>
<section class="section" style="padding-top:clamp(40px,6vw,70px)">
  <div class="container">
    <div class="filters" id="typeFilters" data-reveal></div>
    <div class="days" id="dayTabs" data-reveal></div>
    <div id="scheduleList" data-reveal></div>
  </div>
</section>
<section class="section tight ink2">
  <div class="container">
    <div class="sec-head center" data-reveal><span class="kicker center" style="justify-content:center">Good To Know</span><h2>Booking FAQ</h2></div>
    <div class="faq" data-reveal>
      <div class="faq-item"><button class="faq-q" aria-expanded="false">Is my first class really free?<span class="pm"></span></button><div class="faq-a"><p>Yes. Book any beginner-friendly class as your first and it's on us — no card required, no commitment. Just show up 15 minutes early.</p></div></div>
      <div class="faq-item"><button class="faq-q" aria-expanded="false">Do I need my own gear?<span class="pm"></span></button><div class="faq-a"><p>Not for your first class — we provide wraps and gloves. After that, most members grab their own (we sell them in the shop and at the front desk).</p></div></div>
      <div class="faq-item"><button class="faq-q" aria-expanded="false">Can I cancel or reschedule?<span class="pm"></span></button><div class="faq-a"><p>Absolutely. You can cancel or move a class up to 4 hours before start time with no penalty. Life happens — just give us a heads up so someone else can grab the spot.</p></div></div>
      <div class="faq-item"><button class="faq-q" aria-expanded="false">How does sparring work?<span class="pm"></span></button><div class="faq-a"><p>Technical &amp; Sparring is by coach approval. Come to Fundamentals and The 12 Rounds first — when your coach sees you're ready, they'll invite you to step up.</p></div></div>
    </div>
  </div>
</section>
<div class="overlay" id="bookOverlay">
  <div class="modal-card" role="dialog" aria-modal="true" aria-labelledby="bookTitle">
    <button class="mclose" id="bookClose" aria-label="Close">✕</button>
    <div id="bookStep1">
      <span class="m-ey">Reserve Your Spot</span>
      <h3 id="bookTitle">Book Class</h3>
      <div class="m-info" id="bookInfo"></div>
      <form id="bookForm">
        <div class="field row"><div><label>First Name</label><input name="first" required></div><div><label>Last Name</label><input name="last" required></div></div>
        <div class="field"><label>Email</label><input type="email" name="email" required></div>
        <div class="field"><label>Phone</label><input type="tel" name="phone" placeholder="(323) 000-0000"></div>
        <div class="field"><label>Experience</label><select name="exp"><option>First time — never boxed</option><option>Beginner</option><option>Intermediate</option><option>Advanced</option></select></div>
        <button class="btn block lg" type="submit">Confirm Booking</button>
        <p class="form-note">This is a demo booking flow, ready to connect to Mindbody, Mariana Tek, or your booking system of choice.</p>
      </form>
    </div>
    <div id="bookStep2" class="hide">
      <div class="success">
        <div class="chk"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><path d="M20 6L9 17l-5-5"/></svg></div>
        <h3>You're Booked!</h3>
        <p id="bookConfirm"></p>
        <button class="btn outline mt-m" id="bookDone">Done</button>
      </div>
    </div>
  </div>
</div>"""


# =====================================================================
def membership_body(C):
    S, M = C["settings"], C["membership"]
    cards = "".join(price_card(p, link_mode="join") for p in M["plans"])
    includes = "".join(
        f'<div class="card"><h3>{e(i["title"])}</h3><p>{e(i["body"])}</p></div>' for i in M["includes"]
    )
    return f"""
<section class="phero">
  <div class="phero-media"><img src="{e(M['page_hero_image'])}" alt="Champions at Broadway"></div>
  <div class="container phero-inner" data-reveal>
    <div class="crumbs"><a href="index.html">Home</a> / <span>Membership</span></div>
    <h1>Join The<br>Family</h1>
    <p>{e(M['page_intro'])}</p>
  </div>
</section>
{marquee(S)}
<section class="section">
  <div class="container">
    <div class="pricing" data-reveal>{cards}</div>
    <div class="grid" style="grid-template-columns:1fr 1fr;gap:16px;margin-top:24px" data-reveal>
      <div class="card" style="display:flex;align-items:center;justify-content:space-between;gap:20px;flex-wrap:wrap">
        <div><h3 style="font-size:1.4rem">Drop-In</h3><p style="font-size:.92rem">{e(M['dropin_desc'])}</p></div>
        <div style="text-align:right"><div class="display" style="font-size:2.2rem;color:var(--gold)">${e(M['dropin_price'])}</div><button class="btn sm join-btn" data-plan="Drop-In" data-price="{e(M['dropin_price'])}">Book</button></div>
      </div>
      <div class="card" style="display:flex;align-items:center;justify-content:space-between;gap:20px;flex-wrap:wrap;border-color:var(--blue)">
        <div><h3 style="font-size:1.4rem">Youth &amp; Scholarship</h3><p style="font-size:.92rem">{e(M['youth_desc'])}</p></div>
        <div style="text-align:right"><div class="display" style="font-size:1.6rem;color:var(--blue-br)">{e(M['youth_label'])}</div><a href="contact.html" class="btn sm blue">Ask Us</a></div>
      </div>
    </div>
  </div>
</section>
<section class="section tight ink2">
  <div class="container">
    <div class="sec-head center" data-reveal><span class="kicker center" style="justify-content:center">{e(M['includes_kicker'])}</span><h2>{e(M['includes_title'])}</h2></div>
    <div class="cards" data-reveal>{includes}</div>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="sec-head center" data-reveal><span class="kicker center" style="justify-content:center">Questions</span><h2>Membership FAQ</h2></div>
    {faq_block(M['faqs'])}
  </div>
</section>
{cta_band()}"""


# =====================================================================
def shop_body(C):
    P = C["products"]
    return f"""
<section class="phero" style="padding-bottom:clamp(30px,5vw,50px)">
  <div class="phero-media"><img src="{e(P['page_hero_image'])}" alt="Broadway team"></div>
  <div class="container phero-inner" data-reveal>
    <div class="crumbs"><a href="index.html">Home</a> / <span>Shop</span></div>
    <h1>The Broadway<br>Drop</h1>
    <p>{e(P['page_intro'])}</p>
  </div>
</section>
<section class="section" style="padding-top:clamp(40px,6vw,70px)">
  <div class="container">
    <div class="filters" id="shopFilters" data-reveal></div>
    <div class="shop-grid" id="shopGrid" data-reveal></div>
  </div>
</section>
<section class="section tight ink2">
  <div class="container text-center" data-reveal style="max-width:640px">
    <span class="kicker center" style="justify-content:center">Ships From The Block</span>
    <h2 class="mt-s" style="font-size:clamp(1.8rem,4.5vw,2.8rem)">Free Local Pickup</h2>
    <p class="mt-s">Order online and grab it at the front desk, or we'll ship anywhere in the US. Members save up to 20% on everything in the shop.</p>
    <a href="membership.html" class="btn mt-m">Become A Member <span class="arw">→</span></a>
  </div>
</section>"""


# =====================================================================
def contact_body(C):
    S, CO = C["settings"], C["contact"]
    hours = "".join(
        f'<div class="hours-row"><span class="d">{e(h["days"])}</span><span class="h">{e(h["time"])}</span></div>'
        for h in S.get("hours", [])
    )
    topics = "".join(f"<option>{e(t)}</option>" for t in CO.get("form_topics", []))
    map_q = S.get("map_query", "").replace(" ", "%20")
    return f"""
<section class="phero" style="padding-bottom:clamp(30px,5vw,50px)">
  <div class="phero-media"><img src="{e(CO['hero_image'])}" alt="Outside Broadway Boxing Gym"></div>
  <div class="container phero-inner" data-reveal>
    <div class="crumbs"><a href="index.html">Home</a> / <span>Contact</span></div>
    <h1>{e(CO['hero_title_line1'])}<br>{e(CO['hero_title_line2'])}</h1>
    <p>{e(CO['hero_intro'])}</p>
  </div>
</section>
<section class="section" id="visit" style="padding-top:clamp(48px,7vw,80px)">
  <div class="container contact-grid">
    <div data-reveal>
      <span class="kicker">Get At Us</span>
      <h2 class="sec-head" style="font-size:clamp(1.9rem,4.5vw,3rem);margin:.3em 0 .8em">Visit The Gym</h2>
      <div class="info-block"><div class="il">Address</div><div class="iv"><a href="https://maps.google.com/?q={map_q}" target="_blank" rel="noopener">{e(S['address_line1'])}<br>{e(S['address_line2'])}</a></div></div>
      <div class="info-block"><div class="il">Phone</div><div class="iv"><a href="tel:{e(S['phone_link'])}">{e(S['phone_display'])}</a></div></div>
      <div class="info-block"><div class="il">Email</div><div class="iv"><a href="mailto:{e(S['email'])}">{e(S['email'])}</a></div></div>
      <div class="info-block"><div class="il">Hours</div>{hours}</div>
      <div class="map-frame mt-m"><iframe title="Broadway Boxing Gym map" loading="lazy" src="https://www.google.com/maps?q={map_q}&output=embed"></iframe></div>
    </div>
    <div data-reveal data-d="1">
      <div class="card" style="padding:clamp(28px,4vw,44px)">
        <span class="kicker">Send A Message</span>
        <h2 style="font-size:clamp(1.7rem,4vw,2.4rem);margin:.4em 0 1em">{e(CO['form_title'])}</h2>
        <form id="contactForm">
          <div class="field row"><div><label>First Name</label><input name="first" required></div><div><label>Last Name</label><input name="last" required></div></div>
          <div class="field"><label>Email</label><input type="email" name="email" required></div>
          <div class="field"><label>I'm interested in</label><select name="topic">{topics}</select></div>
          <div class="field"><label>Message</label><textarea name="msg" rows="4" placeholder="Tell us what's up..."></textarea></div>
          <button class="btn block lg" type="submit">Send It <span class="arw">→</span></button>
          <p class="form-note">Demo form — ready to connect to your email, CRM, or Formspree.</p>
        </form>
      </div>
    </div>
  </div>
</section>
{cta_band()}"""


# =====================================================================
def build(page, C):
    S = C["settings"]
    P = C["products"]["items"]
    page("index.html", "Broadway Boxing Gym — South Central L.A.",
         "Broadway Boxing Gym is a South Central L.A. landmark reborn — a mecca for boxing and a home for the neighborhood. Classes, membership, merch. Your first class is free.",
         "index.html", home_body(C), S, data={"products": P}, scripts='<script src="assets/js/shop.js"></script>')
    page("story.html", "The Gym — Broadway Boxing",
         "South Central's fight gym since 1977. Real boxing, real champions, built for the everyday warrior — where music, sport, and street share a corner.",
         "story.html", story_body(C), S)
    page("creed.html", "The Creed — Broadway Boxing",
         "The Broadway Boxing creed. Hard times make hard men. Break the cycle — boxing makes hard men. South Central's fight gym since 1977.",
         "creed.html", creed_page(C), S)
    page("classes.html", "Classes & Schedule — Broadway Boxing Gym",
         "Fundamentals, The 12 Rounds, sparring, youth development, women's boxing and conditioning. See the weekly schedule and book in seconds. First class free.",
         "classes.html", classes_body(C), S,
         data={"coaches": C["coaches"]["items"], "schedule": C["schedule"]},
         scripts='<script src="assets/js/coaches.js"></script>\n<script src="assets/js/schedule.js"></script>')
    # schedule.html kept as a thin redirect for old links / SEO — merged into classes.html
    _write_redirect(page, S, "schedule.html", "classes.html#schedule")
    page("membership.html", "Membership — Broadway Boxing Gym",
         "Honest, month-to-month membership at Broadway Boxing Gym. Open gym, class packs, unlimited, drop-in, and community youth pricing. No contracts.",
         "membership.html", membership_body(C), S, scripts='<script src="assets/js/membership.js"></script>')
    page("shop.html", "Shop — Broadway Boxing Gym",
         "The Broadway Drop. Heavyweight tees, hoodies, coach jackets, gloves, wraps and more. Wear the block — every purchase funds the youth program.",
         "shop.html", shop_body(C), S, data={"products": P}, scripts='<script src="assets/js/shop.js"></script>')
    page("contact.html", "Contact & Visit — Broadway Boxing Gym",
         "Visit Broadway Boxing Gym at 10730 S Broadway, Los Angeles. Hours, directions, and how to reach us for classes, youth sign-ups, and events.",
         "contact.html", contact_body(C), S, scripts='<script src="assets/js/forms.js"></script>')
