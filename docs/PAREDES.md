# Paredes (wall)

**Decisión:** las paredes siguen la lógica de BLD-AR. Donde hay columna no hay pared: se resta el área de las columnas de `docs/COLUMNAS.md`. Cada pared se corta solo en las columnas, las aberturas y el borde del plano, y las L y T quedan en un mismo polígono. Reemplaza al criterio de "pared pasante", que cortaba en los encuentros entre paredes. Solo se usan elementos con semantic-id 1 (se quitó el respaldo por capa de Inkscape).

## Hallazgos
- FloorPlanCAD dibuja cada pared con sus dos caras y los cierres, sin relleno y sin instance-id (siempre -1). Cada path es un solo segmento.
- Espesor típico: 2 unidades (viewBox de 100); va de 1 a 6 según la escala del plano.
- El 86 % de los planos son recortes: las paredes llegan al borde del viewBox, que se usa para cerrarlas.
- BLD-AR anota la pared rellena y la corta en columnas y aberturas; las L y T quedan en un mismo polígono.
- El respaldo por capa (capas con "WALL" o "墙体" sin semantic-id) aportaba el 27 % de los elementos y traía parquet, rayados y columnas.

## Comparación con BLD-AR
Planos con columnas: los 34 de BLD-AR que también tienen paredes, y 1 000 de una muestra de 2 000 planos de FloorPlanCAD. El mismo script mide los dos conjuntos. Un extremo es un lado corto de la pared (0.3 a 2 espesores) entre dos esquinas rectas.

| | BLD-AR | FloorPlanCAD antes (pared pasante) | FloorPlanCAD ahora |
|---|---:|---:|---:|
| Paredes por plano | 23.1 | 9.5 | 6.2 |
| Extremos contra una columna | 45 % | 10 % | 24 % |
| Extremos contra una abertura | 23 % | 23 % | 26 % |
| Extremos contra otra pared | 4 % | 22 % | 5 % |
| Extremos contra el borde del recorte | — | 18 % | 20 % |
| Paredes entre 2 columnas | 37 % | 2 % | 13 % |
| Paredes entre una columna y una abertura | 23 % | 6 % | 17 % |
| Paredes que tocan 2 columnas o más | 40 % | 6 % | 12 % |
| Paredes de 4 vértices | 55 % | 72 % | 57 % |
| Paredes de 9 vértices o más (L, T, U) | 24 % | 5 % | 21 % |
| Área de columna tapada por pared (mediana) | 4 % | 49 % | 0 % |

- BLD-AR tiene más paredes que terminan en columnas porque sus planos tienen muchas más columnas: 19 por plano, contra 2.7 en FloorPlanCAD.
- El 4 % de BLD-AR es la superposición del borde dibujado a mano, no pared sobre la columna.

![Paredes de FloorPlanCAD antes y ahora](img/paredes_antes_despues.png)

Cuatro planos de FloorPlanCAD con cada pared de un color y las columnas con borde negro: a la izquierda, con el criterio de pared pasante; a la derecha, el actual. En `test-00/1004-0016`, las 2 paredes que atravesaban columnas quedan en 8, cada una entre 2 columnas.

## Limitaciones
- Se pierden las paredes dibujadas con una sola línea (~2 % de la longitud).
- Paredes más gruesas que ~1.2 veces el espesor del plano (~1.4 % de la longitud) pueden perderse.
- En los planos sin capa de columnas, las columnas quedan como parte de la pared y la pared no se corta ahí (`docs/COLUMNAS.md`). Los ductos angostos entre paredes también quedan como pared.
- Las T entre muros de distinto espesor no se cortan; en BLD-AR, solo el 4 % de los extremos dan contra otra pared.
- Una habitación cerrada sin aberturas forma una pared con agujero, y LabelMe y YOLO no admiten agujeros. `split_holes` la parte con un corte vertical (≈ 4 % de las paredes).
