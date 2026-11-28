# Tres multiplicidades en espacios con rectas mixtas cortas

Sean $A>C>b$ los tres pesos presentes.
Los tamaños de sus clases de color son $n_A,n_C,l$ respectivamente.
Cada recta no ordinaria con más de un color tiene tres puntos.
Las rectas monocromáticas admiten cualquier longitud.
Sea $R$ el número de triples con los tres colores.
Escribimos $T_{ccb}$ para las triples con dos puntos de peso $c$ y uno de peso $b$.
Análogamente definimos $T_{cbb}$.

**Teorema.** El vector $h$ del dual es una O-sucesión pura en los siguientes casos.

1. $R=0$, para todos los valores de $n_A,n_C,l$.
2. $l$ es par, $1\le R\le l$ y $2\lceil T_{ccb}/l\rceil+1\le n_c$ para $c=A,C$.

En particular, basta que $n_A,n_C\ge3$ y $l$ sea par con $l\ge n_A n_C$.
Esta última condición permite los diez tipos posibles de triples.

## Las dos restricciones internas

Ordenemos los colores como $C,A,b$, con cada color consecutivo.
La restricción a los primeros $n_C+n_A$ puntos tiene solamente dos pesos.
El [resultado de dos pesos](DOS_PESOS_MIXTAS.md) realiza sus correcciones internas mediante subconjuntos de ápices uniformes.
Podemos reflejar su orden y sus dos ejes exteriores.
Así obtenemos precisamente la disposición $C,A$, terminando en el peso máximo $A$.
Una restricción colineal se trata retirando todos sus ápices internos.
La restricción de color $b$ tiene un solo peso.
Usamos su certificado simple dilatado, también como subconjunto de ápices uniformes.
Esto cubre todas las rectas monocromáticas.

Cada uno de esos dos tratamientos modifica únicamente sus celdas internas.
La altura perdida en una celda depende sólo de los subintervalos retenidos dentro de ella.
Véase [la fórmula de columnas](PRIVADAS.md).
Por consiguiente, ambas correcciones internas permanecen al decidir las celdas entre los bloques.
Faltan las triples que tocan tanto el grupo de mínimos como su complemento.

## Parejas de filas

Llamemos $h=n_A+n_C$. Numeremos las clases desde cero.
Cada pareja de posiciones consecutivas $i,i+1<h$ puede reservar una franja de $0\le d\le l$ columnas.
Borramos en su primera fila las $d$ celdas iniciales con extremos en clases mínimas.
En índices de cortes, son $(i,j)$ para $h-1\le j<h-1+d$.
Para cada una conservamos la celda vecina en la segunda fila, cuando existe.
El intervalo vacío tiene altura cero.

La pérdida en cada celda borrada es exactamente $w_{i+1}$.
Acortar por la izquierda cuesta al menos $w_{i+1}$, y su vecino logra esa pérdida.
Para mantener la fila, un subintervalo retenido debería terminar antes de $h-1$.
En ese caso se pierde, entre otras, la clase de posición $h-1$.
Ésta pesa $A\ge w_{i+1}$.
Con una sola clase interior el mismo cálculo usa el intervalo vacío.
El triple obtenido tiene pesos $w_i,w_{i+1},b$.
Este argumento vale también cuando entre la pareja y las columnas existe un color intermedio.

En las $l-d$ columnas restantes, con $d>0$, habilitamos posiciones alternas entre ambas filas.
La segunda fila recibe la primera. La primera fila recibe la segunda, y así sucesivamente.
Cada lugar habilitado conserva el vecino horizontal anterior en su fila.
En la primera columna de la segunda fila ese vecino pertenece a la franja conservada.
Cuando el vecino es vacío, la única clase interior pesa $b$.
En todos los casos la pérdida exacta resulta $b$, el menor de los pesos.
La contribución tiene entonces pesos $w_i,b,b$ para la fila de posición $i$.
Si $d=0$, cada fila tiene $\lfloor l/2\rfloor$ lugares alternos de ese tipo.
Lo mismo vale para cualquier fila individual sin pareja, incluso la última fila pesada.

## Sin triples arcoíris

Dentro del bloque de color $c$ reservemos sus $k=\lfloor n_c/2\rfloor$ parejas consecutivas.
Escribamos $t=T_{ccb}$ y $e=T_{cbb}$.
La unicidad de las parejas de puntos da
$$t\le lk,\qquad e\le n_c\lfloor l/2\rfloor,\qquad 2(e+t)\le n_cl.$$
En efecto, cada mínimo participa en hasta $k$ triples con dos puntos de color $c$.
Cada punto de color $c$ participa en hasta $\lfloor l/2\rfloor$ triples con dos mínimos.
Cada triple considerada consume dos parejas entre esos colores.

Distribuyamos $t$ columnas entre las parejas, activando exactamente $\min(k,t)$ de ellas.
Esto es posible porque cada una soporta $l$ columnas.
Para $l$ par, sobreviven $n_cl/2-t$ lugares alternos, suficientes para $e$.
Para $l$ impar, quedan $n_c\lfloor l/2\rfloor+\min(k,t)-t$.
Si $t\le k$, alcanza la segunda cota.
Si $t\ge k$, quedan $\lfloor n_cl/2\rfloor-t$, y alcanza la tercera.
Elegimos exactamente $e$ lugares.
Las filas de colores $C,A$ son disjuntas, así que completamos ambos colores independientemente.

## Con triples arcoíris

Reservemos la pareja formada por la última $C$ y la primera $A$.
Su franja tiene $d=R$ y aporta exactamente los triples arcoíris.
Dentro de cada color quedan $n_c-1$ filas para sus parejas homogéneas.
La hipótesis garantiza capacidad para distribuir $T_{ccb}$ columnas entre ellas.

Sea $l=2m$. Cada fila sin uso profundo conserva $m$ lugares superficiales.
Una pareja activa con $d$ columnas pierde $\lceil d/2\rceil$ en la primera fila.
La segunda pierde $\lfloor d/2\rfloor$.
Por tanto una pareja homogénea pierde $d$ lugares de su propio color.
La pareja mixta pierde como máximo $\lceil R/2\rceil$ de cada color.
Quedan por lo menos $n_c m-T_{ccb}-\lceil R/2\rceil$ lugares para $T_{cbb}$.
Las parejas entre ambos colores $c,b$ satisfacen
$$2T_{ccb}+2T_{cbb}+R\le n_cl.$$
Al ser $n_c l$ par, la cota entera resultante prueba la suficiencia.
Todas las modificaciones producen exactamente sus cajas por la fórmula de pérdidas.
El ideal de los ápices retenidos es puro y tiene el vector buscado.

Finalmente $R\le n_A n_C$ por las parejas de ambos colores.
También $T_{ccb}\le\binom{n_c}{2}$ por las parejas del propio color.
Si $l\ge n_A n_C$ y ambos tamaños son al menos tres, obtenemos
$$T_{ccb}/l\le (n_c-1)/6\le \lfloor(n_c-1)/2\rfloor.$$
Esto demuestra el último enunciado. ∎

tres_pesos_sin_arcoiris.py verifica las alturas y el polinomio para el primer caso.
tres_pesos_con_arcoiris.py verifica los casos positivos del segundo criterio.
