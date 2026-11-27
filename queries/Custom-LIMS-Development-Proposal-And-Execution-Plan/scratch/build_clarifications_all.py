import os, sys
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

out_dir = "/Users/ashu/Downloads/LIMS_Proposal_Mobrilz"
os.makedirs(out_dir, exist_ok=True)

scratch_dir = "/Users/ashu/.gemini/antigravity/brain/8243ac4a-aaad-43d5-a005-5a627a787a60/scratch"
logo_path = os.path.join(scratch_dir, "mobrilz_logo.png")
flow_path = os.path.join(scratch_dir, "process_flow_diagram.png")
sig_path = os.path.join(scratch_dir, "aatish_signature.png")

# 1. Update README.md to v1.4.0
readme_content = """# Proprietary Chemical LIMS (Laboratory Information Management System)
## Architectural Blueprint, Feasibility Study & Project Proposal

> **Version:** 1.4.0  
> **Status:** Client Inquiries Resolution (José Lozano Campos - 8 Binding Clarifications & 90-Day Warranty Agreement)  
> **Reference System:** CCLAS EL (SGS Peru Geochemical/Chemical Laboratory System)  
> **Target Scope:** 100% From-Scratch Development of Modern Web-Native Chemical LIMS  
> **Target Commercials:** $10,800 USD (720 hrs @ $15/hr, 3 Dedicated Engineers) | 17–18 Weeks (90 Working Days)  
> **Warranty:** 90 Calendar Days Post-Launch  
> **Compliance Target:** ISO/IEC 17025:2017, 21 CFR Part 11, GAMP 5  

---

## 1. Executive Summary & Client Request Evaluation

### 1.1 Client Request Analysis
The client provided installation binaries, database schemas (`S2CREATE.SQL`), user documentation (`Manual de Usuario_CCLAS.pdf`), and quality control specifications from **CCLAS EL** (Computerised Chemical Laboratory Automation System - Enterprise Laboratory), historically utilized by **SGS Peru** across its mining, mineral, and commercial chemical testing laboratories.

The client stated:
> *"Aquí envio el archivo que servirá como ejemplo para desarrollar un lims. propio para ser usado en laboratorios Químicos. Estos archivos los adquirí de un lims que se usaba en SGS Peru. Lamentablemente no tengo las claves."*

### 1.2 Key Findings from Reverse Engineering
1. **The Legacy System (CCLAS EL):**
   - Originally developed by Mincom Ltd / Datamine in the late 1990s and 2000s.
   - Built on 32-bit Microsoft Component Object Model (COM/DCOM), Visual Basic 6 / ActiveX controls, FarPoint Spread 7 COM grids, and SQL Server 2000 / Oracle 9i backends.
   - Protected by hard-lock hardware dongles (Rainbow Technologies / SafeNet Sentinel SuperPro) and proprietary license registration keys (`LICENCE` table).
   - **Conclusion on Legacy Binaries:** Trying to crack, patch, or revive this 20-year-old 32-bit Windows XP/2000 desktop codebase is technically obsolete, legally hazardous, and operationally unviable in modern laboratory environments.

2. **The Client's Real Need:**
   - The client does **NOT** need the outdated binary. What they need is the **battle-tested operational workflow, data structures, analytical method schemas, and rigorous QA/QC algorithms** perfected by SGS Peru over decades.
   - Developing a **proprietary, modern, web-native Chemical LIMS from scratch** is **100% doable**, significantly more maintainable, and will provide the client with 100% intellectual property ownership, zero licensing lock-in, and compliance with modern standards (ISO/IEC 17025:2017).

---

## 2. Reverse-Engineered Functional Scope (From SGS Peru CCLAS)

From our deep analysis of the 97 database tables (`S2CREATE.SQL`), user manual, and quality control training records, the system encompasses six core modules:
1. Master Data & Method Engine (Schemes, Analytes, Prep Recipes, Units)
2. Sample Reception & Tracking (Barcoding, Chain of Custody, Batches)
3. Analytical Data Entry & Calculation Engine (Spreadsheet grid, formula evaluations, mass balance)
4. QA/QC & SPC Engine (CRMs, blanks, duplicates, Thompson-Howarth precision curves, Shewhart, Cusum)
5. Validation & Status Workflow (3-tier signoff, audit trail, ISO/IEC 17025)
6. Certificate of Analysis (CoA) & Reporting (PDF with cryptographic QR, multi-format export)

---

## 3. Technology Stack & Modern Architecture

* **Frontend:** Next.js 15 / React 19 (TypeScript), Tailwind CSS, AG Grid Community (100% Free MIT Open Source, zero royalty), shadcn/ui.
* **Backend:** Python 3.12 (FastAPI), Celery, NumPy, SciPy, Pandas.
* **Database & Cache:** PostgreSQL 16+ (Multi-Tenant schema isolation, Row-Level Security) & Redis 7.
* **Edge Gateway:** Go / Python Serial RS-232 Daemon for Balances and Spectrometers.

---

## 4. Implementation Methodology: I-M-E-T Protocol

* **I - Input:** Requirements specifications, method parameters, instrument protocols.
* **M - Mission:** Explicit functional goal, acceptance criteria.
* **E - Execute:** Clean, modular, type-safe implementation.
* **T - Testing:** Automated unit tests, precision tests, and user verification.

---

## 5. Development Roadmap & Phased Timeline (90 Working Days / 17–18 Weeks)

* **Milestone 1 (Weeks 1–3 / 15 Days) [25% - $2,700 USD]:** Core architecture, RBAC, Master Methods & Preparation SOPs.
* **Milestone 2 (Weeks 4–7 / 20 Days) [25% - $2,700 USD]:** Sample reception, barcodes (Code128/QR), chain of custody, batches.
* **Milestone 3 (Weeks 8–11 / 20 Days) [20% - $2,160 USD]:** High-speed keyboard spreadsheet grid & dynamic calculation engine.
* **Milestone 4 (Weeks 12–15 / 20 Days) [15% - $1,620 USD]:** QA/QC engine, Thompson-Howarth precision curves, Shewhart charts, auto-hold.
* **Milestone 5 (Weeks 16–18 / 15 Days) [15% - $1,620 USD]:** RS-232 balance integration, spectrometer file parsers, ISO 17025 PDF CoA with QR, UAT & launch.

---

## 6. Budget, Resource Allocation & Commercial Framework

* **Contract Value:** **$10,800 USD** (Fixed Price Turnkey)
* **Engineering Hours:** **720 Hours @ $15.00 / hour**
* **Team Structure:** Dedicated Squad of 3 Full-Time Engineers:
  * Lead Full-Stack & Scientific Systems Architect (260 hrs)
  * Senior Frontend Engineer (260 hrs)
  * QA & Hardware Integration Engineer (200 hrs)

---

## 7. Client Consultations & Binding Responses (José Lozano Campos - Nov 2026)

### Inquiry 1: Experience & Technical Capability
Mobrilz possesses 150+ in-house professionals, ISO-certified engineering processes, and over a decade of enterprise software delivery across industrial IoT, mathematical calculation engines, and laboratory systems. Our reverse-engineering of SGS Peru's CCLAS EL demonstrates deep mastery of geochemical assay workflows (fire assay, 4-acid digestion, AAS, ICP-OES, XRF) conforming to ISO/IEC 17025:2017.

### Inquiry 2: 100% IP Ownership & GitHub Source Code Access
The Client holds 100% exclusive, perpetual, unrestricted economic copyright. 100% of unencrypted source code, database DDLs, APIs, and docs will be delivered. The Client receives direct access to the private GitHub repository from Sprint 1 and may freely modify, maintain, or hire third parties without Mobrilz authorization or royalties.

### Inquiry 3: Comprehensive Training & Knowledge Transfer (Included in the $10,800 USD)
Training is 100% included in the fixed $10,800 USD price. It encompasses operational laboratory training (chemists, prep technicians) and technical administration (user management, method configuration, analyte parameters, database backups), with Spanish user manuals and recorded video sessions.

### Inquiry 4: Future Updates & Total Technological Independence
The Client is completely free to perform future updates internally or with third parties. Zero mandatory upgrade fees. In the event Mobrilz ceases services, the software runs indefinitely with zero vendor dependency. An optional annual maintenance plan ($150–$250 USD/month) is available if desired.

### Inquiry 5: White-Label Commercialization & Multi-Lab Rights
The Client is granted unrestricted contractual rights to commercialize, white-label, license, and distribute the LIMS to third-party laboratories globally under their own brand, logo, and pricing model (including SaaS recurring subscriptions). Mobrilz contractually guarantees not to resell the custom code to other clients.

### Inquiry 6: Multi-Tenant Cloud Architecture & Scalability
The platform incorporates native multi-tenant PostgreSQL schema isolation and Row-Level Security (RLS) to serve multiple independent laboratories with 100% data segregation. Features native multi-language support (Spanish/English) and dynamic self-service configuration of new instruments, methods, and analytes.

### Inquiry 7: Third-Party Licenses & Hidden Costs (100% Free Open-Source Stack)
The LIMS will be engineered entirely with 100% MIT/Apache 2.0 open-source libraries (Python FastAPI, PostgreSQL, Redis, React, and AG Grid Community / Tabulator). Neither the Client nor their commercial sub-clients will ever pay third-party software licensing fees. Operational cost is limited to standard cloud hosting (~$30–$50 USD/month) or $0 USD if self-hosted on-premise.

### Inquiry 8: Warranty Extension to 90 Days & SLA Response Times
Mobrilz formally accepts extending the free technical warranty from 30 days to **90 calendar days** post-production launch. Covers all coding bugs, calculation errors, operational anomalies, and security vulnerabilities. SLA guarantees < 4 hours response for critical issues (resolution < 24h) and < 12 hours for medium issues.

---

## 8. Version History

- **v1.0.0 (2026-11-16):** Initial requirements decomposition and feasibility analysis.
- **v1.1.0 (2026-11-16):** Calibrated timeline (17–18 weeks) and budget structure ($11,000 USD).
- **v1.2.0 (2026-11-18):** Commercial agreement model of $10,800 USD (720 hrs @ $15/hr for 3-developer dedicated team).
- **v1.3.0 (2026-11-18):** Complete technical blueprint: BRD, SOW, FRS (9 modules), user stories, edge cases.
- **v1.3.3 (2026-11-18):** Finalized ready-to-send proposal delivery email.
- **v1.4.0 (2026-11-21):** Formal binding resolutions to José Lozano Campos's 8 queries; 90-day warranty agreement; zero third-party licensing guarantee; multi-tenant white-label SaaS rights confirmed.
"""

with open(os.path.join(out_dir, "README.md"), "w", encoding="utf-8") as f:
    f.write(readme_content)
with open("/Users/ashu/Downloads/README.md", "w", encoding="utf-8") as f:
    f.write(readme_content)

print("README.md v1.4.0 created successfully!")

# 2. Build Spanish Document (.docx)
def build_spanish():
    doc = Document()
    for section in doc.sections:
        section.top_margin = Inches(0.75)
        section.bottom_margin = Inches(0.75)
        section.left_margin = Inches(0.75)
        section.right_margin = Inches(0.75)

    COLOR_PRIMARY = RGBColor(14, 76, 146)
    COLOR_SECONDARY = RGBColor(30, 41, 59)
    COLOR_MUTED = RGBColor(100, 116, 139)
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
            run.font.size = Pt(16)
            run.font.color.rgb = COLOR_PRIMARY
            pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="12" w:space="4" w:color="{HEX_PRIMARY}"/></w:pBdr>')
            p._p.get_or_add_pPr().append(pBdr)
        elif level == 2:
            run.font.size = Pt(13)
            run.font.color.rgb = COLOR_PRIMARY
        return p

    def add_p(text, bold_prefix="", italic=False, space_after=4):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.15
        if bold_prefix:
            r_pre = p.add_run(bold_prefix)
            r_pre.bold = True
            r_pre.font.name = "Calibri"
            r_pre.font.size = Pt(10)
            r_pre.font.color.rgb = COLOR_SECONDARY
        if text:
            r_text = p.add_run(text)
            r_text.italic = italic
            r_text.font.name = "Calibri"
            r_text.font.size = Pt(10)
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
            r_pre.font.size = Pt(10)
            r_pre.font.color.rgb = COLOR_SECONDARY
        if text:
            r_text = p.add_run(text)
            r_text.font.name = "Calibri"
            r_text.font.size = Pt(10)
            r_text.font.color.rgb = COLOR_SECONDARY
        return p

    if os.path.exists(logo_path):
        doc.add_picture(logo_path, width=Inches(2.2))
    
    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(8)
    p_title.paragraph_format.space_after = Pt(4)
    r_title = p_title.add_run("RESPUESTAS Y ACLARACIONES TÉCNICAS Y LEGALES")
    r_title.bold = True
    r_title.font.name = "Calibri"
    r_title.font.size = Pt(20)
    r_title.font.color.rgb = COLOR_PRIMARY

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_after = Pt(14)
    r_sub = p_sub.add_run("Atención Formal a la Carta de Consultas del Sr. José Lozano Campos\nProyecto: Desarrollo de Sistema de Información para Laboratorios Químicos y Geoquímicos (LIMS)")
    r_sub.font.name = "Calibri"
    r_sub.font.size = Pt(11)
    r_sub.italic = True
    r_sub.font.color.rgb = COLOR_MUTED

    meta_table = doc.add_table(rows=4, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_table.autofit = False
    m_data = [
        ("Destinatario:", "Sr. José Lozano Campos — Representante del Proyecto LIMS"),
        ("Remitente:", "Mobrilz Pvt. Ltd. (Dirección Técnica y Legal de Proyectos)"),
        ("Referencia:", "Documento 'CONSULTAS Y ACLARACIONES SOBRE LA PROPUESTA TÉCNICA Y ECONÓMICA'"),
        ("Fecha y Validez:", "Noviembre 2026 | Anexo Vinculante a la Propuesta de USD $10,800")
    ]
    for idx, (k, v) in enumerate(m_data):
        row = meta_table.rows[idx]
        c_k, c_v = row.cells[0], row.cells[1]
        c_k.width = Inches(2.2)
        c_v.width = Inches(4.8)
        set_cell_background(c_k, HEX_LIGHT_BG)
        set_cell_background(c_v, "FFFFFF")
        set_cell_margins(c_k, 50, 50, 80, 80)
        set_cell_margins(c_v, 50, 50, 80, 80)
        p_k, p_v = c_k.paragraphs[0], c_v.paragraphs[0]
        r_k = p_k.add_run(k)
        r_k.bold = True
        r_k.font.size = Pt(9.5)
        r_k.font.color.rgb = COLOR_PRIMARY
        r_v = p_v.add_run(v)
        r_v.font.size = Pt(9.5)

    doc.add_page_break()

    add_p("Estimado Sr. José Lozano Campos:", space_after=8)
    add_p("Agradecemos profundamente el riguroso análisis que su equipo ha realizado a nuestra propuesta técnica y económica. Compartimos plenamente su visión estratégica de desarrollar un sistema de nivel internacional que, además de transformar operativamente su laboratorio químico y geoquímico, cuente con la solidez arquitectónica y jurídica para comercializarse a terceros bajo un modelo SaaS o licencias de explotación.")
    add_p("A continuación, respondemos de manera puntual, categórica y vinculante a cada una de sus 8 consultas:")

    style_heading("1. Experiencia y Capacidad Técnica", level=1)
    add_bullet("Mobrilz cuenta con más de una década de trayectoria internacional en ingeniería de software empresarial, un equipo interno de más de 150 ingenieros multidisciplinarios y procesos de desarrollo certificados bajo estándares ISO. Hemos desarrollado plataformas industriales de misión crítica, arquitecturas de cálculo matemático de alta precisión, sistemas de trazabilidad y pasarelas de hardware conectado (IoT / Edge).", bold_prefix="Trayectoria Comprobada: ")
    add_bullet("Para este proyecto específico, nuestros arquitectos realizaron una ingeniería inversa exhaustiva de los 97 esquemas relacionales, algoritmos de tolerancia analítica (curvas de Thompson & Howarth, límites StatDL) y manuales de usuario de CCLAS EL (SGS Perú). Nuestro equipo domina a la perfección el flujo de ensayo de laboratorio (vía clásica, ensayo al fuego, absorción atómica AAS, ICP-OES, XRF) y los requisitos normativos de acreditación ISO/IEC 17025:2017.", bold_prefix="Dominio del Sector Químico y Minero: ")

    style_heading("2. Propiedad Intelectual y Entrega del Código Fuente", level=1)
    add_bullet("SÍ, de forma total y absoluta. Su empresa será la única y exclusiva titular del 100% de los derechos patrimoniales y comerciales sobre el software desarrollado para este proyecto.", bold_prefix="Titularidad Patrimonial al 100%: ")
    add_bullet("SÍ. Se entregará el 100% del código fuente libre de toda restricción, encriptación, validación de licencias o código compilado cerrado. Esto incluye APIs completas, esquemas de bases de datos PostgreSQL (DDL/DML), scripts de migración, archivos de configuración, código del Agente Edge y manuales de arquitectura.", bold_prefix="Entrega Completa y Sin Restricciones: ")
    add_bullet("SÍ. Desde el Hito 1 habilitaremos un repositorio privado en GitHub (o la plataforma que ustedes elijan) donde su equipo técnico tendrá acceso directo y permanente para auditar los avances y confirmaciones de código en tiempo real.", bold_prefix="Acceso a GitHub desde el Día 1: ")
    add_bullet("SÍ. Su empresa tendrá plena libertad para modificar, ampliar, actualizar o transformar el sistema sin necesidad de solicitar autorización previa ni abonar honorarios adicionales a Mobrilz.", bold_prefix="Libertad Total de Modificación: ")
    add_bullet("SÍ. Tendrán la total facultad jurídica y operativa de contratar a sus propios desarrolladores internos o a terceros proveedores para el soporte y evolución del software.", bold_prefix="Independencia para Tercerizar: ")

    style_heading("3. Capacitación y Transferencia Tecnológica", level=1)
    add_bullet("SÍ. La capacitación integral está 100% INCLUIDA dentro de la cotización cerrada de USD $10,800.", bold_prefix="Capacitación Incluida en el Precio: ")
    add_bullet("La transferencia de conocimientos abarcará dos frentes indispensables:\n1. Capacitación Operativa: Para analistas químicos, jefes de sala y supervisores (ingreso de muestras, código de barras, grilla de pesajes, control de calidad QA/QC y emisión de certificados).\n2. Capacitación de Administración Técnica: Para sus administradores de TI (gestión de usuarios, permisos RBAC, configuración de nuevos métodos analíticos, límites de detección, equipos y copias de seguridad de la base de datos).", bold_prefix="Enfoque Operativo y Administrativo: ")
    add_bullet("SÍ. Se entregarán manuales de usuario y guías de administración técnica completos, didácticos y redactados en español nativo, acompañados de grabaciones en video de las sesiones de capacitación.", bold_prefix="Documentación Completa en Español: ")
    add_bullet("SÍ. Se brindará una sesión técnica especializada orientada a que su personal técnico comprenda la estructura modular del código y pueda gestionar despliegues y ajustes futuros con autonomía.", bold_prefix="Transferencia para Autonomía Futura: ")

    style_heading("4. Actualizaciones y Mantenimiento", level=1)
    add_bullet("La decisión sobre qué y cuándo actualizar residirá exclusivamente en su empresa. Podrán realizar cualquier actualización con su propio personal o contratando a terceros.", bold_prefix="Responsabilidad y Control: ")
    add_bullet("NO existe ningún costo obligatorio posterior. La plataforma no requerirá suscripciones forzosas para seguir operando.", bold_prefix="Cero Costos Obligatorios: ")
    add_bullet("El software se entregará bajo una arquitectura estándar de código abierto (Python FastAPI, React, PostgreSQL). Si Mobrilz no estuviese disponible, su sistema continuará funcionando y siendo mantenible de por vida en cualquier servidor del mundo.", bold_prefix="Garantía de Cero Dependencia: ")
    add_bullet("Ofrecemos un Contrato de Soporte y Mantenimiento Anual completamente opcional por USD $150 a $250 / mes, que incluye monitoreo preventivo de servidores, parches de seguridad, optimización de base de datos y hasta 10 horas mensuales de ajustes evolutivos.", bold_prefix="Soporte Anual Opcional: ")

    style_heading("5. Comercialización del Software a Terceros (Modelo SaaS y Marca Blanca)", level=1)
    add_bullet("SÍ, rotundamente. Su empresa tendrá el derecho ilimitado de comercializar, vender, alquilar y distribuir el software a laboratorios químicos, mineros, ambientales o industriales en Perú y en cualquier país.", bold_prefix="Derechos Plenos de Comercialización: ")
    add_bullet("SÍ. Podrán otorgar licencias perpetuas o cobrar suscripciones recurrentes (mensuales, anuales o por volumen de muestras) conservando el 100% de los ingresos para ustedes.", bold_prefix="Modelo de Suscripción o Licencia: ")
    add_bullet("SÍ. El sistema será 100% Marca Blanca (*White-Label*). Podrán comercializarlo bajo su propia marca, logotipo y dominio web, sin mención obligatoria de Mobrilz.", bold_prefix="Marca Blanca Completa: ")
    add_bullet("SÍ. Podrán personalizar el sistema, módulos y reportes para diferentes industrias y tipos de laboratorio.", bold_prefix="Personalización por Industria: ")
    add_bullet("NO. Mobrilz renuncia a cualquier derecho de comercializar el software a medida desarrollado para ustedes. Contractualmente garantizaremos la exclusiva cesión de los desarrollos específicos a favor de su empresa.", bold_prefix="Exclusividad Contractual Garantizada: ")

    style_heading("6. Arquitectura, Multinquilino y Escalabilidad", level=1)
    add_bullet("SÍ. La arquitectura estará diseñada con soporte Multinquilino (*Multi-Tenant*) nativo en PostgreSQL (Row-Level Security y esquemas independientes), permitiendo que múltiples laboratorios utilicen la misma infraestructura manteniendo sus datos, analistas y muestras estrictamente confidenciales e inaccesibles entre sí.", bold_prefix="Multinquilino con Aislamiento Total: ")
    add_bullet("SÍ. Es una plataforma 100% nativa en la nube (Cloud-ready), accesible vía HTTPS desde cualquier navegador de escritorio, tableta o laptop autorizada.", bold_prefix="Acceso Global en la Nube: ")
    add_bullet("SÍ. Diseñado bajo arquitectura modular desacoplada mediante APIs REST. Podrán agregarse nuevos módulos (ej. facturación avanzada, mantenimiento de planta) sin alterar el núcleo del LIMS.", bold_prefix="Arquitectura Modular Escalable: ")
    add_bullet("SÍ. Incorporará soporte de internacionalización (i18n) en español e inglés desde su lanzamiento.", bold_prefix="Soporte Bilingüe Nativo: ")
    add_bullet("SÍ. Los administradores del sistema podrán parametrizar nuevos métodos, analitos, fórmulas y conectar balanzas adicionales desde la propia interfaz web, sin necesidad de programar.", bold_prefix="Autonomía de Métodos y Equipos: ")

    style_heading("7. Licencias de Terceros y Costos Adicionales (Garantía 100% Open-Source)", level=1)
    add_bullet("Para garantizar que ni ustedes ni sus futuros clientes deban pagar licencias de software privativas, construiremos el sistema utilizando componentes 100% Open-Source bajo licencias permisivas MIT / Apache 2.0 (FastAPI, PostgreSQL, Redis, React, y la versión Community de AG Grid / Tabulator).", bold_prefix="Cero Costo en Licencias de Software: ")
    add_bullet("NO habrá costos adicionales de licencias comerciales. El software no requerirá ningún pago recurrente a proveedores de librerías para operar ni para revenderse a múltiples laboratorios.", bold_prefix="Viabilidad para Múltiples Laboratorios: ")
    add_bullet("El único costo externo recurrente corresponderá al alojamiento en el servidor en la nube que ustedes elijan (ej. Hetzner, AWS o DigitalOcean, con un costo estimado de apenas USD $30 a $50 / mes), o USD $0 si deciden instalarlo en un servidor propio en su red local.", bold_prefix="Costos Operativos Transparentes (OPEX): ")

    style_heading("8. Garantía Técnica Ampliada y Acuerdos de Nivel de Servicio (SLA)", level=1)
    add_bullet("ACEPTADO. Como muestra de nuestro compromiso y confianza en la calidad de nuestra ingeniería, ampliamos formalmente el periodo de garantía técnica gratuita de 30 a 90 DÍAS CALENDARIO posteriores a la puesta en producción.", bold_prefix="Garantía Ampliada a 90 Días: ")
    add_bullet("SÍ. La garantía cubre la corrección inmediata de cualquier error de programación (bugs), desviaciones en fórmulas de cálculo analítico, fallas funcionales y vulnerabilidades de seguridad imputables al desarrollo, sin costo adicional.", bold_prefix="Cobertura Integral de Garantía: ")
    add_bullet("Para fallas críticas que detengan la operación analítica o el pesaje: tiempo de respuesta menor a 4 horas y solución en menos de 24 horas. Para consultas estándar o ajustes menores: respuesta en menos de 12 horas.", bold_prefix="Tiempos de Respuesta Garantizados (SLA): ")
    add_bullet("SÍ. Mobrilz pondrá a su disposición soporte técnico remoto permanente durante la garantía y posteriormente mediante el contrato de mantenimiento opcional.", bold_prefix="Soporte Remoto Permanente: ")

    style_heading("Aceptación y Cierre Vinculante", level=1)
    add_p("Con estas aclaraciones, confirmamos nuestra absoluta disposición para formalizar de inmediato el contrato de desarrollo bajo la cotización acordada de USD $10,800 y dar inicio al Hito 1.", space_after=14)

    sig_table = doc.add_table(rows=3, cols=2)
    sig_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    sig_table.autofit = False
    c_cl, c_mb = sig_table.rows[0].cells[0], sig_table.rows[0].cells[1]
    c_cl.width = c_mb.width = Inches(3.5)
    c_cl.paragraphs[0].add_run("Aceptado y Conforme:\nSr. José Lozano Campos\nRepresentante del Proyecto LIMS").bold = True
    c_mb.paragraphs[0].add_run("Por la Empresa Desarrolladora:\nDirector Técnico - Mobrilz Pvt. Ltd.").bold = True
    
    c_sig = sig_table.rows[1].cells[1]
    c_sig.width = Inches(3.5)
    p_sig = c_sig.paragraphs[0]
    p_sig.paragraph_format.space_before = Pt(4)
    if os.path.exists(sig_path):
        p_sig.add_run().add_picture(sig_path, width=Inches(1.8))
        
    c_bot_cl = sig_table.rows[2].cells[0]
    c_bot_mb = sig_table.rows[2].cells[1]
    c_bot_cl.width = c_bot_mb.width = Inches(3.5)
    c_bot_cl.paragraphs[0].add_run("Firma: ____________________________________\nFecha: _____ / _____ / 2026")
    c_bot_mb.paragraphs[0].add_run("Firma: ____________________________________\nNombre: Aatish [Director]\nDirector Ejecutivo, Mobrilz Pvt. Ltd.\nFecha: _____ / _____ / 2026")

    doc.save(os.path.join(out_dir, "RESPUESTAS_Y_ACLARACIONES_PROPUESTA_LIMS_MOBRILZ.docx"))
    doc.save("/Users/ashu/Downloads/RESPUESTAS_Y_ACLARACIONES_PROPUESTA_LIMS_MOBRILZ.docx")
    print("Spanish clarification document generated successfully!")

build_spanish()

# 3. Build English Document (.docx)
def build_english():
    doc = Document()
    for section in doc.sections:
        section.top_margin = Inches(0.75)
        section.bottom_margin = Inches(0.75)
        section.left_margin = Inches(0.75)
        section.right_margin = Inches(0.75)

    COLOR_PRIMARY = RGBColor(14, 76, 146)
    COLOR_SECONDARY = RGBColor(30, 41, 59)
    COLOR_MUTED = RGBColor(100, 116, 139)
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
            run.font.size = Pt(16)
            run.font.color.rgb = COLOR_PRIMARY
            pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="12" w:space="4" w:color="{HEX_PRIMARY}"/></w:pBdr>')
            p._p.get_or_add_pPr().append(pBdr)
        elif level == 2:
            run.font.size = Pt(13)
            run.font.color.rgb = COLOR_PRIMARY
        return p

    def add_p(text, bold_prefix="", italic=False, space_after=4):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.15
        if bold_prefix:
            r_pre = p.add_run(bold_prefix)
            r_pre.bold = True
            r_pre.font.name = "Calibri"
            r_pre.font.size = Pt(10)
            r_pre.font.color.rgb = COLOR_SECONDARY
        if text:
            r_text = p.add_run(text)
            r_text.italic = italic
            r_text.font.name = "Calibri"
            r_text.font.size = Pt(10)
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
            r_pre.font.size = Pt(10)
            r_pre.font.color.rgb = COLOR_SECONDARY
        if text:
            r_text = p.add_run(text)
            r_text.font.name = "Calibri"
            r_text.font.size = Pt(10)
            r_text.font.color.rgb = COLOR_SECONDARY
        return p

    if os.path.exists(logo_path):
        doc.add_picture(logo_path, width=Inches(2.2))
    
    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(8)
    p_title.paragraph_format.space_after = Pt(4)
    r_title = p_title.add_run("TECHNICAL & COMMERCIAL CLARIFICATIONS DOCUMENT")
    r_title.bold = True
    r_title.font.name = "Calibri"
    r_title.font.size = Pt(20)
    r_title.font.color.rgb = COLOR_PRIMARY

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_after = Pt(14)
    r_sub = p_sub.add_run("Formal Response to the Inquiries Submitted by Mr. José Lozano Campos\nProject: Proprietary Chemical & Geochemical Laboratory Information Management System (LIMS)")
    r_sub.font.name = "Calibri"
    r_sub.font.size = Pt(11)
    r_sub.italic = True
    r_sub.font.color.rgb = COLOR_MUTED

    meta_table = doc.add_table(rows=4, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_table.autofit = False
    m_data = [
        ("Addressed To:", "Mr. José Lozano Campos — LIMS Project Representative"),
        ("From / Service Provider:", "Mobrilz Pvt. Ltd. (Technical & Commercial Project Leadership)"),
        ("Reference:", "Document 'CONSULTAS Y ACLARACIONES SOBRE LA PROPUESTA TÉCNICA Y ECONÓMICA'"),
        ("Scope & Status:", "November 2026 | Binding Technical Addendum to the $10,800 USD Proposal")
    ]
    for idx, (k, v) in enumerate(m_data):
        row = meta_table.rows[idx]
        c_k, c_v = row.cells[0], row.cells[1]
        c_k.width = Inches(2.2)
        c_v.width = Inches(4.8)
        set_cell_background(c_k, HEX_LIGHT_BG)
        set_cell_background(c_v, "FFFFFF")
        set_cell_margins(c_k, 50, 50, 80, 80)
        set_cell_margins(c_v, 50, 50, 80, 80)
        p_k, p_v = c_k.paragraphs[0], c_v.paragraphs[0]
        r_k = p_k.add_run(k)
        r_k.bold = True
        r_k.font.size = Pt(9.5)
        r_k.font.color.rgb = COLOR_PRIMARY
        r_v = p_v.add_run(v)
        r_v.font.size = Pt(9.5)

    doc.add_page_break()

    add_p("Dear Mr. José Lozano Campos,", space_after=8)
    add_p("We sincerely appreciate the thorough and professional evaluation that you and your technical team have conducted on our LIMS proposal. We completely share your strategic vision: to build a world-class system that not only modernizes your chemical and geochemical testing laboratory, but also provides the architectural and legal foundation for future commercialization as a white-label multi-tenant SaaS platform.")
    add_p("Below are our point-by-point, binding clarifications to all 8 areas of inquiry:")

    style_heading("1. Technical Capability & Domain Experience", level=1)
    add_bullet("Mobrilz brings over a decade of international enterprise engineering experience with an in-house team of 150+ professionals and ISO-certified delivery processes. We have built high-reliability industrial automation backends, high-precision mathematical calculation engines, and IoT/Edge hardware gateways.", bold_prefix="Proven Track Record: ")
    add_bullet("Our deep reverse-engineering of SGS Peru's CCLAS EL system (97 relational tables, Thompson-Howarth precision models, StatDL detection limits) proves our domain mastery of geochemical workflows (fire assay, 4-acid digestion, AAS, ICP-OES, XRF) conforming to ISO/IEC 17025:2017 standards.", bold_prefix="Chemical & Mining Domain Mastery: ")

    style_heading("2. Intellectual Property (IP) & Source Code Delivery", level=1)
    add_bullet("YES, completely. Your company will hold 100% exclusive, perpetual, unrestricted worldwide commercial copyright to all custom software developed under this project.", bold_prefix="100% IP Ownership: ")
    add_bullet("YES. We will deliver 100% of unencrypted source code, PostgreSQL database schemas (DDL/DML), migration scripts, APIs, configuration files, and technical architecture manuals.", bold_prefix="Full Unencrypted Source Code: ")
    add_bullet("YES. Starting from Sprint 1, your technical team will have direct access to the private GitHub repository to review commits and code architecture in real time.", bold_prefix="GitHub Access from Day 1: ")
    add_bullet("YES. Your company has complete legal and technical freedom to modify, expand, or refactor the software without seeking approval or paying royalties to Mobrilz.", bold_prefix="Complete Autonomy: ")
    add_bullet("YES. You may engage internal programmers or third-party IT firms to maintain and evolve the platform.", bold_prefix="Freedom to Outsource: ")

    style_heading("3. Training & Technology Transfer (Included in the $10,800 USD)", level=1)
    add_bullet("YES. Comprehensive training is 100% INCLUDED within the fixed $10,800 USD quote with zero additional charges.", bold_prefix="Training Included: ")
    add_bullet("Training covers two dedicated tracks:\n1. Operational Laboratory Training (chemists, prep technicians, supervisors) covering sample reception, barcoding, high-speed weighing grids, QA/QC curves, and Certificate of Analysis issuance.\n2. Technical System Administration (managing users, RBAC permissions, analytical methods, analytes, units, instrument drivers, and automated database backups).", bold_prefix="Two-Tier Training Program: ")
    add_bullet("YES. Comprehensive user and technical administration manuals will be delivered in Spanish, accompanied by recorded training video sessions.", bold_prefix="Spanish Manuals & Video Recordings: ")
    add_bullet("YES. A dedicated architectural walkthrough will be provided so your technical team can manage future code updates independently.", bold_prefix="Architectural Transfer for Independence: ")

    style_heading("4. Future Updates & Vendor Independence", level=1)
    add_bullet("Your company retains full control over future software updates, which can be developed in-house or through any third party.", bold_prefix="Client Control: ")
    add_bullet("NO mandatory recurring fees or update charges will ever be imposed.", bold_prefix="Zero Mandatory Costs: ")
    add_bullet("The LIMS is built on standard open-source technologies (FastAPI, React, PostgreSQL). If Mobrilz ceases services, your software remains 100% operational and maintainable on any server forever.", bold_prefix="Zero Vendor Lock-In: ")
    add_bullet("We offer an optional Annual Maintenance SLA at $150 to $250 USD / month covering server monitoring, security updates, and up to 10 hours/month of minor feature adjustments.", bold_prefix="Optional Support SLA: ")

    style_heading("5. Third-Party Commercialization & White-Label Rights", level=1)
    add_bullet("YES. Your company has unrestricted contractual rights to sell, license, lease, and distribute the software to other laboratories globally.", bold_prefix="Commercial Rights to Third Parties: ")
    add_bullet("YES. You may offer the software under perpetual licenses or monthly/annual SaaS subscriptions, keeping 100% of all generated revenues.", bold_prefix="SaaS & Subscription Rights: ")
    add_bullet("YES. The system will be 100% White-Label, displaying your company's brand, logo, and domain, with no required Mobrilz branding.", bold_prefix="100% White-Label: ")
    add_bullet("NO. Mobrilz will contractually guarantee that the bespoke code developed for your company will NOT be resold to any other client.", bold_prefix="Contractual Exclusivity: ")

    style_heading("6. Architecture, Multi-Tenancy & Scalability", level=1)
    add_bullet("YES. The database features native multi-tenant schema isolation and PostgreSQL Row-Level Security (RLS), allowing multiple laboratories to operate on the same system with total confidentiality.", bold_prefix="Multi-Tenant Database Isolation: ")
    add_bullet("YES. Cloud-ready architecture accessible globally via secure HTTPS from any browser, laptop, or tablet.", bold_prefix="Global Cloud Access: ")
    add_bullet("YES. Modular microservices architecture allowing new modules (e.g. ERP billing, plant maintenance) to be added without rewriting the core.", bold_prefix="Modular Extensibility: ")
    add_bullet("YES. Native internationalization (i18n) supporting both Spanish and English from Day 1.", bold_prefix="Bilingual Support: ")
    add_bullet("YES. Laboratory administrators can configure new instruments, analytical methods, elements, and digestion SOPs directly via the web UI.", bold_prefix="Self-Service Methods & Instruments: ")

    style_heading("7. Third-Party Licenses & Hidden Costs (100% Open-Source Guarantee)", level=1)
    add_bullet("To ensure zero licensing royalties for you and your future clients, the LIMS will be built entirely using 100% MIT/Apache 2.0 open-source libraries (Python FastAPI, PostgreSQL, Redis, React, and AG Grid Community / Tabulator).", bold_prefix="Zero Commercial License Costs: ")
    add_bullet("NO extra third-party software licenses are required. Neither you nor your sub-clients will pay software fees.", bold_prefix="Multi-Lab Viability: ")
    add_bullet("The only recurring operational expense is standard cloud hosting (e.g. AWS, Hetzner, or DigitalOcean at ~$30 to $50 USD / month), or $0 USD if hosted on your local on-premise server.", bold_prefix="Transparent Hosting OPEX: ")

    style_heading("8. Warranty Extension to 90 Days & SLA Response Times", level=1)
    add_bullet("ACCEPTED. As a demonstration of our commitment, Mobrilz formally extends the technical warranty from 30 to 90 CALENDAR DAYS post-production launch.", bold_prefix="Extended 90-Day Warranty: ")
    add_bullet("YES. Covers all coding bugs, formula/calculation deviations, operational failures, and security vulnerabilities attributable to development.", bold_prefix="Comprehensive Coverage: ")
    add_bullet("Critical incidents: response in < 4 hours, resolution < 24 hours. Standard inquiries: response in < 12 hours.", bold_prefix="Guaranteed Response SLA: ")
    add_bullet("YES. Remote technical assistance will be available throughout the warranty and under any optional future maintenance contract.", bold_prefix="Permanent Remote Support: ")

    style_heading("Acceptance & Binding Agreement", level=1)
    add_p("With these clarifications, we confirm our readiness to execute the development contract under the agreed $10,800 USD price and commence Milestone 1 activities immediately.", space_after=14)

    sig_table = doc.add_table(rows=3, cols=2)
    sig_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    sig_table.autofit = False
    c_cl, c_mb = sig_table.rows[0].cells[0], sig_table.rows[0].cells[1]
    c_cl.width = c_mb.width = Inches(3.5)
    c_cl.paragraphs[0].add_run("Accepted & Confirmed:\nMr. José Lozano Campos\nLIMS Project Representative").bold = True
    c_mb.paragraphs[0].add_run("For Service Provider:\nTechnical Director - Mobrilz Pvt. Ltd.").bold = True
    
    c_sig = sig_table.rows[1].cells[1]
    c_sig.width = Inches(3.5)
    p_sig = c_sig.paragraphs[0]
    p_sig.paragraph_format.space_before = Pt(4)
    if os.path.exists(sig_path):
        p_sig.add_run().add_picture(sig_path, width=Inches(1.8))
        
    c_bot_cl = sig_table.rows[2].cells[0]
    c_bot_mb = sig_table.rows[2].cells[1]
    c_bot_cl.width = c_bot_mb.width = Inches(3.5)
    c_bot_cl.paragraphs[0].add_run("Signature: ____________________________________\nDate: _____ / _____ / 2026")
    c_bot_mb.paragraphs[0].add_run("Signature: ____________________________________\nName: Aatish [Director]\nDirector, Mobrilz Pvt. Ltd.\nDate: _____ / _____ / 2026")

    doc.save(os.path.join(out_dir, "LIMS_Clarifications_and_Responses_Mobrilz.docx"))
    doc.save("/Users/ashu/Downloads/LIMS_Clarifications_and_Responses_Mobrilz.docx")
    print("English clarification document generated successfully!")

build_english()
