# Columnas (column)

**Decisión:** `floorplancad_to_labelme.py` etiqueta column en FloorPlanCAD como lo hace BLD-AR: un polígono por columna. FloorPlanCAD no tiene semantic-id de columna, así que se toman de las capas CAD de columnas.

## Cómo se dibujan
- **FloorPlanCAD:** cada columna son 4 paths de un segmento, sin relleno, en una capa CAD de columnas: `COLUMN` en 4 413 planos, y también `结-柱-线`, `COLU`, `构造柱`, `S-COLS`, etc. Hay 100 capas así, en 10 543 de los 15 663 planos. Las capas de rayado (`COLU_HATCH`, `填充`…) repiten el contorno con rayado cruzado.
- **BLD-AR:** `column` tiene 668 instancias en 35 de los 58 planos, unas 19 por plano. Son 658 rectángulos de 4 puntos y 5 círculos. En la imagen aparecen rayadas en diagonal, vacías o casi invisibles.

## Criterio de detección en FloorPlanCAD

| | Criterio |
|---|---|
| Capas | Nombre de capa sin el prefijo de referencia externa (lo que sigue al último `$0$`) que contenga `col`, `colu`, `cols` o `column` como palabra, o `柱`, o que sea `GZ` o `GZZ` (构造柱 en pinyin). También se leen las capas de rayado |
| Excluidas | `柱网` (grilla de ejes), `柱饰` (decoración), `不可见`, `虚线` y `DASH` (líneas ocultas o punteadas), `文字` y `TEXT` (textos), `卷帘` (cortina enrollable) |
| Forma | Cada cara cerrada que forman las líneas de la capa, con el borde del plano para cerrar las cortadas. Tiene que ser rectangular (≥ 95 % del área de su rectángulo mínimo) o redonda (circularidad ≥ 0.85) |
| Tamaño | Respecto del espesor de muro del plano (t): lado corto ≥ 0.5 t, lado largo ≤ 6 t y relación entre lados ≤ 3. Deja afuera las celdas del rayado, los tramos de muro y las columnas octogonales muy grandes |
| Duplicados | Si dos caras se superponen en más del 80 % de la más chica, queda la más grande: el contorno y su rayado, o una columna dibujada con doble línea |
| Se incluyen | Las columnas chicas (构造柱, ~1 t), las que no tocan ninguna pared, las cortadas por el borde y las que tienen semantic-id de pared |
| Polígono | El contorno de la cara: 4 puntos si es rectangular, como en BLD-AR |

## Cantidades en FloorPlanCAD

| Carpeta | Planos | Con columnas | Columnas | Por plano con columnas |
|---|---:|---:|---:|---:|
| train-00 | 3 760 | 1 964 (52 %) | 4 057 | 2.1 |
| train-01 | 6 401 | 3 703 (58 %) | 10 708 | 2.9 |
| test-00 | 5 502 | 3 281 (60 %) | 9 802 | 3.0 |
| Total | 15 663 | 8 948 (57 %) | 24 567 | 2.7 |

## Comparación con BLD-AR
La forma y el tamaño de FloorPlanCAD salen de una muestra de 2 000 planos.

| | FloorPlanCAD | BLD-AR |
|---|---:|---:|
| Planos con columnas | 57 % | 35 de 58 |
| Columnas por plano con columnas | 2.7 | 19 |
| Tamaño en la imagen (mediana) | 50 × 50 px | 26 × 45 px |
| Lado corto / espesor del muro (mediana) | 2.0 | 1.3 |
| Lado largo / espesor del muro (mediana) | 2.0 | 2.4 |
| Cuadradas (relación entre lados ≤ 1.1) | 68 % | 13 % |
| Atravesadas por líneas de pared | 30 % | — |
| Con semantic-id de pared | 8 % | — |
| Cortadas por el borde del plano | 13 % | — |

- En los dos conjuntos el tamaño en píxeles es parecido, pero la forma no: en FloorPlanCAD casi todas son cuadradas, y en BLD-AR, alargadas.
- El espesor del muro se mide distinto en cada conjunto: en FloorPlanCAD con `estimate_wall_thickness`, y en BLD-AR como la mediana del lado corto de las paredes de 4 puntos. Por eso las proporciones son solo orientativas.
- Revisión visual: de 18 columnas tomadas al azar, las 18 son columnas reales.

## Cómo se maneja column en el proyecto
- **Paredes:** donde hay columna no hay pared, y las paredes se cortan en las columnas, como en BLD-AR. Ahí las paredes cubren solo el 3 % del área de las columnas, y el 91 % de los contactos entre pared y columna son en el extremo de la pared. Se aplica en `floorplancad_to_labelme.py` y se documenta en `docs/PAREDES.md`.
- **Dataset:** column se suma a `CLASSES` de `floorplancad_labeled_to_yolo.py`, que pasa a 31 clases, y se regeneran los datasets LabelMe y YOLO.
- **Entrenamiento:** la corrida `05-YOLO26l-SEG-1024-COLUMN` repite la configuración de `01-YOLO26l-SEG-1024` con el dataset nuevo.
- **Evaluación:** column deja de ser zona ignorada en BLD-AR y pasa a ser la séptima clase del `CLASS_MAP` de `evaluate_bldar.ipynb`. Hasta entonces, `docs/MAPEO_CLASES.md` la deja como excluida.

## Limitaciones
- En los planos sin capa de columnas no se etiquetan columnas. Buscarlas solo por la forma traía grillas de ejes, pisos, muebles y caños.
- Una columna que toca un muro de corte en la misma capa forma con él una cara que no es rectangular, y se pierde.
- Las columnas rayadas que no tienen contorno en otra capa quedan partidas por el rayado y se pierden (≈ 0.5 %).
