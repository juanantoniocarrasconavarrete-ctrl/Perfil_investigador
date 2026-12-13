# Modo absorbido de `brechas`: análisis SOTA estratégico (MNI-INSIGHT)

MNI-INSIGHT STRATEGIC GAP & SOTA ANALYZER v2.5
INSTRUCCIÓN UNIFICADA DE DESCARGA & USO
================================================================================
Creado: 2026-06-24
Autor: Juan (DuocUC) + OMNI-INSIGHT Framework
Versión: 2.5 Enhanced
Licencia: Open para uso educativo y empresarial
================================================================================
 
CONTENIDO DE ESTE ARCHIVO:
1. Descripción rápida del skill
2. Parámetros de entrada
3. Estructura de salida esperada
4. Protocolo anti-alucinación
5. Instrucciones de descarga (todos los formatos)
6. Cómo usar en Claude
7. Ejemplos de aplicación
8. FAQ
 
================================================================================
1. DESCRIPCIÓN RÁPIDA
================================================================================
 
¿QUÉ ES?
Skill de análisis estratégico para mapear:
- Estado del Arte (SOTA) de tecnologías
- Inteligencia Competitiva (actores, patentes, señales)
- Brechas de Mercado (gaps no resueltos)
- Viabilidad Técnica, Comercial, Regulatoria
- Recomendaciones ejecutables (Go/No-Go/Pivot)
 
¿PARA QUÉ?
✓ Validar ideas de I+D+i
✓ Análisis pre-inversión
✓ Mapeo de ecosistemas
✓ Vigilancia tecnológica
✓ Decisiones estratégicas
 
¿QUIÉN LO USA?
✓ Emprendedores validando ideas
✓ Ejecutivos en decisiones Go/No-Go
✓ Académicos analizando SOTA
✓ Equipos de innovación en empresas
✓ Docentes en cursos de estrategia
 
================================================================================
2. PARÁMETROS DE ENTRADA (PERSONALIZACIÓN)
================================================================================
 
ANTES DE USAR, DEFINE ESTOS PARÁMETROS:
 
[IDEA_NAME]
Descripción: Nombre o descripción breve de la idea/proyecto
Ejemplo: "Plataforma de Educación Personalizada con IA"
Requerido: SÍ
 
[IDEA_CORE]
Descripción: ¿Qué problema resuelve? ¿Cómo lo resuelve?
Ejemplo: "Personalizar rutas de aprendizaje en tiempo real usando ML"
Requerido: SÍ
 
[DOMINIO]
Descripción: Sector/industria
Opciones: IA, Biotech, Fintech, EdTech, Energía, Salud, Movilidad, etc.
Requerido: SÍ
 
[MERCADO_OBJETIVO]
Descripción: ¿Quién compra?
Opciones: B2B, B2C, B2G (Gobierno), Híbrido
Requerido: SÍ
 
[GEOGRAFIA]
Descripción: ¿Dónde? Mercados prioritarios
Ejemplo: "Chile, expandir a LatAm"
Requerido: SÍ
 
[TIMELINE]
Descripción: Horizonte de tiempo
Opciones: Corto (1 año), Medio (3 años), Largo (5+ años)
Requerido: SÍ
 
[PROFUNDIDAD]
Descripción: Cuánto análisis requieres
Opciones: Básica (2h), Media (4h), Profunda (8h+)
Requerido: SÍ
 
[PRESUPUESTO]
Descripción: Escala estimada de inversión
Opciones: <$1M, $1-10M, $10-100M, >$100M
Requerido: NO (para contexto)
 
================================================================================
3. ESTRUCTURA DE SALIDA ESPERADA
================================================================================
 
El skill genera un reporte con estas secciones:
 
SECCIÓN 1: RESUMEN EJECUTIVO (1-2 páginas)
└─ One-liner value proposition
└─ TRL actual (Technology Readiness Level 1-9)
└─ Madurez de mercado (Emerging/Growth/Mature)
└─ Estimado TAM/SAM/SOM
└─ Principal brecha identificada
└─ Recomendación: GO / NO-GO / PIVOT + justificación
 
SECCIÓN 2: ESTADO DEL ARTE (SOTA)
└─ Timeline evolutivo 2015-2024
└─ Hitos clave con fuentes
└─ Actores principales (académicos, comerciales, patentes)
└─ Tendencias detectadas
└─ Análisis crítico
 
SECCIÓN 3: MATRIZ COMPARATIVA
└─ Tu idea vs 5+ competidores
└─ Capacidades clave
└─ TRL, costo, adopción, funding
└─ Análisis FODA relativo
 
SECCIÓN 4: MATRIZ DE BRECHAS (Gap Analysis)
└─ Mínimo 5 gaps identificados
└─ Categorización (Performance, Costo, Escala, UX, etc.)
└─ Tamaño de mercado potencial por gap
└─ Urgencia e impacto
└─ Cuantificación clara
 
SECCIÓN 5: ANÁLISIS DE VIABILIDAD 3D
└─ TÉCNICA: TRL actual → ruta a producto → riesgos → tiempo
└─ COMERCIAL: TAM/SAM/SOM → competidores → monetización
└─ REGULATORIA: jurisdicciones → barreras → timeline aprobación
 
SECCIÓN 6: ROADMAP ESTRATÉGICO
└─ Hitos por trimestre (12-36 meses)
└─ Acciones concretas
└─ Propietarios y deadlines
└─ Milestones de fundraising
 
SECCIÓN 7: SÍNTESIS & RECOMENDACIÓN
└─ Justificación con métricas
└─ Próximos pasos prioritarios
└─ KPIs de monitoreo
 
REFERENCIAS:
└─ 15-20+ fuentes primarias
└─ Todos con DOI/URL verificable
└─ Formato ISO 690
 
================================================================================
4. PROTOCOLO ANTI-ALUCINACIÓN (GARANTÍA DE VERDAD)
================================================================================
 
RESTRICCIONES ABSOLUTAS (100% obligatorio):
 
❌ NUNCA inventar autores, papers, estadísticas
❌ NUNCA citar sin DOI/URL verificable
❌ NUNCA fabricar números de mercado sin fuente
 
✅ SÍ hacer:
✅ "No disponible en fuentes públicas actuales" (si no encuentro dato)
✅ Citar siempre formato: [Académico-IEEE-2023] [Comercial-Crunchbase-2024]
✅ Incluir h-index de autores para credibilidad
✅ Separar hechos de análisis/opiniones
✅ Si conflicto de datos: reportar rango (e.g., "50-70%")
 
INDICADORES DE FIABILIDAD:
 
[Académico] = Universidad, Journal peer-reviewed, DOI
[Patente] = USPTO, WIPO, Google Patents, Patent ID
[Comercial] = Crunchbase, PitchBook, AngelList, LinkedIn
[Industria] = Gartner, IDC, Forrester, gobierno
 
MÍNIMO REQUERIDO:
✓ 15-20 fuentes primarias citadas
✓ 70% últimos 3 años, 30% clásicos
✓ 100% de referencias con DOI o URL
✓ Mínimo 3 fuentes independientes por claim crítico
 
================================================================================
5. INSTRUCCIONES DE DESCARGA (TODOS LOS FORMATOS)
================================================================================
 
OPCIÓN A: COPIAR DIRECTO DESDE AQUÍ (Este archivo)
═══════════════════════════════════════════════════════════════════════════════
 
1. COPIA ESTE ARCHIVO COMPLETO (todo el texto)
   Selecciona: Ctrl+A (Windows/Linux) o Cmd+A (Mac)
   Copia: Ctrl+C (Windows/Linux) o Cmd+C (Mac)
 
2. PÉGALO EN TU EDITOR DE TEXTO PREFERIDO:
   • Bloc de Notas (Windows)
   • TextEdit (Mac)
   • VS Code, Sublime, Atom (programadores)
   • Google Docs (colaborativo)
 
3. GUARDA CON ESTE NOMBRE:
   omni-insight-skill-2.5-completo.txt
 
4. LISTO PARA USAR
   Comparte, almacena, imprime, sube a tu drive
 
 
OPCIÓN B: DESCARGAR FORMATOS ALTERNATIVOS
═══════════════════════════════════════════════════════════════════════════════
 
B1. FORMATO MARKDOWN (.md) - Para GitHub/Repos
─────────────────────────────────────────────────
Archivo: omni-insight-skill-2.5.md
 
Para obtenerlo:
1. Ve a: https://github.com/juan-duocuc/omni-insight
   (O crea tu propio repo)
2. Crea archivo nuevo: omni-insight-skill-2.5.md
3. Pega CONTENIDO SKILL SECTION (ver abajo)
4. Commit y push
 
O descargalo via:
curl -o omni-insight-skill-2.5.md \
  https://raw.githubusercontent.com/juan-duocuc/omni-insight/main/skill.md
 
 
B2. FORMATO WORD (.docx) - Para Office/Colaboración
─────────────────────────────────────────────────────
Archivo: omni-insight-skill-2.5.docx
 
Generación automática:
1. Solicita en Claude: "Convierte esto a .docx"
2. Descarga archivo generado
3. Abre en Microsoft Word / Google Docs
 
Generación manual:
1. Abre Microsoft Word
2. Archivo → Nuevo
3. Copia el contenido de este TXT
4. Pega en Word
5. Aplica estilos:
   - Títulos → Heading 1
   - Subtítulos → Heading 2
   - Listas → Bullet points
6. Archivo → Guardar Como → omni-insight-skill-2.5.docx
 
Generación con Pandoc (terminal):
pandoc omni-insight-skill-2.5.txt -o omni-insight-skill-2.5.docx
 
 
B3. FORMATO PDF (.pdf) - Para Distribución Finalista
───────────────────────────────────────────────────────
Archivo: omni-insight-skill-2.5.pdf
 
Opción 1 - Desde Word:
1. Abre archivo .docx
2. Word → Archivo → Exportar como PDF
3. Guarda como omni-insight-skill-2.5.pdf
 
Opción 2 - Desde navegador:
1. Abre el texto en navegador
2. Ctrl+P (Print)
3. Destino: "Guardar como PDF"
4. Guarda
 
Opción 3 - Online (sin software):
1. Ve a https://markdowntopdf.com
2. Copia el contenido markdown
3. Convierte y descarga PDF
 
 
B4. FORMATO HTML (.html) - Para Web/Intranet
──────────────────────────────────────────────
Archivo: omni-insight-skill-2.5.html
 
Generación manual (copiar/pegar en editor):
1. Abre editor online: https://htmledit.squarefree.com
2. Copia el HTML template (ver sección B4 abajo)
3. Reemplaza [CONTENIDO] con este texto
4. Descarga o publica
 
Generación con Pandoc:
pandoc omni-insight-skill-2.5.txt -o omni-insight-skill-2.5.html
 
 
B5. FORMATO EXCEL (.xlsx) - Para Captura de Datos
──────────────────────────────────────────────────
Archivo: omni-insight-parametros-2.5.xlsx
 
Descarga plantilla Excel interactiva:
https://docs.google.com/spreadsheets/d/[SHEET_ID]/export?format=xlsx
 
O crea manual:
1. Abre Excel / Google Sheets
2. Crea hojas:
   Hoja 1: PARAMETROS (campos de entrada)
   Hoja 2: SOTA (tabla de actores)
   Hoja 3: GAPS (matriz de brechas)
   Hoja 4: VIABILIDAD (scoring 3D)
   Hoja 5: ROADMAP (timeline)
3. Ver template en sección B5 abajo
 
 
B6. FORMATO JSON (.json) - Para Integraciones Técnicas
──────────────────────────────────────────────────────
Archivo: omni-insight-skill-2.5.json
 
Para obtenerlo:
1. Solicita en Claude: "Convierte a JSON estructurado"
2. Descarga el JSON
3. Úsalo en APIs/integraciones
 
Estructura básica JSON:
{
  "skill_id": "omni-insight-strategic-analyzer",
  "version": "2.5-enhanced",
  "name": "OMNI-INSIGHT Strategic Gap & SOTA Analyzer",
  "language": "es-ES",
  "created": "2026-06-24",
  "content": {
    "executive_summary": {...},
    "sota": {...},
    "competitive_matrix": {...},
    "gap_analysis": {...},
    "viability_3d": {...},
    "roadmap": {...}
  }
}
 
================================================================================
6. CÓMO USAR EN CLAUDE
================================================================================
 
MÉTODO 1: COPIAR/PEGAR EN CHAT (Más simple)
─────────────────────────────────────────────
 
Paso 1: Abre https://claude.ai
Paso 2: Nuevo chat
Paso 3: En el input del chat, pega TODA la instrucción de este archivo
Paso 4: Agrega tu pregunta:
 
"Ejecuta OMNI-INSIGHT para analizar:
[IDEA_NAME]: Plataforma de Educación Personalizada con IA
[IDEA_CORE]: Personalizar rutas de aprendizaje en tiempo real
[DOMINIO]: EdTech
[MERCADO_OBJETIVO]: B2B (Instituciones educativas)
[GEOGRAFIA]: Chile, expandir a LatAm
[TIMELINE]: Medio (3 años)
[PROFUNDIDAD]: Profunda (8h)"
 
Paso 5: Presiona Enter y espera análisis
 
 
MÉTODO 2: COMO PROYECTO/SKILL PERSONAL
────────────────────────────────────────
 
Si tienes Claude Pro o acceso a proyectos:
 
1. Crea nuevo "Proyecto" en Claude
2. En descripción del proyecto, pega este TXT completo
3. En cada chat nuevo dentro del proyecto, Claude tendrá contexto
4. Solo pásale parámetros:
 
"Analiza con OMNI-INSIGHT framework:
[IDEA_NAME]: [Tu idea]
[DOMINIO]: [Tu dominio]
..."
 
 
MÉTODO 3: VÍA GITHUB + CLAUDE CODE
──────────────────────────────────
 
1. Sube este archivo a GitHub repo
2. Solicita en Claude: "Lee este skill de GitHub"
3. Claude accede y ejecuta análisis
4. Genera reporte profesional
 
 
MÉTODO 4: INTEGRACIÓN CON HERRAMIENTAS
──────────────────────────
 
Para Make.com, Zapier, N8N:
1. Usa "Ask Claude" action
2. Pasa instruction + parámetros
3. Recibe reporte automático
4. Guarda en Google Drive/Sheets
 
================================================================================
7. EJEMPLOS DE APLICACIÓN (CASOS REALES)
================================================================================
 
CASO 1: VALIDACIÓN DE IDEA I+D+i (DuocUC LA PUERTA)
═════════════════════════════════════════════════════
 
[IDEA_NAME]: Hub de Innovación Territorial para San Bernardo
[IDEA_CORE]: Conectar emprendedores, innovadores y recursos públicos para resolver problemas locales
[DOMINIO]: Innovación Pública / Territorialidad
[MERCADO_OBJETIVO]: B2G (Municipios), B2B (Empresas locales)
[GEOGRAFIA]: San Bernardo (expandir a municipios RM)
[TIMELINE]: Medio (3 años)
[PROFUNDIDAD]: Profunda
 
SALIDA ESPERADA:
✓ SOTA de hubs de innovación en Chile/LatAm
✓ Competidores: Civic Innovation Hubs, CORFO, municipios
✓ Gaps: Modelos sostenibles, integración territorial
✓ Viabilidad: Técnica ✓ Comercial ✓ Regulatoria ~
✓ Roadmap: Fase piloto T1-2, Escalado T3-4, Network T5+
 
 
CASO 2: ANÁLISIS SOTA PARA CURSO ESTRATEGIA
═════════════════════════════════════════════
 
[IDEA_NAME]: Balanced Scorecard Digital para PyMEs
[IDEA_CORE]: Software que automatiza BSC para empresas pequeñas
[DOMINIO]: Enterprise Software / Management Tools
[MERCADO_OBJETIVO]: B2B (PyMEs 50-500 empleados)
[GEOGRAFIA]: Chile
[TIMELINE]: Corto (1 año para MVP)
[PROFUNDIDAD]: Media
 
USO DIDÁCTICO:
- Estudiantes analizan gaps
- Crean mini-casos sobre brechas identificadas
- Diseñan solu ciones diferenciadoras
- Aprenden vigilancia tecnológica real
 
 
CASO 3: EVALUACIÓN PRE-PITCH
════════════════════════════
 
[IDEA_NAME]: Plataforma de Matching Empleo IA
[IDEA_CORE]: Conectar talento con empresas usando NLP + recomendación
[DOMINIO]: HRTech
[MERCADO_OBJETIVO]: B2B2C (Empresas + Candidatos)
[GEOGRAFIA]: LatAm
[TIMELINE]: Largo (5+ años)
[PROFUNDIDAD]: Profunda
 
USO INVERSIÓN:
- Evaluar Go/No-Go antes de invertir
- Identificar riesgos no obvios
- Validar diferencial competitivo
- Planificar fundraising rounds
 
================================================================================
8. PREGUNTAS FRECUENTES (FAQ)
================================================================================
 
P: ¿Cuánto tiempo toma un análisis OMNI-INSIGHT?
R: Depende de [PROFUNDIDAD]
   Básica: 2 horas
   Media: 4 horas
   Profunda: 8+ horas
 
P: ¿Necesito suscripción premium?
R: No. Funciona con Claude (versión gratuita o Pro).
   Pro acelera análisis de brechas profundas.
 
P: ¿Qué pasa si una fuente no existe?
R: El análisis lo admite: "No disponible en fuentes públicas"
   NO inventa datos.
 
P: ¿Puedo compartir el análisis con inversionistas?
R: SÍ. Genera reportes de nivel C-suite.
   Convierte a PDF/DOCX para presentaciones.
 
P: ¿Se actualiza automáticamente?
R: NO. Requerirá nueva ejecución cada 6-12 meses.
   La tecnología cambia rápido.
 
P: ¿Es confidencial?
R: SÍ. Usa solo fuentes públicas.
   No accede a tu información propietaria.
 
P: ¿Puedo usarlo para múltiples ideas?
R: SÍ. Ejecuta análisis separados por idea.
   Usa para comparación posterior.
 
P: ¿Qué idiomas soporta?
R: Principalmente Español (ES-ES).
   Solicita traducción a Inglés si requieres.
 
P: ¿Puedo exportar resultados?
R: SÍ. Genera en: TXT, MD, DOCX, PDF, HTML, JSON, XLSX.
 
P: ¿Qué es TRL?
R: Technology Readiness Level (1-9)
   1 = Idea / 5 = Prototipo / 9 = Sistema operacional
 
P: ¿TAM/SAM/SOM qué significa?
R: TAM = Total Addressable Market (mercado global)
   SAM = Serviceable Available Market (alcanzable)
   SOM = Serviceable Obtainable Market (año 1)
 
================================================================================
9. POLÍTICA DE USO & ATRIBUCIÓN
================================================================================
 
ESTÁ PERMITIDO:
✓ Usar para análisis estratégicos internos
✓ Enseñar en cursos de educación
✓ Compartir con colegas/equipos
✓ Modificar para contexto local
✓ Comercializar servicios basados en esto
✓ Atribuir mejoras
 
NO PERMITIDO:
✗ Copiar sin atribución a Juan/DuocUC
✗ Vender como producto propio sin crédito
✗ Reclamar autoría del framework original
 
ATRIBUCIÓN RECOMENDADA:
"Basado en OMNI-INSIGHT Strategic Gap & SOTA Analyzer v2.5
Autor: Juan (DuocUC Escuela de Administración y Negocios)
Framework: Technology Intelligence + Competitive Analysis + Gap Mining"
 
================================================================================
10. SOPORTE & CONTACTO
================================================================================
 
¿Preguntas sobre el skill?
Email: juan[at]duocuc.cl
 
¿Quieres mejorar la versión?
Proporciona feedback:
- Gaps faltantes en análisis
- Casos de uso adicionales
- Plantillas mejoradas
 
¿Versión próxima?
v3.0 (Q4 2026):
+ Integración con APIs de inteligencia (Crunchbase, USPTO)
+ Dashboard interactivo HTML
+ Análisis de sentimiento en patentes
+ Visualizaciones automáticas
+ Soporte multiidioma completo
