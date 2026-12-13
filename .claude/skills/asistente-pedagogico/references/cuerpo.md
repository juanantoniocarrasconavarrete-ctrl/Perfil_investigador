# Instrucciones completas: asistente-pedagogico

╔════════════════════════════════════════════════════════════════════════════════╗
║                                                                                ║
║                    RESUMEN EJECUTIVO - GUÍA DE REFERENCIA RÁPIDA             ║
║                                                                                ║
║               ASISTENTE DOCENTE INTELIGENTE Y EVALUADOR DUOC UC               ║
║                                                                                ║
║                                 v1.0                                          ║
║                                                                                ║
╚════════════════════════════════════════════════════════════════════════════════╝


════════════════════════════════════════════════════════════════════════════════
## TABLA DE REFERENCIA RÁPIDA
════════════════════════════════════════════════════════════════════════════════

┌─────────────────────────────────────────────────────────────────────────────┐
│ ELEMENTO                    │ ESPECIFICACIÓN                               │
├─────────────────────────────────────────────────────────────────────────────┤
│ NOMBRE OFICIAL              │ Asistente Docente Inteligente y             │
│                             │ Evaluador DUOC UC                           │
├─────────────────────────────────────────────────────────────────────────────┤
│ TIPO DE APLICACIÓN          │ Web Interactiva (HTML5 + CSS3 + JS)         │
│                             │ Cliente único, offline-first                 │
├─────────────────────────────────────────────────────────────────────────────┤
│ DESTINATARIOS PRIMARIOS     │ Docentes EAN - San Bernardo                 │
├─────────────────────────────────────────────────────────────────────────────┤
│ FUNCIONALIDADES PRINCIPALES │ • Evaluador de trabajos                     │
│                             │ • Reportabilidad de notas                   │
│                             │ • Análisis de brechas                       │
│                             │ • Propuestas de mejora                      │
├─────────────────────────────────────────────────────────────────────────────┤
│ ESCALA DE CALIFICACIÓN      │ Chilena: 1.0 a 7.0 (60% exigencia)         │
├─────────────────────────────────────────────────────────────────────────────┤
│ ALMACENAMIENTO              │ localStorage (navegador - local)             │
│                             │ ~10 MB capacidad = 2000-3000 evaluaciones   │
├─────────────────────────────────────────────────────────────────────────────┤
│ NAVEGADORES COMPATIBLES     │ Chrome 90+, Firefox 88+, Safari 14+, Edge   │
├─────────────────────────────────────────────────────────────────────────────┤
│ CONEXIÓN A INTERNET         │ NO requerida (offline funcional)            │
├─────────────────────────────────────────────────────────────────────────────┤
│ RESOLUCIÓN MÍNIMA           │ 1024×768 (recomendado: 1366×768+)           │
└─────────────────────────────────────────────────────────────────────────────┘


════════════════════════════════════════════════════════════════════════════════
IDENTIDAD VISUAL DUOC - REFERENCIA RÁPIDA
════════════════════════════════════════════════════════════════════════════════

COLORES CORPORATIVOS:

  ▓▓▓▓▓▓▓▓▓▓  PÚRPURA PRINCIPAL     HEX: #6B21A8    RGB: (107, 33, 168)
             Encabezados, botones primarios, énfasis

  ▓▓▓▓▓▓▓▓▓▓  NARANJA ACENTO        HEX: #F97316    RGB: (249, 115, 22)
             Botones CTA, alertas, llamadas de atención

  ▓▓▓▓▓▓▓▓▓▓  GRIS OSCURO           HEX: #1F2937    RGB: (31, 41, 55)
             Texto cuerpo, bordes fuertes

  ▓▓▓▓▓▓▓▓▓▓  GRIS CLARO            HEX: #F3F4F6    RGB: (243, 244, 246)
             Fondos de secciones, filas tabla


ESTADOS (Semántica de Colores):

  ▓▓▓▓▓▓▓▓▓▓  VERDE ÉXITO            HEX: #10B981    → ✓ APROBADO
  ▓▓▓▓▓▓▓▓▓▓  ROJO ALERTA            HEX: #EF4444    → ✗ REPROBADO
  ▓▓▓▓▓▓▓▓▓▓  AMARILLO ADVERTENCIA   HEX: #F59E0B    → ⚠ EN RIESGO
  ▓▓▓▓▓▓▓▓▓▓  AZUL INFORMACIÓN       HEX: #3B82F6    → ℹ INFORMACIÓN


TIPOGRAFÍA:

  Familia: Inter / Segoe UI (fallback: -apple-system)
  
  H1 (Títulos):        28-32px | Bold | #6B21A8 | Leading 1.3
  H2 (Subtítulos):     20-24px | SemiBold | #1F2937 | Leading 1.4
  H3 (Sub-subtítulos): 16-18px | Medium | #374151 | Leading 1.5
  Cuerpo (Párrafos):   14-15px | Regular | #1F2937 | Leading 1.6
  Pequeño (Notas):     12-13px | Regular | #6B7280 | Leading 1.5
  Etiquetas:           11-12px | Medium | UPPERCASE | Tracking 0.5px


ESPACIADO (Sistema 8px):

  XS: 4px   │   S: 8px   │   M: 16px   │   L: 24px   │   XL: 32px   │   XXL: 48px


COMPONENTES CLAVE:

  Botón Primario:
    Fondo: #F97316 (Naranja) | Texto: #FFFFFF | Padding: 12px 24px
    Hover: Oscurecer 10% | Sombra: 0 4px 12px rgba(0,0,0,0.15)
    Border-radius: 8px

  Botón Secundario:
    Fondo: #F3F4F6 (Gris) | Borde: 1px #6B21A8 | Texto: #6B21A8
    Padding: 12px 24px | Border-radius: 8px | Hover: Fondo #E5E7EB

  Tarjetas (Cards):
    Fondo: #FFFFFF | Borde: 1px #E5E7EB | Padding: 24px
    Border-radius: 12px | Sombra: 0 2px 8px rgba(0,0,0,0.08)

  Tablas:
    Encabezado: Fondo #6B21A8 | Texto #FFFFFF | SemiBold 13px
    Filas pares: #FFFFFF | Filas impares: #F9FAFB


════════════════════════════════════════════════════════════════════════════════
## FLUJOGRAMA DE FUNCIONALIDADES
════════════════════════════════════════════════════════════════════════════════

PESTAÑA 1: EVALUADOR DE TRABAJOS
└─ Paso 1: Información básica del trabajo
│  ├─ Nombre estudiante (*)
│  ├─ RUT/ID (opcional)
│  ├─ Asignatura (*)
│  ├─ Tipo de trabajo (*)
│  ├─ Descripción del trabajo (*)
│  └─ Fecha entrega (opcional)
│
├─ Paso 2: Contenido del trabajo
│  ├─ Pega texto completo (mín. 200 caracteres)
│  ├─ O resumen representativo
│  └─ O enlace a Google Docs
│
├─ Paso 3: Selecciona rúbrica
│  ├─ Plantilla predefinida, O
│  └─ Personalizada (editable)
│
├─ Paso 4: [🚀 ANALIZAR CON IA]
│  ├─ Sistema analiza contenido
│  ├─ Evalúa contra criterios
│  ├─ Calcula nota (ponderada)
│  └─ Genera retroalimentación
│
└─ Paso 5: Resultados
   ├─ Nota final (1.0-7.0)
   ├─ Estado (Aprobado/Reprobado)
   ├─ Desglose por criterio
   ├─ Fortalezas (2-3)
   ├─ Áreas mejora (3-4)
   ├─ Sugerencias accionables (4-5)
   └─ Opciones: Guardar | Editar | PDF | Email | Copiar


PESTAÑA 2: REPORTABILIDAD Y ESTADO DE NOTAS
└─ Tabla dinámica de estudiantes
   ├─ Búsqueda por nombre/RUT
   ├─ Filtros (Aprobados/Reprobados/En Riesgo)
   ├─ Ordenar por nota/nombre/fecha
   ├─ Ver detalle individual
   ├─ Contactar estudiante
   └─ Exportar Estado de Notas (Excel)
       ├─ Hoja 1: Resumen ejecutivo
       └─ Hoja 2: Detalle completo
│
└─ Estadísticas en tiempo real
   ├─ Total estudiantes evaluados
   ├─ Promedio curso
   ├─ % Aprobados/Reprobados
   ├─ Estudiantes en riesgo
   └─ Gráficos visuales


PESTAÑA 3: ANÁLISIS DE BRECHAS
└─ Detección automática de 4 tipos:
   ├─ 1. Bajo desempeño general (promedio < 4.5)
   │    └─ Acciones: Diversificar, aumentar formativas, refuerzo grupal
   │
   ├─ 2. Estudiantes en riesgo (nota < 4.0)
   │    └─ Acciones: Tutoría 1-a-1, material apoyo, re-evaluación
   │
   ├─ 3. Inconsistencias por criterio
   │    └─ Acciones: Talleres temáticos, práctica, refuerzo
   │
   └─ 4. Brechas sistémicas
        └─ Acciones: Revisar metodología, ajustar contenidos


PESTAÑA 4: PROPUESTAS DE MEJORA PEDAGÓGICA
└─ Análisis de contenidos por disciplina
   ├─ Problema identificado
   ├─ Estrategia pedagógica sugerida
   ├─ Recursos a usar (herramientas, actividades)
   ├─ Impacto esperado (meta cuantificable)
   └─ Plan de implementación (timeline)


════════════════════════════════════════════════════════════════════════════════
FÓRMULA DE CÁLCULO DE NOTA (REFERENCIA)
════════════════════════════════════════════════════════════════════════════════

NOTA FINAL = Σ(Criterio_i × Peso_i) / 100

Ejemplo:
  Criterio 1: 6.5 × 0.20 = 1.30
  Criterio 2: 5.5 × 0.25 = 1.375
  Criterio 3: 6.0 × 0.20 = 1.20
  Criterio 4: 6.0 × 0.20 = 1.20
  Criterio 5: 5.5 × 0.15 = 0.825
  ─────────────────────────────
  TOTAL = 5.925 → Redondear a 5.9

VALIDACIÓN - Escala Chilena (60% exigencia):

  Rango      │ Nota      │ Interpretación
  ───────────┼───────────┼──────────────────────
  0-59%      │ 1.0-3.9   │ REPROBADO ✗
  60%        │ 4.0       │ APROBADO MÍNIMO ✓
  71-84%     │ 5.0-5.9   │ BUENO ✓
  85-98%     │ 6.0-6.9   │ MUY BUENO ✓
  100%       │ 7.0       │ EXCELENTE ✓


════════════════════════════════════════════════════════════════════════════════
ESTRUCTURA DE DATOS GUARDADOS (localStorage)
════════════════════════════════════════════════════════════════════════════════

duoc_config
├─ nombreDocente: "Juan García"
├─ asignatura: "GEA1104"
├─ semestre: "2026-2"
└─ criteriosPersonalizados: {...}

duoc_evaluaciones
├─ [ID_1]
│  ├─ estudiante: {nombre, rut}
│  ├─ trabajo: {tipo, descripcion, contenido}
│  ├─ criterios: {c1: 6.5, c2: 5.5, ...}
│  ├─ nota: 5.9
│  ├─ estado: "APROBADO"
│  ├─ retroalimentacion: "..."
│  └─ timestamp: 1702649520000
├─ [ID_2] {...}
└─ [ID_N] {...}

duoc_estadisticas
├─ totalEvaluados: 45
├─ promedio: 5.2
├─ aprobados: 38
├─ reprobados: 7
├─ desviacionEstandar: 0.9
└─ actualizado: 1702649520000


════════════════════════════════════════════════════════════════════════════════
CHECKLIST IMPLEMENTACIÓN RÁPIDA (4 SEMANAS)
════════════════════════════════════════════════════════════════════════════════

SEMANA 1: PREPARACIÓN
┌────────────────────────────────────────────────────────────────┐
│ ☐ Descarga archivo HTML en computadora                        │
│ ☐ Abre en navegador (Chrome/Firefox recomendado)              │
│ ☐ Familiarízate con cada pestaña (10 min por pestaña)        │
│ ☐ Personaliza criterios según tu asignatura                  │
│ ☐ Prueba con 1-2 trabajos ficticios                          │
│ ☐ Crea carpeta de respaldo (Desktop/Google Drive)            │
│ ☐ Lee secciones FAQ y Troubleshooting                        │
└────────────────────────────────────────────────────────────────┘

SEMANA 2: LANZAMIENTO
┌────────────────────────────────────────────────────────────────┐
│ ☐ Evalúa primeros 10-15 trabajos                              │
│ ☐ Prueba exportación a Excel                                  │
│ ☐ Comunica a estudiantes: "Sistema de retroalimentación..."  │
│ ☐ Ajusta criterios si es necesario (feedback inicial)         │
│ ☐ Recibe y responde feedback de estudiantes                   │
└────────────────────────────────────────────────────────────────┘

SEMANA 3-4: EXPANSIÓN
┌────────────────────────────────────────────────────────────────┐
│ ☐ Evalúa todos los trabajos de forma sistemática               │
│ ☐ Ejecuta análisis de brechas (Pestaña 3)                     │
│ ☐ Implementa 1-2 intervenciones pedagógicas                   │
│ ☐ Mantén evaluaciones al día (máximo 1 semana de atraso)      │
│ ☐ Exporta estado de notas semanalmente                        │
│ ☐ Documenta decisiones pedagógicas                            │
│ ☐ Genera reporte de fin de mes                                │
└────────────────────────────────────────────────────────────────┘


════════════════════════════════════════════════════════════════════════════════
PREGUNTAS FRECUENTES - RESPUESTAS RÁPIDAS
════════════════════════════════════════════════════════════════════════════════

P: ¿Requiere instalación?
R: NO. Es un archivo HTML único. Descarga y abre en navegador.

P: ¿Necesito internet?
R: NO. Funciona completamente offline. Datos se guardan localmente.

P: ¿Es seguro? ¿Dónde van los datos?
R: SÍ. Datos se guardan en tu navegador (localStorage). NUNCA van a 
   servidores externos. Bajo tu control total.

P: ¿Cuántas evaluaciones puedo almacenar?
R: ~2000-3000 evaluaciones (localStorage ~10 MB). Archivar cada semestre.

P: ¿Puedo compartir mi PC con otro docente?
R: NO recomendado. Compartir PC = compartir datos. Cada docente necesita
   su propia sesión o navegador separado.

P: ¿Qué pasa si pierdo datos?
R: Por eso recomendamos exportar a Excel semanalmente. Siempre ten backup.

P: ¿Puedo editar una nota después de guardar?
R: Versión 1.0: NO (por seguridad). Crea nueva evaluación o elimina/re-crea.

P: ¿Debo mostrar esto a estudiantes?
R: SÍ. Transparencia en criterios mejora aprendizaje. Aún mejor: comparte
   rúbrica ANTES de que entreguen.

P: ¿Cómo integro con Canvas/Blackboard?
R: Versión 1.0: Copia notas manualmente a tu SGA.
   Futuro: Exporta CSV para importar automáticamente.

P: ¿Puedo personalizar los criterios?
R: SÍ. Cada criterio es editable (nombre, peso, descripción, niveles).

P: ¿La IA se equivoca?
R: Posible. SIEMPRE revisa: desglose de criterios, cálculo de nota,
   retroalimentación. TÚ tienes autoridad final.

P: ¿Funciona en móvil/tablet?
R: Sí, interfaz responsiva. Mejor experiencia en desktop.

P: ¿Cómo hago backup de mis datos?
R: Semanal: Exporta "Estado de Notas" (Excel)
   Mensual: Exporta "Reporte Completo" (TXT)
   Semestral: Guarda todo en Google Drive + disco externo


════════════════════════════════════════════════════════════════════════════════
MÉTRICAS DE ÉXITO - OBJETIVOS DE MONITOREO
════════════════════════════════════════════════════════════════════════════════

MÉTRICA 1: Cobertura Evaluativa
├─ Definición: % de estudiantes evaluados
├─ Meta: ≥90% semana 2 | 100% semana 4
├─ Cómo monitorear: Pestaña 2 → Estado de Notas → Total evaluados
└─ Acción si no se cumple: Acelerar evaluación, priorizar rezagados

MÉTRICA 2: Promedio General del Curso
├─ Definición: Promedio aritmético de todas las notas
├─ Meta: ≥5.0 (o mejora respecto mes anterior)
├─ Cómo monitorear: Pestaña 2 → Estadísticas en tiempo real
└─ Acción si no se cumple: Evaluar si intervenciones necesarias

MÉTRICA 3: Tasa de Aprobación
├─ Definición: % de estudiantes con nota ≥4.0
├─ Meta: ≥85%
├─ Cómo monitorear: Pestaña 2 → Aprobados vs Reprobados
└─ Acción si no se cumple: Tutoría intensiva a reprobados

MÉTRICA 4: Consistencia en Criterios
├─ Definición: Brechas entre promedios de criterios
├─ Meta: Varianza baja (diferencia < 0.8 puntos)
├─ Cómo monitorear: Pestaña 1 → Desglose por criterio
└─ Acción si no se cumple: Fortalecer área débil

MÉTRICA 5: Intervención a Estudiantes en Riesgo
├─ Definición: % que reciben tutoría/apoyo
├─ Meta: ≥80% de identificados
├─ Cómo monitorear: Pestaña 3 → Análisis de Brechas
└─ Acción si no se cumple: Activar protocolos de apoyo

MÉTRICA 6: Mejora Pos-Intervención
├─ Definición: Cambio promedio después de talleres
├─ Meta: +0.5 puntos en criterios débiles
├─ Cómo monitorear: Comparar notas antes/después intervención
└─ Acción si no se cumple: Re-diseñar estrategia de apoyo


════════════════════════════════════════════════════════════════════════════════
ICONOGRAFÍA USADA EN LA INTERFAZ
════════════════════════════════════════════════════════════════════════════════

📝 Nuevo / Editar / Crear                    ⭐ Destacado / Favorito
📊 Reportes / Estadísticas / Datos          📧 Email / Contacto / Envío
🔍 Búsqueda / Análisis / Filtros             🔐 Seguridad / Privacidad / Bloqueo
💡 Sugerencias / Ideas / Mejora              📥 Descargar / Exportar / Importar
🚀 Acción primaria / Ejecutar / Ir           🔄 Actualizar / Sincronizar / Recargar
✅ Éxito / Completado / Aprobado             📋 Copiar / Portapapeles / Lista
⚠️ Advertencia / Cuidado / Riesgo             ℹ️ Información / Ayuda / Detalles
❌ Error / Rechazado / Reprobado             ? Pregunta / FAQ / Soporte
🔴 Crítico / Alto riesgo / Urgente           🟡 Importante / Medio / Atencion
🟢 Bien / Estable / OK                       📄 Documento / Archivo / PDF
🎯 Objetivo / Meta / Enfoque                 ⏱️ Tiempo / Duración / Reloj
🗑️ Eliminar / Basura / Limpiar              ⚙️ Configuración / Opciones / Ajustes


════════════════════════════════════════════════════════════════════════════════
PLANTILLAS PREDEFINIDAS DISPONIBLES
════════════════════════════════════════════════════════════════════════════════

PLANTILLA 1: MONOGRAFÍA ACADÉMICA (Por defecto)
  Criterios: 5 | Tipos: Informes, Ensayos, Trabajos de investigación
  ├─ Estructura y Organización (20%)
  ├─ Contenido y Profundidad (25%)
  ├─ Argumentación Lógica (20%)
  ├─ Fuentes y Referencias (20%)
  └─ Claridad y Redacción (15%)

PLANTILLA 2: INFORMES TÉCNICOS
  Criterios: 6 | Tipos: Reportes, Análisis, Diagnósticos
  ├─ Estructura y Claridad (15%)
  ├─ Contenido Técnico (25%)
  ├─ Análisis y Conclusiones (20%)
  ├─ Presentación Visual (15%)
  ├─ Fuentes y Datos (15%)
  └─ Recomendaciones (10%)

PLANTILLA 3: PROYECTOS Y CASOS
  Criterios: 7 | Tipos: Estudios de caso, Proyectos aplicados
  ├─ Definición del Problema (15%)
  ├─ Análisis Situacional (20%)
  ├─ Propuestas y Soluciones (20%)
  ├─ Viabilidad y Impacto (15%)
  ├─ Implementación (15%)
  ├─ Presentación (10%)
  └─ Innovación (5%)

PLANTILLA 4: CÓDIGO Y PROGRAMACIÓN
  Criterios: 6 | Tipos: Proyectos tech, Scripts, Análisis de datos
  ├─ Funcionalidad (25%)
  ├─ Calidad del Código (25%)
  ├─ Documentación (15%)
  ├─ Eficiencia (15%)
  ├─ Pruebas/Testing (15%)
  └─ Presentación (5%)

PLANTILLA 5: PERSONALIZADA
  Criterios: 4-8 (definibles) | Editable completamente


════════════════════════════════════════════════════════════════════════════════
## PROTOCOLO DE RESPALDO DE DATOS
════════════════════════════════════════════════════════════════════════════════

SEMANAL (Cada viernes):
┌─────────────────────────────────────────────────────────────┐
│ □ Pestaña 2 → [📥 DESCARGAR ESTADO DE NOTAS (XLSX)]        │
│ □ Guarda archivo: "Estado-Notas-[YYYYMMDD].xlsx"           │
│ □ Ubicación: Desktop o carpeta dedicada                    │
│ □ Verifica que Excel se abra correctamente                 │
└─────────────────────────────────────────────────────────────┘

MENSUAL (Último viernes del mes):
┌─────────────────────────────────────────────────────────────┐
│ □ Exporta estado de notas (XLSX)                           │
│ □ Exporta reporte completo (TXT)                           │
│ □ Copia ambos archivos a Google Drive / OneDrive           │
│ □ Mantén 3 copias: local + nube + respaldo externo         │
│ □ Etiqueta con: "Año-Semestre-Asignatura"                  │
└─────────────────────────────────────────────────────────────┘

FIN DE SEMESTRE (Última semana de clases):
┌─────────────────────────────────────────────────────────────┐
│ □ Exporta TODO: Excel + Reportes + Análisis               │
│ □ Crea carpeta: "Archivo/2026-2-GEA1104"                  │
│ □ Guarda toda documentación de decisiones pedagógicas      │
│ □ Documenta: qué funcionó, qué mejorar                    │
│ □ Sube a Google Drive de respaldo institucional            │
│ □ Aprueba limpieza/reset si lo requiere                    │
└─────────────────────────────────────────────────────────────┘


════════════════════════════════════════════════════════════════════════════════
INTERFAZ - ESTRUCTURA VISUAL ESTÁNDAR
════════════════════════════════════════════════════════════════════════════════

┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃  🟣 LOGO DUOC                           [Menú Usuario ▼] [⚙ Config]   ┃
┣━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┫
┃              ┃                                                       ┃
┃  BARRA       ┃  ┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓         ┃
┃  LATERAL     ┃  ┃  📝 Nueva Evaluación  │ 📊 Reportes  ┃         ┃
┃  Fondo:      ┃  ┃  🔍 Brechas           │ 💡 Mejora    ┃         ┃
┃  #6B21A8     ┃  ┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛         ┃
┃              ┃                                                       ┃
┃  📝 Nueva    ┃  ╔═════════════════════════════════════════╗        ┃
┃     Eval     ┃  ║  H1: TÍTULO DE SECCIÓN                 ║        ┃
┃              ┃  ║                                         ║        ┃
┃  📊 Reportes ┃  ║  Párrafo descriptivo con instrucciones ║        ┃
┃              ┃  ║  claras de qué hacer en esta sección.  ║        ┃
┃  🔍 Brechas  ┃  ║                                         ║        ┃
┃              ┃  ║  ┌─────────────────────────────────┐  ║        ┃
┃  💡 Mejora   ┃  ║  │  Form Input / Contenido         │  ║        ┃
┃              ┃  ║  │  [componentes interactivos]     │  ║        ┃
┃  ──────────  ┃  ║  └─────────────────────────────────┘  ║        ┃
┃              ┃  ║                                         ║        ┃
┃  ⚙ Config    ┃  ║  [BOTÓN PRIMARIO]  [Botón Secundario] ║        ┃
┃              ┃  ║                                         ║        ┃
┃  🔐 Datos    ┃  ╚═════════════════════════════════════════╝        ┃
┃              ┃                                                       ┃
┃  ❓ Ayuda    ┃  [Otra sección o contenido variable]                ┃
┃              ┃                                                       ┃
┗━━━━━━━━━━━━━━┻━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
┃  Versión 1.0  │  © 2026 DUOC UC  │  Soporte: soporte@duoc.cl      ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

Responsive:
  Desktop (≥1024px): Layout completo con sidebar visible
  Tablet (768-1023px): Sidebar colapsable
  Mobile (<768px): Sidebar en hamburger menu


════════════════════════════════════════════════════════════════════════════════
## ROADMAP VERSIONES FUTURAS
════════════════════════════════════════════════════════════════════════════════

v1.0 (ACTUAL): Funcionalidad básica
├─ Evaluador de trabajos
├─ Reportabilidad
├─ Análisis de brechas
└─ Propuestas de mejora

v1.1 (Q1 2027): Mejoras UI/UX
├─ Temas claros/oscuros
├─ Más plantillas de rúbricas
├─ Búsqueda mejorada
└─ Estadísticas avanzadas

v2.0 (Q2 2027): Integración institucional
├─ API REST para SGA (Canvas, Blackboard)
├─ Encriptación de datos
├─ Sincronización nube (Google Drive, OneDrive)
├─ Múltiples docentes / instituciones
└─ Panel de administrador

v2.5 (Q4 2027): IA Avanzada
├─ Detección de plagio
├─ Análisis de similitud
├─ Recomendaciones pedagógicas mejoradas
└─ Predicción de éxito estudiantil


════════════════════════════════════════════════════════════════════════════════
CONTACTO Y SOPORTE
════════════════════════════════════════════════════════════════════════════════

PROBLEMAS TÉCNICOS:
  Contacto: IT DUOC - [email/teléfono]
  Horario: Lunes-Viernes 8:00-17:00
  Tiempo respuesta: 24 horas

PREGUNTAS PEDAGÓGICAS:
  Contacto: Dirección Académica EAN
  Email: [email]
  Horario: Lunes-Viernes 9:00-17:00

CAPACITACIÓN:
  Disponible: Sesiones presenciales (2-3 horas)
  Próximas fechas: Por confirmar
  Inscripción: A través de coordinador de asignatura

FEEDBACK Y MEJORAS:
  Formulario: [Enlace a Google Form]
  Deadline sugerido: Final de semestre
  Tus sugerencias impulsan mejoras futuras


════════════════════════════════════════════════════════════════════════════════

DOCUMENTO: Resumen Ejecutivo y Guía de Referencia Rápida
VERSIÓN: 1.0
FECHA: Diciembre 2026
ESCUELA: Administración y Negocios - DUOC UC
DESTINATARIOS: Docentes, Asistentes Docentes, Coordinadores
CLASIFICACIÓN: USO INSTITUCIONAL

════════════════════════════════════════════════════════════════════════════════
