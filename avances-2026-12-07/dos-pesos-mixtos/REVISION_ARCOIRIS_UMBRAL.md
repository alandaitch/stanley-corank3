# Revisión independiente del umbral para ternas arcoíris

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable** a [ARCOIRIS_UMBRAL](ARCOIRIS_UMBRAL.md). Revisé a mano la mejora del desperdicio y las comparaciones numéricas. La restricción de rango tres en la clase mayor se usa en las cotas de incidencias y en el tablero virtual.

## 1. Reducción

La elección de $V$ como clase media o como clase mayor respeta $a\le b$ en [TABLERO_DOS](TABLERO_DOS.md). La otra clase puede llevar el tercer peso cualquiera. Bajo la hipótesis de fallo, [GIRO_EXTERIORES](GIRO_EXTERIORES.md) obliga a que la clase media tenga rango tres y $R_r<k$. En ambas clases se cumplen $k\ge K$ y $R_1\ge k$. El primer piso libre reduce el área en $K+k-1=x-1$ sin alterar las demandas. Los límites $J\le k-2$ y $K\ge J+2$ permiten aplicar la separación de demandas y el argumento de vida de TABLERO_DOS, §2.

## 2. Primer prefijo y reservas

Cuando $u_0>u_1$ el pago en el primer nivel es $u_1<h$. Si aún se van a contar $d$ rondas, quedan al menos $2d$ filas. La parte desde la fila de índice $p'$ tiene longitudes distintas y positivas. Por ello $2d\le p'+f_{p'}=1+u_1$. La suma de las cotas impares da $c^2\le R_1$. Como $R_1^2\le Bx(x-1)$, se obtiene $c\le\sqrt x B^{1/4}$.

La primera oferta es $h$ en todo nivel. Hay al menos un pago regular. Tras retirar sus filas, las $J-q$ demandas que salen son estrictamente decrecientes, positivas y menores que $h$. Cada una encuentra su propia longitud sin retirar otra necesaria. Por eso no hay cargos entre estas reservas y no hay reserva doble inicial.

Al fallar sigue activo el primer nivel. Después de la primera ronda se hicieron a lo sumo $q-p$ reservas. Cada reserva inicial puede recibir como máximo $q$ cargos al contar también los pendientes. Hasta la primera ronda posterior con a lo sumo $p'$ filas mayores, los cargos son solo por salidas y se realizaron a lo sumo $q-p'$ de ellas. A partir de ese instante se usan filas mayores distintas y quedan a lo sumo $p'$. La misma cuenta descuenta $j$ a la reserva número $j$ posterior a la ronda inicial. La suma para estas últimas es a lo sumo $\binom q2-\binom p2$.

Si al fallar quedara una fila máxima, por debajo de ella seguirían disponibles todas las longitudes no reservadas. Habría al menos $h-(J-p)>p$ filas. Sin fila máxima, el área libre es a lo sumo $\binom{p+1}2+X$ por la identidad del [Lema 2 de D′](../../continuacion-2026-11-27/informe.md). Sumando el desperdicio queda la cota
$$
 c+q(J-q)+\binom q2+p\le c+qJ-\binom q2.
$$
La desigualdad estricta para el margen se debe a la demanda positiva. En la clase media, $R_r<k$ permite el pago regular en el nivel $r$ solo si $R_r=h$. Entonces el nivel siguiente, de existir, no puede pagar $h$. Esto justifica $q\le r$.

## 3. Cotas de tamaño

Rehice las comparaciones de (1) y (3). Si $J\ge3K/4$, entonces $B>3K^2/4$ y $K^2<6x$. Si $J<3K/4$ y $K\ge20$, queda $K^2/2<1.5x+0.3K^2$. En los tamaños menores basta $x\ge2K$. Así $K^2<10x$. La cota inferior de Cauchy da $B\ge K^2-K^3/x>K^2-10K$. Al otro lado, $B<6.5x$ y $6.5^{1/4}<1.6$.

En (5) una secundaria con $l\le r+1$ se paga con el primer término. Para las demás sirve $l+r\le K+r$. Al dividir por $m$ y usar $R_r<k$, se obtiene la desigualdad de §4. Para $m\ge15r^2$ su lado derecho dividido por $m$ queda acotado por $26/45+\sqrt{2/3}/3+4/135<1$. La elección $a=v$, $b=w$ da $t\ge2r-1$. Con $K_w<\sqrt{10n}\le n$, el cociente $(n-1)/(K_w-1)$ supera $\sqrt{n/10}$. Se sigue $n<810r^2$.

## 4. Extremo superior

Para $r\ge1024$, la cota $n>0.4r^2$ implica $1.6n^{-1/4}<1/15$. También $K_w\ge2049$, de modo que $10/K_w<0.005$. Sustituyendo en (2) da $n>(0.495)(15/16)K_w^2>0.46K_w^2$. Al dividir $n-1$ por $K_w-1$ queda más de $0.46K_w$. Así $m>0.46(4r^2-1)>1.83r^2$.

En la clase intermedia $1.6m^{-1/4}<0.05$ y $1/(2r)<0.01$. En la cota de (5) se puede usar
$$
 \frac{K+r+1}{m}<\frac{\sqrt{10}}{\sqrt{1.83}\,r}+\frac{1+1/r}{1.83r}<0.003.
$$
Al dividir $1-0.003$ por $1+1/r$ queda más de $0.99$. Para $K\ge r$ también $10/K<0.01$. Si $K<r$, $B\ge m-1$ alcanza para la segunda cota. Por tanto $0.99s^2<2.05s-0.49$. La diferencia $0.99s^2-2.05s+0.49$ vale $0.053911$ en $s=1.83$ y su derivada es positiva desde allí. Esto descarta el intervalo superior. Quedan abiertos los tamaños y las razones indicadas en el enunciado.
