# Pesos desiguales en diseños y restricciones arbitrarias de diseños

Trabajamos con un espacio lineal finito de rango tres. Las clases llevan pesos enteros positivos.
Sea $B$ la cantidad de rectas, $n$ la masa total y $M$ el peso puntual máximo.
Sea $d_p$ la cantidad de rectas del punto $p$. Escribamos $d_* = \max_p d_p$.
Una clase es pesada cuando su peso supera uno.
Pongamos $C=\sum_{p\text{ pesado}}(d_p-1)$.
Las dos mayores masas de rectas distintas son $K$ y $J+2$. Escribamos $k=n-K$.

**Teorema 1.** Las siguientes condiciones simultáneas garantizan un ideal puro.

$$
 B\ge6400,\quad J<k,\quad n\le1.01B,\quad J+2\le1.09\sqrt B,\quad
 d_*\le2\sqrt B,\quad C\le B/20 .
$$

Además, al menos $B/4$ rectas deben pesar $M$ o más.
Se permiten incidencias arbitrarias y rectas de tamaños distintos.

## Vida y presupuesto

Elegimos una máxima $A$. Sea $u_p$ el peso de $p$, y $w_L$ la masa de $L$.
Para $1\le i\le J$ definimos
$$
R_i=\sum_{L\ne A}(w_L-i-1)^+
       -\sum_p(d_p-1)(u_p-i-1)^+ .
$$
Usamos $R_{J+1}=0$. Alguna secundaria por un punto de peso $M$ pesa al menos $M+1$.
Esto se debe a que hay al menos dos rectas distintas por cada punto.
Por tanto $J\ge M-1$. El presupuesto del [tablero firmado](../hall/criterio_firmado.md) vale $b'=B-1-C$.
El caso $J=0$ se construye con partes unitarias.

Para cada $2\le i\le J$, sea $\delta=R_{i-1}-R_i$.
Cuenta secundarias de masa al menos $i+1$, restando las correcciones puntuales correspondientes.
Si $i<M$, tenemos
$$
\delta\ge B/4-1-C\ge0.19B,qquad R_i\le d_*n\le 2.02B^{3/2}.
$$
Como $B\ge6400$, vale $3\binom\delta2\ge(3/2)(0.19B)(0.18B)>2.02B^{3/2}$.
La primera desigualdad usa $\delta-1\ge0.18B$.
Para $i\ge M$ no queda corrección en esa diferencia ni en $R_i$.
Sea $z$ el número de secundarias de masa al menos $i+2$.
Sus intersecciones con $A$ tienen masa hasta $M$.
Entre dos secundarias la masa compartida también es hasta $M$.
Contando la unión exterior a $A$ obtenemos
$$ R_i-k\le M\binom z2-(i+1-M)z\le(i+1)\binom\delta2.$$
Aquí $z\le\delta$. Por tanto siempre hay una unidad de diferencia si $R_i>0$.
En efecto, en el segundo caso alguna secundaria contribuye siempre que $R_i>0$.
La última demanda $R_J$ es positiva por la existencia de una segunda recta máxima secundaria.
Estos argumentos, descendiendo desde ella, dan demandas positivas estrictamente decrecientes.
Además, para cada nivel $i\ge2$ cumplen
$$R_i-k\le\delta+(i+1)\binom\delta2.$$

Recordemos por qué estas condiciones bastan con el presupuesto mejorado.
Los cobros regulares vecinos difieren cero o uno. Tras $c$ diferencias unitarias, la separación vale $\delta-c$.
En la ronda inicial se ofrecía $k$ en todos los niveles, pues $K\ge J+2$.
Si un nivel todavía requiere pagos posteriores, en las rondas submáximas recibe en total
al menos $c+(i+1)\binom c2$. Esto cuenta las filas necesarias para las rondas restantes.
La [prueba de vida](../hall/criterio_firmado.md) implica entonces $c<\delta$ mientras quede necesidad positiva.
Con la poda de niveles finales quedan necesidades estrictamente decrecientes y positivas.
La identidad del área y los cargos por reservas dan la condición suficiente
$$b'\ge T+\binom J2.$$
La [demostración por cargos](UNA_CLASE_DOBLE.md) depende sólo de la vida y la identidad del área.
Ambas quedaron verificadas para estas demandas. La identidad para cualquier peso está en el [criterio firmado](../hall/criterio_firmado.md).
Aquí $T$ cuenta las rondas regulares cuya primera oferta supera la segunda.
Cada una usa dos filas, dando $T\le k/2$.
Para $J\ge2$, separar las rondas con un único nivel regular da
$$3T\le k+1+\sqrt{R_1-R_2}\le n+1+\sqrt B.$$
En efecto, las rondas con un solo nivel, salvo la transición, pagan al menos $1+3+\cdots+(2u-1)$.
Su saldo al comenzar es hasta $R_1-R_2$.
El [lema de rondas](../local/DOS_CLASES_DOBLES.md) detalla la transición. Usa solamente ofertas y diferencias.

Por tanto $T\le0.341B$ si $J\ge2$.
Asimismo $\binom J2\le1.09^2 B/2<0.595B$.
Su suma es inferior a $b'\ge0.95B-1$. Para $J=1$ alcanza $T\le n/2$ directamente.
La conversión del [criterio firmado](../hall/criterio_firmado.md) produce el ideal puro con el numerador geométrico.
Esto demuestra el teorema. □

## Diseños completos

Sea $S(2,r,v)$ un diseño de rango tres. Cada recta tiene $r\ge3$ puntos.
Sea $d=(v-1)/(r-1)\ge100$ la cantidad de rectas por punto.

**Teorema 2.** Hasta $d/100$ puntos pueden tener peso superior a uno.
Supongamos $M\le r$ y que la suma de excesos $u_p-1$ nunca supera $d/100$ por recta.
El vector $h$ del dual admite un ideal puro.
Los puntos pesados pueden formar rectas completas. El exceso total puede superar $d/100$.

**Prueba.** Un punto exterior a una recta tiene $r$ uniones distintas con sus puntos. Así $d\ge r$.
El número de rectas es $B=vd/r$, luego $B\ge v$ y $2d^2/3\le B\le d^2$.
Cada exceso puntual es hasta $d/100$, pues pertenece a una recta.
El exceso total es hasta $d^2/10000$. Obtenemos $n\le1.001B$ y $C\le0.015B$.
También $d\le2\sqrt B$. Todas las rectas tienen masa al menos $M$.

Si $r\le d/2$, la masa máxima de recta es hasta $0.51d<1.09\sqrt B$.
Si $r>d/2$, entonces $r>50$ y $B\ge(1-1/r)d^2\ge0.98d^2$.
La misma masa es hasta $1.01d<1.09\sqrt B$.
Finalmente $k\ge v-r=(r-1)(d-1)\ge2d-2>J$.
Quedan verificadas todas las hipótesis del teorema 1. □

## Restricciones sobre cualquier subconjunto suficientemente grande

Partamos del mismo diseño ambiente. Elijamos un conjunto arbitrario $X$ de $m$ puntos.
Escribamos $B_0=vd/r$ y $\mu=md/B_0$.
El número $\mu$ es la cantidad media de puntos de $X$ por recta ambiente.

**Teorema 3.** Supongamos $\mu\ge100$. Hasta $d/100$ puntos de $X$ tienen peso mayor que uno.
Cada recta ambiente acumula exceso de peso hasta $d/100$.
Si $M\le\mu+1-\sqrt{\mu/3}$, el dual de la restricción ponderada tiene un ideal puro.

**Prueba.** Elijamos uniformemente una recta ambiente. Sea $Y$ su cardinal en $X$.
Contar incidencias y parejas ordenadas da
$$
\mathbb E Y=\mu,\quad \mathbb E[Y(Y-1)]=m(m-1)/B_0,\quad
\operatorname{Var}(Y)=\frac{m(d-1)}{B_0}(1-m/v)\le\mu .
$$
Para la tercera identidad usamos $d^2-B_0=d(d-1)/r$ y $B_0=vd/r$.
Para $a>0$, la fracción con $Y\le\mu-a$ es hasta $\mu/(\mu+a^2)$.
En efecto, aplicamos Markov a $(Y-\mu-c)^2$ con $c=\operatorname{Var}(Y)/a$.
Esto da $\operatorname{Var}(Y)/(\operatorname{Var}(Y)+a^2)$ y vale también con varianza cero.
Para $a=\mu-1$ quedan más de $0.989B_0$ rectas con al menos dos puntos.
Sus restricciones son todas distintas. Constituyen exactamente las $B$ rectas de la restricción.
Tomando $a=\mu-M+1\ge\sqrt{\mu/3}$, al menos $B_0/4$ tienen cardinal al menos $M$.
Si $M=1$, las $B$ rectas supervivientes ya pesan al menos uno.

Además $r\ge\mu\ge100$, por lo que $B_0\ge0.99d^2$.
En particular $B>0.979d^2\ge6400$.
El conjunto elegido tiene rango tres, pues $m=\mu B_0/d\ge99d>r$.
Por cada punto pasan al menos dos rectas del conjunto elegido.
Su matriz de incidencias $P$ satisface
$$PP^{\mathsf T}=\boldsymbol1\boldsymbol1^{\mathsf T}+\operatorname{diag}(d_x-1).$$
Es definida positiva. Por tanto $B\ge m$.
El exceso total es hasta $d^2/10000$, luego $n\le1.001B$.
También $d_*\le d\le2\sqrt B$, $C\le d^2/100<B/20$ y $J+2\le r+d/100\le1.01d<1.09\sqrt B$.
Finalmente $k\ge m-r\ge98d>J$. Aplicamos el teorema 1. □

Cada teorema permite multiplicar todos los pesos por cualquier entero positivo común.
La [dilatación de cajas](UNA_CLASE_DOBLE.md) prueba esa afirmación.

El [programa geométrico](disenos_firmados.py) contrastó numeradores, cadenas y presupuestos exactos.
Incluyó 20 bandas afines con restricciones profundas y diez ponderaciones por encima del exceso global anterior.
[Registro](disenos_firmados.log)
El [control independiente](../local/rev_steiner_firmado.py) recorrió 104 ponderaciones y 46.457 rondas.
Su [control de restricciones](../local/rev_restricciones_steiner.py) reconstruyó completamente ocho supresiones.
Contó hasta 126.504 puntos y 89 longitudes diferentes en un caso.
[Diseños completos](../local/rev_steiner_firmado.log) · [Restricciones](../local/rev_restricciones_steiner.log)
