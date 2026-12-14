from common import *

def x_icon():
    return f'<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="{REISHI}" stroke-width="2.2" stroke-linecap="round" aria-hidden="true" style="flex: none; margin-top: 4px"><path d="M6 6l12 12M18 6L6 18"></path></svg>'

def ok_icon(color=GOLD):
    return f'<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex: none; margin-top: 4px"><path d="M5 12.5l4.5 4.5L19 7"></path></svg>'

RISKY = ["Vive preocupado por el futuro.", "Se enfoca en sus gustos y disgustos.", "Come lo que sea y prefiere entretener su mente más que educarla.", "Mira su salud como una transacción (si me enfermo, me tomo algo)."]
HEALTHY = ["Tiene un millón de sueños para su futuro.", "Se enfoca en sus hábitos.", "Cuida lo que ingresa a su cuerpo (alimentos) y lo que ingresa a su mente (información).", "Mira todo en su vida como una inversión (si invierto en mi salud, esta se multiplicará)."]
FACTS = [("100 ml", "Contenido"), ("100", "Porciones de 1 ml"), ("500 mg", "Extracto por porción"), ("100%", "Natural, sin aditivos")]
TABLE = [("Mejora cognitiva", "Contiene proteínas de factor de crecimiento nervioso.", "Hericenonas y erinacinas"),
         ("Sistema nervioso", "Regenera células nerviosas dañadas.", "Hericenonas y erinacinas"),
         ("Neurodegeneración", "Previene la pérdida de neuroplasticidad.", ""),
         ("Ansiedad", "Es un tratamiento efectivo contra la ansiedad.", ""),
         ("Salud del corazón", "Metabolismo mejorado de grasas y reducción de triglicéridos.", "")]
BEN = ["Mejora habilidades cognitivas.", "Neurogénesis, o reparación y nacimiento de nuevas neuronas.", "Ayuda en la restauración del sistema nervioso.", "Estimula el crecimiento de mielina, proteína que cubre los nervios.", "Previene la neurodegeneración y la demencia.", "Puede evitar o atrasar la aparición de Alzheimer.", "Mejora la memoria.", "Previene la inflamación crónica que aparentemente está correlacionada con la ansiedad y la depresión.", "Reduce la oxidación del colesterol, impidiendo que este se pegue a las arterias y reduciendo así la probabilidad de un infarto."]
STUDIES = [("Neurotrophic properties of the Lion's mane medicinal mushroom", "https://pubmed.ncbi.nlm.nih.gov/24266378/"),
           ("Effects of Hericium erinaceus on amyloid β(25-35) peptide-induced learning and memory deficits in mice", "https://pubmed.ncbi.nlm.nih.gov/21383512/"),
           ("Effects of amycenone on serum levels of tumor necrosis factor-α, interleukin-10, and depression-like behavior in mice after lipopolysaccharide administration", "https://pubmed.ncbi.nlm.nih.gov/26150007/"),
           ("Reduction of depression and anxiety by 4 weeks Hericium erinaceus intake", "https://pubmed.ncbi.nlm.nih.gov/20834180/"),
           ("Hypolipidaemic Effect of Hericium erinaceum Grown in Artemisia capillaris on Obese Rats", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3714447/"),
           ("Composition and antioxidant activity of water-soluble oligosaccharides from Hericium erinaceus", "https://pubmed.ncbi.nlm.nih.gov/25529054/")]

PRODUCT = "Lion's Mane"

def body():
    facts = "\n".join(f'''        <div style="border-top: 1px solid {G}; padding-top: 12px"><p style="margin: 0; font-family: {SERIF}; font-size: 28px">{a}</p><p style="margin: 4px 0 0; font-size: 13px; color: {CLAY}">{b}</p></div>''' for a, b in FACTS)
    risky = "\n".join(f'        <li style="display: flex; gap: 12px">{x_icon()}<span>{t}</span></li>' for t in RISKY)
    healthy = "\n".join(f'        <li style="display: flex; gap: 12px">{ok_icon()}<span>{t}</span></li>' for t in HEALTHY)
    rows = "\n".join(f'''        <tr>
          <th scope="row" style="padding: 18px 16px 18px 0; border-bottom: 1px solid {SAGE}; text-align: left; vertical-align: top; font-weight: 500">{a}</th>
          <td style="padding: 18px 16px; border-bottom: 1px solid {SAGE}; vertical-align: top">{b}</td>
          <td style="padding: 18px 0 18px 16px; border-bottom: 1px solid {SAGE}; vertical-align: top; color: {REISHI}">{c}</td>
        </tr>''' for a, b, c in TABLE)
    ben = "\n".join(f'      <li style="display: flex; gap: 12px">{ok_icon(G)}<span>{t}</span></li>' for t in BEN)
    studies = "\n".join(f'      <li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in STUDIES)
    phase = lambda n, t: f'<div style="border: 1px solid {CLAY}; border-radius: 8px; padding: 20px 24px; display: flex; align-items: baseline; gap: 16px"><span style="font-family: {SERIF}; font-size: 40px; line-height: 1; color: {CLAY}">{n}</span><span style="font-size: 17px; font-weight: 500">{t}</span></div>'
    return f'''<nav aria-label="Ruta" style="{WRAP}; padding-top: 24px; font-size: 14px; color: {CLAY}"><a href="@@home@@" style="color: {CLAY}">Inicio</a> / <span>Lion's Mane</span></nav>

<section id="comprar" style="{WRAP}; padding-top: 32px; padding-bottom: 80px; display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 56px; align-items: center">
  <img src="@@img_lm_bottle@@" alt="Frasco gotero de Lion's Mane de Terra Mind, frente y reverso de la etiqueta" style="width: 100%; height: 560px; object-fit: cover; border-radius: 16px; display: block">
  <div style="display: flex; flex-direction: column; gap: 20px">
    <p style="{EYEBROW}">Extracto de hongos superfood</p>
    <h1 style="margin: 0; font-family: {SERIF}; font-weight: 500; font-size: 64px; line-height: 1">Lion's Mane</h1>
    <p style="margin: 0; font-family: {SERIF}; font-style: italic; font-size: 22px; color: {CLAY}">Melena de león · Hericium erinaceus</p>
    <p style="margin: 0; align-self: flex-start; background: {G}; color: {CREAM}; border-radius: 8px; padding: 10px 18px; font-size: 13px; font-weight: 500; letter-spacing: 0.12em; text-transform: uppercase">Sistema nervioso y salud mental*</p>
    <p style="margin: 0; {BODY}">Destaca principalmente por aumentar las habilidades cognitivas del cerebro, como la memoria o el lenguaje, y por la restauración del sistema nervioso. Extracto de hongos 100% natural, sin aditivos y sin rellenos.</p>
    <div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px 24px">
{facts}
    </div>
    <div style="display: flex; flex-wrap: wrap; align-items: center; gap: 20px; margin-top: 8px">
      <p style="margin: 0; font-family: {SERIF}; font-size: 32px">$30</p>
      {wa_button(PRODUCT)}
      <p style="margin: 0; font-family: {SERIF}; font-style: italic; font-size: 20px; color: {CLAY}">Encuéntranos en tu feria orgánica favorita.</p>
    </div>
    <p style="margin: 0; display: flex; align-items: center; gap: 10px; font-size: 15px">{TRUCK}Envío gratis a todo el Ecuador.</p>
  </div>
</section>

<section style="border-top: 1px solid {SAGE}">
  <div style="{WRAP}; padding-top: 88px">
    <p style="{EYEBROW}">Filosofía</p>
    <h2 style="{H2}; margin-top: 16px">Dos mentalidades frente a la salud</h2>
    <div style="margin-top: 32px; display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 24px">
      <div style="border: 1px solid {CLAY}; border-radius: 16px; padding: 36px">
        <h3 style="margin: 0; font-family: {SERIF}; font-weight: 500; font-size: 26px; color: {REISHI}">Mentalidad riesgosa para la salud</h3>
        <ul style="margin: 20px 0 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 14px; font-size: 16px; line-height: 1.6">
{risky}
        </ul>
      </div>
      <div style="background: {G}; color: {CREAM}; border-radius: 16px; padding: 36px">
        <h3 style="margin: 0; font-family: {SERIF}; font-weight: 500; font-size: 26px">Mentalidad de una persona sana</h3>
        <ul style="margin: 20px 0 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 14px; font-size: 16px; line-height: 1.6">
{healthy}
        </ul>
      </div>
    </div>
    <div style="margin-top: 48px; display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 24px 56px; {BODY}">
      <p style="margin: 0">No es un misterio que necesitamos tener salud física y mental para poder funcionar de forma apropiada; ambos aspectos van de la mano. Los métodos actuales privilegian la creación de dinero para corporaciones, cuyos dueños muchas veces ni siquiera consumen lo que producen, y se olvidan de su razón de existir: el principal indicador de éxito de una organización que busca sanar es la salud de sus clientes.</p>
      <div style="display: flex; flex-direction: column; gap: 16px">
        <p style="margin: 0">Terra Mind combina dos tipos de conocimiento para lograr su propósito: el ancestral de las culturas indígenas latinoamericanas y asiáticas, y el moderno, que abarca las técnicas de aprendizaje más efectivas para conseguir resultados. Así logramos que nuestros clientes obtengan la libertad que necesitan para poder cumplir su misión en esta vida.</p>
        <p style="margin: 0">Nuestros extractos son producidos por nosotros cuidando toda la cadena de valor; así garantizamos su calidad y que contienen todas las propiedades curativas que prometen.</p>
      </div>
    </div>
    <p style="margin: 48px 0 0; padding-top: 32px; border-top: 1px solid {SAGE}; font-family: {SERIF}; font-style: italic; font-size: 34px; line-height: 1.3; text-align: center; text-wrap: balance">Sin un cuerpo y mente sanos, somos esclavos de ambos.</p>
  </div>
</section>

<section style="{WRAP}; padding-top: 96px; display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 56px">
  <div style="display: flex; flex-direction: column; gap: 18px">
    <p style="{EYEBROW}">Salud</p>
    <h2 style="{H2}">El cerebro</h2>
    <p style="margin: 0; {BODY}">El cerebro es responsable de todas las funciones del cuerpo, desde respirar hasta imaginar, lo que lo convierte en el órgano principal. Las funciones cognitivas, como la creatividad o la habilidad para resolver problemas, se encuentran localizadas en el lóbulo frontal.</p>
    <p style="margin: 0; {BODY}">Las diferencias entre el cerebro humano y el de otras especies permiten reconocer las ventajas competitivas que este nos ha otorgado. El lenguaje, o capacidad para transmitir información, es junto a la memoria una de las funciones avanzadas que puede realizar el cerebro.</p>
    <p style="margin: 8px 0 0; background: {SAGE}; border-radius: 16px; padding: 28px 32px; font-family: {SERIF}; font-style: italic; font-size: 26px; line-height: 1.35">Un cerebro sano es indispensable para nuestro funcionamiento.</p>
  </div>
  <div style="display: flex; flex-direction: column; gap: 18px">
    <p style="{EYEBROW}">Hongos</p>
    <h2 style="{H2}">Hongos como protectores del cerebro y el sistema nervioso</h2>
    <p style="margin: 0; {BODY}">Los hongos, a diferencia de las plantas, tienen 3 fases de desarrollo:</p>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px">
      {phase(1, "Esporas")}
      {phase(2, "Micelio")}
      {phase(3, "Fruto u hongo")}
    </div>
    <p style="margin: 0; {BODY}">El micelio es similar a una red de nervios que conecta diferentes partes del suelo donde crece. Se le denomina el “internet del planeta”, pues se estima que plantas y árboles lo usan para comunicarse entre sí.</p>
    <p style="margin: 0; {BODY}">La habilidad del micelio para crear y cuidar redes es aprovechada por el cuerpo humano para fortalecer el sistema nervioso, incluido el cerebro.</p>
  </div>
</section>

<section style="{WRAP}; padding-top: 96px">
  <div style="max-width: 760px; display: flex; flex-direction: column; gap: 18px">
    <p style="{EYEBROW}">El hongo</p>
    <h2 style="{H2}">Lion's Mane, Melena de León, Hericium Erinaceus</h2>
    <p style="margin: 0; {BODY}">Se lo denomina Lion's Mane o Melena de León por cómo se ve. Su nombre científico es Hericium Erinaceus. Se ha usado durante siglos para tratar diferentes dolencias y destaca principalmente por aumentar las habilidades cognitivas del cerebro, como la memoria o el lenguaje, y por la restauración del sistema nervioso. Se consume principalmente en forma de extracto o cápsulas, siendo el extracto la forma más recomendable por su mayor concentración de propiedades beneficiosas.</p>
  </div>
  <h3 style="margin: 48px 0 0; font-family: {SERIF}; font-weight: 500; font-size: 30px">Beneficios Lion's Mane</h3>
  <div style="margin-top: 16px; overflow-x: auto">
    <table style="width: 100%; min-width: 640px; border-collapse: collapse; font-size: 16px; line-height: 1.6">
      <thead>
        <tr style="font-size: 12px; letter-spacing: 0.14em; text-transform: uppercase; color: {CLAY}; text-align: left">
          <th scope="col" style="width: 24%; padding: 0 16px 12px 0; border-bottom: 1px solid {G}; font-weight: 500">Ámbito</th>
          <th scope="col" style="width: 48%; padding: 0 16px 12px; border-bottom: 1px solid {G}; font-weight: 500">Descripción</th>
          <th scope="col" style="width: 28%; padding: 0 0 12px 16px; border-bottom: 1px solid {G}; font-weight: 500">Componentes</th>
        </tr>
      </thead>
      <tbody>
{rows}
      </tbody>
    </table>
  </div>
  <ul style="margin: 40px 0 0; padding: 0; list-style: none; display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 14px 40px; font-size: 16px; line-height: 1.6">
{ben}
  </ul>
</section>

<section style="{WRAP}; padding-top: 96px">
  <div style="background: {G}; color: {CREAM}; border-radius: 16px; padding: 48px; display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 32px; font-size: 15px; line-height: 1.65">
    <div><p style="margin: 0 0 10px; font-size: 12px; font-weight: 500; letter-spacing: 0.18em; text-transform: uppercase; color: {GOLD}">Ingredientes</p><p style="margin: 0">Lion's Mane (Hericium erinaceus), alcohol, agua destilada.</p></div>
    <div><p style="margin: 0 0 10px; font-size: 12px; font-weight: 500; letter-spacing: 0.18em; text-transform: uppercase; color: {GOLD}">Uso sugerido</p><p style="margin: 0">Agitar antes de usar. Tomar 1 ml al día, directamente o mezclado en agua, jugo o té.</p></div>
    <div><p style="margin: 0 0 10px; font-size: 12px; font-weight: 500; letter-spacing: 0.18em; text-transform: uppercase; color: {GOLD}">Advertencias</p><p style="margin: 0">No exceder la dosis recomendada. Mantener fuera del alcance de los niños. Consultar a un profesional de la salud si estás embarazada, lactando, bajo tratamiento médico o tienes alguna condición.</p></div>
    <div><p style="margin: 0 0 10px; font-size: 12px; font-weight: 500; letter-spacing: 0.18em; text-transform: uppercase; color: {GOLD}">Conservación</p><p style="margin: 0">Conservar en un lugar fresco y seco, protegido de la luz. No GMO, sin gluten, sin aditivos.</p></div>
  </div>
</section>

<section style="{WRAP}; padding-top: 96px">
  <p style="{EYEBROW}">Evidencia</p>
  <h2 style="{H2}; margin-top: 16px">Estudios médicos y científicos</h2>
  <p style="margin: 16px 0 0; {BODY}; max-width: 760px">A continuación, una lista de estudios médicos y científicos sobre los beneficios de Lion's Mane. Todas las fuentes son confiables y cuentan con la más alta reputación.</p>
  <ol style="margin: 24px 0 0; padding-left: 22px; display: flex; flex-direction: column; gap: 12px; font-size: 15px; line-height: 1.55; max-width: 900px">
{studies}
  </ol>
  <p style="margin: 40px 0 0; padding: 20px 24px; border: 1px solid {CLAY}; border-radius: 8px; font-size: 14px; line-height: 1.6; max-width: 900px">*Este producto no pretende diagnosticar, tratar, curar ni prevenir ninguna enfermedad y no reemplaza un tratamiento médico. Consulta a un profesional de la salud antes de consumirlo, especialmente si estás embarazada, lactando o bajo tratamiento.</p>
</section>
<section style="{WRAP}; padding-top: 64px">
  <div style="background: {SAGE}; border-radius: 16px; padding: 40px 48px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 24px">
    <div>
      <p style="margin: 0; font-family: {SERIF}; font-size: 32px; line-height: 1.2">{PRODUCT} · $30</p>
      <p style="margin: 8px 0 0; font-size: 16px">Envío gratis a todo el Ecuador.</p>
    </div>
    {wa_button(PRODUCT)}
  </div>
</section>'''

ROOT = page("lm", body())
