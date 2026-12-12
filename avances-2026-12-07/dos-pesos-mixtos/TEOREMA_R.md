# Teorema R: $n$ impar por reducción a $n - 1$

8 de diciembre de 2026, revisado el 9 de diciembre. Claude Opus 5.5, a pedido de Alan Daitch. Ningún humano revisó este texto.

## Resultados

Seguimos el punto 1a con $|Q| = n$ impar. Las rectas mixtas de tres o más puntos son de tipo $(2,2)$, $(1,3)$, $(2,1)$ o $(1,2)$, con $w \ge a$. La notación es la de [SEGMENTOS.md](SEGMENTOS.md) y [TEOREMA_P_MAS.md](TEOREMA_P_MAS.md). Con $n$ par, los Teoremas P y P+ resuelven DS′. Con $n$ impar, DS′ puede fallar (SEGMENTOS, §10). Esta nota reduce gran parte del caso impar al caso par.

- **Teorema R.** Sea $n \ge 5$ impar, con $C \ge 1$. Supongamos que una columna libre $F$ cumple las condiciones (F) y (E) de la §1. Entonces DS′ tiene solución en modo plano: $es = ew = 0$.
- **Corolario R.** Con esa hipótesis y $V_3 \ge 1$, vale Stanley para todo $w \ge a$. No hace falta ninguna unidad de $G_Q^0$.
- **Lema de frente.** La condición (F) basta para que la columna libre acepte la última columna de los pares (§2).
- **Lema E.** La condición (E) es el criterio exacto para repartir lo demás en $n - 1$ puntos. Con $m$ impar tiene una forma cerrada (§3).
- **Proposición R1.** Sea $q^* \in Q$ fuera de todo cuadrado y de toda recta $(2,1)$. Supongamos que $q^*$ está en a lo sumo una recta $(1,2)$. Entonces vale la hipótesis R. Con $3 \nmid m$ puede estar en dos rectas $(1,2)$ (§4).
- **Cobertura.** [segmentos/reduccion_r.py](segmentos/reduccion_r.py) recorre el modelo por punto con $n = 5, 7, 9, 11$. De 156.518 vectores, 811 no cumplen la hipótesis R: son el residuo. Cada una de las 198.074 $F$ admitidas de los rangos con construcción dio una cuadrícula verificada. DS′ resolvió todo el residuo salvo cuatro vectores. DS″ resolvió esos cuatro (§5).
- **El residuo.** Tiene tres partes: la holgura $\Delta \le 1$, la familia saturada y una parte con $\delta = 0$. La Proposición R2 decide la hipótesis R con $\delta = 0$. El Teorema R′ de [TEOREMA_R_PRIMA.md](TEOREMA_R_PRIMA.md) cubre la tercera parte (§6).
- **Revisión.** Una revisión independiente rehízo las pruebas y la cobertura. Escribió su propio verificador. No halló errores en las pruebas. Ver [REVISION_TEOREMA_R.md](REVISION_TEOREMA_R.md).
- **Lo que falta.** Probar que DS′ o DS″ resuelve todo vector del residuo. Describir el residuo con una fórmula cerrada (§6).

## 1. Enunciado

Ponemos $p = (n-1)/2$ y $N = n - 1 = 2p$. La holgura es $\Delta = nm - 4C - 2H - 2V - 3V_3$. Con $m$ impar ponemos $\mu = (m-1)/2$ y $\delta = 2(n\mu - 2C - V - V_3)$. Una solución de DS′ está en **modo plano** si $es = ew = 0$.

**La columna libre.** Sin cadena es ni arreglo ew, la columna $n - 1$ tiene altura $m$ (SEGMENTOS, §2). Sin colgante, lleva de arriba abajo $c$ ternas, $v$ verticales y $z$ ceros sueltos. Vale $3c + 2v + z = m$. Escribimos $F = (c, v, z)$.

**Acceso de la columna libre.** Es el menor $b$ con la fila $3b$ de $F$ nula. Si no hay ninguno, vale $\infty$ (TEOREMA_P_MAS, §3). Las filas $3b$ con $b < c$ llevan $2a$. La fila $3c$ es la $a$ de la primera vertical, un cero o no existe. La fila $3c + 3$ es el cero de la segunda vertical, un cero o no existe. Una fila que no existe no es nula. Luego:

$$\operatorname{acc}(F) = \begin{cases} c & \text{si } v = 0 \text{ y } z \ge 1,\\ c + 1 & \text{si } v = 1 \text{ y } z \ge 2, \text{ o si } v \ge 2,\\ \infty & \text{en los demás casos.}\end{cases}$$

**Restos impares.** Repartimos $\tau$ treses en $N$ cajas de capacidad $m$, con a lo sumo $\lfloor m/3 \rfloor$ por caja. Una caja con $t$ treses tiene resto $m - 3t$. Sea $O(N, m, \tau)$ la menor cantidad posible de cajas con resto impar. Si $\tau > N \lfloor m/3 \rfloor$, ponemos $O = \infty$. La §3 da la regla exacta.

**Hipótesis R.** Hay $F = (c, v, z)$ con $c \le V_3$ y $v \le V$ que cumple, con $\tau = V_3 - c$:

- (F) $\operatorname{acc}(F) \ge \min\bigl(\lfloor m/3 \rfloor,\ \tau\bigr)$;
- (E) $\Delta - z \ge \max\bigl(0,\ O(N, m, \tau) - 2H\bigr)$.

Llamamos **admitida** a una $F$ que cumple (F) y (E).

**Teorema R.** Sea $n \ge 5$ impar, con $C \ge 1$. Supongamos la hipótesis R. Entonces DS′ tiene solución en modo plano para $(n, m, H, C, V, V_3)$, con $g_\ell = 0$. La columna libre es $F$.

**Corolario R.** Sea una configuración con $|Q| = n \ge 5$ impar, $C \ge 1$ y $V_3 \ge 1$. Supongamos que cada recta mixta de tres o más puntos es de tipo $(2,2)$, $(1,3)$, $(2,1)$ o $(1,2)$. Si su vector cumple la hipótesis R, vale Stanley para todo $w \ge a$.

*Prueba del corolario.* El Teorema R da una solución de DS′ en modo plano. El Teorema S da Stanley, pues $C \ge 1$ y $V_3 \ge 1$ (SEGMENTOS, §3). En modo plano no usa unidades de $G_Q^0$. La columna libre tiene $c' = c \le V_3$ ternas, con $3c \le m$. $\square$

*Prueba del Teorema R.* Sea $F = (c, v, z)$ admitida. Ponemos $V' = V - v$ y $\tau = V_3 - c$.

1. *Los pares.* Por (E) y el Lema E (§3), hay enteros $k_q, h_q, v_q, x_q \ge 0$ para $N$ puntos. Cumplen $h_q + 2k_q + 2v_q + 3x_q \le m$, con sumas $2C$, $2H$, $V'$ y $\tau$. Estos perfiles pueden salir del modelo por punto: pueden violar $k_q \le C$, $h_q \le H$ o $k_q + h_q \le N - 1$. No importa. P+ usa solo las condiciones por punto de capacidad y las sumas (TEOREMA_P_MAS, §1, frase final). P usa $k_q \le N - 1$ solo con $p = 1$ (SEGMENTOS, §8, "Alcance de las hipótesis").
   - Si $H + V' \ge 1$, el Teorema P+ da una solución de DS′ para $N$ columnas.
   - Si $H = V' = 0$ y $\tau \ge 1$, la da el Teorema P. Usamos $C \ge 1$. Aquí $p \ge 2$, pues $n \ge 5$. Es el único uso de $n \ge 5$. Con $n = 3$ la construcción falla en 29 de 11.885 casos de la revisión, todos en esta rama.
   - Si $H = V' = \tau = 0$, solo hay cuadrados. Formamos parejas con $k_q$ de igual paridad, como en el Paso 1 del Teorema P. La pareja da $s = (k_q + k_{q'})/2 \le \lfloor m/2 \rfloor$. Las zonas llevan solo ceros. No hay $2a$, y la regla de enfrentamiento no pide nada.
2. *La columna libre.* Agregamos $F$ como columna $n - 1$. Su altura es $m = 3c + 2v + z$, con $\gamma_{n-1} = g_\ell = 0$.
3. *El conteo.* Las sumas de los pares valen $C$, $H$, $\tau$ y $V' + \sum_k g_k$. Con $F$ quedan $V_3$ ternas y $V + \sum_k g_k$ verticales. Es el conteo de DS′ con $es = ew = g_\ell = 0$.
4. *La regla de enfrentamiento.* Entre columnas de los pares vale por la solución de $N$ columnas. De $R_{p-1}$ a $F$ vale por el Lema de frente (§2). $F$ es la última columna: sus $2a$ no tienen regla. La regla de la última columna pide algo solo si $\gamma_{n-1} = 1$. $\square$

## 2. Lema de frente

**Lema de frente.** Sea una solución de DS′ para $N$ columnas, con $N$ par. Sea $R$ su última columna y $\tau$ su cantidad total de ternas. Entonces las $2a$ de $R$ están en las filas $3b$ con $b < e$, para algún $e \le \min(\lfloor m/3 \rfloor, \tau)$. Luego la columna libre acepta a $R$ si cumple (F).

*Prueba.* $R$ es la última columna. La regla de la última columna da $v_R = z_R = 0$ si $\gamma_R = 1$ (SEGMENTOS, §2). Así sus $2a$ están en las filas $3b$ con $b < e = c_R + \gamma_R$. Su altura cumple $3c_R + 2v_R + z_R + 3\gamma_R = E_R$. Además $E_R = m - \ell + t + 2g$. Con $g = 0$ vale $t \le h \le \ell$. Con $g = 1$ vale $t = 0$ y $s \ge 1$, luego $\ell = 2s + h \ge 2 + t$. En los dos casos $E_R \le m$, luego $3e \le m$. Cada una de esas $2a$ es de una terna distinta, luego $e \le \tau$. La regla de enfrentamiento pide celdas no nulas en $F$ en las filas $3b$ con $b < e$. Las filas $3b$ con $b < \operatorname{acc}(F)$ no son nulas. Basta $e \le \operatorname{acc}(F)$, y (F) lo da. $\square$

**Observación.** (F) mira el peor caso. Con $v \ge 3$ vale $\operatorname{acc}(F) = c + 1 \le \lfloor m/3 \rfloor - 1$ para todo $c$. Una $R$ con $e = \lfloor m/3 \rfloor$ no enfrentaría a esa $F$. La revisión halló $e = \min(\lfloor m/3 \rfloor, \tau) > 0$ en 238.048 de sus 396.148 construcciones. En las demás, $e$ vale 0 o queda debajo de la cota. El Teorema R′ acota la $e$ que dan P y P+ con un empaque justo ([TEOREMA_R_PRIMA.md](TEOREMA_R_PRIMA.md)).

## 3. Lema E: el empaque

**Lema E.** Sean $N, m \ge 1$ y $\alpha, \beta, \tau \ge 0$ enteros. Sea $\omega = Nm - \alpha - 2\beta - 3\tau$. Hay $N$ cajas con $u_i$ unos, $d_i$ doses y $t_i$ treses, con $u_i + 2d_i + 3t_i \le m$ y sumas $\alpha$, $\beta$ y $\tau$, si y solo si

$$\omega \ge \max\bigl(0,\ O(N, m, \tau) - \alpha\bigr).$$

*Prueba.* Sea $O = O(N, m, \tau)$.

(Si.) La hipótesis da $\omega \ge O - \alpha$, con $\omega$ finito. Luego $O < \infty$. Tomamos un reparto de treses con $O$ restos impares. Ponemos un uno en $\min(\alpha, O)$ de esas cajas. Ahora cada caja tiene una parte par libre. Su suma es $Nm - 3\tau - O$. Por la hipótesis, $2\beta \le Nm - 3\tau - O$: los doses caben en las partes pares. Los unos que quedan caben en el espacio libre, pues $\omega \ge 0$.

(Solo si.) Vale $\omega \ge 0$. Sea un empaque. Al menos $O$ cajas tienen resto $m - 3t_i$ impar. Una de esas cajas sin unos tiene un hueco impar, luego de al menos una celda. A lo sumo $\alpha$ de ellas tienen unos. Luego $\omega \ge O - \alpha$. $\square$

**Uso.** Tomamos $\alpha = 2H$, $\beta = 2C + V'$ y $\tau = V_3 - c$. Repartimos los doses de cada caja entre $k_q$ y $v_q$ con sumas $2C$ y $V'$. Cada caja es un punto con $h_q + 2k_q + 2v_q + 3x_q \le m$. La suma $4C + 2H + 2V + 3V_3$ vale $nm - \Delta$. Luego $\omega = \Delta - z$, y (E) es la condición del lema.

**Regla para $O$.** Sea $m \ge 3$. Una caja tiene resto impar si $t$ y $m$ tienen distinta paridad. Sea $M = \lfloor m/3 \rfloor$. Sean $M_i$ el mayor impar $\le M$ y $M_p$ el mayor par $\le M$. Con $j$ cajas de $t$ impar se alcanzan las sumas $\tau \equiv j \pmod 2$ con $j \le \tau \le j M_i + (N - j) M_p$. Si $m$ es par, $O$ es el menor $j$ factible. Si $m$ es impar, $O$ es $N$ menos el mayor $j$ factible. El programa calcula $O$ por programación dinámica. La revisión controló esta regla con programación dinámica y fuerza bruta.

**Formas cerradas de (E).**

- Con $m$ impar y $\tau \le N$ vale $O = N - \tau$: un tres por caja. Entonces (E) equivale a $z \le \Delta$ y $\beta + \tau \le N\mu$. Con $3c + 2v + z = m$, la segunda condición es $c + z \le \delta + 1$.
- Con $m$ par, $m \ge 6$ y $\tau \le 2N$ vale $O = \tau \bmod 2$. Entonces (E) equivale a $z \le \Delta$.

*Prueba.* En el primer caso, $\omega \ge O - \alpha$ es $Nm - 2\beta - 3\tau \ge N - \tau$. Eso es $\beta + \tau \le N\mu$. Sustituimos $\beta = 2C + V - v$, $\tau = V_3 - c$ y $2v = m - 3c - z$. Queda $c + z \le \delta + 1$. En el segundo caso, $N$ y $m$ son pares. Luego $\omega$ tiene la paridad de $\tau$. Así $\omega \ge 0$ da $\omega \ge O$. $\square$

## 4. Proposición R1: un punto sin cuadrados

**Proposición R1.** Sea $n \ge 5$ impar. Sean $k_q, h_q, v_q, x_q$ las cantidades de cuadrados y de rectas $(2,1)$, $(1,2)$ y $(1,3)$ por $q \in Q$. Supongamos que algún $q^*$ cumple $k_{q^*} = h_{q^*} = 0$ y una de estas condiciones:

1. $v_{q^*} \le 1$;
2. $v_{q^*} = 2$ y $3 \nmid m$;
3. $3V_3 + 2v_{q^*} \le m$.

Entonces vale la hipótesis R.

*Prueba.* Las rectas por $q$ cortan $T$ en conjuntos disjuntos: $h_q + 2k_q + 2v_q + 3x_q \le m$. Ponemos $v = v_{q^*}$. Empezamos con $F = (x_{q^*}, v, z)$, con $z = m - 3x_{q^*} - 2v \ge 0$. Mientras $z \ge 3$ y otro punto tenga una terna, la pasamos a $F$. Ese punto gana holgura. Al terminar, vale $z \le 2$ o no quedan ternas fuera de $F$.

Los otros $N$ puntos cumplen sus capacidades. Sus sumas son $2C$, $2H$, $V - v$ y $V_3 - c$. Por el Lema E vale (E). Falta (F). Si no quedan ternas fuera de $F$, vale $\tau = 0$ y (F) es trivial. En el caso 3 eso pasa siempre. Si no, vale $z \le 2$, y $c = \lfloor (m - 2v)/3 \rfloor$.

- Con $v = 0$: $\operatorname{acc}(F) \ge c = \lfloor m/3 \rfloor$.
- Con $v = 1$: $\operatorname{acc}(F) \ge c + 1 = \lfloor (m + 1)/3 \rfloor \ge \lfloor m/3 \rfloor$.
- Con $v = 2$ y $3 \nmid m$: $\operatorname{acc}(F) = c + 1 = \lfloor (m - 1)/3 \rfloor = \lfloor m/3 \rfloor$. $\square$

**Corolario R1.** Sea una configuración con $|Q| = n \ge 5$ impar, $C \ge 1$ y $V_3 \ge 1$. Las rectas mixtas son de los cuatro tipos de arriba. Supongamos que algún $q^* \in Q$ cumple $k_{q^*} = h_{q^*} = 0$ y una de las condiciones 1, 2 o 3. Entonces vale Stanley para todo $w \ge a$.

*Prueba.* La Proposición R1 da la hipótesis R. El Corolario R da Stanley. $\square$

## 5. Cobertura computacional

[segmentos/reduccion_r.py](segmentos/reduccion_r.py) recorre todo vector del modelo por punto con $C \ge 1$ y $V_3 \ge 1$. El modelo es el de [CUADRADOS_UNO_TRES.md](CUADRADOS_UNO_TRES.md), §5. Para cada vector busca las $F$ admitidas. Si hay alguna, construye la solución con cada una: P o P+ para los pares, $F$ al final. Verifica cada cuadrícula celda por celda para todo $w \ge a$. El orden de los pares es el de P o P+, sin permutar.

**La familia saturada.** Son los vectores con $m$ impar y $C \ge p\mu - 1$. Con $C = p\mu + 1$ la hipótesis R falla siempre. En efecto, cada caja del Lema E admite a lo sumo $\mu$ doses. Hacen falta $\beta \ge 2C = N\mu + 2$. Sin cadena es, $C = p\mu$ pone $\mu$ cuadrados en cada par, y su zona tiene altura 1. Entonces las ternas solo caben en la columna libre o en colgantes.

**Clases del residuo.** Un vector del residuo cuenta como saturado si es de la familia saturada. Si no, cuenta en $\Delta \le 1$ o en "otros". La revisión clasificó primero por $\Delta \le 1$. Sus totales coinciden con los nuestros.

| $n$ | $m$ | vectores | con hipótesis R | $F$ construidas | residuo | $\Delta \le 1$ | saturado | otros | DS′ | DS″ |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 4 | 27 | 27 | 44 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 5 | 152 | 147 | 358 | 5 | 2 | 3 | 0 | 5 | 0 |
| 5 | 6 | 441 | 441 | 1.109 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 7 | 950 | 933 | 2.644 | 17 | 10 | 7 | 0 | 17 | 0 |
| 5 | 8 | 1.730 | 1.706 | 5.856 | 24 | 24 | 0 | 0 | 24 | 0 |
| 5 | 9 | 2.644 | 2.623 | 9.315 | 21 | 12 | 9 | 0 | 21 | 0 |
| 5 | 10 | 3.846 | 3.823 | 15.705 | 23 | 23 | 0 | 0 | 23 | 0 |
| 5 | 11 | 5.261 | 5.207 | 24.738 | 54 | 46 | 8 | 0 | 53 | 1 |
| 5 | 12 | 6.897 | 6.897 | 33.999 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 13 | 8.720 | 8.672 | — | 48 | 48 | 0 | 0 | 48 | 0 |
| 7 | 4 | 54 | 54 | 87 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | 5 | 343 | 339 | 907 | 4 | 4 | 0 | 0 | 4 | 0 |
| 7 | 6 | 1.217 | 1.217 | 3.416 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | 7 | 3.060 | 3.030 | 9.494 | 30 | 20 | 10 | 0 | 30 | 0 |
| 7 | 8 | 6.303 | 6.265 | 23.523 | 38 | 38 | 0 | 0 | 38 | 0 |
| 7 | 9 | 11.080 | 11.011 | 39.254 | 69 | 31 | 19 | 19 | 69 | 0 |
| 7 | 10 | 17.634 | 17.566 | — | 68 | 68 | 0 | 0 | 68 | 0 |
| 7 | 11\* | 25.889 | 25.692 | — | 197 | 136 | 35 | 26 | 194 | 3 |
| 9 | 4 | 78 | 78 | 127 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | 5 | 535 | 531 | 1.464 | 4 | 4 | 0 | 0 | 4 | 0 |
| 9 | 6 | 2.094 | 2.094 | 6.232 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | 7 | 5.916 | 5.872 | 19.802 | 44 | 31 | 13 | 0 | 44 | 0 |
| 9 | 8 | 13.317 | 13.260 | — | 57 | 57 | 0 | 0 | 57 | 0 |
| 9 | 9 | 25.498 | 25.432 | — | 66 | 14 | 26 | 26 | 66 | 0 |
| 11 | 4 | 102 | 102 | — | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | 5\*\* | 725 | 721 | — | 4 | 4 | 0 | 0 | 4 | 0 |
| 11 | 6 | 3.001 | 3.001 | — | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | 7\*\* | 9.004 | 8.966 | — | 38 | 34 | 4 | 0 | 38 | 0 |
| total | | 156.518 | 155.707 | 198.074 | 811 | 606 | 134 | 71 | 807 | 4 |

Con $m = 3$ no hay vectores. Las columnas DS′ y DS″ cuentan los vectores del residuo que cada método resolvió. DS′ admite los tres modos: plano, $es$ y $ew$. Cada solución pasó el verificador celda por celda.

\* Nuestro recorrido completo de $n = 7$ y $m = 11$ no terminó en dos horas. [segmentos/residuo_rapido.py](segmentos/residuo_rapido.py) mira el modelo solo fuera de la hipótesis R. Da el residuo y sus clases. Los vectores y la hipótesis R de esa fila son de la revisión. En DS′, 76 vectores salen de las construcciones del Teorema R′ y 118 de [segmentos/modos_ds.py](segmentos/modos_ds.py). [segmentos/ds_fallas.py](segmentos/ds_fallas.py) resuelve los otros tres con DS″.

\*\* DS′ por [segmentos/modos_ds.py](segmentos/modos_ds.py).

**Construcciones.** Las 198.074 $F$ admitidas de los rangos con construcción dieron cuadrículas verificadas. La revisión rehízo cada una dos veces, con su propio empaque. Usó P y P+ del autor como cajas negras. Verificó cada cuadrícula con tres verificadores, uno propio. Las 396.148 cuadrículas pasaron. Usaron P+ 389.522 veces, P 5.118 veces y la rama de solo cuadrados 1.508 veces.

**Residuo con $m$ par.** En todos los rangos tiene solo vectores con $\Delta \le 1$. La forma cerrada de la §3 lo hace esperable: con $m$ par, (E) pide solo $z \le \Delta$.

## 6. El residuo

Es el conjunto de vectores del modelo por punto sin $F$ admitida. En los rangos de la §5 tiene tres partes:

1. holgura $\Delta \le 1$, el terreno de [BANDAS.md](BANDAS.md);
2. la familia saturada, con toda holgura;
3. $m \ge 9$ impar, $C \le p\mu - 2$, $\delta = 0$, $V_3 \ge 4$ y $\Delta \ge 2$. Son 19 vectores con $n = 7$ y $m = 9$, 26 con $n = 7$ y $m = 11$, y 26 con $n = 9$ y $m = 9$. Doce de estos últimos tienen $H = 1$, como $(9, 9, 1, 8, 16, 4)$.

**Saturación por punto.** Con $m$ impar vale $\delta \ge 0$.

*Prueba.* Cada punto $q$ cumple $h_q + 2k_q + 2v_q + 3x_q \le 2\mu + 1$. Luego $k_q + v_q + x_q \le \mu$. Sumamos sobre $Q$: $2C + V + V_3 \le n\mu$. $\square$

La resta da la identidad $\Delta = n + \delta - 2H - V_3$.

**Proposición R2.** Sea $m \ge 5$ impar, con $V_3 \ge 1$, $\delta = 0$ y $\Delta \ge 2$. Entonces vale la hipótesis R si y solo si $V \ge \mu - 1$ y, con $m \ge 9$, $V_3 \le 3$.

*Prueba.* Por la identidad, $V_3 = n - 2H - \Delta \le n - 2$. Luego $\tau < N$. Por la forma cerrada, (E) equivale a $z \le \Delta$ y $c + z \le 1$. Como $m$ es impar, $c + z$ es impar. Luego $c + z = 1$, y $z \le \Delta$ vale. Las $F$ posibles son $(0, \mu, 1)$ y $(1, \mu - 1, 0)$.

- $(0, \mu, 1)$ tiene acceso 1. Es admitida si $V \ge \mu$ y, además, $V_3 = 1$ o $m = 5$.
- $(1, \mu - 1, 0)$ tiene acceso 2 si $m \ge 7$, e $\infty$ si $m = 5$. Es admitida si $V \ge \mu - 1$ y, con $m \ge 9$, $V_3 - 1 \le 2$.

La admisión de la primera implica la de la segunda. $\square$

**Consecuencias.**

- Los 71 vectores de la parte 3 tienen $V \ge \mu - 1$. La Proposición R2 los excluye por $V_3 \ge 4$. Con $n = 7$, la identidad da $H = 0$. Con $n = 9$ admite $H = 1$. La versión anterior de esta nota decía $H = 0$: miraba solo $n = 7$.
- La revisión controló la Proposición R2 en los 663 vectores con $\delta = 0$ y $\Delta \ge 2$ de los rangos. También en 4.984 vectores con $nm \le 150$. El residuo con $\delta = 0$ no se achica: con $n = 11$ y $m = 13$ tiene 372 vectores.
- El Teorema R′ cubre toda la parte 3 en los rangos de la §5. Con $\delta = 0$ y $V \ge \mu - 1$ admite $F = (1, \mu - 1, 0)$ para todo $V_3$ (TEOREMA_R_PRIMA, Proposición R′1).

**La traba.** Con $m$ impar, toda caja sin unos y con $t$ par pierde una celda. Los unos vienen de las rectas $(2,1)$. Los treses son las ternas que la columna libre no toma. Si la columna libre toma muchas ternas, quedan cajas con $t = 0$, y falla (E). Si toma verticales en su lugar, baja su acceso, y falla (F). Las tres partes son casos de esa traba.

**DS′ en el residuo.** En los rangos de la §5, DS′ falla en cuatro vectores:

| vector | $\Delta$ | $C$ | bandas de DS″ | unidades de DS″ |
|---|---|---|---|---|
| $(5, 11, 0, 10, 0, 5)$ | 0 | $p\mu$ | $[1, 1]$ | $U = \{0, 1, 2\}$ |
| $(7, 11, 0, 14, 0, 7)$ | 0 | $p\mu - 1$ | $[1, 1, 1]$ | $U = \{0, \dots, 4\}$ |
| $(7, 11, 1, 15, 0, 5)$ | 0 | $p\mu$ | $[1, 1, 1]$ | $U = \{0, \dots, 4\}$ |
| $(7, 11, 0, 16, 0, 3)$ | 4 | $p\mu + 1$ | $[1, 1, 0]$ | $U = \{0, \dots, 3\}$ |

Los cuatro tienen $m = 11$ y $V = 0$. DS″ los resuelve ([segmentos/ds_fallas.py](segmentos/ds_fallas.py)). La revisión obtuvo lo mismo con su modelo. Fuera de los rangos, $(9, 11, 0, 21, 0, 3)$ tampoco tiene solución de DS′. También tiene $C = p\mu + 1$. Con $C \ge p\mu + 2$ aparece el exceso de SEGMENTOS, §7. Allí la Proposición E pide unidades fuera de $(n - 3, 0, 0)$. Ejemplos: $(9, 11, 0, 22, 0, 1)$ y $(9, 15, 0, 30, 0, 1)$.

**Qué pide cada método.**

- DS′ en modo plano da Stanley sin hipótesis extra (Teorema S).
- DS′ con $es$ o $ew$ usa la unidad $(n - 3, 0, 0)$ de $G_Q^0$. El Teorema S la obtiene del Lema 4: con $C \ge 1$ y $V_3 \ge 1$ vale $\operatorname{rk}(Q) = 3$. Tampoco pide hipótesis extra.
- DS″ pide un punto bueno o la Conjetura F′ (BANDAS, §5).

Así, en los rangos de la §5, DS′ da Stanley para todo vector del modelo salvo esos cuatro. Para ellos, DS″ da Stanley si $Q$ tiene un punto bueno.

**Conjetura del residuo.** Sea un vector del residuo con $\Delta \ge 2$. Entonces $m$ es impar, y vale $\delta \le 2$ o $C \ge p\mu + 1$. La propuso la revisión. Vale en los rangos de la §5. La revisión la comprobó también con $\delta \le 6$ y $nm \le 150$. **Es falsa** (9 de diciembre de 2026): $(9, 17, 0, 32, 0, 6)$ está en el modelo, no cumple R, y tiene $\Delta = 7$, $\delta = 4$ y $C = p\mu$. Ver [FRANJA.md](FRANJA.md), §7.

**Lo que falta.**

- Probar que DS′ o DS″ resuelve todo vector del residuo. DS″ depende además de la Conjetura F′.
- Dar una fórmula cerrada para el residuo. La Proposición R2 la da con $\delta = 0$.
- Probar la conjetura del residuo.

## 7. Intentos fallidos

- **Conjetura E′.** Conjeturamos primero que el residuo con $\Delta \ge 2$ era saturado. El vector $(7, 9, 0, 2, 19, 5)$ la refuta: tiene $\Delta = 2$, $C = 2$ y diecinueve verticales.
- **Absorber los cuadrados del punto libre.** Elegimos un punto $q^*$ con $k_{q^*}$ y $h_{q^*}$ pares. Sus cuadrados y sus $H$ pasan a los pares, y $F$ guarda sus ternas. Con repartos chicos, falló en casos no saturados: con $n = 5$ y $m = 7$ quedaron siete perfiles por punto. El empaque global del Lema E no tiene esas fallas.
- **Permutar los pares.** La primera versión de la reducción probaba todas las permutaciones del orden. No hace falta: el Lema de frente vale para el orden de P y P+.

## 8. Reproducción

```bash
cd segmentos
python3 reduccion_r.py construir 5 3 12     # hipótesis R y construcción con toda F admitida
python3 reduccion_r.py construir 7 3 9
python3 reduccion_r.py construir 9 3 7
python3 reduccion_r.py residuo 11 3 7       # solo la hipótesis y el residuo
python3 reduccion_r.py residuo_ds 5 3 13    # el residuo con DS′ (z3) y, si falla, con DS″
python3 reduccion_r.py residuo_ds 7 3 10
python3 reduccion_r.py residuo_ds 9 3 9
python3 residuo_rapido.py 7 11              # residuo de n = 7 y m = 11
python3 ds_fallas.py                        # los cuatro vectores sin DS′
```

El programa usa `p_mas.py`, `par_constructivo.py`, `ds_prima.py`, `ds_alineada.py` y `bandas.py`. El modelo por punto está en `busquedas_cuadrados/barrido.py`. Los registros son `segmentos/reduccion_r_*.log`, `segmentos/residuo_rapido_n7_m11.log` y `segmentos/ds_fallas.log`. Los modos de DS′ en el residuo están en [TEOREMA_R_PRIMA.md](TEOREMA_R_PRIMA.md), §7.

La revisión independiente está en [REVISION_TEOREMA_R.md](REVISION_TEOREMA_R.md). Sus programas y registros están en [revision_r/](revision_r/).
