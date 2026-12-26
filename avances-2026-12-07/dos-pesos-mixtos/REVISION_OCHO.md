# Revisión independiente de la pila con ocho exteriores

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen.** Verifiqué el argumento por columnas a partir de las definiciones de contracción y escalera.
La parte finita tiene 220 multiconjuntos de firmas.
En 219 hay pila con los incrementos pedidos.
El único fallo es imposible en un espacio lineal.
Esto prueba Stanley en el caso de ocho exteriores de peso común y rayos de tamaño a lo sumo tres, junto con [RECTA_PERFILES](RECTA_PERFILES.md).
El certificado por columnas es virtual.

## 1. Qué se conserva al permutar entradas

Sea $T$ la recta y $Q$ su exterior de $n$ puntos, todos de peso $w$.
Consideremos un orden real de borrado de $Q$.
Al borrar un punto, sus rectas hacia el resto dan la composición de la contracción.
Todavía están todos los puntos de $T$.
Cada uno produce exactamente una clase con su peso base, aunque no haya otros exteriores en su rayo.
Dos puntos de $T$ producen clases distintas.
Las otras clases tienen base cero.
El último exterior deja solo la recta, de rango dos.
Por tanto desaparece el término de rango tres que ya no tiene generadores.
Esto usa el [argumento por soportes y contracción de D′, §6.2](../../continuacion-2026-11-27/informe.md).

Fijemos un rayo de $s$ puntos por un centro $p$ de $T$.
En los borrados de esos puntos la clase de $p$ recibe incrementos en unidades de $w$ iguales a $s-1,s-2,\dots,0$.
Para una recta de $s$ puntos enteramente en $Q$, los mismos incrementos se toman sin el cero final.
Cada una de esas rectas contribuye una columna separada.
Cada par de $Q$ contribuye una unidad de incremento en el borrado de su primer extremo.
En la fila con $r$ exteriores restantes, la suma es $r$.

Reordenando los incrementos dentro de cada columna se conserva el multiconjunto global de partes positivas, incluidas las bases.
Si se conservan las sumas de fila, también se conserva la masa de cada piso.
Como el espesor es siempre $w$, la fórmula de la [pila virtual con espesores, §1](../../avances-2026-11-28/estrategia/PROPUESTA.md) depende solo del multiconjunto global de partes, del número de pisos y de la masa final.
En particular $\sum_s(|\pi_s|-1)$ se conserva.
La igualdad de series se sigue sin suponer que las nuevas filas sean contracciones reales.

Cada fila tiene al menos dos partes positivas por los centros de $T$.
Si un prefijo presenta una subida de cero o uno en incrementos entre $r-1$ y $r$, su masa sube cero o $w$.
Un corte propio de la fila $r-1$ queda propio al comparar el mismo prefijo en $r$.
Esto vale incluso si aparecen o desaparecen columnas de base cero.
La masa del prefijo sigue positiva y la del sufijo no baja.
Es la ventana de anidamiento, en el sentido correcto porque el orden de los pisos es $n-1,\dots,0$.
Quedan probados cierre y pureza.
Los centros sin incrementos pueden agregarse en columnas constantes.

## 2. Reducción a firmas finitas

Si no cubre la condición de dos cadenas, hay una anticadena de tres perfiles.
Se ve ordenando por $(t,t+b)$ y usando las longitudes de las subsucesiones decrecientes de la segunda coordenada, como en la [revisión de la recta, §3](REVISION_RECTA_PERFILES.md).
Para $n=8$ el primer valor $t+b$ de la anticadena debe ser cuatro.
El último debe ser al menos dos.
Las tres coordenadas $t$ son necesariamente $0,1,2$ y las segundas coordenadas son $4,3,2$.
Así hacen falta tipos $(t,b)=(0,4),(1,2),(2,0)$.

La primera partición empareja todos los puntos de $Q$.
Una recta enteramente en $Q$ toma a lo sumo un punto de cada pareja.
Por tanto mide a lo sumo cuatro.
Una columna de centro tiene $t$ doses y $t+b$ unos.
Una recta pura de tamaño dos o tres da la misma firma que un centro con un par o una terna.
Una recta pura de cuatro da la firma $(3,2,1)$.
La base no afecta el control de prefijos.
Las tres columnas obligatorias cuestan $4+5+6=15$ y queda presupuesto $\binom82-15=13$.
El recorrido permite repeticiones y admite los diez tipos no vacíos sin imponer más condiciones geométricas.

## 3. Comprobaciones propias

El [verificador](segmentos/revision_ocho.py) no importa código del proyecto.
Genera las familias por costo restante y los vectores por permutación de cada firma completada con ceros.
Resta cada vector candidato de la lista de sumas restantes.
Exige que esa lista empiece en cero o uno y que sus diferencias sucesivas sean cero o uno.
Esto equivale a la condición de prefijos, porque las sumas finales son $0,1,\dots,7$.
Se comprueba cada matriz encontrada desde cero por filas, prefijos y firmas.
El programa registra una búsqueda restringida adicional.

| Máximo de columnas binarias anteriores a la última no binaria | Familias sin testigo |
|---|---:|
| 0 | 9 |
| 1 | 2 |
| 2 | 1 |

El único multiconjunto pendiente contiene las tres firmas obligatorias, cuatro $(2,1)$ y una $(1)$.
Lo controlé con otro procedimiento.
Se fijan los 1.680 órdenes distintos de sus ocho columnas.
Para construir una fila desde la anterior se elige, columna por columna, la diferencia de prefijo $e\in\{0,1\}$.
Si la diferencia previa era $d$, la nueva entrada debe ser la de la fila anterior más $e-d$.
Se empieza con $d=0$ y se termina con $e=1$.
Cada valor positivo debe estar aún disponible.
Con un cero debe quedar suficiente espacio para los positivos.
Esto agota las filas y matrices posibles para cada orden.
No hay ninguna.

**Descarte a mano.** El fallo tiene siete ternas de $Q$ y siete pares simples.
De $K_8$ quitamos las aristas de las siete ternas, que son disjuntas en aristas, y luego el emparejamiento perfecto del primer centro.
Cada vértice de grado siete perdió una cantidad par por las ternas y uno por el emparejamiento.
Queda un grafo simple de tres aristas y grados pares.
Es un triángulo.
Pero el centro de perfil $(1,3)$ exige dos aristas disjuntas entre esas tres.
Es imposible, también si algunas columnas de firma $(2,1)$ tienen base cero.
No hace falta la imposibilidad computacional para este descarte, solo el control positivo de las 219 familias restantes.

**Ideales completos.** Armé doce ideales con cuatro geometrías y tres combinaciones de pesos.
Hay ejemplos con una recta de cuatro enteramente exterior, con dos ternas puras y con un centro de columna constante.
El programa comprueba los pares, deriva las columnas de un borrado real, arma cada escalera y verifica todos los descensos, los maximales y el conteo por grado.
Calcula $h$ de forma independiente por complementos generadores.
Los doce controles pasaron.
Son ejemplos y no reemplazan la prueba simbólica.

Desde esta carpeta ejecutá `python3 segmentos/revision_ocho.py`.
[Registro](segmentos/revision_ocho.log).

## 4. Tramo binario para todo tamaño

**Dictamen matemático.** El criterio de márgenes y las dos variantes de [COLUMNAS_RAYOS](COLUMNAS_RAYOS.md) son válidos.

Sean $S$ el conjunto de incrementos del prefijo ya construido y $U$ el estado al que se quiere llegar.
Las sumas de fila que faltan son $d_r=|U\cap[1,r]|-|S\cap[1,r]|$, con $d_0=0$.
En un orden fijo de columnas binarias, supongamos que existe una matriz con esas sumas y las sumas de columna prescritas.
Para cada fila $r$ y prefijo $j$ de esa matriz sea $P_{rj}$ su suma parcial.
Entre todas las matrices con esos márgenes minimicemos lexicográficamente
$$
 \left(\sum_{r,j} P_{rj}^2,\quad \sum_{r,j} c_r P_{rj}\right).
$$
Tomamos $c_0=0$ y $c_r-c_{r-1}=1$ si $r\in S$, y $-1$ en otro caso.
El mínimo existe por finitud.

Fijemos filas consecutivas $r-1,r$.
En las columnas donde difieren se alterna la posición del uno.
Se comienza en la fila de menor coeficiente.
La diferencia de las sumas entre las filas $r$ y $r-1$ es $[r\in U]-[r\in S]$.
Si coinciden, hay un número par de desacuerdos.
En otro caso, precisamente la fila con menor coeficiente necesita un uno más.
Por eso se conservan los márgenes.

En cada prefijo se conserva la suma de las dos filas.
La alternancia minimiza la suma de cuadrados para ese prefijo.
La mejora es estricta si antes había una diferencia de valor absoluto mayor que uno.
Si todos los cuadrados ya eran mínimos, en cada prefijo con suma impar la alternancia favorece al coeficiente menor.
Entonces la segunda función disminuye estrictamente si había alguna diferencia con el signo equivocado.
Las demás filas permanecen iguales en ambas funciones.
Por minimalidad se cumplen simultáneamente las condiciones de todas las parejas de filas.
La necesidad de los márgenes es inmediata.
El criterio de flujo incluye todas las restricciones de corte porque, para un conjunto de $t$ columnas del lado de la fuente, la peor elección suma las $t$ cargas mayores.
Al tomar $S=J_1$ y $U$ igual al complemento de $J_2$, la diferencia de prefijos requerida coincide exactamente con los márgenes de la variante en dos lados.
Cada lista suma sus propios saltos sin colisiones por la hipótesis de disjunción interna.

El [control pequeño](segmentos/revision_sufijo.py) enumera matrices binarias con $2\le n\le6$ y una a tres columnas.
Para cada par $S,U$ compara los márgenes ordenados alcanzados antes y después de exigir las diferencias de prefijos.
En 39.798 matrices y 9.105 datos de márgenes con $S,U$ fijados hubo igualdad.
[Registro](segmentos/revision_sufijo.log). Se reproduce con `python3 segmentos/revision_sufijo.py`.

**Saltos disjuntos.** Ordenar cada columna no binaria en forma no decreciente, con los ceros al principio, produce saltos de uno.
En efecto, un grupo máximo de tamaño $h+1$ da todos los valores desde uno hasta $h$.
Hay a lo sumo $n-1$ entradas positivas.
Si las posiciones de los saltos son disjuntas, cada prefijo ya cumple la condición.
Tomamos $U$ completo. Entonces $|S|=H=\sum h$.
El costo de cada columna no binaria es a lo sumo $nh/2$ porque $\binom s2\le sh/2$ para cada grupo y la suma de tamaños es a lo sumo $n$.
Esto incluye las rectas puras.
Así $\sum_r d_r\ge n(n-1-H)/2$.
Sea $D=n-1-H=\max_r d_r$.
Con $D=0$ no quedan columnas binarias positivas.
Si $1\le t\le D$, la suma de $\min(t,d_r)$ es al menos $t\sum_r d_r/D\ge tn/2$.
Cada columna binaria cuesta a lo sumo $n/2$.
Con $t>D$ se usa la suma total.
Se satisfacen todas las desigualdades de Gale y Ryser y el criterio anterior concluye.

## 5. Un límite con nueve exteriores

**Dictamen.** El ejemplo de nueve exteriores es realizable.
Impide tanto (P) para las columnas prescritas como las dos listas de RECTA_PERFILES para los perfiles reales.
No refuta Stanley.

Numeremos los exteriores de uno a nueve.
Tomemos ocho puntos en $T$ con estos rayos de tamaño al menos dos, en orden de pesos uno a ocho.

| Peso | Rayos |
|---:|---|
| 1 | $12,34,56,78$ |
| 2 | $146,25,38$ |
| 3 | $135,247$ |
| 4 | $179$ |
| 5 | $239$ |
| 6 | $268$ |
| 7 | $367$ |
| 8 | $458$ |

Los rayos de cada fila son disjuntos.
Completamos cada fila con los rayos unitarios faltantes.
Los 30 pares exteriores usados en la tabla son distintos.
Solo quedan $18,49,57,59,69,89$, que declaramos rectas de dos puntos.
La recta $T$ cubre los pares internos y las particiones cubren los pares mixtos.
Así cada par pertenece a una sola recta y hay rango tres.

Los tres primeros perfiles $(0,4),(1,3),(2,2)$ son incomparables dos a dos.
Como el peso común exterior es nueve, todas las llegadas son livianas.
La regla (1) de RECTA_PERFILES exigiría un refinamiento en cada paso.
Cada lista contiene a lo sumo uno de esos tres puntos.

En (P), restar las diferencias de dos prefijos consecutivos da
$|k_{rj}-k_{r-1,j}|\le1$ para cada columna.
La fila cero es nula.
Para los cinco últimos centros la columna contiene un dos, un uno y solo ceros en las demás posiciones.
Justo antes de alcanzar el dos necesita el único uno.
Si el dos no estuviera en la última fila, haría falta otro uno después.
Por tanto las cinco columnas tienen $k_{7j}=1$ y $k_{8j}=2$.
Suman diez en la fila de suma ocho.
Esto contradice (P) en todo orden de columnas.
