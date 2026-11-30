from common import *

def quote_card(text, who, dark=False):
    bg = f"background: {G}; color: {CREAM}" if dark else f"background: {CREAM}; border: 1px solid {CLAY}"
    meta = GOLD if dark else CLAY
    return f'''<figure style="margin: 0; {bg}; border-radius: 16px; padding: 28px 32px; display: flex; flex-direction: column; gap: 14px">
        <p style="margin: 0; font-size: 12px; font-weight: 500; letter-spacing: 0.18em; text-transform: uppercase; color: {meta}">109 reseñas</p>
        <blockquote style="margin: 0; font-family: {SERIF}; font-style: italic; font-size: 21px; line-height: 1.45">“{text}”</blockquote>
        <figcaption style="font-size: 14px; color: {meta if not dark else CREAM}">{who}</figcaption>
      </figure>'''

def icon(path):
    return f'<svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="{GOLD}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg>'

BENEFITS = [
    ("Menos ansiedad", '<path d="M3 12c2-3 4-3 6 0s4 3 6 0 4-3 6 0"></path>'),
    ("Resiliente ante el estrés", '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"></path>'),
    ("Mejor memoria", '<path d="M12 3l2.2 5.6L20 9.3l-4.4 3.9 1.3 5.8L12 16l-4.9 3 1.3-5.8L4 9.3l5.8-.7z"></path>'),
    ("Capacidad de concentración", '<circle cx="12" cy="12" r="8"></circle><circle cx="12" cy="12" r="4"></circle><circle cx="12" cy="12" r="0.8"></circle>'),
]

FAQ = [
    ("¿De dónde provienen los ingredientes?", "De fincas certificadas en California o cosecha natural en los bosques del norte de Estados Unidos y Canadá. Compramos directamente de compañías europeas y estadounidenses con certificados de trazabilidad."),
    ("¿Existen estudios que avalan las propiedades de las plantas y hongos que contienen sus productos?", 'Todos nuestros ingredientes son seleccionados por la evidencia científica que comprueba sus propiedades medicinales. Te recomendamos visitar nuestro <a href="@@blog@@">blog</a>, donde tenemos referencias a fuentes serias.'),
    ("¿Hay alguna contraindicación?", "Puede ser tomado por personas que llevan una dieta keto. Consulta a un profesional de la salud antes de consumirlo si estás embarazada, lactando, bajo tratamiento médico o tienes alguna condición, y mantenlo fuera del alcance de los niños."),
    ("¿Puedo tomarlo en ayunas?", "Terra Mind no contiene azúcar, por lo que no produce picos de insulina. Sin embargo, durante el proceso de extracción y para conservar el producto se usa alcohol. Se lo puede evaporar agregando el extracto a un té hirviendo y, al hacerlo, eliminar la posibilidad de cortar la autofagia deseada del ayuno."),
    ("¿Venden al por mayor?", "No, únicamente en ferias orgánicas y directamente."),
    ("¿Los productos contienen azúcar?", "No, nuestros productos no contienen azúcar."),
    ("¿Contiene hongos mágicos?", "Nos encantaría poder incluir hongos con psilocibina por sus magníficas propiedades para la salud mental y del sistema nervioso. Sin embargo, en este momento no existe el marco legal que nos permita hacerlo, pero apenas exista, ¡cuenta con ello!"),
    ("¿Sus productos son orgánicos?", "¡Son más que eso! Nuestro compromiso con la tierra es serio, por lo tanto adoptamos prácticas que promueven la regeneración de suelos, asegurando la fertilidad y salud de la tierra para nuestros consumidores y futuras generaciones."),
    ("¿Cuánto tiempo me duraría el producto?", "Si lo tomas a diario (que es lo que te recomendamos hacer) y en la dosis propuesta (2 goteros diarios), dura un mes. ¡Agrega nuestros extractos a tu café o té de las mañanas y nota la diferencia!"),
    ("¿En cuánto tiempo se pueden ver los efectos?", "La respuesta depende de cada organismo y de qué tan saludables sean tus hábitos. Es recomendable tomar el producto a diario para que puedas recibir sus beneficios."),
    ("¿Me va a ayudar a dormir mejor?", "¡Así es! Al contener adaptógenos que le ayudan a tu cuerpo a hacerse resiliente al estrés, tu cuerpo aprende a mantenerse relajado durante el día y la calidad del sueño mejora naturalmente como efecto de esta nueva habilidad."),
    ("¿Cómo se lo toma?", "Agrega el extracto a tu bebida preferida o a cualquier comida, para que la familia lo consuma sin darse cuenta."),
]

INGREDIENTS = [
    ("Melena de León", "Ayuda a mantener la concentración y mejorar la memoria.", None),
    ("Reishi", "Poderoso adaptógeno que brinda bienestar emocional y mental.", None),
    ("Turkey Tail", "Actúa directamente sobre el sistema inmune y el sistema nervioso central.", "@@tt@@"),
]

LATEST = [
    ("No existe falta de tiempo sino de prioridades", "13 de octubre de 2023", "Una historia de supervivencia en el desierto de Gobi para preguntarte qué priorizas.", "https://promimente.wordpress.com/2023/10/13/no-existe-falta-de-tiempo-sino-de-prioridades/"),
    ("Nuestra historia", "1 de mayo de 2023", "Cómo un problema de salud y un tratamiento con plantas nos llevaron a unir salud personal, salud del suelo y libertad.", "https://promimente.wordpress.com/2023/05/01/nuestra-historia/"),
    ("No somos la especie más inteligente", "25 de abril de 2023", "Plantas y hongos muestran una forma de inteligencia. Por qué los adaptógenos apuntan a la causa y no solo al síntoma.", "https://promimente.wordpress.com/2023/04/25/no-somos-la-especie-mas-inteligente/"),
]

REVIEWS = [
    ("La verdad, me siento de locos. ¿Has visto la película Limitless? Así me siento.", "Gonzalo C."),
    ("Me encantó. Sentí que todo el día estuve alerta y mi cerebro no tuvo el bajón de la tarde. Y sin café.", "David G."),
    ("Solo los dos primeros días sentí algo de ansiedad, pero nada más. Diría que sí, más enfocada.", "Caro B."),
    ("Siento más lucidez.", "Ramiro E."),
]

def body():
    benefits = "\n".join(f'''      <div style="display: flex; flex-direction: column; align-items: center; gap: 14px; text-align: center; padding: 8px">
        {icon(p)}
        <p style="margin: 0; font-family: {SERIF}; font-size: 22px; line-height: 1.3">{t}</p>
      </div>''' for t, p in BENEFITS)
    faq = "\n".join(f'''      <details style="border-bottom: 1px solid {SAGE}; padding: 18px 0">
        <summary style="display: flex; justify-content: space-between; align-items: flex-start; gap: 16px; font-size: 17px; font-weight: 500; line-height: 1.45">{q}<span class="plus" aria-hidden="true" style="flex: none; font-size: 24px; line-height: 1; color: {CLAY}; transition: transform .2s">+</span></summary>
        <p style="margin: 12px 0 0; font-size: 16px; line-height: 1.7">{a}</p>
      </details>''' for q, a in FAQ)
    ingredients = "\n".join(f'''      <div style="background: {CREAM}; border: 1px solid {CLAY}; border-radius: 16px; padding: 32px; display: flex; flex-direction: column; gap: 12px">
        <h3 style="margin: 0; font-family: {SERIF}; font-weight: 500; font-size: 26px">{n}</h3>
        <p style="margin: 0; font-size: 16px; line-height: 1.65; flex: 1">{d}</p>
        {f'<a href="{l}" style="font-size: 15px; font-weight: 500">Ver producto</a>' if l else ''}
      </div>''' for n, d, l in INGREDIENTS)
    latest = "\n".join(f'''      <article style="border-top: 1px solid {G}; padding-top: 20px; display: flex; flex-direction: column; gap: 10px">
        <p style="margin: 0; font-size: 13px; color: {CLAY}">{d}</p>
        <h3 style="margin: 0; font-family: {SERIF}; font-weight: 500; font-size: 24px; line-height: 1.25">{t}</h3>
        <p style="margin: 0; font-size: 15px; line-height: 1.65">{s}</p>
        <a href="{u}" target="_blank" rel="noopener" style="font-size: 15px; font-weight: 500">Leer artículo ↗</a>
      </article>''' for t, d, s, u in LATEST)
    reviews = "\n".join(f'''      <figure style="margin: 0; border: 1px solid {CLAY}; border-radius: 16px; padding: 32px; display: flex; flex-direction: column; gap: 18px">
        <blockquote style="margin: 0; font-family: {SERIF}; font-style: italic; font-size: 22px; line-height: 1.45; flex: 1">“{q}”</blockquote>
        <figcaption style="font-size: 14px; color: {CLAY}"><span style="font-weight: 500; color: {G}">{n}</span> · Cliente</figcaption>
      </figure>''' for q, n in REVIEWS)
    return f'''<section style="{WRAP}; padding-top: 72px; padding-bottom: 72px; display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 56px; align-items: center">
  <div style="display: flex; flex-direction: column; gap: 22px">
    <p style="{EYEBROW}">Hongos, plantas, adaptógenos y nootrópicos</p>
    <h1 style="margin: 0; font-family: {SERIF}; font-weight: 500; font-size: 60px; line-height: 1.05; text-wrap: balance">Cuerpo y mente sana en suelo sano</h1>
    <h2 style="margin: 0; font-family: {SERIF}; font-weight: 400; font-style: italic; font-size: 24px; color: {CLAY}">Obtén salud de forma natural</h2>
    <p style="margin: 0; {BODY}; max-width: 520px">Terra Mind es la selección perfecta de hongos, plantas, adaptógenos y nootrópicos naturales que tu cerebro necesita.</p>
    <div style="display: flex; flex-wrap: wrap; gap: 12px">
      <a href="@@tt@@" style="{BTN}">Conoce Turkey Tail</a>
      <a href="@@blog@@" style="{BTN2}">Lee el blog</a>
    </div>
    <p style="margin: 0; display: flex; align-items: center; gap: 10px; font-size: 15px">{TRUCK}Envío gratis a todo el Ecuador.</p>
  </div>
  <div style="display: flex; flex-direction: column; gap: 20px">
    <img src="@@img_bottle@@" alt="Frascos gotero de Turkey Tail de Terra Mind" style="width: 100%; height: 420px; object-fit: cover; border-radius: 16px; display: block">
    {quote_card("Soy un fanático de cuidar la salud de forma natural y, desde que tomo los productos de Terra Mind, he notado que mi sistema inmunológico se ha fortalecido.", "Ignacio Salvador, gerente financiero y futbolista")}
  </div>
</section>

<section style="border-top: 1px solid {SAGE}">
  <div style="{WRAP}; padding-top: 88px; padding-bottom: 88px; display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 56px; align-items: center">
    <div style="display: flex; flex-direction: column; gap: 20px">
      <p style="{EYEBROW}">Bienestar mental</p>
      <h2 style="{H2}">Adaptógenos y nootrópicos naturales</h2>
      <p style="margin: 0; {BODY}">Todos los extractos de Terra Mind están elaborados con ingredientes orgánicos premium. Hemos combinado los hongos y plantas medicinales más potentes para la salud. Cada uno de los ingredientes que contiene Terra Mind ha sido escogido por sus beneficios únicos para el bienestar mental.</p>
      <p style="margin: 0; display: flex; align-items: center; gap: 10px; font-size: 15px">{TRUCK}Envío gratis a todo el Ecuador.</p>
    </div>
    {quote_card("Los productos de Terra Mind me ayudan a concentrarme y calman mi ansiedad.", "Juan Molina, Start Up advocate y diseñador", dark=True)}
  </div>
</section>

<section style="background: {G}; color: {CREAM}">
  <div style="{WRAP}; padding-top: 64px; padding-bottom: 64px; display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 32px">
{benefits}
  </div>
</section>

<section style="{WRAP}; padding-top: 96px">
  <div style="max-width: 760px; display: flex; flex-direction: column; gap: 20px">
    <p style="{EYEBROW}">Trazabilidad</p>
    <h2 style="{H2}">La calidad de los ingredientes es lo que cuenta</h2>
    <p style="margin: 0; {BODY}">En Terra Mind elaboramos los extractos directamente para garantizar la trazabilidad de los ingredientes. Toda nuestra materia prima proviene de fincas certificadas y es procesada inmediatamente después de que arriba a nuestro laboratorio, lo que garantiza que contengan altas concentraciones de fenoles, flavonoides y polisacáridos, los biocomponentes que los hacen atractivos para la salud y el bienestar en general.</p>
  </div>
  <div style="margin-top: 40px; display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 24px">
    <div style="background: {SAGE}; border-radius: 16px; padding: 32px; display: flex; flex-direction: column; gap: 12px">
      <h3 style="margin: 0; font-family: {SERIF}; font-weight: 500; font-size: 26px">Origen certificado</h3>
      <p style="margin: 0; font-size: 16px; line-height: 1.65">De fincas certificadas en California o cosecha natural en los bosques del norte de Estados Unidos y Canadá, con certificados de trazabilidad.</p>
      <a href="https://promimente.wordpress.com/2023/05/01/nuestra-historia/" target="_blank" rel="noopener" style="font-size: 15px; font-weight: 500">Conoce nuestra historia ↗</a>
    </div>
    <div style="background: {SAGE}; border-radius: 16px; padding: 32px; display: flex; flex-direction: column; gap: 12px">
      <h3 style="margin: 0; font-family: {SERIF}; font-weight: 500; font-size: 26px">Packaging sustentable</h3>
      <p style="margin: 0; font-size: 16px; line-height: 1.65">Usamos materiales reciclables en el packaging y reducimos en lo posible el uso de plásticos.</p>
    </div>
    <div style="border: 1px solid {CLAY}; border-radius: 16px; padding: 32px; display: flex; flex-direction: column; gap: 16px">
      <h3 style="margin: 0; font-family: {SERIF}; font-weight: 500; font-size: 26px">Certificaciones</h3>
      <img src="@@img_cert@@" alt="Sellos: USDA Organic, Non-GMO Project Verified, Certified Gluten-Free, Certified Vegan, Whole30 Approved, Kosher" style="width: 254px; height: auto; display: block">
    </div>
  </div>
  <div style="margin-top: 24px; background: {G}; color: {CREAM}; border-radius: 16px; padding: 40px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 24px">
    <p style="margin: 0; font-family: {SERIF}; font-size: 32px; line-height: 1.2">Mejora tu bienestar con Terra Mind</p>
    <a href="@@tt@@" style="{BTN}; background: {CREAM}; color: {G}">Comprar Turkey Tail</a>
  </div>
</section>

<section style="{WRAP}; padding-top: 96px">
  <p style="{EYEBROW}">Ingredientes</p>
  <h2 style="{H2}; margin-top: 16px">Ingredientes premium y simples</h2>
  <div style="margin-top: 32px; display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 24px">
{ingredients}
  </div>
</section>

<section id="resenas" style="{WRAP}; padding-top: 96px">
  <p style="{EYEBROW}">Reseñas</p>
  <h2 style="{H2}; margin-top: 16px">Lo que cuentan quienes ya las probaron</h2>
  <p style="margin: 16px 0 0; {BODY}; max-width: 760px">Mensajes reales de clientes sobre nuestras cápsulas de melena de león con niacina, inspiradas en el protocolo que popularizó el micólogo Paul Stamets. Cada experiencia es personal y los resultados pueden variar.</p>
  <div style="margin-top: 32px; display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 24px">
{reviews}
  </div>
</section>

<section id="faq" style="{WRAP}; padding-top: 96px">
  <p style="{EYEBROW}">FAQ</p>
  <h2 style="{H2}; margin-top: 16px">Preguntas y respuestas</h2>
  <div style="margin-top: 24px; display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); column-gap: 48px; align-items: start">
{faq}
  </div>
</section>

<section style="{WRAP}; padding-top: 112px; text-align: center">
  <figure style="margin: 0 auto; max-width: 820px">
    <blockquote style="margin: 0; font-family: {SERIF}; font-style: italic; font-size: 34px; line-height: 1.35; text-wrap: balance">“En el tema de las setas silvestres es fácil saber quién es un experto y quién no: el experto es el que aún está vivo.”</blockquote>
    <figcaption style="margin-top: 18px; font-size: 15px; color: {CLAY}">Donal Henahan</figcaption>
  </figure>
</section>

<section style="{WRAP}; padding-top: 112px">
  <div style="display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 16px">
    <div>
      <p style="{EYEBROW}">Aprende</p>
      <h2 style="{H2}; margin-top: 16px">Blog de Terra Mind</h2>
    </div>
    <a href="@@blog@@" style="{BTN2}">Ver todos los artículos</a>
  </div>
  <div style="margin-top: 32px; display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 32px">
{latest}
  </div>
</section>'''

ROOT = page("home", body())
