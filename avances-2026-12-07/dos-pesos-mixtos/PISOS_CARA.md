# La cara entera para espacios grandes

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** Sea $P$ simple de rango tres con $v\ge1024$ puntos.
Hay un ideal puro de serie $h(P^*)$ que contiene la cara $F$ entera.
Esto prueba la [Conjetura F′](BANDAS.md) en ese rango, salvo que en el casi lápiz la serie residual es cero y se usa solo $F$.
La demostración es a mano.

La [cara reservada](CARA_RESERVADA.md) ya cubre muchos casos, pero su presupuesto para D′ puede ser cero.
En un plano proyectivo hay tantas rectas como puntos.
Para ganar margen ponemos dos pisos de espesores 2 y 4 antes de D′.
Los pisos usan partes de tamaño 2 y a lo sumo un 1.
Cada piso libera tantas casillas como doses menos uno.
La cuestión es si quedan suficientes partes de cada tamaño para construir el resto.

## 1. Incidencias cuando falla (C)

Usamos $K,J,L$ de [CARA_RESERVADA](CARA_RESERVADA.md).
Basta el caso de al menos dos rectas largas en que falla (C).
Luego $L<3v-8$.
También $L\ge v$. En efecto, la matriz de incidencia por puntos multiplicada por su traspuesta es la matriz de unos más la diagonal de los grados menos uno.
Es definida positiva porque cada punto está en al menos dos rectas.

**Tamaño máximo.** Sea $q=v-K\ge2$.
Para cada recta secundaria que corta a la mayor, sea $x$ su cantidad de puntos exteriores.
Entonces $\sum x=Kq$ y $\sum\binom x2\le\binom q2$.
En particular $L\ge1+Kq-\binom q2$.
Como $J\le q-1$, la falla de (C) da
$$
 1+Kq-\binom q2 < v+(q-1)/2+\binom q2.
$$
Al dividir por $q-1$ sale $K<q+3/2$.
Por Cauchy,
$$
 K^2 q^2\le(L-1)\sum x^2\le(L-1)q(v-1).
$$
Así $q\ge(v-1)/2$ y $K^2<6v$.
Con $v\ge1024$ resulta $q>0{,}92v$.
La misma desigualdad da $K^2<3v/0{,}92$, luego $K<1{,}81\sqrt v$ y $q>0{,}94v$.

**Cuántas rectas alcanzan un tamaño.** Sea $i\in\{2,3,4,5\}$.
Escribimos $t$ para la cantidad de rectas de tamaño $>i$ y $B$ para su matriz de incidencia, con una fila por punto.
Sea $A$ la matriz de adyacencia de los pares en rectas de tamaño $\le i$.
Pongamos $e_x$ igual al grado en ese grafo y $r_x$ igual a la cantidad de rectas de tamaño $>i$ por $x$.
Se tiene
$$
 BB^{\mathsf T}=\mathbf1\mathbf1^{\mathsf T}+\operatorname{diag}(r_x-1)-A,
 \qquad (K-1)r_x\ge v-1-e_x.
$$
Para un vector unitario $u\in\ker B^{\mathsf T}$ resulta
$$
 u^{\mathsf T}D u\ge q,\qquad D=(K-1)A+\operatorname{diag}(e_x).
$$
En particular $\|Du\|^2\ge q^2$.
Sumamos en una base ortonormal del núcleo y completamos a una base del espacio.
La suma completa es la suma de cuadrados de todas las entradas de $D$.
Por $e_x\le v-1$ y $\sum e_x\le i(i-1)(L-t)$,
$$
 (v-t)q^2\le\big((K-1)^2+v-1\big)i(i-1)(L-t).
 \tag{1}
$$
Como $L<3v$, deducimos
$$
 v-t<\frac{3(1{,}81^2+1)}{0{,}94^2} i(i-1)<15 i(i-1).
$$
Por tanto, al excluir una recta mayor, las cantidades $B_c=\#\{A'\ne L_0:|A'|>c\}$ cumplen
$$
 B_2,B_3\ge v-90,\qquad B_4,B_5\ge v-300.
 \tag{2}
$$
En particular $J\ge4$.

## 2. Dos pisos antes de D′

Reservamos primero $F$ como en CARA_RESERVADA, §2.
El problema residual tiene parámetro $N=v-1$ y grado $N-3$.
Usamos la [pila virtual con espesores](../../avances-2026-11-28/estrategia/PROPUESTA.md), §1.
Si la suma de espesores hasta un piso es $b$, su composición suma $N-b$.
La escalera se repite en todas sus alturas.
Los cortes de cada piso deben encontrar un corte del anterior en el intervalo desde el propio corte hasta ese corte más el espesor del piso nuevo.
Así las escaleras están anidadas y el ideal es puro.

Ponemos dos pisos, en este orden.

| Espesor $r$ | Suma $W$ | Doses | Unos |
|---|---|---|---|
| 2 | $v-3$ | $a=\lfloor(v-3)/2\rfloor$ | $\epsilon=(v-3)\bmod 2$ |
| 4 | $v-7$ | $b=\lfloor(v-7)/2\rfloor$ | $\epsilon$ |

Ponemos primero los doses.
Cada piso admite encima cualquier composición de suma correcta.
En efecto, sea $l$ un corte del piso siguiente de espesor $r'$.
Entonces $1\le l\le W-r'-1\le W-2$.
Alguno de $l,l+1$ es corte del piso actual.

**Balance.** El último piso de toda la pila sumará $K$.
Para $c\ge2$ el objetivo acumulado es $B_c$.
Un piso de espesor $r$ con $p$ partes $w$ aporta
$$
 D_c=\sum_{w}[w\le c<w+r]-(p-1)[c<r].
 \tag{3}
$$
En efecto, la fórmula de la escalera del informe de [D′, §4](../../continuacion-2026-11-27/informe.md) da, en el numerador tras multiplicar por $(1-y)^3$, un término inicial por piso.
Estos términos suman $1-y^{N-K}$.
Cada parte aporta $y^{N-w}-y^{N-w-r}$ y el piso aporta además $(p-1)(y^{N-r}-y^N)$.
Sumar los coeficientes con signo cambiado en grados $N-j$ para $j>c$ da (3), aparte del término inicial.
La recta mayor ya está en $-y^{N-K}$.
Por diferencias, basta conseguir $B_c$ para $c\ge2$ para acertar todos los grados hasta $N-3$.
El término constante se trata aparte. Todas las partes son propias de su composición.

Un piso de espesor uno solo cuenta sus partes de tamaño $c$.
Aplicando (3) a los dos pisos, los pisos finos deben dar estas cantidades de partes
$$
 t_2=B_2-a-\epsilon-1,\quad t_3=B_3-a-1,\quad
 t_4=B_4-b-\epsilon,\quad t_5=B_5-b,\quad t_c=B_c\quad(c\ge6).
 \tag{4}
$$
En particular $t_c> (v-8)/(c+1)$ para $2\le c\le5$.
Para $c=2,3$ basta $v/2-92>(v-8)/3$.
Para $c=4,5$ basta $v/2-300>(v-8)/5$.
Ambas valen para $v\ge1024$.

## 3. Los pisos finos

Ponemos $N'=v-7$ y $k=N'-K$.
El tablero de D′ tiene $K$ filas de largo $k$ y una de cada largo entre 1 y $k-1$.
Vale $J\le K-2< k$ por la cota de $K$.
Pedimos a cada nivel $1\le i\le J$ la suma
$$
 R_i=\sum_{c>i}t_c.
$$
La demanda ponderada es $\sum_{c\ge2}c t_c$.
Advertencia importante. Los $t_c$ pueden crecer de un tamaño al siguiente.
No invocamos el Lema 3 de D′ sin verificar su conclusión.

**Margen.** Antes de los dos pisos el área menos la demanda era $L-v$.
Un piso de espesor $r\in\{2,4\}$ con $h$ doses y $\epsilon$ unos reduce el área en $rW+\binom r2$, con $W=2h+\epsilon$.
Por (3) reduce la demanda en $\sum_{c=2}^{r-1}c+r(h+\epsilon)+(r+1)h$.
Gana $h-1$ de margen. Queda
$$
 M=L-v+a+b-2=L-7-\epsilon.
$$
Como $L\ge 2+(J+1)^2$ y $L\ge v$,
$$
 2M-k-J(J+1)\ge K+J-4-2\epsilon\ge0.
$$
Así $M\ge\lfloor k/2\rfloor+\binom{J+1}2$.
El Lema 2 del informe de D′ da suficientes filas en cada ronda.
Su prueba solo usa este margen, $J\le k-1$ y el tablero.

**Diferencias.** Mientras el nivel $i\ge2$ sigue activo con resto positivo, sea $c$ la cantidad de pagos anteriores de ese nivel menores que $k$.
El resto del nivel $i-1$ menos el del nivel $i$ vale $t_i-c$ por la regla de ofertas de D′.

- Si $2\le i\le5$, cada ronda contada retiró al menos $i+1$ filas.
  Había $v-8$ filas. Por (4), $c\le(v-8)/(i+1)<t_i$.
- Si $i\ge6$, sea $B=B_{i+1}$.
  Vale $B\ge1$ pues $R_i>0$.
  Las demandas desde ese nivel son las originales.
  Para $B\ge2$ la cota (1) del informe de D′, con $v-K=k+7$, da
  $R_i-k\le7+\binom B2-iB\le\binom B2$.
  Si $B=1$, solo una recta contribuye a $R_i$, de modo que $R_i\le K<k$.
  Si ya hubo una ronda con el nivel aún activo, pagó $k$ en la primera.
  Como en el Lema 3 del informe, $c+(i+1)\binom c2\le R_i-k$.
  Por tanto $c<B\le t_i$. Antes de la primera ronda también vale.

Así el resto superior siempre es estrictamente mayor.
La Proposición 4 y la §4 de D′ dan composiciones de sumas $N'-s$ para $1\le s\le k$.
Tienen al menos dos partes porque $J+1<K$.
Sus cortes cumplen el anidamiento.
Para $c\ge2$ el número total de partes de tamaño $c$ es $R_{c-1}-R_c=t_c$, tomando $R_i=0$ para $i>J$.

Con los dos pisos iniciales, (3) da la serie residual.
El primer piso fino cabe sobre el segundo grueso por la regla de cortes de §2.
Al agregar la cara reservada queda la serie pedida y se conserva la pureza.
$\square$

## 4. Respaldo y alcance

[Revisión independiente por IA](REVISION_PISOS_CARA.md). No señaló errores de prueba.

**Comprobado.** [El programa](segmentos/pisos_cara.py) ejecuta la construcción en 17 perfiles de planos proyectivos, planos afines y planos proyectivos menos un punto.
Muchos están debajo del umbral. Usa los parámetros de los planos.
Por cada par $(x,z)$ conserva el intervalo entero de $y$.
Verifica la monotonía, la cara en $z=0$ y el grado de las esquinas de cada piso.
El histograma suma todos los intervalos y se compara grado a grado con la fórmula de BANDAS.
[Registro](segmentos/pisos_cara.log). Para repetir, ejecutá `python3 segmentos/pisos_cara.py`.

**Intento insuficiente.** Tomar solo el primer piso grueso no garantiza el margen.
En un plano proyectivo de orden $p\ge5$ se tiene $v=L=p^2+p+1$, $K=p+1$, $J=p-1$.
Tras el piso de espesor 2 queda $k=p^2-3$ y el margen es $(v-3)/2-1$.
La exigencia $\lfloor k/2\rfloor+\binom p2$ es mayor.
El segundo piso gana espacio sin volver a pedir la misma cantidad de partes de tamaños 2 y 3.
Esta prueba no resuelve los tamaños menores que 1024 ni el problema general con pesos.
