# Detalle movido desde SKILL.md (revisor-de-pruebas)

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
