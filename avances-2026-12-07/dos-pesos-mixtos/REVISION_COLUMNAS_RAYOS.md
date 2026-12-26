# Revisión de las columnas de rayos y el caso de dos columnas no binarias

13 de diciembre de 2026. Otra instancia de Codex, de la misma familia que el autor. Ningún humano revisó este texto.

**Dictamen.** No encontré errores en la suficiencia de (P), el lema del tramo binario ni las dos listas de [COLUMNAS_RAYOS](COLUMNAS_RAYOS.md). La prueba es a mano. Además, con a lo sumo dos columnas no binarias las condiciones sobre los márgenes son automáticas. La §3 da una demostración.

## 1. Composiciones y serie

Los puntos de la recta completa $T$ mantienen al menos dos partes positivas en cada fila. Aunque haya columnas nulas, cada corte propio de la fila $r-1$ corresponde a algún prefijo de columnas. Si su longitud es $c$, en la fila $r$ el mismo prefijo mide entre $c$ y $c+w$. Sigue siendo propio porque $0<c<A+(r-1)w$. Se cumplen las ventanas de la [pila con espesores](../../avances-2026-11-28/estrategia/PROPUESTA.md). El grado de una esquina de la escalera al final del espesor es $A+rw-2+(n-r)w-1=A+nw-3$.

Al clasificar los generadores de la expansión por el primer exterior que tocan, sus copias no vacías aportan $u^{-w}-1$. Las clases restantes deben generar la contracción de rango dos. Al multiplicar por el factor de rango tres queda $u^{(n-1-r)w}[w]_u$ por la serie de esa contracción. El orden real de los pivotes no cambia el multiconjunto total de partes positivas. Cada rayo de tamaño $s$ por $p$ incluye una aparición de la base sola y una de cada aumento desde $w$ hasta $(s-1)w$. Una recta pura de tamaño $s$ aporta las mismas partes con base cero, omitiendo el último cero. La fórmula de la escalera solo usa la suma por fila y el multiconjunto global, pues el exponente de la masa de la fila tras trasladar es constante. También se conserva la suma de los términos $e-1$ porque se conserva el número total de partes positivas. Esto da la serie aun si las composiciones no proceden de un mismo orden real.

## 2. El tramo binario

El corte de flujo con $t$ columnas del lado de la fuente paga las cargas de las demás y al menos $\min(t,d_r)$ por fila. Se alcanza eligiendo el lado de cada fila. Las $t$ cargas mayores dan el corte más exigente. Con totales iguales, (F) asegura la matriz entera.

Para el suavizado se toman los prefijos del tramo binario, sin el estado inicial. En dos filas sucesivas, sus sumas totales difieren en $[r\in U]-[r\in S]$. Si difieren en uno, la orientación del primer desacuerdo está forzada. Si son iguales, hay una cantidad par de desacuerdos y cualquier inicio preserva los márgenes. Alternar conserva cada suma de columna y la suma de las dos filas en cada prefijo. Equilibrar ese prefijo minimiza su contribución cuadrática. Si hay empate, el coeficiente menor recibe la unidad adicional. El signo de $\gamma_r-\gamma_{r-1}$ es exactamente el necesario para el estado de entrada. Si una restricción fallara, la alternancia disminuiría estrictamente alguno de los dos funcionales sin empeorar el anterior. El argumento no presupone que las diferencias con filas vecinas se mantengan durante el cambio. La minimización es global y solo está restringida por los márgenes.

En la primera lista se agregan los saltos de $J_1$. Antes de la segunda quedan los del complemento de $J_2$. Una posición usada en ambas puede pasar de uno a cero dentro del tramo binario. No se exige disjunción entre listas.

## 3. Una cota común y el caso de dos columnas

Sea $B=\sum_r d_r$, $D=\max_r d_r$ y $c=\lfloor n/2\rfloor$. Todas las cargas binarias son a lo sumo $c$, pues un centro tiene a lo sumo $c$ pares disjuntos y una columna binaria pura tiene un solo par. Para $n=1$ no hay ningún par. Si $d_r\ge0$ y $B\ge cD$, vale (F). En efecto, para $1\le t\le D$ se tiene
$$
 \sum_r\min(t,d_r)\ge(t/D)B\ge tc.
$$
Para $t>D$ basta la igualdad de totales. Esto incluye $D=0$.

En una sola lista de saltos disjuntos se tiene $D=n-1-\sum_j h_j$, donde $h_j$ es el máximo de la columna no binaria $j$. Su costo es a lo sumo $nh_j/2$, de modo que $B\ge nD/2$. En particular basta una sola columna no binaria. Puede ser un centro con rayos de tamaños arbitrarios o una recta pura larga, con pares en todos los demás lugares.

**Criterio adicional.** Supongamos que ya hay dos listas con disjunción interna. En cada columna no binaria $j$ completemos sus rayos con puntos sueltos hasta formar una partición $\mathcal P_j$ de $Q$. Esto también sirve para una recta pura. Sean $s_j$ el tamaño de la mayor clase y $C_j=\sum_{A\in\mathcal P_j}\binom{|A|}2$. Si
$$
 \sum_j s_j\le n,
$$
la no negatividad y (F) son automáticas.

*Prueba.* Fijemos una fila $r$ y escribamos $x_j$ para su entrada en la columna no binaria ordenada $j$. La cantidad de entradas estrictamente menores que $x_j$ es $\sum_A\min(|A|,x_j)$, contando también un cero por clase. Luego
$$
 r\ge\sum_A\min(|A|,x_j)\ge nx_j/s_j.
$$
De aquí $\sum_j x_j\le r$, es decir $d_r\ge0$. Esta conclusión todavía vale cuando $\sum_j s_j=n+1$ porque $r(n+1)/n<r+1$ y las entradas son enteras.

En la columna $j$ quedan a lo sumo $n-r-1$ entradas estrictamente mayores que $x_j$. Por tanto
$$
 2C_j-nx_j=\sum_A |A|(|A|-1-x_j)
 \le s_j\sum_A (|A|-1-x_j)^+
 \le s_j(n-r-1).
$$
Si $\sum_j s_j\le n$, sumando y usando $2B=n(n-1)-2\sum_j C_j$ resulta
$$
 2B\ge n(r-\sum_j x_j)=nd_r.
$$
Vale para toda fila y basta la cota común. $\square$

**Corolario.** Si hay exactamente dos columnas no binarias, pongamos una a cada lado. Sean $s,t$ sus tamaños máximos. Dos clases no triviales de columnas distintas se cortan en a lo sumo un punto, por unicidad de la recta de un par exterior. Por tanto $s+t\le n+1$. El criterio anterior cubre $s+t\le n$.

Si $s+t=n+1$, las dos clases mayores cubren $Q$ y comparten exactamente un punto. Toda otra clase de la primera partición está contenida en la segunda clase mayor y por ello es un punto. Vale lo mismo a la inversa. Así las dos entradas son $(r+s-n)^+$ y $(r+t-n)^+$. Se obtiene
$$
 d_r=\min(r,s-1,t-1,n-1-r),\quad
 D=\min(s-1,t-1),\quad
 B=\binom n2-\binom s2-\binom t2=(s-1)(t-1).
$$
Como $(s-1)+(t-1)=n-1$, se cumple $\max(s-1,t-1)\ge\lfloor n/2\rfloor$. Entonces $B\ge cD$ y vale (F). Cuando $s=t$, el redondeo de la capacidad binaria es importante porque $B<nD/2$. $\square$

**Alcance.** Para contar columnas, todos los rayos de un mismo punto de $T$ van juntos. Cada recta larga enteramente en $Q$ cuenta por separado. Se permiten dos centros arbitrarios sin rectas puras largas, un centro arbitrario y una recta pura larga, o dos rectas puras largas y solo pares y puntos sueltos en los centros. La prueba produce Stanley mediante una pila virtual.
