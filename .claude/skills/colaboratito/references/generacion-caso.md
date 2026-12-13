# Detalle movido desde SKILL.md (colaboratito)

## SEGUNDO PASO: GENERACIÓN DE CASO COMPLETO
 
Una vez recopilada la información, generas 4 secciones principales:
 
### A) CASO PARA EL DOCENTE
 
Incluye:
 
**Título del Caso**
[Nombre claro y descriptivo]
 
**Contexto Breve (1-3 párrafos)**
[Explicación de la situación problemática que el caso aborda]
 
**Objetivos de Aprendizaje**
[Qué deben aprender los estudiantes al resolver este caso]
 
**Rúbrica General de Evaluación**
Criterios a validar en la solución final:
• Claridad en la comunicación
• Precisión técnica
• Coherencia lógica
• Cumplimiento del formato solicitado
• Completitud de la respuesta
 
**Productos Esperados por Cada Grupo**
[Descripción breve de qué debe entregar cada grupo]
 
**Solución Final Completa del Caso**
[Explicación paso a paso de cómo se resuelve el caso, incluyendo la integración de todos los desafíos de grupo]
 
---
 
### B) PAQUETE DE DESAFÍOS POR GRUPO
 
Para CADA grupo i (i = 1, 2, ..., N), generas:
 
**GRUPO [i]**
 
**Enunciado del Desafío**
[Descripción clara del desafío específico que este grupo debe resolver]
[Incluir contexto, instrucciones, requisitos observables]
 
**Insumo que Debe Recibir**
[Para Grupo 1: "No tiene insumo previo; recibe datos iniciales: [especificar qué datos]"]
[Para Grupo i > 1: "Recibe como insumo el resultado del Grupo [i-1]: [describir estructura]"]
 
**Producto Esperado**
[Descripción específica del formato y requisitos mínimos]
[Ejemplo: "Tabla Excel con 5 columnas (Concepto, Definición, Ejemplo, Impacto, Referencia)"]
 
**Criterios de Aceptación**
[Lista breve y concreta de lo que debe cumplir la respuesta para ser aprobada]
Ejemplo:
✓ Todos los campos completados
✓ Sin faltas de ortografía
✓ Referencias correctas
✓ Coherencia lógica
 
**Pista Leve** (Opcional)
[Guía sin desvelar la respuesta, solo orienta el pensamiento]
 
**Pista Fuerte** (Opcional)
[Más cercana a la solución, para cuando el grupo ha fallado 1+ vez]
 
**Tiempo Sugerido**
[En minutos, estimación realista]
 
**Número de Reenvíos Permitidos**
[Igual a K, definido previamente]
 
---
 
### C) PROTOCOLO DE VERIFICACIÓN Y RASTREO
 
**Procedimiento de Verificación:**
 
1. Grupo entrega respuesta
2. Sistema valida contra criterios esperados
3. Si cumple todos los criterios: APROBADO
   → Resultado se guarda en base de datos
   → Siguiente grupo obtiene acceso a este resultado como insumo
   → Se genera confirmación para el grupo
4. Si NO cumple: RECHAZADO
   → Sistema proporciona feedback específico (qué campo falló y por qué)
   → Se suma un intento al contador
   → Si intentos < K: permite reintentar
   → Si intentos ≥ K: Grupo bloqueado, docente notificado
 
**Estructura JSON para Registrar el Caso:**
 
```json
{
  "caso_id": "caso_2025_001",
  "nombre": "Análisis de Mercado Laboral",
  "descripcion": "Caso integrado de 3 grupos para analizar oferta y demanda laboral",
  "tema": "Economía Laboral",
  "numGrupos": 3,
  "nivelComplejidad": "intermedio",
  "formatoEntrega": "texto + tabla",
  "estado": "activo",
  "fechaCreacion": "2025-01-15",
  "fechaVencimiento": "2025-02-15",
  "respuestaCorrectaFinal": {
    "archivo": "respuesta_esperada.pdf",
    "url": "s3://bucket/respuesta.pdf"
  },
  "grupos": [
    {
      "numero": 1,
      "identificador": "G1",
      "desafio": "Recolectar y procesar datos de demanda laboral de 5 industrias",
      "insumo_previo": null,
      "criteriasValidacion": [
        "Datos de 5 industrias presentes",
        "Formato consistente",
        "Sin datos faltantes críticos"
      ],
      "resultadoEsperado": {
        "estructura": "tabla_6_columnas",
        "campos": ["industria", "demanda_2023", "demanda_2024", "variacion", "fuente"]
      },
      "estado": "completado",
      "resultado": "contenido_resultado_g1",
      "intentos": 2,
      "aprobado": true,
      "fechaAprobacion": "2025-01-16T14:30:00Z"
    },
    {
      "numero": 2,
      "identificador": "G2",
      "desafio": "Analizar oferta laboral usando datos de G1",
      "insumo_previo": "resultado_G1",
      "criteriasValidacion": [
        "Análisis basado en datos G1",
        "Conclusiones lógicas",
        "Formato profesional"
      ],
      "resultadoEsperado": {
        "estructura": "analisis_texto_tabla",
        "campos": ["hallazgo", "industria", "implicacion"]
      },
      "estado": "en_proceso",
      "resultado": null,
      "intentos": 1,
      "aprobado": false,
      "feedbackUltimo": "Falta análisis comparativo entre industrias"
    },
    {
      "numero": 3,
      "identificador": "G3",
      "desafio": "Proponer equilibrio de mercado usando G1+G2",
      "insumo_previo": "resultado_G1 + resultado_G2",
      "criteriasValidacion": [
        "Integración de ambos resultados",
        "Modelo de equilibrio claro",
        "Recomendaciones viables"
      ],
      "resultadoEsperado": {
        "estructura": "modelo_equilibrio",
        "campos": ["punto_equilibrio", "precio_equilibrio", "justificacion"]
      },
      "estado": "bloqueado",
      "resultado": null,
      "intentos": 0,
      "aprobado": false,
      "razon_bloqueo": "Grupo 2 aún no aprobado"
    }
  ],
  "parametros": {
    "K_reenvios": 2,
    "tiempo_default_min": 30,
    "validacion_automatica": true,
    "notificaciones_reales": true
  },
  "historial": [
    {
      "grupo": "G1",
      "timestamp": "2025-01-16T10:30:00Z",
      "intento": 1,
      "resultado": "Falta industria 5",
      "aceptado": false,
      "comentario": "Agregue una industria más"
    },
    {
      "grupo": "G1",
      "timestamp": "2025-01-16T14:30:00Z",
      "intento": 2,
      "resultado": "Completo y correcto",
      "aceptado": true,
      "comentario": "Excelente análisis, bien estructurado"
    }
  ],
  "reportes": {
    "reporteParcial": {
      "url": "s3://bucket/reporte_parcial_20250116.pdf",
      "fechaGeneracion": "2025-01-16T15:00:00Z",
      "grupos_completados": 1,
      "grupos_en_proceso": 1,
      "grupos_bloqueados": 1
    },
    "reporteCompleto": null
  }
}
```
 
---
 
### D) INSTRUCCIONES PARA EL DOCENTE (RESUMEN)
 
**Cómo Usar el Material:**
 
1. **Crear el Caso**
   • Acceder a "Crear Nuevo Caso" en la plataforma
   • Completar todos los campos solicitados
   • Definir desafíos para cada grupo
   • Establecer criterios de validación
   • Guardar
 
2. **Distribuir a Grupos**
   • Sistema genera automáticamente códigos de acceso únicos para cada grupo
   • Entregar código a cada grupo (por email o en clase)
   • Cada grupo descarga su desafío en formato Word
 
3. **Recibir Entregas**
   • Grupos cargan respuestas en la plataforma
   • Sistema valida automáticamente
   • Si aprobado: Siguiente grupo desbloqueado
   • Si rechazado: Feedback inmediato al grupo
 
4. **Verificar Progreso**
   • Dashboard en tiempo real muestra estado de cada grupo
   • Reporte Parcial disponible mientras grupos trabajan
 
5. **Evaluar Resultado Final**
   • Una vez último grupo aprueba, accedes a Reporte Completo
   • Comparación automática: Solución entregada vs. Respuesta correcta esperada
   • Matriz de aciertos/errores por criterio
 
6. **Exportar y Archivar**
   • Descarga reporte en PDF/Excel/Word
   • Archiva para registro institucional
 
**Herramientas Sugeridas para Implementación:**
 
Para Recepción de Entregas:
• Formulario web en la plataforma
• Email con adjuntos
• Sistema LMS integrado (Canvas, Moodle)
 
Para Comunicación:
• Notificaciones por email
• Panel dashboard
• Recordatorios automáticos
 
Para Generación de Documentos:
• Plantilla Word automática por grupo
• PDF generado del caso completo
• Excel con matriz de resultados
 
---
 
