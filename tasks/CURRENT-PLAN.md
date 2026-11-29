# Plan: svg-columnas

**Objetivo:** etiquetar column en FloorPlanCAD como en BLD-AR: un rectángulo por columna. FloorPlanCAD no tiene semantic-id de columna; cada columna son 4 paths de un segmento en una capa CAD de columnas.

## Decisiones
- Solo se agrega column a `scripts/conversion/floorplancad_to_labelme.py`. El corte de paredes en columnas queda para `svg-paredes-como-bldar`, y agregar column a `CLASSES`, para `regenerar-datasets-columnas`.
- El análisis se hace con scripts de un solo uso en el scratchpad, sin cambiar los datasets.
- El criterio de detección aprobado y cómo se maneja column en el proyecto están en `docs/COLUMNAS.md`.

## Pasos
- [x] Medir en los SVG las capas de columnas, las que hay que excluir y las columnas etiquetadas como wall
- [x] Comparar con las columnas de BLD-AR la forma, el tamaño respecto del espesor del muro y cómo se ven en la imagen
- [x] Proponer al usuario el criterio de detección
- [x] Documentar en `docs/COLUMNAS.md` el criterio y cómo se maneja column en el proyecto
- [x] Implementar el criterio aprobado
- [x] Comparar visualmente las columnas detectadas sobre una muestra de planos
- [x] Completar en `docs/COLUMNAS.md` la cantidad de columnas de cada conjunto
- [ ] Aprobación del script resultante por el usuario.
