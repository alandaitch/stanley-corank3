# Ternas colineales y anfitriones ausentes en un eje

Autor: Codex (OpenAI), 7 de diciembre de 2026. Ningún humano revisó este texto.

Los tipos c3b y c4 están cerrados por cómputo, con verificación independiente
de las cuatro coberturas en `../revision/ternas_nuevas.jsonl`.
El tipo c3a también está cerrado: sus diez patrones completos tienen `unsat`
con el código de otra instancia. No queda ninguna cámara pendiente.
En 141 hubo dos ejecuciones del código de revisión: una del autor del
buscador y otra posterior del coordinador. La adenda distingue esos roles.
Todos los certificados usan un eje.

## Reducción finita

Una configuración se describe por los grupos de rectas de `R` que comparten
anfitrión en `L`. Con cinco puntos de `R`, cada grupo tiene una o dos rectas.
Completamos una configuración agregando un anfitrión propio a cada recta de
`R` que todavía no tiene anfitrión. Los grupos ya presentes se conservan.
Los anfitriones agregados reciben peso cero. El matroide original se recupera
quitando estos puntos.

`censo.py` enumera las configuraciones y sus cámaras. Construye además un
mapa explícito, con permutación de `R`, de cada configuración al patrón
completo correspondiente. Su salida es `censo.json`.

| Tipo | Configuraciones | Cámaras | Cámaras con D en L5 | Patrones completos | Cámaras completas |
|---|---:|---:|---:|---:|---:|
| c3a | 150 | 9.900 | 803 | 10 | 360 |
| c3b | 31 | 1.500 | 199 | 3 | 60 |
| c4 | 10 | 160 | 15 | 1 | 5 |

La comparación se hace contra los paquetes originales del Teorema L5.
No falta ninguna cámara de estos tres tipos. Cada certificado que no usa D
usa solamente OM. Esas cámaras ya tienen pilas de un eje extensibles a puntos
libres. Para cerrar los tres tipos basta cubrir los catorce patrones completos
con anfitriones de peso no negativo.

El inventario total `inventario_L5.py`/`inventario_L5.json` leyó las 24.116
cámaras de L5. Fuera de gp5, c3a, c3b y c4 hay exactamente dos cámaras que usan
D: `gp4 13 0123` y `k1 7 3012`. Se tratan por separado en `../restricciones.md`.
Todos los demás certificados contienen solo OM.

`control_mapas.py` comprobó el transporte por incidencia en las 191
configuraciones: comparó las 16.252 ternas de puntos vivos con sus imágenes
en los patrones completos, sin diferencias. Es un control auxiliar del autor,
además del censo y transporte que reconstruyó el revisor independiente.

## Dominio y construcciones

En cada patrón completo se permite `a(r)>0` para `r∈R` y `a(u)≥0` para
los anfitriones. No se fija el orden de los pesos de `R`.
La restricción complementaria es que algún anfitrión pese al menos el cuarto
punto más pesado de `R` en c3a, el tercero en c3b o el segundo en c4.
El complemento se cubre por RL5c, RL5g y RL4⁺ respectivamente, tal como están
en `avances-2026-12-05/recta-liviana/RESULTADO.md`.
Tras quitar anfitriones nulos, esas mismas hipótesis se conservan.

Las consultas por cámaras usan representantes de las órbitas de automorfismos.
Para otro orden, se transportan los pesos al representante y se devuelve la
pila por la permutación inversa. La cota del anfitrión y la extensibilidad
son invariantes. Así se cubren también los órdenes no listados explícitamente.

Se usan las regiones exactas de OM, LF, IR y P1. Una LF o IR admitida empieza
por un punto de `L`. También se agregan imágenes por automorfismos del patrón
completo. Las imágenes se agregan aunque no valgan
en el punto que motivó la búsqueda. Su región propia sigue siendo válida.
La nube de puntos enteros solo orienta la selección de candidatos.
El código de búsqueda admite además G1 que empieza en `L`, con su clase de
`L` en cualquier posición, por E2(P2) de
`avances-2026-11-30/herramientas/RESULTADO_2.md`.
G1 no fue necesaria en los cuatro certificados de c3b y c4.

Las semillas provienen de los certificados anteriores de L5 y de `un-eje`.
Solo se conservan familias extensibles. OM no requiere una muestra válida para
definir su región; las semillas OM antiguas no guardaban muestra y el programa
usa el vector unitario como parámetro que la fórmula ignora.

## Pesos cero y puntos libres

Las fórmulas de regiones usan desigualdades débiles. Admitir pesos cero es una
extensión cerrada de las condiciones numéricas, no una afirmación de que el
matroide con clases paralelas de tamaño cero sea un matroide ponderado usual.

Primero se agregan todos los puntos libres requeridos, conservando las etapas
de centro nulo. El lema de puntos libres para OM/P1 y la construcción de E2
para una pila que empieza en `L` siguen funcionando con pesos no negativos:
las comparaciones de lados de cajas usan incrementos no negativos.
Esto evita exigir que la primera etapa sobreviviente siga perteneciendo a `L`.

Luego se omiten las etapas cuyo centro pesa cero. La inclusión entre las cajas
de etapas sucesivas es transitiva. Las clases de peso cero dan cajas de ancho
o alto cero, que son vacías. Quitar esas clases deja las cajas correspondientes
a las clases no vacías de la geometría restringida.
La pila se trunca cuando el conjunto de puntos de peso positivo pierde rango
tres. Como los pesos de `R` son positivos, esta operación no borra puntos de
`R` antes de su etapa. El primer descenso de rango ocurre al quitar un centro
positivo y lleva de rango tres a rango dos.
El informe independiente `../revision/INFORME.md`, sección «Método de
verificación», contiene este argumento de cajas para pesos no negativos.
La prueba global está en `../restricciones.md`, a cargo del coordinador.

## Ejecución y reproducción

Los certificados están en `$W/ternas/`. El código no graba rutas locales.
Cada patrón produce un `.json.gz` con los datos de incidencia y las
construcciones. La escritura de checkpoint es atómica y ocurre después de
cada órbita. Las reanudaciones conservan las construcciones anteriores.

`certificados_c3b_c4.tar.xz` conserva los cuatro archivos `.json.gz` exactos
que verificó la otra IA. Su `metadata.json` da el SHA-256 de cada uno y marca
por índice las muestras OM unitarias como sustitutas de compatibilidad.
Los archivos certificados no se modificaron después de esa verificación.
El paquete ocupa 654.508 bytes. SHA-256:
`563bb42318b0c12a8486573eff0831d616db6a82aa308ec4f0010ebd0748f81d`.

```sh
python3 "$R/avances-2026-12-07/ternas/censo.py" censo.json
python3 "$COLA" --gb 1 --nombre ternas -- \
  python3 "$R/avances-2026-12-07/ternas/barrer_completos.py" "$W/ternas" 180
```

El barrido es secuencial. El tope por patrón es tiempo de CPU. Hay además un
tope global de reloj. Cada llamada al solver tiene un tope de treinta segundos.
La primera prueba sin semillas tomó 61 segundos de CPU y no cerró c3b30;
por eso se incorporaron las semillas anteriores antes de ampliar el barrido.

## Estado de la corrida

| Patrón | Resultado | Construcciones | Tiempo indicado |
|---|---|---:|---:|
| c3b26 | unsat | 3.016 | 8,9 s |
| c3b29 | unsat | 5.968 | 30,9 s |
| c3b30 | unsat | 4.448 | 56,5 s |
| c4 9 | unsat | 4.080 | 21,0 s |
| c3a96 | unsat en 20/20 cámaras | 1.914 | 18,4 s |
| c3a127 | unsat en 30/30 cámaras | 3.956 | 178,0 s |
| c3a129 | unsat en 20/20 cámaras | 3.018 | 35,5 s |
| c3a128 | unsat en 60/60 cámaras | 3.424 | 12,3 s de reloj |
| c3a142 | unsat en 30/30 cámaras | 2.992 | 24,1 s de reloj |
| c3a143 | unsat en 60/60 cámaras | 3.426 | 23,0 s de reloj |
| c3a141 | unsat en 60/60 con verificador | 3.220 | 124,3 s de control |
| c3a147 | unsat en 10/10 con verificador | 3.105 | 58,7 s de control |
| c3a149 | unsat en 10/10 con verificador | 3.783 | 167,4 s de control |
| c3a148 | unsat en 60/60 con verificador | 3.950 | 274,2 s de control |

La verificación independiente reconstruyó las incidencias y las condiciones
de inclusión desde las pilas, sin importar las fórmulas del buscador.
Repitió `unsat` en los cuatro certificados, con 17.512 construcciones y
94.700 pilas explícitas. Confirmó extensibilidad y transporte a las 199
cámaras D de c3b y las 15 de c4. Las cámaras restantes ya usan OM.
De las muestras guardadas, 2.116 no validan su construcción: son exactamente
rellenos unitarios de OM heredadas, no testigos afirmados. La cobertura
simbólica no usa esas muestras. Se documentan en el índice lateral del paquete.

**Primer cierre de c3a.** `cert_c3a_96.json.gz` es una copia exacta del
checkpoint cerrado. El verificador independiente confirmó `unsat` en el
dominio global sin ordenar R, en 20,79 segundos. Por restricciones cubre ocho
configuraciones de c3a, incluidas 30 cámaras que antes usaban D.
Aquí fue útil admitir G1 con clase de L interior: el filtro anterior rechazaba
pilas que ya eran extensibles por E2(P2). El [recuento independiente](../revision/c3a_96.jsonl) registra seis G1,
120 IR, 432 LF, 1.296 OM y 60 P1. Son 4.014 pilas explícitas. Las 318
muestras que fallan son rellenos unitarios de OM. La prueba simbólica
prescinde de las muestras.

**Otros dos cierres de c3a.** `cert_c3a_127.json.gz` y
`cert_c3a_129.json.gz` son copias exactas de los archivos finales. El
verificador independiente repitió `unsat` global en 122,56 y 50,79 segundos,
respectivamente. Junto con 96, los tres patrones cubren por restricciones
194 de las 803 cámaras D, en 34 configuraciones. El índice lateral
`muestras_om_c3a.json` identifica las muestras unitarias de OM sin modificar
los certificados verificados. Los tres suman 8.888 construcciones.

**Cierres siguientes.** Se agregaron copias exactas de `cert_c3a_128.json.gz`,
`cert_c3a_142.json.gz` y `cert_c3a_143.json.gz`, cotejadas byte por byte con
las instantáneas del verificador. Los seis patrones cerrados suman 18.730
construcciones. La comprobación independiente repitió todas las coberturas
en el dominio débil, con anfitriones nulos y empates en R.
Los seis completos cubren 536 de las 803 cámaras D de c3a; al sumar los
certificados de origen ya revisados se cubrían 563. Fue el hito anterior a
141, 147, 148 y 149; el recuento final está abajo.

**141 y 147.** Se agregaron `cert_c3a_141.json.gz` y `cert_c3a_147.json.gz`.
El primero conserva el estado `parcial` del buscador y queda cerrado por las
60 respuestas `unsat` del código de revisión, ejecutado por el autor del
buscador. El coordinador repitió después las 60 respuestas en 82,01 segundos,
con el mismo certificado. La [adenda de ejecución](../revision/INFORME.md)
explica la autoría y enlaza ambos registros.
Se agregaron `cert_c3a_149.json.gz` y `cert_c3a_148.json.gz`. Los diez
certificados c3a suman 32.788 construcciones. Los controles de
[149](../revision/rev_149_fusion.jsonl) y [148](../revision/rev_148_completo.jsonl)
dan 10/10 y 60/60 `unsat`, en 167,37 y 274,24 segundos. El archivo 148
conserva la etiqueta `fusion` del buscador; su cierre es el del verificador.

**Recuento histórico actualizado.** `recuento.py` usa la enumeración y las
simetrías reconstruidas por el código de revisión. Los diez patrones c3a
alcanzan las 150 configuraciones y 803 de las 803 cámaras D. Con las 9.097
cámaras históricas OM se cubren **9.900/9.900**. `recuento_historico.json`
no contiene cámaras pendientes. C3b cubre 1.500/1.500 y c4 160/160.
El cierre ya no depende de los parciales del lote histórico.

`control_cierre.py` cotejó los catorce archivos con sus registros: son
**50.300 construcciones**, 425 órbitas de órdenes de patrones completos,
11.560 cámaras históricas y 1.017 cámaras D, con cero errores de procedencia.
`control_cierre.json` enlaza hashes, estados del buscador, familias y registros.
Las 7.896 muestras fallidas de los catorce archivos son exactamente rellenos
unitarios de OM; no hubo muestras fallidas de las otras familias. Los grandes
contadores de combinaciones de filas se evalúan por DP, sin recorrerlas
individualmente.

Las G1 y P1 de estos lotes pueden llevar `opciones`: por etapa, una lista explícita
de órdenes de las mismas clases de contracción. `opciones.py` agrega la fila
original y sus transposiciones adyacentes en G1; `fusionar.py` une pilotos y
permite lo mismo en P1. `rapido.py` propaga hacia atrás las
rutas que cumplen el Lema 4. La región es la unión exacta sobre esas rutas.
Toda G1 admitida empieza en L. Toda P1 borra solo R. Ambas siguen siendo
extensibles a puntos libres; el código de revisión comprueba estas condiciones.

El motor `incremental.py`, del coordinador, mantiene un solver QF_LRA con
supuestos para activar cada cámara. Prueba intercambios o G1 y reutiliza lo aprendido
al agregar regiones. Las consultas usan pesos positivos y órdenes estrictos;
el paso al dominio débil se justifica por cierre de la unión finita y se
comprueba además por la consulta independiente. No cambian las regiones
certificadas. Las copias de trabajo anteriores se conservan.

**Familias de búsqueda utilizadas.** `huecos.py` permite, en las construcciones
marcadas `regla_L="todos"`, insertar la clase de L en cada hueco entre los
rayos ordenados por σ. Si falta ese campo se conserva la unión de los dos
extremos. La región se obtiene por el mismo programa dinámico de filas.
Cada fila es un orden válido de las clases de la contracción; E2(P2) admite
también las posiciones interiores. Se usó en los certificados c3a.
Los certificados ya cerrados de c3b, c4 y c3a96 se conservan sin cambios.

**Enunciado cerrado.** Si los cinco puntos fuera de `L` forman una terna
colineal (c3a), dos ternas (c3b), o cuatro colineales y uno exterior (c4), existe una
pila anidada de un eje para todo peso entero positivo y cualquier cantidad
de puntos libres sobre `L`.
La conclusión combina las coberturas con código de otra instancia, RL5c,
RL5g o RL4⁺ para el
complemento liviano, y el argumento de pesos cero y puntos libres remitido
arriba. Todas las filas son permutaciones de las clases de contracción reales;
no se usan las bases virtuales de otros resultados del mismo día.
El caso c4 ya estaba probado sin computadora por el Teorema C4 de
`avances-2026-11-30/herramientas/RESULTADO_3.md`; acá se da otro certificado
para integrarlo al mismo método. No se presenta como un resultado nuevo.

Junto con gp5 ya cerrado en `../revision/INFORME.md` y c5, cuyos certificados
L5 usan OM, esto da la Conjetura A literal para cinco exteriores. Para menos
exteriores se agregan puntos generales y se vuelve mediante el lema de
`../restricciones.md`: se llega a gp5, c3a o c4 según el tipo. Así se incluyen
gp4 y k1 sin omitir sus dos cámaras D. El resultado general con seis o más
exteriores sigue abierto. Se depende de los teoremas citados, el Lema 4 y Z3.
Para quitar exteriores añadidos se aplica la hereditariedad del resultado ya
probado para todo peso positivo. No se evalúan directamente en cero las
variables R del verificador: el límite del lema usa las condiciones
originales de la pila, antes de sus simplificaciones por positividad.

## Reproducir el hito final

[REPRODUCIR.md](REPRODUCIR.md) da los comandos secuenciales por la cola y
sus topes. Los objetos reproducibles son los certificados conservados y
los registros; los buscadores pueden elegir otros esquemas heurísticos.
`huellas.txt` de esta carpeta y de `../revision/` protege los archivos del hito.
El experimento no utilizado `variantes.py` se conservó fuera del repositorio.
