# Plan: inferencia-binder1552

**Objetivo:** ver qué detecta el modelo en planos reales de hospitales: inferencia sin métricas sobre 97 imágenes de `datasets/Binder1552.pdf`, cortadas en tiles de 1024 px.

## Decisiones
- Se eligen 97 láminas (páginas del PDF); cada una se corta en varios tiles. Eran 100: se sacaron 6 repetidas (mismo plano con otra instalación) y 2 sin puertas para medir la escala, y solo 5 candidatas tenían contenido nuevo.
- Se priorizan las láminas con mobiliario.
- Se dejan las 11 láminas carta a ~1:650–1:825: con 1 cm por píxel sus líneas quedan de 6–8 px, mucho más gruesas que en FloorPlanCAD.
- Resolución por escala real y no por grosor de muro: en las láminas de escala chica los muros se dibujan más gruesos que su tamaño real, y con muros de 18 px las puertas quedarían de ~30 px.
- El script de conversión guarda tiles fijos de 1024 px y el notebook infiere cada tile por separado, sin SAHI: se ven bien los objetos chicos, pero no se unen los cortados entre tiles.

## Pasos
- [x] Seleccionar del PDF 100 imágenes, preferentemente plantas con mobiliario y de hospitales, sin cortes
- [x] Preseleccionar por el texto del rótulo y revisar miniaturas; guardar la lista aprobada en `scripts/conversion/binder1552_pages.csv`
- [x] Elegir la resolución de cada lámina para que quede a 1 cm por píxel (dpi = 2.54 × escala): escala del rótulo verificada con una puerta, o de la puerta
- [x] Crear el script de conversión del PDF a tiles de 1024 px (`scripts/conversion/binder1552_to_tiles.py`)
- [ ] Definir el solapamiento entre tiles y descartar los tiles en blanco o con solo rótulo o márgenes
- [ ] Probar el script de conversión localmente con pocas láminas
- [ ] Crear el notebook de inferencia en `scripts/evaluation/`, con la corrida `01-YOLO26l-SEG-1024`
- [ ] En el notebook, mostrar tile y predicción lado a lado; mostrar uno y guardar todos en un .zip
- [ ] El usuario copia los tiles al servidor y corre el notebook
- [ ] Documentar en `docs/BINDER1552.md` qué es el PDF, el criterio de selección y la resolución elegida
- [ ] Aprobación del script resultante por el usuario.
