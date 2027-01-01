# Bandas y la cara $z = 0$ para cuadrados y rectas (1,3)

8 de diciembre de 2026. Claude Opus 5.5, a pedido de Alan Daitch. Ningún humano revisó este texto.

Otra instancia revisó esta nota: [REVISION_BANDAS.md](REVISION_BANDAS.md). Esta versión aplica sus correcciones.

## Resultados

Seguimos el punto 1a con la notación de [SEGMENTOS.md](SEGMENTOS.md). Allí el Lema DS′ resultó falso para $n$ impar. Esta nota agrega unidades y una familia nueva.

- **Lema F.** Sea $Q$ simple de rango tres, con $n \ge 3$. Sea $e \in Q$ un punto fuera de toda recta con tres o más puntos de $Q$. Entonces algún $G_Q^0$ puro con la serie de $Q$ contiene la cara $F$ (§1, §2).
- **Conjetura F′.** Todo $Q$ simple de rango tres admite ese $G_Q^0$. Fuera del casi lápiz, equivale a que una serie $h'$ sea O-sucesión pura. z3 la comprobó en 165 espacios sin punto bueno. La revisión la comprobó en todo perfil con $n \le 17$ (§3).
- **Teorema S″.** La familia DS″ agrega a DS′ bandas al pie de las columnas $R_k$. Cada banda pide unidades de la cara $F$. Si $G_Q^0$ contiene sus unidades, toda solución de DS″ da una cuadrícula válida. Vale para todo $w \ge a$. Sea una solución de DS″ con $C \ge 1$ y $V_3 \ge 1$. Si $Q$ tiene un punto bueno, vale Stanley por el Lema F (§4, §5).
- **Cobertura.** DS″ resuelve los 13 vectores de la familia del Lema H0 y el exceso $(9,11,0,22,0,1)$. Con holgura $\le 1$, DS″ resuelve todo vector con $n = 5$ y $m \le 15$, o $n = 7$ y $m \le 13$. DS′ falla también fuera de esa familia, por ejemplo en $(7,11,1,15,0,5)$ (§6).
- **Lo que falta.** Probar que DS″ siempre tiene solución con $n$ impar. Probar la Conjetura F′. Para Stanley no hace falta: [UNIDADES.md](UNIDADES.md) da las unidades de $U$ sin ella (§7).

## 1. Unidades y la cara $F$

La pieza $G_Q + A e_z$ está debajo de la fila $m - 1$. Sea una $w$ en $(j, m-1)$ con $j \le n - 3$. Su esquina es $((j+1)w - 1, (n-2-j)w - 1, A - 1)$. Tiene tres sucesores posibles:

- a la derecha, si $d_{j+1, m-1} = 0$;
- hacia arriba en $y$, nunca: sale de la celda;
- en $G_Q + A e_z$, si y solo si $(j, n-3-j, 0) \in G_Q^0$.

Llamamos **unidad de la columna $j$** al punto $(j, n-3-j, 0)$. La unidad de la columna $n - 3$ es la unidad $(n-3,0,0)$ de SEGMENTOS. El Lema 4 de [TRES_MAS_UNO.md](TRES_MAS_UNO.md) la da si $\operatorname{rk}(Q) = 3$. Las unidades son los puntos de grado $n - 3$ de la cara $z = 0$. Llamamos **cara $F$** al ideal que generan:
$$F = \{(x, y, 0) : x + y \le n - 3\}.$$

**Serie de $Q$.** Sea $h$ la serie del dual de $Q$, de rango $n - 3$. Por la §4 de [D′](../../continuacion-2026-11-27/informe.md),
$$h_i = \binom{i+2}{2} - \sum_{\ell} \binom{i + s_\ell - n + 2}{2}, \qquad 0 \le i \le n - 3.$$
La suma recorre las rectas $\ell$ de $Q$ con $s_\ell \ge 3$ puntos de $Q$. Tomamos $\binom{x}{2} = 0$ si $x < 2$.

## 2. Lema F

Un punto $e \in Q$ es **bueno** si ninguna recta por $e$ tiene tres puntos de $Q$.

**Lema F.** Sea $Q$ simple de rango tres sobre $n \ge 3$ puntos, con un punto bueno $e$. Entonces existe un ideal puro $G_Q^0$ con la serie de $Q$ que contiene $F$.

*Prueba.* Sea $M$ el matroide de $Q$ y $N = M^*$, de rango $n - 3$.

*Caso 1: $Q - e$ es colineal.* Entonces $e$ está en toda base de $M$. Luego $e$ es un lazo de $N$, y $N$ tiene el vector de $N - e = (M/e)^*$. Como $e$ es bueno, $M/e$ es $U_{2,n-1}$. Su dual es $U_{n-3,n-1}$, con $h_i = i + 1$. Esa es la serie de $F$. Ponemos $G_Q^0 = F$.

*Caso 2: $Q - e$ tiene rango tres.* Entonces $e$ no es lazo ni colazo de $N$. El borrado y la contracción dan
$$h_i(N) = h_i(N - e) + h_{i-1}(N / e).$$
Vale $N - e = (M/e)^*$, con $h_i = i + 1$ como en el caso 1. Vale $N / e = (M - e)^*$. El Teorema A de D′ da un ideal puro $G'$ para $Q - e$. Tiene grado $n - 4$. Ponemos
$$G_Q^0 = F \cup (G' + e_z).$$

Es un ideal. Sea $(x, y, z) \in G' + e_z$. Bajar $x$ o $y$ queda en $G' + e_z$, pues $G'$ es ideal. Bajar $z$ da $(x, y, z - 1)$. Si $z \ge 2$, está en $G' + e_z$. Si $z = 1$, está en $F$, pues $x + y \le n - 4$.

Es puro. Los maximales de $F$ tienen grado $n - 3$. Sea $u$ maximal en $G' + e_z$. Entonces $u - e_z$ es maximal en $G'$, de grado $n - 4$. Así $u$ tiene grado $n - 3$.

Cuenta bien. En grado $i$ hay $i + 1$ puntos de $F$ y $h_{i-1}(N/e)$ puntos de $G' + e_z$. La suma es $h_i(N)$. $\square$

**Control.** [segmentos/cara.py](segmentos/cara.py) compara la identidad con el conteo directo de generadores. Pasó en 699 puntos buenos de 800 espacios al azar con $n \le 9$. El mismo programa compara la fórmula de $h_i$ con ese conteo.

## 3. Conjetura F′

**Actualización de Codex del 13 de diciembre.** La [prueba de F′ para todo tamaño](CARA_COMPLETA.md) usa cómputo en el tramo finito. [Revisión](REVISION_CARA_COMPLETA.md). Ningún humano revisó este texto. El estado que sigue es histórico.

**Equivalencia.** Sea $G_Q^0$ puro con la serie de $Q$. Contiene $F$ si y solo si $G_Q^0 = F \cup (G' + e_z)$, con $G'$ puro de grado $n - 4$ y serie
$$h'_i = h_{i+1} - (i + 2) = \binom{i+2}{2} - \sum_{\ell} \binom{i + s_\ell - n + 3}{2}, \qquad 0 \le i \le n - 4.$$
En efecto, $F \cup (G' + e_z)$ es un ideal para todo ideal $G'$ de grado $\le n - 4$. Un maximal de $G'$ da un maximal de $G_Q^0$. Un maximal de $G_Q^0$ con $z \ge 1$ da un maximal de $G'$. La equivalencia vale también con $G'$ vacío. La serie $h'$ coincide con la fórmula de la §1 para $n - 1$ puntos. Esos puntos pueden no existir. Con un punto bueno, $h'$ es la serie de $Q - e$.

**Casi lápiz.** Son $n - 1$ puntos en una recta y un punto fuera. Allí $h' = 0$ y $G_Q^0 = F$. Es el único caso con $h'_0 = 0$. En efecto, $h'_0 = 1 - r$, donde $r$ cuenta las rectas de $n - 1$ puntos.

**Conjetura F′.** Sea $Q$ simple de rango tres sobre $n \ge 3$ puntos, no casi lápiz. Entonces $h'$ es una O-sucesión pura.

**Evidencia.** z3 busca un ideal puro con la serie de $Q$ y con $F$ ([segmentos/cara.py](segmentos/cara.py)). Lo halló en cinco espacios sin punto bueno. Son Fano, $\mathrm{AG}(2,3)$, Pappus, Möbius–Kantor $8_3$ y Desargues. También en 160 espacios al azar sin punto bueno, con $6 \le n \le 11$. La serie $h'$ depende solo de $n$ y de los tamaños de las rectas largas. Esos espacios dan 109 perfiles distintos. La revisión recorrió los 24.505 perfiles posibles con $n \le 17$. Todos dan una O-sucesión pura, salvo el casi lápiz. Un control negativo de la revisión toma la serie $(1,3,6,10,7)$. Admite un ideal puro, pero ninguno con $F$: $h' = (1,3,6,2)$ no es O-sucesión pura. El conteo solo no lo excluye.

**Obstáculo (sin prueba).** El ideal de D′ apila pisos en escalera. D′, §4, define piso y ladrillo. Creemos que solo el primer piso puede contener la cara $F$. No lo probamos. En Fano eso pediría ladrillos de tamaño 2 en los pisos 2 a 4. Allí $W_s = n - s$ vale 5, 4 y 3. Los valores 5 y 3 son impares: no se cubren con ladrillos de tamaño 2. Los ideales que halló z3 no son de pisos.

## 4. La familia DS″

Partimos de DS′ (SEGMENTOS, §2). Para cada par $k$ agregamos una variable $b_k \in \{0, 1\}$.

**Banda.** Con $b_k = 1$, las filas $m - 2$ y $m - 1$ de $R_k$ pasan de $(a, 0)$ a $(w + a, w)$. La banda exige que $L_k$ termine en $S$: $s_k \ge 1$ y $h_k = t_k$. Con colgante en el par exigimos $s_k \ge 2$. Así la $2a$ del colgante no queda sobre la $w + a$ de la banda. Esta banda no es la banda de ternas de SEGMENTOS, §7. La columna a la derecha de $R_k$ termina de uno de tres modos:

1. una $S$ al pie de $L_{k+1}$;
2. $L_{k+1}$ sin segmento, con su zona terminada en $(a, 0)$;
3. la columna libre $n - 1$, con $(a, 0)$ en las filas $m - 2$ y $m - 1$. Es el caso $k = p - 1$ con $n$ impar.

Con $n$ par vale $b_{p-1} = 0$, pues $R_{p-1}$ es la última columna. La banda del par $p - 1$ con $n$ impar es la cadena es de DS′. El arreglo ew no convive con esa banda: pide que $L_{p-1}$ termine en $H$.

**Unidades.** Cada banda pide la unidad de la columna $2k$. Con el modo 1 pide también la de la columna $2k + 1$. El arreglo ew pide la de la columna $n - 3$. Llamamos $U$ al conjunto de columnas pedidas.

**Conteo.** Cada banda suma un cuadrado. Pierde el $a$ del frente de la $S$ de abajo de $L_k$. El modo 3 pone un $a$ en la columna libre. Queda
$$\sum_k s_k + \sum_k b_k = C, \qquad \sum_j v_j = V + \sum_k g_k + g_\ell + 2 \sum_k b_k - [\varepsilon = 1,\ b_{p-1} = 1].$$
Las demás ecuaciones y la regla de enfrentamiento siguen como en DS′.

## 5. Teorema S″

**Teorema S″.** Sea una solución de DS″ con conjunto de unidades $U$. Sea $G_Q^0$ un ideal puro con la serie de $Q$. Supongamos que contiene la unidad de cada columna de $U$. Entonces la cuadrícula cumple las reglas de SEGMENTOS, §1, para todo $w \ge a$. Si además $C \ge 1$ y $V_3 \ge 1$, vale Stanley.

*Prueba.* Fuera de las bandas y de su entorno, la prueba del Teorema S no cambia. Revisamos las celdas nuevas.

**Cota $d \le b$.** La banda está en una columna $\le n - 2$. Su $w + a$ está en la fila $m - 2$, de base $\ge w + a$. Su $w$ está en la fila $m - 1$, de base $\ge w$.

**Monotonía vertical.** Arriba de la banda hay un $0$. Con $s_k \ge 2$ es el $0$ del frente de otra $S$. Si no, es el último $0$ de la zona de $R_k$: no hay colgante. Un $0$ cumple la regla. Dentro de la banda, $w + a$ arriba de $w$ salta $a$.

**Monotonía horizontal.** A la izquierda de la banda está la $S$ de $L_k$: saltos $0$. A la derecha, la fila $m - 2$ tiene $w + a$ o $a$: salto $\le w$. La fila $m - 1$ tiene $w$ o $0$.

**Pureza.** La $w + a$ de la banda tiene $w$ abajo. Con colgante, $s_k \ge 2$ deja el $a$ del frente bajo su $2a$. La $w + a$ de $L_k$ en la fila $m - 2$ también. La $w$ de $L_k$ en la fila $m - 1$ enfrenta la $w$ de la banda. La cubre la unidad de la columna $2k$. La $w$ de la banda enfrenta $0$ en los modos 2 y 3. En el modo 1 enfrenta una $w$: la cubre la unidad de la columna $2k + 1$. En el modo 3, la $w$ de $(n-2, m-1)$ tiene base $w$: está vacía. El $a$ de los modos 2 y 3 tiene $0$ abajo.

**Bordes.** La fila $m - 1$ tiene rebajas $\le w$. La columna libre recibe solo $(a, 0)$ al pie, como en la cadena es.

**Regla de enfrentamiento.** Ninguna celda de la banda es $2a$. A su izquierda está la $S$ de $L_k$, sin $2a$. En el modo 2 puede haber una terna al pie de $L_{k+1}$. Su $2a$ está en la fila $m - 3$ y la cubre la regla general.

**Stanley.** El conteo da $\mathcal{M}$. El resto sigue al Teorema S. $\square$

**Corolario.** Sea una solución de DS″ con $C \ge 1$ y $V_3 \ge 1$. Si $Q$ tiene un punto bueno, vale Stanley por el Lema F. Con la Conjetura F′, vale Stanley para toda solución de DS″ con $C \ge 1$ y $V_3 \ge 1$.

**Observación.** Con $U \subseteq \{n - 3\}$, DS″ no amplía DS′. Una banda del par $k \le p - 2$ pide la unidad $2k \ne n - 3$. Solo queda la banda del par $p - 1$ con $n$ impar. Esa banda es la cadena es. Ese caso es el Teorema S de SEGMENTOS.

**Ejemplos.** La familia del Lema H0 tiene solución de DS″. Este es el patrón de $(5,11,0,10,0,5)$, con $U = \{0, 1, 2\}$:

```
2A 2A 2A 2A 2A
 A  A  A  A  A
 0  0  0  0  0
WA  A WA  A  A
 W  0  W  0  0
WA  A WA  A  A
 W  0  W  0  0
WA  A WA  A  A
 W  0  W  0  0
WA WA WA WA  A
 W  W  W  W  0
```

La banda del par 0 enfrenta la $S$ de $L_1$ (modo 1). La banda del par 1 es la cadena es (modo 3). En toda realización de este vector $Q$ es uniforme (REVISION_SEGMENTOS, §3.5). Todo punto es bueno.

## 6. Cobertura

**Familia del Lema H0.** [segmentos/bandas.py](segmentos/bandas.py) resuelve con DS″ los 13 vectores de REVISION_SEGMENTOS, §3.6. Resuelve también el exceso $(9,11,0,22,0,1)$ de SEGMENTOS, §7. Cada cuadrícula pasó el verificador de reglas para todo $w \ge a$, con su conjunto $U$. La tabla muestra algunas soluciones que halló z3:

| Vector | $U$ | Bandas |
|---|---|---|
| $(5,11,0,10,0,5)$ | $\{0,1,2\}$ | pares 0 y 1 |
| $(7,11,0,14,0,7)$ | $\{2,3,4\}$ | pares 1 y 2 |
| $(9,11,0,18,0,9)$ | $\{0,\dots,5\}$ | pares 0, 1 y 2 |
| $(9,11,0,22,0,1)$ | $\{0,\dots,6\}$ | los cuatro pares |
| $(11,11,0,22,0,11)$ | $\{0,1,2,3,6,7\}$ | pares 0, 1 y 3 |

**Rangos.** El programa recorre el modelo por punto con $C \ge 1$ y $V_3 \ge 1$. Prueba primero DS′ y, si falla, DS″. Tomamos holgura $\le 1$. La revisión midió aparte otro rango con su propio programa (REVISION_BANDAS, §3.5).

| Rango | Fuente | Vectores | DS′ | Solo DS″ | Sin solución |
|---|---|---|---|---|---|
| $n = 5$, $m \le 15$ | esta nota | 4.919 | 4.918 | 1 | 0 |
| $n = 7$, $m \le 10$ | esta nota | 3.671 | 3.671 | 0 | 0 |
| $n = 9$, $m \le 10$ | esta nota | 5.920 | 5.920 | 0 | 0 |
| $n = 5$, $m \le 15$ | revisión | 4.919 | 4.918 | 1 | 0 |
| $n = 7$, $m \le 13$ | revisión | 11.843 | 11.839 | 4 | 0 |
| $n = 9$, $m \le 13$ | revisión, 1.200 al azar | 1.200 | 1.199 | 1 | 0 |

El programa del repositorio reproduce las filas de $n = 5$ con $m \le 11$ ([log](segmentos/bandas_cobertura_n5_m11.log)). Las demás filas de esta nota salen de la versión de trabajo del mismo modelo ([n = 5, 7](segmentos/bandas_cobertura_n5_n7_trabajo.log), [n = 9](segmentos/bandas_cobertura_n9_trabajo.log)).

Piden DS″ seis vectores: $(5,11,0,10,0,5)$, $(7,11,0,14,0,7)$, $(7,13,0,17,1,7)$, $(7,11,1,15,0,5)$, $(7,13,0,18,0,6)$ y $(9,11,2,20,0,5)$. Los tres últimos no son de la familia del Lema H0. Los seis piden $|U| \ge 3$.

## 7. Lo que falta

- **Existencia de soluciones de DS″ con $n$ impar.** La cobertura no prueba el caso general. Los Teoremas R y R′ desarrollan una idea: la columna libre lleva ternas y verticales, y los otros $n - 1$ puntos siguen el caso par ([TEOREMA_R.md](TEOREMA_R.md), [TEOREMA_R_PRIMA.md](TEOREMA_R_PRIMA.md)). Fallan cuando la columna libre no absorbe bastante. Allí hacen falta la cadena es, el arreglo ew o las bandas. En los rangos medidos, solo cuatro vectores piden bandas. Los Teoremas R-es y R-ew prueban la parte de la cadena es y el arreglo ew para la holgura $\le 1$ medida ([TEOREMA_R_ES.md](TEOREMA_R_ES.md)). Quedan 39 vectores saturados: 35 con solución de DS′ y los cuatro de las bandas. El Teorema R-sat cubre los 35 ([TEOREMA_R_SAT.md](TEOREMA_R_SAT.md)). Hasta $n = 13$, el residuo total tiene 36 vectores sin solución de DS′: 30 con $\delta \ge 0$ y 6 de exceso. Todos piden bandas, y DS″ los resuelve.
- **Unidades sin punto bueno.** [UNIDADES.md](UNIDADES.md) las da sin la Conjetura F′. La conjetura sigue abierta.
- **$n$ par con $H + V \ge 1$.** Lo cierra el Teorema P+ ([TEOREMA_P_MAS.md](TEOREMA_P_MAS.md)).

## 8. Reproducción

Desde `segmentos/`, con Python 3 y z3:

```
python3 bandas.py ejemplos                      # familia del Lema H0 y el exceso
python3 bandas.py cobertura 40000 5,7 3 15 1    # n = 5, 7; m <= 15; holgura <= 1
python3 bandas.py cobertura 40000 9 3 13 1      # n = 9; m <= 13; holgura <= 1
python3 cara.py lema 1                          # identidad del Lema F (también con 2)
python3 cara.py clasicos                        # cinco espacios sin punto bueno
python3 cara.py azar 7 60                       # espacios al azar sin punto bueno
python3 cara.py azar 8 100
```
