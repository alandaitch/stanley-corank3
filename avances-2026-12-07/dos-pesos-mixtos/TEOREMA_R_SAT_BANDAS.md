# Teorema R-sat con bandas

9 de diciembre de 2026. Claude Opus 5.5, a pedido de Alan Daitch. Ningún humano revisó este texto.

## Resultados

Seguimos el punto 1a con $|Q| = n$ impar. Las rectas mixtas de tres o más puntos son de tipo $(2,2)$, $(1,3)$, $(2,1)$ o $(1,2)$, con $w \ge a$. La notación es la de [SEGMENTOS.md](SEGMENTOS.md), [BANDAS.md](BANDAS.md) y [TEOREMA_R_SAT.md](TEOREMA_R_SAT.md). Escribimos $n = 2p + 1$, $m = 2\mu + 1$ y $C = p\mu + 1 - \delta$.

- **Teorema R-sat con bandas.** Sea $n \ge 5$, $m \ge 5$ y $1 \le k \le p - 1$. Supongamos que el vector $(n, m, H, C - k, V + 2k, V_3)$ cumple la hipótesis R-sat. Entonces DS″ tiene solución con bandas en los pares $p - 1 - k, \dots, p - 1$. Sus unidades son $U = \{n - 3 - 2k, \dots, n - 3\}$ (§1, §2).
- **Corolario.** Si además $G_Q^0$ contiene las unidades de $U$, vale Stanley para todo $w \ge a$. Un punto bueno las da (Lema F). Con $n \le 17$ las da la Conjetura F′, comprobada allí con certificados (§3). [UNIDADES.md](UNIDADES.md) las da para todo $n$.
- **Los 36 vectores.** El residuo total de TEOREMA_R_SAT, §7, deja 36 vectores sin solución de DS′. Todos cumplen la hipótesis del teorema: 35 con $k = 1$ y $(7, 15, 0, 21, 0, 7)$ con $k = 2$. Cada cuadrícula pasa el verificador de BANDAS (§4).
- **Consecuencia en los rangos.** En los rangos del residuo total, todo vector del modelo por punto con $C \ge 1$ y $V_3 \ge 1$ cumple R, R′, R-es, R-ew, R-sat o R-sat con bandas. Allí $n \le 13$. Así, por cómputo exhaustivo, vale Stanley para toda configuración del punto 1a con esos tipos de rectas, $C \ge 1$ y $V_3 \ge 1$, sin hipótesis extra (§4).
- **Por qué alcanza.** Cada banda suma un cuadrado y pide dos verticales. Permite un par más con $\mu - 1$ cuadrados. Un $D_T$ saca seis celdas de la columna libre. Las dos verticales devuelven cuatro (§5).
- **Revisión.** Una revisión independiente (ronda 4) halló correcta la prueba. Halló una cota mal deducida en la §5 (O23) y seis observaciones. Esta versión las aplica. Ver [REVISION_TEOREMA_R_SAT.md](REVISION_TEOREMA_R_SAT.md), §10.
- **Lo que falta.** Probar la cobertura para todo $n$ y $m$. Las unidades ya están: [UNIDADES.md](UNIDADES.md). Acotar el $k$ necesario (§6).

## 1. Enunciado

**Hipótesis R-sat con $k$ bandas.** El vector $(n, m, H, C - k, V + 2k, V_3)$ cumple la hipótesis R-sat (TEOREMA_R_SAT, §3). Escrita con los datos del vector original: hay enteros $G, k_T, k_6, k_5, k_4, k_2, k_0 \ge 0$ con $k_T + k_6 + k_5 + k_4 + k_2 + k_0 = \delta + k$ y

- (B1) $Z = p - \delta - k - G - H \ge 0$;
- (B2) $c_F = V_3 - G - 2k_T - 2k_6 - k_5 \ge 0$;
- (B3) $v_F = V + 2k + 1 + G - k_5 - 2k_4 - k_2 \ge 0$;
- (B4) $3c_F + 2v_F \le m - 2$;
- (B5) $G \le H + k_6 + k_5 + k_4 + k_2 + \varphi$, con $\varphi = 1$ si $c_F + v_F \ge 1$ y $\varphi = 0$ si no; además $k_T \ge 1$ pide $\varphi = 1$;
- (B6) $k_6 \le p - \delta - k - [G \ge 1]$.

El valor $\delta$ puede ser negativo. Basta $\delta + k \ge 0$. Así la hipótesis alcanza el exceso.

**Teorema R-sat con bandas.** Sea $n = 2p + 1 \ge 5$, $m = 2\mu + 1 \ge 5$ y $1 \le k \le p - 1$. Si vale la hipótesis R-sat con $k$ bandas, DS″ tiene solución. Las bandas están en los pares $p - 1 - k, \dots, p - 1$. Las de los pares $j \le p - 2$ están en modo 1. La del par $p - 1$ es la cadena es. El conjunto de unidades es $U = \{n - 3 - 2k, \dots, n - 3\}$.

Con $k = 0$ es el Teorema R-sat. Con $m = 5$ ningún par con banda es un $D_6$ (§2, al final).

## 2. Prueba

**El punto de partida.** El Teorema R-sat da una solución de DS′ para $(n, m, H, C - k, V + 2k, V_3)$. Sus pares son bloques de TEOREMA_R_SAT, §2, en el orden de su §4. Tiene la cadena es en el par $p - 1$ y la columna libre con $c_F$ ternas y $v_F$ verticales. Vale $es = 1$, $ew = 0$ y $g_\ell = 0$.

**Las bandas.** Ponemos $b_j = 1$ para $p - 1 - k \le j \le p - 2$, en modo 1. La cadena es la banda del par $p - 1$ en modo 3 (BANDAS, §4). Los demás pares tienen $b_j = 0$. Las filas $m - 2$ y $m - 1$ de $R_j$ pasan de $(a, 0)$ a $(w + a, w)$.

**Lo que pide cada banda** (BANDAS, §4).

- $s_j \ge 1$ y $h_j = t_j$. Todo bloque tiene el segmento $[H]^t S^s$ al pie de $L$, con $h = t$. Vale $s \ge \mu - 1 \ge 2$, pues $\mu \ge 3$.
- Con colgante, $s_j \ge 2$. El $G_0$ tiene $s = \mu$. El $D_6$ tiene $s = \mu - 1 \ge 2$.
- En modo 1, una $S$ al pie de $L_{j+1}$. El par $j + 1 \le p - 1$ es un bloque. Su $L$ termina en $S$.

**El conteo.** DS″ pide $\sum_k s_k + \sum_k b_k = C$ y $\sum_j v_j = V + \sum_k g_k + g_\ell + 2 \sum_k b_k - 1$. El $-1$ es la banda del par $p - 1$ con $n$ impar.

- La solución de partida tiene $\sum_k s_k = (C - k) - 1$. Hay $k + 1$ bandas. La suma da $C$.
- Sus verticales suman $(V + 2k) + \sum_k g_k + 1$. DS″ pide $V + \sum_k g_k + 2(k + 1) - 1$. Son iguales.
- Las ternas, las rectas $(2,1)$ y las zonas no cambian.

**La regla de enfrentamiento.** Vale en la solución de partida. Las bandas no ponen $2a$. Cambian $a$ por $w + a$ y $0$ por $w$. Ninguna celda a la derecha de una $2a$ pasa a ser nula.

Luego es una solución de DS″. Cada banda en modo 1 del par $j$ pide las unidades $2j$ y $2j + 1$. La cadena pide la unidad $2(p - 1) = n - 3$. Así $U = \{2(p - 1 - k), \dots, 2(p - 2) + 1\} \cup \{n - 3\} = \{n - 3 - 2k, \dots, n - 3\}$. $\square$

**Con $m = 5$.** El $D_6$ tiene $s = 1$. Su colgante usa el frente de la única $S$. Una banda en ese par chocaría con la $2a$ del colgante. Los demás bloques tienen colgante solo si son $G_0$, con $s = 2$. Ese choque no ocurre. Con $m = 5$, (B4) da $v_F \le 1$. Por (B3), $k_5 + 2k_4 + k_2 = V + 2k + 1 + G - v_F \ge 2k$. Luego $k_5 + k_4 + k_2 \ge k$. En el orden de TEOREMA_R_SAT, §4, un par lleno sigue a cada $D_6$. Los $D_5$, $D_4$, $D_2$ y $D_T$ van después de todos los $D_6$. Así, al último $D_6$ lo siguen al menos $k + 1$ pares. Un par con banda en modo 1 tiene a lo sumo $k$ pares detrás. Luego ningún $D_6$ lleva banda. La revisión lo propuso y lo comprobó en 1.761 cuadrículas con $m = 5$ (REVISION_TEOREMA_R_SAT, O18).

## 3. Corolario y unidades

**Corolario.** Sea una configuración con $|Q| = n = 2p + 1 \ge 5$, $m \ge 5$, $C \ge 1$ y $V_3 \ge 1$. Supongamos que cada recta mixta de tres o más puntos es de tipo $(2,2)$, $(1,3)$, $(2,1)$ o $(1,2)$. Si su vector cumple la hipótesis R-sat con $k$ bandas y $G_Q^0$ contiene las unidades de $U$, vale Stanley para todo $w \ge a$.

*Prueba.* El teorema da una solución de DS″ con ese $U$. El Teorema S″ da Stanley (BANDAS, §5). $\square$

**Las unidades.**

- Con un punto bueno, el Lema F da un $G_Q^0$ que contiene la cara $F$ (BANDAS, §2). La cara contiene $U$.
- La Conjetura F′ da lo mismo sin punto bueno (BANDAS, §3). La revisión de BANDAS la comprobó en todo perfil con $n \le 17$, con certificados (REVISION_BANDAS, §3.3). En el casi lápiz vale $G_Q^0 = F$.
- Así, con $n \le 17$, todo $Q$ simple de rango tres tiene un $G_Q^0$ con la cara $F$. El corolario vale sin hipótesis extra.
- Con $k = 1$ bastan tres unidades: $n - 5$, $n - 4$ y $n - 3$. Las llamamos la **esquina**.

## 4. Cobertura

**Los 36 vectores.** [segmentos/rsat_bandas.py](segmentos/rsat_bandas.py) busca el menor $k$ con la hipótesis. Construye la cuadrícula de DS″ y la verifica con `bandas.verificar_cuadricula`. Ese verificador revisa las reglas de SEGMENTOS, §1, para todo $w \ge a$, con las unidades de $U$. Los 36 vectores son los de TEOREMA_R_SAT, §8: 30 con $\delta \ge 0$ y 6 de exceso.

| vector | $\delta$ | $k$ | $U$ | bloques | $c_F$ | $v_F$ |
|---|---|---|---|---|---|---|
| $(5, 11, 0, 10, 0, 5)$ | 1 | 1 | $\{0, \dots, 2\}$ | $D_T\,D_T$ | 1 | 3 |
| $(7, 11, 0, 14, 0, 7)$ | 2 | 1 | $\{2, \dots, 4\}$ | $D_T\,D_T\,D_T$ | 1 | 3 |
| $(7, 11, 0, 16, 0, 3)$ | 0 | 1 | $\{2, \dots, 4\}$ | $Z_0\,D_6\,Z_0$ | 1 | 3 |
| $(7, 11, 1, 15, 0, 5)$ | 1 | 1 | $\{2, \dots, 4\}$ | $D_6\,H\,D_T$ | 1 | 3 |
| $(7, 13, 0, 17, 1, 7)$ | 2 | 1 | $\{2, \dots, 4\}$ | $D_T\,D_T\,D_T$ | 1 | 4 |
| $(7, 13, 0, 18, 0, 6)$ | 1 | 1 | $\{2, \dots, 4\}$ | $G_0\,D_T\,D_T$ | 1 | 4 |
| $(7, 13, 0, 19, 0, 4)$ | 0 | 1 | $\{2, \dots, 4\}$ | $G_0\,D_6\,Z_0$ | 1 | 4 |
| $(7, 13, 0, 19, 1, 3)$ | 0 | 1 | $\{2, \dots, 4\}$ | $Z_0\,D_6\,Z_0$ | 1 | 4 |
| $(7, 15, 0, 20, 2, 7)$ | 2 | 1 | $\{2, \dots, 4\}$ | $D_T\,D_T\,D_T$ | 1 | 5 |
| $(7, 15, 0, 21, 0, 7)$ | 1 | 2 | $\{0, \dots, 4\}$ | $D_T\,D_T\,D_T$ | 1 | 5 |
| $(7, 15, 0, 21, 1, 6)$ | 1 | 1 | $\{2, \dots, 4\}$ | $G_0\,D_T\,D_T$ | 1 | 5 |
| $(9, 11, 0, 18, 0, 9)$ | 3 | 1 | $\{4, \dots, 6\}$ | $D_T\,D_T\,D_T\,D_T$ | 1 | 3 |
| $(9, 11, 0, 21, 0, 3)$ | 0 | 1 | $\{4, \dots, 6\}$ | $Z_0\,Z_0\,D_6\,Z_0$ | 1 | 3 |
| $(9, 11, 1, 19, 0, 7)$ | 2 | 1 | $\{4, \dots, 6\}$ | $D_6\,H\,D_T\,D_T$ | 1 | 3 |
| $(9, 11, 2, 20, 0, 5)$ | 1 | 1 | $\{4, \dots, 6\}$ | $D_6\,H\,D_6\,H$ | 1 | 3 |
| $(9, 13, 0, 22, 1, 9)$ | 3 | 1 | $\{4, \dots, 6\}$ | $D_T\,D_T\,D_T\,D_T$ | 1 | 4 |
| $(9, 13, 0, 23, 0, 8)$ | 2 | 1 | $\{4, \dots, 6\}$ | $G_0\,D_T\,D_T\,D_T$ | 1 | 4 |
| $(9, 13, 0, 24, 0, 6)$ | 1 | 1 | $\{4, \dots, 6\}$ | $G_0\,D_6\,Z_0\,D_T$ | 1 | 4 |
| $(9, 13, 0, 25, 0, 4)$ | 0 | 1 | $\{4, \dots, 6\}$ | $Z_0\,G_0\,D_6\,Z_0$ | 1 | 4 |
| $(9, 13, 0, 25, 1, 3)$ | 0 | 1 | $\{4, \dots, 6\}$ | $Z_0\,Z_0\,D_6\,Z_0$ | 1 | 4 |
| $(9, 13, 1, 23, 1, 7)$ | 2 | 1 | $\{4, \dots, 6\}$ | $D_6\,H\,D_T\,D_T$ | 1 | 4 |
| $(9, 13, 1, 24, 0, 6)$ | 1 | 1 | $\{4, \dots, 6\}$ | $G_0\,D_6\,H\,D_T$ | 1 | 4 |
| $(9, 13, 1, 25, 0, 4)$ | 0 | 1 | $\{4, \dots, 6\}$ | $G_0\,D_6\,Z_0\,H$ | 1 | 4 |
| $(9, 13, 2, 24, 1, 5)$ | 1 | 1 | $\{4, \dots, 6\}$ | $D_6\,H\,D_6\,H$ | 1 | 4 |
| $(9, 13, 2, 25, 0, 4)$ | 0 | 1 | $\{4, \dots, 6\}$ | $G_0\,D_6\,H\,H$ | 1 | 4 |
| $(11, 11, 0, 22, 0, 11)$ | 4 | 1 | $\{6, \dots, 8\}$ | $D_T\,D_T\,D_T\,D_T\,D_T$ | 1 | 3 |
| $(11, 11, 0, 26, 0, 3)$ | 0 | 1 | $\{6, \dots, 8\}$ | $Z_0\,Z_0\,Z_0\,D_6\,Z_0$ | 1 | 3 |
| $(11, 11, 1, 23, 0, 9)$ | 3 | 1 | $\{6, \dots, 8\}$ | $D_6\,H\,D_T\,D_T\,D_T$ | 1 | 3 |
| $(11, 11, 2, 24, 0, 7)$ | 2 | 1 | $\{6, \dots, 8\}$ | $D_6\,H\,D_6\,H\,D_T$ | 1 | 3 |
| $(11, 11, 3, 25, 0, 5)$ | 1 | 1 | $\{6, \dots, 8\}$ | $D_6\,H\,D_6\,H\,H$ | 1 | 3 |
| $(9, 11, 0, 22, 0, 1)$ | −1 | 1 | $\{4, \dots, 6\}$ | $Z_0\,Z_0\,Z_0\,Z_0$ | 1 | 3 |
| $(9, 13, 0, 26, 0, 1)$ | −1 | 1 | $\{4, \dots, 6\}$ | $Z_0\,Z_0\,Z_0\,Z_0$ | 1 | 3 |
| $(9, 13, 0, 26, 0, 2)$ | −1 | 1 | $\{4, \dots, 6\}$ | $Z_0\,Z_0\,Z_0\,G_0$ | 1 | 4 |
| $(9, 13, 0, 26, 1, 1)$ | −1 | 1 | $\{4, \dots, 6\}$ | $Z_0\,Z_0\,Z_0\,Z_0$ | 1 | 4 |
| $(11, 11, 0, 27, 0, 1)$ | −1 | 1 | $\{6, \dots, 8\}$ | $Z_0\,Z_0\,Z_0\,Z_0\,Z_0$ | 1 | 3 |
| $(11, 11, 1, 27, 0, 1)$ | −1 | 1 | $\{6, \dots, 8\}$ | $Z_0\,Z_0\,Z_0\,Z_0\,H$ | 1 | 3 |

Los bloques van de izquierda a derecha. Las soluciones de la tabla tienen $c_F = 1$ y $v_F = \mu - 2$. En 14 vectores hay además soluciones con $(c_F, v_F) = (0, \mu - 1)$ (REVISION_TEOREMA_R_SAT, O19). Así llenan la columna libre: $3 + 2(\mu - 2) = m - 2$. Antes, con z3, DS″ había resuelto los 36 con otras soluciones (TEOREMA_R_SAT, §8). Aquí cada solución sale del teorema.

**El vector con $k = 2$.** En $(7, 15, 0, 21, 0, 7)$, z3 no halló solución de DS″ con menos de cinco unidades (TEOREMA_R_SAT, §8). Allí $C + H = 21 > n(n - 3)/2 = 14$. Un $Q$ sin punto bueno tendría cada punto en una recta de $Q$ con tres puntos. Cada punto cumpliría $h_q + c_q \le n - 3$, y sumando, $C + H \le n(n - 3)/2$. Luego $Q$ tiene un punto bueno, y el Lema F da las cinco unidades. En general, la misma suma da al menos $C + H - n(n - 3)/2$ puntos buenos.

**Consecuencia en los rangos.** El residuo total recorre todo vector con $C \ge 1$, $V_3 \ge 1$ y $\Delta \ge 0$ (TEOREMA_R_SAT, §7). Rangos: $n \in \{5, 7\}$ con $m \le 15$, $n = 9$ con $m \le 13$, $n = 11$ con $m \le 11$ y $n = 13$ con $m \le 9$. Cada vector del modelo por punto cumple R, R′, R-es, R-ew o R-sat, salvo los 36. Los 36 cumplen R-sat con bandas. R y R′ dan Stanley sin unidades. R-es, R-ew y R-sat usan solo la unidad $n - 3$, que da el Lema 4. Las bandas piden unidades de la cara $F$, y con $n \le 17$ las da la Conjetura F′. Luego, por cómputo exhaustivo en esos rangos, vale Stanley para toda configuración del punto 1a con esos tipos de rectas, $C \ge 1$ y $V_3 \ge 1$. La consecuencia descansa en dos cómputos: el residuo total (`segmentos/residuo_total_*.log`) y la Conjetura F′ con $n \le 17$ (REVISION_BANDAS, §3.3). `barrido.factible` decide el modelo por punto con z3. Ahora falla si z3 responde `unknown`.

**El barrido.** El modo `barrido` recorre todo vector con $m$ impar, $m \ge 7$, $\Delta \ge 0$, $V_3 \ge 1$ y $C \ge p\mu + 1 - p$, sin el modelo por punto. Cuenta el menor $k \ge 0$ con la hipótesis. Cubre $n = 5, 7, 9$ con $m \le 17$, $n = 11, 13$ con $m \le 13$ y $n = 15$ con $m \le 11$. Son 52.667 vectores. Con $k = 0$ cumplen 12.936. Con $k = 1$ cumplen 406, y con $k = 2$, 61. Los otros 39.264 no la cumplen: muchos tienen $H > p - \delta$ o violan (N2) de [FRANJA.md](FRANJA.md). Los registros son `segmentos/rsat_bandas_barrido_*.log`. FRANJA.md prueba la cobertura de toda la franja.

## 5. Por qué alcanza

**El balance de la columna libre.** R-sat falla en estos vectores por (S4): la columna libre no recibe todo. Cada banda suma un cuadrado. Así cabe un bloque más con $\mu - 1$ cuadrados. Un $D_T$ toma dos ternas: saca seis celdas de la columna libre. La banda pide dos verticales más: devuelven cuatro celdas. El saldo es de dos celdas por banda si queda un $Z_0$ libre y $c_F \ge 2$. Si no queda $Z_0$, (B1) obliga a bajar $G$ en 1, y el saldo cae a una celda. Por eso $(7, 15, 0, 21, 0, 7)$ pide $k = 2$ (REVISION_TEOREMA_R_SAT, O24). Los cuatro vectores con $\delta \in \{3, 4\}$ fallan en (S4) por una celda (REVISION_TEOREMA_R_SAT, §8.5). Una banda alcanza.

**El exceso.** Con $\delta = -1$, una banda lleva el vector corrido a $\delta = 0$. Los seis vectores de exceso usan bloques llenos y la columna libre. Con $C = p\mu + 1 + e$ hace falta $k \ge e$.

**Cuántas bandas.** Sea $\delta = 0$ y $H = 0$. El modelo por punto da $c_q \le \mu$ en cada punto de $Q$. Los déficits $\mu - c_q$ suman $\mu - 2$. Un punto con $c_q = \mu$ deja una celda libre: no caben ternas ni verticales. Un punto con déficit $d$ deja $2d + 1$ celdas. Luego $3V_3 + 2V \le 3(\mu - 2)$. DS′ pide $3V_3 + 2V \le m - 3$ (Proposición R-sat0). Con $G = 0$ y $k$ bloques $D_T$, alcanza $2k \ge 3V_3 + 2V + 4 - m$. Es una cota suficiente, no necesaria. La revisión dio dos cotas necesarias: $3k \ge 3V_3 + 2V + 3 - m$ y $k \ge 3V_3 + 2V + 3 - 2\mu - p$ (REVISION_TEOREMA_R_SAT, O23). En la cota del modelo quedan $\max(\lceil (\mu - 4)/3 \rceil, \mu - 3 - p) \le k \le \lceil (\mu - 3)/2 \rceil$. El modelo alcanza la cota con $n \le 13$ y $3 \le \mu \le n - 1$, salvo $n = 13$ con $\mu = 3$. Allí el menor $k$ iguala la cota inferior. Con $n = 13$ y $\mu = 12$, el menor $k$ es 3, lejos de $p - 1 = 5$.

## 6. Lo que falta

- **Cobertura general.** Probar que todo vector del modelo por punto cumple R, R′, R-es, R-ew o R-sat con $k \ge 0$ bandas, para todo $n$ impar y todo $m$. Hoy vale en los rangos de la §4.
- **Unidades con $n \ge 19$.** Hace falta un punto bueno o la Conjetura F′. Con $k = 1$ basta la esquina. El primer piso de D′ la da si tiene tres unidades sueltas (TEOREMA_R_SAT, §8). Hay perfiles con solo dos, como Fano. Todos los que hallamos tienen $n \le 10$. No probamos que no haya más. [UNIDADES.md](UNIDADES.md) da las unidades sin la esquina.
- **Puntos buenos forzados.** En $(7, 15, 0, 21, 0, 7)$ la cuenta $C + H$ fuerza un punto bueno. Con el modelo por punto, 15 de los 36 fuerzan un punto bueno. Un $k$ grande no lo fuerza: $(11, 17, 0, 41, 0, 6)$ pide $k = 2$ y admite un $Q$ sin punto bueno (REVISION_TEOREMA_R_SAT, O21).
- **El pie $(w, w)$.** El modo 1 de BANDAS admite también un pie $(w, w)$ en $L_{j+1}$. DS″ no lo describe. El teorema no lo necesita (REVISION_TEOREMA_R_SAT, O20).
- **El $k$ necesario.** Medir su crecimiento con $n$ y $m$. Según la §5, en la cota del modelo está entre $(\mu - 4)/3$ y $(\mu - 3)/2$.

## 7. Intentos fallidos

- **Dos unidades.** Probamos bandas solo en $p - 2$, en modo 2, y en $p - 1$. Pedirían $U = \{n - 5, n - 3\}$. Ninguno de los 36 vectores tiene solución así. El modo 2 en $p - 2$ pide $L_{p-1}$ sin segmento. Entonces $s_{p-1} = 0$, y no cabe banda en $p - 1$. Coincide con la búsqueda de z3: ningún vector baja de tres unidades (TEOREMA_R_SAT, §8).
- **La esquina por D′.** El primer piso de D′ ordena libremente sus unidades sueltas. Con tres al principio, el ideal contiene la esquina. Fano da el piso $[2, 2, 1, 1]$, con dos sueltas. Así la esquina no sale de D′ en todo $Q$.

## 8. Reproducción

Desde `segmentos/`:

```
python3 rsat_bandas.py vectores 5,11,0,10,0,5 ...   # los 36 vectores de la §4
python3 rsat_bandas.py barrido 5,7,9 7 17            # barrido de la §4
python3 rsat_bandas.py barrido 11,13 7 13
python3 rsat_bandas.py barrido 15 7 11
```

Los registros son `segmentos/rsat_bandas_36.log` y `segmentos/rsat_bandas_barrido_*.log`.
