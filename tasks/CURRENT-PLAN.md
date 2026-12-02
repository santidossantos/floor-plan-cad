# Plan: svg-paredes-como-bldar

**Objetivo:** que wall en FloorPlanCAD siga la lógica de BLD-AR: donde hay columna no hay pared, y las paredes se cortan en las columnas y en las aberturas. Hoy se cortan con el criterio de pared pasante y dejan las columnas adentro (`docs/PAREDES.md`).

## Decisiones
- Las columnas son las de `ColumnDetector` (`docs/COLUMNAS.md`).
- Para comparar, se mide lo mismo en los dos conjuntos con el mismo script, sobre las etiquetas LabelMe: las de BLD-AR y las que genera `floorplancad_to_labelme.py` en una muestra de FloorPlanCAD.
- El criterio de corte se propone al usuario antes de implementarlo.

## Pasos
- [x] Comparar cómo cortan las paredes los dos conjuntos: dónde termina cada pared, cuántas columnas toca y cuántas tienen L o T
- [x] Proponer al usuario el criterio de corte
- [x] Implementar el criterio aprobado
- [x] Comparar visualmente las paredes antes y después sobre una muestra de planos, y repetir las medidas del primer paso
- [x] Actualizar `docs/PAREDES.md`
- [ ] Aprobación del script resultante por el usuario.
