# Dataset de FloorPlanCAD

**Decisión:** el dataset YOLO (`datasets/floor-plan-cad-yolo`) tiene 31 clases: las 30 anteriores más column. Las paredes siguen el criterio de BLD-AR (`docs/COLUMNAS.md`, `docs/PAREDES.md`), y se sacan los planos a los que les falta al menos un 25 % de pared por muros sin etiquetar.

## Split

| | train | val | test |
|---|---:|---:|---:|
| Planos | 11 989 | 1 491 | 1 495 |
| Sacados por muros sin etiquetar | 542 | 75 | 71 |

- Es el mismo split de antes (semilla 42, 80/10/10 sobre los 15 663 planos), sin los planos sacados: ningún plano cambió de split.
- Las corridas `00-YOLO26m-SEG-1024` a `04-YOLO26m-SEG-640` usaron el dataset anterior: 1 566 planos de test, 30 clases y paredes cortadas en los encuentros.

## Instancias por clase
"Antes" es el dataset de las corridas 00 a 04. "Test antes" coincide con las instancias que informa `model.val` en esas corridas.

| Clase | train antes | train ahora | test antes | test ahora |
|---|---:|---:|---:|---:|
| TV_cabinet | 977 | 926 | 133 | 121 |
| airconditioner | 2 019 | 1 927 | 258 | 248 |
| bath | 1 573 | 1 532 | 185 | 183 |
| bath_tub | 638 | 633 | 70 | 70 |
| bay_window | 392 | 383 | 40 | 40 |
| bed | 2 511 | 2 395 | 262 | 237 |
| bedside_cupboard | 5 200 | 4 934 | 685 | 630 |
| blind_window | 809 | 780 | 128 | 122 |
| chair | 7 227 | 6 785 | 938 | 874 |
| column | — | 18 608 | — | 2 142 |
| curtwall | 3 330 | 3 096 | 405 | 385 |
| double_door | 9 926 | 9 505 | 1 230 | 1 168 |
| elevator | 315 | 315 | 19 | 19 |
| escalator | 281 | 274 | 47 | 43 |
| gas_stove | 1 211 | 1 192 | 160 | 156 |
| opening_symbol | 793 | 736 | 106 | 97 |
| railing | 5 123 | 4 966 | 661 | 574 |
| refrigerator | 1 013 | 986 | 144 | 138 |
| single_door | 18 700 | 18 073 | 2 259 | 2 176 |
| sink | 6 685 | 6 438 | 899 | 862 |
| sliding_door | 4 377 | 4 289 | 620 | 605 |
| sofa | 2 017 | 1 947 | 252 | 241 |
| squat_toilet | 1 977 | 1 859 | 280 | 270 |
| stair | 10 489 | 9 882 | 1 403 | 1 310 |
| table | 3 677 | 3 402 | 457 | 424 |
| toilet | 4 087 | 3 967 | 487 | 469 |
| urinal | 1 456 | 1 444 | 177 | 175 |
| wall | 113 038 | 61 071 | 14 040 | 7 257 |
| wardrobe | 1 379 | 1 318 | 193 | 181 |
| washing_machine | 1 061 | 1 034 | 126 | 121 |
| window | 13 165 | 12 709 | 1 543 | 1 473 |

- wall baja a casi la mitad porque las L y T quedan en un solo polígono; el área de pared es la misma, menos la de las columnas.
- column es nueva: 18 608 instancias en train y 2 142 en test.
- El resto de las clases baja entre 0 y 13 % por los planos sacados.
