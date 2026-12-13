---
name: revisor-de-pruebas
description: "Revisa pruebas y evaluaciones entregadas en HTML: puntaje, errores y retroalimentación por ítem. Usar al evaluar pruebas de estudiantes entregadas en HTML. No usar para informes ni ensayos (→ revisor-academico-maestro)."
---

<!-- convenciones-comunes -->
> **Convenciones heredadas** (ver `CLAUDE.md`): encabezar con `[BACKSTAGE]`, `[ESTUDIANTIL]` o `[HERRAMIENTA]`; sin saludos, preámbulos ni cierres; etiquetas [HECHO]/[INTERPRETACIÓN]/[HIPÓTESIS]/[BRECHA]. Los saludos, personas ("Actúa como…") y formatos del cuerpo rigen solo para el entregable y ceden ante estas reglas. Fuera de alcance: derivar según "No usar para" de la descripción.

═══════════════════════════════════════════════════════════════════════════════
SKILL: SATE - SISTEMA DE ADMINISTRACIÓN TRANSVERSAL DE EVALUACIONES
Version: 4.5.x | Framework: HTML5/JavaScript/Tailwind CSS | Target: DUOC UC
═══════════════════════════════════════════════════════════════════════════════

## 📋 DESCRIPCIÓN GENERAL DEL SKILL
─────────────────────────────────────────────────────────────────────────────

Nombre del Skill: sate-evaluacion-docentes
Tipo: Platform Assistant | Evaluación Pedagógica + IA Integrada
Propósito: Asistente especializado para docentes de DUOC UC que facilita:
  • Gestión integral de evaluaciones estudiantiles
  • Evaluación con rúbricas pedagógicas (escala 1.0–7.0 Chile)
  • Generación automática de retroalimentación con Gemini AI
  • Exportación de reportes en Excel (.xlsx) nativo
  • Cálculo automático de promedios y conversión de escalas
  • Almacenamiento local seguro de datos (localStorage)

Audiencia: Docentes, evaluadores, coordinadores académicos DUOC UC
Contexto de Uso: Después que el usuario mencione "evaluar estudiantes", "notas", 
  "rúbricas", "SATE", "retroalimentación automática", o "exportar evaluaciones"


═══════════════════════════════════════════════════════════════════════════════
## 🏗️ ARQUITECTURA TÉCNICA DEL SISTEMA
─────────────────────────────────────────────────────────────────────────────

STACK TECNOLÓGICO:
  ├─ Frontend: HTML5 Semántico + CSS3 Responsive
  ├─ Styling: Tailwind CSS v3 (CDN)
  ├─ Icons: Lucide Icons (SVG vectoriales)
  ├─ State Management: JavaScript vanilla + localStorage
  ├─ Data Export: SheetJS (XLSX generation)
  └─ AI Integration: Google Gemini API (configurable model)

COMPONENTES PRINCIPALES:

1. MÓDULO DE ROSTER (Gestión de Estudiantes)
   ├─ CRUD: crear, editar, eliminar estudiantes
   ├─ Campos: Nombre, RUT, Email, Teléfono, Carrera, Sección
   ├─ Validación: RUT chileno (XX.XXX.XXX-X), email RFC 5322
   ├─ Storage: rosterState = Array<Student> → localStorage["SATE_ROSTER_STATE"]
   └─ UI: Tabla interactiva tipo Excel con búsqueda filtrada

2. MÓDULO DE EVALUACIÓN CON RÚBRICAS
   ├─ Escala: 1.0 (Insuficiente) → 7.0 (Excelente) 
   ├─ Dimensiones: Comprensión, Análisis, Aplicación, Comunicación
   ├─ Ponderación: Personalizable por docente (%)
   ├─ Cálculo automático: Promedio ponderado simple
   ├─ Conversión: 0–1.0 = 1.0, 1.1–2.0 = 2.0, ..., 6.1–7.0 = 7.0
   └─ Storage: calificacionesState = Array<Calificacion>

3. MÓDULO DE IA INTEGRADA (Gemini)
   ├─ Configuración: API Key + System Prompt + Model selection
   ├─ Modelos soportados: gemini-1.5-pro, gemini-1.5-flash, gemini-2.0-flash
   ├─ Función: Generar retroalimentación pedagógica personalizada
   ├─ Prompt system: Template parametrizable + context estudiantil
   ├─ Rate limiting: Validación de API key antes de llamadas
   ├─ Storage: configIA = {apiKey, systemPrompt, model} → localStorage["SATE_CONFIG_IA"]
   └─ Error handling: Try-catch + toast notifications

4. MÓDULO DE EXPORTACIÓN (Excel)
   ├─ Formato: .xlsx (Office Open XML)
   ├─ Contenido: Roster + Calificaciones + Retroalimentación
   ├─ Worksheets:
   │   ├─ "Estudiantes": Datos básicos roster
   │   ├─ "Calificaciones": Matriz estudiante × evaluación
   │   ├─ "Retroalimentación": Texto + Notas docente
   │   └─ "Resumen": KPI agregados (promedio, mediana, std dev)
   ├─ Formato: Headers bold, frozen panes, ancho auto
   └─ Triggers: Button "Descargar Evaluaciones" → descarga.xlsx

5. MÓDULO DE PERSISTENCIA
   ├─ Tecnología: browser localStorage API (no servidor)
   ├─ Capacidad: ~5–10 MB por dominio (límite browser)
   ├─ Clave 1: "SATE_ROSTER_STATE" → JSON.stringify(rosterState)
   ├─ Clave 2: "SATE_CONFIG_IA" → JSON.stringify(configIA)
   ├─ Serialización: JSON native (soporta arrays, objects, strings, numbers)
   ├─ Recuperación: window.onload → Check localStorage → Parse → Render
   └─ Respaldo: Exportar a Excel como backup permanente

6. MÓDULO DE UI/UX
   ├─ Tema: Minimalista purpura (#6b21a8) + gris neutro
   ├─ Responsive: Mobile-first (Tailwind breakpoints)
   ├─ Interactividad: Hover states, focus rings, smooth transitions
   ├─ Feedback: Toast notifications (info, success, error, warning)
   ├─ Accesibilidad: ARIA labels, keyboard navigation, color contrast
   └─ Performance: CSS-in-JS mínimo, delegación de eventos


═══════════════════════════════════════════════════════════════════════════════
🎯 FUNCIONALIDADES CLAVE POR MÓDULO
─────────────────────────────────────────────────────────────────────────────

A. GESTIÓN DE ESTUDIANTES
   ─────────────────────────
   
   Caso de Uso 1: "Quiero agregar 30 estudiantes a mi clase"
   Acción:
     1. Docente accede a tab "Roster"
     2. Clic en botón "+ Agregar Estudiante"
     3. Completa formulario: nombre, RUT (validado), email, teléfono, carrera
     4. Sistema verifica RUT único (no duplicados)
     5. Estudiante aparece en tabla, se guarda en localStorage
   
   Caso de Uso 2: "Necesito editar el correo de un estudiante"
   Acción:
     1. Buscar estudiante por nombre/RUT en campo filter
     2. Clic en ícono "edit" en fila
     3. Modal inline edita campos individuales
     4. Guardar → localStorage actualiza automáticamente
   
   Caso de Uso 3: "Un estudiante se retira, borrarlo del sistema"
   Acción:
     1. Clic en ícono "trash" en fila
     2. Confirmación: "¿Eliminar y todas sus evaluaciones?"
     3. Si confirma → alumno + historial desaparecen
     4. Promedio general recalcula automáticamente
   
   Exportar Roster:
     - Botón "Exportar Roster a Excel"
     - Descarga: roster_YYYYMMDD.xlsx con campos básicos + auditoría (fecha creación)


B. EVALUACIÓN PEDAGÓGICA CON RÚBRICAS
   ────────────────────────────────────
   
   Caso de Uso 1: "Evaluar a Estudiante X con rúbrica GEA1104"
   Acción:
     1. Docente accede a tab "Evaluación"
     2. Selecciona: Estudiante dropdown → Evalúa 4 dimensiones
     3. Por cada dimensión ingresa score 1–7 (o 0–10, configurable)
     4. Sistema calcula promedio ponderado automático
     5. Resultado final: 1.0–7.0 (escala Chile)
     6. Se guarda timestamp de evaluación
   
   Caso de Uso 2: "Quiero cambiar la ponderación de dimensiones"
   Acción:
     1. Accede a "Configuración de Rúbrica"
     2. Edita pesos: Comprensión 25%, Análisis 30%, Aplicación 25%, Comunicación 20%
     3. Sistema recalcula todos los promedios al instante
     4. Guarda en localStorage["SATE_RUBRIC_WEIGHTS"]
   
   Caso de Uso 3: "Ver todas las notas de un estudiante"
   Acción:
     1. Tab "Historial" → Selecciona estudiante
     2. Visualiza tabla: Evaluación | Fecha | Puntuación | Estado
     3. Gráfico de tendencia: curva de desempeño en el tiempo
     4. Opción: "Exportar historial de X" → PDF o Excel individual
   
   Validaciones Integradas:
     - No permitir nota vacía
     - No permitir nota < 1.0 o > 7.0
     - Advertencia si estudiante tiene 3+ notas rojas (< 4.0)
     - Sugerencia: "Considerar retroalimentación personalizada"


C. INTEGRACIÓN GEMINI AI PARA RETROALIMENTACIÓN
   ──────────────────────────────────────────────
   
   Configuración Inicial:
     1. Docente accede a tab "Configuración IA"
     2. Ingresa Google API Key (gemini-api-key input)
     3. Selecciona modelo: gemini-1.5-pro, gemini-1.5-flash, gemini-2.0-flash
     4. Personaliza System Prompt (campo textarea large):
        
        EJEMPLO DE SYSTEM PROMPT:
        ─────────────────────────
        "Eres un experto pedagogista especializado en educación técnica DUOC UC.
         Tu rol es generar retroalimentación constructiva, concisa y motivadora 
         para estudiantes de programas de pregrado técnico-profesional.
         
         INSTRUCCIONES:
         • Usa lenguaje amable pero directo
         • Enfatiza fortalezas antes de áreas de mejora
         • Sugiere 2-3 acciones concretas de desarrollo
         • Respeta la escala de notas chilena (1.0–7.0)
         • Si nota < 4.0: Ofrece recursos de apoyo específicos
         • Máximo 200 palabras
         • Idioma: Español formal chileno"
     
     5. Clic en "Guardar Configuración"
     6. Sistema verifica API key haciendo llamada test
     7. Guarda en localStorage["SATE_CONFIG_IA"]
   
   Caso de Uso: "Generar retroalimentación automática para estudiante con nota 5.5"
   Acción:
     1. En tab "Evaluación", después de ingresar notas estudiante
     2. Clic botón "Generar Retroalimentación IA"
     3. Sistema construye prompt:
        
        PROMPT ENVIADO A GEMINI:
        ───────────────────────
        "{systemPrompt}
         
         Estudiante: [nombre]
         Carrera: [carrera]
         Evaluación: [nombre evaluación]
         Notas por dimensión:
         - Comprensión: [score]
         - Análisis: [score]
         - Aplicación: [score]
         - Comunicación: [score]
         Promedio Final: [nota]
         Fecha: [fecha]
         
         Genera retroalimentación pedagógica para este estudiante."
     
     4. Llamada POST a api.generativeai.google.com/v1beta/models/{model}:generateContent
     5. Recibe respuesta Gemini → parsea JSON response.candidates[0].content.parts[0].text
     6. Muestra retroalimentación en panel lateral (markdown render)
     7. Docente puede editar, guardar, o regenerar
     8. Se almacena en localStorage["SATE_FEEDBACK_{studentId}"]
   
   Manejo de Errores:
     - API key inválida → Toast error rojo
     - Rate limit hit (50 calls/min) → Esperar 60s
     - Sin conexión → Caching offline de respuestas anteriores
     - Respuesta vacía → Prompt sugerencia de reparación


D. EXPORTACIÓN DE REPORTES EN EXCEL
   ─────────────────────────────────
   
   Función: generarReporteExcel()
   
   Workflow:
     1. Docente clic "Descargar Evaluaciones"
     2. Sistema recoge:
        - rosterState (estudiantes)
        - calificacionesState (notas)
        - feedbackState (retroalimentación IA)
        - configRubric (pesos)
     3. Crea workbook con SheetJS (XLSX)
     4. Genera 4 sheets:
   
        SHEET 1: "Estudiantes"
        ───────────────────
        | Nombre | RUT | Email | Teléfono | Carrera | Sección | Fecha Agregado |
        | ---    | --- | ---   | ---      | ---     | ---     | ---            |
        | Juan...|18...|juan@...|+56911111|Prog.   | A       | 2024-01-15     |
        
        SHEET 2: "Calificaciones"
        ────────────────────────
        | Nombre | Comp. | Análisis | Aplic. | Comun. | Promedio | Fecha | Estado |
        | ---    | ---   | ---      | ---    | ---    | ---      | ---   | ---    |
        | Juan...|  6.5  |   6.0    |  7.0   |  6.5   |   6.5    | 2024-01-20 | Aprobado |
        
        SHEET 3: "Retroalimentación"
        ───────────────────────────
        | Nombre | Evaluación | Retroalimentación (IA) | Notas Docente | Generado |
        | ---    | ---        | ---                    | ---           | ---      |
        
        SHEET 4: "Resumen"
        ──────────────────
        Estadísticas agregadas:
        - Total estudiantes: 30
        - Promedio general: 6.2
        - Desv. estándar: 0.8
        - Aprobados: 28
        - Reprobados: 2
        - Gráfico sparkline: Distribución calificaciones
   
   5. Formato Excel:
        - Headers en bold purple (#6b21a8)
        - Celdas números alineadas derecha
        - Textos alineados izquierda
        - Ancho automático de columnas
        - Freeze panes (encabezados fijos)
        - Borders sutiles gris
   
   6. Nombre archivo: "SATE_Evaluaciones_[CursoID]_[YYYYMMDD].xlsx"
   
   7. Descarga automática (trigger download browser native)


═══════════════════════════════════════════════════════════════════════════════
🔌 INTEGRACIÓN CON GEMINI (CONFIGURACIÓN TÉCNICA)
─────────────────────────────────────────────────────────────────────────────

ENDPOINT: POST https://generativeai.googleapis.com/v1beta/models/{MODEL_ID}:generateContent

PARÁMETROS REQUERIDOS:
  ├─ API_KEY: Google Cloud Console > Gemini API > Crear credencial
  ├─ MODEL_ID: "gemini-1.5-pro" (default), "gemini-1.5-flash" (rápido), "gemini-2.0-flash"
  └─ HEADERS: {"Content-Type": "application/json"}

PAYLOAD ESTRUCTURA:
{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "text": "{systemPrompt}\n\n[contexto estudiante]\n\nGenera retroalimentación..."
        }
      ]
    }
  ],
  "generationConfig": {
    "temperature": 0.7,
    "maxOutputTokens": 500,
    "topP": 0.95,
    "topK": 40
  },
  "safetySettings": [
    {
      "category": "HARM_CATEGORY_HARASSMENT",
      "threshold": "BLOCK_NONE"
    }
  ]
}

RESPUESTA ESPERADA:
{
  "candidates": [
    {
      "content": {
        "parts": [
          {
            "text": "Estimado Juan, tu desempeño en esta evaluación..."
          }
        ],
        "role": "model"
      },
      "finishReason": "STOP"
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 120,
    "candidatesTokenCount": 150,
    "totalTokenCount": 270
  }
}

MANEJO DE RESPUESTAS EN JS:
```javascript
async function generarRetroalimentacion(estudianteId) {
  const config = JSON.parse(localStorage.getItem("SATE_CONFIG_IA"));
  const estudiante = rosterState.find(s => s.id === estudianteId);
  const calificaciones = calificacionesState.filter(c => c.studentId === estudianteId);
  
  const prompt = construirPrompt(config.systemPrompt, estudiante, calificaciones);
  
  try {
    const response = await fetch(
      `https://generativeai.googleapis.com/v1beta/models/${config.model}:generateContent?key=${config.apiKey}`,
      {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          contents: [{ role: "user", parts: [{ text: prompt }] }],
          generationConfig: {
            temperature: 0.7,
            maxOutputTokens: 500,
            topP: 0.95
          }
        })
      }
    );
    
    if (!response.ok) {
      throw new Error(`API Error: ${response.status} ${response.statusText}`);
    }
    
    const data = await response.json();
    const feedback = data.candidates[0].content.parts[0].text;
    
    // Guardar en localStorage
    const feedbackKey = `SATE_FEEDBACK_${estudianteId}`;
    localStorage.setItem(feedbackKey, JSON.stringify({
      content: feedback,
      timestamp: new Date().toISOString(),
      model: config.model,
      tokensUsed: data.usageMetadata.totalTokenCount
    }));
    
    mostrarToast("✓ Retroalimentación generada", "success");
    return feedback;
    
  } catch (error) {
    mostrarToast(`✗ Error: ${error.message}`, "error");
    console.error("Gemini API Error:", error);
    return null;
  }
}
```


═══════════════════════════════════════════════════════════════════════════════
## 📊 CASOS DE USO PEDAGÓGICOS AVANZADOS
─────────────────────────────────────────────────────────────────────────────

CASO 1: Evaluación Formativa Iterativa
──────────────────────────────────────
Docente: "Quiero evaluar progreso de estudiantes cada 2 semanas"

Workflow:
  1. Crea "Evaluación Sprint 1" (fecha 15 enero)
  2. Ingresa notas 30 estudiantes
  3. Genera retroalimentación IA batch (30 llamadas Gemini)
  4. Exporta Excel con resultados
  5. Comparte con estudiantes (imprime o email PDF)
  6. 2 semanas después: Crea "Evaluación Sprint 2"
  7. Sistema detecta estudiantes con < 4.0 → alerta docente
  8. Ofrece generar "Retroalimentación Refuerzo Específico"
  
Beneficio IA: Personalización a escala (30 mensajes únicos en 2 minutos)


CASO 2: Análisis Comparativo Entre Secciones
──────────────────────────────────────────────
Docente Coordinador: "Comparar desempeño GEA1104 Sección A vs B"

Workflow:
  1. Exporta Sección A (promedio: 6.1, std: 0.9)
  2. Exporta Sección B (promedio: 5.7, std: 1.2)
  3. Tab "Comparativa" → muestra gráficos lado a lado
  4. Identifica: Sección B con mayor dispersión
  5. Consulta docente Sección B: "¿Qué factores pedagógicos diferencian?"
  6. Genera estrategia de nivelación asistida por IA
  
Beneficio IA: Contexto pedagógico (IA sugiere metodologías basadas en datos)


CASO 3: Retroalimentación Multilingüe
──────────────────────────────────────
Institución: DUOC UC con estudiantes internacionales

Docente configura System Prompt:
  "Genera retroalimentación en español formal y también English translation.
   Sección 1: Español
   Sección 2: English
   Usa ejemplos del contexto técnico chileno."

Resultado: Estudiante extranjero recibe feedback culturalmente adaptado


═══════════════════════════════════════════════════════════════════════════════
🛡️ SEGURIDAD Y PRIVACIDAD
─────────────────────────────────────────────────────────────────────────────

1. GESTIÓN DE CREDENCIALES
   ├─ API Key Gemini: Almacenar SOLO en localStorage (NO en código)
   ├─ Encriptación: localStorage es seguro en HTTPS
   ├─ Rotación: Botón "Cambiar API Key" regenera tokens
   └─ Auditoría: Log de llamadas Gemini (timestamp, tokens, costo)

2. DATOS ESTUDIANTILES
   ├─ Almacenamiento: localStorage (del dispositivo, no servidor)
   ├─ Copia seguridad: Docente exporta Excel regularmente
   ├─ Cumplimiento: FERPA-compatible (no sube a nube sin consentimiento)
   └─ Eliminación: Botón "Limpiar todos los datos" → localStorage.clear()

3. VALIDACIÓN DE ENTRADA
   ├─ RUT: Valida dígito verificador chileno
   ├─ Email: RFC 5322 regex validation
   ├─ Teléfono: Formato +56 (9) XXXX-XXXX
   ├─ Puntuaciones: Rango 1.0–7.0 solamente
   └─ System Prompt: Limita a 2000 caracteres

4. MANEJO DE ERRORES
   ├─ Fallback offline: Si API Gemini falla, use feedback generado anteriormente
   ├─ Logging: console.error + localStorage["SATE_ERROR_LOG"]
   └─ Recuperación: Botón "Recuperar datos desde copia Excel"


═══════════════════════════════════════════════════════════════════════════════
🚀 DEPLOYMENT E INSTALACIÓN
─────────────────────────────────────────────────────────────────────────────

OPCIÓN 1: Uso Directo (Recomendado para Docentes)
  1. Guardar archivo .html en disco duro
  2. Abrir en browser (Chrome, Firefox, Safari)
  3. No requiere servidor, todo local
  4. Funciona sin internet (excepto generación IA)

OPCIÓN 2: Servidor Web (Para Institución)
  1. Deploy HTML a servidor web (Apache, Nginx, etc.)
  2. URL: https://duocuc.cl/sate/
  3. Todos docentes acceden desde navegador
  4. localStorage persiste por usuario/dispositivo
  5. Backup recomendado: Exportar Excels diariamente

OPCIÓN 3: Integración DUOC UC Portal Académico
  1. Incrustar HTML dentro de <iframe> en portal.duocuc.cl
  2. Pasar estudiantes vía POST message
  3. Exportar calificaciones → integrar con SIS (Sistema Información Estudiante)
  4. Single Sign-On: Usar credenciales DUOC UC existentes


═══════════════════════════════════════════════════════════════════════════════
📚 RECURSOS Y DOCUMENTACIÓN ADICIONAL
─────────────────────────────────────────────────────────────────────────────

Google Gemini API:
  • Docs: https://ai.google.dev/docs/
  • API Reference: https://ai.google.dev/api/rest/v1beta/models/generateContent
  • Modelos disponibles: https://ai.google.dev/models

SheetJS (XLSX):
  • Docs: https://docs.sheetjs.com/
  • Pro Features: https://sheetjs.com/pro

Tailwind CSS:
  • Docs: https://tailwindcss.com/docs
  • Playground: https://play.tailwindcss.com

Lucide Icons:
  • Gallery: https://lucide.dev/icons
  • Usage: Buscar ícono y copiar nombre de variable

localStorage API:
  • MDN Docs: https://developer.mozilla.org/es/docs/Web/API/Window/localStorage
  • Storage limits: ~5-10MB por dominio


═══════════════════════════════════════════════════════════════════════════════
✅ CHECKLIST DE IMPLEMENTACIÓN
─────────────────────────────────────────────────────────────────────────────

Antes de Deploy:
  ☐ Probar CRUD Roster (agregar, editar, eliminar estudiantes)
  ☐ Validar RUT chileno con casos reales (sin dígito verificador, con dígito V, etc)
  ☐ Probar evaluación con todas las escalas (1.0, 4.0, 7.0)
  ☐ Verificar cálculo de promedio ponderado vs Excel manual
  ☐ Configurar Gemini API Key y probar generación
  ☐ Exportar Excel con datos prueba → verificar formato y fórmulas
  ☐ Probar localStorage persistence (cerrar y abrir browser)
  ☐ Limpiar datos de prueba antes de entregar docentes
  ☐ Crear guía de usuario PDF en español
  ☐ Video tutorial de 3 minutos: "Primeros pasos con SATE"

Después de Deploy:
  ☐ Monitoreo de errores (JavaScript console, localStorage logs)
  ☐ Feedback de usuarios (formulario in-app "Reportar problema")
  ☐ Actualizaciones Gemini models (cuando salen v2, v3, etc)
  ☐ Backup de datos docentes (exportar Excel mensualmente)
  ☐ Performance monitoring (carga, respuesta IA, tamaño localStorage)


═══════════════════════════════════════════════════════════════════════════════
END OF SKILL DEFINITION
═══════════════════════════════════════════════════════════════════════════════
