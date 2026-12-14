"""Regenerate the static site in ../site from the page sources."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import home, blog, tt, lm
from common import to_static
ROOT = os.path.join(os.path.dirname(__file__), "..", "site")
pages = [
    ("index.html", "Terra Mind · Extractos de hongos medicinales", "Hongos, plantas, adaptógenos y nootrópicos naturales. Envío gratis a todo el Ecuador.", home.ROOT),
    ("blog/index.html", "Blog · Terra Mind", "Hongos, plantas, mente y hábitos: lo que vamos aprendiendo sobre cuidar la salud de forma natural.", blog.ROOT),
    ("turkey-tail/index.html", "Turkey Tail · Extracto de hongos · Terra Mind", "Extracto de Turkey Tail (Trametes versicolor): soporte para el sistema inmunológico. 100% natural, sin aditivos.", tt.ROOT),
    ("lions-mane/index.html", "Lion's Mane · Extracto de hongos · Terra Mind", "Extracto de Lion's Mane (Hericium erinaceus): sistema nervioso y salud mental. 100% natural, sin aditivos.", lm.ROOT),
]
for path, title, desc, root in pages:
    out = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(to_static(title, desc, root))
print("Built", len(pages), "pages")

# Blog articles
import posts
for path, key in posts.PAGES:
    out = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(posts.to_static(key))
print("Built", len(posts.PAGES), "blog articles")

# QR pages (lean, for mobile data) + their design canvas artboards
import qr
CANVAS = os.path.join(os.path.dirname(__file__), "..", "..", "qr-canvas", "project")
os.makedirs(CANVAS, exist_ok=True)
for path, board, title, desc, fn in qr.PAGES:
    out = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(qr.to_static(title, desc, fn()))
    open(os.path.join(CANVAS, board), "w", encoding="utf-8").write(qr.to_canvas(title, fn(), 390, {"Main.dc.html": 844, "TurkeyTail.dc.html": 2100}[board]))
print("Built", len(qr.PAGES), "QR pages")
