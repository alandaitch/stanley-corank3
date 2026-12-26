# Teorema R′: el empaque justo para $n$ impar

9 de diciembre de 2026, revisado el mismo día. Claude Opus 5.5, a pedido de Alan Daitch. Ningún humano revisó este texto.

## Resultados

Esta nota extiende [TEOREMA_R.md](TEOREMA_R.md). Usa su notación: $N = n - 1$, $p = N/2$, la columna libre $F = (c, v, z)$, $\tau = V_3 - c$, $V' = V - v$, las condiciones (F) y (E), el Lema de frente y el Lema E. Fijamos $m$ impar, $\mu = (m-1)/2$ y $\delta = 2(n\mu - 2C - V - V_3)$.

El Teorema R pide (F): $\operatorname{acc}(F) \ge \min(\lfloor m/3 \rfloor, \tau)$. Esa cota viene del peor caso del Lema de frente. Con muchas verticales, ninguna $F$ cumple (F) y (E) a la vez. Esta nota acota la salida real del último par.

- **Teorema R′.** Sea $n \ge 5$ impar, $m$ impar y $C \ge 1$. Supongamos que una columna libre $F$ da un empaque justo, y que $F \ne (0, 0, m)$ si $\tau \ge 1$. Entonces DS′ tiene solución en modo plano (§1).
- **Corolario R′.** Con esa hipótesis y $V_3 \ge 1$, vale Stanley para todo $w \ge a$, sin unidades de $G_Q^0$.
- **Lema J.** En un empaque justo, cada caja tiene a lo sumo un tres y a lo sumo una celda libre (§2).
- **Lema S′.** Con un empaque justo, el Teorema P+ no produce pares G. Toda $R$ de los pares sale por a lo sumo 1 (§3). Lo propuso la revisión.
- **Proposición R′1.** Para cada $c$ con $0 \le c \le \delta + 1$, la columna $F = (c,\ \frac{m - \delta - 1}{2} - c,\ \delta + 1 - c)$ da un empaque justo si cabe (§5).
- **Cobertura.** [segmentos/r_prima.py](segmentos/r_prima.py) construyó y verificó 117.780 soluciones, sin fallas. Ningún par fue de tipo G, y la salida máxima fue 1. En los rangos medidos, tras R y R′ quedan solo la holgura $\Delta \le 1$ y la familia saturada (§6). Fuera de esos rangos queda otro tipo de vector (§7).
- **Revisión.** Una revisión independiente halló correctos los enunciados. Propuso la cota 1 del Lema S′. Ver [REVISION_TEOREMA_R_PRIMA.md](REVISION_TEOREMA_R_PRIMA.md).

## 1. Enunciado

**Empaque justo.** La columna libre $F = (c, v, z)$ da un **empaque justo** si cumple:

- $\tau \le N$;
- (E) con igualdad: $\Delta - z = \max(0,\ N - \tau - 2H)$.

Con $m$ impar y $\tau \le N$, vale $O(N, m, \tau) = N - \tau$ (TEOREMA_R, §3). Así, la igualdad dice que el empaque del Lema E no deja celdas de sobra.

**Hipótesis R′.** Hay $F = (c, v, z)$ con $c \le V_3$ y $v \le V$ que da un empaque justo y cumple

- (F1) $\operatorname{acc}(F) \ge \min(1,\ \tau)$.

Vale $\operatorname{acc}(F) = 0$ solo si $c = v = 0$. Con $\tau \ge 1$, (F1) excluye solo $F = (0, 0, m)$.

**Teorema R′.** Sea $n \ge 5$ impar y $m$ impar, con $C \ge 1$. Supongamos la hipótesis R′. Entonces DS′ tiene solución en modo plano para $(n, m, H, C, V, V_3)$, con $g_\ell = 0$. La columna libre es $F$.

**Corolario R′.** Sea una configuración con $|Q| = n \ge 5$ impar, $m$ impar, $C \ge 1$ y $V_3 \ge 1$. Supongamos que cada recta mixta de tres o más puntos es de tipo $(2,2)$, $(1,3)$, $(2,1)$ o $(1,2)$. Si su vector cumple la hipótesis R′, vale Stanley para todo $w \ge a$.

*Prueba del corolario.* Es la del Corolario R, con el Teorema R′ en lugar del Teorema R. $\square$

## 2. Lema J: las cajas del empaque justo

Tomamos el empaque de la prueba del Lema E (TEOREMA_R, §3), con $\alpha = 2H$ unos, $\beta = 2C + V'$ doses y $\tau$ treses.

**Lema J.** Supongamos un empaque justo. Entonces:

1. cada caja tiene a lo sumo un tres;
2. una caja con un tres está llena;
3. una caja sin tres está llena o tiene una sola celda libre.

*Prueba.* El reparto de treses pone un tres en $\tau$ cajas. Las otras $O = N - \tau$ cajas tienen resto $m$, impar. El empaque pone un uno en $\min(2H, O)$ de esas cajas. Luego cada caja tiene una parte par libre. Su suma es $Nm - 3\tau - O$.

- Si $O \ge 2H$, vale $\omega = O - 2H$, luego $2\beta = Nm - 3\tau - O$. Los doses llenan las partes pares. No quedan unos. Quedan libres las $O - 2H$ celdas sueltas de las cajas impares sin uno.
- Si $O < 2H$, vale $\omega = 0$: toda caja está llena. $\square$

**Consecuencia.** Sea $\delta_q$ la cantidad de celdas libres de la caja $q$. Por el Lema J, $x_q + \delta_q \le 1$. Sea un par de cajas $q, q'$. Ponemos $X = x_q + x_{q'}$ y $D = \delta_q + \delta_{q'}$. Vale $X + D \le 2$.

- *Teorema P+.* Vale $2x = 3X + \tilde D$, con $\tilde D = D$ en un par regular y $\tilde D = D \pm 1$ en uno cruzado (TEOREMA_P_MAS, §4). El máximo de $3X + \tilde D$ es 7, con $X = 2$. Luego todo par del Paso 1 tiene $x \le 3$.
- *Teorema P.* Vale $2E = 3X + D$ (SEGMENTOS, §8, Paso 1). Luego $E \le 3$.

## 3. Lema S′: la salida es a lo sumo 1

**Lema S′.** Sea $m$ impar, con $H + V' \ge 1$. Supongamos $x_q + \delta_q \le 1$ en toda caja. Corremos el Teorema P+ sin cambios. Entonces ningún par es de tipo G, S, P, W ni F. Toda $R$ sale por a lo sumo 1 en la solución final, y ningún par lleva colgante.

Un empaque justo cumple la hipótesis, por el Lema J.

*Prueba.*

1. *Paso 2.* Todo par del Paso 1 tiene $x \le 3$, por la consecuencia del Lema J. El punto 3 del Lema X lleva el par $A$ de $x_A = 1$ a 3, y el par $B$ de $x_B = 2$ a 0 (TEOREMA_P_MAS, §4).
2. *Paridad.* Vale $x + h + \nu = m - 2s$, que es impar.
3. *Tipos imposibles.* Leemos las condiciones de la tabla en orden (TEOREMA_P_MAS, §3).
   - G pide $x \equiv 2$, $h = \nu = 0$ y $s \ge 1$. Entonces $x$ es impar, y $x \equiv 5 \pmod 6$. Luego $x \ge 5$.
   - F pide $x \equiv 2$ y $h = \nu = s = 0$. Entonces $x = m$ es impar, y $x \ge 5$.
   - S, P y W piden $x \equiv 0$, $h = 0$ y $\nu$ impar. Entonces $x$ es par, y $x \equiv 0 \pmod 6$. El estado no es prohibido, luego $x \ge 6$.
4. *Salidas.* Quedan Z, Q, U−, U, U1, Y, Y1 y T. Con $x \le 3$, la tabla de salidas del Lema T da salida $\le 1$. En Z y Q vale $x/3 \le 1$. En U− con $\nu$ impar vale $a + 1 = 1$. En U− con $\nu$ par, en U y en U1 vale $a = 0$. En Y, Y1 y T vale $b + 1 = 1$.
5. *Normalización.* Sin pares G, M1 no actúa y el Paso 5 no corre. Por eso el Paso 6 no corre. Los déficits son de tipo T, con $x = 2$. El Paso 4 solo fusiona T con T. Deja Z con $x = 3$ y U con $x = 1$, de salidas 1 y 0. Así todo par conserva $x \le 3$, y los puntos 3 y 4 valen hasta el final.
6. *Colgantes.* El Lema T da $g = 1$ solo en P y G.
7. *Quita.* Quitar ternas no sube la salida. $\square$

**Teorema P.** Si $H = V' = 0$ y $\tau \ge 1$, los pares salen del Teorema P. Por la consecuencia del Lema J, vale $E \le 3$ en todo par. Con $m$ impar, $E = m - 2s$ es impar. Luego $E \in \{1, 3\}$: solo aparecen U y Z. F y G piden $E \equiv 2 \pmod 3$, que es imposible. M1 y M2 no se aplican. Toda $R$ sale por a lo sumo 1.

**Sin movidas.** La revisión probó algo más: un empaque justo tiene a lo sumo un par T. Un par T tiene $x = 2$ y $h \ge 1$.

- En un par regular, $2x = 4 = 3X + D$ pide una caja con $x_q = 1$ y otra con $\delta_q = 1$. Hay una celda libre, luego $O > 2H$, y cada caja tiene $h_q \le 1$. Por paridad, esas dos cajas tienen $h_q = 0$. Luego $h = 0$: el par no es T.
- Un par techo cumple $3X + D = 2x + 1 = 5$ con $X + D \le 2$: imposible.
- Solo el par piso puede ser T, y hay a lo sumo uno.

Así el Paso 4 tampoco actúa. La única movida posible es la del punto 3 del Lema X.

## 4. Prueba del Teorema R′

Sigue la prueba del Teorema R (TEOREMA_R, §1). Cambian dos pasos.

1. *Los pares.* El empaque es el del Lema J.
   - Si $H + V' \ge 1$, usamos el Teorema P+ sin cambios.
   - Si $H = V' = 0$ y $\tau \ge 1$, usamos el Teorema P. Aquí $p \ge 2$, como en el Teorema R.
   - Si $H = V' = \tau = 0$, solo hay cuadrados, como en el Teorema R.
2. *La regla de enfrentamiento de $R_{p-1}$ a $F$.* Por el Lema S′ y el párrafo del Teorema P, la última columna de los pares sale por a lo sumo 1. Su salida es además $\le \tau$: cada $2a$ de esa columna es de una terna distinta. Por (F1), $F$ la acepta.

Los demás pasos no cambian. $\square$

## 5. Proposición R′1

**Proposición R′1.** Sea $m$ impar y sea $0 \le c \le \delta + 1$. Ponemos $z = \delta + 1 - c$ y $v = (m - \delta - 1)/2 - c$. Supongamos

$$c \le V_3, \qquad 0 \le v \le V, \qquad \tau = V_3 - c \le N, \qquad z \le \Delta,$$

y $c + v \ge 1$ si $\tau \ge 1$. Entonces $F = (c, v, z)$ cumple la hipótesis R′.

*Prueba.* $\delta$ es par, luego $v$ es entero. Vale $3c + 2v + z = m$. La identidad $\Delta = n + \delta - 2H - V_3$ (TEOREMA_R, §6) da

$$\Delta - z = n - V_3 - 2H - 1 + c = N - \tau - 2H.$$

Como $z \le \Delta$, vale $N - \tau - 2H \ge 0$. Luego $\Delta - z = \max(0, N - \tau - 2H)$: el empaque es justo. Con $\tau \ge 1$, la condición $c + v \ge 1$ da $\operatorname{acc}(F) \ge 1$. Vale (F1). $\square$

La hipótesis $0 \le c \le \delta + 1$ pide $\delta \ge 0$, y $z \le \Delta$ pide $\Delta \ge 0$. En el modelo por punto valen las dos (TEOREMA_R, §6, saturación por punto). La versión anterior tomaba solo $c = \delta + 1$ y no pedía $\Delta \ge 0$. La revisión halló dos contraejemplos de esa versión fuera del modelo: $(5, 3, 0, 1, 3, 1)$ con $\delta = -2$, y $(5, 5, 1, 1, 4, 4)$ con $\Delta = -1$.

**La parte 3 del residuo del Teorema R.** Sus 71 vectores tienen $\delta = 0$ y $V \ge \mu - 1$ (TEOREMA_R, §6). Con $c = 1$, la Proposición R′1 da $F = (1, \mu - 1, 0)$ en los 71. Con $c = 0$ da $F = (0, \mu, 1)$ en 67. Los otros cuatro tienen $V < \mu$: tres con $V = 3$ y $\mu = 4$, uno con $V = 4$ y $\mu = 5$.

## 6. Cobertura computacional

**Lema S′.** El modo `lema_s` recorre todo vector con $m$ impar, $C \ge 1$, $V_3 \ge 1$ y $\Delta \ge 0$. No pide el modelo por punto: el Teorema R′ no lo usa. Para cada $F$ de la hipótesis R′ arma la solución y la verifica celda por celda. Corre el Teorema P+ sin cambios. Cuenta los pares G y las movidas tras el Paso 2. Mide la mayor salida de los pares tras el orden del Lema O, antes de la quita. En el Teorema P la mide en la solución final.

| $n$ | $m$ | vectores con R′ | $F$ construidas (P+ / P / solo cuadrados) | salida máxima 0 / 1 | fallas |
|---|---|---|---|---|---|
| 5 | 3 | 12 | 13 / 2 / 1 | 8 / 8 | 0 |
| 5 | 5 | 112 | 134 / 8 / 2 | 48 / 96 | 0 |
| 5 | 7 | 468 | 594 / 14 / 4 | 192 / 420 | 0 |
| 5 | 9 | 1.296 | 1.763 / 22 / 7 | 560 / 1.232 | 0 |
| 5 | 11 | 2.740 | 3.860 / 30 / 10 | 1.200 / 2.700 | 0 |
| 5 | 13 | 5.136 | 7.578 / 40 / 14 | 2.352 / 5.280 | 0 |
| 5 | 15 | 8.820 | 13.649 / 52 / 19 | 4.256 / 9.464 | 0 |
| 7 | 3 | 38 | 49 / 4 / 1 | 18 / 36 | 0 |
| 7 | 5 | 364 | 454 / 12 / 2 | 108 / 360 | 0 |
| 7 | 7 | 1.464 | 1.919 / 21 / 4 | 432 / 1.512 | 0 |
| 7 | 9 | 3.932 | 5.576 / 33 / 7 | 1.260 / 4.356 | 0 |
| 7 | 11 | 8.200 | 12.095 / 45 / 10 | 2.700 / 9.450 | 0 |
| 7 | 13 | 15.132 | 23.578 / 60 / 14 | 5.292 / 18.360 | 0 |
| 9 | 3 | 88 | 121 / 6 / 1 | 32 / 96 | 0 |
| 9 | 5 | 848 | 1.070 / 16 / 2 | 192 / 896 | 0 |
| 9 | 7 | 3.336 | 4.432 / 28 / 4 | 768 / 3.696 | 0 |
| 9 | 9 | 8.800 | 12.749 / 44 / 7 | 2.240 / 10.560 | 0 |
| 9 | 11 | 18.200 | 27.530 / 60 / 10 | 4.800 / 22.800 | 0 |

Total: 78.986 vectores y 117.780 construcciones. Ninguna construcción tuvo un par G, una movida tras el Paso 2 o un par con $x > 3$. La versión anterior pedía $\operatorname{acc}(F) \ge \min(2, \tau)$: cubría 63.709 vectores. La revisión rehízo la tabla con su propio programa: 353.340 soluciones verificadas, todas con salida $\le 1$.

**El residuo.** El modo `residuo` toma los vectores del modelo por punto sin hipótesis R. Prueba la hipótesis R′ en cada uno. Un vector con $\Delta \le 1$ y $C \ge p\mu - 1$ cuenta como saturado.

| $n$ | $m$ | residuo de R | cumplen R′ | quedan con $\Delta \le 1$ | quedan saturados | otros |
|---|---|---|---|---|---|---|
| 5 | 3 | 0 | 0 | 0 | 0 | 0 |
| 5 | 5 | 5 | 0 | 2 | 3 | 0 |
| 5 | 7 | 17 | 0 | 10 | 7 | 0 |
| 5 | 9 | 21 | 12 | 0 | 9 | 0 |
| 5 | 11 | 54 | 16 | 30 | 8 | 0 |
| 5 | 13 | 48 | 20 | 28 | 0 | 0 |
| 7 | 3 | 0 | 0 | 0 | 0 | 0 |
| 7 | 5 | 4 | 0 | 4 | 0 | 0 |
| 7 | 7 | 30 | 0 | 20 | 10 | 0 |
| 7 | 9 | 69 | 48 | 2 | 19 | 0 |
| 7 | 11 | 197 | 76 | 86 | 35 | 0 |
| 9 | 3 | 0 | 0 | 0 | 0 | 0 |
| 9 | 5 | 4 | 0 | 4 | 0 | 0 |
| 9 | 7 | 44 | 0 | 31 | 13 | 0 |
| 9 | 9 | 66 | 40 | 0 | 26 | 0 |
| 11 | 3 | 0 | 0 | 0 | 0 | 0 |
| 11 | 5 | 4 | 0 | 4 | 0 | 0 |
| 11 | 7 | 38 | 0 | 34 | 4 | 0 |
| total | | 601 | 212 | 255 | 134 | 0 |

Ningún vector quedó fuera de las dos familias. La hipótesis R′ cubre toda la parte 3 del residuo del Teorema R. También cubre parte de la holgura $\Delta \le 1$. Lo que queda tiene $V \le 3$. En la holgura $\Delta \le 1$, 251 de los 255 vectores tienen $V \le 1$ y $3 \nmid m$. Allí ninguna columna de ternas y verticales llena $F$ con a lo sumo $\Delta$ ceros. La revisión reprodujo esta tabla cifra por cifra. La cota 1 no agrega vectores del residuo.

## 7. Lo que falta

**Los modos del residuo.** [segmentos/modos_ds.py](segmentos/modos_ds.py) toma el residuo tras R y R′ con $n = 5, 7, 11$: 315 vectores. Corre DS′ con z3 en tres modos: plano, $es = 1$ y $ew = 1$. Verifica cada solución celda por celda.

| Familia | vectores | resueltos en modo plano | resueltos en algún modo | sin solución de DS′ |
|---|---|---|---|---|
| $\Delta \le 1$ | 220 | 113 | 220 | 0 |
| saturada | 95 | 38 | 91 | 4 |

Los cuatro sin solución son $(5,11,0,10,0,5)$, $(7,11,0,14,0,7)$, $(7,11,1,15,0,5)$ y $(7,11,0,16,0,3)$. DS″ los resuelve ([segmentos/ds_fallas.py](segmentos/ds_fallas.py); TEOREMA_R, §6).

**Las unidades.** Los modos $es$ y $ew$ usan solo la unidad $(n-3, 0, 0)$ de $G_Q^0$ (SEGMENTOS, §2). El Teorema S la obtiene del Lema 4 sin hipótesis extra: con $C \ge 1$ y $V_3 \ge 1$ vale $\operatorname{rk}(Q) = 3$ (SEGMENTOS, §3). Así, toda solución de DS′ da Stanley. DS″ usa además unidades de la cara $F$: pide un punto bueno o la Conjetura F′ (BANDAS, §3 y §5).

**Fuera de los rangos.** El vector $(9, 11, 0, 18, 0, 8)$ tiene $\Delta = 3$ y $\delta = 2$. Vale $C = p\mu - 2$: no es saturado. No cumple R ni R′. Con $V = 0$, toda $F$ es $(c, 0, m - 3c)$, y (E) justa pide $c + z \le \delta + 1 = 3$. Pero $c + z = m - 2c \ge 5$. DS′ lo resuelve en modo plano y con $es$ ([registro](segmentos/modos_ds_fuera.log)). Luego la descripción en dos familias vale solo en los rangos medidos.

**Lo que falta probar.**

- Un teorema de reducción con la cadena $es$ o el arreglo $ew$. Cubriría casi todo el residuo observado con la sola unidad $(n-3, 0, 0)$.
- Que DS″ resuelve los vectores sin solución de DS′, y la Conjetura F′.

## 8. Intentos fallidos

- **Cota 2 con una regla extra.** La versión anterior acotaba la salida por 2. Pedía que el par $j$ del Paso 5 no fuera dador en el Paso 4: un dador que después es $j$ podía salir por 3. La revisión mostró que ese caso no ocurre. Con $x \le 3$, todo dador acepta al par G. Con $m$ impar y empaque justo ni siquiera hay pares G (Lema S′).
- **La salida 2 en la fila T4.** La versión anterior la dejaba posible. Es imposible: la fila T4 pide un par G.

## 9. Reproducción

```bash
cd segmentos
python3 r_prima.py lema_s 5 3 15      # toda F de R′: construye, verifica y mide la salida
python3 r_prima.py lema_s 7 3 13
python3 r_prima.py lema_s 9 3 11
python3 r_prima.py residuo 5 3 13     # residuo del Teorema R: ¿cumple R′?
python3 r_prima.py residuo 7 3 11
python3 r_prima.py residuo 9 3 9
python3 r_prima.py residuo 11 3 7
python3 modos_ds.py r_prima_residuo_n5.log r_prima_residuo_n7.log r_prima_residuo_n11.log
python3 modos_ds.py 9,11,0,18,0,8 7,9,0,12,1,3 9,15,0,30,0,1   # fuera de los rangos
```

El programa usa `reduccion_r.py`, `p_mas.py` y `par_constructivo.py`. Corre el Teorema P+ sin cambios. Los registros son `segmentos/r_prima_*.log`, `segmentos/modos_ds.log` y `segmentos/modos_ds_fuera.log`.

La revisión independiente está en [REVISION_TEOREMA_R_PRIMA.md](REVISION_TEOREMA_R_PRIMA.md). Sus programas y registros están en [revision_r_prima/](revision_r_prima/).
