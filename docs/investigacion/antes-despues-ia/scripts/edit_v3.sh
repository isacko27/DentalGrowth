#!/bin/bash
# Montaje de la v3 (plano único Seedance 2.5 1080p). Requiere: ffmpeg, python3, Pillow (para cards.py).
# 1) cierre y marca de agua:   python3 cards.py <carpeta_salida>
# 2) aceleración suave de momentos muertos (zonas en retime.py, tiempos del clip ORIGINAL):
python3 retime.py final1080.mp4 body_rt.mp4 map.json      # -> 10,1 s, 30 fps, + map.json (tiempo original -> tiempo editado)
# 3) cola de 3,4 s con zoom en curva S + cierre + marca de agua:
./finish.sh body_rt.mp4 x.mp4 3.4                          # imprime la ruta del video sin audio (dur=13,5)
# 4) sonido: eventos en tiempo ORIGINAL, se trasladan solos con map.json:
python3 mix3.py map.json 13.5 sfx3.wav
# 5) unir:
ffmpeg -y -i <video_de_finish> -i sfx3.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart v3.mp4
