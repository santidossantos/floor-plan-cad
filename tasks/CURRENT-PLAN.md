# Plan: inferencia-binder1552

**Objetivo:** ver qué detecta el modelo en planos reales de hospitales: inferencia sin métricas sobre 20 láminas de `datasets/Binder1552.pdf`, cortadas en tiles de 1024 px.

## Decisiones
- 20 láminas (páginas del PDF) con mobiliario, de 8 hospitales; la lista y la escala de cada una van dentro del script de conversión.
- Camas de hospital: solo la p1 (Borda, sala 14) las tiene dibujadas; en el resto del PDF las habitaciones están vacías o solo tienen el número de cama escrito.
- Resolución por escala real y no por grosor de muro: en las láminas de escala chica los muros se dibujan más gruesos que su tamaño real, y con muros de 18 px las puertas quedarían de ~30 px.
- El script de conversión guarda tiles fijos de 1024 px, sin solapamiento, y el notebook infiere cada tile por separado, sin SAHI: se ven bien los objetos chicos, pero no se unen los cortados entre tiles.

## Pasos
- [x] Seleccionar del PDF 20 láminas, plantas de hospitales con mobiliario y, si hay, camas de hospital, sin cortes
- [x] Preseleccionar por el texto del rótulo y revisar miniaturas; la lista aprobada va dentro del script de conversión
- [x] Elegir la resolución de cada lámina para que quede a 1 cm por píxel (dpi = 2.54 × escala): escala del rótulo verificada con una puerta, o de la puerta
- [x] Crear el script de conversión del PDF a tiles de 1024 px (`scripts/conversion/binder1552_to_tiles.py`)
- [x] Descartar en el script los tiles en blanco
- [x] Probar el script de conversión localmente con pocas láminas
- [x] Crear el notebook de inferencia en `scripts/evaluation/`, con la corrida `01-YOLO26l-SEG-1024` (`infer_binder1552.ipynb`)
- [x] En el notebook, mostrar tile y predicción lado a lado; mostrar uno y guardar todos en un .zip
- [ ] El usuario copia los tiles al servidor y corre el notebook
- [ ] Documentar en `docs/BINDER1552.md` qué es el PDF, el criterio de selección y la resolución elegida
- [ ] Aprobación del script resultante por el usuario.
