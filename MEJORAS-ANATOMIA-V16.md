# DaniTeQuiero — Anatomía v16 (entrega parcial verificable)

## Instalación
Abrir `Nuestra-historia.html` en Chrome/Edge con WebGL 2 habilitado. Alternativamente, descomprimir y ejecutar `python -m http.server 8000` y abrir `http://localhost:8000`. Los archivos activos, fuentes y recursos siguen incluidos. La versión autónoma se regeneró con `python build.py`. Cache `nuestra-historia-anatomia-v16`. La versión v15 original no se modificó; los archivos históricos del proyecto se conservaron. Las nuevas capturas están en `capturas/anatomia-v16` y los registros en `evidencias/anatomia-v16`.

## Diagnóstico y cambios
- Cuello: la versión anterior interpolaba vértices entre el marco del collar y el marco de la cabeza, cuyo centro no seguía el pivote del torso. Ahora se calcula el centro craneal desde el anclaje cervical, se distribuye la flexión, se construyen secciones transversales con orientación interpolada y se reduce el volumen medio. La cabeza, ojos, cara y ropa conservan sus geometrías de origen. Se conserva el cabello integrado en el cuero cabelludo.
- Brazos: se eliminó la deformación que obligaba al antebrazo del agarre a seguir una dirección restringida en el espacio del móvil. La mano original se recorta en la sección de la muñeca, y una superficie continua conecta ese borde con el codo calculado por IK; el polo orienta el codo hacia fuera y abajo. El sistema libre calcula muñecas y codos en coordenadas del personaje, con una transición hacia las poses anteriores de escritorio que habían pasado las comprobaciones del mobiliario. Hay dos topologías distintas (agarre y mano libre): su posición y orientación se enlazan, pero aún no es un morph anatómico de dedos de topología única.
- Teléfono: se suelta primero la mano de apoyo, se traslada el móvil hacia el lateral con un deslizamiento del agarre principal, se introduce en la zona del bolsillo y se retira la mano antes de levantarse. El dispositivo se oculta al completar la inserción nominal, en q=0,83; no hay una cavidad de bolsillo con simulación física y no se certifica que toda la superficie esté dentro de un bolsillo real. El mecanismo es procedural. 
- Levantamiento: pasos separados con elevación de pies, cambios de raíz y cadera, y continuidad de estado. Caminata: avance lineal en la ruta y balanceo reducido; conserva el sistema previo de pasos. Silla: recuperación progresiva de las poses que daban holgura al mobiliario. Ratón: clic sincronizado con la mitad de la fase, morfología del índice original conservada.
- Cabello: nueva microtextura direccional de rapado oscuro, densidad irregular y detalle lateral aplicado al atlas continuo existente. El GLB y JS activo llevan la misma textura. No se inventó una línea rapada no verificable. No se añadió un mapa normal separado, ni pelo volumétrico ni un rig completo.
- Los scripts de juego 2D, configuración, preguntas, audio, conversación y sprites no se alteraron. Los 23 mensajes y la historia de la mariposa se mantienen. El tiempo de lectura se conserva.

## Duraciones
| Fase | v15 configurada (s) | v16 configurada (s) |
|---|---:|---:|
| Dormitorio/acercamiento | 8 | 3,4 |
| Entrada al móvil | 7 | 0,7 |
| Salida del móvil | 7 | 0,9 |
| Guardar | 3,5 | 1,3 |
| Levantar | 4 | 1,4 |
| Caminar | 8 | 3,5 |
| Sentar | 8 | 2 |
| Primera persona | 4 | 0,7 |
| Monitor | 5 | 0,5 |
| Mirar al ratón | 4 | 0,7 |
| Clic | 2,5 | 0,3 |
| Entrar al menú | 4,5 | 0,6 |
| **Salir → menú** | **50,5** | **11,9** |

Medición con reloj simulado en Chromium (renderer 3D sustituido deliberadamente por un stub): entrada 4,1 s, chat 50,7 s, salida hasta menú 12,0 s, 23 mensajes, mariposa presente, estado final MENU. Total sin espera voluntaria de lectura: 66,8 s de reloj de prueba. No equivale a rendimiento de renderizado en tiempo real; la versión anterior se compara por su configuración, no por una medición real.

## Pruebas realizadas
- `motion.test.js`: 1.452 muestras finitas; continuidad raíz/cadera/orientación/silla; altura nominal de pies.
- `surface.test.js`: 372 poses, 11.160 mallas dinámicas válidas, 5.896.464 triángulos sometidos a prueba de caja del teléfono; cero fallos reportados. Comprueba índices, valores finitos y SAT para superficies de agarre; no todos los pares de mallas.
- `grip.test.js`: 121 muestras y 3.273.292 vértices; sin penetración en la caja conservadora del dispositivo; distancia mínima 0,0016326 en coordenadas locales del móvil.
- `furniture_clearance.test.js`: 246 poses, cero detecciones de vértices dentro de las cajas interiores del escritorio, patas, respaldo y reposabrazos. No incluye toda la geometría del colchón, ropa, teclado, ratón, ni contacto físico continuo.
- `character_asset.test.js`: GLB activo y JS embebido sincronizados, morph de parpadeo y geometrías válidos. `core.test.js`: aprobado.
- `browser_test.py`: aprobado en Chromium: selector, retratos, salto, doble salto, ambos SHIFT, pausa, diez colisiones, recuperación, ocho jefes, respuesta incorrecta, checkpoint de sesión, final, ejecución móvil emulada y configuración privada. El código 2D no se modificó tras la prueba.
- `intro_timing_v16.py`: aprobado con renderer simulado; WebGL2 real no disponible. El motor y shaders sí se probaron en OpenGL ES 3.2 Mesa llvmpipe con capturas reales de geometría, seis ángulos de cabeza y tres vistas sin textura. Los registros de render final informan que no hubo errores GL. Las capturas no son fotografías ni imágenes conceptuales de IA.

## Entregables y límites
`modelos/cuello-anatomia-v16.glb` y `modelos/brazos-anatomia-v16.glb` son instantáneas de las mallas reales en la pose inicial (no rig ni clips GLB). El runtime sigue generando superficies en `src/scene3d.js`. `refine_hair_v16.py` reproduce la modificación de textura sobre la versión v15 (no ejecutar otra vez sobre la v16). `tests/anatomia_snapshots.js` genera los JSON temporales desde la escena real y las texturas originales registradas; `tests/render_egl.py` permite renderizarlos (las capturas nuevas se movieron a `capturas/anatomia-v16`). Los JSON temporales regenerables no se duplicaron en el ZIP para evitar cientos de MB adicionales.

Solo estaba disponible el ZIP v15 con su atlas derivado de fotos, capturas históricas e imagen objetivo. No estaban adjuntas las fotografías originales separadas ni otro ZIP anterior completo. Por eso la fidelidad al corte real no se puede certificar ni se puede identificar por diff exacto cuál fue el cambio que originó la regresión respecto a una versión más antigua. No se ha reproducido la cinemática completa en WebGL2 real, ni comprobado cada fotograma en vídeo, ni certificado la ausencia de intersecciones entre todas las superficies. Las pruebas de colisión son limitadas a los pares descritos. El resultado es una mejora funcional y comprobada parcialmente, no un personaje profesional con esqueleto completo, skinning de dedos y física ni una entrega definitiva bajo todos los criterios del prompt.
