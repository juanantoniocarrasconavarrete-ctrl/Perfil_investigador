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
## Arquitectura técnica

Especificación completa del sistema (stack, componentes, código base) en `references/arquitectura-tecnica.md`. Leerla antes de generar o modificar la herramienta.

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

## Salida

Puntaje, errores y retroalimentación por ítem de la prueba revisada. Respuesta ilegible o ítem sin clave: `[BRECHA]`, no se puntúa por suposición.

