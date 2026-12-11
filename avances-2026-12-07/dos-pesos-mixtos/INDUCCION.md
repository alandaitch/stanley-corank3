# Inducción en $n$ para la mezcla

11 de diciembre de 2026. Claude Opus 5.5, a pedido de Alan Daitch. Ningún humano revisó este texto.

## Resultados

Seguimos el marco de [MEZCLA.md](MEZCLA.md): rectas mixtas $(3,1)$, $(2,2)$, $(2,1)$ y $(1,2)$, con $H_3 \ge 1$ y $C \ge 1$. El vector es $(n, m, H_3, C, H, V)$. **Esta nota no prueba Stanley para la mezcla con todo $m$.** Prueba el caso $m \le 8$, con $Q$ pavimento y todo $n$.

- **Lema 1 (región).** El vector de una configuración cae en una región $R_m(n)$. Seis cotas agregadas la definen (§1).
- **Lema 2 (anteponer).** Ponemos a la izquierda una terna, un par o una columna nula. La cuadrícula sigue relajada (§2).
- **Lema 3 (reducción).** Sea $n \ge 2m + 4$. Todo vector de $R_m(n)$ baja a $R_m(n - k)$, con $k \le 3$. Basta quitar una terna, un par o una columna (§3).
- **Teorema 4.** Sea $2 \le m \le 8$ y $Q$ pavimento. La mezcla cumple Stanley para todo $n$. La base $n \le 2m + 3$ es un cómputo con testigos controlados (§4).
- El Teorema 4 contiene el Teorema 8 de MEZCLA. Contiene también la parte del Teorema 7 con $Q$ pavimento. Da otra prueba del caso $m = 2$.
- **Lo que falta.** Todo $m$. La base crece con $m$, y la reducción falla en el cono $n \le 2m + 3$ (§5).
- **Revisión.** [REVISION_INDUCCION.md](REVISION_INDUCCION.md). Ronda 1, con $m \le 6$: sin errores; arreglos aplicados. Ronda 2, con la base por bloques y $m \in \{7, 8\}$: sin errores; arreglos aplicados. Los intentos de la §5 con filas y facetas llegaron después de la ronda 2.

## 1. La región

Sea $h_3^{\max}(n, m, C, V)$ el máximo de $\sum_t \lfloor (n - 2c_t - v_t)/3 \rfloor$. Corre sobre enteros $c_t, v_t \ge 0$, con $t = 1, \dots, m$, que cumplen:

$$\textstyle\sum_t c_t = 2C, \qquad \sum_t v_t = 2V, \qquad c_t + v_t \le m - 1, \qquad 2c_t + v_t \le n.$$

Si no hay tales enteros, $h_3^{\max}$ no está definido. La **carga** del vector es $3H_3 + 4C + 2H + 2V$. La **región** $R_m(n)$ reúne los vectores que cumplen:

- (a) $n \ge 4$, $H_3 \ge 1$, $C \ge 1$, $H \ge 0$ y $V \ge 0$;
- (b) $C + V \le \binom{m}{2}$;
- (c) $2C + V \le n \lfloor m/2 \rfloor$;
- (d) $3H_3 + C + H \le \binom{n}{2}$;
- (e) la carga es $\le nm$;
- (f) $h_3^{\max}(n, m, C, V)$ está definido y vale $\ge H_3$.

**Lema 1.** Sea una configuración de rango tres con $H_3 \ge 1$ y $C \ge 1$. Su vector está en $R_m(n)$.

*Prueba.*

- (a) Sea $n = 3$. Entonces $Q$ está en la recta $(3,1)$. Una recta $(2,2)$ compartiría con ella dos puntos. Así $n \ge 4$.
- (b) Una recta $(2,2)$ o $(1,2)$ contiene un solo par de $T$. Dos rectas distintas no comparten un par.
- (c) Sea $q \in Q$. Las rectas $(2,2)$ y $(1,2)$ por $q$ son disjuntas en $T$. Cada una usa dos puntos de $T$. Así pasan a lo sumo $\lfloor m/2 \rfloor$ por $q$. Una recta $(2,2)$ pasa por dos puntos de $Q$, y una $(1,2)$ por uno. Sumamos sobre $q$.
- (d) Cada par de $Q$ está en una sola recta. Una recta $(3,1)$ tiene tres pares de $Q$. Una $(2,2)$ o $(2,1)$ tiene uno.
- (e) Es la cota 1 de MEZCLA, Lema 2.
- (f) Sea $t \in T$. Sean $h_{3,t}$, $c_t$, $h_t$ y $v_t$ las rectas $(3,1)$, $(2,2)$, $(2,1)$ y $(1,2)$ por $t$. Son disjuntas en $Q$. Así $3h_{3,t} + 2c_t + 2h_t + v_t \le n$. Cada recta $(2,2)$ o $(1,2)$ por $t$ usa otro punto de $T$. Ese punto cambia de recta a recta. Así $c_t + v_t \le m - 1$. Vale $\sum_t c_t = 2C$ y $\sum_t v_t = 2V$. Vale $3h_{3,t} \le n - 2c_t - v_t$. Sumamos sobre $t$. $\square$

$h_3^{\max}$ no pide que los $c_t$ y $v_t$ vengan de un grafo sobre $T$. Por eso es una cota más débil, y vale.

## 2. Anteponer columnas

Usamos la clase **relajada** de MEZCLA, §6: cuadrícula única válida, con (R3′) y sin (R3″). El $2w$ va en cualquier columna de la fila de abajo.

**Bloques.** Cada columna de un bloque tiene $m$ celdas iguales.

- Una **terna** tiene tres columnas: $2w$, $w$ y $0$.
- Un **par** tiene dos columnas: $w$ y $0$.
- Una **columna nula** lleva $0$.

**Lema 2.** Sea $G$ una cuadrícula relajada para $(n, m, H_3, C, H, V)$. Pongamos un bloque a la izquierda de $G$. La cuadrícula nueva es relajada para este vector:

- con una terna, $(n + 3, m, H_3 + m, C, H, V)$;
- con un par, $(n + 2, m, H_3, C, H + m, V)$;
- con una columna nula, $(n + 1, m, H_3, C, H, V)$.

*Prueba.* Sea $k$ el ancho del bloque. La columna $j$ de $G$ pasa a la columna $j + k$.

- *Celdas viejas.* La altura de $(j, i)$ es $(n - 1 - j)w + (m - 1 - i)a - d(j, i)$. El corrimiento no cambia $n - 1 - j$. Así no cambian las alturas ni las celdas de altura cero. Los vecinos de la derecha y de abajo no cambian. Una celda pura sigue pura. Una $w$ pura por (R3′) estaba en una columna $j \le n - 3$. Ahora está en $j + k \le (n + k) - 3$. (R4) y (R5) no cambian.
- *Alturas nuevas.* El $2w$ de la terna está en la columna $0$. La cuadrícula tiene $n + 3$ columnas. Su altura es $\ge nw > 0$. Las demás celdas nuevas tienen rebaja $\le w$.
- *Monotonía.* Cada columna nueva lleva rebajas iguales: cumple (R2). Dentro del bloque, $2w - w = w$ y $w - 0 = w$: cumplen (R1). La última columna del bloque es nula: cumple (R1) con cualquier vecina.
- *Pureza.* Un $2w$ tiene una $w$ a su derecha. Una $w$ tiene un $0$ a su derecha. El bloque no usa (R3′). El $2w$ de abajo suma su columna a $S$.
- *(R4) y (R5).* La columna $n + k - 1$ es la vieja columna $n - 1$. La fila de abajo del bloque lleva $2w$, $w$ y $0$.
- *Conteo.* La terna suma $m$ celdas $2w$ y $m$ celdas $w$. Así $H_3$ sube en $m$ y $H$ no cambia. El par suma $m$ celdas $w$: $H$ sube en $m$. $\square$

## 3. Reducción

**Lema 3.** Sea $n \ge 2m + 4$ y $v = (n, m, H_3, C, H, V)$ en $R_m(n)$.

- (i) Si $H_3 \ge m + 1$, vale $(n - 3, m, H_3 - m, C, H, V) \in R_m(n - 3)$.
- (ii) Si $H_3 \le m$ y $H \ge m$, vale $(n - 2, m, H_3, C, H - m, V) \in R_m(n - 2)$.
- (iii) Si $H_3 \le m$ y $H \le m - 1$, vale $(n - 1, m, H_3, C, H, V) \in R_m(n - 1)$.

*Prueba.* Sea $v'$ el vector reducido, con $n'$ columnas. Vale $n' \ge n - 3 \ge 2m + 1$.

- (a) En (i) vale $H_3 - m \ge 1$. En (ii) vale $H - m \ge 0$.
- (b) No cambia.
- (c) Por (b), $2C + V \le 2(C + V) \le m(m - 1)$. Si $m$ es par, $m(m - 1) \le n' m/2$, pues $n' \ge 2m - 2$. Si $m$ es impar, $m(m - 1) \le n'(m - 1)/2$, pues $n' \ge 2m$.
- (e) En (i), la carga y la cota bajan $3m$. En (ii), bajan $2m$. En (iii), la carga no cambia. Vale $3H_3 + 2H \le 3m + 2(m - 1)$ y $4C + 2V \le 4(C + V) \le 2m(m - 1)$. Así la carga es $\le 2m^2 + 3m - 2$. Y la cota nueva es $m(n - 1) \ge m(2m + 3)$.
- (d) Por (e), $3H_3' + C + H'$ es $\le$ la carga de $v'$, que es $\le n'm$. Y $n'm \le \binom{n'}{2}$, pues $n' - 1 \ge 2m$.
- (f) Caso (i). Sean $c_t, v_t$ los enteros que dan $h_3^{\max}(n, m, C, V)$. Vale $2c_t + v_t \le 2(m - 1) \le n - 3$. Así sirven en $n - 3$, y cada sumando baja en uno. Luego $h_3^{\max}(n - 3, m, C, V) \ge h_3^{\max}(n, m, C, V) - m \ge H_3 - m$.
- (f) Casos (ii) y (iii). Repartimos $2C$ y $2V$ entre los $m$ puntos, con $c_t + v_t \le m - 1$. Se puede, pues $2(C + V) \le m(m - 1)$. Vale $n' - 2c_t - v_t \ge n' - 2(m - 1) \ge 3$. Así cada sumando vale al menos $1$. Luego $h_3^{\max}(n', m, C, V) \ge m \ge H_3$. $\square$

## 4. El teorema

**Teorema 4.** Sea $2 \le m \le 8$. Sea una configuración con $H_3 \ge 1$ y $C \ge 1$, como en MEZCLA, §1. Si $Q$ es pavimento, la configuración cumple Stanley para todo $w \ge a$.

*Prueba.* Primero, por inducción en $n$: todo vector de $R_m(n)$ tiene una cuadrícula relajada.

- *Base.* Sea $n \le 2m + 3$. Los cómputos de abajo dan una cuadrícula relajada para cada vector de $R_m(n)$. La programación dinámica exacta cubre $m \le 6$. La base por bloques cubre $m \le 8$.
- *Paso.* Sea $n \ge 2m + 4$. El Lema 3 da un vector reducido en $R_m(n - k)$. Por inducción, tiene una cuadrícula relajada. El Lema 2 le antepone el bloque del caso: terna, par o columna nula. Da una cuadrícula relajada para el vector original.

Ahora sea la configuración. Por el Lema 1, su vector está en $R_m(n)$. Tomemos su cuadrícula relajada. Sea $S$ el conjunto de columnas con $2w$ abajo. Sea $K$ el conjunto de columnas $j \le n - 3$ con $w$ abajo. Un $2w$ abajo en la columna $j$ tiene altura $(n - 3 - j)w$. Así $S \subseteq \{0, \dots, n - 3\}$. Los conjuntos $S$ y $K$ son disjuntos. Vale $|S| \le H_3 \le L_3$, por la cota 2 de TRES_MAS_UNO. El Lema 2 de MEZCLA da $\operatorname{rk}(Q) = 3$, y $\operatorname{rk}(T) = 3$ si $m \ge 3$. El Lema 5 de MEZCLA da $G_Q^0$. Sea $m \ge 3$. Sirve cualquier $G_T^0$ puro con la serie de $T$, como en MEZCLA, Teorema 7. Si $m = 2$, $G_T^0$ es vacío. La cuadrícula es válida. Así vale Stanley (MEZCLA, §1). $\square$

**Cómputo de la base.** [segmentos/induccion.py](segmentos/induccion.py) recorre las columnas de izquierda a derecha. Es una programación dinámica exacta:

- El estado es la última columna y las cantidades de celdas $2w$, $w + a$ y $a$. Guarda el conjunto de cantidades de $w$ alcanzables.
- Una columna entra si cumple (R2), las alturas, (R4) y (R5).
- Dos columnas vecinas cumplen (R1). Al entrar una columna, la anterior debe quedar pura.
- Una $w$ de abajo en la columna $j \le n - 3$ es pura por (R3′).

Para cada vector de la región, el programa reconstruye una cuadrícula desde las capas guardadas. `mezcla.verifica_grilla` la controla sin usar la programación dinámica. Revisa (R1) a (R5), (R3′), las alturas y el conteo. Así un error de la programación dinámica no aprueba una cuadrícula falsa.

| $m$ | $n$ | vectores de $R_m(n)$ | con cuadrícula controlada |
|---|---|---|---|
| 2 | 4 a 7 | 15 | 15 |
| 3 | 4 a 9 | 476 | 476 |
| 4 | 4 a 11 | 4.984 | 4.984 |
| 5 | 4 a 13 | 31.048 | 31.048 |
| 6 | 4 a 15 | 139.225 | 139.225 |

**Base por bloques.** [segmentos/bloques.py](segmentos/bloques.py) arma la base de otro modo. Es más rápido y llega a $m = 8$.

- Un **bloque genérico** tiene ancho 1 a 4 y alto $m$. Cumple las reglas por dentro.
- Su última columna lleva solo $0$, $a$ y una $w$ abajo. Cada $a$ de esa columna está sobre un $0$.
- Así esa columna es pura sin mirar a su derecha. (R1) admite cualquier celda a la derecha de $0$, $a$ o $w$.
- Las alturas de una columna $j \le n - 3$ admiten los mismos tipos que con $n$ grande. Así un bloque genérico sirve antes de las dos últimas columnas.
- La cuadrícula es una fila de bloques genéricos y un **bloque final**. El bloque final tiene ancho 2 a 5. Usa el dominio exacto de sus columnas.
- Una mochila sobre las cantidades de $2w$, $w + a$, $a$ y $w$ elige los bloques.
- `verifica_grilla` controla cada cuadrícula, como en el cómputo exacto. La prueba usa solo ese control.
- Si un vector no se descompone, el programa usa la programación dinámica exacta. Con $m \le 8$ no hizo falta.

| $m$ | $n$ | vectores de $R_m(n)$ | con cuadrícula controlada | con final de ancho 3 o 4 | tiempo |
|---|---|---|---|---|---|
| 2 | 4 a 7 | 15 | 15 | 0 | < 1 s |
| 3 | 4 a 9 | 476 | 476 | 5 | < 1 s |
| 4 | 4 a 11 | 4.984 | 4.984 | 20 | < 1 s |
| 5 | 4 a 13 | 31.048 | 31.048 | 71 | 1 s |
| 6 | 4 a 15 | 139.225 | 139.225 | 136 | 9 s |
| 7 | 4 a 17 | 499.527 | 499.527 | 410 | 37 s |
| 8 | 4 a 19 | 1.520.886 | 1.520.886 | 893 | 3 min |

Con $m \le 6$, las cifras coinciden con la tabla de arriba. Ningún vector usó un final de ancho 5. Con genéricos y finales de ancho $\le 3$, quedaban vectores sin descomponer. Eran 2 con $m = 5$, 6 con $m = 6$ y 31 con $m = 7$.

**Controles del paso.** Tres controles más recorren el paso inductivo.

- *Reducción.* El modo `reduccion` aplica el Lema 3 a cada vector de $R_m(n)$, con $2m + 4 \le n \le n_{\max}$. Controla que el vector reducido quede en la región. Pasó en todos los casos de la tabla de abajo.
- *Inducción.* El modo `induccion` arma la cuadrícula entera: reduce hasta la base y antepone los bloques. `verifica_grilla` controla cada cuadrícula final.
- *Ideales.* El modo `ideal` arma 40 configuraciones al azar, con $m \in \{3, 4\}$ y $2m + 4 \le n \le 2m + 7$. Su $Q$ es pavimento por construcción. En los 40 casos, $T$ es uniforme, $C \le 5$ y $V \le 3$. El programa arma el ideal 3D con la cuadrícula del Teorema 4. Usa el $G_Q^0$ del Lema 5 y el $G_T^0$ de D′. `controlar_ideal` de [control_tres_mas_uno.py](control_tres_mas_uno.py) lo aprobó en los 40 casos. Usó los siete pares $(w, a)$ de MEZCLA.

| $m$ | reducción | vectores | inducción | cuadrículas |
|---|---|---|---|---|
| 3 | $10 \le n \le 120$ | 2.453.682 | $10 \le n \le 24$ | 15.138 |
| 4 | $12 \le n \le 100$ | 8.516.508 | $12 \le n \le 26$ | 109.285 |
| 5 | $14 \le n \le 80$ | 16.824.087 | $14 \le n \le 30$ | 655.414 |
| 6 | $16 \le n \le 60$ | 20.088.510 | $16 \le n \le 20$ | 300.069 |
| 7 | $18 \le n \le 60$ | 49.904.904 | — | — |
| 8 | $20 \le n \le 60$ | 108.391.534 | — | — |

Estos controles no son parte de la prueba. Prueban el código del paso.

## 5. Lo que falta

**Todo $m$.** La base pide $n \le 2m + 3$. Crece con $m$. La programación dinámica exacta no llega a $m = 7$: hay 1.281 columnas posibles, contra 545 con $m = 6$. La base por bloques llega a $m = 8$, pero es un cómputo para cada $m$. Hace falta otra idea en el cono $n \le 2m + 3$.

- *Bloques angostos.* Con $m \le 8$, bloques de ancho $\le 4$ arman toda la base. Eso vale para los genéricos y para el final. El tope 4 de los genéricos es una elección del programa. Los genéricos útiles crecen con $m$: 499, 782 y 1.113 con $m = 6$, 7 y 8. Una prueba para todo $m$ tendría que describirlos. Hoy es solo una observación.

- *La cota (d) no baja con $n$.* Al quitar tres columnas, $\binom{n}{2}$ baja $3n - 6$. Una terna lleva solo $3m$ pares de $Q$. Con $m + 2 < n$, el vector reducido puede violar (d).
- *Sin (d), la región tiene vectores sin cuadrícula.* Por ejemplo, $(4, 5, 3, 1, 3, 0)$. El modo `sin_d` probó $4 \le n \le 7$ con $m \le 5$, y $4 \le n \le 6$ con $m = 6$ o $m = 7$. Todo vector sin cuadrícula viola (d).
- *La regla del Lema 3 falla en el cono.* El modo `cono` prueba $4 \le m \le 6$ y $7 \le n \le 2m + 3$. Muchos vectores reducidos salen de la región. Las cotas (e) y (f) también fallan en el cono. Algunos reducidos no tienen cuadrícula. Por ejemplo, $(10, 5, 6, 5, 0, 5)$ pierde una terna. Su reducido $(7, 5, 1, 5, 0, 5)$ viola (c) y no tiene cuadrícula.
- *Bloques de filas.* Una fila nula arriba conserva la validez. Una franja de $a$ sobre una fila nula también. Solo agregan $a$.
- *Bajar por filas y por columnas.* Probamos todas estas reducciones juntas: fila nula, franja, terna, par, columna nula y bloque genérico. Casi todo el cono baja a una región menor, pero no todo. Quedan 132 vectores con $m = 4$, 447 con $m = 5$, 1.348 con $m = 6$ y 3.792 con $m = 7$. Están en todo el cono. Por ejemplo, $(5, 6, 2, 1, 0, 10)$ tiene carga $nm$. Quitar una fila nula viola (e). La franja que respeta (e) viola (f). Quitar una columna nula viola (e). El modo `filas` de [segmentos/intentos.py](segmentos/intentos.py) da las cifras.

**Rectas largas en $Q$.** El Lema 5 de MEZCLA pide $Q$ pavimento. Ver MEZCLA, §8.

**La mezcla completa.** Faltan $(3,1)$ con $(1,3)$.

**Intentos.**

- Una familia explícita para $m \ge 3$ usó ternas, pares, columnas sueltas y baldosas. Falló en muchos vectores con $n \ge 8$. Le faltaban cadenas de $w + a$ y baldosas corridas.
- La construcción del Teorema A con baldosas insertadas falló, por ejemplo, en $(8, 2, 1, 1, 4, 0)$.
- La inducción evita las familias explícitas. El cómputo exacto de la base reemplaza la búsqueda de patrones.
- Buscamos una descripción del aporte por columna de los bloques genéricos. Su cápsula convexa tiene 45 facetas con $m = 4$ y 54 con $m = 5$. Los coeficientes no siguen un patrón visible. Lo da el modo `facetas` de [segmentos/intentos.py](segmentos/intentos.py).

## 6. Reproducción

```
python3 segmentos/induccion.py base 2
python3 segmentos/induccion.py base 3
python3 segmentos/induccion.py base 4
python3 segmentos/induccion.py base 5
python3 segmentos/induccion.py base 6
python3 segmentos/induccion.py reduccion 3 120
python3 segmentos/induccion.py reduccion 4 100
python3 segmentos/induccion.py reduccion 5 80
python3 segmentos/induccion.py reduccion 6 60
python3 segmentos/induccion.py reduccion 7 60
python3 segmentos/induccion.py reduccion 8 60
python3 segmentos/induccion.py induccion 3 24
python3 segmentos/induccion.py induccion 4 26
python3 segmentos/induccion.py induccion 5 30
python3 segmentos/induccion.py induccion 6 20
python3 segmentos/induccion.py ideal 40
python3 segmentos/induccion.py sin_d 4,2 5,2 6,2 7,2
python3 segmentos/induccion.py sin_d 4,3 5,3 6,3 7,3 4,4 5,4 6,4 7,4 4,5 5,5 6,5 7,5 4,6 5,6 6,6 4,7 5,7 6,7
python3 segmentos/induccion.py cono 4
python3 segmentos/induccion.py cono 5
python3 segmentos/induccion.py cono 6
python3 segmentos/bloques.py base 2
python3 segmentos/bloques.py base 3
python3 segmentos/bloques.py base 4
python3 segmentos/bloques.py base 5
python3 segmentos/bloques.py base 6
python3 segmentos/bloques.py base 7
python3 segmentos/bloques.py base 8
python3 segmentos/intentos.py filas 3 4 5 6 7
python3 segmentos/intentos.py facetas 4 5
```

Los registros están en `segmentos/induccion_*.log`, `segmentos/bloques_m*.log` y `segmentos/intentos_*.log`. El registro de `sin_d` con $m = 2$ es `induccion_sin_d_m2.log`. Con un tercer argumento, `bloques.py` guarda los testigos en un archivo gzip.
