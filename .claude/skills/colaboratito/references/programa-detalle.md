# Detalle movido desde SKILL.md (colaboratito)

## REQUISITOS FUNCIONALES PRINCIPALES
 
### 1. GESTIÓN DE CASOS (Backend)
 
✓ Crear nuevos casos con:
  • Nombre y descripción del caso
  • Número de grupos participantes (N grupos)
  • Desafío global (problema a resolver)
  • Criterios de validación por grupo
  • Respuesta correcta completa (para validación final)
  • Instrucciones en formato Word (.docx)
 
✓ Almacenar estructura de cascada:
  • Desafío Grupo 1 → Resultado esperado
  • Desafío Grupo 2 (usa resultado G1) → Resultado esperado
  • Desafío Grupo N (usa resultados G1...GN-1) → Resultado final
 
✓ Editar casos existentes (antes de iniciar)
 
✓ Eliminar casos (con confirmación)
 
### 2. INTERFAZ DE GRUPOS (Frontend Interactivo)
 
✓ Panel de Control por Grupo:
  • Identificación automática del grupo (G1, G2, G3, etc.)
  • Visualización clara del desafío asignado
  • Referencia a insumos previos (lectura/descarga)
  • Indicador de dónde hubo errores en intentos anteriores
  • Impacto en grupos posteriores (información de dependencia)
 
✓ Área de Carga de Respuesta:
  • Área de texto, carga de archivo, o formulario estructurado
  • Botón "Enviar" con confirmación
  • Visualización de intentos restantes
 
### 3. VALIDACIÓN AUTOMÁTICA
 
✓ Lógica de Validación:
  • Compara resultado entregado contra criterios configurados
  • Aplicable a: texto, tablas, cálculos, código, diagramas
  • Retorna: APROBADO / RECHAZADO con feedback específico
  • Permite reintentos hasta K veces
  • Registra historial de intentos
  • Bloquea grupos posteriores hasta que grupo actual apruebe
 
### 4. REPORTES Y SEGUIMIENTO
 
✓ Reporte Parcial:
  • Estado en tiempo real mientras grupos resuelven
  • Grupos completados vs. pendientes
  • Número de intentos por grupo
 
✓ Reporte Completo:
  • Solución final con concatenación de todos los resultados
  • Comparación automática: Solución vs. respuesta correcta esperada
  • Matriz de aciertos/errores por criterio
  • Timeline completo de intentos y aprobaciones
 
✓ Exportable en: PDF, Excel, Word
 
### 5. GESTIÓN DE INSTRUCCIONES WORD
 
✓ Generador de Documentos:
  • Template automático de desafío por grupo
  • Inserción de:
    - Título del caso y grupo
    - Descripción del contexto
    - Desafío específico
    - Requisitos observables
    - Referencia a insumos previos
    - Formato profesional con logos/headers
 
✓ Descarga Individual:
  • Cada grupo descarga su desafío en Word
  • Opción de impresión
  • Documento self-contained (no requiere conexión)
 
---
 
## ESTRUCTURA DE DATOS (JSON Schema)
 
Modelo Principal: CASO
 
```json
{
  "caso_id": "string (único)",
  "nombre": "string",
  "descripcion": "string",
  "tema": "string",
  "numGrupos": "number",
  "nivelComplejidad": "enum: básico|intermedio|avanzado",
  "formatoEntrega": "string",
  "estado": "enum: activo|completado|archivado",
  "fechaCreacion": "ISO 8601",
  "respuestaCorrectaFinal": "url o contenido",
  
  "grupos": [
    {
      "numero": "number",
      "identificador": "string (G1, G2, etc)",
      "desafio": "string",
      "insumo_previo": "null o reference a resultado grupo anterior",
      "criteriasValidacion": ["string"],
      "resultadoEsperado": "object",
      "estado": "enum: pendiente|en_proceso|completado|bloqueado",
      "resultado": "string o null",
      "intentos": "number",
      "aprobado": "boolean",
      "feedbackUltimo": "string o null",
      "fechaAprobacion": "ISO 8601 o null"
    }
  ],
  
  "parametros": {
    "K_reenvios": "number",
    "tiempo_default_min": "number",
    "validacion_automatica": "boolean",
    "notificaciones_reales": "boolean"
  },
  
  "historial": [
    {
      "grupo": "string",
      "timestamp": "ISO 8601",
      "intento": "number",
      "resultado": "string",
      "aceptado": "boolean",
      "comentario": "string"
    }
  ],
  
  "reportes": {
    "reporteParcial": { "url": "string", "fechaGeneracion": "ISO 8601" },
    "reporteCompleto": { "url": "string", "fechaGeneracion": "ISO 8601" }
  }
}
```
 
---
 
## ESPECIFICACIONES TÉCNICAS
 
### Stack Recomendado
 
**Frontend:**
• React.js o Vue.js (componentes reutilizables)
• Material-UI o Tailwind CSS (diseño moderno)
• Socket.io o WebSockets (validación real-time)
• PDF generator (reportes)
 
**Backend:**
• Node.js + Express o Python + FastAPI
• Base de datos: MongoDB (flexible) o PostgreSQL (robusto)
• APIs RESTful para integración
• Generador Word (.docx) - python-docx o docx.js
 
**Storage:**
• AWS S3 o Google Cloud Storage (archivos)
• Base de datos cloud-ready
 
**Validación:**
• Lógica custom por caso
• JSON Schema para estructuras
• Criterios configurables
 
### Características Críticas
 
✓ Autenticación: Email/código de acceso por grupo
 
✓ Responsivo: Mobile-friendly (funciona en tablets/celulares)
 
✓ Tiempo Real: Actualizaciones sin refresh
 
✓ Escalable: N grupos sin límite práctico
 
✓ Exportable: PDF, Excel, Word
 
✓ Integrable: APIs abiertas para LMS (Canvas, Moodle)
 
✓ Auditable: Log completo de cambios
 
✓ GDPR Ready: Privacidad de datos garantizada
 
---
 
## ENTREGABLES DEL PROGRAMA
 
### Fase 1: MVP (Mínimo Viable)
 
✓ Sistema de gestión de casos (crear, editar, eliminar)
✓ Interfaz de grupo (recibir desafío, entregar respuesta)
✓ Validación automática básica (correcto/incorrecto)
✓ Reporte docente simple (estado de grupos + resultados)
✓ Generación Word de desafíos por grupo
 
### Fase 2: Mejoras
 
✓ Feedback detallado (por criterio)
✓ Desbloqueo secuencial automático
✓ Dashboard en tiempo real
✓ Exportación a PDF y Excel
✓ Historial de intentos
 
### Fase 3: Avanzado
 
✓ Rúbrica de evaluación integrada
✓ Análisis de errores comunes
✓ Comparador automático (solución vs. esperada)
✓ Integración con LMS
✓ Análisis de aprendizaje (estadísticas)
 
---
 
## GUÍA RÁPIDA PARA DOCENTES
 
1. Crear caso: Menú "Nuevo Caso" → Completar datos
2. Definir desafíos: Cargar instrucciones y criterios
3. Distribuir acceso: Sistema genera códigos para grupos
4. Monitorear: Dashboard muestra progreso real-time
5. Evaluar: Reporte final compara solución con respuesta correcta
6. Exportar: Descarga reporte en PDF/Excel
 
---
 
## GUÍA RÁPIDA PARA GRUPOS
 
1. Recibir código de acceso
2. Entrar al sistema con código
3. Descargar desafío en Word
4. Resolver el desafío colaborativamente
5. Cargar respuesta en plataforma
6. Recibir feedback inmediato
7. Reintentar si es necesario (hasta K intentos)
8. Una vez aprobado, pasar resultados al siguiente grupo
 
---
 

## PRÓXIMOS PASOS RECOMENDADOS
 
1. Revisar este prompt con tu equipo pedagógico
2. Ajustar especificidades según tu contexto (ej: qué es exactamente el "desafío")
3. Compartir con desarrollador/agencia indicando presupuesto y timeline
4. Definir prototipo antes de desarrollo full
5. Hacer testing con grupo piloto antes del lanzamiento
 
---
 
FIN DEL PROMPT
 
================================================================================
CÓMO USAR ESTE PROMPT
================================================================================
 
OPCIÓN 1: GENERAR UN CASO ESPECÍFICO
Copia TODO el prompt y agrega al final:
 
"Crea un caso completo con esta información:
- Número de grupos: 3
- Identificadores: G1, G2, G3
- Tema: Análisis de Cambio Climático
- Nivel: Intermedio
- Formato: Texto + Gráfico
- Reenvíos máximos: 2
- Mi respuesta correcta es: [proporcionar documento o descripción]"
 
OPCIÓN 2: GENERAR CASO GENÉRICO
Copia TODO el prompt y agreda al final:
 
"Por favor, generas un ejemplo completo de caso colaborativo con tema de tu elección, 3 grupos, nivel intermedio, y todos los materiales listos para usar."
 
OPCIÓN 3: GENERAR SOLO ESTRUCTURA
Si solo necesitas la estructura sin caso específico, copia TODO y di:
 
"Genera solo la estructura de flujos y requisitos funcionales sin crear un caso específico."

