# Ajuste del umbral para dos franjas

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

**Mejora.** En [Franjas de centros](FRANJAS_CENTROS.md), en adelante F, podemos sustituir (1) por
$$
 E+\delta\le w,\qquad B\ge 3a+E.
$$
En particular podemos usar los mismos intervalos de F, §1, bajando $6w$ a $5w$ en ambos extremos del segundo intervalo. Para $n=1$ basta [Dos órdenes de centros](DOS_ORDENES_CENTROS.md). La entrada de F, §3, no cambia.

## 1. Comparaciones con menos margen

Conservamos la notación de F. Para la mixta de inicio $(k,c)$ se usan estas versiones de I y II.

- **I.** Los cortes antiguos con $k$ centros tienen al menos $c+2$ ordinarios y los de $k-1$ a lo sumo $c+3$.
- **II.** Los cortes antiguos con $k$ centros tienen a lo sumo $c-1$ ordinarios y los de $k+1$ al menos $c-2$.

En I los de $k-1$ miden a lo sumo $s+3a-B+E\le s$ y en II los de $k+1$ miden al menos $s+B-2a-E\ge s+a$. Lo demás sigue de F, §2.

## 2. Dos maneras de colocar las parejas

Al recorrer los $U$ de un tramo, con por lo menos un ordinario disponible por $U$, se pueden usar cualquiera de estas dos listas de grupos. En ambas se conserva la diferencia $c-k$ en la frontera de grupos completos.

| Regla | Grupos completos | Final posible si solo queda una $U$ y solo hay parejas | Intervalo de variación de $c-k$ |
|---|---|---|---|
| A | $YUU,qU$ | $YU$ | $[0,2]$ |
| B | $UYU,Uq$ | $U$ | $[-1,1]$ |

La fila A consume a lo sumo un ordinario adicional, en el final $YU$. Con una sola $U$ pendiente y sin sueltas hay al menos una pareja completa disponible, pues el número de ordinarios aún disponibles no es menor que el de $U$ pendientes. El final $U$ de B deja esa pareja fuera del tramo. Para los grupos completos se pueden consumir primero las parejas que quepan y luego las sueltas que hagan falta. Los intervalos se comprueban dentro de cada grupo, incluidos los finales.

## 3. Las primeras filas

Para $m\le n-2$ seguimos F, §4, con los mismos extremos y el mismo reparto de centros. Sea $\epsilon$ uno si la fila siguiente tiene algún $U$ y cero si no. En la última fila disponible puede tomarse cero. Las mixtas no iniciales en el bajo siguiente, o en la fila siguiente si tiene índice $n-1$, comienzan en $(k,k-\epsilon)$.

En el extremo alto mantenemos los dos ordinarios iniciales y luego las mixtas. Para los individuales siguientes usamos A si $\epsilon=0$ y B si $\epsilon=1$. El intervalo del alto después de sus dos ordinarios iniciales es así
$$
 2-\epsilon\le c-k\le4-\epsilon.                                    \tag{1}
$$

En el extremo bajo, si hay $U$, comenzamos por una y luego escribimos las mixtas. Para el resto de los individuales usamos A, salvo en la fila $m=n-2$ con $\epsilon=0$ en que usamos B. Así el bajo da
$$
 -1\le c-k\le1
$$
excepto en la excepción señalada, donde da $-2\le c-k\le0$. Si no hay $U$ en el bajo, su diferencia vale cero y satisface cualquiera de las dos cotas. Como en F, el alto puede gastar un ordinario de más, pero el bajo ya separó su $U$ inicial si tenía individuales. Queda entonces por lo menos un ordinario disponible por cada $U$ pendiente del bajo, lo que basta también en A. Los sobrantes van en el medio.

En la llegada al alto las mixtas empiezan en $(k,k+2)$ con $k$ menor que el número de centros del bajo antiguo, que aún no era el excepcional. Con $k$ centros hay a lo sumo $k+1$ ordinarios viejos, con $k+1$ al menos $k$. Sirve II. En la llegada al bajo las elecciones de la primera mixta se conservan. En los demás comienzos $(k,k-\epsilon)$ el antiguo alto de (1) con $k$ centros da al menos $k+2-\epsilon$ ordinarios y con $k-1$ a lo sumo $k+3-\epsilon$. Sirve I. Aquí $\epsilon$ se toma en la fila de origen. Al salir de un tramo con el mismo número de centros solo se agregan ordinarios, como en F.

En $m=n-2$ los recuentos del bajo se invierten por $c-k\mapsto2-(c-k)$. Dan exactamente el mismo intervalo (1) que el alto. Por monotonía en el medio, desde la izquierda vale la cota inferior de (1) con $1\le k\le m$ y la superior con $0\le k\le m$. Por tanto la transición a $m=n-1$ usa I en la misma forma, conservando la preparación especial de la primera mixta de F, §5.

## 4. El cambio de filas

En $m=n-1$ conservamos sin cambios la regla si no hay $U$ o si el paso a $n$ es saturado. En este último paso las comparaciones por masa de F, §6, se conservan pues solo usan $B-2a-E\ge a$ y $E\le w$.

Para el paso no saturado sea $t=1,2$ como en F, §6, la cantidad de ordinarios al inicio de la fila $m=n$. Cuando hay $U$ en $m=n-1$, después del inicio $U X^h$ usamos B si $t=1$ y A si $t=2$. Se dispone de $j+2$ ordinarios para $j$ individuales pendientes. La cola sobrante sigue al final. En la palabra antigua se cumple
$$
 c-k\ge t-3,\qquad c-k\le t-1\ \text{para }k<m,
$$
con la cota inferior válida en toda la fila. En efecto los grupos empiezan en $c-k=-1$. Estas desigualdades también valen si no había $U$. En cada comienzo $(k,k+t)$ de una mixta nueva hay $k\le n-2$, por lo que con $k$ centros viejos hay a lo sumo $k+t-1$ ordinarios y con $k+1$ al menos $k+t-2$. Sirve II.

En la fila no saturada $m=n$ cambiamos el relleno tras las mixtas a $UYU$ por pareja y $qU$ por suelta. Si $t=1$ no hay parejas. Si $t=2$ ambos grupos mantienen $1\le c-k\le3$. La cola sigue siendo $U^t$. Por tanto $c-k\le3$ siempre y $c-k\ge1$ para $1\le k<n$. En la transición siguiente, ante $(k,k-1)$ con $k<n$, tenemos con $k$ centros al menos $k+1$ ordinarios y con $k-1$ a lo sumo $k+2$. Sirve I. Una última mixta en el extremo sigue resuelta por el $U$ final antiguo.

Con $m=n$ saturada la transición a $m=n+1$ por promedios no cambia, pues solo pide $B\ge E$. Para terminar, las comparaciones I y II de F, §8, ya se escribieron con márgenes suficientes. Ante $(k,k)$ usamos que con $k+1$ centros hay al menos $k-2$ ordinarios, y ante $(k,k-2)$ que con $k-1$ centros hay a lo sumo $k+1$ ordinarios. Todas las ventanas quedan cubiertas. $\square$

[Revisión independiente](REVISION_FRANJAS_TRES.md).
