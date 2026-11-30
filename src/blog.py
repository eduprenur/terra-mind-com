from common import *

B = "https://promimente.wordpress.com/"
FEATURED = ("Nuestra historia", "1 de mayo de 2026", "Historia",
            "Nuestra historia de unión empieza con una separación. Cómo un problema de salud y un tratamiento con plantas nos llevaron a entender que la salud personal, la salud del suelo y la libertad están conectadas.",
            B + "2023/05/01/nuestra-historia/")

POSTS = [
    ("No existe falta de tiempo sino de prioridades", "13 oct 2026", "Hábitos", "Una historia de supervivencia en el desierto de Gobi para preguntarte qué priorizas.", "2023/10/13/no-existe-falta-de-tiempo-sino-de-prioridades/"),
    ("No somos la especie más inteligente", "25 abr 2026", "Hongos y plantas", "Plantas y hongos muestran una forma de inteligencia. Por qué los adaptógenos apuntan a la causa y no solo al síntoma.", "2023/04/25/no-somos-la-especie-mas-inteligente/"),
    ("Conexión cerebro-intestino", "1 mar 2026", "Mente", "El sistema nervioso entérico y la microbiota: cómo tu “segundo cerebro” influye en la digestión, el ánimo y la salud mental.", "2023/03/01/conexion-cerebro-intestino/"),
    ("Escuchar las emociones", "21 feb 2026", "Mente", "Observar las emociones como sensaciones físicas durante la meditación, sin juzgarlas, hasta que pasan.", "2023/02/21/escuchar-las-emociones/"),
    ("La psilocibina como medicina", "14 feb 2026", "Psicodélicos", "Lo que dice la investigación reciente sobre psicodélicos y salud, y qué universidades los están estudiando.", "2023/02/14/la-psilocibina-como-medicina/"),
    ("La práctica ancestral de la meditación", "31 ene 2026", "Hábitos", "Una meditación guiada en video, enfocada en la respiración.", "2023/01/31/la-practica-ancestral-de-la-meditacion/"),
    ("Introducción a los enteógenos y la psilocibina", "25 ene 2026", "Psicodélicos", "Qué son, para qué se usan, cuáles son sus riesgos y quiénes no deberían consumirlos.", "2023/01/25/introduccion-a-los-enteogenos-y-la-psilocibina/"),
    ("Nuestros rituales de la mañana", "13 dic 2026", "Hábitos", "Meditación, lectura, escritura, ejercicio y té: así empieza el día nuestro equipo.", "2022/12/13/nuestros-rituales-de-la-manana/"),
    ("La calidad de los ingredientes es lo que cuenta", "13 dic 2026", "Hongos y plantas", "Cómo seleccionamos y procesamos nuestros ingredientes, y qué aporta cada hongo y planta que usamos.", "2022/12/13/la-calidad-de-los-ingredientes-es-lo-que-cuenta/"),
    ("4 mitos y verdades de los hongos alucinógenos", "30 nov 2026", "Psicodélicos", "Daño, duración, salud mental y adicción: cuatro creencias comunes, revisadas.", "2022/11/30/4-mitos-y-verdades-de-los-hongos-alucinogenos/"),
    ("Formas de consumir extractos de hongos y plantas", "30 nov 2026", "Hábitos", "Ideas de nuestro equipo y de nuestros clientes para mezclar los extractos en bebidas y comidas.", "2022/11/30/formas-de-consumir-extractos-de-hongos-y-plantas-promimente/"),
    ("La adaptación más importante", "4 oct 2026", "Mente", "Aprender de forma continua y los hábitos que mantienen el cerebro ágil.", "2022/10/04/la-adaptacion-mas-importante/"),
    ("La diferencia entre la felicidad y la infelicidad", "27 sep 2026", "Mente", "Por qué un mismo hecho se siente bien para unos y mal para otros.", "2022/09/27/la-diferencia-entre-la-felicidad-y-la-infelicidad/"),
    ("¿Qué es la neuroplasticidad?", "20 sep 2026", "Mente", "La capacidad del cerebro de dejar patrones viejos y formar nuevos, explicada con la imagen de un sendero en el bosque.", "2022/09/20/que-es-la-neuroplasticidad/"),
    ("¿Qué son los nootrópicos?", "14 sep 2026", "Hongos y plantas", "Sustancias que apoyan la cognición: de la cafeína y la melena de león a la L-teanina, la cúrcuma y el magnesio.", "2022/09/14/que-son-los-nutropicos/"),
    ("Mejor con ventaja que sin ella", "29 ago 2026", "Hábitos", "Nuestros retos personales como fuente de nuestras mayores ventajas.", "2022/08/29/hello-world/"),
    ("De adelante hacia atrás", "29 ago 2026", "Hábitos", "Planificar primero el descanso y después el trabajo.", "2022/08/29/de-adelante-hacia-atras/"),
]

_M = {'ene':1,'feb':2,'mar':3,'abr':4,'may':5,'jun':6,'jul':7,'ago':8,'sep':9,'oct':10,'nov':11,'dic':12}
POSTS.sort(key=lambda p: (int(p[1].split()[2]), _M[p[1].split()[1]], int(p[1].split()[0])), reverse=True)

def chip(cat):
    return f'<span style="display: inline-block; padding: 4px 10px; border-radius: 4px; background: {SAGE}; color: {G}; font-size: 12px; font-weight: 500; letter-spacing: 0.06em">{cat}</span>'

def body():
    t, d, c, s, u = FEATURED
    cards = "\n".join(f'''    <article style="border: 1px solid {CLAY}; border-radius: 16px; padding: 28px; display: flex; flex-direction: column; gap: 12px">
      <div style="display: flex; align-items: center; justify-content: space-between; gap: 12px">{chip(cat)}<span style="font-size: 13px; color: {CLAY}">{date}</span></div>
      <h2 style="margin: 4px 0 0; font-family: {SERIF}; font-weight: 500; font-size: 24px; line-height: 1.25; text-wrap: balance">{title}</h2>
      <p style="margin: 0; font-size: 15px; line-height: 1.65; flex: 1">{summ}</p>
      <a href="{B}{path}" target="_blank" rel="noopener" style="font-size: 15px; font-weight: 500">Leer artículo ↗</a>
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
      <a href="{u}" target="_blank" rel="noopener" style="{BTN}; background: {CREAM}; color: {G}">Leer artículo ↗</a>
    </div>
  </article>
</section>

<section style="{WRAP}; padding-top: 56px">
  <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 24px">
{cards}
  </div>
</section>'''

ROOT = page("blog", body())
