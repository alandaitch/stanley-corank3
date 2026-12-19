# Revisión independiente de los dos centros con restantes de tamaño hasta cuatro

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable** a [CUATRO_BORDES](CUATRO_BORDES.md). Revisé a mano la prueba, incluido su §7. El argumento completo prescinde de la comprobación finita de [CIERRE_H](CIERRE_H.md).

## 1. Presupuesto

Se tiene $L\ge J+1$ porque $A\ge B\ge3$ y las restantes miden a lo sumo cuatro. Las primeras ofertas son máximas. La lista de $q$ suma $n-d$ y tiene al menos $A$ grupos. Esto da $z_1\le k$ si $L=A$. Si $L=d$ también vale. El descenso estricto de los $z_j$ positivos implica $D_i<k$ para $i\ge3$. Por eso $b\le2$.

Para $b>0$ no hay salto estricto entre las dos primeras filas en la ronda inicial. Las $J-b$ salidas de esa ronda tienen pedidos distintos menores que $k$. Las longitudes de $k-J$ a $k-1$ están disponibles, sin huecos, por la cantidad de rayos. Los pedidos se pueden asignar a esas longitudes al ordenarlos. La regla de elegir la menor fila suficiente no necesita ninguna copia de $k$. En el primer salto estricto queda a lo sumo una copia máxima y a lo sumo $k-1-h-(J-b)$ filas inferiores. Se justifican los $(k-h-J+b)/2$ saltos como cota superior. Cuando no hay saltos basta cero.

El crédito de la frontera dos, si se utiliza, es dos. La pérdida debida a los $C-1$ huecos que pueden separar filas libres es a lo sumo $\max(C-1,2(C-3)^+)$. La separación de los huecos superiores ahorra $(C-2)^++(C-3)^+$ en las salidas y filas últimas, al menos el coste regular menos uno. Esta cuenta usa $J\ge2$. La partida común por reservas es $bJ-\binom{b+1}2$, aun con $b=J$ o $b=J-1$, pues entonces hay cero o una reserva inicial, como en [EXTERIOR_H, §2](EXTERIOR_H.md).

Al insertar las tres cotas en (1) y restar $k/2$, queda como máximo
$$
 (J-1/2)h-J/2+b/2+1+bJ-\binom{b+1}2.
$$
Para $b=2$ da el lado derecho de (2). Para $b=1$ da un valor menor cuando $J\ge2$.

## 2. Incidencias

Un punto exterior al rayo final determina hacia él $L$ pares que evitan $p$. A lo sumo uno se pierde por el rayo de $q$ del punto, pues si el rayo final es el común, no se pierde ninguno. Cada restante absorbe a lo sumo tres pares. La desigualdad $3e\ge(L-1)k$ cuenta incluso menos rectas de las incluidas en $e$.

Para $L\ge J+2$ verifiqué en los extremos $h=J,J-1$ la diferencia $J/2$ entre la cota de incidencias y lo pedido en (2). Al aumentar $h$ desde $J$ el coeficiente de $h$ a la izquierda supera $J-1/2$, y al bajar desde $J-1$ basta una cota independiente de $h$. Si $L=3,J=2$, una de las exteriores tiene tres puntos y absorbe a lo sumo dos pares. Así $3k\le3e-1$ y $e-k/2\ge(e+1)/2\ge3h/2+2$ por $e\ge3(h+1)$. Para $J=1$ se usa $2e\ge Lk$ y $k\ge U$.

## 3. Torre y extremos

En $s\le z_3$ llegan $c_1,c_2$ y las demás etiquetas coinciden con $z_{i+1}$. Luego $\lambda_s=3+\#\{j\ge4:z_j\ge s\}$, exactamente el valor ordenado de la torre. El paso al primer dos respeta el descenso porque el último valor alto, si existe, es tres. La lista aporta $m$ doses, al menos $m$ unos y al menos tantos ceros como unos. Cada descenso inicial utiliza un uno y un cero. La meseta no vacía consume un solo par adicional. Los descensos restantes usan como máximo los pares que quedan. Por tanto se conserva todo el multiconjunto.

El último dos de los descensos iniciales, si existen, está en $z_3+3t-2\le z_2+2t$. La meseta termina a más tardar en $z_2+2t$. Como $2t\le 2r_4+r_3$, todos esos doses dentro de la pila están cubiertos por $c_1$. Si la meseta es no vacía, $t=\lceil r_4/3\rceil$ y su comienzo supera $c_2$. En ella la parte mide dos. Si todavía hay descensos tras el paso de la meseta, empiezan fuera de los $k$ pisos. Para $J=1$ se entiende $c_2=0$.

Las cadenas extremas se mantienen mientras viven por la regla de [DOS_BORDES](DOS_BORDES.md). Una parte sola de tamaño tres solo puede llenar la última masa si $L=3$. En ese caso la cara es vacía y ninguna esquina deficiente depende de ella. Las coincidencias de valor dos dejan al menos otra parte. Las de valor mayor las dejan por la cota $s\le z_{\lambda_s}$ y, si $d=0$, por existir más de un grupo. La longitud de la torre con final vacío y las inclusiones tras la dilatación son las mismas de DOS_BORDES. Se verifican las condiciones de las dos paredes y la arista.

## 4. Un centro con rayos exteriores de tamaño a lo sumo dos

La pared de $q$ usa descensos de tope uno y ceros. Como el ideal de $Q$ tiene grado $n-3$, la proyección cabe en esa pared si la pila tiene a lo sumo $n-d$ pisos. Para $L\le2$ vale lo mismo en ambos ejes y una recta máxima da una pila de ese largo o menor.

Para $L\ge3$ y $D_1<k$, los pedidos iniciales tienen a lo sumo dos niveles. Son estrictamente decrecientes cuando son positivos. Las tres filas de largo $k$ alcanzan incluso contando dos veces el primer nivel. Los forzados para $p$ miden a lo sumo $L-1$, de modo que sus coincidencias dejan cortes. Si $D_1\ge k$ y $L\ge H$, el Corolario 18 de [RY](../../avances-2026-11-29/rayos/RESULTADO.md) no pide índices para $H=3$ y para $H=4$ solo pide controlar $i=1$. La demanda total alcanza $k$. En el caso $L=3,H=4$ del Corolario 19, la secundaria que era el rayo final agrega una unidad mientras la exterior eliminada resta dos. Quedan al menos $k-1=n-4$ en el único nivel que hay que controlar. El umbral tres domina $H_2-1$ y $L-1$. La pila tiene a lo sumo $k$ pisos en ambos casos. La pared de $q$ alcanza la arista exigida y la de $p$ tiene largo a lo sumo $n-d$.
