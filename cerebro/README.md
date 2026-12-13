# Bóveda Obsidian — segundo cerebro

Flujo de sincronización (ruta Git):
1. Obsidian: abrir `cerebro/` como bóveda (clonar el repo; opcional plugin *Obsidian Git* con pull/push automático).
2. Dejar material fuente en `entradas/` (no se versiona su contenido; ver `.gitignore`).
3. En Claude Code: pedir «procesa las entradas» → skill `segundo-cerebro` escribe en `cerebro/resumenes/` y actualiza `INDEX.md`.
4. Obsidian: `git pull` para ver las notas nuevas.

Privacidad: no subir datos reales de estudiantes ni informes al repositorio.
