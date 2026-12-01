"""QR pages: a lean product list and lean product pages for visitors on mobile data.
No web fonts, no external requests, one inline stylesheet, images inlined."""
import base64, os
from common import G, CLAY, SAGE, CREAM, REISHI, GOLD
import tt

HERE = os.path.dirname(__file__)
THUMB = "data:image/webp;base64," + base64.b64encode(open(os.path.join(HERE, "tt-thumb.webp"), "rb").read()).decode()
FAVICON = "data:image/svg+xml," + "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%232c4a3e'/%3E%3Cpath d='M6 17a10 10 0 0 1 20 0z' fill='%23f5f0e6'/%3E%3Crect x='13.5' y='17' width='5' height='8' rx='2' fill='%23f5f0e6'/%3E%3C/svg%3E"

CSS = f"""*{{box-sizing:border-box}}
body{{margin:0;background:{CREAM};color:{G};font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}}
a{{color:{G}}}
.w{{max-width:560px;margin:0 auto;padding:0 20px}}
.top{{background:{G};color:{CREAM};padding:14px 0}}
.brand{{font:500 22px Georgia,serif;color:{CREAM};text-decoration:none}}
.eb{{margin:0;font-size:12px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:{CLAY}}}
h1,h2,h3{{font-family:Georgia,serif;font-weight:500;line-height:1.2;margin:0}}
h1{{font-size:30px;margin-top:8px}}
h2{{font-size:26px;margin-top:8px}}
h3{{font-size:21px;margin:32px 0 12px}}
.card{{display:flex;gap:16px;align-items:center;padding:14px;border:1px solid {SAGE};border-radius:12px;background:#fff;text-decoration:none;margin-top:20px}}
.card img{{width:96px;height:96px;border-radius:8px;flex:none}}
.card b{{display:block;font:500 20px Georgia,serif}}
.card span{{display:block;font-size:14px;color:{CLAY}}}
.card i{{display:block;font-style:normal;font-weight:600;margin-top:4px}}
.go{{margin-left:auto;font-size:22px}}
.ben{{border-top:1px solid {SAGE};padding:14px 0}}
.ben b{{display:block}}
.ben p{{margin:4px 0}}
.ben small{{color:{REISHI};font-size:14px}}
ul{{padding-left:20px;margin:16px 0 0}}
li{{margin:6px 0}}
.btn{{display:block;text-align:center;margin-top:28px;padding:14px;border-radius:8px;background:{G};color:{CREAM};font-weight:600;text-decoration:none}}
.back{{display:inline-block;margin-top:18px;font-size:15px}}
.note{{margin-top:28px;padding:14px 16px;border:1px solid {CLAY};border-radius:8px;font-size:13px;line-height:1.5}}
footer{{margin-top:40px;padding:20px 0 28px;border-top:1px solid {SAGE};font-size:14px}}
footer a{{color:{G}}}"""

DISCLAIMER = "*Este producto no pretende diagnosticar, tratar, curar ni prevenir ninguna enfermedad y no reemplaza un tratamiento médico. Consulta a un profesional de la salud antes de consumirlo, especialmente si estás embarazada, lactando o bajo tratamiento."

CANVAS_THUMB = "/_blob/32786735cc77515cc781faa49b55429b"

PRODUCTS = [
    {"slug": "turkey-tail", "name": "Turkey Tail", "sub": "Extracto de hongos · 100 ml",
     "line": "Soporte para el sistema inmunológico.", "price": "$30", "img": THUMB},
]


def header():
    return f'<div class="top"><div class="w"><a class="brand" href="@@qr_list@@">Terra Mind</a></div></div>'


def footer():
    return f'''<footer><div class="w">Encuéntranos en tu feria orgánica favorita.<br><a href="@@site_home@@">terra-mind.com</a> · <a href="https://www.instagram.com/terra.mind/">Instagram</a> · <a href="https://www.facebook.com/1453091681223649">Facebook</a></div></footer>'''


def list_body():
    cards = "\n".join(f'''<a class="card" href="@@qr_{p["slug"]}@@"><img src="{p["img"]}" alt="Frasco de {p["name"]}" width="96" height="96"><div><b>{p["name"]}</b><span>{p["sub"]}</span><span>{p["line"]}</span><i>{p["price"]}</i></div><span class="go" aria-hidden="true">›</span></a>''' for p in PRODUCTS)
    return f'''{header()}
<main class="w" style="padding-top:28px">
<p class="eb">Extractos de hongos medicinales</p>
<h1>Nuestros productos</h1>
{cards}
</main>
{footer()}'''


def tt_body():
    bens = "\n".join(f'<div class="ben"><b>{a}</b><p>{b}</p><small>{c}</small></div>' for a, b, c in tt.TABLE)
    items = "\n".join(f"<li>{t}</li>" for t in tt.BEN)
    return f'''{header()}
<main class="w">
<a class="back" href="@@qr_list@@">‹ Productos</a>
<p class="eb" style="margin-top:20px">El hongo</p>
<h2>Turkey Tail, Cola de Pavo, Trametes Versicolor</h2>
<p>Se lo denomina Turkey Tail o Cola de Pavo por cómo se ve. Su nombre científico es Trametes Versicolor. Se ha usado durante siglos para tratar diferentes dolencias y destaca principalmente por aumentar la salud del sistema inmunológico. Se consume principalmente en forma de extracto o cápsulas; ambas opciones están disponibles en Terra Mind.</p>
<h3>Beneficios Turkey Tail</h3>
{bens}
<ul>
{items}
</ul>
<a class="btn" href="@@site_tt@@">Más info...</a>
<p class="note">{DISCLAIMER}</p>
</main>
{footer()}'''


STATIC_LINKS = {"qr_list": "/product-list-qr/", "qr_turkey-tail": "/product-list-qr/turkey-tail/",
                "site_home": "/", "site_tt": "/turkey-tail/"}
CANVAS_LINKS = {"qr_list": "Main.dc.html", "qr_turkey-tail": "TurkeyTail.dc.html",
                "site_home": "https://terra-mind-com.netlify.app/", "site_tt": "https://terra-mind-com.netlify.app/turkey-tail/"}


def fill(s, links):
    for k, v in links.items():
        s = s.replace(f"@@{k}@@", v)
    assert "@@" not in s
    return s


def to_static(title, desc, body):
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="{G}">
<link rel="icon" href="{FAVICON}">
<style>{CSS}</style>
</head>
<body>
{fill(body, STATIC_LINKS)}
</body>
</html>
'''


def to_canvas(title, body, w, h):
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
<style>{CSS}</style>
</helmet>
<div style="background: {CREAM}; color: {G}; min-height: 100%">
{fill(body, CANVAS_LINKS).replace(THUMB, CANVAS_THUMB)}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''


PAGES = [
    ("product-list-qr/index.html", "Main.dc.html", "Productos · Terra Mind", "Extractos de hongos medicinales Terra Mind.", list_body),
    ("product-list-qr/turkey-tail/index.html", "TurkeyTail.dc.html", "Turkey Tail · Terra Mind", "Turkey Tail (Trametes versicolor): el hongo y sus beneficios.", tt_body),
]
