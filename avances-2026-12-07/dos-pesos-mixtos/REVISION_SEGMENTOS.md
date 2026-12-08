# Revisión independiente de la disposición con segmentos

8 de diciembre de 2026. Instancia revisora independiente: Claude Opus 5.5, subagente distinto de la instancia autora, a pedido de Alan Daitch. Ningún humano revisó este texto.

La revisora auditó [SEGMENTOS.md](SEGMENTOS.md) en su versión del 8 de diciembre. Esa versión tiene dos filas PENDIENTE en la §4. Las líneas citadas son las de esa versión. La revisora no leyó `segmentos/*.py`, `control_cuadrados_uno_tres.py` ni `busquedas_cuadrados/*.py`. Escribió desde el texto su modelo de DS′, su constructor y su verificador. Reutilizó el código de [revision_cuadrados/](revision_cuadrados/), escrito por otra instancia revisora. Sus programas y registros están en [revision_segmentos/](revision_segmentos/).

**Dictamen.** El Teorema S vale. Su prueba es correcta, con dos precisiones (O6). La Proposición E vale con sus hipótesis. Su prueba es correcta (O7). Hay tres errores:

- **E1.** El Lema DS′ de la §8 es falso. El vector realizable $(5,11,0,10,0,5)$ cumple sus hipótesis, y DS′ no lo resuelve.
- **E2.** La "Consecuencia" de la §7 es falsa. Con $Q$ uniforme, unidades de $G_Q^0$ reemplazan a las de $G_T^0$.
- **E3.** El resultado "Proposición E" omite una hipótesis de la §6.

En todo lo probado, la cobertura coincide con la §4. Hay nueve observaciones (O1 a O9). La §3 responde el pedido de la instancia coordinadora sobre $(5,11,0,10,0,5)$.

## 1. Errores

### E1. El Lema DS′ es falso

La línea 178 enuncia el lema. Pide una configuración realizable con $C \ge 1$, $V_3 \ge 1$ y $C \le p \lfloor m/2 \rfloor + \varepsilon$. Concluye que sus números tienen una solución de DS′.

Contraejemplo: $(n,m,H,C,V,V_3) = (5,11,0,10,0,5)$. La instancia coordinadora propuso un espacio lineal con esos números. La revisora lo verificó (§3.1). El vector cumple $C \ge 1$, $V_3 \ge 1$ y $C = 10 \le 2 \cdot 5 + 1$. El modelo propio de DS′ es insatisfacible.

El fallo excede a DS′. Sea $w > 3a$. Sin unidades de $G_T^0$, el marco no admite ninguna cuadrícula para este vector. La unidad $(n-3,0,0)$ de $G_Q^0$ no cambia este resultado. La §3.3 lo prueba a mano. z3 y la programación lineal entera lo confirman (§3.2).

La causa es general. Sean $m$ impar, $H = 0$ y holgura $\Delta = 0$. Entonces toda cuadrícula de ese marco cumple $C \le p(f-1) + \varepsilon$, con $f = \lfloor m/2 \rfloor$. Es el Lema H0 de la §3.3. Con $n \le 12$ y $m \le 15$ impar, 13 vectores sin exceso superan esa cota. Todos están en el modelo por punto. DS′ no resuelve ninguno (§3.6). Uno está en la fila pendiente $9 \le n \le 10$ de la §4: $(9,11,0,18,0,9)$.

La idea de la línea 182 tampoco alcanza. Todo $q$ tiene $k_q = 4$. Los dos pares dan $s = 4$ cada uno. La cadena es suma uno. Eso da $C = 9 < 10$.

Corrección propuesta:

- La §8 declara falso el Lema DS′ y cita este contraejemplo.
- El resultado "Lo que falta" y la línea 180 cambian. DS′ sola no cierra el punto 1a sin exceso.
- Un lema nuevo necesita más unidades que $(n-3,0,0)$. En el contraejemplo sirven dos recursos (§3.2). Uno es la cara $z = 0$ de $G_Q^0$. El otro son unidades de $G_T^0$ en la última columna.
- En toda realización de $(5,11,0,10,0,5)$, $Q$ es uniforme (§3.5). Con la cara $z = 0$, una cuadrícula vale para todo $w \ge a$. Falta probar que esas unidades dan pureza, como la del Lema 4.
- La fila pendiente $9 \le n \le 10$ de la §4 no puede cerrar con "todos resueltos".

### E2. La "Consecuencia" de la §7 es falsa

La línea 174 dice: "Para este espacio y $w > 3a$, toda cuadrícula del marco necesita unidades de $G_T^0$". El resultado "Exceso realizable" repite la afirmación (línea 13).

En el espacio de la §7, ninguna recta tiene tres puntos de $Q$. Entonces $G_Q^0$ es el símplice completo de grado $\le n - 3$. Su serie es $h = (1,3,6,10,15,21,28)$. Contiene todas las unidades $(j, n-3-j, 0)$ de la cara $z = 0$. Con ellas, esta cuadrícula vale para todo $w \ge a$ sin unidades de $G_T^0$:

```
 0  0  0  0  0  0 2A  A  A
WA  A WA  A WA  A  A  0  0
 W  0  W  0  W  0  0  0  A
WA  A WA  A WA  A WA  A  0
 W  0  W  0  W  0  W  0  A
WA  A WA  A WA  A WA  A  0
 W  0  W  0  W  0  W  0  A
WA  A WA  A WA  A WA  A  0
 W  0  W  0  W  0  W  0  A
WA WA WA WA WA WA WA  A  0
 W  W  W  W  W  W  W  0  0
```

Las filas van de arriba abajo y las columnas de $j = 0$ a $j = 8$. El multiconjunto es $\mathcal{M}$: 22 $w + a$, 22 $w$, 23 $a$ y una $2a$. La cuadrícula usa unidades en $(j, m-1)$ para $0 \le j \le 5$. Con la sola unidad $(n-3,0,0)$, la pureza falla en esas seis celdas. Los ideales 3D pasaron con $(w,a) = (1,1), (2,1), (3,2), (4,1), (7,2)$. Tienen 1.048, 3.140, 15.292, 12.964 y 77.164 monomios.

Corrección propuesta para la línea 174: "Para $w > 3a$, toda cuadrícula sin unidades de $G_T^0$ necesita unidades de $G_Q^0$ fuera de $(n-3,0,0)$. Como $Q$ es uniforme, la cara $z = 0$ las da." El resultado "Exceso realizable" cambia igual. [IMPARES.md](IMPARES.md) queda como una vía más, no como la única.

### E3. El resultado "Proposición E" omite una hipótesis

La línea 12 dice: "Sin unidades de $G_T^0$, toda cuadrícula cumple $C \le \lfloor n/2 \rfloor \lfloor m/2 \rfloor + (n \bmod 2)$". La §6 admite además una sola unidad de $G_Q^0$: $(n-3,0,0)$. Sin esa restricción, el resumen es falso. La cuadrícula de E2 tiene $C = 22$, sobre el tope 21.

Corrección propuesta: "Sin unidades de $G_T^0$ y con la sola unidad $(n-3,0,0)$ de $G_Q^0$, toda cuadrícula cumple…".

## 2. Observaciones

**O1. Condición de exceso (línea 159).** La nota dice que $n \lfloor m/2 \rfloor / 2$ supera el tope si $\lfloor m/2 \rfloor \ge 3$. Pero $C$ es entero. Sea $f = \lfloor m/2 \rfloor$. Con $f = 3$ y $n$ impar, la cota entera $\lfloor 3n/2 \rfloor$ iguala el tope. El exceso pide $f \ge 4$. El lado de $T$ da otra cota. Cada $t$ está en a lo sumo $\lfloor n/2 \rfloor$ cuadrados, con pares disjuntos de $Q$. Luego $2C \le m \lfloor n/2 \rfloor$. Con $n$ impar y $m$ par, esto da $C \le pf$: no hay exceso. Con $m$ impar da $C \le pf + \lfloor p/2 \rfloor$. Entonces el exceso pide $p \ge 4$. Así el exceso exige $n$ y $m$ impares, ambos $\ge 9$. La revisora recorrió $n \le 12$ y $m \le 13$, con $C \ge 1$ y $V_3 \ge 1$. El modelo por punto tiene exceso solo en $(n,m) = (9,11), (9,13), (11,11), (11,13)$. En los cuatro, el máximo de $C$ supera el tope en uno.

**O2. Observación de la §2 (línea 58).** Dice que las disposiciones del Teorema I son soluciones de DS′ con $t_k = 1$. Eso vale solo en los pares con filas en el Teorema B. Un par sin filas tiene $t_k = h_k = s_k = 0$. La revisora tradujo esas disposiciones a DS′ en 1.219.560 casos, sin fallas. En 282.588 casos hay un par con $t_k = 0$. Corrección propuesta: "con $t_k = 1$ en los pares con filas".

**O3. El patrón de la §5 no sigue el orden de DS′.** En DS′, cada columna lleva de arriba abajo ternas, verticales, ceros sueltos y colgante. La columna 0 del patrón pone una vertical antes de las ternas. La columna 1 pone un cero antes de las ternas. El patrón es válido para todo $w \ge a$: el verificador propio no halló fallas. DS′ resuelve el vector con su propio orden. Sugerencia: decir que el patrón no es una solución literal de DS′.

**O4. Colgantes en los 14 vectores (línea 117).** La nota dice que todos los patrones hallados tienen colgantes. En DS′, 13 de los 14 vectores piden colgante. El vector $(5,10,1,1,4,12)$ tiene solución de DS′ sin colgantes.

**O5. Notación de la última columna.** La §2 cuenta aparte la terna colgante: la columna $n - 1$ tiene $c_{n-1} + \gamma_{n-1}$ ternas. La §1 y el Teorema S usan $c_{n-1}$ para el total. El punto 4 del Teorema S define ese total. Aun así, el símbolo tiene dos sentidos. Sugerencia: escribir $c_{n-1} + \gamma_{n-1}$ en el Teorema S y en su prueba.

**O6. Prueba del Teorema S.**

- La monotonía vertical omite el caso $w$ arriba de $w$. Ocurre entre dos $H$ y entre una $S$ y una $H$. El salto es 0, así que la regla vale.
- La condición "el colgante exige $t_k = 0$" no protege una regla local. Sin ella, z3 no halló violaciones de reglas en nueve tableros. Pero el constructor asigna entonces dos rebajas a una celda (tablero $2 \times 6$). Es una condición de buena definición. Sugerencia: decirlo en la §2.

**O7. Prueba de la Proposición E.**

- El paso 2 usa el borde de la última columna. No hace falta. El paso 1 baja cada alta hasta la fila $m - 1$. Allí la celda $(n-1, m-1)$ tiene base 0. La búsqueda z3 sin ese borde dio los mismos topes en 10 corridas.
- La hipótesis $w > 3a$ es justa. Con $w = 3a$, el tablero $3 \times 6$ admite $C = 4 > 3$ sin la unidad:

```
WA WA  A
 W  W  0
2A WA  A
 A  W  0
 0 WA  A
 0  W  0
```

La $w$ de $(0,1)$ es pura con $2a$ abajo, pues $w - a = 2a$. Con $w/a = 2$ y $w/a = 1$ el tope también cae. Con $w/a = 5/2$ y $3/2$ no cayó en los seis tableros probados.

**O8. Resultado "Cobertura" (línea 10).** El resultado omite $C \ge 1$ y $V_3 \ge 1$. La §4 sí los pide. Dos filas de la §4 siguen PENDIENTE, y el resultado ya dice "todos". La revisora probó una muestra de la fila $n = 6$: 2.000 de 12.603 vectores, todos resueltos. No probó la fila $9 \le n \le 10$. E1 predice allí al menos un fallo: $(9,11,0,18,0,9)$.

**O9. Estilo.** 18 frases pasan de 15 palabras, con cada fórmula contada como una palabra. Están en las líneas 14, 18, 22, 30, 36, 40, 52 y 79 (dos). Siguen las líneas 81, 100 (dos), 132, 146, 149 (dos), 155 y 184. La más larga está en la línea 40 y tiene 22 palabras. Dos términos tienen dos sentidos:

- "Relleno". En la línea 132 es el cero sobre el colgante. En la línea 81 son las verticales y los ceros sueltos. La §2 dice "ceros sueltos".
- "Patrón uniforme". En la línea 153 pide validez para $w/a = 3/2$ y $7/2$. El Teorema S habla de validez para todo $w \ge a$. Sugerencia: decir "válida para todo $w \ge a$" y nombrar aparte el control de dos pesos.

## 3. Contraejemplo al Lema DS′: el vector $(5,11,0,10,0,5)$

La instancia coordinadora pidió cinco controles sobre este vector. La revisora escribió sus propios verificadores y no leyó los programas de la coordinadora. Los programas son [contra_5_11.py](revision_segmentos/contra_5_11.py), [contra_5_11_milp.py](revision_segmentos/contra_5_11_milp.py) y [familia.py](revision_segmentos/familia.py).

### 3.1 El espacio

Sean $Q = \{q_1, \dots, q_5\}$ y $T = \{t_0, u_1, u_1', \dots, u_5, u_5'\}$. Las rectas $(1,3)$ son $\{q_k, t_0, u_k, u_k'\}$, con $1 \le k \le 5$. Los diez cuadrados son:

$$\{q_4 q_5 u_1 u_3\},\ \{q_2 q_3 u_1 u_4'\},\ \{q_2 q_4 u_1' u_5'\},\ \{q_3 q_5 u_1' u_2\},\ \{q_1 q_4 u_2 u_3'\},$$
$$\{q_3 q_4 u_2' u_5\},\ \{q_1 q_5 u_2' u_4'\},\ \{q_1 q_2 u_3 u_5\},\ \{q_2 q_5 u_3' u_4\},\ \{q_1 q_3 u_4 u_5'\}.$$

Resultados:

- Cada par de los 16 puntos está en una sola recta. Hay 45 rectas.
- Las rectas de cuatro puntos son cinco $(1,3)$ y diez $(2,2)$.
- Ninguna recta tiene tres puntos de $Q$. Ninguna tiene tres puntos de $T$ sin puntos de $Q$.
- Vale $L_3(T) = 5$.
- El vector cumple el modelo por punto con holgura $\Delta = 0$.
- La serie unitaria de $Q$ es $(1,3,6)$: el símplice completo. La de $T$ es $(1,3,6,10,15,21,28,36,40)$.

### 3.2 Marco de un peso

Las reglas son las de la §1, con el multiconjunto exacto $\mathcal{M} = w^{10} a^{15} (w+a)^{10} (2a)^5$. La última columna admite $2a$ en cualquier fila $3b$. Esa regla amplía la del Lema 3. Con la unidad $(0, m-3-i, i)$ de $G_T^0$, una $a$ en $(n-1, i)$ es pura. Se admiten las filas $1 \le i \le m - 3$.

| $w/a$ | Sin unidades | Unidad $(n-3,0,0)$ | Cara $z = 0$ de $G_Q^0$ | Unidades de $G_T^0$ | $G_T^0$ y $(n-3,0,0)$ |
|---|---|---|---|---|---|
| $7/2$ | no hay | no hay | hay | hay | hay |
| $4$ | no hay | no hay | hay | hay | hay |
| $3$ | hay | hay | hay | — | — |
| $3/2$ | hay | hay | hay | — | — |

El guion "—" marca un caso no pedido. z3 y HiGHS, un programa lineal entero, coinciden en los 14 casos. HiGHS probó además $w/a = 13/4$ y $10$ con la unidad $(n-3,0,0)$: no hay cuadrícula. Cada cuadrícula hallada pasó el verificador numérico propio. Con cada una se armó el ideal 3D completo. Para eso z3 buscó un $G_T^0$ puro con la serie de $T$. Ese $G_T^0$ contiene las unidades usadas. También evita $(0, m-3-3b, 3b)$ en cada fila $3b$ con $2a$. Pasaron 20 ideales y 164.070 monomios, con los ocho de la §3.5.

### 3.3 Prueba a mano: el Lema H0

**Lema H0 (cota de holgura nula).** Sea $w > 3a$, con $m \ge 5$ impar, $H = 0$ y $\Delta = 0$. Sea una cuadrícula con el multiconjunto $\mathcal{M}$ y las reglas de la §1. No hay unidades de $G_T^0$. La sola unidad de $G_Q^0$ es $(n-3,0,0)$. La última columna admite $2a$ en cualquier fila $3b$. Entonces $C \le p(f-1) + \varepsilon$, con $f = \lfloor m/2 \rfloor$.

*Prueba.* Llamamos alta a una rebaja $w$ o $w + a$, como en la §6.

1. En $\mathcal{M}$, los ceros menos las rebajas $a$ suman $\Delta + H = 0$.
2. Una $a$ con $h > 0$ pide $0$ abajo, pues $a - w < 0$.
3. Con $w > a$, solo la celda $(n-1, m-2)$ tiene base $a$.
4. La celda $(n-1, m-1)$ tiene base 0 y vale 0. Supongamos que $(n-1, m-2)$ no vale $a$. Entonces vale 0, pues $2a$ supera su base. Cada $a$ tiene su propio cero abajo, y $(n-1, m-1)$ es un cero más. Eso contradice 1. Luego $(n-1, m-2)$ vale $a$, y cada cero tiene una $a$ justo arriba.
5. La fila 0 no tiene ceros.
6. Cada $w + a$ tiene $w$ justo abajo. La monotonía vertical pide una alta abajo. El paso 4 de la §6 excluye otra $w + a$. El borde de la fila $m - 1$ excluye $w + a$ allí. Con $H = 0$ hay tantas $w$ como $w + a$. Así cada $w$ está justo abajo de una $w + a$. La fila 0 no tiene $w$.
7. Sea $w + a$ en la fila 0. Por el paso 1 de la §6, su columna es alta hasta la fila $m - 1$. Por 6, alterna $w + a$ y $w$ y termina en $w$. Su largo $m$ sería par: absurdo.
8. La fila 0 tiene solo rebajas $a$ y $2a$. Abajo de una $a$ hay 0, por 2. Abajo de una $2a$ hay $a$, pues $2a - w < 0$ y su base supera $2a$. La fila 1 no tiene altas.
9. Cada segmento alto termina en la fila $m - 1$ (paso 1 de la §6). Por 8, cabe en las filas 2 a $m - 1$. Por 6, una columna tiene a lo sumo $(m-3)/2 = f - 1$ rebajas $w + a$.
10. Los pasos 5 y 6 de la §6 valen con $f - 1$ en lugar de $\lfloor m/2 \rfloor$. Dan $C \le p(f-1) + \varepsilon$. $\square$

Para $(5,11,0,10,0,5)$ la cota da $C \le 9 < 10$. La prueba vale para todo $w > 3a$. Una cuadrícula válida para todo $w \ge a$ vale en $w/a = 7/2$. Luego tampoco existe. Por el Teorema S, DS′ no tiene solución.

Los dos recursos de la §3.2 rompen pasos distintos. Con unidades de $G_T^0$ falla el paso 2: esa $a$ no pide 0 abajo. Con la cara $z = 0$ falla el paso 10. Dos columnas vecinas pueden tener altas en las filas $m-2$ y $m-1$.

### 3.4 DS′

El modelo propio de DS′ es insatisfacible para el vector. Esto coincide con el Lema H0. La cobertura con $n = 5$, $m \le 11$ y $\Delta \le 1$ tiene 1.828 vectores. DS′ resuelve 1.827. El único sin solución es este.

### 3.5 La cara $z = 0$ de $G_Q^0$

En toda realización del vector, $Q$ es uniforme. Sea $q \in Q$, con $k_q$ cuadrados, $x_q$ rectas $(1,3)$ y $\delta_q$ rectas $(1,1)$. Las rectas por $q$ reparten los 11 puntos de $T$: $2k_q + 3x_q + \delta_q = 11$. Cada cuadrado tiene dos puntos de $Q$, y cada recta $(1,3)$ tiene uno. La suma sobre $q$ da $4C + 3V_3 + \sum_q \delta_q = 55$. Luego todo $\delta_q$ vale 0. Las opciones son $(k_q, x_q) = (4,1)$ y $(1,3)$. Como $\sum_q k_q = 2C = 20$ y $k_q \le 4$, todo $q$ tiene $k_q = 4$. Sus cuatro cuadrados pasan por los otros cuatro puntos de $Q$. Así cada par de $Q$ está en un cuadrado, con dos puntos de $Q$. Ninguna recta tiene tres puntos de $Q$.

Entonces $G_Q^0$ es el símplice completo y contiene la cara $z = 0$. Con esas unidades, esta cuadrícula vale para todo $w \ge a$:

```
 A 2A 2A 2A 2A
 0  A  A  A  A
 A  0  0  0  0
 0 WA  A WA  A
 A  W  0  W  0
 0 WA  A WA  A
2A  W  0  W  0
 A WA  A WA  A
 0  W  0  W  0
WA WA WA WA  A
 W  W  W  W  0
```

Usa unidades en $(0,10)$, $(1,10)$ y $(2,10)$. Su última columna tiene una sola $2a$, en la fila 0. El Lema 3 da un $G_T^0$ sin $(0,8,0)$, pues $L_3(T) \ge V_3 = 5$. La cuadrícula pasó el verificador numérico en ocho pesos. Sus ideales 3D también pasaron:

| $(w,a)$ | $(1,1)$ | $(2,1)$ | $(3,2)$ | $(3,1)$ | $(4,1)$ | $(7,2)$ | $(5,1)$ | $(9,2)$ |
|---|---|---|---|---|---|---|---|---|
| Monomios | 500 | 1.080 | 6.050 | 1.960 | 3.200 | 20.250 | 4.860 | 31.790 |

La revisora no probó en general que las unidades de la cara den pureza. Los ideales 3D lo confirman en este espacio y en el de la §7.

### 3.6 La familia del Lema H0

[familia.py](revision_segmentos/familia.py) recorre $n \le 12$ y $m \le 15$ impar. Pide el modelo por punto, $H = 0$, $\Delta = 0$ y $p(f-1) + \varepsilon < C \le pf + \varepsilon$. Halla 13 vectores:

| Vector | DS′ | Marco $7/2$ con $(n-3,0,0)$ | Marco $7/2$ con la cara $z = 0$ |
|---|---|---|---|
| $(5,11,0,10,0,5)$ | no | no (z3 y HiGHS) | hay |
| $(7,11,0,14,0,7)$ | no | no (z3 y HiGHS) | hay |
| $(7,13,0,17,1,7)$ | no | no (z3 y HiGHS) | hay |
| $(7,15,0,20,2,7)$ | no | — | — |
| $(7,15,0,21,0,7)$ | no | — | — |
| $(9,11,0,18,0,9)$ | no | no (HiGHS) | hay |
| $(9,13,0,22,1,9)$ | no | — | — |
| $(9,15,0,26,2,9)$ | no | — | — |
| $(9,15,0,27,0,9)$ | no | — | — |
| $(11,11,0,22,0,11)$ | no | — | — |
| $(11,13,0,27,1,11)$ | no | — | — |
| $(11,15,0,32,2,11)$ | no | — | — |
| $(11,15,0,33,0,11)$ | no | — | — |

El Lema H0 cubre todas las filas sin cómputo. El guion "—" marca un caso no probado. Con $(9,11,0,18,0,9)$, z3 no decidió el marco en 300 s. Las cuadrículas con la cara $z = 0$ usan la regla amplia de la última columna. Con $m = 11$ aparece el patrón $(n, 11, 0, 2n, 0, n)$: cada $q$ tiene $k_q = 4$ y $x_q = 1$. Solo $(5,11,0,10,0,5)$ tiene realización conocida.

### 3.7 Comparación con lo esperado

Todo coincide con lo que esperaba la instancia coordinadora:

1. El espacio es lineal y tiene los números del vector.
2. Con $w/a = 7/2$ y $4$ no hay cuadrícula, sin unidades ni con $(n-3,0,0)$.
3. Con $w/a = 3$ y $3/2$ hay cuadrícula, aun sin unidades.
4. Con unidades de $G_T^0$ en la última columna hay cuadrícula, con $7/2$ y $4$.
5. DS′ no tiene solución.

Dos resultados van más allá del pedido. La cara $z = 0$ de $G_Q^0$ da una cuadrícula válida para todo $w \ge a$. El Lema H0 explica el fallo y da la familia de la §3.6.

## 4. Lo que la revisión comprobó

Todas las cifras salen de los registros de [revision_segmentos/](revision_segmentos/).

**Teorema S** ([teorema_s.py](revision_segmentos/teorema_s.py)).

- z3 buscó una solución de DS′ que rompa alguna regla. No la halló en 108 tableros, con $2 \le n \le 10$ y $2 \le m \le 13$.
- Otra búsqueda pidió solapes inconsistentes en el constructor. Tampoco los halló en esos tableros.
- Controles negativos en nueve tableros, de $2 \times 5$ a $7 \times 9$. Quitar una condición de DS′ abre una violación. La excepción es "el colgante exige $t_k = 0$" (O6).
  - Sin la regla de enfrentamiento: monotonía horizontal, tablero $2 \times 5$.
  - Sin la regla de la última columna: borde de columna, $2 \times 5$.
  - Sin $s_{p-1} \ge 2$ con colgante y es: pureza, $3 \times 6$.
  - Sin la fila que pierde ew: pureza, $3 \times 6$.
  - Sin "$L_{p-1}$ termina en $S$" para es: pureza, $3 \times 6$.
  - Sin "$L_{p-1}$ termina en $H$" para ew: pureza, $3 \times 6$.
  - Sin la unidad de $G_Q^0$: pureza, $3 \times 6$.
- Hubo 3.000 soluciones al azar con rasgos pedidos. Todas pasaron constructor, cruce con z3 y verificador para todo $w \ge a$. La tabla cuenta las soluciones con cada rasgo.

| Rasgo | Soluciones |
|---|---|
| colgante | 2.242 |
| colgante con ceros sueltos | 1.238 |
| colgante con verticales | 1.255 |
| colgante en la columna libre | 325 |
| es | 701 |
| es con colgante | 276 |
| ew | 430 |
| ew que pierde fila | 246 |
| salto de ternas | 2.721 |
| $t_k = 1$ con $S$ | 1.033 |
| unidad de $G_Q^0$ | 1.131 |

**Observación del Teorema I** ([obs_teoI.py](revision_segmentos/obs_teoI.py)). Hubo 1.219.560 casos de 241.530 vectores, con $n \le 10$ y $m \le 12$. La traducción a DS′ dio la misma cuadrícula, la regla de enfrentamiento y las cuentas. z3 aceptó 300 casos con las incógnitas fijas. Hubo salto de ternas en 501.020 casos y ew en 1.160.

**Cobertura** ([cobertura.py](revision_segmentos/cobertura.py)). Cada solución se construyó, se cruzó con z3 y se verificó para todo $w \ge a$.

| Rango | Holgura | Vectores | Probados | Resueltos por DS′ |
|---|---|---|---|---|
| $2 \le n \le 5$, $3 \le m \le 9$ | toda | 8.511 | 8.511 | 8.511 |
| $n = 6$, $3 \le m \le 9$ | toda | 12.603 | 2.000 al azar | 2.000 |
| $2 \le n \le 4$, $3 \le m \le 10$ | $\le 1$ | 657 | 657 | 657 |
| $6 \le n \le 8$, $3 \le m \le 10$ | $\le 1$ | 11.244 | 2.500 al azar | 2.500 |
| $n = 5$, $3 \le m \le 11$ | $\le 1$ | 1.828 | 1.828 | 1.827 |
| $n = 3$, $3 \le m \le 14$ | $\le 1$ | 327 | 327 | 327 |

Los conteos 8.511 y 13.193 de la §4 coinciden con los de la revisora. La primera fila de la §4 quedó probada entera. De su tercera fila falta solo parte de $6 \le n \le 8$. El único fallo es $(5,11,0,10,0,5)$, fuera de los rangos de la §4.

**Espacios de la §5 y la §7** ([espacios.py](revision_segmentos/espacios.py)).

- §5: cada par está en una sola recta. Hay 31 rectas. Doce tienen cuatro puntos: nueve $(1,3)$ y tres $(2,2)$. El vector cumple el modelo por punto con holgura 1. El patrón de la nota vale para todo $w \ge a$.
- §7: cada par está en una sola recta. Hay 75 rectas. Hay 23 de cuatro puntos: una $(1,3)$ y 22 $(2,2)$. $Q$ es uniforme. El vector cumple el modelo por punto con holgura 8.

**Ideales 3D** ([ideales.py](revision_segmentos/ideales.py)). Pasaron 47 ideales con 372.350 monomios, sin fallas. Casos:

- la §7 con la cara $z = 0$;
- la §5 con DS′ y con el patrón de la nota;
- la estrella de Möbius–Kantor con es y colgantes;
- ocho espacios al azar.

Cada espacio al azar fuerza uno o dos rasgos. Los rasgos son ew, es, colgante en la columna libre y salto. También son ceros sueltos sobre el colgante y ew que pierde fila. Con los 20 de la §3 suman 67 ideales y 536.420 monomios. El control mira grado, cierre por divisores, pureza y serie exacta por incidencias.

**Proposición E** ([prop_e.py](revision_segmentos/prop_e.py)). z3 propio, 384 corridas:

- $w/a = 7/2$ en tableros con $nm \le 64$: 248 corridas. El tope se alcanza y el tope $+1$ no. Para $n$ impar, el tope con unidad no se alcanza sin ella.
- $w/a = 13/4$, $4$ y pesos juntos: 72 corridas con tope $+1$, todas insatisfacibles.
- Validez para todo $w \ge a$: 24 corridas. El tope se alcanza y el tope $+1$ no.
- Sin el borde de la última columna: 10 corridas con tope $+1$, todas insatisfacibles.
- Con $w \le 3a$: 30 corridas sin expectativa. El tope cae en 13 (O7).

**Los 14 vectores de la §5** ([catorce.py](revision_segmentos/catorce.py)).

- DS′ los resuelve, con constructor, cruce con z3 y verificador.
- Sin colgantes, DS′ resuelve solo $(5,10,1,1,4,12)$.
- Una lectura propia de DS falla en los 14. Resuelve 300 de 300 vectores al azar del resto. El resto suma 13.179, como en la nota.
- Un SAT propio muestra que $(4,6,0,5,0,1)$ y $(4,7,0,3,0,5)$ no son realizables. Coincide con la nota. Los otros doce quedaron sin decidir en 120 s cada uno.

**Lecturas sin objeciones.**

- El criterio del cono de la §1.
- Los dos casos que fallan en la monotonía horizontal.
- Las cuentas de la §2 y la regla de la última columna.
- Cada caso de la prueba del Teorema S, salvo O6.
- Los pasos 1 a 6 de la Proposición E, salvo O7.
- La relación entre DS′ y el tope (línea 155).
- La lista de los 14 vectores y el espacio de la §5.

## 5. Límites de la revisión

- La revisora construyó $G_Q^0$ y $G_T^0$ con z3, no con D′. No verificó la cara de COLORES.md en sus ideales.
- El modelo de DS′ es su lectura de la §2. Los controles negativos muestran que cada condición pesa.
- La lectura de DS es una interpretación de la §5. Coincide con las cifras de la nota.
- Las filas con $n = 6$ y $6 \le n \le 8$ se probaron por muestra. La fila $9 \le n \le 10$ no se probó.
- El SAT de realizabilidad es débil. No halló en 120 s el espacio conocido de la §5.
- La pureza con unidades de la cara $z = 0$ no tiene prueba general. Los ideales 3D la confirman en dos espacios.
- De la familia de la §3.6, solo $(5,11,0,10,0,5)$ tiene realización conocida.
- El cómputo total fue de unas dos horas de CPU.

## 6. Reproducción

Los programas usan Python 3, z3, NumPy y SciPy. Ejecutá desde [revision_segmentos/](revision_segmentos/):

```
zsh final_checks.sh
```

El guion corre todos los controles en serie, en unos 90 minutos. Cada programa tiene su propio tope de tiempo con `signal.alarm`. Los registros `cob_n5_p0` y `cob_n5_p1` son la primera fila de cobertura, corrida en dos partes.

| Programa | Control | Registro |
|---|---|---|
| `lib_seg.py` | Biblioteca: modelo z3 de DS′, constructor, verificador y modelo por punto | — |
| `teorema_s.py` | Teorema S: violaciones, controles negativos y soluciones al azar | `teorema_s.log` |
| `obs_teoI.py` | Observación de la §2 sobre el Teorema I | `obs_teoI.log` |
| `cobertura.py` | Cobertura por rangos | `cob_*.log`, `cob_*.jsonl` |
| `espacios.py` | Espacios de la §5 y la §7; cuadrícula de E2 | `espacios.log` |
| `ideales.py` | Ideales 3D completos | `ideales.log` |
| `prop_e.py` | Proposición E | `prop_e.log`, `prop_e.jsonl` |
| `catorce.py` | Los 14 vectores de la §5 | `catorce.log` |
| `exceso.py` | Observación O1 | `exceso.log` |
| `contra_5_11.py` | §3: espacio, marco con z3, DS′ e ideales 3D | `contra_5_11.log`, `contra_5_11.jsonl` |
| `contra_5_11_milp.py` | §3: marco con programación lineal entera | `contra_5_11_milp.log` |
| `familia.py` | §3.6: familia del Lema H0 | `familia.log`, `familia.jsonl` |
| `final_checks.sh` | Corre todo en serie | — |
