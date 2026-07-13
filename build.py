# -*- coding: utf-8 -*-
"""Broadway Boxing Gym — static site generator.
Single source of truth = content/*.json (edited via the /admin CMS).
This script renders those JSON files into deployable static HTML.
Run:  python3 build.py
"""
import os, html, json, glob

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = ROOT
CONTENT_DIR = os.path.join(ROOT, "content")


def load_content():
    data = {}
    for fp in glob.glob(os.path.join(CONTENT_DIR, "*.json")):
        key = os.path.splitext(os.path.basename(fp))[0]
        with open(fp) as f:
            data[key] = json.load(f)
    return data


NAV = [
    ("index.html", "Home"),
    ("story.html", "The Gym"),
    ("creed.html", "The Creed"),
    ("classes.html", "Classes"),
    ("membership.html", "Membership"),
    ("shop.html", "Shop"),
    ("contact.html", "Contact"),
]


def socials_html(S):
    s = S.get("socials", {})
    icons = {
        "instagram": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>',
        "youtube": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 8.4a3 3 0 00-2.1-2.1C18 5.8 12 5.8 12 5.8s-6 0-7.9.5A3 3 0 002 8.4 31 31 0 001.6 12 31 31 0 002 15.6a3 3 0 002.1 2.1c1.9.5 7.9.5 7.9.5s6 0 7.9-.5a3 3 0 002.1-2.1A31 31 0 0022.4 12 31 31 0 0022 8.4z"/><path d="M10 15l5-3-5-3z" fill="currentColor"/></svg>',
        "tiktok": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M16 3v3.2a5.8 5.8 0 004 1.6v3a8.7 8.7 0 01-4-1v5.7A6.5 6.5 0 118.4 9v3.1A3.4 3.4 0 1013 15V3z"/></svg>',
        "x": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M18.9 2H22l-7 8 8.2 12h-6.4l-5-6.6L6 22H3l7.5-8.6L2.5 2h6.6l4.5 6zM17.8 20h1.7L8.3 3.8H6.5z"/></svg>',
    }
    links = ""
    for key, label in [("instagram", "Instagram"), ("youtube", "YouTube"), ("tiktok", "TikTok"), ("x", "X")]:
        url = s.get(key)
        if url:
            links += f'<a href="{html.escape(url)}" aria-label="{label}" target="_blank" rel="noopener">{icons[key]}</a>'
    return f'<div class="socials">{links}</div>'


def head(title, desc, page, extra=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:image" content="assets/img/hero-community.jpg">
<meta name="theme-color" content="#0b0b0d">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=UnifrakturCook:wght@700&family=Oswald:wght@400;500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/styles.css">
{extra}
</head>
<body data-page="{page}">"""


def header(active, S):
    def mklink(href, label):
        cls = ' class="active"' if href == active else ""
        return '<a href="' + href + '"' + cls + '>' + label + '</a>'
    links = "".join(mklink(h, l) for h, l in NAV)
    fcl = html.escape(S.get("free_class_label", "Free First Class"))
    return f"""
<header class="hdr">
  <div class="container hdr-inner">
    <a href="index.html" class="brand" aria-label="Broadway Boxing Gym home"><img src="assets/img/logo.svg" alt="Broadway Boxing Gym"></a>
    <nav class="nav" aria-label="Primary">{links}</nav>
    <div class="hdr-cta">
      <button class="cart-btn" aria-label="Open bag">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 2L3 6v14a2 2 0 002 2h14a2 2 0 002-2V6l-3-4z"/><path d="M3 6h18"/><path d="M16 10a4 4 0 01-8 0"/></svg>
        <span>Bag</span><span class="count" aria-live="polite">0</span>
      </button>
      <a href="classes.html#schedule" class="btn sm">{fcl}</a>
      <button class="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
    </div>
  </div>
</header>
<nav class="mobile-nav" aria-label="Mobile">
  {links}
  <div class="m-cta">
    <a href="classes.html#schedule" class="btn">{fcl}</a>
    <a href="membership.html" class="btn outline">Membership</a>
  </div>
</nav>"""


CART_DRAWER = """
<div class="overlay" id="cartOverlay"></div>
<aside class="drawer" id="cartDrawer" aria-label="Shopping bag">
  <div class="drawer-hd">
    <h3>Your Bag</h3>
    <button class="drawer-close" id="cartClose" aria-label="Close bag">✕</button>
  </div>
  <div class="drawer-body" id="cartBody"></div>
  <div class="drawer-ft">
    <div class="cart-total"><span class="t-lbl">Subtotal</span><span class="t-amt" id="cartTotal">$0.00</span></div>
    <p class="note">Shipping &amp; tax calculated at checkout. Free local pickup at the gym.</p>
    <button class="btn block lg" id="checkoutBtn" disabled>Checkout</button>
  </div>
</aside>"""


def footer(S):
    return f"""
<footer class="footer">
  <div class="container">
    <div class="footer-top">
      <div class="fbrand">
        <img src="assets/img/logo.svg" alt="Broadway Boxing Gym">
        <p>{html.escape(S.get('footer_blurb',''))}</p>
        <div style="display:flex;align-items:center;gap:14px;margin-top:20px">
          <span class="la-hand" style="width:46px;color:var(--bone)" aria-hidden="true"><svg viewBox="0 0 200 200" fill="none"><g stroke="currentColor" stroke-width="19" stroke-linecap="round" stroke-linejoin="round"><path d="M58 40 L58 152 L120 152"/><path d="M120 154 L143 52 L166 154"/><path d="M128 116 L158 116"/></g></svg></span>
          <span class="la la-script" style="font-size:1.7rem;color:var(--bone-dim)">Los Angeles</span>
        </div>
        {socials_html(S)}
      </div>
      <div class="fcol">
        <h4>Train</h4>
        <a href="classes.html">Classes</a>
        <a href="classes.html#schedule">Schedule</a>
        <a href="membership.html">Membership</a>
        <a href="classes.html#coaches">Coaches</a>
        <a href="classes.html#schedule">{html.escape(S.get('free_class_label','Free First Class'))}</a>
      </div>
      <div class="fcol">
        <h4>The Gym</h4>
        <a href="story.html">Our Story</a>
        <a href="story.html#culture">The Culture</a>
        <a href="shop.html">Shop</a>
        <a href="contact.html">Contact</a>
        <a href="contact.html#visit">Visit Us</a>
      </div>
      <div class="fcol newsletter">
        <h4>Join The List</h4>
        <p style="font-size:.9rem;margin-bottom:16px">Drops, fight nights, and community events. No spam, just the block.</p>
        <form data-newsletter>
          <input type="email" placeholder="Your email" required aria-label="Email">
          <button class="btn block sm" type="submit">Sign Up</button>
        </form>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span id="year">2025</span> {html.escape(S.get('brand_name',''))} · {html.escape(S.get('address_line1',''))}, {html.escape(S.get('address_line2',''))}</span>
      <span><a href="contact.html">Privacy</a> · <a href="contact.html">Terms</a> · Built with pride in South Central</span>
    </div>
  </div>
</footer>"""


def js_data(obj):
    """Inline a JSON object as a safe JS global."""
    s = json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")
    return s


def page(filename, title, desc, active, body, S, data=None, scripts=""):
    doc = head(title, desc, active)
    doc += header(active, S)
    doc += body
    doc += CART_DRAWER
    doc += footer(S)
    if data is not None:
        doc += "\n<script>window.BBG_DATA=" + js_data(data) + ";</script>"
    doc += '\n<script src="assets/js/app.js"></script>\n' + scripts
    # Netlify Identity — lets invited team members accept invites & log in to /admin
    doc += (
        '\n<script src="https://identity.netlify.com/v1/netlify-identity-widget.js"></script>'
        '\n<script>if(window.netlifyIdentity){window.netlifyIdentity.on("init",u=>{'
        'if(!u){window.netlifyIdentity.on("login",()=>{document.location.href="/admin/";});}});}</script>'
    )
    doc += "\n</body>\n</html>"
    with open(os.path.join(OUT, filename), "w") as f:
        f.write(doc)
    print("wrote", filename, f"{len(doc)//1024}KB")


if __name__ == "__main__":
    C = load_content()
    import pages
    pages.build(page, C)
    print("BUILD COMPLETE")
