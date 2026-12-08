from common import *

from posts_meta import POSTS as _ALL, FEATURED as _FEAT
_f = next(p for p in _ALL if p[0] == _FEAT)
FEATURED = (_f[1], _f[2], _f[4], _f[5], "@@post_" + _f[0] + "@@")
POSTS = [(p[1], p[3], p[4], p[5], "@@post_" + p[0] + "@@") for p in _ALL if p[0] != _FEAT]

def chip(cat):
    return f'<span style="display: inline-block; padding: 4px 10px; border-radius: 4px; background: {SAGE}; color: {G}; font-size: 12px; font-weight: 500; letter-spacing: 0.06em">{cat}</span>'

def body():
    t, d, c, s, u = FEATURED
    cards = "\n".join(f'''    <article style="border: 1px solid {CLAY}; border-radius: 16px; padding: 28px; display: flex; flex-direction: column; gap: 12px">
      <div style="display: flex; align-items: center; justify-content: space-between; gap: 12px">{chip(cat)}<span style="font-size: 13px; color: {CLAY}">{date}</span></div>
      <h2 style="margin: 4px 0 0; font-family: {SERIF}; font-weight: 500; font-size: 24px; line-height: 1.25; text-wrap: balance">{title}</h2>
      <p style="margin: 0; font-size: 15px; line-height: 1.65; flex: 1">{summ}</p>
      <a href="{path}" style="font-size: 15px; font-weight: 500">Leer artículo</a>
    </article>''' for title, date, cat, summ, path in POSTS)
    return f'''<section style="{WRAP}; padding-top: 80px; padding-bottom: 48px">
  <p style="{EYEBROW}">Aprende</p>
  <h1 style="margin: 16px 0 0; font-family: {SERIF}; font-weight: 500; font-size: 60px; line-height: 1.05">Blog de Terra Mind</h1>
  <p style="margin: 16px 0 0; font-family: {SERIF}; font-style: italic; font-size: 24px; color: {CLAY}">La libertad inicia y termina con la salud de la tierra.</p>
  <p style="margin: 20px 0 0; {BODY}; max-width: 680px">Hongos, plantas, mente y hábitos: lo que vamos aprendiendo sobre cuidar la salud de forma natural.</p>
</section>

<section style="{WRAP}">
  <article style="background: {G}; color: {CREAM}; border-radius: 16px; padding: 48px; display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 32px; align-items: end">
    <div style="display: flex; flex-direction: column; gap: 16px">
      <p style="margin: 0; font-size: 12px; font-weight: 500; letter-spacing: 0.18em; text-transform: uppercase; color: {GOLD}">Destacado · {c} · {d}</p>
      <h2 style="margin: 0; font-family: {SERIF}; font-weight: 500; font-size: 48px; line-height: 1.1">{t}</h2>
    </div>
    <div style="display: flex; flex-direction: column; gap: 20px; align-items: flex-start">
      <p style="margin: 0; font-size: 17px; line-height: 1.7">{s}</p>
      <a href="{u}" style="{BTN}; background: {CREAM}; color: {G}">Leer artículo</a>
    </div>
  </article>
</section>

<section style="{WRAP}; padding-top: 56px">
  <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 24px">
{cards}
  </div>
</section>'''

ROOT = page("blog", body())
