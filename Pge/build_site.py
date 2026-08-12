import base64, re

ICONS = {
"eye": '<circle cx="12" cy="12" r="3"></circle><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7-10-7-10-7Z"></path>',
"share": '<circle cx="18" cy="5" r="3"></circle><circle cx="6" cy="12" r="3"></circle><circle cx="18" cy="19" r="3"></circle><line x1="8.6" y1="10.5" x2="15.4" y2="6.5"></line><line x1="8.6" y1="13.5" x2="15.4" y2="17.5"></line>',
"message": '<path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"></path>',
"users": '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path><circle cx="9" cy="7" r="4"></circle><path d="M23 21v-2a4 4 0 0 0-3-3.87"></path><path d="M16 3.13a4 4 0 0 1 0 7.75"></path>',
"usercheck": '<path d="M16 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path><circle cx="8.5" cy="7" r="4"></circle><polyline points="17 11 19 13 23 9"></polyline>',
"database": '<ellipse cx="12" cy="5" rx="9" ry="3"></ellipse><path d="M21 12c0 1.66-4 3-9 3s-9-1.34-9-3"></path><path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"></path>',
"flask": '<path d="M9 3h6"></path><path d="M10 3v6.3a2 2 0 0 1-.4 1.2L4.6 17.9A2 2 0 0 0 6.2 21h11.6a2 2 0 0 0 1.6-3.1l-5-7.4a2 2 0 0 1-.4-1.2V3"></path>',
}

props = [
{
 "title": "Visibilidad y posicionamiento de la carrera",
 "sub": "Convenios y reconocimiento",
 "icon": "eye",
 "problema": "Por el corto tiempo que lleva la carrera, aún no se ha generado una visibilidad equiparable a la de otras carreras.",
 "items": [
   "Gestionar nuevos convenios con empresas e instituciones del sector biotecnológico.",
   "Impulsar acciones concretas para dar mayor visibilidad a la carrera, tanto interna (ante la comunidad EIA) como externamente.",
 ]
},
{
 "title": "Integración con otras carreras y universidades",
 "sub": "Sinergia interdisciplinar",
 "icon": "share",
 "problema": "Existe un sentimiento de aislamiento de la carrera frente a otras disciplinas, y los eventos actuales desarrollados en la universidad cuentan con poca representación de empresas biotech.",
 "items": [
   "Diseñar retos y proyectos en conjunto con otras carreras de la EIA y con otras universidades, que permitan aprender habilidades de otros campos aplicadas a la biotecnología.",
   "Buscar integraciones más frescas y activas con otras carreras (como Hackatons), más allá de espacios puntuales.",
 ]
},
{
 "title": "Charlas y contenido de campo",
 "sub": "Espacios recurrentes",
 "icon": "message",
 "problema": "No existe un espacio recurrente que muestre a los estudiantes los distintos campos de acción de la carrera, más allá de lo visto en clase.",
 "items": [
   "Crear un ciclo de charlas sobre los campos de acción de la biotecnología, independiente del contenido de las clases.",
   "Definir un horario único, consensuado, para que todos los estudiantes puedan asistir.",
   "Gestionar estas charlas contactando directamente a empresas del sector.",
 ]
},
{
 "title": "Talleres de habilidades blandas",
 "sub": "Formación complementaria",
 "icon": "users",
 "problema": "Faltan espacios formativos en habilidades blandas requeridas en los distintos campos de la biotecnología y áreas afines.",
 "items": [
   "Facilitar talleres tipo “cómo hacer... y no morir en el intento”, enfocados en habilidades blandas.",
   "Abrir estos talleres a toda la comunidad de biotecnología y afines, con la participación de profesores y ponentes externos.",
 ]
},
{
 "title": "Sistema de tutorías entre estudiantes",
 "sub": "Acompañamiento entre pares",
 "icon": "usercheck",
 "problema": "Los estudiantes de proyectos en etapas iniciales no cuentan con suficiente acompañamiento de quienes ya avanzaron en procesos similares.",
 "items": [
   "Crear un sistema de tutorías de proyectos, donde estudiantes de semestres más avanzados acompañen a estudiantes de semestres inferiores.",
   "Establecer un sistema de recompensas para los tutores, como certificaciones que puedan incluir en su hoja de vida.",
 ]
},
{
 "title": "Repositorio académico",
 "sub": "Continuidad y acceso",
 "icon": "database",
 "problema": "Ya existe un repositorio de la carrera, pero requiere continuidad y mantenimiento.",
 "items": [
   "Dar continuidad al repositorio existente, manteniéndolo actualizado y accesible para los estudiantes.",
 ]
},
{
 "title": "Participación en iGEM",
 "sub": "Proyecto insignia",
 "icon": "flask",
 "problema": "La carrera no tiene participación en competencias internacionales de referencia en biotecnología.",
 "items": [
   "Impulsar la participación de estudiantes de la carrera en iGEM (competencia internacional de biotecnología) como proyecto insignia.",
 ]
},
]

def render_card(i, p):
    li_html = "\n".join(f'            <li>{it}</li>' for it in p["items"])
    return f'''      <div class="prop-card">
        <button class="prop-head" aria-expanded="false">
          <span class="prop-num">{i:02d}</span>
          <span class="prop-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICONS[p["icon"]]}</svg></span>
          <span class="prop-title">
            <h3>{p["title"]}</h3>
            <span>{p["sub"]}</span>
          </span>
          <span class="prop-chevron"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"></polyline></svg></span>
        </button>
        <div class="prop-body">
          <div class="prop-body-inner">
            <div class="prop-block">
              <h4 class="problema">Problema identificado</h4>
              <p>{p["problema"]}</p>
            </div>
            <div class="prop-block">
              <h4>¿Cómo lo haríamos?</h4>
              <ul>
{li_html}
              </ul>
            </div>
          </div>
        </div>
      </div>'''

cards_html = "\n".join(render_card(i+1, p) for i, p in enumerate(props))

with open("nicolas_web.jpg", "rb") as f:
    nicolas_b64 = base64.b64encode(f.read()).decode("ascii")
with open("tomas_web.jpg", "rb") as f:
    tomas_b64 = base64.b64encode(f.read()).decode("ascii")

nicolas_uri = f"data:image/jpeg;base64,{nicolas_b64}"
tomas_uri = f"data:image/jpeg;base64,{tomas_b64}"

with open("site_template.html", "r", encoding="utf-8") as f:
    html = f.read()

html = html.replace("<!-- PROP_ITEMS -->", cards_html)
html = html.replace("{{NICOLAS_IMG}}", nicolas_uri)
html = html.replace("{{TOMAS_IMG}}", tomas_uri)

with open("candidatura_biotec.html", "w", encoding="utf-8") as f:
    f.write(html)

print("done", len(html))
