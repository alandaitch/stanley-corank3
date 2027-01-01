# Una letra liviana después de la intermedia resuelve el enlace BC

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

En el [teorema de máximos locales grandes](ARBOLES_MAXIMO_LIBRE.md) se puede suprimir **toda** condición sobre $J,s,F,b$ en la segunda opción de §1. Es decir, una bolsa de máximo $K>2m$ con máximo único $f$, $b$ letras de peso $\beta$ y $c$ letras de peso $\gamma<\beta$ se admite siempre por un par $BC$ con el padre, manteniendo las hipótesis comunes del teorema.

Ya se cubren $J=\#BBC\ge b-1$ o $s=\#fBC<b$. Basta tratar
$$
 s=b,\qquad J\le b-2 .
$$
Tenemos $c\ge b\ge2$. Escribimos $Y=\#BCC$, $F=\#BBB$, $X=[BC]$. Usamos las filas $R_j$ de centros $B$ con $j$ letras $B$ anteriores, y $P$ del centro $f$. La prueba es a mano.

## 2. Una flexibilidad en el giro

Basta llegar a $R_1$ con la lista
$$
 C^{c-1} B C
$$
en la que se permite agrupar algunas de las $C$ iniciales de dos en dos. En efecto, usamos los ejes de [Máximos libres, §4](ARBOLES_MAXIMO_LIBRE.md). La primera losa de espesor $\beta$ en $x$ tiene $y<(c-1)\gamma$. El corte inmediatamente anterior a la $B$ de $R_1$ da anchuras $(\beta+\gamma,(c-1)\gamma)$ en $(x,y)$, suficientes para esa losa.

Para un maximal del tramo inicial de $C$ trasladado en $x$ se requiere un corte en $[(j+1)\gamma,(c-i-1)\gamma]$ con $i+j\le c-3$ y $i,j\ge0$. En el tramo inicial de $c-1$ letras de $R_1$ no pueden faltar dos posiciones consecutivas en unidades de $\gamma$. Las posiciones $j+1,j+2$ son positivas y no superan $c-i-1\le c-1$. Así se cubre también el tramo inicial. No cambia la cara por $z$ de la primera pieza, ni el argumento para las losas siguientes.

## 3. Las dos palabras de arriba

Sea $k=0$ si $J=0$ y $k=1$ en otro caso. El reparto de mixtas es $h_j=\mathbf1_{j\ge b-J}$ para $0\le j<b$. En particular $h_1=0$, $h_{b-1}=k$ y $p=b-k\ge2$. Usamos
$$
\begin{aligned}
 P &= X^k C^{c-b}X^p,\\
 R_{b-1}&=X^k C^{c-b}W_p,\\
 W_{2r+1}&=(CCBB)^r C,\qquad W_{2r}=CB(CCBB)^{r-1}C .
\end{aligned}
$$
En $P$ se agrupan las parejas puras de $C$ necesarias, posibles porque las $b$ mixtas dejan $c-b$ letras libres y los bloques reales de $f$ forman un emparejamiento. No hay parejas puras de $B$ en $P$.

Comprobamos la ventana desde la fila inferior con todas sus parejas puras abiertas. El prefijo común se sirve a sí mismo salvo un corte que divida una pareja superior de $C$. Allí se usa el extremo final, a distancia $\gamma$. En $W_p$ cada $CCBB$ se compara con $XX$ de la misma masa. Sus tres cortes interiores llegan al final de la primera, primera y segunda $X$ respectivamente. Los aumentos son $\beta,\beta-\gamma,\beta$. En el caso par, el $CB$ inicial se compara con $X$ con aumentos $\beta$ y cero. La última $C$ de ambos casos se compara con la última $X$, con aumento $\beta$. Todos los aumentos están en $[0,\beta]$.

## 4. Descenso y capacidad

En cada fila $R_j$ con $j\ge1$ reservamos la última $C$ suelta. Para descender a $R_{j-1}$, si baja $h_j$ eliminamos la $B$ de la única $X$ inicial. En otro caso quitamos la primera $B$ fuera de la mixta. En cada paso una sola letra desaparece. Toda frontera de la lista más corta con puras abiertas recupera un corte de la superior con aumento cero o $\beta$ antes de cerrar sus puras. Al cerrar una pareja superior que separaba ese corte, en el primer caso usamos su final y en el segundo su comienzo. La corrección es de una letra de peso a lo sumo $\beta$. Las $X$ comunes son indivisibles en ambas filas y la que se deshace deja la letra $C$ en su lugar. Esto prueba todas las ventanas.

Cuando se deshace la única $X$, quedan $j-1\ge1$ letras $B$. La última $B$ exterior a las mixtas se mantiene hasta $R_1$ y solo la sigue una $C$. En $R_0$ quedan las $c$ letras $C$.

En la lista inicial de letras $B$ fuera de la mixta hay parejas consecutivas y, si la cantidad es impar, una individual al principio de esa lista. Se mantiene esta propiedad al borrar desde la izquierda. Las $C$ anteriores a la reservada y exteriores a las mixtas tienen todas sus rachas pares salvo posiblemente la primera. Esto vale al principio por las fórmulas de $W_p$ y se conserva porque solo se borran las primeras $B$ exteriores o se libera una $C$ inicial. Por tanto, con $j\ge1$, se dispone simultáneamente de
$$
 \left\lfloor\frac{j-h_j}{2}\right\rfloor \text{ parejas }BB,\qquad
 \left\lfloor\frac{c-1-h_j}{2}\right\rfloor \text{ parejas }CC.
$$
En $R_0$ se admiten incluso $\lfloor c/2\rfloor$ parejas $CC$. La suma para $BB$ es la capacidad habitual de [Dos primeras, revisión §1](REVISION_DOS_PRIMERAS.md) y alcanza para $F$.

Para $CC$ usamos dos cuentas distintas, aun dejando de lado la mejora en $R_0$.

- Con $c$ impar la suma es $b(c-1)/2-J$. Al contar los pares $BC$ utilizados en las ternas de tipos $BBC,BCC,fBC$, obtenemos $2J+2Y+b\le bc$. De aquí sale el cupo suficiente.
- Con $c$ par la suma es $b(c-2)/2$. Como $s=b$, cada letra $B$ ya usa una letra $C$ en su terna por $f$. A esa $B$ le quedan a lo sumo $c-1$ letras $C$ disponibles para las ternas $BCC$ y las parejas que forma son disjuntas. Por cada $B$ hay a lo sumo $\lfloor(c-1)/2\rfloor=(c-2)/2$ de tales ternas. Esto da la cota requerida.

Abrimos las parejas puras que sobren, de manera independiente para cada color. La pila virtual paga exactamente las cantidades originales de ambos colores y el giro de §2 mantiene la cara pedida. Queda resuelto el caso faltante. $\square$

[Revisión independiente](REVISION_BC_COMPLETO.md).
