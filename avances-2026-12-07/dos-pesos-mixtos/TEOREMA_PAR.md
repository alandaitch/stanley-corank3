# Teorema m par

9 de diciembre de 2026. Claude Opus 5.5, a pedido de Alan Daitch. Ningún humano revisó este texto.

## Resultados

Seguimos el punto 1a con $|Q| = n$ impar. Las rectas mixtas de tres o más puntos son de tipo $(2,2)$, $(1,3)$, $(2,1)$ o $(1,2)$, con $w \ge a$. La notación es la de [TEOREMA_R.md](TEOREMA_R.md) y [TEOREMA_R_ES.md](TEOREMA_R_ES.md). Escribimos $n = 2p + 1$, $N = n - 1$ y $\Delta = nm - 4C - 2H - 2V - 3V_3$. Esta nota trata $m$ par. Ponemos $M = \lfloor m/3 \rfloor$ y $r = m - 3M$.

- **Lema R par.** Sea un vector del modelo por punto con $n \ge 5$ impar, $m$ par, $C \ge 1$ y $V_3 \ge 1$. Vale la hipótesis R, salvo en dos casos (§1):
  - (a1) $r = 2$, $V = 0$, $V_3 \ge M$ y $\Delta \le 1$;
  - (a2) $r = 1$, $V \le 1$, $V_3 \ge M$ y $\Delta = 0$.
- **Teorema m par.** En los casos a1 y a2 vale la hipótesis R-es o la R-ew. Basta una familia finita de candidatos (§2).
- **Prueba asistida.** El Lema R par tiene prueba a mano. La prueba del Teorema m par reduce su negación a una fórmula de Presburger. z3 la decide para todo $n$ y todo $m$ (§2).
- **Corolario m par.** Sea una configuración con $n \ge 5$ impar, $m$ par, $C \ge 1$ y $V_3 \ge 1$. Entonces vale Stanley para todo $w \ge a$. No hace falta ninguna hipótesis sobre $G_Q^0$ (§3).
- **Cómputo.** [segmentos/par.py](segmentos/par.py) recorre el modelo y construye cuadrículas. No halló fallas (§4).
- **Revisión.** Una revisión independiente no halló errores ni huecos. Halló siete detalles menores. Esta versión los corrige. Ver [REVISION_TEOREMA_PAR.md](REVISION_TEOREMA_PAR.md).
- **Lo que falta.** Nada con $m$ par. [TEOREMA_IMPAR.md](TEOREMA_IMPAR.md) prueba $m$ impar con $\delta > p$ (§5).

## 1. Lema R par

**El modelo por punto.** Es el de [busquedas_cuadrados/barrido.py](busquedas_cuadrados/barrido.py), función `factible` (FRANJA, §1). Usamos estas restricciones, entre otras. Cada punto $q$ de $Q$ tiene números $h_q, c_q, v_q, t_q \ge 0$ con $h_q + 2c_q + 2v_q + 3t_q \le m$, $c_q \le C$, $h_q \le H$ y $h_q + c_q \le n - 1$. Sus sumas son $2H$, $2C$, $V$ y $V_3$. Cada punto $b$ de peso $a$ tiene números $h_b, c_b, v_b, t_b \ge 0$ con $2h_b + 2c_b + v_b + t_b \le n$ y $v_b + c_b + 2t_b \le m - 1$. Sus sumas son $H$, $2C$, $2V$ y $3V_3$. Ponemos $\sigma_q = m - h_q - 2c_q - 2v_q - 3t_q \ge 0$. La suma de los $\sigma_q$ es $\Delta$.

**Paridad.** Como $m$ es par, vale $r \equiv M \pmod 2$. Así $r = 1$ da $M$ impar, y $r \in \{0, 2\}$ da $M$ par.

**Hechos del modelo.** Sea un vector del modelo por punto con $m$ par y $C \ge 1$.

- (H1) $t_q \le M$, pues $3t_q \le m$. Luego $V_3 \le nM$.
- (H2) $2C + H \le pm$. Cada punto $b$ de peso $a$ cumple $2h_b + 2c_b \le n$. Como $n$ es impar, $h_b + c_b \le p$. Sumamos en los $m$ puntos.
- (H3) $\Delta \equiv V_3 \pmod 2$, pues $nm$ es par.
- (H4) Al menos dos puntos de $Q$ tienen $c_q \ge 1$. En efecto, cada $c_q \le C$ y la suma es $2C \ge 2$.
- (H5) Sea $T$ la cantidad de puntos de $Q$ con $t_q = M$. Por (H1), $V_3 \le n(M - 1) + T$. Vale con todo $r$.
- (H6) Con $r = 1$, un punto con $t_q = M$ cumple $h_q + 2c_q + 2v_q \le 1$. Luego $c_q = v_q = 0$ y $h_q + \sigma_q = 1$. Así $T \le 2H + \Delta$. Por (H4), $T \le n - 2$.

**La regla de $O$ con $m$ par.** TEOREMA_R, §3, da la regla general de $O(K, m, \tau)$. Sea $K \ge 2$ par. Con $m$ par queda así:

- si $M$ es impar, $O = \max(\tau \bmod 2,\ \tau - K(M - 1))$, finito si $\tau \le KM$;
- si $M$ es par, $O = \tau \bmod 2$, finito si $\tau + (\tau \bmod 2) \le KM$.

*Prueba.* Una caja con $t$ treses tiene resto $m - 3t \equiv t \pmod 2$. Sea $j$ la cantidad de cajas con $t$ impar. Vale $\tau \equiv j \pmod 2$. Por TEOREMA_R, §3, con $j$ cajas de $t$ impar se alcanza toda suma $\tau \equiv j$ entre $j$ y la cota de abajo. Así $O$ es el menor $j$ que cumple la cota. Con $M$ impar, una caja con $t$ par lleva a lo sumo $M - 1$ treses. Así $\tau \le jM + (K - j)(M - 1) = K(M - 1) + j$. El menor $j$ es $\max(\tau \bmod 2, \tau - K(M - 1))$, pues $K(M - 1)$ es par. Con $M$ par, una caja con $t$ impar lleva a lo sumo $M - 1$ treses. La cota es $\tau \le KM - j$, y el menor $j$ es $\tau \bmod 2$. La hipótesis $K$ par sirve solo en el caso $M$ impar. $\square$

**Lema R par.** Sea un vector del modelo por punto con $n \ge 5$ impar, $m$ par, $C \ge 1$ y $V_3 \ge 1$. Vale la hipótesis R, salvo en a1 y a2. En a1 y a2 no vale R.

*Prueba.* Damos $F = (c, v, z)$ con $3c + 2v + z = m$, $c \le V_3$ y $v \le V$. Ponemos $\tau = V_3 - c$. Usamos $K = N$, que es par.

*Caso $V_3 < M$.* Ponemos $c = V_3$. Queda $\tau = 0$: (F) pide $\operatorname{acc}(F) \ge 0$, y vale $O(N, m, 0) = 0$. Así (E) es $z \le \Delta$. Ponemos $v = \min(V, \lfloor (m - 3V_3)/2 \rfloor)$.

- Si $v = V$, queda $z = m - 3V_3 - 2V$. Entonces $\Delta - z = 2(pm - 2C - H) \ge 0$ por (H2).
- Si no, $z = (m - 3V_3) \bmod 2 = V_3 \bmod 2$. Si $z = 1$, $V_3$ es impar, y (H3) da $\Delta \ge 1$.

*Caso $V_3 \ge M$ y $r = 0$.* Ponemos $F = (M, 0, 0)$, con acceso $\infty$. Como $M$ es par, $\tau \equiv V_3 \equiv \Delta$. (E) pide $\Delta \ge \max(0, \tau \bmod 2 - 2H)$. Basta $\Delta \ge \tau \bmod 2$: lo da la paridad. La finitud pide $\tau \le NM$, con $\tau$ par si $\tau = NM$. Lo dan (H1) y la paridad de $NM$.

*Caso $V_3 \ge M$ y $r = 2$.* Aquí $M$ es par.

- Si $V \ge 1$, ponemos $F = (M, 1, 0)$, con acceso $\infty$. (E) vale como con $r = 0$.
- Si $V = 0$, toda $F$ tiene $v = 0$ y $z = m - 3c \equiv 2 \pmod 3$. Luego $z \ge 2$.
  - Si $\Delta \le 1$, ninguna $F$ cumple $z \le \Delta$: es a1, y no vale R.
  - Si $\Delta \ge 2$, ponemos $F = (M, 0, 2)$, con acceso $M$. (F) vale. Si $\tau$ es impar, $\Delta$ es impar y $\Delta \ge 3$. Así $\Delta - 2 \ge \tau \bmod 2$. La finitud vale como con $r = 0$.

*Caso $V_3 \ge M$ y $r = 1$.* Aquí $M$ es impar y $O = \max(\tau \bmod 2, \tau - N(M - 1))$.

- Si $V \ge 2$, ponemos $F = (M - 1, 2, 0)$, con acceso $M$. (F) vale. Queda $\tau = V_3 - M + 1 \equiv \Delta$, y $\Delta \ge \tau \bmod 2$. Además $\tau - N(M - 1) = V_3 - n(M - 1)$, y (H5) y (H6) dan $V_3 - n(M - 1) \le T \le 2H + \Delta$. La finitud pide $V_3 \le nM - 1$. Lo dan (H5) y (H6): $V_3 \le n(M - 1) + n - 2$.
- Si $V \le 1$, toda $F$ tiene $z \ge 1$. En efecto, $c = M$ da $z = 1$. Con $c \le M - 1$ vale $2v + z \ge 4$ y $v \le 1$, luego $z \ge 2$.
  - Si $\Delta = 0$, ninguna $F$ cumple $z \le \Delta$: es a2, y no vale R.
  - Si $\Delta \ge 1$, ponemos $F = (M, 0, 1)$, con acceso $M$. (F) vale. Queda $\tau = V_3 - M \equiv \Delta + 1$. Si $\Delta$ es par, $\Delta \ge 2$ y $\Delta - 1 \ge 1$. Además $\tau - N(M - 1) = V_3 - n(M - 1) - 1 \le 2H + \Delta - 1$ por (H5) y (H6). La finitud pide $V_3 \le nM$: es (H1). $\square$

La función `f_R` de [segmentos/par.py](segmentos/par.py) da esta $F$.

## 2. Teorema m par

**Las hipótesis.** R-es y R-ew son las de TEOREMA_R_ES, §1. Usan un último par designado $Z^* = (s^*, h^*, \nu^*)$ y $O(N - 2, m, \tau^*)$. Vale $N - 2 = 2p - 2 \ge 2$, par.

**Por qué ayudan.** En a1 y a2, R falla por $z$: toda $F$ pide $z > \Delta$. Con R-es, la columna libre tiene altura $m - 2$. En a1 cabe $F = (M, 0, 0)$, y en a2 cabe $F = (M - 1, 1, 0)$: las dos con $z = 0$. Con R-ew, (E\*) suma 2 a la holgura.

**Los candidatos.** Para un entero $y$ ponemos $R_y = m - 3y$. Un candidato es un modo, una $F$ y $Z^* = (s, R_y - 2s, 0)$. Así $x^* = 3y$: la zona del último par lleva $y$ ternas por columna. Para cada $F$ ponemos $y_F = \min(y_{\max}, \lfloor (V_3 - c)/2 \rfloor)$, con $c$ la primera coordenada de $F$.

| caso | modo | $F$ | $y_{\max}$ | valores de $y$ | valores de $s$ |
|---|---|---|---|---|---|
| a1 | R-es | $(M, 0, 0)$ | $M$ | $y_F, y_F - 1, y_F - 2$ | $s_0, s_0 - 1, s_0 - 2, 1, 2, 3$ |
| a1 | R-ew | $(M, 0, 2)$ | $M$ | $y_F, y_F - 1, y_F - 2$ | $0, 1, 2, s_1$ |
| a2 | R-es | $(M - 1, 1, 0)$ | $M - 1$ | $y_F, y_F - 1, y_F - 2$ | $s_0, s_0 - 1, s_0 - 2, 1, 2, 3$ |
| a2 | R-ew | $(M, 0, 1)$ | $M$ | $y_F, y_F - 1, y_F - 2$ | $0, 1, 2, s_1$ |
| a2 | R-ew | $(M - 1, 1, 2)$ | $M$ | $y_F, y_F - 1, y_F - 2$ | $0, 1, 2, s_1$ |

Aquí $s_0 = \min(C - 1, \lfloor R_y/2 \rfloor)$ y $s_1 = \min(C, \lfloor (R_y - 1)/2 \rfloor)$. La función `candidatos` de [segmentos/par.py](segmentos/par.py) los lista en este orden.

**Teorema m par.** Sea un vector del modelo por punto con $n \ge 5$ impar, $m$ par, $C \ge 1$ y $V_3 \ge 1$, en el caso a1 o a2. Entonces algún candidato cumple su hipótesis, R-es o R-ew.

*Prueba.* El modo `z3` de [segmentos/par.py](segmentos/par.py) escribe la negación como fórmula. Los parámetros son $p$, $M$, $H$, $C$, $V$, $V_3$, $T$, $\Delta$ y un auxiliar $P$. Los hechos son:

- $p \ge 2$, $M \ge 1$, $C \ge 1$, $H, V, T, \Delta \ge 0$, $V_3 \ge M$ y $T \le n$;
- la identidad $4C + 2H + 2V + 3V_3 + \Delta = nm$;
- (H2) $2C + H \le pm$ y (H5) $V_3 \le n(M - 1) + T$; la revisión halló que (H2) sobra (REVISION_TEOREMA_PAR, O1);
- en a1: $M$ par, $V = 0$ y $\Delta \le 1$;
- en a2: $M$ impar, $V \le 1$, $\Delta = 0$ y (H6): $T \le 2H + \Delta$ y $T \le n - 2$.

Con $r$ fijo, $nm$, $pm$ y $n(M - 1)$ son lineales en $p$, $M$ y $P = pM$. La fórmula no fija $P = pM$. Pide solo $P \ge 2M$, $P \ge p$ y $P - p - 2M + 2 \ge 0$. Las tres valen con $P = pM$, pues $(p - 2)(M - 1) \ge 0$. Las hipótesis R-es y R-ew entran como las define TEOREMA_R_ES, §1. $O(N - 2, m, \tau^*)$ entra con la regla de la §1, con $(N - 2)M = 2P - 2M$. Así la fórmula es lineal, con cocientes y restos por 2 y por 3. Es de Presburger, que es decidible. La negación pide que ningún candidato sirva. z3 responde `unsat` en a1 y en a2. Como $P$ es libre, la respuesta vale en particular con $P = pM$. $\square$

**Control de la codificación.** El mismo modo compara las fórmulas con el programa antes de la prueba.

- Hipótesis: toda $(F, Z^*)$ de los vectores con $n \in \{5, 7\}$, $m \in \{4, 8, 10\}$, $C, H \le 6$, $V \le 2$, $V_3 \le 9$ y $\Delta \le 2$. Las fórmulas y `reduccion_es.admitidas` coinciden en las 207.276 elecciones.
- Candidatos: compara las listas de candidatos, con enteros y con z3, en todo vector a1 o a2 con $n \le 9$ y $m \le 16$. Coinciden en los 3.074 vectores. Los valores de las hipótesis se comparan solo en los vectores chicos del punto anterior.

El registro es `segmentos/par_z3.log`.

## 3. Corolario

**Corolario m par.** Sea una configuración con $|Q| = n \ge 5$ impar, $m$ par, $C \ge 1$ y $V_3 \ge 1$. Supongamos que cada recta mixta de tres o más puntos es de tipo $(2,2)$, $(1,3)$, $(2,1)$ o $(1,2)$. Entonces vale Stanley para todo $w \ge a$. No hace falta ninguna hipótesis sobre $G_Q^0$.

*Prueba.* El vector de una configuración está en el modelo por punto (SEGMENTOS, §4; CUADRADOS_UNO_TRES, §5). Fuera de a1 y a2, el Lema R par da la hipótesis R. El Corolario R da Stanley sin unidades (TEOREMA_R, §1). En a1 y a2, el Teorema m par da R-es o R-ew. El Corolario de TEOREMA_R_ES da Stanley. Con $h^* \ge 2$, R-es usa el Lema de orden de TEOREMA_R_ES, §2. Usa solo la unidad $(n - 3, 0, 0)$, que da el Lema 4. $\square$

Con $V_3 \ge 1$ vale $m \ge 3$, pues $3t_q \le m$. Así $m$ par da $m \ge 4$.

## 4. Cómputo

[segmentos/par.py](segmentos/par.py) recorre los vectores con $m$ par, $C \ge 1$ y $V_3 \ge 1$. Usa las cotas $\Delta \ge 0$, (H1) y (H2), no el modelo por punto. Fuera de a1 y a2 controla la $F$ del Lema R par, y así cubre más vectores que el modelo. En a1 y a2 consulta `factible` primero, y prueba los candidatos solo en el modelo. La revisión los probó también fuera del modelo. Con $n \le 7$ sirven en 825 de los 855 vectores a1 o a2 fuera del modelo. Con $n = 9$ sirven en 1.390 de 1.420. Los 60 restantes son de a2 y no están en el modelo (REVISION_TEOREMA_PAR, M1).

| modo | qué hace | rango | vectores | fallas |
|---|---|---|---|---|
| `par.py modelo 7 16` | la $F$ del lema, o un candidato | $5 \le n \le 7$, $m \le 16$ | 346.935 | 0 |
| `par.py modelo 9 20 9` | lo mismo | $n = 9$, $m \le 20$ | 2.235.558 | 0 |
| `par.py cuadriculas 7 12` | construye y verifica cada cuadrícula | $n \le 7$, $m \le 12$ | 88.235 | 0 |
| `par.py z3` | decide el Teorema m par | todo $n$ y todo $m$ | — | `unsat` |

Con $n \le 7$ y $m \le 16$, la $F$ del lema sirve en 345.510 vectores. En a1, R-es sirve en 192 vectores y R-ew en 11 más. En a2, R-es sirve en 234 y R-ew en 16 más. Los otros 972 vectores no están en el modelo. Con $n = 9$ y $m \le 20$, la $F$ del lema sirve en 2.232.612 vectores. En a1, R-es sirve en 717 y R-ew en 31 más. En a2, R-es sirve en 488 y R-ew en 14 más. Los otros 1.696 no están en el modelo.

El modo `cuadriculas` usa `reduccion_r.construir` y `reduccion_es.construir`. Los dos arman la cuadrícula y la verifican celda por celda. Con $n \le 7$ y $m \le 12$ armó 88.082 cuadrículas por R, 147 por R-es y 6 por R-ew.

## 5. $m$ impar

Aquí $\delta = p\mu + 1 - C$, como en FRANJA. Con $m$ impar y $\delta \le p$, FRANJA da una solución de DS′, de DS″ o la cuadrícula de su §4. Con $k \ge 1$ bandas, Stanley pide unidades de la cara $F$ (TEOREMA_R_SAT_BANDAS). Con $n \ge 19$, esas unidades siguen abiertas (FRANJA, §8).

Con $\delta > p$ recorrimos el modelo por punto con $n = 5$ y $m \le 17$, $n = 7$ y $m \le 15$, y $n = 9$ y $m \le 13$. Todo vector sin R cumple R′, R-es o R-ew. Las fallas de R son de dos clases:

- $V \le 1$ y $\Delta \le 1$, como a1 y a2. Las cubren R-es o R-ew.
- $V \ge 3$ y $\delta_R \le 2$, con $\delta_R = 2(n\mu - 2C - V - V_3)$. Las cubre R′.

La revisión reproduce las dos clases con [revision_par/impar_fuera.py](revision_par/impar_fuera.py). Los registros son `revision_par/impar_fuera_n*.log`. [TEOREMA_IMPAR.md](TEOREMA_IMPAR.md) prueba el patrón para todo $n$ y $m$, con diez candidatos y z3.

## 6. Reproducción

Desde `segmentos/`:

```
python3 par.py z3                  # compara las fórmulas con el programa y decide a1 y a2
python3 par.py modelo 7 16         # 5 <= n <= 7, m par <= 16
python3 par.py modelo 9 20 9       # n = 9, m par <= 20
python3 par.py cuadriculas 7 12    # construye y verifica, n <= 7, m par <= 12
```

Los registros son `segmentos/par_*.log`.
