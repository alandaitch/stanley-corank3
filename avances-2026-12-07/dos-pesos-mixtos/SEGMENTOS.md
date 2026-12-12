# Disposición con segmentos para cuadrados y rectas (1,3)

8 de diciembre de 2026. Claude Opus 5.5, a pedido de Alan Daitch. Ningún humano revisó este texto. Una instancia independiente lo revisó: [REVISION_SEGMENTOS.md](REVISION_SEGMENTOS.md). Otra revisó el Teorema P: [REVISION_TEOREMA_P.md](REVISION_TEOREMA_P.md).

## Resultados

Seguimos el punto 1a: rectas mixtas $(1,3)$, $(2,2)$, $(2,1)$ y $(1,2)$, con $w \ge a$. La notación es la de [CUADRADOS_UNO_TRES.md](CUADRADOS_UNO_TRES.md). Allí el Teorema I cubre $K \ge C$. Esta nota ataca $K < C$.

- **Teorema S (validez).** Definimos una familia de cuadrículas: la disposición con segmentos DS′ (§2). Toda solución de DS′ da una cuadrícula válida para todo $w \ge a$. Si además $C \ge 1$ y $V_3 \ge 1$, vale Stanley para la configuración (§3).
- **Cobertura.** Tomamos los vectores del modelo por punto con $C \ge 1$ y $V_3 \ge 1$. DS′ resuelve todos los de los rangos completos de la §4. Esto incluye todo vector con $n \le 5$, $m \le 9$ y cualquier holgura. El modelo por punto contiene a todos los vectores realizables.
- **Intento fallido.** La primera versión, DS, alineaba las ternas desde la fila $0$. Falla en 14 vectores. Uno es realizable: $(n,m,H,C,V,V_3) = (4,10,0,3,0,9)$ (§5).
- **Proposición E (tope de cuadrados).** Sea $w > 3a$, sin unidades de $G_T^0$. La sola unidad de $G_Q^0$ es $(n-3,0,0)$. Entonces toda cuadrícula cumple $C \le \lfloor n/2 \rfloor \lfloor m/2 \rfloor + (n \bmod 2)$. El sumando $n \bmod 2$ exige esa unidad (§6).
- **Exceso realizable.** El vector $(9,11,0,22,0,1)$ es realizable y supera ese tope (§7). Su $Q$ no tiene rectas de tres puntos. Entonces la cara $z = 0$ de $G_Q^0$ da más unidades. Con ellas la revisión halló una cuadrícula válida para todo $w \ge a$.
- **Teorema P.** Sea $n$ par, sin rectas $(2,1)$ ni $(1,2)$. Entonces DS′ resuelve todo vector del modelo por punto con $C \ge 1$ y $V_3 \ge 1$. Corolario: vale Stanley en ese caso, para todo $w \ge a$ (§8).
- **Contraejemplo.** El Lema DS′ de la versión anterior es falso para $n$ impar. El vector $(5,11,0,10,0,5)$ es realizable y no tiene exceso. Para $w > 3a$ no tiene cuadrícula con la sola unidad $(n-3,0,0)$ (§10).
- **Lo que falta.** Para $n$ impar, [BANDAS.md](BANDAS.md) usa unidades de la cara $F$ de $G_Q^0$. Falta probar que DS″ siempre tiene solución. Para $n$ par, el Teorema P+ cubre las rectas $(2,1)$ y $(1,2)$ ([TEOREMA_P_MAS.md](TEOREMA_P_MAS.md)).

## 1. Reglas que usamos

Usamos el marco de [CUADRADOS_UNO_TRES.md](CUADRADOS_UNO_TRES.md), §1. Las rebajas son $0$, $a$, $2a$, $w$ y $w + a$. Cada regla es lineal en $(w, a)$. Vale para todo $w \ge a$ si vale en todo ese cono. Para $\alpha w + \beta a \le 0$ esto equivale a $\alpha \le 0$ y $\alpha + \beta \le 0$.

Monotonía horizontal: $d_{j,i} - d_{j+1,i} \le w$. Para todo $w \ge a$ solo fallan dos casos: $2a$ frente a $0$, y $w + a$ frente a $0$. Monotonía vertical: $d_{j,i} - d_{j,i+1} \le a$. Pureza: una celda con $d > 0$ y $h > 0$ pide $d_{j+1,i} = d - w$ o $d_{j,i+1} = d - a$.

Bordes. La fila $m - 1$ lleva rebajas $\le w$. La columna $n - 1$ lleva rebajas $\le a$, salvo $2a$ en las filas $3b$. Allí $b$ es menor que la cantidad de ternas de esa columna. Sea una $w$ en $(n-3, m-1)$ con $w$ a su derecha. Es pura con la unidad $(n-3,0,0)$ de $G_Q^0$. El Lema 4 da esa unidad si $\operatorname{rk}(Q) = 3$.

## 2. La familia DS′

Ponemos $p = \lfloor n/2 \rfloor$ y $\varepsilon = n \bmod 2$. El par $k$ forma las columnas $L_k = 2k$ y $R_k = 2k + 1$, con $0 \le k < p$. Si $\varepsilon = 1$, la columna $n - 1$ es libre.

**Segmento.** Al pie de $L_k$ ponemos la palabra $[H]^{t_k}\, S^{s_k}\, H^{h_k - t_k}$, leída de arriba abajo. Una $S$ ocupa dos filas con rebajas $(w + a, w)$. Una $H$ ocupa una fila con rebaja $w$. El largo es $\ell_k = 2 s_k + h_k \le m$. Vale $t_k \in \{0, 1\}$ y $t_k \le h_k$.

**Frente.** Ocupa las filas del segmento en $R_k$. Lleva $(a, 0)$ junto a cada $S$ y $0$ junto a cada $H$.

**Zona libre.** Son las filas de arriba. Sus alturas son

$$E_{L_k} = m - \ell_k, \qquad E_{R_k} = m - \ell_k + t_k + 2 g_k.$$

- Con $t_k = 1$, la zona de $R_k$ termina en el $0$ junto a la $H$ superior.
- Con $g_k = 1$ hay **colgante**. Exige $t_k = 0$ y $s_k \ge 1$. La condición $t_k = 0$ evita dar dos rebajas a una celda. La zona de $R_k$ baja dos filas. Su última terna termina en el $(a, 0)$ del frente de la $S$ superior.
- Si $\varepsilon = 1$, la columna libre tiene $E_{n-1} = m$, o $m - 2 + 2 g_\ell$ con la cadena es.

**Contenido.** La columna $j$ lleva tres bloques, de arriba abajo. Son $c_j$ ternas $(2a, a, 0)$, $v_j$ verticales $(a, 0)$ y $z_j$ ceros sueltos. Si $\gamma_j = 1$, sigue la terna colgante. Vale $\gamma_{L_k} = 0$, $\gamma_{R_k} = g_k$ y $\gamma_{n-1} = g_\ell$. La altura se llena exacta:

$$3 c_j + 2 v_j + z_j + 3 \gamma_j = E_j.$$

**Cadena es** ($\varepsilon = 1$, par $p - 1$). Exige $s_{p-1} \ge 1$ y $h_{p-1} = t_{p-1}$, es decir, $L_{p-1}$ termina en $S$. Las filas $m - 2$ y $m - 1$ de $R_{p-1}$ pasan de $(a, 0)$ a $(w + a, w)$. La columna libre recibe $(a, 0)$ en esas filas. Con colgante en el mismo par exigimos $s_{p-1} \ge 2$.

**Arreglo ew** ($\varepsilon = 1$). La celda $(n - 2, m - 1)$ pasa de $0$ a $w$. Exige que $L_{p-1}$ termine en $H$. Si $\ell_{p-1} = 1$ y $t_{p-1} = 1$, $R_{p-1}$ pierde la fila extra.

**Conteo.** El colgante usa el $a$ de un frente. La cadena es también deja un $a$ sin frente. Cada uno pide una vertical extra:

$$\sum_k s_k + es = C,\quad \sum_k h_k + ew = H,\quad \sum_j (c_j + \gamma_j) = V_3,\quad \sum_j v_j = V + \sum_k g_k + es + g_\ell.$$

**Regla de enfrentamiento.** Sea una $2a$ en $(j, i)$ con $j < n - 1$. La celda $(j+1, i)$ lleva $a$, $2a$, $w$ o $w + a$.

**Última columna.** Si $\gamma_{n-1} = 1$, exigimos $v_{n-1} = z_{n-1} = 0$. Así sus $2a$ quedan en las filas $3b$ con $b < c_{n-1} + \gamma_{n-1}$.

DS′ es un problema de números en $(n, m, H, C, V, V_3)$. Las incógnitas son $s, h, t, g, c, v, z, \gamma$, $es$, $ew$ y $g_\ell$. La regla de enfrentamiento se escribe fila por fila con esas incógnitas. El programa [segmentos/ds_prima.py](segmentos/ds_prima.py) la resuelve con z3. Luego construye la cuadrícula y la verifica celda por celda.

**Observación.** El Teorema I usa disposiciones del Teorema B con conversiones. Son soluciones de DS′ sin colgante, con $t_k = 1$ en los pares con filas. El orden de $S$ y $H$ dentro del segmento no cambia ninguna regla. El salto de ternas del Teorema B es un caso de la regla de enfrentamiento.

## 3. Teorema S

**Teorema S.** Sea una solución de DS′ para $(n, m, H, C, V, V_3)$. Entonces su cuadrícula cumple, para todo $w \ge a$:

1. $d \le b$ en cada celda;
2. las dos monotonías;
3. la pureza, con la unidad de $G_Q^0$ en $(n-3, m-1)$ si $es + ew = 1$;
4. los bordes de la §1. La última columna tiene $c' = c_{n-1} + \gamma_{n-1}$ ternas.

Si además $C \ge 1$ y $V_3 \ge 1$, vale Stanley para toda configuración con esos números.

*Demostración.* Revisamos cada tipo de celda.

**Cota $d \le b$.** Una terna con $2a$ en la fila $i$ ocupa las filas $i$, $i+1$, $i+2$. Luego $m - 1 - i \ge 2$ y $b \ge 2a$. Una vertical con $a$ en la fila $i$ cumple $i \le m - 2$. Una $w + a$ está en una columna $\le n - 2$ y en una fila $\le m - 2$. Una $w$ está en una columna $\le n - 2$. La cadena es pone $w + a$ en $(n-2, m-2)$, con base $w + a$. El arreglo ew pone $w$ en $(n-2, m-1)$, con base $w$.

**Monotonía vertical.** Cada bloque de la zona libre termina en $0$. Un $0$ arriba de cualquier celda cumple la regla. Dentro de una terna los saltos son $a$ y $a$. Dentro de una vertical el salto es $a$. Dentro de una $S$ el salto es $a$. Una $w$ arriba de $w + a$ baja la rebaja. Una $w$ arriba de otra $w$ salta $0$. En el frente, $a$ arriba de $0$ salta $a$. La terna colgante pone $2a$ arriba del $a$ del frente: salto $a$. En la cadena es, $w + a$ arriba de $w$ salta $a$.

**Monotonía horizontal.** Solo pueden fallar $2a$ y $w + a$. La regla de enfrentamiento cubre cada $2a$. Cada $w + a$ de $L_k$ tiene a su derecha el $a$ del frente. En la cadena es, la $w + a$ de $(n-3, m-2)$ tiene a su derecha otra $w + a$. La $w + a$ de $(n-2, m-2)$ tiene a su derecha el $a$ de la columna libre.

**Pureza.** Una $2a$ tiene $a$ abajo. Todo $a$ de terna, de vertical o de frente tiene $0$ abajo. Una $w + a$ de $L_k$ tiene $a$ a su derecha. En la cadena es, $(n-3, m-2)$ tiene $w$ abajo. La $H$ superior con $t_k = 1$ enfrenta el último cero de la zona de $R_k$. Toda otra $w$ de $L_k$ enfrenta un $0$ del frente. Quedan dos casos. Con es o ew, la celda $(n-3, m-1)$ tiene $w$ a su derecha. La unidad de $G_Q^0$ la cubre. La celda $(n-2, m-1)$ con $w$ tiene base $w$: está vacía.

**Bordes.** La fila $m - 1$ lleva $w$ al pie de los segmentos. El resto de esa fila lleva ceros. Una zona libre que llega a esa fila termina en $0$. En la última columna no hay $w$ ni $w + a$. Sus ternas están arriba y seguidas, y le siguen verticales y ceros. Con colgante en ella no hay verticales ni ceros sueltos. Así sus $2a$ están en las filas $3b$ con $b < c'$.

**Stanley.** Las rebajas forman $\mathcal{M}$ por el conteo. Por el Lema 1 la serie es exacta. Con $C \ge 1$ y $V_3 \ge 1$ vale $\operatorname{rk}(T) = 3$ y $m \ge 4$ ([CUADRADOS_UNO_TRES.md](CUADRADOS_UNO_TRES.md), §2.1, punto 5). Vale $c' \le V_3 \le L_3(T)$ y $3 c' \le m$. El Lema 3 da $G_T^0$ que evita $(0, m-3-3b, 3b)$ para $b < c'$. Si $es + ew = 1$, vale $n \ge 3$ y $\operatorname{rk}(Q) = 3$ por el mismo punto 5. El Lema 4 da entonces $(n - 3, 0, 0) \in G_Q^0$. $\square$

El Teorema S reduce el punto 1a a un problema de números. Ese problema no siempre tiene solución (§10).

## 4. Cobertura computacional

El modelo por punto es el de [CUADRADOS_UNO_TRES.md](CUADRADOS_UNO_TRES.md), §5. Todo vector realizable lo cumple. Recorrimos todos sus vectores con $C \ge 1$ y $V_3 \ge 1$ en cuatro rangos. La holgura es $\Delta = nm - 2H - 4C - 2V - 3V_3$.

| Rango | Holgura | Vectores | Resueltos por DS′ |
|---|---|---|---|
| $2 \le n \le 5$, $3 \le m \le 9$ | toda | 8.511 | 8.511 |
| $n = 6$, $3 \le m \le 9$ | toda | 12.603 | 12.603 |
| $2 \le n \le 8$, $3 \le m \le 10$ | $\Delta \le 1$ | 13.193 | 13.193 |

La revisión agregó $n = 5$, $m \le 11$, $\Delta \le 1$: DS′ resuelve 1.827 de 1.828 vectores. El único fallo es el contraejemplo de la §10. El rango $9 \le n \le 10$, $m \le 11$ quedó sin terminar. Allí falla al menos $(9,11,0,18,0,9)$ (§10).

Cada solución se construyó y se verificó celda por celda para todo $w \ge a$. El verificador es el de [control_cuadrados_uno_tres.py](control_cuadrados_uno_tres.py).

**Ideales 3D.** [segmentos/control_segmentos.py](segmentos/control_segmentos.py) construye el ideal completo sobre espacios lineales concretos. Usa los pesos $(w, a) = (1,1), (2,1), (3,2), (7,2)$. Fuerza, si puede, verticales o ceros sueltos sobre un colgante. Si no puede, fuerza un salto de ternas. Probó 63 espacios. Son el de la §5, la estrella de Möbius–Kantor, su variante y 60 al azar. En 62 aparece uno de los dos rasgos. Pasaron los **252 ideales y 1.400.100 monomios**. El control mira el multiconjunto y el cierre por divisores. Mira también la pureza en grado $M - 3$ y la serie exacta por incidencias.

## 5. Intento fallido: ternas alineadas

La primera versión, DS, ponía todas las ternas desde la fila $0$. Pedía $c_j$ no decreciente en $j$. El colgante no admitía verticales ni ceros sueltos arriba. Está en [segmentos/ds_alineada.py](segmentos/ds_alineada.py).

En $n \le 8$, $m \le 10$ y $\Delta \le 1$ resolvió 13.179 de 13.193 vectores. Fallan estos 14:

$(4,6,0,5,0,1)$, $(4,7,0,3,0,5)$, $(4,10,0,3,0,9)$, $(5,10,1,1,4,12)$, $(6,8,0,8,0,5)$, $(6,8,0,11,0,1)$, $(6,10,0,5,0,13)$, $(6,10,0,8,0,9)$, $(6,10,0,11,0,5)$, $(6,10,0,14,0,1)$, $(8,8,0,12,0,5)$, $(8,8,0,15,0,1)$, $(8,10,0,16,0,5)$, $(8,10,0,19,0,1)$.

z3 muestra que $(4,6,0,5,0,1)$ y $(4,7,0,3,0,5)$ no son realizables ([segmentos/realizable.py](segmentos/realizable.py)). No decidimos otros once. Pero $(4,10,0,3,0,9)$ sí es realizable. Sean $Q = \{q_0, \dots, q_3\}$ y $T = \{a, b, \dots, j\}$. Las rectas de cuatro puntos son

$$\{q_1 q_2 a b\},\ \{q_1 q_3 c d\},\ \{q_2 q_3 e f\},\ \{q_1 e g h\},\ \{q_1 f i j\},\ \{q_2 c g i\},$$
$$\{q_2 d h j\},\ \{q_3 a g j\},\ \{q_3 b h i\},\ \{q_0 g f b\},\ \{q_0 h c a\},\ \{q_0 i e d\}.$$

Ningún par de puntos está en dos de ellas. Las demás rectas tienen dos puntos.

z3 halló cuadrículas válidas para todo $w \ge a$ en los 14 vectores. Todos esos patrones tienen colgantes. En DS′, 13 de los 14 vectores piden colgante; $(5,10,1,1,4,12)$ no. Este es el patrón de $(4,10,0,3,0,9)$:

```
 A  0 2A 2A        columna 0 = L_0: vertical y dos ternas sobre S
 0 2A  A  A        columna 1 = R_0: cero, tres ternas; la última cuelga
2A  A  0  0
 A  0 2A 2A
 0 2A  A  A
2A  A  0  0
 A  0 WA  A
 0 2A  W  0
WA  A WA  A
 W  0  W  0
```

La columna 1 tiene un cero arriba del colgante. La columna 0 lleva la vertical extra. El patrón no sigue el orden de DS′. Es una cuadrícula del marco, no una solución de DS′. DS′ admite el cero sobre el colgante. Además cambia la regla $c_j$ no decreciente por la regla de enfrentamiento. [segmentos/fallas_alineada.py](segmentos/fallas_alineada.py) resuelve los 14 vectores con DS′.

## 6. Proposición E: tope de cuadrados

**Proposición E.** Sea $w > 3a > 0$. Sea una cuadrícula $n \times m$ con rebajas en $\{0, a, 2a, w, w + a\}$. Supongamos que cumple $d \le b$, las monotonías, los bordes y la pureza en toda celda. Solo admitimos una excepción: la unidad de $G_Q^0$ en $(n-3, m-1)$. Entonces la cantidad $C$ de rebajas $w + a$ cumple

$$C \le \lfloor n/2 \rfloor \lfloor m/2 \rfloor + (n \bmod 2).$$

Sin la unidad vale $C \le \lfloor n/2 \rfloor \lfloor m/2 \rfloor$.

*Demostración.* Llamamos alta a una rebaja $w$ o $w + a$.

1. *Segmentos al pie.* Sea alta la celda $(j, i)$ con $i < m - 1$. La monotonía vertical da $d_{j,i+1} \ge w - a > 2a$. Luego $(j, i+1)$ también es alta. Las altas de cada columna forman un segmento final, de largo $\ell_j$.
2. *Bordes.* La última columna no tiene altas: $\ell_{n-1} = 0$. La fila $m - 1$ no tiene $w + a$: cada segmento termina en $w$. El primer dato no necesita el borde. Por el paso 1, una alta de la última columna llegaría a $(n-1, m-1)$. Esa celda tiene base $0$.
3. *Pureza de $w$.* Sea $w$ en $(j, i)$ con $h > 0$. Abajo haría falta $w - a$, que no es una rebaja, pues $2a < w - a < w$. Luego a la derecha hay $0$. Hay dos excepciones. Una es la unidad en $(n-3, m-1)$. La otra es $(n-2, m-1)$: tiene base $w$ y queda vacía.
4. *No hay dos $w + a$ seguidas.* Sean $w + a$ en $(j, i)$ y en $(j, i+1)$. La de arriba no tiene $w$ abajo. Si $(j, i) = (n-2, m-2)$, la de abajo está en la fila $m - 1$: imposible. Luego la de arriba pide $a$ en $(j+1, i)$. Ese $a$ pide $0$ abajo, pues $a - w < 0$. La celda $(j+1, i)$ no es $(n-1, m-2)$, porque la fila $i + 1 = m - 1$ no admite $w + a$. Así $(j+1, i+1)$ vale $0$. Pero la $w + a$ de abajo enfrenta ese $0$: falla la monotonía horizontal. Por 2 y 4, la columna $j$ tiene a lo sumo $\lfloor \ell_j / 2 \rfloor \le \lfloor m/2 \rfloor$ rebajas $w + a$.
5. *Segmentos vecinos.* Sean $j$ y $j + 1$ columnas con segmento. Se solapan en las filas finales. Allí cada $w$ de la columna $j$ enfrenta una alta. Por 3, solo puede ser $(n-3, m-1)$ con la unidad. Toda $w + a$ de la columna $j$ en el solape enfrenta una alta, no un $a$. Necesita $w$ abajo, o estar en $(n-2, m-2)$. Esto último exige $j + 1 = n - 1$, sin segmento. La fila $m - 1$ del solape lleva $w$ en la columna $j$. Luego $j = n - 3$ y se usa la unidad. La fila $m - 2$ admite solo $w + a$ con $w$ abajo. La fila $m - 3$ no admite nada. El solape tiene a lo sumo dos filas.
6. *Conteo.* Sea $A$ el conjunto de columnas con segmento. Está en $\{0, \dots, n-2\}$. No tiene dos columnas vecinas, salvo el par $\{n-3, n-2\}$ con la unidad. En ese par un segmento tiene largo $\le 2$ y aporta a lo sumo una $w + a$. Quitamos esa columna y queda un conjunto $A'$ sin vecinas. En un camino de $n - 1$ vértices, $|A'| \le \lceil (n-1)/2 \rceil = \lfloor n/2 \rfloor$. Si $n$ es impar, sale $C \le \lfloor n/2 \rfloor \lfloor m/2 \rfloor + 1$. Sea $n$ par. El único conjunto sin vecinas de tamaño $p$ son las columnas pares. Con la unidad, $A$ contiene a $n - 3$ y a $n - 2$. Si $A'$ contiene a $n - 3$, no es ese conjunto. Sea $n - 2 \in A'$ con $|A'| = p$. Entonces $n - 4 \in A'$, vecina de $n - 3 \in A$: imposible. En ambos casos $|A'| \le p - 1$. Sale $C \le (p-1)\lfloor m/2 \rfloor + 1 \le p \lfloor m/2 \rfloor$. Sin la unidad, $A$ no tiene vecinas y $C \le p \lfloor m/2 \rfloor$. $\square$

La prueba usa un solo peso $w > 3a$. Vale entonces para cada peso por separado. La hipótesis $w > 3a$ es justa. Con $w = 3a$, la revisión halló un tablero $3 \times 6$ con $C = 4 > 3$ sin la unidad (O7).

**Control z3.** [segmentos/cota_cuadrados.py](segmentos/cota_cuadrados.py) busca patrones con $C$ rebajas de cada tipo $w$, $a$ y $w + a$. Pide validez en dos pesos a la vez: $w/a = 3/2$ y $7/2$. Resultados: $(n,m,C) = (5,8,10)$, $(7,8,14)$, $(4,8,9)$ y $(6,8,13)$ no tienen patrón. $(5,6,7)$, $(5,8,9)$ y $(7,8,13)$ lo tienen solo con la unidad. $(4,8,8)$ lo tiene sin ella. Todo coincide con la proposición.

**Relación con DS′.** DS′ alcanza el tope: $p$ segmentos de largo $m$ y la cadena es. Para $n$ par, el modelo por punto ya impone el tope. Cada $q$ cumple $2 k_q \le m$. Luego $2C = \sum_q k_q \le n \lfloor m/2 \rfloor$.

## 7. Un exceso realizable

El exceso pide $n$ y $m$ impares, ambos $\ge 9$ (revisión, O1). La revisión recorrió $n \le 12$ y $m \le 13$. Allí el modelo por punto tiene exceso solo en $(n,m) = (9,11)$, $(9,13)$, $(11,11)$ y $(11,13)$. Sea $(n, m, H, C, V, V_3) = (9, 11, 0, 22, 0, 1)$. El tope es $4 \cdot 5 + 1 = 21$.

**Es realizable.** Sean $Q = \{0, \dots, 8\}$ y $T = \{0, \dots, 10\}$. La recta $(1,3)$ es $\{q_0, t_0, t_1, t_2\}$. Cada cuadrado es $\{q, q', t, t'\}$, escrito como $(q q', t t')$:

| | | | |
|---|---|---|---|
| $(01, 68)$ | $(04, 49)$ | $(06, 5\,10)$ | $(08, 37)$ |
| $(12, 17)$ | $(14, 0\,10)$ | $(17, 34)$ | $(18, 25)$ |
| $(23, 26)$ | $(25, 3\,10)$ | $(27, 59)$ | $(28, 04)$ |
| $(34, 78)$ | $(35, 05)$ | $(36, 14)$ | $(38, 9\,10)$ |
| $(46, 23)$ | $(47, 16)$ | $(56, 69)$ | $(57, 27)$ |
| $(58, 18)$ | $(67, 08)$ | | |

Ningún par de puntos está en dos rectas. z3 lo encontró en [segmentos/exceso_realizable.py](segmentos/exceso_realizable.py). El mismo programa lo verifica.

**Consecuencia.** Para $w > 3a$, toda cuadrícula sin unidades de $G_T^0$ necesita unidades de $G_Q^0$ fuera de $(n-3,0,0)$. En este espacio ninguna recta tiene tres puntos de $Q$. Entonces $G_Q^0$ es el símplice completo de grado $\le n - 3$. Contiene la cara $z = 0$: los puntos $(j, n-3-j, 0)$. Con ellos la revisión halló una cuadrícula válida para todo $w \ge a$ ([REVISION_SEGMENTOS.md](REVISION_SEGMENTOS.md), E2). Sus ideales 3D pasaron en cinco pesos. Otra vía son las unidades de $G_T^0$ de [IMPARES.md](IMPARES.md). Nadie probó en general la pureza con la cara $z = 0$.

## 8. Teorema P: n par, sin rectas (2,1) ni (1,2)

Una instancia independiente revisó esta sección: [REVISION_TEOREMA_P.md](REVISION_TEOREMA_P.md). Halló la prueba correcta. Hizo nueve observaciones de redacción y alcance. Esta versión las incorpora.

**Teorema P.** Sea $n$ par. Supongamos $H = V = 0$, $C \ge 1$ y $V_3 \ge 1$. Supongamos que hay enteros $k_q, x_q \ge 0$, para $q \in Q$, con

$$2 k_q + 3 x_q \le m, \qquad k_q \le n - 1, \qquad \sum_q k_q = 2C, \qquad \sum_q x_q = V_3.$$

Entonces DS′ tiene solución.

**Corolario.** Sea una configuración con $|Q|$ par, $C \ge 1$ y $V_3 \ge 1$. Supongamos: sus rectas mixtas de tres o más puntos son cuadrados o rectas $(1,3)$. Entonces vale Stanley, para todo $w \ge a$.

*Prueba del corolario.* Sea $k_q$ la cantidad de cuadrados por $q$. Sea $x_q$ la de rectas $(1,3)$ por $q$. Las rectas por $q$ cortan $T$ en conjuntos disjuntos: $2k_q + 3x_q \le m$. Los cuadrados por $q$ usan puntos de $Q$ distintos: $k_q \le n - 1$. El Teorema P da una solución de DS′. El Teorema S da Stanley. $\square$

La prueba del Teorema P usa solo las condiciones por punto de $Q$. No usa las de $T$.

*Prueba.* Ponemos $p = n/2$, $s_{\max} = \lfloor m/2 \rfloor$ y $\delta_q = m - 2k_q - 3x_q \ge 0$. Vale $\Delta = nm - 4C - 3V_3 = \sum_q \delta_q$.

**Paso 1: parejas.** La cantidad de $q$ con $k_q$ impar es par, pues $\sum k_q$ es par. Formamos $p$ parejas $\{q, q'\}$ con $k_q \equiv k_{q'} \pmod 2$. La pareja $i$ da $s_i = (k_q + k_{q'})/2$, $E_i = m - 2 s_i$, $X_i = x_q + x_{q'}$ y $D_i = \delta_q + \delta_{q'}$. Vale $0 \le s_i \le s_{\max}$, pues $2k_q \le m$. Vale $2E_i = 3X_i + D_i$. Luego $D_i \equiv 2E_i \pmod 3$.

**Paso 2: tipos.** El tipo de un par con $s$ cuadrados depende de $E = m - 2s$:

| Tipo | Condición | Columna L | Columna R | Desperdicio $w$ |
|---|---|---|---|---|
| Z | $E \equiv 0$ | $E/3$ ternas | $E/3$ ternas | 0 |
| U | $E \equiv 1$ | $(E-1)/3$ ternas, un cero | igual que L | 2 |
| G | $E \equiv 2$, $s \ge 1$ | $(E-2)/3$ ternas, una vertical | $(E-2)/3$ ternas, un cero, el colgante | 1 |
| F | $E \equiv 2$, $s = 0$ | $(E-2)/3$ ternas, dos ceros | igual que L | 4 |

El desperdicio cuenta los ceros sueltos del par. Vale $w \equiv 2E \pmod 3$ en los cuatro tipos. La vertical de G compensa su colgante.

*Lema de desperdicio.* Vale $w(s_i) \le D_i$. En efecto, $D_i \ge 0$ y $D_i \equiv 2E_i$. En Z, U y G, $w$ es el menor entero $\ge 0$ de esa clase. En el tipo F vale $k_q = k_{q'} = 0$. Entonces $\delta_q \equiv m \equiv E \equiv 2 \pmod 3$, y lo mismo para $q'$. Luego $D_i \ge 4$.

**Paso 3: movidas.** Cambiamos los $s_i$ sin cambiar su suma y sin subir $W = \sum_i w(s_i)$.

- *M1.* Sean dos pares G con $s_1$ y $s_2$. Los pasamos a $s_1 - 1$ y $s_2 + 1$. Los tipos nuevos son U y Z. El desperdicio sigue en 2. Vale $s_1 - 1 \ge 0$. Como $E \ge 2$ en un par G, vale $s_2 + 1 \le s_{\max}$. Repetimos hasta dejar a lo sumo un par G.
- *M2.* Sean un par G con $s_g$ y un par U con $s_u > s_g$. Los pasamos a $s_g + 1$ y $s_u - 1$. Como $E \ge 2$ en el par G, vale $s_g + 1 \le s_{\max}$. Vale $s_u - 1 \ge s_g \ge 1$. Los dos quedan de tipo Z. El desperdicio baja de 3 a 0.

**Paso 4: orden.** Ordenamos los pares de izquierda a derecha.

- Primero van los pares U, con $E$ creciente.
- Sin par G, los Z y F siguen a los U en cualquier orden.
- Con un par G, miramos los otros pares.
  - Con $p = 1$, el par G no usa colgante. Lleva la disposición de F. Allí $k_q \le n - 1 = 1$ da $k_q = k_{q'} = 1$. Luego $\delta_q \equiv m - 2 \equiv 2 \pmod 3$, y lo mismo para $q'$. Así $D \ge 4$.
  - Con algún Z o F, el par G sigue a las U. Después van los Z y F.
  - Sin Z ni F, con alguna U de $E$ mayor: intercalamos G entre las U. Las $E$ siguen en orden creciente.
  - Sin Z ni F, con toda U de $E$ menor: aplicamos M2. Con $p \ge 2$ hay alguna U. Ya no queda par G. Valen las dos primeras viñetas.

Así ningún colgante queda en el último par. Es lo que pide la regla de la última columna.

**Paso 5: disposición máxima.** Cada par recibe la disposición de su tipo. Sea $\beta(E) = 3 \lfloor E/3 \rfloor$, la altura de la banda de ternas. En una columna, las $2a$ están en las filas $r < \beta(E)$ con $r \equiv 0 \pmod 3$. La R de un par G tiene otra $2a$ en la fila $E - 1$: el colgante. En una columna L, estas filas tienen rebaja no nula:

- las $r < \beta(E)$ con $r \not\equiv 2$;
- la fila $E - 2$, si el tipo es G;
- las filas $r \ge E$, del segmento.

Revisamos la regla de enfrentamiento.

- *L frente a R del mismo par.* Las dos bandas son iguales. Toda $2a$ de L enfrenta una $2a$ de R.
- *R de un par frente a L del siguiente.* Sean $E$ y $E'$ sus alturas. Una $2a$ de la banda de R está en una fila $r \equiv 0$ con $r < \beta(E)$. Cumple la regla si $r < \beta(E')$ o $r \ge E'$. Falta el caso $\beta(E') \le r < E'$. Allí $r = \beta(E')$, con $E' \not\equiv 0$ y $E' < E$. Si L es de tipo G, la fila $E' - 2$ es la $a$ de su vertical. Si es de tipo F, vale $E' = m \ge E$: imposible. Si es de tipo U, la fila es un cero. El orden nunca baja a una U. Con igual $E$ el caso no aparece, pues $\beta(E') = \beta(E)$.
- *El colgante.* Sea R de tipo G, con la $2a$ en la fila $E - 1$. Si $E' < E$, enfrenta el segmento. Si $E' > E$, vale $E' \ge E + 2$ por paridad, pues $E_i = m - 2s_i$. La fila $E - 1$ cae en la banda de la L siguiente. Vale $E - 1 \equiv 1$: enfrenta una $a$. Si $E' = E$, enfrentaría el último cero de la zona. El orden lo evita: tras el par G viene un par de otro tipo. Su $E$ es distinto.
- *Última columna.* Es la R del último par. El orden nunca deja un par G al final. Sus ternas quedan arriba y seguidas.

**Paso 6: cuenta.** Sea $\gamma$ la cantidad de colgantes. Las zonas tienen $\sum_i 2E_i + 2\gamma$ celdas. La disposición máxima pone $T_{\max}$ ternas, $\gamma$ verticales y $W$ ceros. Luego $3 T_{\max} = 2pm - 4C - W$. Así

$$T_{\max} - V_3 = \frac{\Delta - W}{3}.$$

Vale $W \equiv \sum_i 2E_i \equiv \Delta \pmod 3$. Por los Pasos 2 a 4, $W \le \sum_i D_i = \Delta$. Luego sobran $T_{\max} - V_3 \ge 0$ ternas.

**Paso 7: quitar ternas.** Recorremos las columnas de izquierda a derecha. En cada una pasamos ternas de abajo a ceros. En la L de un par G, la vertical sube bajo las ternas restantes. Su cero solo enfrenta la columna izquierda, ya vaciada. Cuando una R con colgante queda sin ternas y falta quitar, soltamos el colgante. Su $2a$ pasa a cero. La zona de R baja dos filas. La vertical de la L del par pasa a dos ceros. Así se quita una terna y una vertical. Las columnas ya vaciadas no tienen $2a$. La columna en curso conserva sus ternas de arriba. Las columnas siguientes no cambian. Por eso la regla de enfrentamiento sigue valiendo. La última columna solo pierde ternas de abajo.

Al final hay $V_3$ ternas y una vertical por colgante. Por la identidad de la §2, los ceros sueltos suman $\Delta$. El resultado es una solución de DS′. $\square$

**Alcance de las hipótesis.** La revisión precisó tres puntos (O8).

- La prueba usa $k_q \le n - 1$ solo con $p = 1$. Con $n \ge 4$ no la usa. La revisión controló 42.023 casos sin esa cota.
- Con $n = 2$ la cota hace falta. El vector $(2,10,0,4,0,1)$ con $k = (5,3)$ no tiene solución de DS′.
- La revisión controló también la construcción con $C = 0$ o $V_3 = 0$: 33.207 casos. El Teorema S pide $C \ge 1$ y $V_3 \ge 1$ para dar Stanley.

**Control.** [segmentos/par_constructivo.py](segmentos/par_constructivo.py) implementa la prueba. Recorre todo multiconjunto de valores $k_q$ y todo $V_3$ posible. Para $n \le 10$ par y $m \le 16$ son 1.423.450 casos. Verificó cada cuadrícula construida para todo $w \ge a$. La cantidad de soluciones distintas depende de las elecciones libres. No es una cifra de control (O9).

La revisión escribió su propia construcción desde el texto. Resolvió los mismos 1.423.450 casos con elecciones canónicas y con elecciones al azar. Resolvió 2.288.901 casos con toda forma de armar las parejas. z3 resolvió 4.166 vectores por $q$ sin la construcción. Pasaron 416 ideales 3D del corolario, en 52 espacios al azar.

## 9. Lo que falta

**El Lema DS′ es falso.** La versión anterior lo dejaba abierto: toda configuración realizable sin exceso tendría solución de DS′. La §10 da un contraejemplo con $n$ impar.

**$n$ par.** El Teorema P (§8) prueba que DS′ tiene solución con $H = V = 0$. El Teorema P+ ([TEOREMA_P_MAS.md](TEOREMA_P_MAS.md)) prueba el caso $H + V \ge 1$. Usa la opción $t_k$ y las verticales de las rectas $(2,1)$ y $(1,2)$.

**$n$ impar.** Para $w > 3a$ no alcanza la unidad $(n-3,0,0)$. Hay dos recursos más:

- la cara $z = 0$ de $G_Q^0$, si ninguna recta tiene tres puntos de $Q$;
- unidades $(0, m-3-i, i)$ de $G_T^0$, como en [IMPARES.md](IMPARES.md).

Con cualquiera de los dos hay cuadrículas para el contraejemplo de la §10. z3 las halló con $w/a = 7/2$ y $4$. Con la cara $z = 0$, la revisión halló una válida para todo $w \ge a$. Hizo lo mismo con el exceso de la §7. El lema exacto que falta es la pureza con esas unidades en general. Si $Q$ tiene rectas de tres puntos, la cara $z = 0$ no está completa.

La nota [BANDAS.md](BANDAS.md) sigue esta vía. Define la familia DS″ con bandas. Prueba la pureza con un punto bueno (Lema F). Falta probar que DS″ siempre tiene solución con $n$ impar.

Los Teoremas R y R′ ([TEOREMA_R.md](TEOREMA_R.md), [TEOREMA_R_PRIMA.md](TEOREMA_R_PRIMA.md)) siguen otra vía para $n$ impar. Dejan libre la última columna y usan P o P+ en las otras. Dan soluciones de DS′ sin cadena es ni arreglo ew para casi todo vector. El resto medido pide la cadena es, el arreglo ew o DS″. Los Teoremas R-es y R-ew ([TEOREMA_R_ES.md](TEOREMA_R_ES.md)) designan un último par y usan la cadena es o el arreglo ew. Cubren la holgura $\le 1$ medida. Quedan 39 vectores saturados. El Teorema R-sat ([TEOREMA_R_SAT.md](TEOREMA_R_SAT.md)) arma la familia saturada con bloques de pares llenos. Vale con todo $\delta \ge 0$. Hasta $n = 13$, cubre todo vector del residuo con solución de DS′. Los 36 sin solución de DS′, exceso incluido, piden DS″.

## 10. Contraejemplo al Lema DS′

Sea $(n, m, H, C, V, V_3) = (5, 11, 0, 10, 0, 5)$. Vale $\Delta = 0$ y $C = 10 \le p \lfloor m/2 \rfloor + 1 = 11$: no hay exceso.

**Es realizable.** Sean $Q = \{q_1, \dots, q_5\}$ y $T = \{t_0, u_1, u_1', \dots, u_5, u_5'\}$. Las rectas $(1,3)$ son $\{q_k, t_0, u_k, u_k'\}$. Los cuadrados son

$$\{q_4 q_5 u_1 u_3\},\ \{q_2 q_3 u_1 u_4'\},\ \{q_2 q_4 u_1' u_5'\},\ \{q_3 q_5 u_1' u_2\},\ \{q_1 q_4 u_2 u_3'\},$$
$$\{q_3 q_4 u_2' u_5\},\ \{q_1 q_5 u_2' u_4'\},\ \{q_1 q_2 u_3 u_5\},\ \{q_2 q_5 u_3' u_4\},\ \{q_1 q_3 u_4 u_5'\}.$$

Ningún par de puntos está en dos rectas. Cada par de $Q$ está en un cuadrado. Los cuadrados salen de una casi 1-factorización de $K_5$.

**Búsquedas.** [segmentos/contraejemplo_5_11.py](segmentos/contraejemplo_5_11.py) verifica el espacio y corre z3:

| Búsqueda | Resultado |
|---|---|
| DS′ | sin solución |
| cuadrícula válida para todo $w \ge a$, con o sin la unidad $(n-3,0,0)$ | ninguna |
| un peso, $w/a \in \{1, 3/2, 2, 5/2, 3\}$ | hay cuadrícula, aun sin unidades |
| un peso, $w/a \in \{7/2, 4, 5\}$, con la unidad $(n-3,0,0)$ | ninguna |
| un peso, $w/a \in \{7/2, 4, 5\}$, con unidades de $G_T^0$ en la última columna | hay cuadrícula |

La revisión obtuvo lo mismo con programas propios. Usó z3 y un programa lineal entero.

**Lema H0** (prueba en [REVISION_SEGMENTOS.md](REVISION_SEGMENTOS.md), §3.3). Sea $w > 3a$, con $m \ge 5$ impar, $H = 0$ y $\Delta = 0$. No hay unidades de $G_T^0$. La sola unidad de $G_Q^0$ es $(n-3,0,0)$. Entonces $C \le p(\lfloor m/2 \rfloor - 1) + \varepsilon$.

La idea es esta. Con $H = 0$ y $\Delta = 0$, cada cero tiene una $a$ justo arriba. Así la fila $0$ no tiene ceros. Con $m$ impar, tampoco tiene altas. La fila $1$ no tiene altas. Cada segmento cabe en las filas $2$ a $m - 1$. Una columna lleva entonces a lo sumo $\lfloor m/2 \rfloor - 1$ rebajas $w + a$. El lema vale aun si la última columna admite $2a$ en toda fila $3b$.

Para el vector, la cota da $C \le 9 < 10$. Por el Teorema S, DS′ no tiene solución.

**Una familia.** La revisión recorrió $n \le 12$ y $m \le 15$ impar. Halló 13 vectores del modelo por punto sobre esa cota. Todos tienen $H = 0$, $\Delta = 0$ y ningún exceso. DS′ no resuelve ninguno. Uno es $(9,11,0,18,0,9)$, del rango $9 \le n \le 10$ de la §4. Solo $(5,11,0,10,0,5)$ tiene realización conocida.

**La cara $z = 0$.** En toda realización del vector, ninguna recta tiene tres puntos de $Q$ (revisión, §3.5). Con la cara $z = 0$ de $G_Q^0$, la revisión halló una cuadrícula válida para todo $w \ge a$. Sus ideales 3D pasaron en ocho pesos.

## 11. Reproducción

Desde `segmentos/`, con Python 3 y z3:

```
python3 fallas_alineada.py                 # los 14 vectores de la §5
python3 ds_prima.py 9000 5 9 200           # n <= 5, m <= 9, toda holgura
python3 ds_prima.py 20000 6 9 200 6        # n = 6, m <= 9, toda holgura
python3 ds_prima.py 9000 8 10 1            # n <= 8, m <= 10, holgura <= 1
python3 ds_alineada.py 6000 8 10           # DS: los 14 fallos
python3 control_segmentos.py 5000 60       # ideales 3D
python3 cota_cuadrados.py 6000             # control de la Proposición E
python3 exceso_realizable.py               # verifica el espacio de la §7
python3 contraejemplo_5_11.py 300          # espacio y búsquedas de la §10
python3 par_constructivo.py 2 10 16        # Teorema P: n <= 10 par, m <= 16
```

Los argumentos de `ds_prima.py` son: segundos, $n$ máximo, $m$ máximo, holgura máxima y $n$ mínimo.
