# E2. Una clase K para la franja $2m + 1 \le n \le 2m + 3$

12 de diciembre de 2026. Claude Opus 5.5. Ningún humano revisó este texto.
Revisión: [REVISION_MARCOS.md](../REVISION_MARCOS.md). Sus arreglos R1, R2 y R7 valen también acá.

Informe de cómputo de la §3.6 de [CONO.md](../CONO.md). Allí están los enunciados y las pruebas.

## 0. Respuesta corta

- Ninguna clase $K$ con $R \setminus X \subseteq K$ cumple (A) y (B) con movimientos universales.
- **Probado** con $m \ge 5$: la familia $D_m$ de §4.1 no tiene marco hacia un tamaño cubierto.
- **Comprobado** con $3 \le m \le 7$: el residuo con blanco $G^*$ no es vacío en $n = 2m + 1$.
- **Probado.** La obstrucción sale de las reglas de la cuadrícula. No depende de $K$ ni de (e).
- Fuera de la fila de abajo, cada $w$ pide un $0$ a su derecha.
- Con $n = 2m + 1$, una fila lleva a lo sumo $m$ celdas $w$. Una fila agregada lleva menos.
- Un vector denso no deja carga libre para esas filas.
- La mejor clase que hallé es $K_3$: (e) relajada a carga $\le nm + 3$.
- **Comprobado.** $K_3$ cumple (A) en la franja con $m \le 7$. No cumple (B).
- **Comprobado** con $m \le 7$: si el cono cuenta como cubierto, el residuo con blanco $G^*$ queda vacío.
- Falta una clase para el cono, dada por desigualdades y con cuadrícula.

## 1. Notación

- $v = (n, m, H_3, C, H, V)$. Celdas: $0$, $a$, $w$, $w + a$ y $2w$.
- Conteos: $\#2w = H_3$, $\#(w + a) = C$, $\#w = H_3 + C + H$ y $\#a = C + V$.
- Carga: $3H_3 + 4C + 2H + 2V$. Vale carga $= \#2w + 2\#w + 2\#a$.
- Holgura: $s = nm - \text{carga}$.
- $G_m(n)$: vectores con cuadrícula relajada, con $H_3, C \ge 1$ y $H, V \ge 0$.
- $G^*_m(n)$: todos los vectores con cuadrícula. Ahí $H$ y $V$ pueden ser negativos.
- $R'$: las cotas (a), (b), (c), (d) y (f) de $R$, sin (e).
- $K(\beta) = \{v \in R' : \text{carga} \le nm + \beta\} \setminus X$. Así $K(0) = R \setminus X$.
- Marco: composición de movimientos del Lema B1 (CONO.md, §3.1).
- Un marco agrega $h$ filas arriba y $k$ columnas a la izquierda.
- Un marco no mira la cuadrícula de $v'$. La última columna de cada bloque es de corte.
- Tamaño cubierto: $2 \le m' < m$ con $n' \ge 2m' + 1$, o $m' = m$ con $2m + 1 \le n' < n$.
- Inicio: $K$ en la franja. Blanco: $K$ en los tamaños cubiertos.
- Residuo de (B): vectores del inicio sin marco hacia un $v'$ del blanco.

## 2. Paso 1: G frente a R

### 2.1 Cómputo de G

- `gdp2.py` corre una programación dinámica exacta por columnas.
- Estado: interfaz, $\#2w$, $\#(w + a)$ y $\#a$. Los valores de $\#w$ van en bits.
- La interfaz guarda, por fila, los tipos admitidos a la derecha. Sale de `HOR` y de la pureza.
- **Comprobado.** `gdp2.py` y `gdp.py` dan el mismo $G$ con $m = 4, 5, 6$.
- Rango sin topes: $m \le 6$ y $4 \le n \le 17$, para $G$ y $G^*$.
- Con $m = 7$ la DP sin topes usó 1,85 GB en $n = 15$.
- En $n = 16, 17$ pasaría el límite de 2 GB. Bajé el rango.
- Con $m = 7$ usé `gdp6.py`, con topes $\#a \le 21$ y $\#(w + a) \le 21$.
- **Probado.** Esos topes son exactos para todo vector consultado.
- *Prueba.* $R$ pide $C + V \le 21$. Un marco solo agrega celdas.
- Entonces $\#a(v') \le \#a(v) \le 21$ y $\#(w + a)(v') \le C \le 21$. $\square$
- **Comprobado.** `gdp6.py` y `gdp4.py` coinciden con $(m, n) = (5, 11)$ y $(7, 15)$.
- Rango con $m = 7$: $5 \le n \le 17$. El mayor uso fue 1,17 GB y 16 s.

### 2.2 Qué cotas son reglas

Vectores de $G$ que violan cada cota, en la franja. Con $m = 7$, $G$ tiene topes.

| $m$ | $n$ | $\|G\|$ | $\|R\|$ | $\|X\|$ | (b) | (c) | (d) | (e) | (f) | máx. carga $- nm$ |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 7 | 211 | 87 | 1 | 70 | 0 | 0 | 87 | 78 | 5 |
| 3 | 8 | 383 | 129 | 0 | 171 | 0 | 0 | 169 | 179 | 6 |
| 3 | 9 | 643 | 180 | 0 | 345 | 0 | 0 | 287 | 365 | 7 |
| 4 | 9 | 2057 | 889 | 0 | 698 | 0 | 0 | 782 | 734 | 8 |
| 4 | 10 | 3222 | 1222 | 2 | 1350 | 0 | 0 | 1248 | 1403 | 9 |
| 4 | 11 | 4831 | 1602 | 0 | 2359 | 0 | 0 | 1905 | 2466 | 10 |
| 5 | 11 | 11331 | 5318 | 0 | 3558 | 0 | 0 | 4133 | 3700 | 9 |
| 5 | 12 | 16263 | 6921 | 0 | 6185 | 0 | 0 | 6037 | 6390 | 10 |
| 5 | 13 | 22810 | 8783 | 4 | 10059 | 0 | 0 | 8604 | 10314 | 11 |
| 6 | 13 | 45584 | 22694 | 6 | 13378 | 0 | 0 | 15203 | 13926 | 12 |
| 6 | 14 | 61959 | 28581 | 0 | 21609 | 0 | 0 | 20919 | 22211 | 13 |
| 6 | 15 | 82317 | 35159 | 0 | 32893 | 0 | 0 | 28032 | 33674 | 14 |
| 7 | 15 | 106129 | 77539 | 0 | — | 0 | 1 | 28590 | 1155 | 13 |
| 7 | 16 | 129251 | 94834 | 9 | — | 0 | 0 | 34387 | 1412 | 14 |
| 7 | 17 | 154996 | 114065 | 0 | — | 0 | 0 | 40807 | 1903 | 15 |

- **Comprobado.** $R \setminus X \subseteq G$ en la franja, con $3 \le m \le 7$.
- **Comprobado.** $R \setminus X \subseteq G^*$ en el cono usado: $4 \le n \le 2m$ con $m \le 6$, y $5 \le n \le 14$ con $m = 7$.
- **Comprobado.** (c) vale en todo $G$ con $m \le 6$ y $4 \le n \le 2m + 3$.
- (c) también vale en la franja con $m = 7$. Es una regla de la cuadrícula.
- **Comprobado.** (d) vale en todo $G$ de la franja con $m \le 6$.
- **Comprobado.** (d) falla en el cono ($n \le 2m$) con $3 \le m \le 6$.
- **Comprobado.** (d) falla con $m = 7$ y $n = 15$: $(15, 7, 34, 1, 3, 0)$ tiene cuadrícula. Viola (d) en 1.
- Entonces (d) no es una regla.
- **Comprobado.** (b), (e) y (f) fallan en miles de vectores de $G$.
- Con $m = 7$ los topes esconden las fallas de (b). No las medí.

### 2.3 La cota de carga de G

- **Comprobado.** El máximo de la carga en $G$ es $nm + n - 1$ con $m$ par.
- Con $m$ impar es $nm + n - 2$. Vale con $3 \le m \le 7$, en la franja.
- El máximo también se alcanza dentro de (b).
- Sea $K_A$ la clase $R'$ con esa cota en lugar de (e), sin $X$.
- **Comprobado.** $K_A$ tiene vectores sin cuadrícula: de 9 a 3204 por $(m, n)$. Falla (A).
- Sea $\beta_{\max}(m, n)$ el mayor $\beta$ con $K(\beta) \subseteq G$.

| $m$ | $\beta_{\max}$ en $n = 2m + 1, 2m + 2, 2m + 3$ | $\|K_A \setminus G\|$ |
|---|---|---|
| 3 | 3, 4, 5 | 9, 12, 15 |
| 4 | 3, 4, 5 | 154, 181, 202 |
| 5 | 4, 4, 5 | 292, 388, 431 |
| 6 | 3, 5, 5 | 1746, 2028, 2336 |
| 7 | 4, 3, 6 | 2514, 2954, 3204 |

- **Comprobado.** $K(3) \subseteq G$ en toda la franja con $3 \le m \le 7$.
- $\beta = 3$ es el mayor valor uniforme. Lo fijan $(m, n) = (3, 7), (4, 9), (6, 13)$ y $(7, 16)$.
- Los primeros vectores sin cuadrícula tienen $H_3$ grande y exceso 4.
- Ejemplos: $(9, 4, 10, 1, 3, 0)$, $(13, 6, 22, 1, 6, 0)$ y $(16, 7, 32, 1, 8, 0)$.
- **Comprobado.** $\text{conv}(G)$ tiene huecos con $m \ge 4$. Un hueco es un punto entero fuera de $G$.
- Huecos en $n = 2m + 1, 2m + 2, 2m + 3$: 6, 9, 17 con $m = 4$.
- Con $m = 5$: 83, 110, 117. Con $m = 6$: 390, 619, 560.
- Con $m = 2, 3$ no hay huecos.
- Entonces ningún sistema de desigualdades lineales describe $G$ con $m \ge 4$.
- Las facetas de $\text{conv}(G)$ van de 9 a 72 por $(m, n)$. No hallé un patrón.
- Reemplazo de (e) que propongo: carga $\le nm + 3$. Es la mejor cota uniforme de carga.
- No busqué otros coeficientes fuera de las facetas.

## 3. Paso 2: clases K y residuo de (B)

### 3.1 Clases medidas

- $K_0 = R \setminus X$: la base.
- $K_3 = K(3)$: la mayor relajación uniforme de (e) con (A).
- $K_A$ falla (A) (§2.3). No medí su residuo.
- **Probado.** Sea $K \supseteq R \setminus X$ con (A). Su residuo contiene al residuo con blanco $G^*$ e inicio $R \setminus X$.
- *Prueba.* Por (A), el blanco de $K$ está dentro de $G^*$. Un blanco menor no achica el residuo. $\square$

### 3.2 Movimientos

- Usé los movimientos 1 a 5 de CONO.md, §3.5, con bloques de ancho $k \le 10$ (`residuo.py`).
- Dos bloques seguidos forman un bloque genérico más ancho. Así $k \le 10$ incluye esas sumas.
- Con $n = 2m + 1$ un marco cubierto pide $k \le 2h \le 2m - 4$.
- Entonces $k \le 10$ da todos los marcos con $n = 2m + 1$ y $m \le 7$.
- También da todos los marcos con $m \le 6$ en toda la franja.
- Con $m = 7$ y $n = 16, 17$ faltan los anchos 11 y 12. Esas celdas son cotas superiores.
- **Comprobado.** Los marcos generalizados no agregan contenidos (`marcos.py`, $m \le 6$, $k \le 8$).
- En ellos la última columna del bloque toca la franja. Dan los mismos contenidos de bloque.

### 3.3 Residuo de (B)

Inicio: la clase en la franja. Blanco: la clase en los tamaños cubiertos. $k \le 10$.
En $K_3$ va entre paréntesis la parte del residuo dentro de $R \setminus X$.
La columna $G^*$ es la cota inferior de §3.1. El asterisco marca cotas superiores (§3.2).

| $m$ | $n$ | $\|K_0\|$ | residuo $K_0$ | $\|K_3\|$ | residuo $K_3$ | residuo $G^*$ |
|---|---|---|---|---|---|---|
| 3 | 7 | 86 | 45 | 118 | 61 (29) | 21 |
| 3 | 8 | 129 | 10 | 174 | 15 (4) | 0 |
| 3 | 9 | 180 | 3 | 227 | 5 (3) | 0 |
| 4 | 9 | 889 | 229 | 1113 | 298 (131) | 76 |
| 4 | 10 | 1220 | 53 | 1482 | 68 (12) | 0 |
| 4 | 11 | 1602 | 7 | 1893 | 11 (7) | 0 |
| 5 | 11 | 5318 | 1115 | 6174 | 1259 (651) | 276 |
| 5 | 12 | 6921 | 268 | 7932 | 331 (67) | 7 |
| 5 | 13 | 8779 | 17 | 9895 | 28 (12) | 0 |
| 6 | 13 | 22688 | 3478 | 25385 | 3986 (2349) | 892 |
| 6 | 14 | 28581 | 793 | 31641 | 860 (223) | 9 |
| 6 | 15 | 35159 | 71 | 38567 | 119 (71) | 10 |
| 7 | 15 | 77539 | 10136 | 84392 | 11130 (7118) | 2436 |
| 7 | 16 | 94825 | 2059* | 102572 | 2260 (627)* | 4* |
| 7 | 17 | 114065 | 34* | 122445 | 46 (34)* | 0* |

- **Comprobado.** $\|K_0 \setminus G\| = \|K_3 \setminus G\| = 0$ en toda la franja con $m \le 7$.
- **Comprobado.** Ninguna clase vacía el residuo. En $n = 2m + 1$ crece cerca de $\times 3$ por $m$.
- $K_3$ achica la parte de $R \setminus X$. No la vacía.
- **Comprobado.** Con blanco $G$ y $k \le 4$ salen 116, 447 y 1333 vectores ($m = 4, 5, 6$; $n = 2m + 1, 2m + 2$).
- Coincide con [REVISION_TEOREMA_F.md](../REVISION_TEOREMA_F.md), E1.

## 4. Paso 3: la obstrucción

### 4.1 La familia $D_m$

Sea $m \ge 5$. Sea $D_m$ el conjunto de $v = (2m + 1, m, 1, 1, H, V)$ con $V \ge 0$.
Sus vectores cumplen $s \ge 0$ y $s + 2V \le m - 4$.

**Proposición D (probado).** Es la Proposición B8 de CONO.md, §3.6.

- (i) $D_m \subseteq R_m(2m + 1) \setminus X$, y $\|D_m\| = j(j + 1)/2 \ge 1$, con $j = \lfloor (m - 3)/2 \rfloor$.
- (ii) Ningún marco lleva una cuadrícula de tamaño cubierto a una cuadrícula de $v \in D_m$.

*Prueba de (i).*

- La carga vale $2H + 2V + 7$. Como $nm \equiv m$, vale $s \equiv m + 1 \pmod 2$.
- Escribí $s = 2u + r$, con $r$ fijo por la paridad. Queda $u + V \le j - 1$.
- Hay $j(j + 1)/2$ pares $(u, V)$ así.
- (a): $H = (nm - s - 2V - 7)/2 > 0$. (b): $C + V \le m/2 \le \binom{m}{2}$.
- (c): $2C + V \le 2 + m/2 \le n\lfloor m/2 \rfloor$.
- (d): $3H_3 + C + H = 4 + H \le nm = \binom{n}{2}$.
- (e): $s \ge 0$.
- (f): dos ítems $(1, V)$ y $m - 2$ ítems $(0, 0)$ dan $h_3^{\max} \ge (m - 2)\lfloor n/3 \rfloor \ge 1$.
- $X$ pide $H_3 > m \cdot o(n)$. Con $n$ impar vale $o(n) \ge 1$. Acá $H_3 = 1$. $\square$

*Prueba de (ii).*

- Con $n = 2m + 1$, un marco cubierto tiene $1 \le h \le m - 2$ y $k \le 2h$.
- Con $h = 0$ pediría $n - k \ge 2m + 1$, o sea $k = 0$.
- Mirá la cuadrícula de $v$. Contá las celdas $w$ por fila.
- Un $2w$ pide otro $2w$ debajo, por VER. $v$ tiene un solo $2w$. Va en la fila de abajo.
- Fila de abajo: celdas $0$, $w$ o $2w$ (R5). La última es $0$ (R4).
- Entonces la fila de abajo lleva a lo sumo $2m - 1$ celdas $w$.
- Otra fila: cada $w$ pide un $0$ a su derecha (R3).
- Para una $w$, la altura nula y (R3′) solo valen en la fila de abajo.
- La última columna no lleva $w$ (R4). Así esa fila lleva a lo sumo $m$ celdas $w$.
- Una fila agregada lleva solo $0$ y $a$ sobre las columnas viejas.
- Sus celdas $w$ están en bloques.
- Una fila de bloque, salvo la de abajo, termina en una celda liviana. Es la columna de corte.
- Un bloque de ancho $k_i$ pone ahí a lo sumo $\lfloor k_i/2 \rfloor$ celdas $w$.
- La suma da a lo sumo $\lfloor k/2 \rfloor$ celdas $w$ por fila agregada.
- Con $\#2w = 1$ y $\#a = 1 + V$ vale carga $= 2\#w + 3 + 2V$. Sumá las $m$ filas:

$$\text{carga} \le 3 + 2V + 2\left[h\lfloor k/2 \rfloor + (m - 1 - h)\,m + 2m - 1\right] = 2m^2 + 2m + 1 + 2V - 2h\,(m - \lfloor k/2 \rfloor).$$

- Con $k \le 2h$ vale $h(m - \lfloor k/2 \rfloor) \ge h(m - h)$.
- Con $1 \le h \le m - 2$ vale $h(m - h) \ge m - 1$.
- Entonces la carga de la cuadrícula es a lo sumo $2m^2 + 3 + 2V$.
- Pero $v$ carga $2m^2 + m - s \ge 2m^2 + 4 + 2V$. Contradicción. $\square$

Nota sobre marcos generalizados:

- Supongamos una $w$ en la última columna de un bloque, en una fila agregada.
- VER pide celdas $w$, $w + a$ o $2w$ debajo, hasta la fila $h$.
- En la fila $h$ esa celda toca la cuadrícula vieja.
- $w$ pide un $0$ a la derecha. $2w$ pide una $w$. $w + a$ pide una celda no nula.
- Ninguna sirve para toda cuadrícula vieja. La prueba vale también ahí.

Controles:

- **Comprobado.** `familia_b8.py` controla (i) y la cota del marco con $5 \le m \le 30$.
- **Comprobado.** $D_5$, $D_6$ y $D_7$ están en el residuo con blanco $G^*$.
- $D_5 = \{(11, 5, 1, 1, 24, 0)\}$ y $D_6 = \{(13, 6, 1, 1, 35, 0)\}$.
- $D_6$ es el $v_6$ de REVISION_TEOREMA_F.md, E1.
- $D_7$ tiene $(15, 7, 1, 1, 49, 0)$, $(15, 7, 1, 1, 48, 0)$ y $(15, 7, 1, 1, 48, 1)$.
- **Comprobado.** $D_m$ tiene cuadrícula con $m \le 7$ (§2.2).
- CONO.md, §3.5, da cuadrícula a $R \setminus X$ en la franja con $m \le 12$.

**Corolario (probado).** Es el Corolario B9 de CONO.md. Sea $m \ge 5$ y $K \supseteq R \setminus X$ con (A). Entonces (B) falla en $D_m$.

- Ningún ancho de bloque lo arregla.
- Ninguna composición de bloques, franjas y filas nulas lo arregla.

### 4.2 Los casos $m = 3, 4$ y el resto del residuo

- $D_3$ y $D_4$ son vacíos. Con $m = 3$ la cota del marco iguala a $nm$.
- **Comprobado.** El residuo con blanco $G^*$ tiene 21 vectores con $m = 3$ y 76 con $m = 4$.
- Ese cómputo incluye todos los marcos. Entonces (B) falla para toda $K$ con $m = 3, 4$.
- Ejemplos con $s = 0$: $(7, 3, 1, 1, 7, 0)$ y $(9, 4, 2, 1, 13, 0)$.
- En $n = 2m + 1$ el residuo con blanco $G^*$ tiene 21, 76, 276, 892 y 2436 vectores.
- Tiene holgura chica y $V$ chico. Holgura máxima: 3, 5, 9, 9 y 13.
- $D_m$ es una parte chica de ese residuo. Su tamaño crece como $m^2/8$.
- Casi todo el resto tiene $H_3 \ge 2$: 266 de 276 con $m = 5$, 2387 de 2436 con $m = 7$.
- En $n = 2m + 2, 2m + 3$ quedan pocos vectores, con $H_3$ grande.
- Ejemplos: $(14, 6, 22, 1, 7, 0)$ y $(15, 6, 28, 1, 1, 0)$.

### 4.3 De dónde sale la obstrucción

- **Probado.** Sale de las reglas: pureza de $w$ (R3), R4, R5 y VER para $2w$.
- También sale de la columna de corte del bloque genérico.
- No sale de $K$: vale para todo blanco de cuadrículas.
- No sale de (e): la prueba no usa ninguna cota del blanco.
- Mecanismo: una fila llena lleva $m$ celdas $w$.
- Una fila agregada lleva a lo sumo $\lfloor k/2 \rfloor \le h$.
- En $n = 2m + 1$ todo marco cubierto agrega filas. Un vector denso no las admite.

## 5. Qué falta

### 5.1 Bajar al cono

- Agregué el movimiento 6: bloque con el mismo $m$ y $4 \le n - k < 2m + 1$.
- Cubierto pasa a ser: $2 \le m' < m$ con $n' \ge 2m' + 1$, o $m' = m$ con $4 \le n' < n$.
- **Probado.** El bloque $[w\ 0]$ de ancho 2 es genérico. Agrega $m + 1$ celdas $w$: $\Delta H = m + 1$.
- Su columna 0 es toda $w$. Su columna 1 tiene ceros y una $w$ abajo: es de corte.
- **Probado.** Para $v \in D_m$, el $v'$ con $H' = H - m - 1$ está en $R_m(2m - 1) \setminus X$.
- Su holgura es $s + 2$. (d) vale porque $(2m - 3)(m - 1) \ge 0$.
- **Comprobado.** Ese $v'$ tiene cuadrícula con $m = 5, 6, 7$.

Residuo de (B) con los movimientos 1 a 6, inicio $R \setminus X$, $k \le 10$:

| $m$ | blanco $G^*$ | blanco $R \setminus X$ | blanco $K(3) \cap G^*$ | $\|K(3) \setminus G^*\|$ en el cono |
|---|---|---|---|---|
| 3 | 0, 0, 0 | 2, 0, 0 | 2, 0, 0 | 2 ($n = 5$) |
| 4 | 0, 0, 0 | 11, 3, 0 | 10, 3, 0 | 1, 5, 5, 1 ($n = 4$ a 7) |
| 5 | 0, 0, 0 | 27, 11, 0 | 22, 11, 0 | 1, 2, 1, 1, 1 ($n = 4$ a 8) |
| 6 | 0, 0, 0 | 47, 14, 3 | 35, 13, 3 | 1, 9, 14, 15, 10, 5, 4 ($n = 4$ a 10) |
| 7 | 0, 0, 0 | 173, 26, 0 | 153, 17, 0 | 2, 0, 2, 5, 1, 1 ($n = 5$ a 10) |

- **Comprobado.** Con blanco $G^*$ en el cono el residuo queda vacío, con $3 \le m \le 7$.
- **Comprobado.** Con blanco $R \setminus X$ quedan 317 vectores en total.
- **Comprobado.** Cada uno llega a un $v'$ con cuadrícula que viola una sola condición.
- Esa condición es (d) en 197 casos y (e) en 60.
- Es (f) en 59 casos y $X$ en 1 (`diag_cono.py`).
- (d) no es regla en el cono (§2.2). La clase del cono no puede pedir (d).
- **Comprobado.** $K(3)$ en el cono tiene vectores sin cuadrícula. Falla (A) ahí.

### 5.2 Lista de lo que falta

1. Definí una clase $K_{\text{cono}}$ para $n \le 2m$, dada por desigualdades, sin (d) y con (A).
2. Probá (B) dentro del cono. CONO.md, §3.2, muestra que ahí los marcos tampoco alcanzan.
3. Probá el paso de la franja con el movimiento 6 para todo $m$.
4. Contá celdas $w$ por fila, como en §4.1. Esa cuenta da la capacidad de cada marco.
5. Revisá el análogo del Lema 3 para la clase nueva ($n \ge 2m + 4$). No lo revisé.

- **Conjetura E2.1.** Es la Conjetura B10 de CONO.md. Sea $m \ge 3$ y $v \in R \setminus X$ en la franja.
- Entonces existe un marco desde una cuadrícula de tamaño menor hacia $v$.
- Tamaño menor: $2 \le m' < m$ con $n' \ge 2m' + 1$, o $m' = m$ con $4 \le n' < n$.
- **Comprobado** con $3 \le m \le 7$ (tabla de §5.1, columna $G^*$).

### 5.3 Otras salidas

- **Conjetura.** Una construcción directa de cuadrículas cubre la parte densa del residuo.
- Pide una descripción del residuo. Crece cerca de $\times 3$ por $m$.
- Otra salida: movimientos que miran la cuadrícula, como el eje de CONO.md, §3.2.
- No los medí en la franja.

## 6. Límites del cómputo

- $m = 7$: DP con topes (§2.1). Es exacta para los vectores consultados.
- $m = 7$, $n = 16, 17$: sin anchos 11 y 12. El ancho 10 usó 1,02 GB.
- Las tablas de $\beta_{\max}$, huecos y facetas cubren solo la franja.
- No probé que (c) sea una regla. Solo la comprobé.
- Ningún proceso pasó 1,2 GB.

## 7. Comandos

Corré desde esta carpeta. Las carpetas `G`, `G2`, `G3`, `G4` y `B` guardan cachés. Si faltan, los programas las rehacen.
Cada programa reescribe su archivo `.json` con los $m$ pedidos. Pedí todos los $m$ de abajo.

```
nice -n 10 python3 gdp2.py 6 13 14 15                 # G exacta (G2/)
nice -n 10 python3 gdp3.py 6 4 5 6 7 8 9 10 11 12 13 14 15 16 17   # G* (G3/)
nice -n 10 python3 gdp6.py 7 21 5 6 7 8 9 10 11 12 13 14 15 16 17  # G* con topes (G4/)
nice -n 10 python3 bloques2.py 7 10                   # contenidos de bloques (B/)
nice -n 10 python3 marcos.py 6 8                      # marcos generalizados
nice -n 10 python3 reglas.py 6 4 15                   # cotas que valen en G
nice -n 10 python3 beta.py 6 13 14 15                 # primer exceso sin cuadrícula
nice -n 10 python3 facetas.py 5 11 12 13              # facetas y huecos
nice -n 10 python3 clase_A.py 3 4 5 6 7               # K_A
nice -n 10 python3 residuo_K.py R 10 3 4 5 6 7        # (A) y (B) para K_0
nice -n 10 python3 residuo_K.py B3 10 3 4 5 6 7       # (A) y (B) para K_3
nice -n 10 python3 cota_G.py G 4 3 4 5 6              # blanco G, k <= 4
nice -n 10 python3 cota_G.py Gs 10 3 4 5 6 7          # cota inferior: blanco G*
nice -n 10 python3 familia_b8.py 30                   # familia D_m
nice -n 10 python3 cono.py 10 3 4 5 6 7               # cono cubierto, blanco G*
nice -n 10 python3 cono2.py 10 3 4 5 6 7              # cono cubierto, blanco R \ X
nice -n 10 python3 diag_cono.py 10 3 4 5 6 7          # condición que viola el mejor v'
nice -n 10 python3 cono3.py 10 3 3 4 5 6 7            # cono cubierto, blanco K(3)
```
