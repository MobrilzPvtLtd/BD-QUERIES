import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def create_spanish_proposal():
    doc = Document()
    
    # Page setup - Margins: 0.75 in
    for section in doc.sections:
        section.top_margin = Inches(0.75)
        section.bottom_margin = Inches(0.75)
        section.left_margin = Inches(0.75)
        section.right_margin = Inches(0.75)

    COLOR_PRIMARY = RGBColor(14, 76, 146)     # Mobrilz Azul
    COLOR_SECONDARY = RGBColor(30, 41, 59)   # Pizarra Oscuro
    COLOR_MUTED = RGBColor(100, 116, 139)    # Gris Medio
    HEX_PRIMARY = "0E4C92"
    HEX_LIGHT_BG = "F1F5F9"

    def set_cell_background(cell, hex_color):
        shading_xml = f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>'
        cell._tc.get_or_add_tcPr().append(parse_xml(shading_xml))
        
    def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
        tcPr = cell._tc.get_or_add_tcPr()
        tcMar = OxmlElement('w:tcMar')
        for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
            node = OxmlElement(f'w:{m}')
            node.set(qn('w:w'), str(val))
            node.set(qn('w:type'), 'dxa')
            tcMar.append(node)
        tcPr.append(tcMar)

    def style_heading(text, level=1):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.bold = True
        run.font.name = "Calibri"
        if level == 1:
            run.font.size = Pt(18)
            run.font.color.rgb = COLOR_PRIMARY
            pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="12" w:space="4" w:color="{HEX_PRIMARY}"/></w:pBdr>')
            p._p.get_or_add_pPr().append(pBdr)
        elif level == 2:
            run.font.size = Pt(14)
            run.font.color.rgb = COLOR_PRIMARY
        elif level == 3:
            run.font.size = Pt(12)
            run.font.color.rgb = COLOR_SECONDARY
        return p

    def add_p(text, bold_prefix="", italic=False, space_after=4):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.15
        if bold_prefix:
            r_pre = p.add_run(bold_prefix)
            r_pre.bold = True
            r_pre.font.name = "Calibri"
            r_pre.font.size = Pt(10.5)
            r_pre.font.color.rgb = COLOR_SECONDARY
        if text:
            r_text = p.add_run(text)
            r_text.italic = italic
            r_text.font.name = "Calibri"
            r_text.font.size = Pt(10.5)
            r_text.font.color.rgb = COLOR_SECONDARY
        return p

    def add_bullet(text, bold_prefix=""):
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.15
        if bold_prefix:
            r_pre = p.add_run(bold_prefix)
            r_pre.bold = True
            r_pre.font.name = "Calibri"
            r_pre.font.size = Pt(10.5)
            r_pre.font.color.rgb = COLOR_SECONDARY
        if text:
            r_text = p.add_run(text)
            r_text.font.name = "Calibri"
            r_text.font.size = Pt(10.5)
            r_text.font.color.rgb = COLOR_SECONDARY
        return p

    scratch_dir = "/Users/kumarutkarsh/.gemini/antigravity/brain/8243ac4a-aaad-43d5-a005-5a627a787a60/scratch"
    logo_path = os.path.join(scratch_dir, "mobrilz_logo.png")
    flow_path = os.path.join(scratch_dir, "process_flow_diagram.png")
    sig_path = os.path.join(scratch_dir, "aatish_signature.png")

    # ==================== PORTADA / ENCABEZADO ====================
    if os.path.exists(logo_path):
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_logo.paragraph_format.space_after = Pt(10)
        doc.add_picture(logo_path, width=Inches(2.2))
    
    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(8)
    p_title.paragraph_format.space_after = Pt(4)
    r_title = p_title.add_run("PROPUESTA TÉCNICA Y ECONÓMICA: SISTEMA LIMS PROPIETARIO PARA LABORATORIO QUÍMICO Y GEOQUÍMICO")
    r_title.bold = True
    r_title.font.name = "Calibri"
    r_title.font.size = Pt(20)
    r_title.font.color.rgb = COLOR_PRIMARY

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_after = Pt(16)
    r_sub = p_sub.add_run("Propuesta de Ingeniería y Desarrollo de Software Llave en Mano | Caso de Estudio: CCLAS EL (Referencia SGS Perú)\nEstándares de Cumplimiento: ISO/IEC 17025:2017 y 21 CFR Parte 11")
    r_sub.font.name = "Calibri"
    r_sub.font.size = Pt(11)
    r_sub.italic = True
    r_sub.font.color.rgb = COLOR_MUTED

    meta_table = doc.add_table(rows=5, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_table.autofit = False
    meta_data = [
        ("Preparado Por:", "Mobrilz Pvt. Ltd. (Noida y Ahmedabad, India)"),
        ("Preparado Para / Cliente:", "Dirección Ejecutiva y Gestión de Laboratorio Químico y Geoquímico"),
        ("Cotización Total / Inversión:", "USD $10,800 (Precio Cerrado Llave en Mano / 720 Horas Dedicadas de Ingeniería)"),
        ("Plazo y Esfuerzo de Ejecución:", "90 Días Hábiles (17 a 18 Semanas, 5 Hitos de Entrega por Sprints)"),
        ("Versión y Fecha:", "Versión 1.0 Definitiva — Noviembre 2026 (Propuesta Válida por 4 Semanas)")
    ]
    for idx, (k, v) in enumerate(meta_data):
        row = meta_table.rows[idx]
        cell_k, cell_v = row.cells[0], row.cells[1]
        cell_k.width = Inches(2.3)
        cell_v.width = Inches(4.7)
        set_cell_background(cell_k, HEX_LIGHT_BG)
        set_cell_background(cell_v, "FFFFFF")
        set_cell_margins(cell_k, 60, 60, 100, 100)
        set_cell_margins(cell_v, 60, 60, 100, 100)
        p_k = cell_k.paragraphs[0]
        r_k = p_k.add_run(k)
        r_k.bold = True
        r_k.font.size = Pt(9.5)
        r_k.font.color.rgb = COLOR_PRIMARY
        p_v = cell_v.paragraphs[0]
        r_v = p_v.add_run(v)
        r_v.font.size = Pt(9.5)
        r_v.font.color.rgb = COLOR_SECONDARY

    doc.add_page_break()

    # ==================== 1. RESUMEN EJECUTIVO ====================
    style_heading("1 Resumen Ejecutivo", level=1)
    
    add_p("Mobrilz es una empresa proveedora de servicios de tecnología de la información, constituida activamente como sociedad de responsabilidad limitada privada, con sede principal en E-160, Sector 63, Noida, Uttar Pradesh, India, código postal 201301, y con centros de desarrollo de software en Noida y Ahmedabad integrados por más de 150 profesionales internos. Somos líderes en desarrollo de aplicaciones móviles, desarrollo de sistemas web empresariales, videojuegos y servicios de marketing digital.")
    
    add_p("Principales Ventajas de Trabajar con Mobrilz:", bold_prefix="")
    advantages = [
        "Tiempo de respuesta rápido y soporte técnico ágil",
        "Equipo especializado integrado por profesionales certificados",
        "Historial comprobado en sistemas industriales de misión crítica",
        "Referencias verificables a nivel internacional",
        "Acuerdos de nivel de servicio garantizados (SLA)",
        "Área de servicio especializada, enfocada y de alto rendimiento",
        "Metodología ágil e iterativa orientada a entregables funcionales",
        "Procesos y estándares de calidad alineados con normas ISO"
    ]
    for adv in advantages:
        add_bullet(adv)

    style_heading("1.1 Contexto del Proyecto y Modelo Operativo (Caso de Estudio: SGS Perú CCLAS EL)", level=2)
    add_p("El CLIENTE requiere un Sistema de Gestión de Información de Laboratorio (LIMS) moderno, 100% web y propio, desarrollado a la medida de sus operaciones químicas y geoquímicas. Para definir los requerimientos funcionales, el CLIENTE facilitó la documentación técnica, 97 tablas relacionales de base de datos (S2CREATE.SQL), manuales operativos (Manual de Usuario_CCLAS.pdf) y algoritmos de control de calidad del sistema CCLAS EL, software empleado históricamente en las sedes analíticas de SGS Perú.")
    add_p("El CLIENTE indicó explícitamente que no cuenta con las claves de activación ni licencias del software CCLAS EL ('Lamentablemente no tengo las claves'). Tras el análisis de ingeniería inversa realizado por nuestros arquitectos de software, confirmamos que la ausencia de claves no representa obstáculo alguno: CCLAS EL es un software de escritorio de más de 20 años de antigüedad, concebido en tecnologías de 32 bits de Microsoft (COM/DCOM, Visual Basic 6 y cuadrículas FarPoint Spread 7) atadas a llaves de seguridad física por hardware (dongles Sentinel) y bases de datos obsoletas. Intentar desproteger o parchar dicho ejecutable antiguo resultaría en un producto inestable, vulnerable y no apto para la web ni para dispositivos móviles. En su lugar, Mobrilz aprovechará la lógica de negocio, las estructuras de datos y los modelos matemáticos de tolerancia analítica de SGS Perú para construir desde cero un LIMS propio, moderno y web-nativo, garantizando al CLIENTE la propiedad intelectual exclusiva (100% IP transfer), sin pago recurrente de licencias por usuario y preparado para auditorías de acreditación bajo la norma ISO/IEC 17025:2017.")

    # ==================== 2. COMPONENTES ENTREGABLES DEL PRODUCTO ====================
    style_heading("2 Componentes Entregables del Producto", level=1)
    add_p("El alcance del proyecto comprende el diseño, desarrollo, pruebas y puesta en producción de los siguientes componentes principales:")
    components = [
        ("Diseño y Desarrollo del Portal de Clientes: ", "Portal web y móvil responsivo (PWA) de autoservicio que permite a los clientes mineros e industriales registrar solicitudes de ensayo, monitorear en tiempo real el avance de sus muestras (etapas de preparación y análisis), descargar certificados oficiales de análisis en PDF con firma digital y exportar resultados en formatos CSV/Excel compatibles con softwares de modelamiento minero (Datamine, Vulcan, Leapfrog)."),
        ("Diseño y Desarrollo del Panel de Administración y Operaciones del Laboratorio: ", "Centro de mando web integral para el personal de laboratorio que gestiona el control de acceso basado en roles (RBAC), catálogo de métodos y analitos, recepción electrónica de muestras con generación de códigos de barras (Code128 / QR), armado de lotes analíticos, grilla de captura rápida de datos por teclado, motor de cálculo dinámico de concentraciones y validación escalonada multinivel (Analista -> Supervisor -> Signatario Técnico)."),
        ("Diseño y Desarrollo de la Pasarela de Conectividad de Instrumentos (Agente Edge): ", "Servicio residente local, liviano y seguro, que se conecta directamente a balanzas analíticas mediante puertos seriales RS-232 / USB para la captura automática de pesos de muestras y crisoles, además de módulos de monitoreo automático de carpetas para ingesta de archivos de espectrómetros (ICP-OES, AAS, XRF)."),
        ("Diseño y Desarrollo del Motor de Calidad Analítica (QA/QC) y Control Estadístico (SPC): ", "Módulo automatizado de inserción y evaluación de Materiales de Referencia Certificados (CRM/Estándares), blancos de método, duplicados analíticos (% RPD), curvas de precisión de Thompson & Howarth, cartas de control de Shewhart y gráficos Cusum con bloqueo preventivo automático de lotes fuera de tolerancia.")
    ]
    for c_title, c_desc in components:
        add_bullet(c_desc, bold_prefix=c_title)

    # ==================== 3. ESTIMACIÓN DEL PROYECTO ====================
    style_heading("3 Estimación del Proyecto", level=1)
    add_p("La cotización propuesta es de USD $10,800, y la estimación total de esfuerzo es de 90 Días Hábiles (18 Semanas). Una vez recibida su aprobación y confirmación formal, iniciaremos el cronograma de ejecución según nuestro plan de asignación de recursos dedicados.")
    
    add_p("Resumen del Modelo Comercial y de Recursos:", bold_prefix="")
    add_bullet("USD $10,800 (Precio fijo cerrado llave en mano con pagos vinculados a hitos verificables).", bold_prefix="Inversión Total: ")
    add_bullet("720 Horas de ingeniería especializada dedicadas por un escuadrón full-time de 3 desarrolladores.", bold_prefix="Esfuerzo de Desarrollo: ")
    add_bullet("USD $15.00 / hora.", bold_prefix="Tarifa Neta Efectiva: ")
    add_bullet("90 Días Hábiles (17 a 18 semanas) sin incluir fines de semana ni feriados nacionales.", bold_prefix="Plazo de Ejecución: ")
    add_bullet("100% de propiedad intelectual, código fuente completo sin encriptar y cero costo de licencias por usuario.", bold_prefix="Propiedad y Licenciamiento: ")

    # ==================== 4. HERRAMIENTAS Y TECNOLOGÍAS ====================
    style_heading("4 Herramientas y Tecnologías", level=1)
    add_p("El sistema se construirá sobre tecnologías modernas, abiertas y de alto rendimiento, optimizadas para garantizar latencias mínimas, cero instalación de clientes de escritorio y total cumplimiento de las normas de integridad de datos de laboratorio:")

    tech_table = doc.add_table(rows=7, cols=2)
    tech_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    tech_table.autofit = False
    tech_rows = [
        ("Fases de Desarrollo", "Herramientas y Tecnologías"),
        ("Análisis de Requerimientos y Planificación", "Google Docs / Hojas de Cálculo, JIRA, Enterprise Architect, Postman API, Git"),
        ("Frontend Web (Portal de Clientes y Admin)", "Next.js 15 / React 19 (TypeScript), Tailwind CSS, AG Grid Enterprise, shadcn/ui, HTML5, CSS3"),
        ("Frontend Móvil / App (Tabletas de Preparación)", "Progressive Web App (PWA) con soporte para escaneo de códigos de barra térmicos (Zebra/Honeywell) y cámara QR"),
        ("Backend (Servicios API y Motor de Cálculo)", "Python 3.12 (FastAPI), Celery Task Queue, NumPy, SciPy, Pandas, Typst / Weasyprint para PDFs Vectoriales"),
        ("Base de Datos y Caché de Alta Velocidad", "PostgreSQL 16+ (Esquema relacional, parámetros en JSONB, Row-Level Security, Pistas de Auditoría) y Redis 7"),
        ("Pasarela de Hardware e Instrumentos (Edge)", "Servicio local en Go (Golang) / Python 3 (PySerial, Watchdog) para captura serial RS-232 de Balanzas Mettler/Sartorius")
    ]
    for idx, (col1, col2) in enumerate(tech_rows):
        row = tech_table.rows[idx]
        c1, c2 = row.cells[0], row.cells[1]
        c1.width = Inches(2.5)
        c2.width = Inches(4.5)
        set_cell_margins(c1, 60, 60, 100, 100)
        set_cell_margins(c2, 60, 60, 100, 100)
        if idx == 0:
            set_cell_background(c1, HEX_PRIMARY)
            set_cell_background(c2, HEX_PRIMARY)
            p1, p2 = c1.paragraphs[0], c2.paragraphs[0]
            r1, r2 = p1.add_run(col1), p2.add_run(col2)
            r1.bold = r2.bold = True
            r1.font.color.rgb = r2.font.color.rgb = RGBColor(255, 255, 255)
        else:
            set_cell_background(c1, HEX_LIGHT_BG if idx % 2 == 1 else "FFFFFF")
            set_cell_background(c2, HEX_LIGHT_BG if idx % 2 == 1 else "FFFFFF")
            p1, p2 = c1.paragraphs[0], c2.paragraphs[0]
            r1, r2 = p1.add_run(col1), p2.add_run(col2)
            r1.bold = True
            r1.font.size = Pt(9.5)
            r2.font.size = Pt(9.5)

    doc.add_page_break()

    # ==================== 5. CONDICIONES COMERCIALES Y CALENDARIO DE PAGOS ====================
    style_heading("5 Términos Comerciales y Calendario de Pagos", level=1)
    add_p("Los pagos del proyecto están estrictamente condicionados a la entrega y aprobación de hitos funcionales verificables:")

    pay_table = doc.add_table(rows=7, cols=4)
    pay_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    pay_table.autofit = False
    pay_data = [
        ("N°", "Tareas y Entregables del Hito", "Plazo / Días Hábiles", "Monto (USD)"),
        ("1", "Hito 1: Inicio del Proyecto, Arquitectura Base, Catálogo Maestro de Métodos Analíticos, Analitos y Procedimientos SOP (Anticipo)", "Semanas 1–3\n(15 Días Hábiles)", "USD $2,700\n(25%)"),
        ("2", "Hito 2: Recepción de Muestras, Registro de Trabajos, Motor de Código de Barras (Code128/QR), Cadena de Custodia y Lotes", "Semanas 4–7\n(20 Días Hábiles)", "USD $2,700\n(25%)"),
        ("3", "Hito 3: Grilla Web de Alta Velocidad (Captura por Teclado), Motor Dinámico de Fórmulas Químicas, Humedad y Diluciones", "Semanas 8–11\n(20 Días Hábiles)", "USD $2,160\n(20%)"),
        ("4", "Hito 4: Motor de Control de Calidad (QA/QC), Curvas de Thompson-Howarth, Cartas de Control Shewhart y Bloqueo de Lotes", "Semanas 12–15\n(20 Días Hábiles)", "USD $1,620\n(15%)"),
        ("5", "Hito 5: Conectividad Serial de Balanzas RS-232, Lectores Espectrómetros, Certificados CoA ISO 17025 con QR, UAT y Go-Live", "Semanas 16–18\n(15 Días Hábiles)", "USD $1,620\n(15%)"),
        ("Total Cotización", "Sistema LIMS Químico Llave en Mano Completo (720 Horas Dedicadas de Ingeniería @ $15.00/h)", "90 Días Hábiles\n(17–18 Semanas)", "USD $10,800\n(100%)")
    ]
    for idx, (s, t, d, a) in enumerate(pay_data):
        row = pay_table.rows[idx]
        cells = [row.cells[0], row.cells[1], row.cells[2], row.cells[3]]
        cells[0].width = Inches(0.6)
        cells[1].width = Inches(3.8)
        cells[2].width = Inches(1.4)
        cells[3].width = Inches(1.2)
        for c in cells:
            set_cell_margins(c, 60, 60, 80, 80)
        if idx == 0:
            for c in cells: set_cell_background(c, HEX_PRIMARY)
            for i_c, text_c in enumerate([s, t, d, a]):
                p_c = cells[i_c].paragraphs[0]
                r_c = p_c.add_run(text_c)
                r_c.bold = True
                r_c.font.color.rgb = RGBColor(255, 255, 255)
        elif idx == 6:
            for c in cells: set_cell_background(c, "E2E8F0")
            for i_c, text_c in enumerate([s, t, d, a]):
                p_c = cells[i_c].paragraphs[0]
                r_c = p_c.add_run(text_c)
                r_c.bold = True
                r_c.font.color.rgb = COLOR_PRIMARY
        else:
            bg = HEX_LIGHT_BG if idx % 2 == 1 else "FFFFFF"
            for c in cells: set_cell_background(c, bg)
            for i_c, text_c in enumerate([s, t, d, a]):
                p_c = cells[i_c].paragraphs[0]
                r_c = p_c.add_run(text_c)
                if i_c in [0, 3]: r_c.bold = True
                r_c.font.size = Pt(9.5)

    add_p("**NOTA: El cronograma de ejecución no incluye fines de semana ni feriados nacionales.", italic=True, space_after=2)
    add_p("*Esta cotización es formalmente válida durante 4 semanas a partir de la fecha de entrega de la propuesta.", italic=True, space_after=12)

    # ==================== 6. CASO DE ESTUDIO ====================
    style_heading("6 Caso de Estudio: Ingeniería Inversa del Sistema CCLAS EL de SGS Perú", level=1)
    add_p("CCLAS EL (Computerised Chemical Laboratory Automation System - Enterprise Laboratory), desarrollado por Mincom/Datamine, representa el estándar histórico de operación para laboratorios mineros, geoquímicos e industriales a nivel global y en operaciones de primer orden como SGS Perú. De nuestro análisis minucioso de los archivos facilitados, hemos descompuesto la arquitectura en 6 módulos operacionales fundamentales:")
    
    modules = [
        ("Módulo 1: Catálogo de Métodos y Analitos (SCHEME, PROCREG): ", "Parametrización completa de métodos analíticos (ej. FA30-AAS Ensayo al Fuego para Oro, ICP40B digestión multiácida multielemento, XRF77, Gravimetría, Titulación). Gestiona límites estadísticos de detección (StatDL), límites de reporte (<DL, >UL), umbrales de advertencia (LFL/LFH), límites de acción crítica (CHK) con autorización de supervisor (IGN) y recetas operativas de preparación física (secado, chancado, cuarteo Jones, pulverizado)."),
        ("Módulo 2: Recepción de Muestras y Cadena de Custodia (PROFJOB, STJOB): ", "Registro de órdenes de trabajo clasificadas por matriz (roca, testigo de perforación, suelo, sedimento, concentrado mineral, soluciones, aguas). Generación automática de identificador único de laboratorio (LID) mapeado al código de muestra del cliente (CUID). Impresión de etiquetas térmicas con códigos de barra (Code128/QR), control de estantes de almacenamiento de pulpas/rechazos y armado de lotes de digestión y fundición."),
        ("Módulo 3: Grilla Web de Captura Rápida de Datos (DATA): ", "Grilla interactiva de alto rendimiento optimizada para teclado numérico y tabulación rápida, replicando la experiencia de escritorio de FarPoint Spread 7. Motor de cálculo de concentraciones finales, factores de dilución, pesajes de tara/muestra y correcciones por porcentaje de humedad en base seca."),
        ("Módulo 4: Aseguramiento de Calidad y Control Estadístico (QCONTROL, SPC): ", "Inserción algorítmica y validación automática de estándares certificados (CRM), blancos de método, duplicados analíticos y de preparación. Implementación estricta de la fórmula de tolerancia de Thompson & Howarth:\n  Tolerancia (%) = (100 * StatDL / ValorEsperado) + LimRep\nGeneración de cartas de control Shewhart en tiempo real (±2σ advertencia, ±3σ rechazo) y cartas Cusum para detección de derivas instrumentales, con bloqueo automático de lotes fallidos."),
        ("Módulo 5: Integración con Instrumentos de Laboratorio (INSTRUMENT): ", "Captura serial directa RS-232 para balanzas analíticas (Mettler Toledo, Sartorius) con tecla 'Print' para eliminar la transcripción manual, y monitoreo automático de carpetas para ingesta de archivos de espectrómetros (PerkinElmer, Thermo Fisher, Agilent)."),
        ("Módulo 6: Aprobación Multinivel y Certificados de Análisis (REPORT): ", "Flujo escalonado de separación de funciones (Analista -> Supervisor de Sección -> Signatario Técnico). Emisión de Certificados de Análisis (CoA) oficiales en PDF vectorial bajo la norma ISO/IEC 17025:2017 con código QR de verificación criptográfica y exportaciones de datos en CSV para Datamine, Vulcan y Leapfrog.")
    ]
    for m_title, m_desc in modules:
        add_bullet(m_desc, bold_prefix=m_title)

    # ==================== 7. BRD ====================
    style_heading("7 Documento de Requerimientos de Negocio (BRD)", level=1)
    add_p("El BRD formaliza los objetivos estratégicos y operacionales que justifican el desarrollo del nuevo sistema:")
    add_bullet("Eliminar por completo los errores de transcripción humana automatizando la lectura de balanzas analíticas y la ingesta de espectrómetros.", bold_prefix="RN-01 Cero Errores de Transcripción: ")
    add_bullet("Reducir el tiempo de respuesta (TAT) del laboratorio entre un 40% y 60% desde la recepción de la muestra hasta el reporte final.", bold_prefix="RN-02 Aceleración del Turnaround Time: ")
    add_bullet("Cumplimiento normativo integral con ISO/IEC 17025:2017 (Cláusulas 7.7 y 7.8) y pistas de auditoría inmutables según 21 CFR Parte 11.", bold_prefix="RN-03 Preparación para Acreditaciones y Auditorías: ")
    add_bullet("Propiedad exclusiva e irrevocable del 100% del software para el CLIENTE, sin cobros recurrentes de licencias por usuario o terminal.", bold_prefix="RN-04 Autonomía Tecnológica Total: ")
    add_bullet("Brindar a los clientes mineros e industriales transparencia total con seguimiento web de muestras y validación instantánea de certificados.", bold_prefix="RN-05 Valor Comercial y Diferenciación: ")

    # ==================== 8. SOW ====================
    style_heading("8 Declaración de Trabajo (SOW)", level=1)
    add_p("Mobrilz ejecutará las actividades de ingeniería y entregables a lo largo de 5 sprints estructurados:")
    sow_items = [
        ("Arquitectura y Base de Datos: ", "Diseño y despliegue del esquema relacional PostgreSQL 16+ con soporte multinquilino, seguridad RBAC y tablas de auditoría inmutables."),
        ("Catálogo Maestro de Métodos: ", "Construcción de módulos de parametrización para métodos analíticos, analitos, unidades, factores de conversión y procedimientos de preparación (SOPs)."),
        ("Recepción de Muestras y Código de Barras: ", "Implementación del registro de órdenes de trabajo, generación de etiquetas térmicas Code128/QR, trazabilidad física en almacén y armado de lotes."),
        ("Grilla Web de Alta Velocidad: ", "Desarrollo del componente AG Grid Enterprise con soporte de navegación por teclado, atajos, pegado masivo y fórmulas químicas dinámicas."),
        ("Motor de Calidad QA/QC y Estadísticas: ", "Implementación de las curvas de precisión de Thompson-Howarth, gráficos Shewhart, cartas Cusum y algoritmo de retención preventiva de lotes."),
        ("Pasarela de Instrumentos (Edge Agent): ", "Desarrollo del servicio local para captura serial RS-232 de balanzas y vigía de carpetas para reportes de espectrómetros."),
        ("Motor de Certificados de Análisis (CoA): ", "Generador de informes oficiales en PDF vectorial bajo norma ISO 17025 con código QR de verificación en línea y firmas digitales."),
        ("Puesta en Marcha y Transferencia: ", "Instalación en la infraestructura del CLIENTE, capacitación operativa, manuales de usuario en español y 30 días de garantía técnica.")
    ]
    for s_title, s_desc in sow_items:
        add_bullet(s_desc, bold_prefix=s_title)

    # ==================== 9. FRS ====================
    style_heading("9 Especificación de Requerimientos Funcionales (FRS)", level=1)
    frs_items = [
        ("FRS 1.0 Métodos y Analitos: ", "Soporte para métodos multielemento, guardando símbolo químico, número CAS, peso molecular, unidades (ppm, ppb, %, g/t, mg/L), StatDL, límites reportables (<DL, >UL) y límites de acción crítica (CHK/IGN)."),
        ("FRS 2.0 Recepción y Códigos de Barra: ", "Captura de cabeceras de trabajo, generación correlativa de códigos LID y CUID, impresión de etiquetas Code128/QR y control de racks en almacén."),
        ("FRS 3.0 Armado de Lotes y QC: ", "Agrupación de muestras en gradillas analíticas (24 a 50 posiciones) con inserción programada de estándares CRM, blancos y duplicados."),
        ("FRS 4.0 Grilla de Datos y Cálculos: ", "Captura ágil por teclado y cálculo automático de concentración final:\n  Concentración = ((Lectura - Blanco) * FactorDilución * VolumenFinal) / PesoMuestra\ncon factores gravimétricos, corrección por humedad y reglas de redondeo ASTM E29."),
        ("FRS 5.0 Validación Automática de QA/QC: ", "Verificación de recuperaciones de CRM según límites certificados ±2σ y ±3σ, cálculo de % RPD en duplicados, detección de contaminación en blancos y bloqueo de lotes."),
        ("FRS 6.0 Agente Edge de Instrumentos: ", "Lectura de pesos por puerto serial RS-232 al detectar estabilidad o presionar 'Print' en balanza, e ingesta automática de archivos CSV/TXT/XML de espectrómetros."),
        ("FRS 7.0 Aprobación y Firmas Electrónicas: ", "Flujo escalonado de 3 niveles (Analista -> Supervisor -> Signatario) con reautenticación de seguridad conforme a 21 CFR Parte 11."),
        ("FRS 8.0 Certificados CoA Acreditados: ", "Generación de certificados oficiales en PDF con código QR verificable en la web y exportación de datos en formatos CSV para minería."),
        ("FRS 9.0 Pistas de Auditoría Inmutables: ", "Registro automático de toda inserción, modificación o anulación con fecha, hora, usuario, IP, valor anterior, valor nuevo y motivo del cambio.")
    ]
    for f_title, f_desc in frs_items:
        add_bullet(f_desc, bold_prefix=f_title)

    doc.add_page_break()

    # ==================== 10. HISTORIAS DE USUARIO Y FLUJOS ====================
    style_heading("10 Historias de Usuario en Primera Persona y Diagramas de Flujo", level=1)
    
    stories = [
        ("10.1 Técnico de Recepción de Muestras: ", 
         "\"Como Técnico de Recepción, quiero ingresar las órdenes de trabajo contra el manifiesto de envío del cliente e imprimir etiquetas durables de códigos de barra al instante, para que ninguna muestra se confunda o extravíe en el laboratorio.\"",
         "[Manifiesto Cliente] ---> [Crear Orden Electrónica] ---> [Auto-Generar LID y CUID] ---> [Imprimir Etiquetas Código de Barras] ---> [Entrega a Sala de Preparación]"),
        
        ("10.2 Operador de Preparación Mecánica: ", 
         "\"Como Operador de Preparación, quiero registrar los pesos húmedos/secos, ciclos de secado en horno y controles granulométricos de malla, para asegurar que la muestra cumpla con la finura requerida antes del ataque químico.\"",
         "[Recepción en Preparación] ---> [Horno de Secado (105°C)] ---> [Chancadora de Quijada] ---> [Cuarteador Jones] ---> [Pulverizador de Anillos] ---> [Control Malla >85% <75µm] ---> [Pulpa a Laboratorio]"),
        
        ("10.3 Químico Pesador / Analista: ", 
         "\"Como Químico Analista, quiero que las lecturas de peso de mi balanza analítica Mettler Toledo se transmitan directamente a la cuadrícula del LIMS al presionar el botón 'Print', para no tener que anotar ni digitar pesos manualmente jamás.\"",
         "[Abrir Hoja de Trabajo] ---> [Seleccionar Posición de Crisol] ---> [Colocar Muestra en Balanza] ---> [Presionar 'Print' en Balanza] ---> [Peso Registrado en LIMS]"),
        
        ("10.4 Operador de Espectrometría (ICP / AAS): ", 
         "\"Como Operador de Espectrometría, quiero que el archivo de exportación de la corrida del ICP-OES sea leído e importado automáticamente al lote activo, de manera que las concentraciones de 36 elementos para 50 muestras se carguen en segundos.\"",
         "[Ejecutar Corrida Analítica] ---> [Instrumento Exporta Archivo CSV] ---> [Agente Edge Procesa Datos] ---> [Mapeo Automático a Muestras] ---> [Cálculo de Concentración Final]"),
        
        ("10.5 Oficial de Aseguramiento de Calidad (QA): ", 
         "\"Como Oficial de Calidad, quiero que el sistema aplique automáticamente las curvas de tolerancia de Thompson-Howarth y los límites de los estándares CRM, bloqueando de inmediato cualquier lote donde falle un estándar o blanco.\"",
         "[Lectura de Lote Finalizada] ---> [Calcular % Recuperación CRM] ---> [Evaluar Curva Thompson-Howarth] ---> [Conforme: Pase a Supervisión | Falla: Bloqueo Automático de Lote]"),
        
        ("10.6 Signatario Técnico / Director de Laboratorio: ", 
         "\"Como Signatario Técnico del laboratorio, quiero revisar con un clic los gráficos de calidad, observaciones del supervisor y pistas de auditoría antes de estampar mi firma digital en el Certificado de Análisis final.\"",
         "[Bandeja de Aprobación] ---> [Verificar Métricas de QC] ---> [Revisar Validación Técnica] ---> [Aplicar Firma Digital] ---> [Generar Certificado CoA en PDF con QR]"),
        
        ("10.7 Geólogo Minero / Cliente Externo: ", 
         "\"Como Geólogo Minero en el campamento, quiero escanear el código QR del certificado de análisis con mi teléfono y comprobar al instante que las leyes de mineral coinciden con la base de datos inalterable del laboratorio.\"",
         "[Recibir PDF del Certificado] ---> [Escanear Código QR] ---> [Conexión Segura HTTPS de Validación] ---> [Verificar Firma y Leyes de Mineral] ---> [Descargar Archivo CSV para Modelamiento]")
    ]
    for s_title, s_story, s_flow in stories:
        style_heading(s_title, level=2)
        add_p(s_story, italic=True)
        add_p(s_flow, bold_prefix="Flujo de Proceso: ", space_after=8)

    # ==================== 11. SUPUESTOS, RIESGOS Y MITIGACIONES ====================
    style_heading("11 Supuestos, Dependencias, Riesgos y Mitigaciones", level=1)
    
    style_heading("11.1 Supuestos Técnicos y Operacionales Explícitos", level=2)
    assumptions = [
        "El CLIENTE proporcionará un servidor dedicado o instancia en la nube que cumpla con los requerimientos mínimos: 4 vCPU, 16 GB RAM, 200 GB SSD con Ubuntu 22.04 LTS o Windows Server 2022.",
        "Las balanzas analíticas cuentan con puertos de comunicación serial RS-232 operativos o adaptadores USB a Serial conectados a las terminales de red del laboratorio.",
        "Los softwares de adquisición de los espectrómetros (ICP-OES, AAS, XRF) disponen de la función de exportación de corridas analíticas a carpetas locales en formato delimitado CSV, TXT o XML.",
        "El CLIENTE suministrará la lista oficial de métodos analíticos, límites de detección, analitos de interés y certificados de estándares CRM durante el Hito 1."
    ]
    for a in assumptions: add_bullet(a)

    style_heading("11.2 Matriz de Riesgos y Mitigaciones de Ingeniería", level=2)
    risk_table = doc.add_table(rows=6, cols=3)
    risk_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    risk_table.autofit = False
    risk_data = [
        ("Riesgo Identificado", "Impacto / Probabilidad", "Estrategia de Mitigación de Ingeniería"),
        ("Desconexión del cable serial o lecturas inestables durante el pesaje.", "Alto / Medio", "El Agente Edge implementa filtros regex estrictos y valida los indicadores de estabilidad de la balanza ('ST' vs 'US'). Las lecturas inestables se rechazan con alarma sonora."),
        ("Lecturas de espectrómetro por debajo del límite de detección (<DL) o por encima del rango (>UL).", "Medio / Alto", "El sistema almacena el valor numérico crudo en la pista de auditoría, formatea el reporte como '< DL' y genera alertas para flujo de dilución secundaria en muestras sobre rango."),
        ("Falla de un estándar QC en un lote que contiene muestras urgentes (Rush).", "Alto / Bajo", "El supervisor dispone de una función de 'Repetición Aislada' para las muestras urgentes acotadas con nuevos estándares, sin invalidar la investigación del lote original."),
        ("Corte de conexión a Internet en las instalaciones del laboratorio.", "Alto / Medio", "El Agente Edge incorpora un búfer local SQLite cifrado que almacena temporalmente los pesajes y archivos instrumentales, sincronizándolos automáticamente al reconectar."),
        ("Solicitud del cliente para enmendar un Certificado de Análisis ya firmado.", "Medio / Bajo", "En estricto apego a ISO 17025 (Cláusula 7.8.8), el certificado original nunca se sobrescribe; se emite una enmienda oficial (ej. CoA-REV1) referenciando el original y motivando el cambio.")
    ]
    for idx, (col1, col2, col3) in enumerate(risk_data):
        row = risk_table.rows[idx]
        c1, c2, c3 = row.cells[0], row.cells[1], row.cells[2]
        c1.width = Inches(2.2)
        c2.width = Inches(1.3)
        c3.width = Inches(3.5)
        for c in [c1, c2, c3]: set_cell_margins(c, 50, 50, 70, 70)
        if idx == 0:
            for c in [c1, c2, c3]: set_cell_background(c, HEX_PRIMARY)
            for i_c, text_c in enumerate([col1, col2, col3]):
                p_c = [c1, c2, c3][i_c].paragraphs[0]
                r_c = p_c.add_run(text_c)
                r_c.bold = True
                r_c.font.color.rgb = RGBColor(255, 255, 255)
        else:
            bg = HEX_LIGHT_BG if idx % 2 == 1 else "FFFFFF"
            for c in [c1, c2, c3]: set_cell_background(c, bg)
            p1, p2, p3 = c1.paragraphs[0], c2.paragraphs[0], c3.paragraphs[0]
            r1, r2, r3 = p1.add_run(col1), p2.add_run(col2), p3.add_run(col3)
            r1.bold = True
            r1.font.size = r2.font.size = r3.font.size = Pt(9)

    doc.add_page_break()

    # ==================== 12. NOTAS, ASPECTOS DESTACADOS Y REQUISITOS DEL CLIENTE ====================
    style_heading("12 Notas Contractuales, Aspectos Destacados y Requisitos del Cliente", level=1)
    
    style_heading("12.1 Notas Contractuales", level=2)
    add_bullet("El cronograma de trabajo no incluye las fases de diseño conceptual, retroalimentación del cliente ni demoras en el despliegue del servidor.")
    add_bullet("Los plazos indicados están expresados en Horas de Trabajo y no incluyen fines de semana ni días feriados.")
    add_bullet("El cliente proporcionará todas las APIs de terceros, accesos a servidores y dependencias necesarias. Cualquier demora derivada no será contabilizada dentro del cronograma.")
    add_bullet("Cualquier página, pantalla o funcionalidad adicional que no se encuentre descrita en esta propuesta será objeto de un nuevo Alcance de Trabajo (SOW) y cotización por separado.")

    style_heading("12.2 Aspectos Destacados del Proyecto", level=2)
    add_bullet("Inicio del Proyecto: Los trabajos iniciarán dentro de la semana siguiente a la adjudicación y firma formal.")
    add_bullet("Se habilitará un servidor de pruebas (staging) para entregas intermedias continuas y revisiones ágiles.")
    add_bullet("Todo el código fuente está protegido bajo acuerdo de confidencialidad (NDA) y será de propiedad exclusiva del CLIENTE.")
    add_bullet("Se utilizarán herramientas profesionales de gestión y colaboración ágil para el seguimiento en tiempo real del proyecto.")
    add_bullet("Cualquier herramienta, módulo o componente de terceros que requiera licenciamiento será sufragado y pertenecerá al CLIENTE.")

    style_heading("12.3 Requisitos Solicitados al Cliente", level=2)
    add_bullet("Toma oportuna de decisiones en aquellos aspectos que impacten el cronograma y costo, priorizando alternativas ágiles.")
    add_bullet("Aprobación formal de los diseños y pantallas presentados, garantizando retroalimentación sobre conceptos de UI/UX dentro de los 2 días hábiles posteriores a su recepción.")
    add_bullet("Garantizar la realización de pruebas de aceptación por parte de los usuarios del laboratorio a partir de los 15 días hábiles previos a la fecha de lanzamiento, contando con los dispositivos de prueba necesarios.")
    add_bullet("Proveer retroalimentación sobre los flujos de trabajo web y móviles dentro de los 2 días hábiles de haberlos recibido.")
    add_bullet("Adquirir la infraestructura de servidor requerida y suministrar las credenciales de acceso correspondientes a Mobrilz.")

    # ==================== 13. EQUIPO PROPUESTO Y MODELO DE TRABAJO ====================
    style_heading("13 Equipo Propuesto y Modelo de Trabajo", level=1)
    add_p("El equipo asignado para alcanzar los entregables en el plazo de 90 Días Hábiles, con una dedicación de 35 horas semanales por recurso, está conformado por:")

    team_table = doc.add_table(rows=5, cols=2)
    team_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    team_table.autofit = False
    team_rows = [
        ("Designación / Rol", "Disponibilidad y Alcance de Responsabilidad"),
        ("Gerente de Proyecto (Project Manager)", "Disponible durante todo el ciclo del proyecto (Punto único de contacto para la coordinación de sprints y seguimiento)"),
        ("Diseñadores UI/UX", "Especialista Senior en Experiencia de Usuario (Diseño de interfaces PWA, paletas, sistemas de diseño y etiquetas térmicas)"),
        ("Desarrolladores (Escuadrón Dedicado)", "3 Desarrolladores Profesionales de Tiempo Completo:\n• Arquitecto Full-Stack Senior (FastAPI, PostgreSQL, Curvas Thompson-Howarth)\n• Ingeniero Frontend Senior (Next.js, Grilla AG Grid de Alta Velocidad por Teclado)\n• Ingeniero QA & Integración Hardware (Agente Serial RS-232 Balanzas y Espectrómetros)"),
        ("Analista de Calidad (Quality Analyst)", "Ingeniero QA Dedicado (Automatización de pruebas, precisión matemática de cálculos y validación ISO 17025)")
    ]
    for idx, (d1, d2) in enumerate(team_rows):
        row = team_table.rows[idx]
        c1, c2 = row.cells[0], row.cells[1]
        c1.width = Inches(2.3)
        c2.width = Inches(4.7)
        set_cell_margins(c1, 50, 50, 80, 80)
        set_cell_margins(c2, 50, 50, 80, 80)
        if idx == 0:
            set_cell_background(c1, HEX_PRIMARY)
            set_cell_background(c2, HEX_PRIMARY)
            p1, p2 = c1.paragraphs[0], c2.paragraphs[0]
            r1, r2 = p1.add_run(d1), p2.add_run(d2)
            r1.bold = r2.bold = True
            r1.font.color.rgb = r2.font.color.rgb = RGBColor(255, 255, 255)
        else:
            set_cell_background(c1, HEX_LIGHT_BG if idx % 2 == 1 else "FFFFFF")
            set_cell_background(c2, HEX_LIGHT_BG if idx % 2 == 1 else "FFFFFF")
            p1, p2 = c1.paragraphs[0], c2.paragraphs[0]
            r1, r2 = p1.add_run(d1), p2.add_run(d2)
            r1.bold = True
            r1.font.size = Pt(9.5)

    style_heading("13.1 Modelo de Trabajo Operativo", level=2)
    add_bullet("Los recursos de ingeniería desempeñarán sus funciones desde los centros de desarrollo de Mobrilz en Noida y Ahmedabad, India.")
    add_bullet("Para el levantamiento y afinamiento de requerimientos, el Gerente de Proyecto coordinará directamente con el CLIENTE como punto central de contacto.")
    add_bullet("Se establecerán reuniones semanales de sincronización y estado de avance entre el interlocutor del CLIENTE y el Gerente de Proyecto de Mobrilz.")
    add_bullet("El Gerente de Proyecto y el Diseñador atenderán de forma expedita cualquier consulta técnica vinculada a los entregables del sistema.")

    # ==================== 14. METODOLOGÍA Y DIAGRAMA DE FLUJO ====================
    style_heading("14 Metodología del Proyecto y Cronogramas", level=1)
    add_p("El proyecto se ejecutará bajo la Metodología Ágil, la cual fomenta una planificación adaptativa, desarrollo evolutivo, entregas tempranas e incrementales con un enfoque iterativo por bloques de tiempo (time-boxing), permitiendo una respuesta flexible y oportuna ante cambios.")
    add_p("A medida que se consolide el entendimiento detallado del sistema, se creará el cronograma de trabajo con las fechas tentativas de cada hito.")

    style_heading("Diagrama de Flujo del Proceso (Process Flow Diagram)", level=2)
    add_p("Nuestra Metodología… La mejor calidad con el mejor diseño", italic=True)

    if os.path.exists(flow_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(6)
        p_img.paragraph_format.space_after = Pt(12)
        doc.add_picture(flow_path, width=Inches(6.8))

    doc.add_page_break()

    # ==================== 15. TÉRMINOS Y CONDICIONES ====================
    style_heading("15 Términos y Condiciones Legales", level=1)
    tc_points = [
        "El proyecto se desarrollará inicialmente en nuestros servidores de prueba según los requerimientos. Si se requiere desplegarlo en el servidor del cliente, Mobrilz notificará con la debida anticipación y el cliente suministrará el servidor configurado según las especificaciones técnicas.",
        "Una vez efectuado el pago total de los honorarios del proyecto, el cliente obtendrá la propiedad completa, exclusiva e irrevocable del código fuente, código de APIs, esquemas de bases de datos, arquitectura y diseños UI/UX creados durante el proyecto.",
        "Mobrilz confirma expresamente que no se impondrán regalías recurrentes, cobros por licencias de usuario ni dependencias tecnológicas ocultas. El cliente podrá alojar, mantener, modificar, ampliar o transferir la aplicación con absoluta libertad.",
        "Mobrilz no aplicará ningún mecanismo de bloqueo tecnológico, encriptación de código, validación de licencias ni restricciones de control que limiten el uso pleno, modificación o transferencia del sistema por parte del cliente.",
        "Las facturas se emitirán al completarse cada uno de los hitos definidos en el plan de trabajo acordado.",
        "Se incluyen 40 horas gratuitas de soporte y mantenimiento técnico posterior al despliegue en producción para proyectos a la medida. Transcurrido este periodo, aplicarán las tarifas de mantenimiento estándar.",
        "En caso de requerirse la presencia física de recursos en las instalaciones del cliente para estudios o entregas, los costos de viáticos y traslados serán asumidos por el cliente mediante acuerdo previo.",
        "Esta propuesta cobrará validez formal una vez que Mobrilz reciba una copia debidamente firmada por el representante autorizado del cliente.",
        "Los entregables enumerados en esta propuesta constituirán la referencia contractual durante el desarrollo. Cualquier funcionalidad adicional, cambio sustancial en flujos o módulo extra requerirá una nueva cotización y estimación de plazo de entrega.",
        "Todo el contenido textual, imágenes, marcas, logotipos, servicios e integraciones de terceros serán suministrados por el cliente. Si alguno de estos insumos genera costos de adquisición o licenciamiento, los mismos serán cubiertos por el cliente.",
        "Mobrilz no será responsable de la redacción ni publicación de los contenidos analíticos cargados por el cliente en el sistema.",
        "Mobrilz no asume responsabilidad por demoras ocasionadas por la falta de entrega oportuna de credenciales, APIs o insumos requeridos por parte del cliente.",
        "Mobrilz suministrará 1 concepto principal de diseño UI/UX y hasta 2 a 3 revisiones de ajuste según las observaciones del cliente. Revisiones adicionales estarán sujetas a facturación complementaria.",
        "Mobrilz no será responsable por fallas o interrupciones generadas por el mal funcionamiento de software de terceros o cambios imprevistos en sistemas externos de instrumentos analíticos.",
        "Aquellas funciones generales que no se encuentren descritas en detalle se desarrollarán conforme a las mejores prácticas de la industria y estándares de código abierto consolidados.",
        "El registro de dominios web y los servidores de producción para la instalación definitiva del producto serán contratados y puestos a disposición por el cliente según las especificaciones de Mobrilz.",
        "Ninguna de las partes podrá contratar, contactar ni trabajar directa o indirectamente con empleados o exempleados de la otra parte durante la vigencia del contrato y por un periodo de 5 años posteriores, salvo consentimiento expreso por escrito de los directores.",
        "El cliente asegurará que el servicio de hosting provisto cumpla con los requerimientos técnicos indicados por Mobrilz. Cualquier labor adicional de configuración de servidores no contemplada será cotizada por labor específica.",
        "El cliente facilitará las cuentas institucionales necesarias en caso de requerirse despliegues de aplicaciones, no siendo Mobrilz responsable de las políticas o rechazos de tiendas externas.",
        "En caso de terminación anticipada del contrato por decisión del cliente, los montos abonados correspondientes a hitos ya iniciados o concluidos no serán reembolsables; no obstante, Mobrilz hará entrega formal de todos los archivos y avances desarrollados hasta ese momento."
    ]
    for tc in tc_points:
        add_bullet(tc)

    # ==================== 16. FIRMAS Y ACEPTACIÓN ====================
    style_heading("16 Firmas y Aceptación Formal", level=1)
    add_p("EN TESTIMONIO DE LO CUAL, ambas partes manifiestan su total acuerdo y conformidad con el alcance, plazos y condiciones económicas establecidas en este documento:", space_after=16)

    sig_table = doc.add_table(rows=3, cols=2)
    sig_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    sig_table.autofit = False
    
    cell_client_top = sig_table.rows[0].cells[0]
    cell_mobrilz_top = sig_table.rows[0].cells[1]
    cell_client_top.width = cell_mobrilz_top.width = Inches(3.5)
    
    p_cl_hdr = cell_client_top.paragraphs[0]
    r_cl_hdr = p_cl_hdr.add_run("Por el CLIENTE / EMPRESA CONTRATANTE")
    r_cl_hdr.bold = True
    
    p_mb_hdr = cell_mobrilz_top.paragraphs[0]
    r_mb_hdr = p_mb_hdr.add_run("Por: Director - Mobrilz Pvt. Ltd.")
    r_mb_hdr.bold = True

    cell_client_mid = sig_table.rows[1].cells[0]
    cell_mobrilz_mid = sig_table.rows[1].cells[1]
    cell_client_mid.width = cell_mobrilz_mid.width = Inches(3.5)
    
    p_cl_space = cell_client_mid.paragraphs[0]
    p_cl_space.paragraph_format.space_before = Pt(36)
    
    p_mb_sig = cell_mobrilz_mid.paragraphs[0]
    p_mb_sig.paragraph_format.space_before = Pt(4)
    if os.path.exists(sig_path):
        p_mb_sig.add_run().add_picture(sig_path, width=Inches(1.8))
    
    cell_client_bot = sig_table.rows[2].cells[0]
    cell_mobrilz_bot = sig_table.rows[2].cells[1]
    cell_client_bot.width = cell_mobrilz_bot.width = Inches(3.5)
    
    p_cl_line = cell_client_bot.paragraphs[0]
    p_cl_line.add_run("Firma: ____________________________________\nNombre: __________________________________\nCargo: ___________________________________\nFecha: _____ / _____ / 2026")
    
    p_mb_line = cell_mobrilz_bot.paragraphs[0]
    p_mb_line.add_run("Firma: ____________________________________\nNombre: Aatish [Director]\nCargo: Director Ejecutivo, Mobrilz Pvt. Ltd.\nFecha: _____ / _____ / 2026")

    out_dir = "/Users/kumarutkarsh/Downloads/LIMS_Proposal_Mobrilz"
    os.makedirs(out_dir, exist_ok=True)
    out_file1 = os.path.join(out_dir, "Propuesta_Tecnica_y_Economica_LIMS_Mobrilz.docx")
    out_file2 = "/Users/kumarutkarsh/Downloads/Propuesta_Tecnica_y_Economica_LIMS_Mobrilz.docx"
    
    doc.save(out_file1)
    doc.save(out_file2)
    print(f"Propuesta en español guardada exitosamente en:\n  1. {out_file1}\n  2. {out_file2}")

if __name__ == "__main__":
    create_spanish_proposal()
