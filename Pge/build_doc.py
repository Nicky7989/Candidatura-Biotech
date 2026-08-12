from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

GREEN = RGBColor(0x1B, 0x5E, 0x3A)
DARK = RGBColor(0x22, 0x22, 0x22)

doc = Document()

# Base styles
style = doc.styles['Normal']
style.font.name = 'Calibri'
style.font.size = Pt(11)
style.font.color.rgb = DARK

section = doc.sections[0]
section.page_width = Inches(8.5)
section.page_height = Inches(11)
section.left_margin = Inches(1)
section.right_margin = Inches(1)
section.top_margin = Inches(1)
section.bottom_margin = Inches(1)

def add_title():
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Propuestas para la representación de Ingeniería Biotecnológica")
    run.bold = True
    run.font.size = Pt(18)
    run.font.color.rgb = GREEN

    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run2 = p2.add_run("Universidad EIA")
    run2.font.size = Pt(12)
    run2.italic = True

def add_heading(text, level=1):
    h = doc.add_heading(level=level)
    run = h.add_run(text)
    run.font.color.rgb = GREEN
    run.bold = True
    if level == 1:
        run.font.size = Pt(14)
    else:
        run.font.size = Pt(12)
    return h

def add_para(text, bold_label=None):
    p = doc.add_paragraph()
    if bold_label:
        r = p.add_run(bold_label + ": ")
        r.bold = True
    p.add_run(text)
    return p

def add_bullet(text):
    doc.add_paragraph(text, style='List Bullet')

add_title()
doc.add_paragraph()

intro = doc.add_paragraph(
    "Este documento organiza las propuestas construidas de manera preliminar por la "
    "representación de Ingeniería Biotecnológica, a partir de una lluvia de ideas inicial. "
    "Cada propuesta incluye el problema que busca resolver y la acción concreta planteada."
)

sections_data = [
    {
        "title": "1. Visibilidad y posicionamiento de la carrera",
        "problem": "La carrera tiene poca visibilidad dentro y fuera de la universidad, y hacen falta convenios con empresas e instituciones.",
        "proposals": [
            "Gestionar nuevos convenios con empresas e instituciones del sector biotecnológico.",
            "Impulsar acciones concretas para dar mayor visibilidad a la carrera, tanto interna (ante la comunidad EIA) como externamente.",
        ],
    },
    {
        "title": "2. Integración con otras carreras y universidades",
        "problem": "Existe un sentimiento de aislamiento de la carrera frente a otras disciplinas, y los eventos actuales de la universidad tienen poca representación de empresas biotech.",
        "proposals": [
            "Diseñar retos y proyectos en conjunto con otras carreras de la EIA y con otras universidades, que permitan aprender habilidades de otros campos aplicadas a la biotecnología.",
            "Buscar integraciones más frescas y activas con otras carreras, más allá de espacios puntuales.",
        ],
    },
    {
        "title": "3. Charlas y contenido de campo",
        "problem": "No existe un espacio recurrente que muestre a los estudiantes los distintos campos de acción de la carrera, más allá de lo visto en clase.",
        "proposals": [
            "Crear un ciclo de charlas sobre los campos de acción de la biotecnología, independiente del contenido de las clases.",
            "Definir un horario único, consensuado, para que todos los estudiantes puedan asistir.",
            "Gestionar estas charlas contactando directamente a empresas del sector.",
        ],
    },
    {
        "title": "4. Talleres de habilidades blandas",
        "problem": "Faltan espacios formativos en habilidades blandas requeridas en los distintos campos de la biotecnología y áreas afines.",
        "proposals": [
            "Facilitar talleres tipo \"cómo hacer... y no morir en el intento\", enfocados en habilidades blandas.",
            "Abrir estos talleres a toda la comunidad de biotecnología y afines (Allbiotech), con la participación de profesores y ponentes externos.",
        ],
    },
    {
        "title": "5. Sistema de tutorías entre estudiantes",
        "problem": "Los estudiantes de proyectos en etapas iniciales no cuentan con suficiente acompañamiento de quienes ya avanzaron en procesos similares.",
        "proposals": [
            "Crear un sistema de tutorías de proyectos, donde estudiantes de semestres más avanzados acompañen a estudiantes de semestres inferiores.",
            "Establecer un sistema de recompensas para los tutores, como certificaciones que puedan incluir en su hoja de vida.",
        ],
    },
    {
        "title": "6. Repositorio académico",
        "problem": "Ya existe un repositorio de la carrera, pero requiere continuidad y mantenimiento.",
        "proposals": [
            "Dar continuidad al repositorio existente, manteniéndolo actualizado y accesible para los estudiantes.",
        ],
    },
    {
        "title": "7. Conexión con egresados y salidas laborales",
        "problem": "Se ha mostrado información sobre las salidas laborales de la biotecnología fuera de la universidad, pero de forma poco organizada.",
        "proposals": [
            "Continuar visibilizando las salidas laborales en biotecnología fuera de la universidad, con una gestión más ordenada que la actual.",
        ],
    },
    {
        "title": "8. Participación en iGEM",
        "problem": "La carrera no tiene participación activa en competencias internacionales de referencia en biotecnología.",
        "proposals": [
            "Impulsar la participación de la carrera en iGEM (competencia internacional de biotecnología) como proyecto insignia.",
        ],
    },
]

for sec in sections_data:
    add_heading(sec["title"], level=1)
    add_para(sec["problem"], bold_label="Problema identificado")
    p = doc.add_paragraph()
    r = p.add_run("Propuestas:")
    r.bold = True
    for item in sec["proposals"]:
        add_bullet(item)
    doc.add_paragraph()

doc.save("propuestas_biotecnologica.docx")
print("saved")
