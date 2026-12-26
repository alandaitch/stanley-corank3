# Revisión del criterio de los tres rayos

25 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [el criterio](CRITERIO_TRES_RAYOS.md) a mano y con un programa propio.
No leí el código ni los registros del autor.
Los criterios tratan $B\to E$ y $C\to B\to E$ con $p=m$.
No hay prueba general.

## 1. Revisión a mano

**Necesidad.** Consideré el umbral $m$ en el segundo hueco hipotético de la izquierda.
El prefijo servidor tendría dos pesadas y el prefijo de origen ninguna.
La regla (ii) permite agregar solo una pesada.
La misma restricción vale desde la derecha.
Los dos tamaños centrales admiten a lo sumo un hueco.
Las tres parejas dan tres huecos, luego cada zona aporta uno.
Si un lado está vacío, la transición es imposible.

En el hueco izquierdo $i$, las reglas para $i-1,i$ quedan forzadas.
Si $i=1$, usamos el prefijo vacío.
Para cada umbral hasta la marca del hueco, las dos desigualdades fuerzan igualdad previa.
Las diferencias de cuentas identifican las letras menores.
Esto impide que el hueco derecho se ancle después de atravesar $t$ desde la derecha.
Esta última restricción corresponde al caso donde $[t]$ da el hueco izquierdo.

**Suficiencia.** Revisé los tres destinos propuestos.
Los cortes hasta el bloque central desde ambos extremos cubren todos los prefijos.
El prefijo inicial de cada extremo admite (ii).
En la segunda fórmula, el tercer prefijo derecho admite (i) porque $z\ge\min(a,b)$.
En la tercera, cancelemos $j$ en la última comparación.
Queda $\{t,s,h\}\preceq\{z,s,v'\}$ por $t<z$ y $h<v'$.
El [Lema H](TRES_PASOS_DOS_PAREJAS.md) repone cada suelta en el lugar requerido de $B$.
Las letras agregadas son menores que $g$.

**Intento fallido.** Intenté reducir siempre a una sola suelta adicional.
Con $c=8$, tomemos $B=1\,[5\,6]\,2\,3\,0\,4$.
Usemos las parejas $\{0,5\},\{2,6\},\{3,7\}$.
La tercera fórmula sirve.
Al borrar $4$, falta una letra posterior a $0$ de valor al menos dos.
Al borrar $1$, queda vacío el lado izquierdo.
Por tanto ninguna de las dos reducciones conserva una continuación.

## 2. Revisión por cómputo

[Programa propio](revision_criterio_tres_rayos/revisar_rayos.cpp) y [registro](revision_criterio_tres_rayos/revisar_rayos.log).

Para cada $c$ recorrí todas las ternas ordenadas $(w,x,y)$ de letras distintas menores que $m$.
Para cada terna recorrí las $(c-2)!$ disposiciones $B$ y las $(c-3)!$ disposiciones $E$.
Para cada conjunto de origen guardé los destinos que sirven ese conjunto.
Comparé los rótulos de mayor a menor mediante las dos reglas del servicio.
La intersección para todos los prefijos de $B$ decide la existencia de $E$.
No usé la ubicación de los huecos para esa decisión.

Comparé con el criterio orientado desde ambos extremos.
El extremo que contiene $t$ pasa la prueba de ese lado automáticamente.
En los casos reducidos comprobé también los destinos explícitos, directamente por prefijos.

| $c$ | Disposiciones con sus marcas | Con continuación | Falsos positivos al ignorar la posición |
|---|---|---|---|
| 6 | 144 | 72 | 0 |
| 7 | 2 880 | 1 632 | 24 |
| 8 | 43 200 | 26 688 | 528 |
| 9 | 604 800 | 398 064 | 8 448 |
| 10 | 8 467 200 | 5 849 952 | 123 744 |

No hubo discrepancias entre el criterio completo y la definición en 9 118 224 casos.
Las tres fórmulas pasaron 36, 96 y 24 controles respectivamente.
El control negativo omite la exigencia de una letra suficientemente pesada después de $t$.
Produce 132 744 falsos positivos.

El control usa perfiles abstractos de las dos últimas palabras.
No exige un predecesor de $B$.
No extrapolé las cuentas a $c>10$.
La prueba del criterio es a mano.

## 3. Revisión a mano de los dos pasos

El criterio del §4 exige que $m$ esté suelta en $C$.
Si $C$ tiene los dos cortes vecinos al hueco de $B$, el anclaje identifica ambos lados.
La letra anclada es necesariamente $m$, pues ninguna otra alcanza ese umbral.
Si falta un corte, la inversión permite tratar el izquierdo.
La pareja que suprime ese corte termina justo donde está el hueco de $B$.
El umbral $m$ de la regla (ii) obliga a que $m$ ya haya aparecido.
La desigualdad restante y la longitud del sufijo dan exactamente (b).

En (a), los prefijos de tamaño fijo quedan dominados por las mayores letras laterales.
En (b), el intercambio deja una grande a cada lado.
Cuando hace falta, $s,h$ están disponibles a la izquierda antes del intercambio.
Los prefijos hasta terminar $Z$ usan (ii).
En los que incluyen a $m$, las dos sustituciones reducen las letras $m,n$.
La pareja $Q$ elimina el único corte intermedio que faltaría comprobar.
Después de $Q$ basta la comparación entre sufijos.
El orden de $R$ coloca su máxima al final.
Esto verifica también la condición de posición del último paso.

La negación simultánea de (a) y (b) da las tres condiciones del §5.
Solo la pareja final puede contener grandes en la orientación elegida.
Si las únicas sueltas son $m,x$, caben a lo sumo tres grandes.
Las tres marcas ya agotan esa cantidad.
Así se fuerza el final $x\,[w\,y]$.
La recíproca usa que las tres marcas son las únicas grandes.

## 4. Control independiente de los dos pasos

[Programa](revision_criterio_tres_rayos/revisar_origen.cpp) y [registro](revision_criterio_tres_rayos/revisar_origen.log).
Este programa reutiliza las comparaciones y las tablas del §2 de esta revisión.
Primero calcula todas las $B$ con continuación mediante las reglas de servicio.
Luego intersecta esa familia con los servidores de cada prefijo de $C$.
Así decide la existencia real de una cadena sin aplicar los criterios.

Comparé esa decisión con las condiciones (a) y (b) y con la forma del §5.
En cada caso abierto construí además un destino de la prueba.
Comprobé $C\to B$ literalmente y la existencia de algún $E$ para ese destino.
Para (b) usé la primera pareja admisible de la orientación encontrada.
Si hacía falta el intercambio, elegí la máxima de la izquierda y la primera de la derecha.

| $c$ | Casos | Abiertas | Compatibles | Abiertas compatibles |
|---|---|---|---|---|
| 6 | 252 | 144 | 180 | 96 |
| 7 | 6 768 | 4 932 | 4 608 | 3 084 |
| 8 | 136 800 | 112 608 | 90 720 | 69 864 |
| 9 | 2 592 000 | 2 288 412 | 1 684 800 | 1 416 420 |
| 10, solo compatibles sin genéricas | 378 000 | 377 856 | 378 000 | 377 856 |

Hasta $c=9$ recorrí todos los bloques posibles de $C$ con $m$ suelta.
En cada caso se cuentan todas las asignaciones ordenadas de las marcas.
La compatibilidad de las tres palabras pide también que $x$ esté suelta.
Para $c=10$ recorrí únicamente las disposiciones con $m,x$ como únicas sueltas.
No se exige que $C$ tenga predecesor.

Sin genéricas verifiqué directamente las dos direcciones de la descripción del §5.
Hay 12 cerradas para $c=6$, 24 para $c=8$ y 144 para $c=10$.
No hallé discrepancias.
Las dos comprobaciones finitas son independientes de la prueba a mano.

### Reproducción

Desde la carpeta de esta revisión, compilá ambos programas con C++17.
El segundo incluye el archivo fuente del primero.

~~~sh
clang++ -std=c++17 -O3 revisar_rayos.cpp -o revisar_rayos
./revisar_rayos
clang++ -std=c++17 -O3 revisar_origen.cpp -o revisar_origen
./revisar_origen
~~~

## 5. Segunda vuelta

**Dictamen favorable.** Releí los seis apartados del texto con los cambios.
El §3 explicita por qué existe la máxima izquierda con las tres marcas juntas.
El §5 exige cierre al deducir que solo las tres marcas son grandes.
La recíproca explicita la misma restricción sobre las grandes.
El ejemplo del §6 falla por la posición final de $t=0$.
Sus dos lados sí contienen grandes.
Todas las cifras tabuladas en el §6 coinciden con mis recuentos independientes.
Esta revisión tampoco presupone la existencia de un predecesor de $C$.
