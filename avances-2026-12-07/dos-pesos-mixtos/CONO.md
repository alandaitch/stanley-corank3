# Base del cono con dos pesos mixtos: unidades, filas y eje partido

Fecha: 12 de diciembre de 2026.

Esta nota explora tres líneas para la base del cono con todo $m$.
A: unidades. B: inserción de filas. C: eje partido.
Sigue la notación de [MEZCLA.md](MEZCLA.md) e [INDUCCION.md](INDUCCION.md).
Los programas están en [cono/](cono/). Usan los módulos de [segmentos/](segmentos/).
No prueba la base para todo $m$. Deja un mapa de lo que falta.

Ningún humano revisó este texto.
Revisión independiente: [REVISION_INDUCCION.md](REVISION_INDUCCION.md), §15 (ronda 7). Arreglos aplicados.
La §3.5 tiene otra revisión, de otro agente y otro modelo: [REVISION_TEOREMA_F.md](REVISION_TEOREMA_F.md).
La §3.6 tiene la suya, de otro agente: [REVISION_MARCOS.md](REVISION_MARCOS.md). Arreglos R1 a R7 aplicados.

Marcas:

- **Probado**: la prueba está completa en este informe o en el repositorio.
- **Comprobado**: un cómputo lo controla. El comando está al lado.
- **Conjetura**: no tiene prueba.

## 0. Notación

- La cuadrícula tiene $n$ columnas y $m$ filas. La fila $0$ va arriba.
- Los tipos de celda son $0$, $a$, $w$, $w + a$ y $2w$.
- Una celda pesada es $w$, $w + a$ o $2w$. Una celda liviana es $0$ o $a$.
- Una columna liviana tiene solo celdas livianas.
- El vector es $v = (n, m, H_3, C, H, V)$.
- El signo $\#$ cuenta las celdas de cada tipo.
  Vale $\#(2w) = H_3$, $\#(w + a) = C$, $\#w = H_3 + C + H$ y $\#a = C + V$.
- El contenido de un trozo es $(\Delta H_3, \Delta C, \Delta V, \Delta H)$.
  Vale $(\Delta H_3, \Delta C, \Delta V, \Delta H) = (\#(2w), \#(w + a), \#a - \#(w + a), \#w - \#(2w) - \#(w + a))$.
- El contenido (d) de un trozo es $3\Delta H_3 + \Delta C + \Delta H = 2\#(2w) + \#w$.
- La carga de $v$ es $3H_3 + 4C + 2H + 2V$. La condición (e) pide carga $\le nm$.
- El cono de $m$ es el conjunto de $v \in R_m(n)$ con $4 \le n \le 2m + 3$.
- La clase estándar usa (R1) a (R5), sin (R3′).
- La clase relajada agrega (R3′): una $w$ abajo en $j \le n - 3$ es pura.
- $G(v)$ quiere decir: $v \in R_m(n)$, $m \le 12$, y $v$ no está en la lista EXC (§6).
  Con $n > 2m + 3$, $G(v)$ pide además que el Lema 6 no descarte $v$.
  El Teorema 4 de INDUCCION.md da entonces una cuadrícula relajada única.
- Una columna de corte no pide nada a la columna siguiente.

## 1. Resumen

1. La observación de partida (§2.4) vale en la clase estándar (Lema U4).
   Falla en la clase relajada, por (R3′). **Probado** (§2.1, §2.4).
2. Toda cuadrícula estándar es una sucesión de unidades N, P y T (Teorema U5).
   Los contenidos de N, P y T tienen fórmula cerrada para todo $m$ (Teorema U6).
   **Probado**; U6 además **comprobado** con $m \le 8$ (§2.2, §2.3).
3. La línea A sola no prueba la base.
   La clase estándar no cubre el cono: con $m = 8$ falta el 3,4 % (**comprobado**, §2.6).
   En la clase relajada hay cuadrículas sin corte de ancho no acotado (Lema U7, **probado**).
   Esas cuadrículas tienen $V < 0$.
   En el cono, `bloques.py` no arma $(12, 9, 8, 21, 0, 0)$ con los anchos probados (§2.4).
   Con $m = 2$, el contenido $(3, 0, 0, 0)$ en 4 columnas pide un bloque de ancho 4.
   **Probado** (Proposición U8, §2.5).
4. Fila nula, franja y bloque a la izquierda sirven para toda cuadrícula.
   No piden forma normal (**probado**, §3.1).
   Con $m = 9$, la fila nula alcanza el 57 % del cono.
   Con franjas alcanza el 79 % (**comprobado**, §3.2).
5. Sin eje partido, la familia $F_m$ no se reduce: (d) justa y carga $> n(m - 1)$ (§3.4).
   Hay testigos con $m = 9$ y $m = 20$. **Probado** con el Lema B3.
   La infinitud es **conjetura**.
6. Con eje1 y eje2, todo vector del cono tiene una reducción aritmética en un paso.
   Vale con $m \in \{7, 8, 9\}$. El vector reducido cumple $G$ (**comprobado**, §3.2).
   El eje pide además C2 y (iii). eje1 con una fila 2 no llena los cumple (§4.3).
   Quedan sin control 54, 93 y 74 vectores: piden la fila llena o eje2.
   Con $m = 10$, la aritmética está comprobada hasta $n = 14$.
7. El Lema 5 con dos caras (Lema C2) vale con $n \ge 10$ (**probado**, §4.3).
   Con $n \le 9$ y algún $2w$ abajo, vale con $n \in \{4, 5, 8\}$ (**comprobado**).
   Con $n \in \{6, 7, 9\}$ es **falso**: el caso más duro da contraejemplos.
   Falla también con $S$ y $K$ sacados de filas válidas.
   En eje1 basta una fila 2 no llena (§4.3).
8. Con los movimientos de §4.5, la circularidad es real.
   Sin anidar ejes, la inducción desde $m \le 6$ deja vectores sin clase.
   Son 241 con $m = 7$ y 418 con $m = 8$.
   Con el alto de cada cuadrícula y el Lema C3, cierra en $m \in \{7, 8\}$.
   En $m = 9$ deja 1914 vectores sin clase (**comprobado**, §4.5).
9. Con ejes anidados, la inducción desde $m \le 6$ cierra en $m \in \{7, 8, 9\}$ (**comprobado**, §4.5).
   La profundidad de anidado sube: 1 con $m \in \{7, 8\}$, y 2 con $m = 9$.
   Que siga creciendo es **conjetura**.
10. No reduje la base a finitos $m$.
    Faltan cuatro piezas: C2 en el eje, el eje anidado, la reducción R y EXC.
    Las tres primeras son **conjeturas** (§4.6).
11. La inducción de la Conjetura F, con blanco $R \setminus X$, no cierra con $m \ge 4$ (§3.5).
    Dos familias, $T_1$ y $T_2$, quedan sin cubrir. **Probado** (Proposición B6).
    La causa es la cota (e) del vector reducido. Pero (e) no es una regla de la cuadrícula.
    Con blanco "tiene cuadrícula relajada" queda un residuo menor (**comprobado** con $m \le 6$).
12. Ningún blanco $K \supseteq R \setminus X$ con cuadrícula cierra la franja con marcos (§3.6).
    Con $m \ge 5$, ningún marco alcanza la familia $D_m$. **Probado** (Proposición B8).
    Un bloque hacia el cono sí alcanza la franja (**comprobado** con $m \le 7$). La franja pide el cono.

## 2. Línea A: unidades

### 2.1 Lemas locales

**Lema U1 (probado).** En toda columna, las celdas pesadas forman un sufijo. Las celdas $2w$ también.

*Prueba.* (R2) pide una celda pesada bajo cada $w$ y cada $w + a$.
(R2) pide un $2w$ bajo cada $2w$.
La fila de abajo no recibe pedidos de abajo. $\square$

**Lema U2 (probado).** Una columna liviana tiene $0$ abajo.
Es pura sin mirar a la derecha si cada $a$ tiene un $0$ debajo.
La recíproca también vale.

*Prueba.* (R5) deja abajo solo $0$, $w$ y $2w$. Una celda liviana abajo es $0$.
La pureza de $a$ pide un $0$ debajo. Restar $w$ de $a$ no da un tipo.
La $a$ de altura nula está en $(n - 1, m - 2)$. Debajo tiene el $0$ de abajo. $\square$

**Lema U3 (probado).** Si una columna tiene $2w$ abajo, la siguiente tiene $w$ abajo.
Vale en las dos clases.

*Prueba.* (R1) pide $w$, $w + a$ o $2w$ a la derecha de un $2w$. (R5) deja abajo $0$, $w$ y $2w$.
Un $2w$ en $j = n - 2$ cae fuera del dominio.
La pureza de un $2w$ abajo pide una $w$ a la derecha, salvo en $(n - 3, m - 1)$.
En $(n - 3, m - 1)$, (R1) y el dominio dejan solo $w$. $\square$

**Lema U4 (probado).** En la clase estándar, tras una columna con $w$ abajo viene una columna liviana.

*Prueba.* Sea la $w$ abajo en la columna $j$.
Si $j = n - 2$, la columna siguiente es la última. (R4) la hace liviana.
Si $j \le n - 3$, la $w$ no tiene altura nula. No tiene celda debajo.
Su pureza pide un $0$ a la derecha. Por U1, la columna $j + 1$ es liviana. $\square$

Comprobado: `python3 unidades_teoria.py local 7` (salida en `local_m7.log`).
Recorre todo par de columnas vecinas con $2 \le m \le 7$.
Usa la posición genérica y las últimas posiciones con $n \in \{6, 7\}$. U1 a U4 valen.

### 2.2 Teorema U5: descomposición estándar

Definí tres unidades:

- **N**: una columna liviana.
- **P**: una columna con $w$ abajo y una columna liviana.
- **T**: una columna con $2w$ abajo, una columna con $w$ abajo y una columna liviana.

**Teorema U5 (probado).** Toda cuadrícula estándar es una sucesión de unidades N, P y T.
La fila de abajo fija la sucesión.
Cada unidad elige su relleno sin mirar a las otras.
El contenido de la cuadrícula es la suma de los contenidos de sus unidades.

*Prueba.* Recorré las columnas de izquierda a derecha.
Una columna con $0$ abajo es liviana, por U1. Forma una N.
Una columna con $w$ abajo va seguida de una liviana, por U4. Forman una P.
Una columna con $2w$ abajo va seguida de una con $w$ abajo, por U3.
Esa va seguida de una liviana, por U4. Forman una T.
La última columna es liviana, por (R4). Así cierra la última unidad.
Las reglas miran solo a la derecha y abajo.
Una celda liviana no pide nada a la derecha: (R1) no la nombra, y U2 vale.
Entonces una unidad no pide nada a la siguiente. $\square$

Las alturas cambian cerca del borde derecho.
Comprobado: la unidad que termina en la columna $n - 1$ tiene los contenidos de la genérica.
Comando: `python3 unidades_teoria.py contenidos 8` (salida en `contenidos_m8.log`).
Las celdas de altura nula están en las tres últimas columnas.
Una unidad que termina antes de $n - 1$ no usa esas celdas. Su dominio es el genérico.

### 2.3 Teorema U6: contenidos de las unidades

Sea $\alpha = \Delta V$. El contenido es $(\Delta H_3, \Delta C, \alpha, \Delta H)$.

**Teorema U6 (probado).** Los contenidos son estos, con todo $\alpha$ entre $0$ y la cota $A$.

- **N.** $(0, 0, \alpha, 0)$, con $A = \lfloor m/2 \rfloor$.
- **P.** Sea $h$ el número de celdas pesadas de la primera columna, $1 \le h \le m$.
  Sea $c$ el número de celdas $w + a$, con $0 \le c \le \lfloor h/2 \rfloor$.
  El contenido es $(0, c, \alpha, h - 2c)$.
  Vale $A = m - h$ si $c \le \lfloor (h - 1)/2 \rfloor$. Vale $A = 2\lfloor (m - h)/2 \rfloor$ si $c \ge 1$.
  Si valen las dos, tomá el máximo.
- **T.** Sea $d$ el número de celdas $2w$, con $1 \le d \le m$. Hay dos formas.
  - **T2.** La primera columna tiene solo los $2w$ como pesadas.
    La segunda tiene $h$ celdas pesadas, con $d \le h \le m$. Sea $L = h - d$.
    Las $c$ celdas $w + a$ están en la segunda columna, con $0 \le c \le \lceil L/2 \rceil$.
    El contenido es $(d, c, \alpha, h - d - 2c)$.
    Vale $A = \lfloor (m - d)/2 \rfloor + \lfloor (m - h)/2 \rfloor + \lfloor (m - h + 1)/2 \rfloor$ si $c \le \lfloor L/2 \rfloor$.
    Vale $A = \lfloor (m - d)/2 \rfloor + 2\lfloor (m - h)/2 \rfloor$ si $c \ge 1$.
  - **T1.** La primera columna tiene $h > d$ celdas pesadas. La segunda tiene solo $d$ celdas $w$.
    Sea $L = h - d \ge 1$. Las $c$ celdas $w + a$ están en la primera columna.
    Vale $0 \le c \le \lfloor L/2 \rfloor$. El contenido es $(d, c, \alpha, h - d - 2c)$.
    Vale $A = \lfloor (m - h)/2 \rfloor + \lfloor (m - h + 1)/2 \rfloor + \lfloor (m - d + 1)/2 \rfloor$ si $c \le \lfloor (L - 1)/2 \rfloor$.
    Vale $A = 2\lfloor (m - h)/2 \rfloor + \lfloor (m - d + 1)/2 \rfloor$ si $c \ge 1$.

*Prueba de P.* La primera columna tiene un sufijo de $h$ pesadas, sin $2w$, por U1.
Una $w + a$ pide a la derecha una celda distinta de $0$, por (R1).
En la columna liviana, esa celda es una $a$.
Una $w$ que no está abajo pide un $0$ a la derecha.
Esa $a$ pide un $0$ debajo. Entonces tras cada $w + a$ viene una $w$.
Las $w + a$ caben en las filas $m - h$ a $m - 2$, sin dos seguidas. Así $c \le \lfloor h/2 \rfloor$.
Las $a$ junto a las $w + a$ son $c$. Se cancelan con las $w + a$ en $\alpha$.
Las $a$ libres están en las $m - h$ filas de arriba de cada columna.
En la primera columna, la celda $m - h - 1$ tiene una pesada debajo. Queda en $0$.
Ahí caben $\lfloor (m - h)/2 \rfloor$ celdas $a$.
En la segunda, caben $\lceil (m - h)/2 \rceil$ si la fila $m - h$ tiene $w$.
Caben $\lfloor (m - h)/2 \rfloor$ si tiene $w + a$.
La fila $m - h$ tiene $w$ si las $w + a$ caben en las filas $m - h + 1$ a $m - 2$.
Eso pide $c \le \lfloor (h - 1)/2 \rfloor$.
Quitar una $a$ libre no rompe ninguna regla. Así vale todo $\alpha \le A$. $\square$

*Prueba de T.* Por la pureza de $2w$, la segunda columna tiene $w$ junto a cada $2w$.
Supongamos una pesada en la primera columna, justo sobre los $2w$.
Una $w + a$ ahí pediría una $a$ a la derecha, sobre una $w$. Esa $a$ no es pura.
Entonces es una $w$. Pide un $0$ a la derecha.
La segunda columna tiene entonces solo las $d$ celdas $w$. Es la forma T1.
Si no hay pesada sobre los $2w$, es la forma T2.
En T1, mirá la parte pesada de arriba de la primera columna.
Sigue el argumento de P.
Su celda de abajo es $w$. Por eso $c \le \lfloor L/2 \rfloor$.
La tercera columna tiene $0$ junto a las $w$ de la segunda.
Arriba caben $\lceil (m - d)/2 \rceil$ celdas $a$.
En T2, la segunda columna sigue el argumento de P. Sus $d$ celdas de abajo son $w$.
La primera columna tiene $\lfloor (m - d)/2 \rfloor$ celdas $a$ libres.
Las otras cotas de $A$ cuentan las celdas libres como en P. $\square$

Comprobado: `python3 unidades_teoria.py contenidos 8` compara la fórmula con una programación dinámica exacta.
Coinciden con $1 \le m \le 8$. Con $m = 8$ hay 5 contenidos de N, 86 de P y 468 de T.

### 2.4 La observación y la clase relajada

La observación de partida dice esto.
Una columna pesada sin ternas tiene una $w$ abajo. Esa $w$ pide un $0$ a la derecha.
Entonces la columna siguiente no tiene celdas pesadas.

**En la clase estándar vale (probado).** Es el Lema U4. Su consecuencia es el Teorema U5.
Torre es T. Par es P. Columna nula es N.

**En la clase relajada falla (probado).** (R3′) hace pura una $w$ abajo en $j \le n - 3$.
No mira a la derecha.
Contraejemplo con $m = 2$: las columnas $(0, w)$ y $(0, w)$, en $j \le n - 4$.
La segunda columna es pesada.
Comprobado (`local_m7.log`): contá los pares genéricos con $w$ abajo y columna siguiente pesada.
Con $2 \le m \le 7$ son 18, 105, 477, 1960, 7677 y 29013.

**Lema U7 (probado).** En la clase relajada, el tramo entre dos columnas de corte no tiene ancho acotado.

*Prueba.* Tomá $m = 2$ y $n = 4k$. Llená las columnas con período 4:

| columna | $4t$ | $4t + 1$ | $4t + 2$ | $4t + 3$ |
|---|---|---|---|---|
| fila $0$ | $w + a$ | $2w$ | $w$ | $0$ |
| fila $1$ | $w$ | $2w$ | $w$ | $2w$ |

Cambiá la última columna por $(0, 0)$.
Cada $w + a$ tiene un $2w$ a la derecha y una $w$ debajo. Cumple (R1), (R2) y la pureza.
Cada $2w$ tiene una $w$ a la derecha. El $2w$ de arriba tiene un $2w$ debajo.
Cada $w$ de arriba tiene un $0$ a la derecha.
Cada $w$ de abajo es pura por (R3′) o por altura nula.
El $2w$ en $(n - 3, 1)$ tiene altura nula. La $w$ en $(n - 2, 1)$ también.
Ninguna columna antes de la última es de corte: cada una tiene $w + a$, $2w$ o una $w$ de arriba.
Para $m > 2$, agregá filas nulas arriba. $\square$

Las cuadrículas del patrón tienen $V = -n/4$. No son de vectores de la región.
Con $n = 8$ y $m = 2$ valen $(H_3, C, H, V) = (5, 2, -1, -2)$.
El ejemplo de abajo sí es un vector del cono.

Comprobado: `python3 controla_ejemplos.py` controla el patrón con $n \in \{8, 12, 16\}$ y $m \in \{2, 3\}$.
Usa `mezcla.verifica_grilla`, sin z3.

Comprobado: z3 da una cuadrícula relajada de $(12, 9, 8, 21, 0, 0)$.
Sus filas 7 y 8 siguen este patrón. No tiene columna de corte antes de la última.
`bloques.py` no arma este vector con bloques de ancho 4 y finales de ancho 5.
Tampoco con anchos 5 y 6 (`segmentos/intentos_anchos_m9.log`).
Una cuadrícula sola no explica ese fallo: otra cuadrícula podría tener cortes.
Comando: `python3 ../segmentos/cuadricula_pb.py relajado_q 12,9,8,21,0,0` (sat en menos de 1 s).

### 2.5 Por qué bloques.py usa ancho 4 y finales más anchos

En la clase relajada, una columna de corte es de dos tipos.
Es liviana, o es liviana con una $w$ abajo en $j \le n - 3$.
La última columna de un bloque genérico de bloques.py es de ese tipo.

**Proposición U8 (probado).** Con $m = 2$, el contenido $(3, 0, 0, 0)$ en 4 columnas pide un bloque de ancho 4.

*Prueba.* El bloque $(2w, 2w)$, $(w, w)$, $(0, 2w)$, $(0, w)$ tiene 3 celdas $2w$ en 4 columnas.
La $w$ de arriba tiene un $0$ a la derecha. La $w$ de abajo de la columna 1 es pura por (R3′).
Ahora contá los $2w$ de los bloques más angostos.
Un bloque de ancho 1 es una columna de corte: no tiene $2w$.
Un bloque de ancho 2 tiene a lo sumo 1 celda $2w$.
Dos $2w$ pedirían $(w, w)$ a la derecha, que no es de corte.
Un bloque de ancho 3 tiene a lo sumo 2 celdas $2w$. La columna con $w$ abajo no tiene $2w$, por U1.
Tomá anchos de 1 a 3 que sumen 4. Juntan a lo sumo 2 celdas $2w$. $\square$

Comprobado: `python3 controla_ejemplos.py` controla el bloque y el final de ancho 5 de abajo.

Este bloque tiene contenido (d) igual a 9 en 4 columnas.
Un vector con (d) justa necesita bloques densos así.
Los finales suman a un bloque interior las columnas con celdas de altura nula.
Ejemplo de final de ancho 5: $(2w, 2w)$, $(w, w)$, $(0, 2w)$, $(0, w)$, $(0, 0)$.
Usa el $2w$ de altura nula en $n - 3$.
Usa también la $w$ de altura nula en $n - 2$.
Por el Lema U7, ningún ancho fijo alcanza para toda cuadrícula relajada.
Los anchos 4 y 5 o 6 son un corte del cómputo, no un teorema.

### 2.6 Cobertura de la clase estándar

El Teorema U5 vuelve exacta una mochila de unidades.
Comprobado: `python3 unidades_teoria.py estandar m` (salidas `estandar_m2.log` a `estandar_m8.log`).

| $m$ | vectores del cono | con cuadrícula estándar | sin ella |
|---|---|---|---|
| 2 | 15 | 13 | 2 |
| 3 | 476 | 403 | 73 |
| 4 | 4984 | 4484 | 500 |
| 5 | 31048 | 28578 | 2470 |
| 6 | 139225 | 131548 | 7677 |
| 7 | 499527 | 476363 | 23164 |
| 8 | 1520886 | 1469158 | 51728 |

Los vectores sin cuadrícula estándar aparecen en casi todo $n$.
Ejemplo: $(15, 8, 1, 1, 54, 0)$, con muchas $w$ y un solo $2w$.
Conclusión: la base necesita la clase relajada.
Allí hay cuadrículas sin descomposición en unidades (Lema U7).

### 2.7 Nota: (e) no es una regla de la cuadrícula

**Observación (probado).** La unidad T1 con $m = 2$ es válida con estas filas.
Arriba va $(w, 0, a)$ y abajo va $(2w, w, 0)$.
Su contenido es $(1, 0, 1, 1)$. Su carga es 7. Ocupa 6 celdas.
El $0$ de abajo de la tercera columna sirve a dos celdas.
Son la $w$ de su izquierda y la $a$ de arriba.
Entonces la condición (e) no sale de las reglas. Sale de la configuración.
En una inducción, el vector reducido debe cumplir (e) aparte.
Con una columna nula al final, la carga es $7 \le 8$: no viola (e).
Comprobado: dos unidades T1 seguidas dan una cuadrícula válida con $n = 6$.
Su carga es $14 > 12$. Comando: `python3 controla_ejemplos.py`.

## 3. Línea B: inserción de filas

### 3.1 Movimientos universales

Un movimiento es universal si sirve para toda cuadrícula del vector reducido.

**Lema B1 (probado).** Sea $v'$ con cuadrícula relajada única. Cada movimiento da una para $v$.

- (a) **Fila nula.** $v' = (n, m - 1, H_3, C, H, V)$.
- (b) **Franja de $h$ filas.** $v' = (n, m - h, H_3, C, H, V - t)$, con $t \le n\lfloor h/2 \rfloor$.
- (c) **Bloque genérico** de ancho $k \le 4$ a la izquierda.
  $v'$ resta a $v$ el contenido del bloque, y $n$ baja a $n - k \ge 4$.

*Prueba.* (a) Poné una fila de ceros arriba.
La fila $i$ pasa a $i + 1$ y $m$ pasa a $m + 1$. Las alturas no cambian. Un $0$ no pide nada.
(b) Poné arriba $\lfloor h/2 \rfloor$ pares de filas: una fila con $a$ y debajo una fila de ceros.
Si $h$ es impar, agregá una fila de ceros. Cada $a$ tiene un $0$ debajo.
Una $a$ no pide nada a la derecha.
(c) Es el argumento de bloques.py. La última columna del bloque es de corte.
Las columnas viejas corren $k$ lugares y $n$ crece en $k$. Sus alturas no cambian.
Las reglas no miran a la izquierda. $\square$

**Forma normal.** La hipótesis inductiva da una cuadrícula arbitraria.
Los tres movimientos de B1 no miran la cuadrícula de $v'$. No piden forma normal.
Insertar una fila dentro de cada unidad sí pide la descomposición en unidades.
Esa descomposición existe solo en la clase estándar (U5). En la clase relajada falla (U7).
La clase estándar no cubre el cono (§2.6). Entonces descarté la inserción dentro de unidades.

### 3.2 Qué alcanza la inserción de filas

Comprobado: `python3 eje_filas.py m`, con $3 \le m \le 9$ (salidas `eje_filas_m3.log` a `eje_filas_m9.log`).
Cada columna cuenta los vectores del cono que siguen sin reducir.
Los movimientos se suman de izquierda a derecha.
El vector reducido debe cumplir $G$.
Las columnas "+ eje1" y "+ eje2" controlan solo la aritmética.
El eje pide además C2 y (iii) (§4.3).

| $m$ | cono | fila nula | + franja | + bloque | + eje1 | + eje2 |
|---|---|---|---|---|---|---|
| 3 | 476 | 433 | 433 | 23 | 14 | 14 |
| 4 | 4984 | 3951 | 3684 | 132 | 35 | 17 |
| 5 | 31048 | 21435 | 17667 | 447 | 36 | 7 |
| 6 | 139225 | 84113 | 60504 | 1347 | 59 | 2 |
| 7 | 499527 | 267273 | 167243 | 3792 | 53 | 0 |
| 8 | 1520886 | 727720 | 399956 | 8938 | 92 | 0 |
| 9 | 4082117 | 1763625 | 859721 | 19666 | 70 | 0 |

Respuesta a la línea B, con $m = 9$:
la fila nula alcanza el 57 % del cono. Con franjas, el 79 %.
Las filas solas no alcanzan. Los bloques a la izquierda dejan 19666 vectores.
La columna "+ bloque" repite las cuentas de intentos.py, modo filas: 23, 132, 447, 1348 y 3792.
Hay una diferencia de un vector con $m = 6$. No la rastreé.

Con $m = 10$ corrí $n \le 14$: todo vector se reduce con eje2. Corté el cómputo por tiempo.

### 3.3 Los vectores sin reducción con $m \le 6$

Con $3 \le m \le 6$ quedan 14, 17, 7 y 2 vectores sin reducción.
Con $m = 5$ son estos:

- $(4, 5, 1, 1, 0, 6)$, $(6, 5, 1, 6, 0, 0)$, $(6, 5, 1, 6, 1, 0)$ y $(6, 5, 2, 6, 0, 0)$;
- $(7, 5, 1, 7, 0, 0)$, $(7, 5, 1, 7, 1, 0)$ y $(7, 5, 1, 7, 2, 0)$.

Con $m = 6$ son $(7, 6, 2, 8, 0, 2)$ y $(8, 6, 4, 9, 0, 0)$.
Probé eje3 y toda suma $v = v_1 + v_2$ con $G(v_1)$ y $G(v_2)$. Ninguno se alcanza.
Comprobado con estos dos comandos:

```
python3 eje_resto.py resto 5 4,5,1,1,0,6 6,5,1,6,0,0 6,5,1,6,1,0 6,5,2,6,0,0 7,5,1,7,0,0 7,5,1,7,1,0 7,5,1,7,2,0
python3 eje_resto.py resto 6 7,6,2,8,0,2 8,6,4,9,0,0
```

Todos tienen cuadrícula por el Teorema 4. Son parte de la base, no del paso.

### 3.4 Una familia sin reducción universal

Sea $F_m$ el conjunto de $v \in R_m(n)$ con cuatro condiciones:
(d) justa, $V = 0$, carga $> n(m - 1)$ y $n \ge m + 3$.

**Proposición B2 (probado, con la cota (*)).** Ningún movimiento de B1 lleva un $v \in F_m$ a la región.

(*) Un bloque genérico de ancho $k \le 4$ tiene contenido (d) menor que $\binom{n}{2} - \binom{n - k}{2}$.

*Prueba.* La fila nula y la franja con $V = 0$ no cambian $H_3$, $C$, $H$ ni $V$. Bajan $m$.
La carga queda por encima de $n(m - 1)$. El vector reducido viola (e).
Un bloque baja la parte (d) en su contenido (d). Por (*), el resto supera $\binom{n - k}{2}$.
El vector reducido viola (d). $\square$

Comprobado: `python3 familia_d.py`.

- $(13, 9, 23, 9, 0, 0) \in F_9$. Su (d) vale $78 = \binom{13}{2}$. Su carga vale $105 > 104$.
- $(30, 20, 128, 51, 0, 0) \in F_{20}$. Su (d) vale $435 = \binom{30}{2}$. Su carga vale $588 > 570$.
- Con $m = 9$, tomá un bloque de ancho 1, 2, 3 o 4.
  Su contenido (d) máximo es 1, 11, 28 y 30, en ese orden.
  (*) pide menos de 12, 23, 33 y 42. Vale.
- Con $m = 20$ y $n = 30$, el Lema B3 da 1, 22, 61 y 63.
  (*) pide menos de 29, 57, 84 y 110. Vale.

**Lema B3 (probado).** Sea un bloque genérico relajado de ancho $k \le 4$.
Su contenido (d) tiene una cota por ancho.
Con $k = 1$, 2, 3 y 4 es 1, $m + 2$, $3m + 1$ y $3m + 3$.
Con $n \ge m + 3$ y $m \ge 2$, eso da (*).

*Prueba.* El contenido (d) es $2\#(2w) + \#w$. Contá por filas.
El bloque está en posición genérica: no tiene celdas de altura nula.
Su última columna es de corte: liviana, o liviana con una $w$ abajo.
Una fila que no es la de abajo termina en una celda liviana.
Ahí una $w$ pide un $0$ a la derecha. Un $2w$ pide una $w$ a la derecha.
Así cada $2w$ va en un trozo $2w, w, 0$, que vale 3.
Cada otra $w$ va en un trozo $w, 0$, que vale 1.
Esa fila vale a lo sumo 0, 1, 3 y 3 con $k = 1$ a 4.
La fila de abajo lleva $0$, $w$ y $2w$, por (R5).
Cada $2w$ pide una $w$ a la derecha. La última celda es $0$ o $w$.
Así $\#(2w) \le \lfloor k/2 \rfloor$ y $\#(2w) + \#w \le k$.
Esa fila vale a lo sumo $k + \lfloor k/2 \rfloor$: 1, 3, 4 y 6.
Sumá $m - 1$ filas de arriba y la fila de abajo.
El lado derecho de (*) es $kn - k(k + 1)/2$. Crece con $n$.
Con $n = m + 3$ vale $m + 2$, $2m + 3$, $3m + 3$ y $4m + 2$.
Cada cota queda debajo, pues $m \ge 2$. $\square$

Las cotas son justas con $2 \le m \le 8$ (REVISION_INDUCCION.md, §15).
Con $m = 9$, `familia_d.py` da 1, 11, 28 y 30: es la misma fórmula.
Con B3, la Proposición B2 vale en todo $F_m$ con $m \ge 2$.

**Conjetura B4.** $F_m$ no es vacío para infinitos $m$.
Con B4, los movimientos universales no cierran la inducción para infinitos $m$.

El eje partido sí reduce $(13, 9, 23, 9, 0, 0)$.
eje1 con un $2w$ y una $w$ da $(13, 8, 22, 9, 0, 0)$. Vale $G$ (comprobado, `familia_d.py`).

### 3.5 La franja: la inducción sobre la región no cierra

El Lema 3 de INDUCCION baja todo $n \ge 2m + 4$ a la franja $2m + 1 \le n \le 2m + 3$.
Sea la **Conjetura F**: con $m \ge 2$ y $n \ge 2m + 1$, todo $v \in R_m(n) \setminus X$ tiene cuadrícula relajada.
Con $m \le 12$ vale. Lo dan la base del Teorema 4, con $n \le 2m + 3$, y su Lema 3.
Una consulta externa la llamó Teorema F. De ahí los nombres `teorema_f.py` y REVISION_TEOREMA_F.md.
La consulta propuso probarla por inducción en $m$, con los movimientos de B1.
Esta sección muestra un límite de esa inducción. No dice nada de la conjetura.

Sea $v$ en la franja de $m$. Un vector $v'$ está **cubierto** si cumple una de dos:

- $v' \in R_{m'}(n') \setminus X$, con $2 \le m' < m$ y $n' \ge 2m' + 1$;
- $v' \in R_m(n') \setminus X$, con $2m + 1 \le n' < n$.

Es la hipótesis de la inducción: el **blanco** es $R \setminus X$.
Se aplica un movimiento por vez. Hay cinco:

1. fila nula: $v' = (n, m - 1, H_3, C, H, V)$;
2. franja de $h$ filas, con $2 \le h \le m - 2$: $v' = (n, m - h, H_3, C, H, V - t)$, con $t \le \min(V, n\lfloor h/2 \rfloor)$;
3. bloque genérico de ancho $k \le 4$ y alto $m$: $v' = v - \delta$, con $n' = n - k$;
4. fila nula y bloque: $v' = v - \delta$, con $m' = m - 1$ y $n' = n - k$;
5. franja de $h$ filas y bloque: $v' = v - \delta - (0, 0, 0, t)$, con $m' = m - h$, $n' = n - k$, $2 \le h \le m - 2$ y $t \le (n - k)\lfloor h/2 \rfloor$.

En los movimientos 3 a 5, el bloque va a la izquierda, con alto $m$. Todo $v'$ cumple $V' \ge 0$.

Aquí $\delta = (\#(2w), \#(w + a), \#w - \#(2w) - \#(w + a), \#a - \#(w + a))$ es el contenido del bloque.
Viene de `bloques.Familia(GEN, m, 0, k, False).conteos`.
Sea $s = nm - (3H_3 + 4C + 2H + 2V)$ la **holgura de carga**. La cota (e) pide $s \ge 0$.
En celdas, la carga es $\#(2w) + 2\#w + 2\#a$.
Una $a$ y una $w$ valen 2. Un $2w$ vale 1. Las celdas $w + a$ y $0$ valen 0.

Un bloque genérico cumple cinco propiedades, (P1) a (P5).
Salen de `HOR` y `VER` de mezcla.py, de `pura_celda` de bloques.py y de `induccion.dominio`.
Valen para todo $w \ge a$.

- (P1) La fila de abajo tiene celdas $0$, $w$ o $2w$.
- (P2) La última columna tiene $0$, $a$ o $w$. Su $w$ va solo en la fila de abajo.
- (P3) Pureza. Una $a$ lleva $0$ abajo. Una $w$ fuera de la fila de abajo lleva $0$ a la derecha.
  Una $w + a$ lleva $w$ abajo o $a$ a la derecha. Un $2w$ lleva $w$ a la derecha.
- (P4) La celda de abajo tiene al menos tantas $w$ como la de arriba.
- (P5) A la derecha de $w + a$ hay $a$, $w$, $w + a$ o $2w$.

**Lema B5 (probado).** Sea un bloque genérico de ancho $k \le 4$ y alto $m \ge 2$.
Sea $L$ su carga y $L' = \#(2w) + 2\#w + 2\#(w + a)$.

- (i) Con $k = 1$, vale $L \le m + 1$.
- (ii) Con $k = 2$, vale $L \le 2m + 2$.
- (iii) Vale $L' \le (m - 2) r_k + 4k - 2$, con $r_k = 0$, 2, 3 y 4 para $k = 1$ a 4.

*Prueba.* (i) La única columna es la última. Tiene $0$, $a$ y quizá una $w$ abajo (P2).
Cada $a$ lleva un $0$ abajo (P3).
Con una $w$ abajo hay a lo sumo $\lfloor (m - 1)/2 \rfloor$ celdas $a$. Sin ella, a lo sumo $\lfloor m/2 \rfloor$.
Así la carga es a lo sumo $m + 1$.

(ii) Mirá una fila $(c_1, c_2)$ que no es la de abajo. Vale $c_2 \in \{0, a\}$ (P2).
Un $2w$ pide una $w$ a la derecha: no cabe. Una $w$ pide un $0$ a la derecha.
Así la fila carga a lo sumo 2, salvo $(a, a)$, que carga 4.
La fila $(a, a)$ pide $(0, 0)$ en la fila siguiente (P3). Esa fila siguiente carga 0.
Emparejá cada fila $(a, a)$ con su fila siguiente. Cada par carga 4 en dos filas.
La fila de abajo, sola, carga a lo sumo 4.
Con la fila de abajo en un par, la carga es a lo sumo $2m$.
Si no, es a lo sumo $2(m - 1) + 4 = 2m + 2$.

(iii) Mirá una fila $i \le m - 3$. Una celda con $w$ tiene a su derecha:

- si es $w$, un $0$ (P3);
- si es $2w$, una $w$, y esa $w$ tiene un $0$ a su derecha (P3);
- si es $w + a$, una $a$.

Veamos el último caso. Si $w + a$ tiene una $a$ a la derecha, listo.
Si no, tiene una $w$ abajo, en la fila $i + 1 \le m - 2$. Esa $w$ tiene un $0$ a la derecha.
La celda a la derecha de $w + a$ está sobre ese $0$. Por (P4) no tiene $w$. Por (P5) es $a$.
Por (P2), un $2w$ de esa fila está en una columna $\le k - 3$. Una $w + a$ no está en la última.
Así la fila se parte en tramos $[w, 0]$, $[w + a, a]$, $[2w, w, 0]$, $[0]$ y $[a]$.
Suman 2, 2, 3, 0 y 0. La última celda es $0$ o $a$ (P2).
Así la fila suma a lo sumo $r_k$.
Las filas $m - 2$ y $m - 1$ suman a lo sumo 2 por celda.
En la última columna suman 0 y 2. El total es $(m - 2) r_k + 4(k - 1) + 2$. $\square$

Comprobado (`carga_bloques.py`, $m \le 10$): los máximos exactos de $L$ con $k \le 2$ son $m + (m \bmod 2)$ y $2m + 2$.
Los de $L'$ son 2, $2m + 2$, $3m + 2$ y $4m + 6$, con $m \ge 4$.

**Proposición B6 (probado).** Sea $m \ge 3$. Sean:

- $T_1(m)$: los $v$ de la franja con $n = 2m + 1$, $s \le 2m - 4$ y $2V + s \le 4m - 13$;
- $T_2(m)$: los $v$ de la franja con $n = 2m + 2$ y $2V + s \le m - 3$.

Ningún movimiento lleva un vector de $T_1(m) \cup T_2(m)$ a un vector cubierto.

*Prueba.* Un vector cubierto cumple la cota (e). Su carga es a lo sumo $n'm'$.
La carga de $v$ es $nm - s$. Cada movimiento debe quitar al menos $nm - s - n'm'$.

- La fila nula no quita carga. Pide $s \ge n$.
- La franja quita $2t$, con $t \le V$. Con $h \ge 2$ pide $2V + s \ge 2n$.
- Un bloque quita a lo sumo $L$. Quita también a lo sumo $L' + 2V$, pues $V' \ge 0$.
- El bloque solo pide quitar $km - s$. Con la fila nula pide $(n - k) + km - s$.
- La franja y el bloque piden $h(n - k) + km - s$. Quitan a lo sumo $L' + 2V$.

Caso $n = 2m + 1$.

- La fila nula pide $s \ge 2m + 1$. La franja pide $2V + s \ge 4m + 2$.
- El bloque solo no cabe: pide $n - k \ge 2m + 1$.
- La fila nula y el bloque piden $k \le 2$. Por (i) y (ii), piden $s \ge 2m - 1$ o $s \ge 2m - 3$.
- La franja y el bloque, con $h = 2$, piden $2V + s \ge 5m - 2$, $4m - 4$, $4m - 8$ o $4m - 12$.
  Usa (iii) con $k = 1$ a 4. Con $h > 2$, el umbral crece.
- Con $s \le 2m - 4$ y $2V + s \le 4m - 13$, ninguno alcanza.

Caso $n = 2m + 2$.

- La fila nula pide $s \ge 2m + 2$. La franja pide $2V + s \ge 4m + 4$.
- El bloque solo cabe con $k = 1$. Pide $2 + 2V \ge m - s$: o sea, $2V + s \ge m - 2$.
- La fila nula y el bloque piden $k \le 3$. Piden $2V + s \ge 3m - 1$, $2m - 2$ o $2m - 5$.
- La franja y el bloque piden $2V + s \ge 4m - 10$ o más.
- Con $m \ge 3$, todo umbral es al menos $m - 2$. Con $2V + s \le m - 3$, ninguno alcanza.

Con $m = 3$ no hay franja: pide $h \le m - 2 = 1$. La conclusión no cambia. $\square$

**Corolario B7 (probado).** Las dos familias tienen vectores.

- Sea $m \ge 4$. Sea $s = 1$ con $m$ par y $s = 2$ con $m$ impar.
  Sea $H = ((2m + 1)m - 7 - s)/2$. Entonces $v_m = (2m + 1, m, 1, 1, H, 0)$ está en $T_1(m)$.
- Sea $m \ge 3$. Entonces $u_m = (2m + 2, m, 2, 1, m(m + 1) - 5, 0)$ está en $T_2(m)$.

*Prueba.* $H$ es entero por la paridad de $s$. La carga de $v_m$ es $nm - s$: cumple (e).
Cumple (a): $H_3 = C = 1$, $H \ge 0$ y $V = 0$.
Cumple (b) y (c): $C + V = 1$ y $2C + V = 2$.
Cumple (d): $4 + H \le m(2m + 1)/2 + 4 \le m(2m + 1) = \binom{2m + 1}{2}$.
Cumple (f): $c = (1, 1, 0, \dots, 0)$ y $v_t = 0$ dan $h_3^{\max} \ge m$.
Está fuera de $X$: su carga es menor que $nm$.
Vale $s \le 2 \le 2m - 4$ y $2V + s \le 2 \le 4m - 13$.
La carga de $u_m$ es $2m^2 + 2m = nm$. Así $s = 0$ y $2V + s = 0 \le m - 3$.
Cumple (a), (b), (c) y (f) igual que $v_m$.
Cumple (d): $m^2 + m + 2 \le (m + 1)(2m + 1) = \binom{2m + 2}{2}$.
Está fuera de $X$: $X$ pide $H_3 > m \cdot o(n)$, y $o(2m + 2) \ge 2$. $\square$

Comprobado: `induccion.en_region` acepta $v_m$ con $4 \le m \le 20$.
La revisión acepta $v_m$ con $4 \le m \le 30$ y $u_m$ con $3 \le m \le 30$.

**El residuo (comprobado, `teorema_f.py`, $3 \le m \le 10$).**
"Residuo" son los vectores de la franja que ningún movimiento cubre.
"Tras eje1" agrega eje1 con una fila 2 no llena (§4.3). Solo mira la aritmética.

| $m$ | franja | residuo | en $T_1 \cup T_2$ | tras eje1 |
|---|---|---|---|---|
| 3 | 395 | 58 | 6 | 43 |
| 4 | 3.711 | 289 | 161 | 119 |
| 5 | 21.018 | 1.522 | 1.084 | 488 |
| 6 | 86.428 | 5.072 | 4.229 | 1.114 |
| 7 | 286.429 | 14.396 | 12.870 | 2.618 |
| 8 | 809.292 | 35.137 | 32.412 | 5.030 |
| 9 | 2.026.878 | 76.590 | 72.488 | 9.304 |
| 10 | 4.612.015 | 152.167 | 146.659 | 15.199 |

- La holgura $s$ y $V$ ordenan el residuo. $H_3$, $C$ y $H$ no lo ordenan.
- Con $4 \le m \le 10$, $T_1$ y $T_2$ son las celdas $(s, V)$ llenas del residuo.
- El resto es un borde chico y sin fórmula: el 3,6 % con $m = 10$.
- Tras eje1 quedan 15199 vectores con $m = 10$. En 15160 vale $C + V > \binom{m - 1}{2}$.
  Ahí la cota (b) de $m - 1$ frena a eje1.

**Qué prueba y qué no.**

- La Proposición B6 usa solo la cota (e) de $v'$. Pero (e) no es una regla de la cuadrícula (§2.7).
- El Lema B1 pide solo que $v'$ tenga cuadrícula relajada. Hay $v'$ así fuera de la región.
- Ejemplo: el movimiento 4, con un bloque de ancho 2, lleva $v_4 = (9, 4, 1, 1, 14, 0)$ a $(7, 3, 1, 1, 9, 0)$.
  Ese vector carga $25 > 21$. Tiene cuadrícula relajada, y `induccion.controla` la aprueba.
- Entonces falla solo una inducción precisa: la del blanco $R \setminus X$.
- La revisión cambió el blanco por "tiene cuadrícula relajada", con $4 \le m \le 6$.
  Así los movimientos cubren del 37 al 65 % de $T_1$. De $T_2$ cubren del 96 al 98 %.
- Queda un residuo menor: 116, 447 y 1333 vectores. También crece. Contiene a $v_6$.
  No se conoce su obstrucción. Debería salir de las reglas, no de (e).
- El ancho $\le 4$ es una elección. Dos bloques seguidos forman un bloque genérico más ancho.
  Sin tope, la misma cuenta deja $T_1$ en $2V + s \le m - 1$. $T_2$, $v_m$ y $u_m$ no cambian.
  Esa cuenta pide $L' \le km + 2k - 2$ para todo $k$. Está comprobada con $k = 5$ y 6, sin prueba.

**Qué falta.** La Conjetura F sigue abierta. Hay tres caminos:

1. Una inducción con blanco en una clase de cuadrículas más grande que $R \setminus X$.
   Pide describir qué vectores tienen cuadrícula fuera de la región. Es la idea de las clases (§4.5).
   La §3.6 descarta este camino si usa solo marcos.
2. eje1 para todo $m$, más un paso para $C + V > \binom{m - 1}{2}$.
3. Una construcción directa de los vectores que quedan.

### 3.6 Ningún marco cubre la franja

La §3.5 deja una salida: cambiar el blanco $R \setminus X$ por una clase más grande.
Esta sección la descarta. Los cómputos y sus tablas están en [marcos/MARCOS.md](marcos/MARCOS.md).

**Marcos.** Un marco compone movimientos del Lema B1: filas nulas, franjas y bloques genéricos.
Agrega $h$ filas arriba y $k$ columnas a la izquierda. No mira la cuadrícula de $v'$.
El tamaño $(n', m')$ está cubierto si $2 \le m' < m$ y $n' \ge 2m' + 1$.
También lo está si $m' = m$ y $2m + 1 \le n' < n$.
Sea $K$ una clase de vectores con $R \setminus X \subseteq K$.
La inducción de la §3.5 con blanco $K$ pide dos cosas:

- (A) todo $v \in K_m(n)$ con $n \ge 2m + 1$ tiene cuadrícula relajada;
- (B) todo $v \in K$ de la franja tiene un marco desde un $v' \in K$ de tamaño cubierto.

Sea $G_m(n)$ el conjunto de los vectores con cuadrícula relajada.
Sea $G^*_m(n)$ el mismo conjunto, con $H$ y $V$ también negativos.
Sea $s = nm - \text{carga}$ la holgura.

**Proposición B8 (probado).** Sea $m \ge 5$.
Sea $D_m$ el conjunto de los $v = (2m + 1, m, 1, 1, H, V)$ con $V \ge 0$.
Sus vectores cumplen $s \ge 0$ y $s + 2V \le m - 4$.

- (i) Vale $D_m \subseteq R_m(2m + 1) \setminus X$ y $|D_m| = j(j + 1)/2 \ge 1$, con $j = \lfloor (m - 3)/2 \rfloor$.
- (ii) Ningún marco lleva una cuadrícula de tamaño cubierto a una cuadrícula de un $v \in D_m$.

*Prueba de (i).* Sea $n = 2m + 1$.

- La carga vale $2H + 2V + 7$, y $nm \equiv m \pmod 2$. Así $s \equiv m + 1 \pmod 2$.
- Escribí $s = 2u + r$, con $r \in \{0, 1\}$ fijo por la paridad. Queda $u + V \le j - 1$.
- Hay $j(j + 1)/2$ pares $(u, V)$ así.
- (a): $H = (nm - s - 2V - 7)/2 > 0$, pues $s + 2V \le m - 4$.
- (b): $C + V \le 1 + (m - 4)/2 \le \binom{m}{2}$.
- (c): $2C + V \le 2 + (m - 4)/2 \le n\lfloor m/2 \rfloor$.
- (d): $3H_3 + C + H = 4 + H \le (nm + 1)/2 \le nm = \binom{n}{2}$.
- (e): vale $s \ge 0$.
- (f): tomá $c_1 = c_2 = 1$, $v_1 = v_2 = V$, y $c_t = v_t = 0$ en los demás $t$.
  Vale $1 + V \le m - 1$. Así $h_3^{\max} \ge (m - 2)\lfloor n/3 \rfloor \ge 1$.
- $X$ pide $H_3 > m \cdot o(n)$. Con $n$ impar vale $o(n) \ge 1$, y acá $H_3 = 1$. $\square$

*Prueba de (ii).* Sea un marco desde el tamaño cubierto $(n - k, m - h)$.

- Con $n = 2m + 1$ no hay tamaño cubierto con $m' = m$. Así $1 \le h \le m - 2$.
- Vale $n - k \ge 2(m - h) + 1$. Así $k \le 2h$.
- Contá las celdas $w$ de la cuadrícula final, fila por fila.
- Debajo de un $2w$ va otro $2w$, por (R2). Hay un solo $2w$: va en la fila de abajo.
- La fila de abajo lleva $0$, $w$ o $2w$ (R5). Su última celda es $0$ (R4).
  Así lleva a lo sumo $2m - 1$ celdas $w$.
- Fuera de la fila de abajo, una $w$ pide un $0$ a su derecha (R3).
  La altura nula y (R3′) valen para una $w$ solo en la fila de abajo.
- La última columna no lleva $w$ (R4). Así una fila lleva a lo sumo $m$ celdas $w$.
- Una fila agregada lleva solo $0$ y $a$ sobre las columnas que ya existían.
  Sus celdas $w$ caen en bloques agregados después.
- La última columna de un bloque es de corte: no pide nada a su derecha.
  Fuera de la fila de abajo, no lleva $w$.
- Un bloque de ancho $k_i$ pone a lo sumo $\lfloor k_i/2 \rfloor$ celdas $w$ por fila agregada.
  La suma da a lo sumo $\lfloor k/2 \rfloor$ por fila agregada.
- Vale $\#2w = 1$ y $\#a = 1 + V$. Así la carga vale $2\#w + 3 + 2V$. Sumá las $m$ filas:

$$\text{carga} \le 3 + 2V + 2\left[h\lfloor k/2 \rfloor + (m - 1 - h)m + 2m - 1\right] = 2m^2 + 2m + 1 + 2V - 2h\,(m - \lfloor k/2 \rfloor).$$

- Con $k \le 2h$ vale $h(m - \lfloor k/2 \rfloor) \ge h(m - h) \ge m - 1$, pues $1 \le h \le m - 1$.
- Así la cuadrícula carga a lo sumo $2m^2 + 3 + 2V$.
- Pero $v$ carga $nm - s = 2m^2 + m - s \ge 2m^2 + 4 + 2V$. Es una contradicción. $\square$

La prueba vale también con $m' = 1$, es decir con $h = m - 1$.

La prueba usa solo dos hechos del marco.
Las filas agregadas llevan $0$ y $a$ sobre las columnas que ya existían.
Cada bloque termina en una columna de corte.
Vale igual si el marco agrega filas y bloques en cualquier orden.

**Corolario B9 (probado).** Sea $m \ge 5$ y sea $K \supseteq R \setminus X$ con (A). Entonces (B) falla en $D_m$.

*Prueba.* Sea $v \in D_m$ y un marco desde un $v' \in K$ de tamaño cubierto.
Por (A), $v'$ tiene cuadrícula. El marco da una cuadrícula de $v$.
Eso contradice la Proposición B8. $\square$

- Ningún ancho de bloque lo arregla. Ningún blanco lo arregla. La prueba no usa (e).
- La causa son las reglas (R2) a (R5) y la columna de corte.
  Una fila de la franja lleva hasta $m$ celdas $w$. Una fila agregada lleva a lo sumo $h$.
- **Comprobado.** Con $m = 3$ y $m = 4$, (B) falla igual.
  En $n = 2m + 1$ hay 21 y 76 vectores de $R \setminus X$ sin marco.
  Ningún vector de $G^*$ de tamaño cubierto llega a ellos.
  Por ejemplo, $(7, 3, 1, 1, 7, 0)$ y $(9, 4, 2, 1, 13, 0)$.

**Otras medidas (comprobado, con $3 \le m \le 7$).** Valen en la franja.

- La carga máxima en $G$ es $nm + n - 1$ con $m$ par.
  Con $m$ impar es $nm + n - 2$.
  Con $m = 7$ la programación dinámica lleva topes: mide el máximo dentro de (b).
- Sea $K(3)$: las cotas de $R$, con carga $\le nm + 3$ en lugar de (e), sin $X$.
  Toda la franja de $K(3)$ tiene cuadrícula. Con $\beta = 4$ en lugar de 3, falla.
- (c) vale en toda cuadrícula medida. (d) no: $(15, 7, 34, 1, 3, 0)$ tiene cuadrícula.
- Con $m = 4, 5, 6$, la cápsula convexa de $G$ tiene puntos enteros fuera de $G$.
  Así, con esos $m$, ningún sistema de desigualdades lineales describe $G$.

**Bajar al cono.** Sea el movimiento 6: un bloque genérico con el mismo $m$ y $4 \le n - k < 2m + 1$.

- **Probado.** El bloque $[w\ 0]$ de ancho 2 es genérico. Su columna 0 es toda $w$.
  Su columna 1 lleva ceros y una $w$ abajo. Agrega $m + 1$ celdas $w$ y nada más: $\Delta H = m + 1$.
  *Prueba.* Cada $w$ de arriba tiene un $0$ a su derecha. Las dos $w$ de abajo son puras por (R3′).
  (R1), (R2) y (R5) valen. La columna 1 no pide nada a su derecha: es de corte.
- **Probado.** Sea $v \in D_m$, y sea $v'$ el vector $v$ menos ese bloque.
  Vale $v' \in R_m(2m - 1) \setminus X$, con holgura $s + 2$.
  *Prueba.* La carga baja $2m + 2$ y $nm$ baja $2m$. Así $s' = s + 2 > 0$, y $v' \notin X$.
  Vale $H \ge m^2 - 1$. Así $H' = H - m - 1 \ge 0$. (b) y (c) valen igual que en (i).
  (d): $4 + H' \le (2m^2 - m - 1)/2 \le \binom{2m - 1}{2}$.
  (f): sirve la elección de (i), pues $2 + V \le 2m - 1$.
- **Comprobado** con $m = 5, 6, 7$: ese $v'$ tiene cuadrícula.
- **Comprobado** con $3 \le m \le 7$ y $k \le 10$. Con los movimientos 1 a 6 y blanco $G^*$, el residuo es vacío.
- Con blanco $R \setminus X$ y $k \le 10$ quedan a lo sumo 317 vectores en la franja.
  Cada uno llega a un $v'$ con cuadrícula que viola una sola condición.
  Es (d) en 197 casos, (e) en 60, (f) en 59 y $X$ en uno.

**Conjetura B10.** Sea $m \ge 3$ y $v \in R \setminus X$ en la franja.
Hay un marco o un movimiento 6 hacia $v$ desde una cuadrícula de tamaño menor.
Tamaño menor quiere decir $2 \le m' < m$ con $n' \ge 2m' + 1$, o $m' = m$ con $4 \le n' < n$.
Comprobado con $3 \le m \le 7$.

**Qué falta.**

- La franja no se separa del cono. La Conjetura F pide también el cono $n \le 2m$.
- Hace falta una clase del cono dada por desigualdades, sin (d), con (A).
- Hace falta (B) dentro del cono. La §3.2 muestra que ahí los marcos tampoco alcanzan.
- Otras salidas: movimientos que miran la cuadrícula, o una construcción directa.

## 4. Línea C: eje partido

### 4.1 La circularidad

El eje partido $\Gamma(m_1, m_2)$ junta dos cuadrículas de $n$ columnas.
La cuadrícula 1 tiene $m_1$ filas. Su fila de abajo mira la cara $z = 0$.
Usa la unidad $(j, n - 3 - j, 0)$.
La cuadrícula 2 tiene $m_2$ filas. Su fila de abajo mira la cara $y = 0$.
Usa la unidad $(j, 0, n - 3 - j)$.
Los conteos se suman.
El Lema 5 de MEZCLA controla una sola cara.
El Lema 3 de [TRES_MAS_UNO.md](TRES_MAS_UNO.md) (Dos Caras) fija los $2w$ en $3t$ y $3u + \sigma$.
Usa reglas estándar.

La inducción en $m$ quiere esto: $v = v' + p$, con $p$ el contenido de la cuadrícula 2.
La hipótesis da a $v'$ una cuadrícula. Puede ser única (clase S) o un eje (clase J).
Si es J, el paso pide un eje dentro de un eje. Ningún lema lo cubre.
Esa es la circularidad: "la cuadrícula 1 debe ser simple".

### 4.2 Lema C1: la cuadrícula 2 de una fila

**Lema C1 (probado, bajo C2 para su fila).** Sea una cuadrícula 2 de una fila, en la clase relajada.
Tiene contenido $(k, 0, 0, l)$ si y solo si $2k + l \le n - 1$.

*Prueba.* La única fila es la de abajo: lleva $0$, $w$ y $2w$, por (R5).
La última celda es $0$, por (R4).
Cada $2w$ pide una $w$ a la derecha, por U3.
Cada $w$ en $j \le n - 3$ es pura por (R3′).
La $w$ en $n - 2$ y el $2w$ en $n - 3$ tienen altura nula.
Sirve todo orden de $k$ pares ($2w$ seguido de $w$) y $l$ celdas $w$. Ocupan las $n - 1$ primeras celdas.
Tiene $k$ celdas $2w$ y $k + l$ celdas $w$. $\square$

eje1 usa C1: $v' = (n, m - 1, H_3 - k, C, H - l, V)$.
eje2 usa todos los contenidos de cuadrículas relajadas de dos filas.
`eje_filas.contenidos_filas` los calcula por programación dinámica exacta.

### 4.3 Lema C2: el Lema 5 con dos caras

Sea $d = n - 3$. La unidad de la columna $j$ es $(j, d - j, 0)$ en la cara $z = 0$.
En la cara $y = 0$ es $(j, 0, d - j)$.
Las dos caras comparten solo la esquina $(d, 0, 0)$.

**Lema C2.** Sea $Q$ pavimento de rango tres con $n \ge 4$ puntos.
Sean $S_1, K_1$ disjuntos y $S_2, K_2$ disjuntos, dentro de $\{0, \dots, d\}$. Pedí tres cosas:

- (i) ni $S_1$ ni $S_2$ tienen dos columnas vecinas;
- (ii) $|S_1| + |S_2| \le L_3$;
- (iii) la esquina no choca: $d \notin S_1 \cap K_2$ y $d \notin S_2 \cap K_1$.

Entonces hay un $G_Q^0$ puro con la serie de $Q$ que cumple dos cosas.
Omite las unidades de $S_1$ en la cara $z = 0$.
Omite también las de $S_2$ en la cara $y = 0$.
Contiene las unidades de $K_1$ en la cara $z = 0$.
Contiene también las de $K_2$ en la cara $y = 0$.

Sea $U$ el conjunto de unidades de $S_1$ y $S_2$.

Estado: **probado con $n \ge 10$.**
Con $n \le 9$ y $|U| \ge 1$, **comprobado** con $n \in \{4, 5, 8\}$.
Con $n \in \{6, 7, 9\}$ es **falso**: hay contraejemplos en el caso más duro (ver abajo).
Sin $|U| \ge 1$, falla con todo $4 \le n \le 9$.

*Prueba con $n \ge 10$.* Sigue la prueba del Lema 5 de MEZCLA.
Vale $|U| \le |S_1| + |S_2| \le L_3$.
Sea $A$ el conjunto de monomios $(x, y, z)$ de grado $d$ con $y \ge 1$ y $z \ge 1$.
Vale $|A| = \binom{n - 3}{2}$.
Partí $A$ en tres clases según $y - z \bmod 3$. Sea $R$ una clase de tamaño mínimo.
Borrá $U$ y $L_3 - |U|$ puntos de $A$ fuera de $R$.
Ninguna unidad de $K_1$ o $K_2$ está en $U$: lo impiden la disjunción y (iii).
*Pureza.* Los monomios de grado $\le d - 2$ conservan sus sucesores.
Sea $\mu = (x, y, z)$ de grado $d - 1$.

- Con $y \ge 1$ y $z \ge 1$, los tres sucesores están en $A$, uno en cada clase.
  Queda el de $R$.
- Con $z = 0$ e $y \ge 1$, dos sucesores son unidades de la cara $z = 0$.
  Son las de las columnas $x$ y $x + 1$. Por (i), una no está en $S_1$. Queda.
- Con $y = 0$ y $z \ge 1$, vale lo mismo en la cara $y = 0$, con $S_2$.
- Con $\mu = (d - 1, 0, 0)$, los sucesores son $(d, 0, 0)$, $(d - 1, 1, 0)$ y $(d - 1, 0, 1)$.
  Borrar los tres pide $d - 1 \in S_1 \cap S_2$ y $d \in S_1 \cup S_2$. Eso viola (i).

*Conteo.* Hace falta $L_3 - |U| \le |A \setminus R|$. Vale $|A \setminus R| \ge \lceil (n - 3)(n - 4)/3 \rceil$.
Por cada punto pasan a lo sumo $\lfloor (n - 1)/2 \rfloor$ rectas de tres puntos.
Así $3L_3 \le n\lfloor (n - 1)/2 \rfloor$.
Con $n = 10$: $L_3 \le 13 \le 14$.
Con $n \ge 11$: $n(n - 1)/6 \le (n - 3)(n - 4)/3$, pues $n^2 - 13n + 24 \ge 0$. $\square$

En una cuadrícula, $S$ es el conjunto de columnas con $2w$ abajo.
(i) vale siempre: un $2w$ abajo en $j \le n - 4$ pide una $w$ en $j + 1$, por U3.
(ii) vale como en MEZCLA: cada $2w$ abajo cuenta en $H_3$, y $H_3 \le L_3$ por la cota 2 de TRES_MAS_UNO.
(iii) es nueva. Pide elegir la celda de la cuadrícula 2 en la columna $n - 3$.
La elección depende de la cuadrícula 1.
Con una cuadrícula 2 de una fila no llena, (iii) vale: basta un $0$ en la columna $n - 2$.
La fila llena cumple $2k + l = n - 1$. Ahí (iii) depende de la cuadrícula 1.
Los cómputos de §3.2 y §4.5 no controlan (iii) ni C2.
Con $n \ge 10$, eje1 con una fila 2 no llena cumple los dos: C2 está probado.
Con $n \le 9$, la revisión controló eje1 con fila 2 no llena (REVISION_INDUCCION.md, §15).
Fijó la fila 1 y el contenido $(k, l)$, y buscó la fila 2.
Halló disposición en 12083 de 12084 casos. La excepción es de $n = 7$.
Ningún vector depende de ella.
Quedan sin control la fila llena y eje2.
Con $m = 7$, 8 y 9 tocan 54, 93 y 74 vectores del cono.
Las clases J de §4.5 tienen el mismo hueco.

*Con $n \le 9$.* Comprobado: `python3 lema_c2.py` (menos de 1 s).
Toma el caso más duro: $K_1$ y $K_2$ son los complementos, y $L_3$ es el empaque máximo de ternas.
Pide $|U| \ge 1$, pues $H_3 \ge 1$ pone un $2w$ abajo.
En el caso más duro, toda unidad está en $S$ o en $K$. Solo queda libre $A$.
`lema_c2.py` calcula el máximo exacto de puntos de $A$ que se pueden borrar.
Con $n \in \{4, 5, 8\}$, C2 vale.
Con $n \in \{6, 7, 9\}$ falla en 7, 37 y 13 casos. Ahí ningún $G_Q^0$ cumple C2.
Con la esquina en un solo $S$, el total sube a 9, 53 y 15.
Lo cuenta la revisión (REVISION_INDUCCION.md, §15).

Ejemplo con $n = 6$. $Q$ es el cuadrilátero completo: $L_3 = 4$ y $d = 3$.
Tomá $S_1 = \emptyset$, $S_2 = \{0\}$ y $K$ los complementos.
El ideal debe borrar $L_3 = 4$ monomios de grado 3.
Las unidades de $K$ quedan. Borra entonces la unidad $(0, 0, 3)$ y los tres puntos de $A$.
Así $(0, 1, 1)$ pierde sus tres sucesores. No es puro.

C2 también falla con $S$ y $K$ sacados de filas válidas (REVISION_INDUCCION.md, §15).
Entonces C2 para todo $(S, K)$ es falso. El eje pide C2 solo para sus filas.

Con C2 para sus filas, la prueba del teorema de MEZCLA pasa a un eje.
Ese eje tiene dos cuadrículas relajadas.
Las cuentas de eje1 y eje2 dependen de C2.

### 4.4 Lema C3: columnas en un eje

**Lema C3 (probado, bajo C2 para las filas nuevas).** Sea $\Gamma(m_1, m_2)$ un eje partido de $v'$.
Poné un bloque genérico de alto $m_1$ a la izquierda de la cuadrícula 1.
Poné columnas nulas a la izquierda de la cuadrícula 2. El resultado es un eje partido.
Vale igual con los papeles de las cuadrículas cambiados.

*Prueba.* El bloque es válido por B1 (c). Una columna nula no pide nada.
Las reglas no miran a la izquierda.
Una unidad $(j, n - 3 - j, 0)$ pasa a $(j + k, n + k - 3 - (j + k), 0)$. Sigue en la cara.
Los $2w$ nuevos de abajo entran en $S_1$. Las $w$ nuevas con (R3′) entran en $K_1$.
Cada $2w$ de abajo cuenta en $H_3$. Entonces $|S_1| + |S_2| \le H_3$.
Las hipótesis (i) a (iii) de C2 siguen. Con $n + k \ge 10$, C2 vale (§4.3). $\square$

Un bloque de alto $h < m_1$ con filas nulas arriba es un bloque de alto $m_1$.

### 4.5 Inducción con clases

`induccion_m.py` y `induccion_m2.py` hacen la inducción en $m$.
Arriba de la base no usan el Teorema 4.
La base es $m \le \mathrm{MB}$: todo vector fuera de EXC es S.
Para $m > \mathrm{MB}$, cada vector del cono recibe una clase:

- S, si un movimiento de B1 lo alcanza desde un vector S;
- J, si eje1 o eje2 lo alcanza desde un vector S;
- J, si un movimiento lo alcanza desde un vector J, según la variante;
- sin clase, en otro caso.

Con $n > 2m + 3$ la clase sale de la cadena del Lema 3.
Ningún eje se anida, salvo en la variante "anidar".

Variantes:

- **sin**: un vector J acepta filas arriba y bloques del Lema 2.
- **bloquesJ**: un vector J acepta además todo bloque genérico de alto $m$.
  Es demasiado generoso: el bloque no cabe en una cuadrícula de $m_1 < m$ filas.
- **anidar**: un vector J cuenta como S. Pide un eje dentro de un eje.
- **profundidad** (`induccion_m3.py`): como anidar, pero cuenta los ejes apilados.
- **alto** (`induccion_m2.py`): un vector J guarda los altos posibles $m_2$ de la cuadrícula 2.
  Acepta filas en cualquiera de las dos cuadrículas.
  Acepta bloques del Lema 2 partidos en las dos.
  Acepta bloques genéricos según C3: alto $m - m_2$ en la cuadrícula 1, o alto $m_2$ en la 2.
  Usa C2 y C3. En cada cuadrícula usa también B1 y el Lema 2 de INDUCCION.md.

Comprobado. Comandos: `python3 induccion_m.py MB M variante` y `python3 induccion_m2.py MB M`.
Salidas: `induccion_m_sin.log`, `induccion_m_bloquesJ.log`, `induccion_m_anidar.log`, `induccion_m2.log`.
Cada celda da los vectores del cono sin clase.

| base | $m$ | sin | bloquesJ | anidar | alto |
|---|---|---|---|---|---|
| $m \le 4$ | 5 | 76 | 9 | 9 | 20 |
| $m \le 4$ | 6 | 142 | 3 | 2 | 6 |
| $m \le 6$ | 7 | 241 | 0 | 0 | 0 |
| $m \le 6$ | 8 | 418 | 0 | 0 | 0 |
| $m \le 6$ | 9 | — | — | 0 | 1914 |

Corté las variantes sin y bloquesJ en $m = 9$ por tiempo.

Lectura:

- Sin anidar y sin C3, la inducción no cierra. Los vectores sin clase crecen: 241 y 418.
- Con C3 y el alto de cada cuadrícula, cierra en $m \in \{7, 8\}$ desde la base $m \le 6$.
  En $m = 9$ deja 1914 vectores sin clase.
- La variante bloquesJ cierra en $m \in \{7, 8\}$, pero usa un movimiento sin prueba.
- Con anidado, la inducción cierra en $m \in \{7, 8, 9\}$.
- Con estos movimientos, la inducción sin anidar no cierra en $m = 9$.
- La base $m \le 4$ no alcanza: con $m \in \{5, 6\}$ quedan vectores esporádicos (§3.3).
- Las clases J cuentan solo la aritmética del eje (§4.3).

De los 1914 vectores sin clase de $m = 9$ (variante alto), 286 tienen $H_3 = 1$.
Otros 949 tienen $H_3 \ge 42$. Con $n \ge 18$, ninguno tiene $H_3 = 1$.
El conteo es de la revisión (REVISION_INDUCCION.md, §15).
Ejemplo con $H_3 \ge 42$: $(18, 9, 42, 8, 0, 2)$. No estudié esos vectores.

Ejemplo con $H_3 = 1$: $(12, 9, 1, 24, 0, 0)$. Cumple justa la condición (c): $2C + V = 48 = n\lfloor m/2 \rfloor$.
La fila nula viola (e).
eje2 con una franja de dos filas lleva a $(12, 7, 1, 18, 0, 0)$.
La fila de arriba es $(w + a, a, w + a, a, \dots)$. La de abajo es $(w, 0, w, 0, \dots)$.
Ese vector también cumple justa (c). La inducción solo le da clase J.
Con $H_3 = 1$, eje1 no puede sacar un $2w$: el vector reducido necesita $H_3 \ge 1$.
Así la clase J pasa de $m = 7$ a $m = 9$. El paso pide entonces un eje dentro de otro.
Conjetura, para los de $H_3 = 1$: se arman con unidades P llenas de $w + a$.
El único $2w$ les quita lugar.

**Profundidad de anidado.** `induccion_m3.py` da a cada vector la cantidad mínima de cuadrículas delgadas.
Comprobado: `python3 induccion_m3.py 6 9` (salida `induccion_m3.log`, 13 min).

| $m$ | profundidad 0 | profundidad 1 | profundidad 2 | sin clase |
|---|---|---|---|---|
| 7 | 487761 | 11766 | 0 | 0 |
| 8 | 1475144 | 45742 | 0 | 0 |
| 9 | 3928084 | 152270 | 1763 | 0 |

La profundidad máxima sube de 1 a 2 en $m = 9$. Aparece con todo $5 \le n \le 21$.
Ejemplos: $(5, 9, 1, 7, 0, 5)$, $(10, 9, 10, 15, 0, 0)$ y $(18, 9, 48, 1, 5, 0)$.
**Conjetura.** La profundidad necesaria crece con $m$.
Entonces ningún eje con un número fijo de cuadrículas alcanza para todo $m$.
Idea sin estudiar: un eje de tres cuadrículas sobre las caras $z = 0$, $y = 0$ y $x = 0$.

### 4.6 Qué falta para todo $m$

La inducción para todo $m$ pide cuatro piezas.

1. Un eje válido para cada reducción: C2 y (iii) en las filas que usa. **Conjetura.**
   C2 para todo $(S, K)$ es falso con $n \in \{6, 7, 9\}$ (§4.3).
   eje1 con una fila 2 no llena cumple C2 y (iii). Faltan la fila llena y eje2.
   Con $m \in \{7, 8, 9\}$ tocan 54, 93 y 74 vectores del cono.
2. Un lema de eje anidado: una cuadrícula relajada y varias cuadrículas delgadas. **Conjetura.**
   Sin él, la inducción no cierra en $m = 9$ (§4.5).
3. La reducción en un paso para todo $m \ge 7$, con clases. **Conjetura R.**
   Todo $v$ del cono de $m$ tiene una clase, por los movimientos de §4.5.
   Comprobado con $m \in \{7, 8, 9\}$, con anidado.
4. El manejo de EXC. La lista crece.
   Tiene 1 vector con $m = 9$ y 2 con $m = 10$. Tiene 14 con $m = 11$ y 8 con $m = 12$.
   Con $m \in \{11, 12\}$ aparecen familias de carga justa.
   Son $(22, 11, 70, C, 16 - 2C, 0)$ y $(25, 12, 88, C, 18 - 2C, 0)$.
   El paso debe evitar esos vectores reducidos. También debe tratar los EXC nuevos de cada $m$.

La conjetura R es aritmética: habla solo de la región y de los contenidos.
Una prueba debe controlar (f), que sale de una programación dinámica ($h_3^{\max}$).
No la intenté.

## 5. Intentos fallidos

1. **La observación en la clase relajada.** Falla: (R3′) deja una columna pesada tras una $w$ abajo (§2.4).
2. **Descomponer la clase relajada en unidades.** Falla para cuadrículas: los tramos sin corte no tienen cota (Lema U7).
   En el cono, `bloques.py` no arma $(12, 9, 8, 21, 0, 0)$ con los anchos probados (§2.4).
3. **Cubrir el cono con la clase estándar.** Falla: con $m = 8$ faltan 51728 vectores (§2.6).
4. **Insertar una fila dentro de cada unidad.** Lo descarté: pide la clase estándar (§3.1).
5. **Inducción con movimientos universales solos.** Falla: $F_m$ no se reduce (§3.4).
6. **eje3 y sumas generales para los vectores esporádicos con $m \in \{5, 6\}$.** Falla: ninguno se alcanza (§3.3).
7. **Inducción sin anidar y sin C3.** Falla: 241 vectores sin clase con $m = 7$ y 418 con $m = 8$ (§4.5).
8. **Base $m \le 4$.** Falla: quedan 20 vectores sin clase con $m = 5$ y 6 con $m = 6$, aun con alto.
9. **Inducción con alto y Lema C3, sin anidar.** Cierra $m \in \{7, 8\}$.
   Falla en $m = 9$: 1914 vectores sin clase (§4.5).
10. **C2 para todo $(S, K)$ con $n \le 9$.** Es falso con $n \in \{6, 7, 9\}$ (§4.3).
    No falta otra construcción: `lema_c2.py` calcula el máximo exacto.
11. **Cómputo con $m = 10$.** Lo corté en $n = 14$ por tiempo. Hasta ahí, todo vector tiene una reducción aritmética.
12. **La Conjetura F por inducción con blanco $R \setminus X$.** Falla con todo $m \ge 4$ (§3.5).
13. **Un blanco más grande que $R \setminus X$.** Ningún marco cubre la franja con $m \ge 5$ (§3.6).

## 6. Datos y reproducción

Lista EXC: vectores de $R_m(n)$ sin cuadrícula relajada única en las salidas de bloques.py.

| $m$ | $n$ | vectores de EXC |
|---|---|---|
| 9 | 10 | $(10, 9, 7, 17, 0, 0)$ |
| 10 | 19 | $(19, 10, 54, 5, 4, 0)$ y $(19, 10, 54, 6, 2, 0)$ |
| 11 | 10 | $(10, 11, 7, 21, 2, 0)$, $(10, 11, 8, 21, 0, 0)$, $(10, 11, 8, 21, 0, 1)$, $(10, 11, 7, 21, 0, 2)$ y $(10, 11, 7, 22, 0, 0)$ |
| 11 | 12 | $(12, 11, 12, 24, 0, 0)$ y $(12, 11, 10, 25, 0, 1)$ |
| 11 | 22 | $(22, 11, 70, C, 16 - 2C, 0)$ con $1 \le C \le 7$ |
| 12 | 25 | $(25, 12, 88, C, 18 - 2C, 0)$ con $1 \le C \le 8$ |

Con $n > 2m + 3$, $G$ además descarta los vectores del Lema 6 (`no_realizables.lema6`).

Programas de [cono/](cono/):

- `unidades_teoria.py`: Lemas U1 a U4, Teorema U6 y la mochila estándar.
- `eje_filas.py`: reducciones en un paso (tabla de §3.2).
- `eje_resto.py`: eje3 y sumas generales (§3.3).
- `familia_d.py`: testigos de $F_m$ y la cota (*) (§3.4).
- `controla_ejemplos.py`: controla las cuadrículas de U7, U8 y la nota de (e) (§2).
  Incluye la cuadrícula de dos unidades T1 con carga $14 > 12$.
- `lema_c2.py`: caso más duro del Lema C2 con $n \le 9$ (§4.3).
- `induccion_m3.py`: profundidad de anidado de ejes (§4.5).
- `induccion_m.py`: inducción con clases, variantes sin, bloquesJ y anidar (§4.5).
- `induccion_m2.py`: inducción con clases y alto de cada cuadrícula (§4.5).
- `teorema_f.py`: la franja, los cinco movimientos, el residuo y eje1 (§3.5).
  Se llamaba `franja.py` cuando se corrieron sus registros.
- `carga_bloques.py`: máximos de carga de los bloques (Lema B5, §3.5).
- `obstruccion.py`, `nucleo_f.py`, `celdas.py`, `borde.py`, `tabla_sv.py` y `analiza.py`: estructura del residuo (§3.5).
- `testigo.py`: el testigo $v_m$ y el resto tras eje1. `exporta.py`: el residuo como texto (§3.5).
  `teorema_f.py` y `exporta.py` escriben `residuo_m*.json` y `residuo_m*.txt`. Son grandes y no están en el repo.
- Módulos de [segmentos/](segmentos/): `mezcla.py`, `induccion.py`, `bloques.py`, `cuadricula_pb.py`, `no_realizables.py` e `intentos.py`.
- Los programas de la §3.6 están en [marcos/](marcos/). Sus comandos están en [marcos/MARCOS.md](marcos/MARCOS.md), §7.

Comandos:

```
python3 unidades_teoria.py local 7          # 11 s
python3 unidades_teoria.py contenidos 8     # 36 s
python3 unidades_teoria.py estandar 8       # 39 s
python3 ../segmentos/cuadricula_pb.py relajado_q 12,9,8,21,0,0
python3 eje_filas.py 9                      # unos 5 min; m = 3 a 8 tardan menos
python3 eje_resto.py resto 6 7,6,2,8,0,2 8,6,4,9,0,0
python3 familia_d.py
python3 controla_ejemplos.py
python3 lema_c2.py
python3 induccion_m.py 4 6 sin              # también bloquesJ y anidar
python3 induccion_m.py 6 9 anidar           # unos 6 min
python3 induccion_m2.py 4 6
python3 induccion_m2.py 6 9                 # 15 min
python3 induccion_m3.py 6 9                 # 13 min
python3 teorema_f.py corre 3 4 5 6 7 8
python3 teorema_f.py corre 9 10                # unos 7 min, 0,8 GB
python3 teorema_f.py control_region 3 4 5 6 7 8
python3 teorema_f.py control_h3 0 9,4 11,5 13,6 15,7 17,8 19,8
python3 teorema_f.py control_h3 60 17,9 19,9 20,9 21,9 17,10 19,10 21,10 22,10 23,10
python3 teorema_f.py control_mov 0 3 4 5 6 7 8   # unos 15 min
python3 teorema_f.py control_mov 2000 9 10
python3 exporta.py texto 3 4 5 6 7 8 9 10
python3 exporta.py tabla 3 4 5 6 7 8 9 10
python3 carga_bloques.py 2 3 4 5 6 7 8 9 10
python3 obstruccion.py 3 4 5 6 7 8 9 10
python3 nucleo_f.py 3 4 5 6 7 8 9 10
python3 celdas.py 4 5 6 7 8 9 10
python3 borde.py 4 5 6 7 8 9 10
python3 testigo.py
```

Todo corre desde `cono/`. Los tiempos son de una Mac con otros cómputos en marcha.
