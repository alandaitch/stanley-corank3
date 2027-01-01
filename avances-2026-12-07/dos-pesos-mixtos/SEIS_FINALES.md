# Seis capacidades con pagos en las filas finales

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

**Lema.** El [lema de pagos finales](DOS_TRAMOS_FINALES.md) vale también para $D=6$, con el pago exigible simultáneamente en ambos tramos para $z>0$, $1\le d\le H$. Se mantiene la excepción del §6 de esa nota para dos demandas máximas.

Numeramos las filas desde el final. Usamos las cantidades $m\ge n$, $E=m+n$, $S=3a-E$ y los conjuntos de capacidades $M,N$ para esos pagos. Se tiene $a=2h+1$, $h\ge3$. Si $H$ es el máximo de un tramo con $z$ pagos, empezamos pagando en $[1,z]$. Si se exige el pago de $d>z$, se cambia una de esas filas por $d$. Así siempre quedan $\min(d,z)$ filas de pago entre las últimas $d$.

Para cada tramo, con $O$ filas impares antes de pagar y $u$ pagos sobre ellas, usamos de nuevo
$$
 L=O+z-2u\le\min(H,O+z,2H-O-z),\qquad
 3(L_M+L_N)\le3a-E+4. \tag{1}
$$
La última desigualdad es la meta. Equivale a disponer de al menos $\lfloor S/3\rfloor$ parejas internas.

**Si $n=0$.** Damos las capacidades $\pm1,\pm2,\pm3$ al primer tramo, usando $\pm j$ para $j,a-j$. Entonces $O_M=a-4$ y $H=a-1$. Si $m=0$ alcanza $L_M=a-4$. Para $m\ge1$ basta $L_M\le a+2-m$.

**Si $m=n=a-1$.** Rige la construcción con auxiliar del [§6 citado](DOS_TRAMOS_FINALES.md). Las dos centrales son $h,h+1$ y dan $h\ge\lfloor(a+2)/3\rfloor$ pagos internos. En lo que sigue $1\le n\le a-2$.

**Si $2E\ge3a-1$.** Tomamos
$$
 M=\{1,a-1\},\qquad N=\{2,h,h+1,a-2\}.
$$
Las cantidades impares son $a-2,a-5$. Así $L_M+L_N\le a-m+a+1-n$, que da (1) para cualquier elección de las filas.

**Si $2E<3a-1$.** Se tiene $n\le a-3$, pues en otro caso $2E\ge4a-8\ge3a-1$. Ponemos
$$
 j=\max(3,\min(m,a-n,a-3)),\qquad
 M=\{a-1,a-2,j\},\qquad N=\{a-j,2,1\}.
$$
Son seis capacidades distintas y estables por complemento, con máximos suficientes. En $M$ son impares las filas $[1,j]$ y $a-1$. En $N$ son impares todas las de $[1,a-j]$ salvo la 2. Por tanto
$$
 L_N\le a-j-n+1.
$$
En $M$ tenemos $L_M\le |m-j|+1$ salvo si se fuerza $j<d<a-1$ y $m\le j$, cuando puede haber un exceso de dos. En efecto, en $[1,m]$ se usan al menos $\min(m,j)$ impares. Al forzar una fila posterior se puede omitir una par si $j<m<a-1$. Si $m\le j$, las filas pares del tramo se encuentran entre $j+1$ y $a-2$.

- Si $m<a-2$ y $E\le a$, entonces $j\ge m$ y la suma es a lo sumo $a-E+2$ o, con el posible exceso, $a-E+4$. La primera cota alcanza para $E\ge1$ y la segunda para $E\ge4$. Si $E<4$ se tiene $n=1$. Cuando el exceso ocurre, se tiene $d>j\ge3$. En $N$ se paga en la fila 1 o en la fila $d$ si es exigible. Ambas son impares, de modo que $L_N=a-j-2$ y se ahorran las dos unidades.
- Si $m\ge a-2$ y $E\le a$, se tiene $j=a-3$ y $n\le2$. El primer tramo paga en todas sus filas o en todas salvo una. En efecto $m=a-2$ permite pagar en $[1,a-2]$ salvo si se exige $a-1$, cuando podemos quitar la fila par $a-2$. En cualquier caso $L_M\le2$ y $L_N\le3$. Basta $S\ge2a\ge14$.
- Si $E>a$ y $n\ge3$, entonces $j=a-n<m$. La suma es a lo sumo $E-a+2$. Esto da (1) por $2E\le3a-1$.
- Si $E>a$ y $n\le2$, solo cabe $m=a-1,n=2$. Entonces $j=a-3$, $L_M=1$ y $L_N\le2$. Esto da (1).

En cada rama las capacidades restantes son pares complementarios y se puede abrir cualquier excedente de parejas internas. $\square$

[Revisión independiente](REVISION_SEIS_FINALES.md).
