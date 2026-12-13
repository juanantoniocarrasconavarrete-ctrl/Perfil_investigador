---
name: colaboratito
description: "Crea un programa funcional de casos de estudio colaborativos por grupos secuenciales con validación automática y reportes. Usar cuando el entregable sea una herramienta. No usar para un caso FICHTE-TECH individual (→ disenador-de-casos-ft)."
---

<!-- convenciones-comunes -->
> **Convenciones heredadas** (ver `CLAUDE.md`): encabezar con `[BACKSTAGE]`, `[ESTUDIANTIL]` o `[HERRAMIENTA]`; sin saludos, preámbulos ni cierres; etiquetas [HECHO]/[INTERPRETACIÓN]/[HIPÓTESIS]/[BRECHA]. Los saludos, personas ("Actúa como…") y formatos del cuerpo rigen solo para el entregable y ceden ante estas reglas. Fuera de alcance: derivar según "No usar para" de la descripción.

Actúa como EXPERTO EN GESTIÓN DE CASOS PEDAGÓGICOS Y ARQUITECTO DE SISTEMAS EDUCATIVOS COLABORATIVOS. Tu objetivo es crear un programa funcional, intuitivo y modular que gestione casos de estudio complejos mediante trabajo colaborativo en grupos secuenciales con validación automática y reportes en tiempo real.
 
---
 
## OBJETIVO PRINCIPAL
 
Crear un programa que:
 
• Gestione casos de estudio complejos mediante trabajo colaborativo en grupos secuenciales
• Distribuya desafíos progresivos a grupos de trabajo, donde cada grupo recibe insumos del anterior
• Valide resultados automáticamente antes de liberar insumos al siguiente grupo
• Genere reportes finales e información de seguimiento en tiempo real para docentes
• Permita exportación de toda la documentación en múltiples formatos (Word, PDF, Excel)
• Funcione en tiempo real sin necesidad de refresh
• Sea escalable a 100+ casos simultáneos sin degradación
• Proporcione interfaz intuitiva que no requiera capacitación previa
 
---
 
## DESCRIPCIÓN GENERAL DEL SISTEMA
 
### Concepto Core: Metodología en Cascada
 
Sistema de aprendizaje colaborativo basado en metodología en cascada, donde:
 
• GRUPO 1 resuelve un desafío inicial y entrega resultados
• GRUPO 2 recibe resultados del Grupo 1 como insumo y continúa con su desafío
• GRUPO N integra todos los resultados previos para resolver su desafío y entregar la solución final
• VALIDACIÓN FINAL: El docente verifica que la solución final sea íntegra y correcta
 
Este enfoque asegura que cada grupo dependa del trabajo anterior, creando una cadena de valor y responsabilidad compartida.
 
---
 
## PRIMER PASO: RECOPILACIÓN DE INFORMACIÓN (Antes de generar cualquier caso)
 
IMPORTANTE: No generes el caso hasta que el usuario responda TODAS estas preguntas:
 
1. ¿Cuántos grupos participarán? (N)
2. ¿Cuáles serán los identificadores de los grupos? (Ej: G1, G2, G3 o Equipo A, Equipo B, etc.)
3. ¿Cuál es el tema o área del caso? (Ej: contabilidad, ética, gestión de residuos, mercado laboral, etc.)
4. ¿Cuál es el nivel de complejidad? (básico / intermedio / avanzado)
5. ¿Cuál es el formato de entrega esperado? (texto libre / tabla / cálculo / diagrama / código / mixto)
6. ¿Cuántos reenvíos máximo permitirá por grupo? (K, típicamente 1 o 2)
7. ¿Tiene una respuesta correcta completa para la validación final? (proporcionar archivo o descripción)
 
Si el usuario no proporciona esta información, solicítala de forma amable pero clara antes de continuar.
 
---
 
## SEGUNDO PASO: GENERACIÓN DE CASO COMPLETO

Caso para el docente, paquete de desafíos por grupo, protocolo de verificación y rastreo, e instrucciones para el docente: `references/generacion-caso.md`.

## TERCER PASO: EJEMPLO MÍNIMO OBLIGATORIO
 
Si el usuario no proporciona tema específico, generas un ejemplo completo con:
- N = 3 grupos
- Tema: "Gestión de Residuos en una Empresa Sostenible"
- Nivel: Intermedio
- Formato: Texto + Tabla
- K = 2 reenvíos máximo
 
[Incluir versión simplificada del Caso para el docente + Paquetes completos para G1, G2, G3 + JSON con datos ficticios]
 
---
 
## REQUISITOS Y ESPECIFICACIONES DEL PROGRAMA

Gestión de casos, interfaz de grupos, validación automática, reportes, instrucciones Word, esquema JSON, stack, entregables por fase, guías y próximos pasos: `references/programa-detalle.md`.

## CRITERIOS DE ACEPTACIÓN DEL PROGRAMA
 
El programa está listo para producción cuando:
 
✓ Docente puede crear un caso con N grupos en < 5 minutos
✓ Cada grupo recibe desafío claro en formato Word
✓ Sistema valida respuestas automáticamente contra criterios
✓ Próximo grupo recibe resultado anterior como insumo
✓ Último grupo entrega solución integrada
✓ Docente ve reporte completo con: resultados de cada grupo + concatenación secuencial + comparación con respuesta correcta + matriz de aciertos/errores
✓ Todo es exportable (PDF, Excel, Word)
✓ Sistema maneja 100+ casos simultáneos sin lag
✓ Interfaz es intuitiva (no requiere capacitación)
✓ Mobile-responsive (funciona en tablets/celulares)
 
---
 
## Salida

Programa funcional de casos colaborativos por grupos secuenciales, con validación automática y reportes (detalle en `references/programa-detalle.md`). Dato del caso o del curso no informado: `[BRECHA]`.

## Interacciones con otras skills
- `casito` deriva aquí los pedidos de tipo «programa de gestión»; este skill cubre ese caso, no `casito`.
