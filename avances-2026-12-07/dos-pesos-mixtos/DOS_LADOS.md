# Dos intervalos de letras superiores a los lados de una o dos parejas mixtas

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. El empalme

Usamos la pila virtual de [Mixtas constantes](MIXTAS_CONSTANTES.md) para tres clases $A,B,C$ con pesos enteros positivos $\alpha\ge\beta\ge\gamma$ y tamaños $a,b,c$. Denotamos por $X,L,S$ los bloques $BC,BB,CC$, respectivamente. Sean $s\ge1$ las parejas $X$ que queremos en la primera fila de $A$, con $s\le\min(b,c)$. Sean $p=b-s$, $q=c-s$. La cantidad de mixtas en la última fila de $B$ en orden de inserción es $k$, con $0\le k\le\min(b-1,c)$. Se usa la elección de $k$ de [Dos primeras, §1](DOS_PRIMERAS.md). El empalme entre las dos palabras sirve para cualquier $k$ en ese intervalo. La cuenta de las ternas inferiores sigue usando el valor del calendario de Dos primeras.

**Lema de los dos lados.** Supongamos $p,q$ pares. Se puede exigir que en la primera fila de $A$ haya una subpalabra
$$
 L X^t S,\qquad t=\min(s,2),
$$
omitiendo $L$ si $p=0$ y $S$ si $q=0$. Las $s$ parejas $X$ están cerradas. Las demás letras pueden ir todas en parejas puras. Se admite abrir cualquier subconjunto de estas últimas.

La [frontera de tres letras](FRONTERA_TRIPLES.md) daba otro contacto, con todas las $X$ al principio y atención a las cantidades impares. Aquí la pareja pura de cada lado queda disponible para recibir por el lado interior un tramo de letras $A$, aun si hay otras parejas $X$ fuera de la subpalabra.

**Convenciones.** La palabra superior $P$ de $A$ usa $b,c$ letras. La inferior $R$ de $B$ usa $b-1,c$. Comprobamos los cortes de $R$ con todas sus parejas puras abiertas y los de $P$ con las puras cerradas. Si el corte de $P$ menos el de $R$ tiene $i$ letras $B$ y $j$ letras $C$ de diferencia, basta que $i,i+j$ valgan cero o uno, pues entonces la diferencia de pesos pertenece a $[0,\beta]$. Se permiten estos empalmes auxiliares de [Tres pesos con clase superior fija, §5](TRES_PESOS_TABLA.md).

- Se puede anteponer $X$ en ambas palabras, o $LS$ en $P$ y $XX$ en $R$. Las masas iniciales coinciden y el corte interior inferior de $XX$ alcanza el final de $L$ con avance $\beta-\gamma$.
- Se puede añadir al final $L,S,XX$ en $P$ frente a $BB,CC,BBCC$ en $R$ respectivamente. La masa de $P$ lleva una ventaja de $\beta$ antes del añadido. Para $BBCC$ los cuatro cortes usan el comienzo superior, el final de la primera $X$ dos veces y el final de la segunda $X$.
- Una vez hecha la construcción se puede reflejar **toda** la pila inferior junto con $P$. Para una diferencia $\delta$ en una ventana de ancho $w$, las masas totales difieren en $w$ y la diferencia reflejada es $w-\delta$. La proyección monocroma de $C$ sigue siendo admitida pues la primera fila de $B$ sigue teniendo unos y doses en unidades de $\gamma$.

El resto de las filas de $B$ se obtiene como en [Cinco tipos sin cota, §5](CINCO_TIPOS_SIN_COTA.md). Antes de cualquier reflexión, $R$ tendrá las $X$ al principio, con una posible $C$ suelta inmediatamente antes de la última $X$. En la cola todas las letras de cada color se pueden emparejar consecutivamente salvo una por color a lo sumo, contando la posible $C$ excepcional. Si $k>0$ y sobra una $C$, puede estar al inicio de la cola o en aquel sitio excepcional. Con $k=0$ no hay bajada de cantidad de $X$ y la $C$ sobrante puede estar en cualquier lugar. Estas condiciones permiten todos los cupos inferiores, según la [comprobación de Dos primeras, §4](REVISION_DOS_PRIMERAS.md). Abrir parejas puras de $P$ agrega cortes y cerrar parejas puras de $R$ los quita.

## 2. Cuando $k\ge s$

Quitamos primero $s-t$ parejas $X$ comunes. Sea $l=k-s$.

Si $l=0$ se tiene $p\ge2$. Tomamos
$$
 P=L X^t S,\qquad R=X^t B CC
$$
si $q>0$, omitiendo $S$ y $CC$ si $q=0$. El corte de la $j$-ésima mixta inferior alcanza el final de $L X^{j-1}$ con avance $\beta-\gamma$. La $B$ siguiente alcanza el final de $L X^t$ con avance $\beta$ y la cola $CC$ admite el añadido de §1. Se completa con pares al final.

Si $l>0$ se tiene $p\ge l+1$, $q\ge l$. Ponemos $u=1$ cuando $l$ es impar y $u=2$ cuando es par. Tras $(l-u)/2$ prefijos de tipo $LS$ frente a $XX$, usamos
$$
 P=L X^t S,\qquad
 R=\begin{cases} X^{t+1} C&u=1,\\ X^{t+2} B&u=2.\end{cases}
$$
En la segunda rama añadimos además una $L$ al final de $P$ frente a la $B$ final escrita en $R$. En efecto, $p-l\ge2$ en esta rama por paridad. El avance para las primeras $t+1$ mixtas es $\beta-\gamma$. En la primera rama el corte tras la $C$ usa el final de $S$ con avance $\beta$. En la segunda, el corte tras $t+2$ mixtas coincide con ese final y la última $B$ usa la $L$ añadida con avance $\beta$. Lo restante se completa con pares iguales al final.

## 3. Cuando $k<s$

Si $s-k$ es par quitamos $k$ prefijos comunes $X$ y usamos la fila $(2,0)$ de la tabla. Si $s-k$ es impar y $k>0$, quitamos $k-1$ y usamos la fila $(2,1)$. Si $k=0$ y $s$ es impar usamos $(1,0)$ para $s=1$ y $(3,0)$ para $s\ge3$. El par que identifica cada fila cuenta las mixtas de $P,R$ en el núcleo.

Cada casilla se lee como palabra superior, palabra inferior y lista de testigos. Los índices indican el bloque de la palabra superior cuyo final sirve al corte después de cada bloque inferior, desde uno. Cada núcleo usa dos letras puras de cada color con inventario positivo y ninguna de los colores ausentes en las letras puras.

| Fila | $p=q=0$ | $p=0,q>0$ | $p>0,q=0$ | $p,q>0$ |
|---|---|---|---|---|
| $(1,0)$ | X, C, 1 | XS, CCC, 112 | LX, BBC, 112 | LXS, BBCCC, 11223 |
| $(2,0)$ | XX, CCB, 112 | XXS, BCCCC, 11223 | LXX, BBBCC, 11223 | LXXS, BBCCBCC, 1122334 |
| $(3,0)$ | XXX, CBBCC, 11223 | XXSX, CCBBCCC, 1122334 | LXXX, BBCCBBC, 1122334 | LXXSX, BBCCBBCCC, 112233445 |
| $(2,1)$ | XX, XC, 12 | XXS, XCCC, 1223 | XXL, XCBB, 1223 | SXXL, CXCCBB, 122334 |

Las cifras se verifican por el criterio de §1. En $(2,0)$ el número de $C$ de la cola inferior es par, así que la tabla permite reponer también un prefijo común no vacío. En $(2,1)$ la $C$ sobrante puede quedar al principio de la cola o inmediatamente antes de la última $X$. Las otras dos filas no necesitan prefijo. Tras el núcleo, la diferencia entre el número de $X$ superiores pedido y el ya usado es no negativa y par. Se agregan las que faltan al final, por pares frente a $BBCC$, y se completan los lugares puros restantes. Finalmente en las dos últimas casillas de $(2,1)$ se refleja la pila para obtener el sentido pedido. Esto demuestra el lema. $\square$

[Revisión independiente](REVISION_DOS_LADOS.md). [Dos tramos](DOS_TRAMOS.md) da un criterio aritmético para las llegadas. Aplicarlo requiere comprobar por separado los cambios de la subpalabra entre los tramos.
