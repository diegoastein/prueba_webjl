import re

def preparar_agy():
    with open('agy/index.html', 'r', encoding='utf-8') as f:
        html = f.read()

    # Reemplazos de metadatos e identidad
    html = html.replace('content="[DESCRIPCIÓN DE LA EMPRESA] - Soluciones integrales en obras viales, playones logísticos y construcciones civiles en Argentina."', 'content="{{EMPRESA_DESCRIPCION}}"')
    html = html.replace('<title>[NOMBRE DE LA EMPRESA] | Obras Viales y Civiles</title>', '<title>{{EMPRESA_NOMBRE}} | Obras Viales y Civiles</title>')
    html = html.replace('[CONSTRUCTORA XY]', '{{EMPRESA_NOMBRE}}')
    html = html.replace("url('https://images.unsplash.com/photo-1541888946425-d81bb19240f5?auto=format&fit=crop&q=80&w=1920')", "url('{{HERO_BG_IMAGE}}')")
    
    # Reseña e historia
    html = html.replace('[Escribí acá una breve reseña de la empresa. Por ejemplo: Fundada con el propósito de brindar soluciones sólidas y eficientes, nos destacamos por la excelencia técnica y operativa en cada una de nuestras obras. Contamos con un equipo de profesionales altamente calificados y equipamiento tecnológico de vanguardia.]', '{{EMPRESA_RESEÑA_1}}')
    html = html.replace('[Completá con más detalles institucionales. Nos especializamos en la pavimentación de rutas nacionales y provinciales, movimientos de suelo a gran escala, y el desarrollo de accesos y caminos clave para la industria forestal y productiva regional.]', '{{EMPRESA_RESEÑA_2}}')

    # Estadísticas
    html = html.replace('data-target="15">+15', 'data-target="{{EMPRESA_ANOS}}">+{{EMPRESA_ANOS}}')
    html = html.replace('data-target="120">+120', 'data-target="{{EMPRESA_OBRAS}}">+{{EMPRESA_OBRAS}}')
    html = html.replace('data-target="8">+8', 'data-target="{{EMPRESA_PROVINCIAS}}">+{{EMPRESA_PROVINCIAS}}')
    html = html.replace('data-target="50">+50', 'data-target="{{EMPRESA_EQUIPOS}}">+{{EMPRESA_EQUIPOS}}')

    # Servicios
    html = html.replace('src="https://images.unsplash.com/photo-1515162305285-0293e4767cc2?auto=format&fit=crop&q=80&w=800" alt="Obras Viales"', 'src="{{SERVICIO_1_IMG}}" alt="Obras Viales"')
    html = html.replace('src="https://images.unsplash.com/photo-1586528116311-ad8dd3c8310d?auto=format&fit=crop&q=80&w=800" alt="Playones de Estacionamiento"', 'src="{{SERVICIO_2_IMG}}" alt="Playones de Estacionamiento"')
    html = html.replace('src="https://images.unsplash.com/photo-1504307651254-35680f356dfd?auto=format&fit=crop&q=80&w=800" alt="Construcciones Particulares"', 'src="{{SERVICIO_3_IMG}}" alt="Construcciones Particulares"')

    # Proyectos
    # Proyecto 1
    html = html.replace('src="https://images.unsplash.com/photo-1590069261209-f8e9b8642343?auto=format&fit=crop&q=80&w=800" alt="[Nombre de Obra 1]"', 'src="{{PROYECTO_1_IMG}}" alt="{{PROYECTO_1_ALT}}"')
    html = html.replace('[Ubicación - Misiones, Argentina]', '{{PROYECTO_1_UBICACION}}')
    html = html.replace('[Pavimentación Ruta Provincial Nº 14]', '{{PROYECTO_1_TITULO}}')
    html = html.replace('[Breve descripción de la obra. Ej: Pavimentación asfáltica, ensanche de banquinas y colocación de defensas metálicas en un tramo de 45 km.]', '{{PROYECTO_1_DESC}}')
    # Proyecto 2
    html = html.replace('src="https://images.unsplash.com/photo-1579847259021-efde576cb0db?auto=format&fit=crop&q=80&w=800" alt="[Nombre de Obra 2]"', 'src="{{PROYECTO_2_IMG}}" alt="{{PROYECTO_2_ALT}}"')
    html = html.replace('[Ubicación - Campana, Buenos Aires]', '{{PROYECTO_2_UBICACION}}')
    html = html.replace('[Playón de Distribución - Logística Norte]', '{{PROYECTO_2_TITULO}}')
    html = html.replace('[Breve descripción de la obra. Ej: Ejecución de 25.000 m² de pavimento rígido H30 apto para bitrenes y grúas de gran tonelaje.]', '{{PROYECTO_2_DESC}}')
    # Proyecto 3
    html = html.replace('src="https://images.unsplash.com/photo-1564013799919-ab600027ffc6?auto=format&fit=crop&q=80&w=800" alt="[Nombre de Obra 3]"', 'src="{{PROYECTO_3_IMG}}" alt="{{PROYECTO_3_ALT}}"')
    html = html.replace('[Ubicación - Ituzaingó, Corrientes]', '{{PROYECTO_3_UBICACION}}')
    html = html.replace('[Accesos para Macizo Forestal]', '{{PROYECTO_3_TITULO}}')
    html = html.replace('[Breve descripción de la obra. Ej: Estabilización de suelos arcillosos y consolidación de caminos de ripio para tránsito pesado forestal durante todo el año.]', '{{PROYECTO_3_DESC}}')
    # Proyecto 4
    html = html.replace('src="https://images.unsplash.com/photo-1503387762-592deb58ef4e?auto=format&fit=crop&q=80&w=800" alt="[Nombre de Obra 4]"', 'src="{{PROYECTO_4_IMG}}" alt="{{PROYECTO_4_ALT}}"')
    html = html.replace('[Ubicación - Rosario, Santa Fe]', '{{PROYECTO_4_UBICACION}}')
    html = html.replace('[Nave Industrial y Oficinas Administrativas]', '{{PROYECTO_4_TITULO}}')
    html = html.replace('[Breve descripción de la obra. Ej: Construcción de galpón de estructura metálica de 3.200 m² con oficinas corporativas de dos plantas llave en mano.]', '{{PROYECTO_4_DESC}}')
    # Proyecto 5
    html = html.replace('src="https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&q=80&w=800" alt="[Nombre de Obra 5]"', 'src="{{PROYECTO_5_IMG}}" alt="{{PROYECTO_5_ALT}}"')
    html = html.replace('[Ubicación - Nordelta, Buenos Aires]', '{{PROYECTO_5_UBICACION}}')
    html = html.replace('[Complejo de Viviendas Unifamiliares]', '{{PROYECTO_5_TITULO}}')
    html = html.replace('[Breve descripción de la obra. Ej: Estructuras de hormigón visto y desarrollo de infraestructura pluvial y vial interna de un barrio privado.]', '{{PROYECTO_5_DESC}}')
    # Proyecto 6
    html = html.replace('src="https://images.unsplash.com/photo-1517649763962-0c623066013b?auto=format&fit=crop&q=80&w=800" alt="[Nombre de Obra 6]"', 'src="{{PROYECTO_6_IMG}}" alt="{{PROYECTO_6_ALT}}"')
    html = html.replace('[Ubicación - Neuquén (Vaca Muerta)]', '{{PROYECTO_6_UBICACION}}')
    html = html.replace('[Movimiento de Suelo e Infraestructura Vial]', '{{PROYECTO_6_TITULO}}')
    html = html.replace('[Breve descripción de la obra. Ej: Apertura de trazas, nivelación de terreno y consolidación de accesos para locaciones y pozos de extracción de hidrocarburos.]', '{{PROYECTO_6_DESC}}')

    # Equipamiento
    html = html.replace('[Motoniveladoras CAT]', '{{EQUIPO_1_NOMBRE}}')
    html = html.replace('[Motoniveladoras de alta potencia para perfilado y nivelación de subrasante y bases.]', '{{EQUIPO_1_DESC}}')
    html = html.replace('src="https://images.unsplash.com/photo-1579684389782-64d84b5e905d?auto=format&fit=crop&q=80&w=600"', 'src="{{EQUIPO_1_IMG}}"')

    html = html.replace('[Excavadoras sobre Orugas]', '{{EQUIPO_2_NOMBRE}}')
    html = html.replace('[Equipos de excavación pesada, movimiento de suelo y desmonte en terrenos complejos.]', '{{EQUIPO_2_DESC}}')
    html = html.replace('src="https://images.unsplash.com/photo-1579684389632-ca0dbbe088eb?auto=format&fit=crop&q=80&w=600"', 'src="{{EQUIPO_2_IMG}}"')

    html = html.replace('[Rodillos Compactadores Vibratorios]', '{{EQUIPO_3_NOMBRE}}')
    html = html.replace('[Rodillos autopropulsados para lograr la máxima densidad requerida en suelos y asfalto.]', '{{EQUIPO_3_DESC}}')
    html = html.replace('src="https://images.unsplash.com/photo-1541888946425-d81bb19240f5?auto=format&fit=crop&q=80&w=600"', 'src="{{EQUIPO_3_IMG}}"')

    html = html.replace('[Bateas y Camiones Volcadores]', '{{EQUIPO_4_NOMBRE}}')
    html = html.replace('[Flota logística de camiones y acoplados volcadores para transporte continuo de agregados.]', '{{EQUIPO_4_DESC}}')
    html = html.replace('src="https://images.unsplash.com/photo-1601584115197-04ecc0da31d7?auto=format&fit=crop&q=80&w=600"', 'src="{{EQUIPO_4_IMG}}"')

    # Contacto
    html = html.replace('href="tel:+5491112345678">[+54 9 11 1234-5678]', 'href="tel:{{EMPRESA_TELEFONO_LINK}}">{{EMPRESA_TELEFONO}}')
    html = html.replace('href="mailto:contacto@empresa.com.ar">[contacto@empresa.com.ar]', 'href="mailto:{{EMPRESA_EMAIL}}">{{EMPRESA_EMAIL}}')
    html = html.replace('[Av. Corrientes 1234, Piso 5 - CABA, Argentina]', '{{EMPRESA_DIRECCION}}')
    html = html.replace('src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3284.0168878894474!2d-58.38415052445898!3d-34.60373887295147!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x4aa9c0d91a604e3%3A0xf536c5d73af05e83!2sObelisco!5e0!3m2!1ses-419!2sar!4v1700000000000!5m2!1ses-419!2sar"', 'src="{{EMPRESA_MAPA_URL}}"')

    # Footer
    html = html.replace('[Escribí una frase final corta. Ej: Solidez, seguridad y compromiso en el desarrollo de la infraestructura argentina de transporte, logística e industrial.]', '{{EMPRESA_SLOGAN_FOOTER}}')
    html = html.replace('[Av. Corrientes 1234, CABA]', '{{EMPRESA_DIRECCION_CORTA}}')
    html = html.replace('href="tel:+5491112345678">[+54 11 1234-5678]', 'href="tel:{{EMPRESA_TELEFONO_LINK}}">{{EMPRESA_TELEFONO}}')
    html = html.replace('&copy; 2026 [NOMBRE DE LA EMPRESA].', '&copy; 2026 {{EMPRESA_NOMBRE}}.')

    with open('agy/index.template.html', 'w', encoding='utf-8') as f:
        f.write(html)

def preparar_clau():
    with open('clau/index.html', 'r', encoding='utf-8') as f:
        html = f.read()

    # Reemplazos de metadatos e identidad
    html = html.replace('content="[NOMBRE DE LA EMPRESA] — Empresa constructora especializada en obras viales, playones de estacionamiento y construcciones civiles en Argentina."', 'content="{{EMPRESA_DESCRIPCION}}"')
    html = html.replace('content="[NOMBRE DE LA EMPRESA] — Construcción e Infraestructura Vial"', 'content="{{EMPRESA_NOMBRE}} — Construcción e Infraestructura Vial"')
    html = html.replace('Más de [X] años ejecutando', 'Más de {{EMPRESA_ANOS}} años ejecutando')
    html = html.replace('<title>[NOMBRE DE LA EMPRESA] — Construcción e Infraestructura Vial</title>', '<title>{{EMPRESA_NOMBRE}} — Construcción e Infraestructura Vial</title>')
    html = html.replace('[NOMBRE EMPRESA]', '{{EMPRESA_NOMBRE}}')
    html = html.replace('[NOMBRE DE<br>LA EMPRESA]', '{{EMPRESA_NOMBRE_HTML}}')
    html = html.replace('Más de <strong>[X] años</strong>', 'Más de <strong>{{EMPRESA_ANOS}} años</strong>')
    html = html.replace('Más de [X] años<br>construyendo Argentina</h2>', 'Más de {{EMPRESA_ANOS}} años<br>construyendo Argentina</h2>')
    
    # Historia
    html = html.replace('<strong>[AÑO]</strong>', '<strong>{{EMPRESA_FUNDACION_ANO}}</strong>')
    html = html.replace('<strong>[CIUDAD, PROVINCIA]</strong>', '<strong>{{EMPRESA_FUNDACION_LUGAR}}</strong>')
    html = html.replace('[Texto institucional a reemplazar — Tercer párrafo: valores diferenciadores, zona geográfica de trabajo, tipo de comitentes con los que trabajan, o cualquier otro aspecto relevante de la identidad de la empresa.]', '{{EMPRESA_RESEÑA_3}}')

    # Estadísticas
    html = html.replace('class="stat-card__number">[X]+</span>\n                            <span class="stat-card__label">Años de', 'class="stat-card__number">{{EMPRESA_ANOS}}+</span>\n                            <span class="stat-card__label">Años de')
    html = html.replace('class="stat-card__number">[X]+</span>\n                            <span class="stat-card__label">Obras', 'class="stat-card__number">{{EMPRESA_OBRAS}}+</span>\n                            <span class="stat-card__label">Obras')
    html = html.replace('class="stat-card__number">[X]</span>\n                            <span class="stat-card__label">Provincias', 'class="stat-card__number">{{EMPRESA_PROVINCIAS}}</span>\n                            <span class="stat-card__label">Provincias')
    html = html.replace('class="stat-card__number">[X]+</span>\n                            <span class="stat-card__label">Equipos', 'class="stat-card__number">{{EMPRESA_EQUIPOS}}+</span>\n                            <span class="stat-card__label">Equipos')

    # Servicios
    html = html.replace('src="https://picsum.photos/seed/roadwork42/800/500"\n                                alt="Obras viales — [NOMBRE EMPRESA]"', 'src="{{SERVICIO_1_IMG}}"\n                                alt="Obras viales — {{EMPRESA_NOMBRE}}"')
    html = html.replace('src="https://picsum.photos/seed/logistics17/800/500"\n                                alt="Playones de estacionamiento — [NOMBRE EMPRESA]"', 'src="{{SERVICIO_2_IMG}}"\n                                alt="Playones de estacionamiento — {{EMPRESA_NOMBRE}}"')
    html = html.replace('src="https://picsum.photos/seed/building33/800/500"\n                                alt="Construcciones particulares — [NOMBRE EMPRESA]"', 'src="{{SERVICIO_3_IMG}}"\n                                alt="Construcciones particulares — {{EMPRESA_NOMBRE}}"')
    html = html.replace('<li>[Servicio adicional a completar]</li>', '<li>{{SERVICIO_3_EXTRA}}</li>')

    # Proyectos
    # Proyecto 1
    html = html.replace('src="https://picsum.photos/seed/proj1a/700/450" alt="[Nombre del Proyecto 1]"', 'src="{{PROYECTO_1_IMG}}" alt="{{PROYECTO_1_ALT}}"')
    html = html.replace('[Ruta Provincial Nº XX — Pavimentación Tramo...]', '{{PROYECTO_1_TITULO}}')
    html = html.replace('📍 [Provincia / Municipio]', '📍 {{PROYECTO_1_UBICACION}}')
    html = html.replace('[Descripción breve: tipo de obra, extensión o superficie, comitente y año de ejecución. A reemplazar con datos reales.]', '{{PROYECTO_1_DESC}}')
    # Proyecto 2
    html = html.replace('src="https://picsum.photos/seed/proj2b/700/450" alt="[Nombre del Proyecto 2]"', 'src="{{PROYECTO_2_IMG}}" alt="{{PROYECTO_2_ALT}}"')
    html = html.replace('[Caminos Forestales — Zona...]', '{{PROYECTO_2_TITULO}}')
    html = html.replace('📍 [Provincia / Zona Forestal]', '📍 {{PROYECTO_2_UBICACION}}')
    html = html.replace('[Descripción breve de la obra. A reemplazar con datos reales.]', '{{PROYECTO_2_DESC}}')
    # Proyecto 3
    html = html.replace('src="https://picsum.photos/seed/proj3c/700/450" alt="[Nombre del Proyecto 3]"', 'src="{{PROYECTO_3_IMG}}" alt="{{PROYECTO_3_ALT}}"')
    html = html.replace('[Playa de Camiones — Empresa...]', '{{PROYECTO_3_TITULO}}')
    html = html.replace('📍 [Ciudad, Provincia]', '📍 {{PROYECTO_3_UBICACION}}')
    html = html.replace('[Descripción breve de la obra. A reemplazar con datos reales.]', '{{PROYECTO_3_DESC}}')
    # Proyecto 4
    html = html.replace('src="https://picsum.photos/seed/proj4d/700/450" alt="[Nombre del Proyecto 4]"', 'src="{{PROYECTO_4_IMG}}" alt="{{PROYECTO_4_ALT}}"')
    html = html.replace('[Acceso Municipal — Localidad...]', '{{PROYECTO_4_TITULO}}')
    html = html.replace('📍 [Localidad, Provincia]', '📍 {{PROYECTO_4_UBICACION}}')
    html = html.replace('[Descripción breve de la obra. A reemplazar con datos reales.]', '{{PROYECTO_4_DESC}}')
    # Proyecto 5
    html = html.replace('src="https://picsum.photos/seed/proj5e/700/450" alt="[Nombre del Proyecto 5]"', 'src="{{PROYECTO_5_IMG}}" alt="{{PROYECTO_5_ALT}}"')
    html = html.replace('[Ruta Nacional Nº XX — Mantenimiento...]', '{{PROYECTO_5_TITULO}}')
    html = html.replace('📍 [Provincia]', '📍 {{PROYECTO_5_UBICACION}}')
    html = html.replace('[Descripción breve de la obra. A reemplazar con datos reales.]', '{{PROYECTO_5_DESC}}')
    # Proyecto 6
    html = html.replace('src="https://picsum.photos/seed/proj6f/700/450" alt="[Nombre del Proyecto 6]"', 'src="{{PROYECTO_6_IMG}}" alt="{{PROYECTO_6_ALT}}"')
    html = html.replace('[Galpón Industrial — Empresa...]', '{{PROYECTO_6_TITULO}}')
    html = html.replace('📍 [Ciudad, Provincia]', '📍 {{PROYECTO_6_UBICACION}}')
    html = html.replace('[Descripción breve de la obra. A reemplazar con datos reales.]', '{{PROYECTO_6_DESC}}')

    # Equipamiento
    html = html.replace('src="https://placehold.co/400x280/2d2d2d/888888?text=[Equipo+a+completar]" alt="Equipo"', 'src="{{EQUIPO_EXTRA_IMG}}" alt="{{EQUIPO_EXTRA_NOMBRE}}"')
    html = html.replace('[Equipo a completar]', '{{EQUIPO_EXTRA_NOMBRE}}')

    # Contacto
    html = html.replace('[Calle y Número], [Ciudad], [Provincia], Argentina', '{{EMPRESA_DIRECCION}}')
    html = html.replace('href="tel:+540000000000">[+54 (0XX) XXX-XXXX]', 'href="tel:{{EMPRESA_TELEFONO_LINK}}">{{EMPRESA_TELEFONO}}')
    html = html.replace('href="mailto:info@empresa.com">[info@empresa.com]', 'href="mailto:{{EMPRESA_EMAIL}}">{{EMPRESA_EMAIL}}')
    html = html.replace('[Lunes a Viernes, 8:00 a 17:00 hs]', '{{EMPRESA_HORARIO}}')
    html = html.replace('src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d104427.4867!2d-58.5333!3d-34.6156!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x95bcca3b07f1fc99%3A0x3a90c3a0a3e2bfcc!2sBuenos%20Aires%2C%20Argentina!5e0!3m2!1ses!2sar!4v1699999999999"', 'src="{{EMPRESA_MAPA_URL}}"')
    html = html.replace('title="Ubicación de [NOMBRE EMPRESA] — reemplazar con mapa real"', 'title="{{EMPRESA_MAPA_TITLE}}"')

    # Footer
    html = html.replace('[URL_INSTAGRAM]', '{{EMPRESA_LINK_INSTAGRAM}}')
    html = html.replace('[URL_FACEBOOK]', '{{EMPRESA_LINK_FACEBOOK}}')
    html = html.replace('[URL_LINKEDIN]', '{{EMPRESA_LINK_LINKEDIN}}')
    html = html.replace('📍 [Dirección], [Ciudad]<br>[Provincia], Argentina', '📍 {{EMPRESA_DIRECCION_CORTA}}')
    html = html.replace('href="tel:+540000000000">[Teléfono]', 'href="tel:{{EMPRESA_TELEFONO_LINK}}">{{EMPRESA_TELEFONO}}')
    html = html.replace('href="mailto:info@empresa.com">[Email]', 'href="mailto:{{EMPRESA_EMAIL}}">{{EMPRESA_EMAIL}}')
    html = html.replace('&copy; <span id="currentYear"></span> [NOMBRE DE LA EMPRESA].', '&copy; <span id="currentYear"></span> {{EMPRESA_NOMBRE}}.')

    # HACK: También hay un override del hero background en clau/index.html
    # Vamos a añadir una regla inline para clau hero background en index.template.html si no está ya
    html = html.replace('<section id="inicio" class="hero">', '<section id="inicio" class="hero" style="background-image: url(\'{{HERO_BG_IMAGE}}\');">')

    with open('clau/index.template.html', 'w', encoding='utf-8') as f:
        f.write(html)

if __name__ == "__main__":
    preparar_agy()
    preparar_clau()
    print("Plantillas index.template.html generadas exitosamente para agy y clau.")
