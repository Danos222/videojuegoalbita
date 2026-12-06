# v18 — Ritmo y tamaño de ventana

Base: DaniTeQuiero-Ritmo-v17.zip, preservado intacto.

- Duración programada de acercamiento y entrada al chat: 5,0 → 5,9 s.
- Desde Salir hasta el menú: 15,0 → 17,4 s (aprox. 16 % más de tiempo). Se mantienen las curvas de movimiento, geometrías, sonidos sincronizados y 23 mensajes originales; no se cambia la velocidad de lectura del chat.
- Escenario 16:9 adaptativo, hasta 2100 px de ancho, con espacio reservado para cabecera y pie. No activa pantalla completa. Escala visual de paneles, retratos, botones, HUD y conversación aumentada; móvil conserva sus estilos anteriores.
- En Chromium, el reloj de prueba registró 6,1 s antes del chat, 50,7 s de chat y 17,9 s después del chat; los 23 mensajes y el menú se verificaron con renderer simulado. No se pudo comprobar la reproducción real de WebGL 2.
- Mediciones de escritorio: 1920×1080: 1120→1760 px; 2560×1440: 1120→2100 px; 1366×768: 1120→1205 px; 1280×720: 1120→1120 px. La altura disponible limita el ancho para no recortar el juego. Móvil: estilos originales, sin cambios.
- HTML autónomo regenerado y caché v18 actualizada. El código de juego 2D y las mallas se mantienen sin cambios.
