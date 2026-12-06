# Revisión del personaje y de las animaciones 3D

Base: DaniTeQuiero-main(1).zip. Referencia artística: imagen «Dormitorio nocturno, joven con smartphone.webp». La imagen es un objetivo visual y no una malla 3D. No se ha utilizado como fondo o sustituto de la introducción.

## Cambios
- `modelos/personaje-cabeza-estudio.glb` y `src/character-head.js`: geometría craneal revisada, mandíbula y proporciones reajustadas, suavizado lateral y del cráneo, normales continuas, pelo rapado integrado sobre la superficie de la cabeza sin una segunda cubierta visible. Se conservan los mapas faciales y los dos morfos de parpadeo. Scripts de migración `refine_head.py` y `refine_scalp.py` incluidos, de una sola ejecución sobre sus respectivas versiones de entrada; no es necesario ejecutarlos para jugar.
- `assets/character-skin.jpg`: textura de pelo corto integrada sobre la superficie real y transición progresiva de la línea del cabello. El GLB y el recurso embebido son idénticos.
- `src/scene3d.js`: cuello más corto (pivote de la cabeza 0,022 unidades más bajo que la base original), nuevo anclaje muestreado de la superficie craneal y contorno cervical; pelvis redondeada y manos/antebrazos de superficie continua, reutilizados de la edición de humanización; móvil ligeramente elevado; cambios en balanceo, postura al levantarse, giro, pasos hacia atrás, sentarse y acercamiento al escritorio. Silla aparcada más lejos de la ruta, asiento y separación de reposabrazos algo más anchos, brazos ajustados para evitar las penetraciones detectadas. Interpolación suave de las cámaras en los desplazamientos. Se mantiene la secuencia completa de la conversación y la entrada al juego 2D.
- `src/webgl3d.js`: mapa de sombras 2048 y sesgo de profundidad adaptado al ángulo; luz ambiental suavizada. Esto reduce artefactos de sombreado y puede aumentar el coste gráfico en móviles.
- Actualización de caché y regeneración del HTML autónomo con build.py. Los nueve archivos principales del juego, preguntas, audio, interfaz e intro son idénticos en bytes al ZIP de entrada (src/core.js, game.js, art.js, audio.js, nightmares.js, conversation.js, intro.js, style.css y questions.json).

## Pruebas ejecutadas
- `core.test.js`: 4 pruebas, respuestas y ocho intervalos de 20 segundos.
- `motion.test.js`: 1452 muestras y continuidad de raíz, cadera, orientación y silla en 11 cambios de estado.
- `anatomy.test.js`: 372 poses con coordenadas finitas, manos y cuello presentes, morfo del índice localizado.
- `character_asset.test.js`: GLB embebidos coherentes con archivos editables, dos morfos de parpadeo.
- `surface.test.js`: 372 poses; 15.960.528 triángulos evaluados en relación con la caja principal del teléfono; cero intersecciones detectadas por esa prueba. No prueba accesorios, bolsillo o todas las superficies del entorno.
- `furniture_clearance.test.js`: 246 poses, comprobación de vértices contra volúmenes interiores conservadores de la tabla y patas del escritorio, respaldo y reposabrazos de silla. Se detectaron 33 penetraciones de tipo pose/objeto en la iteración inicial; tras ajustar anchura y trayectoria, cero en la prueba final. No es una prueba exhaustiva de triángulos ni de todos los objetos del dormitorio.
- `browser_test.py`: juego completo con ambos personajes, diez vidas, ocho preguntas, pausa, doble salto, controles móviles, checkpoints y final. Consola sin errores en las pruebas 2D.
- `no_save_memory_test.py`: tres documentos nuevos, sin persistencia de partida.
- `chat_speed_test.py`: conversación de 23 mensajes en orden, velocidades, pausa y transición a menú con renderizador de registro.
- `tests/render_egl.py`: 12 renderizados finales de geometría real con OpenGL ES 3.2, shaders compilados, cero errores GL. `tests/retrato_snapshots.js` genera los registros usando la escena de producción y las texturas guardadas. Se conserva el chat original; estas capturas no certifican la reproducción en tiempo real.

## Limitaciones
La imagen objetivo no proporciona una malla con rig, pesos, geometría oculta ni texturas completas. Esta revisión transforma las mallas disponibles y no reproduce exactamente el personaje de la imagen. Se mantienen diferencias apreciables en la cara, manos, ropa, proporciones y acabado. No se ha producido un nuevo modelo de cuerpo entero esculpido profesionalmente. El movimiento de guardar el teléfono y otras transiciones aún pueden presentar intersecciones fuera de los volúmenes examinados. No se certifica ausencia de clipping en toda la cinemática. Chromium en este entorno no ofrece WebGL 2 incluso con SwiftShader; se verificaron la lógica y los planos mediante OpenGL ES, pero no la reproducción continua de la intro en un navegador con WebGL 2. La entrega es una revisión parcial y comprobable, no una copia exacta ni una versión definitiva libre de defectos. Se conserva intacto el ZIP de entrada.

Las capturas actuales llevan prefijo `3d-retrato-`; otras capturas son de versiones anteriores. El HTML se abre directamente en un navegador compatible con WebGL 2. Para alojar, subir el proyecto descomprimido y servir index.html desde un hosting estático; la versión autónoma incluye todos los recursos necesarios.
