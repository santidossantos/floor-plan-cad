# Plan: regenerar-datasets-columnas

**Objetivo:** regenerar los datasets LabelMe y YOLO con column, las paredes cortadas como en BLD-AR y sin los planos con ≥ 25 % de pared faltante (`docs/COLUMNAS.md`, `docs/PAREDES.md`).

## Decisiones
- column se agrega a `CLASSES` en orden alfabético, entre chair y curtwall. Cambian los ids de las clases siguientes, pero el dataset y el entrenamiento se rehacen enteros.
- La medida de pared faltante pasa a `floorplancad_to_labelme.py`: cada JSON lleva el flag `muros_sin_etiquetar`, que es verdadero con ≥ 25 % de pared faltante. `floorplancad_labeled_to_yolo.py` saca esos planos después de armar el split. Así no hace falta otro script ni una lista aparte.
- Las instancias por clase, antes y después, se documentan en `docs/DATASET.md` (nuevo).
- La regeneración corre en esta máquina: es conversión de datos, no entrenamiento ni evaluación.

## Pasos
- [x] Agregar column a `CLASSES`
- [x] Pasar la medida de pared faltante a `floorplancad_to_labelme.py` y sacar esos planos en `floorplancad_labeled_to_yolo.py` después del split
- [x] Probar los dos scripts con pocos planos
- [x] Regenerar los LabelMe de train-00, train-01 y test-00, y el dataset YOLO
- [x] Comprobar que el split es el mismo sin los planos sacados y contar las instancias por clase, antes y después
- [ ] El usuario sube el dataset al servidor
- [x] Actualizar `README.md`
- [ ] Aprobación del script resultante por el usuario.
