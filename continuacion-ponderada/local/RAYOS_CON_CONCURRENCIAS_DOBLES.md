# Una clase arbitraria y concurrencias exteriores de multiplicidad dos

Fijemos un punto distinguido $p$, de multiplicidad positiva arbitraria.
Los otros puntos tienen peso uno. Llamaremos exteriores a las rectas que evitan $p$.
Elijamos una exterior máxima $L$. Sea larga cualquier recta con al menos tres puntos.

**Teorema.** Supongamos que cada punto exterior a $L$, distinto de $p$,
pertenece a lo sumo a dos rectas exteriores largas.
Entonces el vector $h$ del dual admite un ideal puro.
No hay cotas sobre las longitudes exteriores, la cantidad de rayos o las concurrencias sobre $L$.

**Demostración.** Quitamos los puntos que sólo participan en rectas exteriores ordinarias.
El [lema de reinserción](TABLERO_RAYOS_DOS_RONDAS.md) permite devolverlos después.
Si no había exteriores largas, cualquier pequeña semilla de dos rayos inicia la construcción.
Para una sola exterior larga basta la primera ronda.
En adelante usamos la notación y resultados de [dos rondas](TABLERO_RAYOS_DOS_RONDAS.md).

Sea $\delta\ge2$ la cantidad de exteriores largas.
Cada punto exterior pertenece ahora al menos a una de ellas.
Para $x\ne p$ llamemos $d_x$ a su cantidad de incidencias con ellas.
Sean $S$ los puntos fuera de $L$ con $d_x=1$, contados por su cantidad.
Escribamos $t$ para el número de otras rectas largas que cortan $L$.
Contando las incidencias por punto obtenemos
$$
c-U=\sum_{x\in L}(d_x-1)+\sum_{x\notin L,\ x\ne p}(d_x-2)=t-S,\qquad t\le\delta-1.
$$

En un rayo, las incidencias con rectas largas suman a lo sumo $\delta$.
Sobre los dos rayos mayores, el déficit respecto de dos incidencias por punto
es por tanto al menos $2(r+r_2-\delta)$.
Cada punto de $L$ incluido allí aporta como máximo uno a ese déficit.
Hay a lo sumo dos. Luego
$$
S\ge2(r+r_2-\delta)-2.
$$
Un cálculo usando sólo el rayo mayor da igualmente $S\ge2r-\delta-1$.

En la primera ronda, la oferta inicial del primer nivel es $k$ o $k-1$.
Definamos $d=k-u_1\in\{0,1\}$. Si $d=1$, necesariamente $r=r_2$.
Esto se deduce de la fórmula de la primera oferta en el lema de dos rondas.
Cuando queda demanda, la primera satisface $\nu_1=r+c-2\delta+d$.
Siempre $k\ge\nu_1$: al restar, resulta
$$k-\nu_1=K-2r+2\delta-d-t+S\ge K-1.$$

La segunda ronda termina si $\nu_1\le M-1=U-r_2$.
Sea $v=r+r_2-\delta$. Tenemos
$$
\nu_1-(M-1)=v+t-\delta+d-S\le v-1+d-S.
$$
Si $v\le0$, la cota es no positiva.
Si $v\ge2$, usamos $S\ge2v-2\ge v$.
Para $v=1$, el único caso pendiente requeriría $d=1$.
Si $r=1$, resulta $v=2-\delta\le0$, descartando ese borde.

Para $r\ge2$, sea $s$ la cantidad de rayos. Toda recta exterior usa hasta $s$ puntos.
El máximo hueco es $z_1=k-(s-1)\le k-J-1$, pues $s\ge K=J+2$.
Las primeras $J+1$ filas del tablero entero miden al menos $k-J$.
Por tanto ningún hueco las altera.
En consecuencia, en la primera ronda se cumple exactamente
$$u_i=k-(i+1-r)^+.$$
En particular $u_1=k$ para $r\ge2$.
Luego $d=0$, y también para $v=1$ resulta $\nu_1\le M-1$.

El tablero termina en una o dos rondas en el núcleo.
Su reconstrucción da el ideal ponderado y la reinserción restaura el espacio entero. $\square$

El [generador independiente](rev_tablero_rayos.cpp) también construye instancias genuinas de la situación extrema.
Sus dos rayos mayores llevan emparejamientos perfectos disjuntos sobre las otras rectas. [Registro](rev_tablero_dobles.log)

La [revisión independiente](../geometry/rev_concurrencias_bajas.py) comprobó 463 geometrías y 6.017.400 parejas. [Registro](../geometry/rev_concurrencias_bajas.log)
