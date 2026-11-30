with open("README.md", "r", encoding="utf-8") as f:
    text = f.read()

# Update version header
text = text.replace("> **Version:** 1.3.0", "> **Version:** 1.3.3")
text = text.replace(
    "> **Status:** Complete Technical Architecture: BRD, SOW, FRS, User Stories & Flows, Assumptions, Dependencies & Edge Cases",
    "> **Status:** Final Client Proposal Dispatch (Propuesta_Tecnica_y_Economica_LIMS_Mobrilz.docx Attached)"
)

old_sec7 = """## 7. Client Communication & Ready-to-Send Email

### 7.1 Strategy
- Written in native professional Spanish matching the client's original tone.
- Directly addresses the CCLAS EL files from SGS Peru and the missing keys issue.
- Reassures the client that starting from scratch is the standard, superior industry path.
- Outlines the 6 key capabilities of their new proprietary system.
- Does **not** pitch a meeting. Rather, provides the comprehensive proposal document `PROPUESTA_TECNICA_Y_ECONOMICA_LIMS.md` with transparent breakdown."""

new_sec7 = """## 7. Client Communication & Ready-to-Send Email

### 7.1 Proposal Dispatch Email (Spanish - Ready to Send with Attached Word Document)

**Asunto:** Propuesta Formal: Desarrollo de Sistema LIMS Propietario para Laboratorio Químico y Geoquímico – Mobrilz Pvt. Ltd.  
**Archivo Adjunto:** `Propuesta_Tecnica_y_Economica_LIMS_Mobrilz.docx`

Estimado [Nombre del Cliente],

Es un gusto saludarle cordialmente. 

En seguimiento a su requerimiento y tomando como referencia técnica el modelo operacional del sistema CCLAS EL de SGS Perú que nos facilitó, le hacemos llegar adjunta la **Propuesta Técnica y Económica formal y definitiva** para el desarrollo desde cero de su nuevo Sistema LIMS propio.

Para garantizar la máxima rigurosidad analítica y la integración directa con los equipos de su laboratorio, hemos asignado un **escuadrón especializado de 3 desarrolladores de tiempo completo** (Arquitectura Full-Stack, Frontend de Alta Velocidad por Teclado e Integración de Balanzas Seriales RS-232 y Espectrómetros).

### Resumen de los Términos de la Propuesta Adjunta:
* **Inversión Total Llave en Mano:** **USD $10,800** (cerrado y transparente, desglosado en **720 horas de ingeniería dedicada a una tarifa preferencial de $15.00 USD / hora**).
* **Plazo de Ejecución:** **90 Días Hábiles (17 a 18 Semanas)**, distribuido en 5 hitos con entregables funcionales verificables.
* **Propiedad Intelectual Total (100% IP Transfer):** Todo el código fuente, base de datos y arquitectura serán de propiedad exclusiva de su empresa al término del proyecto, sin costos de licencias recurrentes ni restricciones por usuario.
* **Cumplimiento Normativo:** Diseñado bajo los requisitos de acreditación **ISO/IEC 17025:2017** y pistas de auditoría inmutables **21 CFR Parte 11**.

### Calendario de Pagos por Hitos Verificables:
1. **Hito 1 (Semanas 1–3 / 15 Días) [25% - $2,700 USD]:** Inicio, arquitectura base y Catálogo Maestro de Métodos Analíticos y Preparación (SOPs).
2. **Hito 2 (Semanas 4–7 / 20 Días) [25% - $2,700 USD]:** Recepción de muestras, trazabilidad con códigos de barras (Code128/QR), cadena de custodia y lotes.
3. **Hito 3 (Semanas 8–11 / 20 Días) [20% - $2,160 USD]:** Grilla web de alta velocidad para captura por teclado numérico y motor dinámico de fórmulas de concentración y humedad.
4. **Hito 4 (Semanas 12–15 / 20 Días) [15% - $1,620 USD]:** Motor automatizado de Control de Calidad (QA/QC), curvas de tolerancia Thompson-Howarth y gráficos Shewhart.
5. **Hito 5 (Semanas 16–18 / 15 Días) [15% - $1,620 USD]:** Captura serial de balanzas analíticas RS-232, lectores de espectrómetros, emisión de Certificados CoA con QR, UAT y puesta en marcha.

Le invitamos a revisar el documento adjunto (`Propuesta_Tecnica_y_Economica_LIMS_Mobrilz.docx`), el cual incluye la descripción detallada de requerimientos (BRD, SOW, FRS), casos de uso, matriz de riesgos y términos contractuales.

Para dar inicio formal a las actividades del **Hito 1**, solo requerimos que nos devuelva una copia de la propuesta con su firma de aceptación o nos manifieste su conformidad respondiendo a este correo.

Quedamos a su entera disposición ante cualquier consulta.

Atentamente,

**Joshua [Apellido]**  
Director Técnico de Proyecto  
**Mobrilz Pvt. Ltd.**  
[Teléfono / Contacto]

---

### 7.2 English Translation (For Internal Review)

**Subject:** Formal Proposal: Proprietary Chemical & Geochemical LIMS Development – Mobrilz Pvt. Ltd.  
**Attachment:** `Propuesta_Tecnica_y_Economica_LIMS_Mobrilz.docx`

Dear [Client Name],

Warm greetings.

Following up on your request and using the operational model of the SGS Peru CCLAS EL system as our technical benchmark, please find attached the **formal and definitive Technical and Commercial Proposal** for the from-scratch development of your proprietary LIMS system.

To guarantee high analytical rigor and seamless physical instrument integration, we have allocated a **dedicated squad of 3 full-time developers** (Full-Stack Architecture, High-Speed Keyboard Frontend, and Serial RS-232 Balance & Spectrometer Integration).

### Summary of Key Proposal Terms:
* **Total Turnkey Investment:** **USD $10,800** (transparent fixed price based on **720 dedicated engineering hours at a preferential rate of $15.00 USD / hour**).
* **Execution Timeline:** **90 Working Days (17 to 18 Weeks)**, divided across 5 structured milestone deliverables.
* **100% Intellectual Property Transfer:** All unencrypted source code, database schemas, and architectural assets belong exclusively to your company upon project completion, with zero recurring per-seat license fees.
* **Accreditation Readiness:** Built in strict alignment with **ISO/IEC 17025:2017** and **21 CFR Part 11** immutable audit logs.

### Milestone Disbursement Schedule:
1. **Milestone 1 (Weeks 1–3 / 15 Days) [25% - $2,700 USD]:** Project kickoff, core architecture, and Master Catalog of Methods & Preparation SOPs.
2. **Milestone 2 (Weeks 4–7 / 20 Days) [25% - $2,700 USD]:** Sample reception, barcode engine (Code128/QR), chain of custody, and batch creation.
3. **Milestone 3 (Weeks 8–11 / 20 Days) [20% - $2,160 USD]:** High-speed keyboard spreadsheet data entry grid and dynamic calculation engine.
4. **Milestone 4 (Weeks 12–15 / 20 Days) [15% - $1,620 USD]:** Automated QA/QC engine, Thompson-Howarth precision curves, and Shewhart control charts.
5. **Milestone 5 (Weeks 16–18 / 15 Days) [15% - $1,620 USD]:** RS-232 balance integration, spectrometer file parsers, ISO 17025 PDF CoA with QR, UAT, and production deployment.

We invite you to review the attached document (`Propuesta_Tecnica_y_Economica_LIMS_Mobrilz.docx`), which details the full BRD, SOW, FRS, user scenarios, risk matrix, and contractual terms.

To formally initiate Milestone 1 activities, please return a signed copy of the proposal or reply with your written confirmation to this email.

We remain at your complete disposal for any questions.

Best regards,

**Joshua [Last Name]**  
Technical Project Director  
**Mobrilz Pvt. Ltd.**"""

text = text.replace(old_sec7, new_sec7)

text = text.replace(
    "- **v1.3.0 (2026-11-18):** Complete technical blueprint: added comprehensive BRD, SOW, FRS (9 modules), User Flows & Stories (first-person + flowcharts), Explicit Assumptions, Developer Dependencies Table, and 7 detailed Laboratory Edge Cases.",
    "- **v1.3.0 (2026-11-18):** Complete technical blueprint: added comprehensive BRD, SOW, FRS (9 modules), User Flows & Stories (first-person + flowcharts), Explicit Assumptions, Developer Dependencies Table, and 7 detailed Laboratory Edge Cases.\n- **v1.3.3 (2026-11-18):** Finalized ready-to-send proposal delivery email in Spanish and English accompanying the attached `Propuesta_Tecnica_y_Economica_LIMS_Mobrilz.docx`."
)

with open("README.md", "w", encoding="utf-8") as f:
    f.write(text)

print("README.md updated to v1.3.3 successfully!")
