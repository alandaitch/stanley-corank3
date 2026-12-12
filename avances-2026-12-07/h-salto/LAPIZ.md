# H con una recta dominante

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

**Proposición.** Sea $N$ simple de rango tres con punto distinguido $p$. Sea $Q=N-p$ de rango tres, $W=|Q|$, $K$ la longitud de una recta máxima M de Q y $b$ la cantidad de rectas de Q menos uno. En cualquier sucesión con $W\to\infty$ y $K/\sqrt b\to\infty$, a partir de cierto índice vale Stanley con cualquier peso en $p$ y peso uno en los demás puntos.

## 1. Tamaño del complemento

Poné $d=W-K\ge1$. Entre las rectas de Q distintas de M, las que la cortan tienen en total $Kd$ incidencias fuera de M. Si esas cantidades son $c_j$, entonces $\sum c_j(c_j-1)\le d(d-1)$ por unicidad de la recta de dos puntos. Por Cauchy,
$$K^2d^2\le b\sum c_j^2\le bd(W-1).$$
Así $d/W\to0$ y $d=o(K)$. Como $c_j-1\le\binom{c_j}2$,
$$Kd-\binom d2\le b\le Kd+\binom d2.$$
Para la cota superior, cada recta disjunta de M usa por lo menos un par de puntos del complemento.

Sean $g_1\ge g_2\ge\cdots$ los tamaños de los rayos sin $p$, y $e$ la cantidad de exteriores, rectas que evitan $p$. Si M es un rayo, los otros rayos están fuera de M. Si es exterior, todo rayo de tamaño al menos dos gasta al menos un punto fuera de M. En ambos casos hay a lo sumo $d+1$ rayos no unitarios. Luego $e=(1+o(1))Kd$.

## 2. El tablero

Usamos el rayo mayor como final, $k=W-g_1$, $h=g_2-1$, $J=\max_{\rm ext}|F|-2$ y las demandas $E_i=\sum_{\rm ext}(|F|-1-i)^+$. Si $J=0$ basta una pared de unidades. Para $J>0$ valen (N1)–(N3) del [tablero de rayos, lemas 5 y 23](../../avances-2026-11-29/rayos/RESULTADO.md). Su holgura es e.

Si M es un rayo, $k=d$, $h\le d$ y $J\le d-1$. El presupuesto (N4) es $O(d^2)=o(e)$ y queda probado el caso.

Si M es exterior, cada rayo corta M en a lo sumo un punto. Se sigue que $h\le d/2$ al contar los dos rayos mayores. Además $J=K-2$. Las filas iniciales tienen longitudes
$$f_i=\min(k,W-1-i),\quad 0\le i\le J.$$
En efecto, los K puntos de M pertenecen a rayos distintos. El mayor hueco está a lo sumo en $k-K+1$, por debajo de este tramo. Las ofertas coinciden con esas longitudes.

Sea P el largo del prefijo regular de la primera ronda. Si $P=0$ termina el algoritmo. En caso contrario, para todo $1\le i\le P$ se tiene $E_i\ge f_i\ge k-i$. Escribí $\beta_i$ para la cantidad de exteriores con al menos $i+2$ puntos. La cota por intersecciones da
$$-i\le E_i-k\le\binom{\beta_i}2-i\beta_i.$$
Si $\beta_i=1$, necesariamente $E_i=k-i$. Pero $f_i>k-i$ cuando $g_1\ge2$. Cuando $g_1=1$ se tiene $k=W-1$ y $E_i=K-1-i<k-i$. Por tanto $\beta_i>1$. Al dividir por $\beta_i-1$ se obtiene $\beta_i\ge2i$.

Aparte de M hay al menos $2i-1$ exteriores de ese tamaño. Cada una contiene al menos $i+1$ puntos de los d exteriores a M. Sus pares son disjuntos. En consecuencia
$$(2i-1)i(i+1)\le d(d-1).$$
Esto da $P=O(d^{2/3})$ y $P<d/2$ para $d>2$. En efecto, para $i\ge d/2$ el lado izquierdo es al menos $(d-1)d(d+2)/4$, mayor que $d(d-1)$ si $d>2$.

Para $d=1$ resulta $P=0$. Para $d=2$ sólo resta descartar $P=h=1$. En ese caso dos rayos cortan M y contienen uno de los dos puntos externos cada uno. La única exterior adicional que puede tener tres puntos es la recta de esos dos puntos, que aporta a lo sumo uno a $E_1$. Luego $E_1\le K-1<k=K=f_1$, contradicción.

En particular hay una constante absoluta $\eta>0$ tal que $h+P\le(1-\eta)d$. Para d grandes se usa $P=O(d^{2/3})$, y para los tamaños acotados se acaba de probar la desigualdad estricta.

## 3. Cargos

En la primera ronda se desperdicia a lo sumo $1+Jh$. La parte regular cuesta a lo sumo uno. Para las salidas distintas basta ordenarlas de menor a mayor y asignar la menor fila suficiente. Cada una excede su pedido en a lo sumo h, como en [el control del presupuesto](REVISION.md). Las demandas tienen $\sqrt{E_1}=O(\sqrt{Kd})=o(Kd)$. En efecto, M aporta menos de K y las otras exteriores aportan a lo sumo $\binom d2$ en total, contando pares fuera de M.

El [presupuesto diferido](RESULTADO.md#2-presupuesto-después-de-varias-rondas) con una ronda pide entonces a lo sumo
$$1+Jh+\sqrt{E_1}+\binom P2+P(h+J-P+1)
\le K(h+P)+O(d^2)+o(Kd)<e$$
para todo índice suficientemente grande. El algoritmo termina y el tablero da la conclusión para todo peso de $p$. $\square$
