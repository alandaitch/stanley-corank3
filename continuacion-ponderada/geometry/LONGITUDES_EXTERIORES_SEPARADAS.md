# Un centro libre y dos intervalos de longitudes exteriores

Sea $p$ un punto de peso libre con $W$ puntos exteriores de igual peso positivo.
Sea $G$ la tercera cardinalidad entre los rayos por $p$.
Con menos de tres rayos aplicamos el teorema de dos rectas.

**Teorema 1.** Supongamos que toda exterior contiene hasta tres puntos, o al menos $2G-3$.
El vector $h$ del dual es una O-sucesión pura.

**Teorema 2.** Fijemos $s\ge3$ y permitamos hasta $s$ puntos en el primer intervalo.
La conclusión vale bajo $W\ge C(s+1)^2$, con una constante absoluta computable.
No se acotan $G$, los pesos, ni la cantidad y la longitud de las rectas mayores.
Ambos resultados siguen valiendo si, en la rama con principal exterior, ésta se aparta previamente.

**Reducción.** Procedamos según el [criterio lateral y los dos casos principales](TERCER_RAYO_FIJO.md).
Un fallo de tamaño hasta cuatro ya tiene una pared conocida.
Sea $t\ge5$ el tamaño de un rayo que falla. Entonces $t\le G$.
Sean $r,B$ los dos mayores rayos; ambos alcanzan $t$.
Sea $n\ge3$ la cantidad de rayos de tamaño al menos $t$.
Escribamos $H$ para la máxima longitud exterior.

Cuando $Q=H\ge r$ apartamos una exterior máxima y ponemos $U=W-H$.
Cuando $Q=r>H$, ponemos $V=W-r$ y conservamos todas las exteriores.
En cada caso sea $T=\sum(\ell-t+1)^+$ sobre las rectas conservadas.
Las cotas del fallo lateral son
$$ T\le(t-1)n-r-t\quad(Q=H),\qquad
T\le(t-1)n-2t+1\quad(Q=r>H).$$

## Colocación de todas las exteriores de longitud desde $2t-3$

Sea $d=t-3$. Las entradas a reservar son $h=\ell-t+1\ge d+1$.
Cada una pide un triángulo de grado $h+d$.
Tres entradas se fusionan dentro del triángulo de grado $h_1+h_2+h_3+d$.
Los tres vértices sirven, porque dos grados cualesquiera suman estrictamente menos que el total.
Sea $T'\le T$ la suma de todas las entradas reservadas.

Cuando $Q=H$, agregamos primero $D_{H-2}$ en el origen.
Tenemos $U\ge r+B+(t-1)n-2t$, contando puntos fuera de la principal.
Así $U-r\ge T+r+B-t\ge T+t$.
Desde cada origen $(H-1,0)$ y $(0,H-1)$ cabe un triángulo de grado $U-r$.
Ambos están dentro de $D_{W-r-1}$, contenido en la escalera.

Si hay una cantidad impar de entradas reservadas, fusionamos hasta obtener un solo grupo.
Su grado es hasta $T'+d$. Lo situamos en cualquiera de los dos orígenes.
Ante una cantidad par positiva, apartemos una entrada original.
Las demás forman una cantidad impar y pueden fusionarse en un grupo.
Situemos la entrada original desde $(H-1,0)$, y el grupo desde $(0,H-1)$.
Individualmente caben, pues ambos grados son hasta $T'+d$.
La entrada original tiene altura a lo sumo $H-2$.
El grupo empieza en altura $H-1$. Por eso quedan disjuntos.
Si no quedan entradas, basta el triángulo principal.

Consideremos $Q=r>H$. Si hay alguna exterior reservada, toca al menos $2t-3$ rayos.
Los rayos de tamaño menor que $t$ aportan entonces por lo menos $(2t-3-n)^+$ puntos.
Así
$$V\ge B+t(n-2)+(2t-3-n)^+.$$
Resulta $V-1-T\ge B+n-2+(2t-3-n)^+\ge B+2t-5$.
Tras las fusiones quedan hasta dos grupos.
Sus grados suman hasta $T'+2d$, estrictamente menos que $V-1$.
Por tanto los vértices de $D_{V-1}$ admiten ambos grupos.

## Superficie disponible

Sean $F$ los sitios restantes de la escalera y $S=|F|$.
Los sitios de $F$ cuentan las parejas pagadas por las exteriores inferiores a $2t-3$.
La principal ya fue retirada, si correspondía.
En las reservadas tenemos
$$
\frac{\ell(\ell-1)}{\ell-t+1}
=\ell+t-2+\frac{(t-1)(t-2)}{\ell-t+1}
\le H+2t-3.
$$

Para $Q=H$ escribamos $s_0=H+m$ para el número total de rayos.
La máxima exterior evita $m$ rayos. De ahí
$$U\ge r+B+(t-1)n-2t+m\ge r+2t-3+m.$$
La [cuenta de áreas entre rayos](TERCER_RAYO_FIJO.md), usando $T\le U$, ahora da
$$
2S\ge2(H-1)U+U(U-r)-(H+2t-3)T\ge U(H-r+U-2t+1).
$$
Así $2S\ge U(s_0-2)$. También $2S\ge U(U-2t+1)$ porque $r\le H$.
Como $U\ge3t-3$ y $t\ge5$, esta última cota implica $S\ge U^2/8$.
La exterior dominante ya resuelve $H\ge3U$. Fuera de ese caso $W<4U$.

Para $Q=r>H$, con alguna exterior reservada, la misma cuenta de incidencia da
$$2S\ge VW-(H+2t-3)T\ge V(V-2t+3).$$
Aquí $V\ge4t-6$ por la cota que incluye los rayos pequeños.
Entonces $S\ge V^2/4$. Sin exteriores reservadas, $S$ vale toda el área, al menos $VW/2$.
El [rayo dominante](RAYO_DE_TRES_SEPTIMOS.md) resuelve $7r\ge3W$. En el resto $V>4W/7$.
En ambas ramas obtuvimos $S\ge W^2/128$ fuera de los casos ya resueltos.

**Cierre del teorema 1.** Todas las exteriores restantes tienen dos o tres puntos.
Sean $e_2,e_3$ sus cantidades. Se cumple $S=e_2+3e_3$.
Cuando $Q=H$, tenemos $U\ge12$ y $s_0\ge3$.
Así $2S\ge U(s_0-2)\ge6(s_0-1)$.
Cuando $Q=r$ con alguna larga, tenemos $V\ge14$ y $s_0-1\le V$.
Entonces $S\ge V^2/4\ge3(s_0-1)$.
Sin ninguna larga se tiene $S\ge rV\ge3(s_0-1)$.
Resulta $e_2+e_3\ge s_0-1$ en todos los casos.
El [lema de huecos exteriores a triángulos disjuntos](TRIANGULOS_DISJUNTOS.md) construye entonces todas las marcas.
Su criterio y la dilatación dan el peso central arbitrario y el peso exterior común. $\square$

**Cierre del teorema 2.** Todas las demás exteriores tienen como máximo $s$ puntos.
En las [paletas de longitudes mezcladas](TERCER_RAYO_FIJO.md) tomemos $m$ igual a uno más su máximo.
Si solamente hay ordinarias, marcamos todo el resto.
En los demás casos el gasto adicional sobre $S(1-1/(2m))$ es $O(m^3)$.
El barrido requiere $O(mW)$ casillas junto al borde.
Para verificar esa cota, las longitudes de los triángulos suman hasta $2T+H\le3W$.
Su longitud mínima supera el máximo residual, salvo la principal.
La principal tiene longitud $H$ y domina igualmente todas las restantes.
Así la vecindad de radio $40m$ de cada borde triangular cuesta $O(m\ell)$, como antes.
Por tanto basta $S\ge C'(m^2W+m^4)$ con constante absoluta.
Como $S\ge W^2/128$ y $m\le s+1$, alcanza $W\ge C(s+1)^2$. $\square$

## Espacios con muchos rayos y exteriores largos

Tomemos cualquier entero par $q\ge32$, y pongamos $g=q/2$.
Los $q^2$ puntos exteriores se indexan por dos residuos módulo $q$.
Cada vertical se divide en dos rayos de $g$ puntos por el centro.
Conservemos las $q$ horizontales y $q-12$ diagonales de pendiente uno.
Completamos los pares restantes de distintos rayos por exteriores ordinarias.
Las rectas prescritas se intersecan en hasta un punto. Esto construye un espacio lineal genuino.

Tenemos $G=g$, $H=q$ y $2q-12$ exteriores largas.
La suma de sus longitudes menos dos excede $W-r-1$.
Por tanto los triángulos consecutivos habituales no alcanzan su criterio.
La demanda lateral de nivel $g-2$ vale $(4g-13)(g+1)+4g=4g^2-5g-13$.
Existe un rayo intermedio con comienzo $4g^2-3g+1\le W-H$. Ese rayo falla.
Nuestro primer teorema sí proporciona las marcas.

El [ensayo geométrico](longitudes_separadas.py) también añadió triples con parejas inicialmente libres.
En nueve espacios verificó 472 triángulos y 430.410 distancias positivas.
Sus tableros reunieron 13.354.774 casillas. [Registro](longitudes_separadas.log)
