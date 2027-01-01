# Revisión de las torres y el relleno con restantes de orden cuadrático

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [MT_COMPARABLE](MT_COMPARABLE.md) a mano con el balance de [RECTA_TRANSVERSAL, §1](RECTA_TRANSVERSAL.md). El número de centros se mantiene fijo y los pesos pueden variar a lo largo de la sucesión.

## 1. Cadena ordinaria

La cota $dk\le e+\binom k2$ cuenta correctamente las restantes que contienen un ordinario de $L$. Con $d=o(k)$, si una recta ajena a $L$ cubriera $k-o(k)$ exteriores, todas las restantes salvo quizá esa misma tendrían que usar pares con al menos un punto entre los $o(k)$ ordinarios no cubiertos. Esto contradice la cota inferior de orden cuadrático para $e$.

Los $D_i$ y $b_i$ bajan estrictamente en $1\le i\le J$, por lo que sus mínimos son etiquetas válidas. El resto es la parte positiva de una sucesión convexa hasta $J+1$, con último término cero. De ahí su descenso amplio y la convexidad también al prolongarlo por ceros. La parte ordinaria de la cadena ocupa al menos $i+1$ unidades en exactamente $c_i$ pisos. Por diferencia quedan las multiplicidades exactas $N_j$ y son no crecientes.

Para $i\ge4\sqrt k$, de $f\le I/(i+1)$ e $I^2\le k(I+f^2)$ resulta $I\le16k/15$ si $I>0$. Basta $2k$ para obtener $f\le i/8$. Si $f=1$ se tiene $D_i\le k-i$ y, con $d=o(k)$, una separación de orden $k$ respecto de esa cota. Para $f\ge2$, $if-\binom f2\ge15if/16$ alcanza en las dos primeras ramas de (2). En la tercera rama alcanza para $f\ge2A$ porque $A$ es constante y $i$ crece. Con menos activas basta $H=o(k)$. Así no queda ningún tamaño superior a $m$.

## 2. Comienzo y capacidad

En (3) la unión de las rectas elegidas de los índices grandes cubre $k-o(k)$ exteriores. Cualquier otra recta corta cada una a lo sumo una vez. Por eso las dos listas extremas bajan una unidad por paso al comienzo, también durante $o(k)$ pasos. Si interviene la cadena ordinaria, las etiquetas altas no se truncan en ese tramo porque $b_J$ es de orden $k$ y cada nivel alto recibe el aporte de una sola recta.

Dos centros extremos empiezan con suma a lo sumo $k-1$. En el caso de una restante extrema se pierde a lo sumo una unidad en esta cota y solo si contiene un ordinario de $L$. La inserción de una unidad entre los extremos deja dos cortes nuevos en posiciones $l-w,l$ donde antes había uno en $l$. Los demás cortes intermedios quedan o retroceden $w$. Al cabo de $F$ pasos se dispone de al menos la suma de los máximos aplazados por (1). Se pueden distribuir las inserciones en los lugares de destino y fusionar sin agregar cortes. Los ceros finales para el aplazamiento existen por las intersecciones con una recta grande de otro índice o por $c_1\le k-F$ para la cadena ordinaria.

Para $s=o(k)$ después de ese comienzo basta $k+B-2(s-1)\le k-s$ cuando se aplazó. Si no se aplazó hay holgura de orden $k$. Para $s/k\to1$, cuando $d=o(k)$ y existe una recta grande ajena a cada centro, sus grupos fuerzan una fracción positiva de ceros al final de cada torre. La cadena ordinaria cabe incluso con la demora por el término $F$ en (2). Cuando falta esa separación, la desigualdad de $z_i$ acota la suma de las torres por $(1-1/A)(k-s)$ y la cadena usa a lo sumo $(k-s)/A$. Si $d/k$ tiene límite positivo basta que la suma de las alturas sea $o(k)$.

En un límite intermedio, cada índice de altura $g$ de orden $k$ consume al menos $s-F$ incidencias más $g-1$ por cada recta que contribuye. Esas rectas tienen tamaño de orden $k$. Hay una cantidad acotada por los pares de exteriores y entre listas no se repite ninguna. Se pierden $O(1)$ incidencias. Con dos índices, o dos rectas en el único índice, queda holgura de orden $k$. Con una sola recta basta el término $d$ o la separación de su tamaño respecto de $k$. Esto cubre todos los límites posibles en (4).

## 3. Unidades persistentes y ventana

La desaparición de la cadena libera dos unidades. Se borra solo una si fue la última parte afectada. Las demás liberaciones y los borrados por los extremos conservan los tramos de unidades. Por franja se afectan $O(T)$ unidades, pues por paso hay una cantidad acotada de cambios. Las unidades que sobreviven en cada tramo se mueven juntas en cero o $-w$. El descarte inicial, el final y el de unidades no persistentes cuestan en conjunto $O(kT)$.

Dentro de un intervalo persistente, al acortar por la derecha con traslación cero, el nuevo corte tiene como testigo el extremo derecho anterior, a distancia $w$ del pedido. Con traslación $-w$ se acorta por la izquierda y el nuevo corte coincide con el comienzo anterior. Esto también sirve al volver de dos a unidades sueltas. Fuera del intervalo, si un testigo anterior borrado era interior, la ventana alcanza el extremo más cercano del intervalo anterior. En efecto, el extremo correspondiente se desplazó en cero o en $-w$. Los extremos compartidos no se borran. Para un pedido propio toda la ventana está estrictamente entre los extremos globales anteriores.

Al descender por tamaños, cada intervalo ya asignado desde un tamaño superior consume una parte de cada tamaño menor hasta dos. El total de intervalos tras tratar $j$ no supera $N_j$, pues cada nuevo intervalo usa al menos una parte de ese tamaño. Así alcanza $N_{j-1}$ para el paso siguiente. Las repeticiones máximas dejan un último piso de unidades libres. El exceso de área en los intervalos completos es $O((m/T)k^2)$. Los parciales cuestan $O(Tm^2)$ y los finales de tramos $O(km)$. Junto con el descarte anterior, todo es $o(k^2)$. La identidad (5) deja exactamente $e$ además de las masas pedidas, suficiente en el régimen del teorema.

La prueba da existencia asintótica. No calcula un índice inicial ni permite por sí sola que la cantidad de centros crezca.
