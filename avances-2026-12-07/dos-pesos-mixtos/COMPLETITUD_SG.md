# Completitud de los enumeradores de SG12′

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance

Usamos la [familia sin genéricas](CASO_B_SIN_GENERICAS.md), en adelante SG.
Auditamos la parte 6 del [programa publicado](control_sin_genericas.cpp) en la versión `0abfc92`.
Las líneas citadas se refieren a esa versión.
Usamos su [registro](sin_genericas.log) y la [revisión anterior](REVISION_CASO_B_SIN_GENERICAS.md).

**Proposición a mano, candidata.** Para la parte 6 valen los dos supuestos de SG, §5.1.

1. En cada búsqueda se consideran todas las palabras compatibles del nivel requerido.
2. Para cada destino consultado se generan todos sus predecesores en cada palabra considerada.

La prueba describe los algoritmos y su correspondencia con el código.
El resultado de ausencia de atascadas de cinco pasos sigue siendo asistido por cómputo.
Usamos la ejecución publicada.
No repetimos su recorrido largo.
La auditoría no certifica el compilador ni reconstruye esa ejecución.

Fijemos $c=12$ y $m=9$.
Escribimos $T,U,V$ para $W_7,W_8,W_9$.
Las disposiciones de esos niveles se llaman $D'',D',D$.
La disposición $C$ corresponde a $W_{10}$.
En el programa `W0`, `W1` y `W2` designan $W_{10},W_{11},W_{12}$.

## 2. Palabras y pares

**Palabras.** Una palabra sobre $r$ letras es un emparejamiento parcial.
Cada letra no emparejada da una suelta.
El arreglo de `Pal` guarda la compañera de cada letra o el valor $-1$.
La función `bloques` emite cada suelta y cada pareja una vez.
Para cada pareja usa el extremo menor.

Ordenemos las parejas por su extremo menor.
En `emparejar` la llamada con $k$ parejas pendientes prueba cada primera pareja posible $a<b$.
Ambos extremos deben estar libres y $a$ debe alcanzar el límite inferior recibido.
La llamada hija fija el límite en $a+1$.
Toda pareja posterior tiene extremo menor de valor superior a $a$.
Por inducción en $k$, esa rama visita exactamente las terminaciones con esa primera pareja.
El caso $k=0$ entrega la palabra.
Al volver se liberan los dos extremos.
La primera pareja distingue las ramas.
La función `todos` recorre $0\le k\le\lfloor r/2\rfloor$ desde la palabra vacía.
Así se obtiene cada palabra una sola vez.
Véanse las líneas 56 a 58 y 93 a 95.

**Compatibilidad.** Consideremos dos centros $i<j$.
Una terna de $W_i$ usa $i$ y dos letras menores que $i$.
No puede contener a $j$.
Para compartir dos puntos, la pareja de $W_j$ debe estar contenida en esa terna.
Esto ocurre al repetir la pareja inferior o juntar una integrante con $i$.
La función `compat` prueba ambas posibilidades para cada integrante emparejada, línea 138.
Las líneas 308, 332 y 352 comparan cada palabra nueva con todas las superiores.
Por tanto el filtro elimina exactamente las incompatibles.
Se aplica a los niveles $V,U,T$ cuando hay destinos para revisar.

**Pares con lista.** Usamos el Lema de la forma de SG, §2.
Basta la inclusión de toda cerrada en su lista.
También se obtiene de [tres rayos](CRITERIO_TRES_RAYOS.md), §5, junto con la restricción $p=m$.

La llamada inicial de `paresConLista` usa cuatro parejas sobre diez letras.
Las letras $p,x$ deben ser las dos sueltas por compatibilidad.
En efecto, se emparejan con el centro 10 en las palabras superiores.
La función `ventanas` prueba todos los rótulos distintos con esas condiciones y $p>\max(x,y)$.
La función `ventanaCompat` compara las tres palabras superiores dos a dos.

La función `listaPredicha` exige $p=9$, $\{w,x,y\}=\{6,7,8\}$ y la pareja $\{w,y\}$.
Quedan tres parejas sobre las letras de 0 a 5.
La función ordena sus máscaras distintas y usa todas sus permutaciones.
Para cada orden coloca $p$ al final o antes de la última pareja.
Antecede esos bloques con $[w\,y]$ y $x$.
Añade las dos inversiones.
Son precisamente las $4\cdot3!=24$ disposiciones de SG, §1.
El cálculo toma $6$ asignaciones de marcas y $5\cdot3\cdot1=15$ emparejamientos de las seis letras inferiores.
Cada combinación es compatible.
Esto da $90$ pares con lista.
Véanse las líneas 140 a 144 y 182 a 202.

**Reparto.** Cambiar $w$ por $y$ es una involución sin puntos fijos sobre estos pares.
El programa identifica las palabras por la lista de parejas en orden creciente de extremo menor.
Cada pareja figura entre llaves y con separador.
A tamaño fijo esto distingue las palabras.
La parte 6 recorre una vez el menor índice de cada órbita y envía ambos índices juntos.
La asignación a procesos no elimina órbitas.
La rutina `corrida` llama a `recorre` una vez por índice.
El contador correspondiente se elige por $x-6\in\{0,1,2\}$.
Véanse las líneas 466 a 492.

## 3. Servicio y enumeración

**Comparaciones.** Las letras son bits distintos y la unión se calcula con la disyunción binaria.
La tabla de `initCnt(16)` guarda, para cada máscara, las cuentas en los 16 umbrales.
Cada cuenta ocupa un byte y vale entre 0 y 16.
Para comparar una cuenta $a$ con otra $b$, se forma $128+b-a$.
Este valor está entre 112 y 144.
No hay préstamo entre bytes.
El bit alto queda encendido exactamente si $a\le b$.
La conjunción usada en `gale` exige que ocurra en ambas mitades y en cada byte.
Esto prueba la comparación de SG, §1, en las líneas 50 a 55.

Fijemos un origen de $r$ letras y un destino de $r+1$.
La letra nueva es $r$.
Los tamaños de los prefijos de una disposición crecen estrictamente.
Para un prefijo $P$ de tamaño $s$ hay dos posibles servidores.

- En tamaño $s$ debe valer $P\preceq Q$.
- En tamaño $s+1$ debe valer $Q\preceq P\cup\{r\}$.

La función `paso` compara con todos los prefijos.
La función `pasoR` guarda el único prefijo de cada tamaño presente.
Prueba los dos tamaños indicados, con el mismo resultado.
Ambas incluyen los prefijos vacío y total, líneas 91 a 92 y 169 a 177.

**Predecesores.** La función `Pred::pon` registra todos los prefijos del destino, incluido el vacío.
En `Pred::rec` se mantiene este invariante.

- $P$ es una sucesión de bloques distintos de la palabra origen.
- $b$ es su unión y $s$ su tamaño en letras.
- Todos sus prefijos tienen servidor.

La raíz cumple el invariante porque el vacío sirve al vacío.
Los bloques de la palabra son disjuntos y no vacíos.
Por eso la prueba de intersección con $b$ recorre exactamente los bloques libres.
La función `sirve` comprueba las dos reglas para el único prefijo recién agregado.
La recursión lo incorpora si y solo si tiene servidor.
Al regresar elimina ese bloque del final de $P$.

Cada rama terminal con $s=r$ usa exactamente todos los bloques.
Entrega un predecesor por el invariante.
Recíprocamente, sigamos cualquier predecesor en el orden de sus bloques.
Ningún prefijo se descarta porque todos tienen servidor.
Todas las ramas se recorren sin terminación anticipada.
Por tanto cada predecesor se entrega exactamente una vez por destino.
Esto prueba el segundo supuesto en las líneas 117 a 124.

**Continuaciones.** La función `Cont::rec` construye el destino.
Al pasar del tamaño $s$ al $s+1$ decide el servicio del corte de origen $s$, si existe.
Prueba el servidor anterior y el nuevo, con las dos reglas respectivas.
Al pasar de $s$ a $s+2$ falta el tamaño $s+1$ de destino.
El corte de origen $s$ solo puede usar la primera regla con el servidor anterior.
El corte de origen $s+1$ solo puede usar la segunda con el nuevo.
Cada prueba se pide únicamente si existe el corte de origen.
Así, al alcanzar un tamaño $v$ se han comprobado todos los cortes menores que $v$.
Al terminar, $v=r+1$ y todos los cortes quedaron comprobados.
Se prueban todos los bloques libres hasta encontrar una continuación aceptada por la función de llamada.
Si ninguna se acepta, se recorre toda la búsqueda.
Véanse las líneas 107 a 116.

## 4. Códigos y estados guardados

**Inyectividad.** En este recorrido se codifican disposiciones de una a diez letras.
La función `codC` escribe los rótulos en campos de cuatro bits.
Dentro de una pareja escribe primero el menor.
Marca la posición de la segunda integrante, numerando desde cero.
Los rótulos ocupan a lo sumo los bits 0 a 39.
Las marcas usan los bits 45 a 53.
La longitud se escribe a partir del bit 58.
Ningún campo se superpone a otro.
La función `decodEn` lee la longitud, los rótulos y las marcas correspondientes.
Es inversa por bloques.
La longitud positiva impide el código cero.
Véanse las líneas 158 y 166 a 168.

En particular, ordenar códigos y quitar repeticiones conserva la unión exacta.
También la conserva un conjunto que compara las claves completas.
La búsqueda binaria de `enLista` reconoce exactamente las disposiciones de la lista.

**Primera memoria.** Cada objeto `MapaC` corresponde a un par fijo y una palabra $V$ fija.
Guarda el estado de una disposición de $V$ según sus destinos en $W_{10}$.
Este dato no depende de $U$ ni de $T$.
El código cero representa una casilla libre.
Una colisión inicia un recorrido circular hasta encontrar la clave completa o una casilla libre.
No se borran entradas.
Antes de superar la mitad de la capacidad se duplica la tabla.
La capacidad inicial es $2^{12}$ y siempre es potencia de dos.
Durante la ampliación se reinsertan todas las entradas anteriores.
Esta operación conserva el criterio de búsqueda y deja casillas libres.
Hay como máximo $9!$ claves en cada tabla porque $V$ está fija.
La multiplicación para elegir la casilla inicial es sin signo.
Las colisiones no identifican claves distintas.
Véanse las líneas 203 a 211 y 326 a 331.

**Segunda memoria.** La tabla `bM` responde si una disposición de $U$ conduce fuera de la lista mediante $V$.
Se crea de nuevo para cada elección de $U$ con los niveles superiores fijos.
Ese dato no depende de $T$.
Las entradas iniciales corresponden a disposiciones ya examinadas sin salida.
Las demás se calculan por la misma prueba, líneas 337 a 351.

**Tamaños.** Usamos la plataforma de la ejecución, con enteros `long` de 64 bits.
Las máscaras de letras usan 32 bits y los códigos usan 64.
En los tres pasos de $T$ a $W_{10}$ los cortes llegan a diez letras.
Los arreglos de prefijos de `Cont` y `pasoR` tienen 20 y 40 lugares respectivamente.
El ejemplo auxiliar de la línea 367 llama a `cadena3` y alcanza doce letras.
Los arreglos de prefijos de `Cadena` tienen 17 lugares.
En la parte 6 los índices de los contadores por parejas se acotan por cuatro.
Los contadores de continuaciones agrupadas se detienen en el índice 15.

Para una cota basta contar palabras mediante $I_0=I_1=1$ e
$$
 I_j=I_{j-1}+(j-1)I_{j-2}.
$$
La letra mayor queda suelta o tiene una de $j-1$ compañeras.
Así $I_7=232$, $I_8=764$ e $I_9=2620$.
Cada palabra de tamaño $j$ tiene a lo sumo $j!$ disposiciones.
Los totales de candidatos de los tres niveles se acotan respectivamente por
$$
 90 I_9\,9!,\qquad 90 I_9 I_8\,8!,\qquad
 90 I_9 I_8 I_7\,7!.
$$
Las uniones por palabra se hacen antes de contar.
Los recuentos de salidas y de atascadas de cinco pasos no superan la tercera cota.
Las comprobaciones de destinos de una excepción abarcan como máximo 24 destinos.
Los estados de la primera memoria se calculan una vez por clave.
Estas cotas caben en un entero con signo de 64 bits.

## 5. Aplicación al recorrido

**Primer nivel, líneas 305 a 324.**
Para cada $V$ compatible, `cand` une los predecesores de las 24 disposiciones de la lista.
Se vacía al cambiar de palabra.
Si una disposición tiene continuación fuera de la lista, el programa la descarta.
Una continuación exterior siempre es abierta por el Lema de la forma.
Si no hay continuación exterior, se guarda la disposición en `cu.D`.
El caso sin continuación es imposible porque proviene de la unión de predecesores.
El registro tampoco indica inconsistencias.
Así queda incluida toda excepción.

**Segundo nivel, líneas 325 a 345.**
Para cada $U$ compatible, `dp` reúne todos los predecesores de `cu.D`.
Se vacía al cambiar de palabra.
El estado 2 de `estado2` requiere una transición comprobada hacia una disposición exterior.
Se descarta una $D'$ solo si alcanza una $D$ con ese estado.
Entonces tiene cadena de cuatro pasos.
Las demás forman `atU`.
Por la Observación de los cinco pasos de SG, §4, toda atascada necesaria está incluida.

**Tercer nivel, líneas 346 a 370.**
Para cada $T$ compatible, `vis5` elimina repeticiones al construir `l5`.
La lista resultante incluye cada predecesor de `atU`.
Una salida simple mueve una suelta en una disposición de $U$ y verifica la transición.
La prueba general enumera continuaciones en $U$.
En ambos casos la función `buena` exige llegar a una disposición exterior en dos pasos adicionales.
Toda salida aceptada da entonces una cadena de cinco pasos.
Si ambas búsquedas fallan, aumenta el contador `T_AT5`.

Las tres búsquedas usan los bloques de la palabra correspondiente y las letras nuevas $9,8,7$.
En cada unión se reutiliza `Pred` solo tras inicializarlo de nuevo con `pon`.
Las mediciones sobre otras ventanas y las reducciones auxiliares no filtran candidatos.
Los ejemplos impresos tampoco deciden descartes.
Con esto quedan probados los dos supuestos del §1. $\square$

**Lectura del registro.** No basta contar los procesos iniciados.
El programa combina los resultados leyendo la salida del proceso hijo, líneas 483 a 509.
Una lectura parcial podría dejar incompletos los totales.
Por eso comprobamos directamente las líneas por par de la parte 6.
La línea de cada par se emite después de terminar su recorrido.
Los 90 índices aparecen una vez cada uno, con su palabra y su ventana correctas.
El primer proceso aporta 44 y el segundo 46.
Cada línea indica cero atascadas de cinco pasos.
Las salidas simples y las demás salidas suman las revisadas en cada línea.

| Revisadas | Salidas simples | Otras salidas | Sin salida |
|---|---|---|---|
| 18 566 306 | 15 338 264 | 3 228 042 | 0 |

Estas cifras coinciden con los totales publicados.
El registro indica cero verificaciones fallidas y cero inconsistencias.

## 6. Consecuencia

**SG12′, asistida por cómputo, candidata.**
Sea $M$ un primer prefijo malo con cima 12.
Supongamos que la cima está en exactamente tres ternas y que 11 cierra exactamente una.
Entonces $W_{10}$ no tiene cuatro parejas.

Supongamos lo contrario.
La [Consecuencia V](CASO_CRUZADO_TRES_TERNAS.md), §5.2, punto 1, da la familia 6.
Tomemos una pila del prefijo hasta 10.
Por SG, §4, su disposición $D''$ sería atascada de cinco pasos.
Su cadena hasta $C$ pasa por una atascada $D'$ y una excepción $D$.
La disposición $C$ es cerrada y pertenece a la lista.
Las tres búsquedas del §5 incluyen $D,D',D''$.
El registro da una salida para cada $D''$ revisada.
Esto contradice el atasco. $\square$

Se mantienen la Consecuencia V, el Lema de la forma y el Lema de la pila de SG.
El cálculo finito sigue siendo parte de la prueba.
Esta auditoría no alcanza la clase $(12,3)$ ni cimas mayores.

## 7. Control breve

[Revisión independiente en dos vueltas](REVISION_COMPLETITUD_SG.md).
[Programa de auditoría](control_completitud.cpp) y [registro](completitud.log).
Desde la carpeta de esta nota se compila con C++17.

~~~sh
clang++ -std=c++17 -O3 control_completitud.cpp -o control_completitud
./control_completitud
~~~

El control incluye el programa publicado con otro nombre para su función principal.
No invoca esa función.
Contrasta sus rutinas con comparaciones directas de letras en orden decreciente.
Verifica las 1 048 576 comparaciones de Gale sobre subconjuntos de diez letras.
También verifica los 90 pares, los tamaños de sus listas y los códigos.
Lee el reparto registrado y comprueba la suma por par.
Compara la compatibilidad con la intersección literal de ternas en 707 400 casos.

Para cada tamaño elegimos un destino fijo, indicado en el registro.
Recorrimos todas las disposiciones de todas las palabras de origen, sin exigir compatibilidad.
Comparamos la lista de `Pred` con la fuerza bruta para ese destino.
También comprobamos `pasoR` y la inversión del código.

| Letras de origen | Palabras | Disposiciones | Predecesores del destino elegido |
|---|---|---|---|
| 7 | 232 | 35 280 | 11 520 |
| 8 | 764 | 385 560 | 40 932 |
| 9 | 2 620 | 4 740 120 | 159 786 |

Para `Cont` comparamos todas las disposiciones de cuatro letras con todas las de cinco.
Hubo 21 308 transiciones entre 29 700 pares.
Finalmente probamos la ampliación de `MapaC` con 40 000 claves.
No hubo discrepancias.
Estos controles complementan la prueba a mano de completitud.
