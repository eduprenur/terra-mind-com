"""Shared pieces for the Terra Mind website: one source, two outputs (design canvas + static site)."""

G = "#2c4a3e"; CLAY = "#8b5e3c"; SAGE = "#a8b5a2"; CREAM = "#f5f0e6"; REISHI = "#7a3e2e"; GOLD = "#c9a66b"
SERIF = "'Playfair Display', Georgia, serif"
SANS = "Inter, system-ui, sans-serif"

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400&amp;family=Inter:wght@400;500&amp;display=swap" rel="stylesheet">'

STYLE = f"""body{{margin:0;background:{CREAM};color:{G};font-family:{SANS}}}
*{{box-sizing:border-box}}
a{{color:{G}}}a:hover{{color:{REISHI}}}
img{{max-width:100%}}
details>summary{{cursor:pointer;list-style:none}}
details>summary::-webkit-details-marker{{display:none}}
details[open] .plus{{transform:rotate(45deg)}}"""

WRAP = "max-width: 1200px; margin: 0 auto; padding: 0 24px"
EYEBROW = f"margin: 0; font-size: 12px; font-weight: 500; letter-spacing: 0.18em; text-transform: uppercase; color: {CLAY}"
H2 = f"margin: 0; font-family: {SERIF}; font-weight: 500; font-size: 40px; line-height: 1.15; text-wrap: balance"
BODY = "font-size: 17px; line-height: 1.7; text-wrap: pretty"
BTN = f"display: inline-flex; align-items: center; justify-content: center; min-height: 48px; padding: 12px 28px; border-radius: 8px; background: {G}; color: {CREAM}; font-size: 15px; font-weight: 500; text-decoration: none"
BTN2 = f"display: inline-flex; align-items: center; justify-content: center; min-height: 48px; padding: 12px 28px; border-radius: 8px; border: 1px solid {G}; color: {G}; font-size: 15px; font-weight: 500; text-decoration: none"

TRUCK = f'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="{G}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 6h11v10H3zM14 9h4l3 3v4h-7"></path><circle cx="7" cy="17.5" r="1.6"></circle><circle cx="17" cy="17.5" r="1.6"></circle></svg>'


WA_ICON = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 20l1.3-3.9A8 8 0 1 1 8 18.8z"></path><path d="M9 9.5c.3 1.8 1.7 3.6 3.6 4.4l1.2-1 1.7.8-.3 1.4c-2.9.2-6.6-3-6.9-6l1.4-.4.8 1.7z"></path></svg>'


def nav(active):
    def item(key, label):
        cur = ' aria-current="page"' if key == active else ''
        deco = "underline" if key == active else "none"
        return f'<a href="@@{key}@@"{cur} style="text-decoration: {deco}; text-underline-offset: 6px">{label}</a>'
    return f'''<div style="background: {G}; color: {CREAM}; text-align: center; font-size: 13px; letter-spacing: 0.06em; padding: 9px 16px">Envío gratis a todo el Ecuador</div>
<header style="border-bottom: 1px solid {SAGE}; background: {CREAM}">
  <div style="{WRAP}; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 16px; padding-top: 16px; padding-bottom: 16px">
    <a href="@@home@@" style="font-family: {SERIF}; font-size: 26px; font-weight: 500; text-decoration: none; color: {G}">Terra Mind</a>
    <nav aria-label="Principal" style="display: flex; flex-wrap: wrap; align-items: center; gap: 28px; font-size: 15px">
      {item("home", "Inicio")}
      {item("tt", "Turkey Tail")}
      {item("lm", "Lion's Mane")}
      {item("blog", "Blog")}
      <a href="https://wa.me/593939766616?text=Hola%2C%20quiero%20comprar" target="_blank" rel="noopener" style="display: inline-flex; align-items: center; justify-content: center; gap: 8px; min-height: 44px; padding: 10px 22px; border-radius: 999px; background: #25D366; color: #0b2e1a; font-size: 15px; font-weight: 600; text-decoration: none">{WA_ICON}Comprar</a>
    </nav>
  </div>
</header>'''


def footer():
    return f'''<footer style="background: {G}; color: {CREAM}; margin-top: 96px">
  <div style="{WRAP}; padding-top: 64px; padding-bottom: 40px; display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 40px">
    <div>
      <img src="@@img_logo_cream@@" alt="Terra Mind, medicinal mushroom extracts" style="width: 220px; height: auto; display: block">
    </div>
    <div style="display: flex; flex-direction: column; gap: 12px; font-size: 15px">
      <p style="margin: 0; font-size: 12px; font-weight: 500; letter-spacing: 0.18em; text-transform: uppercase; color: {GOLD}">Explora</p>
      <a href="@@home@@" style="color: {CREAM}">Inicio</a>
      <a href="@@tt@@" style="color: {CREAM}">Turkey Tail</a>
      <a href="@@lm@@" style="color: {CREAM}">Lion's Mane</a>
      <a href="@@blog@@" style="color: {CREAM}">Blog</a>
    </div>
    <div style="display: flex; flex-direction: column; gap: 12px; font-size: 15px; line-height: 1.6">
      <p style="margin: 0; font-size: 12px; font-weight: 500; letter-spacing: 0.18em; text-transform: uppercase; color: {GOLD}">Terra Mind</p>
      <p style="margin: 0">Cuerpo y mente sana en suelo sano.</p>
      <p style="margin: 0">Envío gratis a todo el Ecuador.</p>
      <div style="display: flex; gap: 12px; margin-top: 4px">
        <a href="https://www.instagram.com/terra.mind/" target="_blank" rel="noopener" aria-label="Terra Mind en Instagram (@terra.mind)" style="display: inline-flex; align-items: center; justify-content: center; width: 44px; height: 44px; border: 1px solid {SAGE}; border-radius: 8px; color: {CREAM}">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"></rect><circle cx="12" cy="12" r="4"></circle><circle cx="17.5" cy="6.5" r="0.6" fill="currentColor"></circle></svg>
        </a>
        <a href="https://www.facebook.com/1453091681223649" target="_blank" rel="noopener" aria-label="Terra Mind en Facebook" style="display: inline-flex; align-items: center; justify-content: center; width: 44px; height: 44px; border: 1px solid {SAGE}; border-radius: 8px; color: {CREAM}">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 8h3V4h-3a4 4 0 0 0-4 4v3H7v4h3v6h4v-6h3l1-4h-4V8.5a.5.5 0 0 1 .5-.5z"></path></svg>
        </a>
      </div>
    </div>
  </div>
  <div style="{WRAP}; padding-bottom: 40px">
    <p style="margin: 0; padding-top: 24px; border-top: 1px solid {SAGE}; font-size: 13px; line-height: 1.6; color: {CREAM}">© 2026 Terra Mind · terra-mind.com. Nuestros productos no pretenden diagnosticar, tratar, curar ni prevenir ninguna enfermedad y no reemplazan un tratamiento médico.</p>
  </div>
</footer>'''


def page(active, body):
    return f'<div style="font-family: {SANS}; color: {G}; background: {CREAM}; min-width: 0">\n{nav(active)}\n<main>\n{body}\n</main>\n{footer()}\n</div>'


CANVAS_LINKS = {"home": "Main.dc.html", "blog": "Blog.dc.html", "tt": "TurkeyTail.dc.html", "lm": "LionsMane.dc.html"}
STATIC_LINKS = {"home": "/", "blog": "/blog/", "tt": "/turkey-tail/", "lm": "/lions-mane/"}
# one link key per blog article: @@post_<key>@@
from posts_meta import POSTS as _POSTS
for _p in _POSTS:
    CANVAS_LINKS["post_" + _p[0]] = f"Post-{_p[0]}.dc.html"
    STATIC_LINKS["post_" + _p[0]] = f"/blog/{_p[0]}/"
CANVAS_IMG = {"img_bottle": "/_blob/b248a15c27021144ac004b486a865dcd",
              "img_logo": "/_blob/c0f3c055d12214464c9847908471d247",
              "img_logo_cream": "/_blob/aed112ca4d012e4c230c2e152d11d559",
              "img_cert": "/_blob/47e067729cf5dc0fe1e6a5cc5c409c1b",
              "img_lm_bottle": "/_blob/d1cdd98a82f9497f8f267e14e51724bc"}
STATIC_IMG = {"img_bottle": "/assets/frascos-turkey-tail.jpg",
              "img_logo": "/assets/terra-mind-logo.svg",
              "img_logo_cream": "/assets/terra-mind-logo-cream.svg",
              "img_cert": "/assets/certificaciones.png",
              "img_lm_bottle": "/assets/frascos-lions-mane.jpg"}


def fill(s, links, imgs):
    for k, v in {**links, **imgs}.items():
        s = s.replace(f"@@{k}@@", v)
    assert "@@" not in s, s[s.index("@@")-80:s.index("@@")+40]
    return s


def to_canvas(title, root, w, h):
    root = fill(root, CANVAS_LINKS, CANVAS_IMG)
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONTS}
<style>
{STYLE}
</style>
</helmet>
{root}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''


def to_static(title, desc, root):
    root = fill(root, STATIC_LINKS, STATIC_IMG)
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{FONTS}
<style>
{STYLE}
</style>
</head>
<body>
{root}
</body>
</html>
'''


WA_NUMBER = "593939766616"
WA_ICON = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 20l1.3-3.9A8 8 0 1 1 8 18.8z"></path><path d="M9 9.5c.3 1.8 1.7 3.6 3.6 4.4l1.2-1 1.7.8-.3 1.4c-2.9.2-6.6-3-6.9-6l1.4-.4.8 1.7z"></path></svg>'


def wa_button(product, extra=""):
    from urllib.parse import quote
    url = f"https://wa.me/{WA_NUMBER}?text=" + quote(f"Hola, quiero comprar {product}")
    style = "display: inline-flex; align-items: center; justify-content: center; gap: 10px; min-height: 52px; padding: 14px 30px; border-radius: 999px; background: #25D366; color: #0b2e1a; font-size: 16px; font-weight: 600; text-decoration: none; box-shadow: 0 6px 18px rgba(37, 211, 102, 0.35)"
    return f'<a href="{url}" target="_blank" rel="noopener" style="{style}{extra}">{WA_ICON}Pedir por WhatsApp</a>'
