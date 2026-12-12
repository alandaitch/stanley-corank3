Ningún humano revisó este texto.

# Revisión independiente del Teorema R′

9 de diciembre de 2026. Claude Opus 5.5, a pedido de Alan Daitch.

Revisé [TEOREMA_R_PRIMA.md](TEOREMA_R_PRIMA.md), §1 a §9. Revisé la versión con la tabla del residuo en la §6. Leí este contexto:

- [TEOREMA_R.md](TEOREMA_R.md): hipótesis R, condiciones (F) y (E), Lema de frente, Lema E y residuo;
- [TEOREMA_P_MAS.md](TEOREMA_P_MAS.md), §2 a §9: estados, tabla de tipos, Lema T, parejas, Lemas D, X, F, G, N y O, cuenta y quita;
- [SEGMENTOS.md](SEGMENTOS.md), §2 (DS′), §3 (Teorema S) y §8 (Teorema P).

No leí `segmentos/r_prima.py`, `segmentos/reduccion_r.py`, sus registros ni la carpeta `revision_r/`. Tampoco leí [REVISION_TEOREMA_R.md](REVISION_TEOREMA_R.md). Escribí mis programas desde el texto. Usé como cajas negras `segmentos/p_mas.py`, `segmentos/par_constructivo.py`, `ds_prima.construir2`, `ds_alineada.verificar` y `revision_segmentos/lib_seg.py`. Mis programas y registros están en [revision_r_prima/](revision_r_prima/).

## 1. Veredicto

**Los enunciados son correctos. El Lema S admite una cota mejor. Una observación de la nota es falsa.**

- El Lema J, el Lema S, el Teorema R′ y el Corolario R′ valen.
- La Proposición R′1 pide además $\delta \ge 0$ y $\Delta \ge 0$ (O4). Las dos valen en el modelo por punto.
- Reproduje las dos tablas de la §6 cifra por cifra. La del Lema S tiene 63.709 vectores y 83.573 construcciones. La del residuo tiene 601 vectores, y 212 cumplen R′.
- **Mejora (O1).** Con $m$ impar y un empaque justo no hay pares G. Toda $R$ sale por a lo sumo 1. La regla extra del Lema S no hace falta. Basta (F″): $\operatorname{acc}(F) \ge \min(1, T)$. Con $T \ge 1$, (F″) excluye solo $F = (0, 0, m)$.
- **Error (O2).** La Observación de la §3 dice que la salida 2 queda posible en la fila T4. Es imposible. El primer intento fallido de la §8 describe un dador que después es $j$. Eso tampoco ocurre. Ninguno de los dos afecta un teorema.
- O4 es un hueco menor. O3 y O5 a O12 son de redacción. Ninguna cambia un teorema.

Cifras clave:

- Construí y verifiqué 353.340 soluciones del Teorema R′. Cada una pasó dos verificadores celda por celda. No hubo fallas.
- La última $R$ salió por 0 en 79.374 soluciones y por 1 en 273.966. Nunca salió por 2.
- Ninguna construcción tuvo un par G, una movida M1, una fusión ni un Paso 5.
- Recorrí todos los perfiles de un empaque justo con $N = 4$ ($m \le 15$), $N = 6$ ($m \le 9$) y $N = 8$ ($m \le 9$). Son 3.276.339 perfiles. La salida máxima fue 1.
- Sin empaque justo aparece la salida 2 con sobra 2 y la salida 3 con sobra 6. (F′) falla desde sobra 6.

## 2. Qué revisé

Revisé cada afirmación a mano. Después la controlé con un programa propio (§4).

| Parte | Resultado |
|---|---|
| Empaque justo y $O(N, m, T) = N - T$ (§1) | Correcto. Un tres por caja deja $N - T$ restos impares. |
| Lema J (§2) | Correcto en los dos casos, $O \ge 2H$ y $O < 2H$. |
| Consecuencia: $x \le 3$ en P+ y $E \le 3$ en P | Correcta para los pares del Paso 1 (O6). |
| Cota (1) del Lema S | Correcta en las doce filas de la tabla de salidas. Vale con igualdad en S, P, U− con $\nu$ impar, Y, Y1 y T. |
| Lema S, puntos 1 a 7 | Correctos. Los puntos 2 a 6 son vacíos con $m$ impar (O1, O3). |
| Lema F: ninguna salida sube | Correcto en las seis filas. |
| Existe un par flexible no dador | Correcto. |
| Teorema P con $H = V' = 0$ | Correcto. Solo aparecen los tipos U y Z (O7). |
| Prueba del Teorema R′ (§4) | Correcta. Revisé las tres vías y la regla de enfrentamiento. |
| Corolario R′ | Correcto. Usa el Teorema S como el Corolario R. |
| Identidad $\Delta = n + \delta - V_3 - 2H$ | Correcta. La comprobé con sympy y en 507.695 vectores. |
| Proposición R′1 | Correcta con $\delta \ge 0$ y $\Delta \ge 0$ (O4). |
| Signo de $\delta$ | Correcto. Falta el caso $V_3 > n$ (O5). |
| Tabla del Lema S (§6) | Reproducida cifra por cifra (§4.2). |
| Tabla del residuo (§6) | Reproducida cifra por cifra. Falta enunciar una convención (O9). |
| Frases bajo la tabla del residuo | Valen, salvo "con a lo sumo un cero" (O10). |
| §5 y §8: la parte 3 del residuo | $\delta = 0$ y $V \ge \mu - 1$ valen. "42 de 45" son las cifras de $m = 9$ (O11). |
| §7 | No la revisé: usa DS″ y los modos de z3. Sus totales coinciden con la tabla del residuo. |

Revisé también los casos que pidió el encargo:

- Pares cruzados: el piso tiene $\tilde D = D + 1$, y la cota $x \le 3$ vale igual.
- Punto 3 del Lema X: deja $x = 3$ y $x = 0$.
- Receptor que después es $j$: su $x$ baja en la fusión.
- Paso 6 y quita: no suben salidas.
- Caso $O < 2H$: toda caja está llena.

Con $m$ impar, todos esos casos quedan dentro de O1.

## 3. Observaciones

Uso cuatro gravedades. **Error**: una afirmación es falsa. **Hueco**: falta un paso o una hipótesis. **Redacción**: el texto confunde o es impreciso. **Alcance**: la nota dice menos de lo que vale, o el control cubre menos de lo que dice.

### O1 (alcance). El Lema S vale con cota 1 y sin la regla extra

**Lema S′ (propuesto).** Sea $m$ impar y $H + V' \ge 1$. Supongamos $x_q + \delta_q \le 1$ en toda caja. Al salir del Paso 2 del Teorema P+, todo par tiene $x \le 3$. Su tipo es Z, Q, U−, U, U1, Y, Y1 o T. No hay pares G. Toda $R$ sale por a lo sumo 1 en la solución final.

Un empaque justo cumple la hipótesis, por el Lema J.

*Prueba.*

1. Por la consecuencia del Lema J, todo par del Paso 1 tiene $x \le 3$. El punto 3 del Lema X deja $x = 3$ y $x = 0$.
2. Vale $x + h + \nu = m - 2s$. Con $m$ impar, la suma es impar.
3. G pide $h = \nu = 0$ y $x \equiv 2 \pmod 3$. Entonces $x$ es impar, y $x \equiv 5 \pmod 6$. Luego $x \ge 5$.
4. S, P y W piden $h = 0$, $\nu$ impar y $x \equiv 0 \pmod 3$. Entonces $x$ es par, y $x \equiv 0 \pmod 6$. El estado no es prohibido, luego $x \ge 6$.
5. F pide $h = \nu = s = 0$. Entonces $x = m$, impar, con $x \equiv 2 \pmod 3$. Luego $x \ge 5$.
6. Quedan Z, Q, U−, U, U1, Y, Y1 y T. Con $x \le 3$, la tabla del Lema T da estas salidas: Z y Q, $x/3 \le 1$; U− con $\nu$ impar, $a + 1 = 1$; U− con $\nu$ par, U y U1, $a = 0$; Y, Y1 y T, $b + 1 = 1$.
7. Sin pares G, el Paso 3 no actúa y el Paso 5 no corre. Por eso el Paso 6 no corre.
8. Los déficits son de tipo T, con $x = 2$. El Paso 4 solo fusiona T con T. Deja Z con $x = 3$ y U con $x = 1$, de salidas 1 y 0.
9. La quita no sube ninguna salida. $\square$

**Un empaque justo no hace movidas tras el Paso 2.** Hay a lo sumo un par T. En efecto, un par T tiene $x = 2$ y $h \ge 1$.

- En un par regular, $4 = 3X + D$ pide una caja con $x_q = 1$ y otra con $\delta_q = 1$. Hay una celda libre, luego $O > 2H$. Entonces cada caja tiene $h_q \le 1$, y por paridad esas dos cajas tienen $h_q = 0$. Luego $h = 0$: el par no es T.
- Un par techo cumple $2x = 3X + D - 1$. Con $x = 2$ queda $3X + D = 5$, con $X + D \le 2$: imposible.
- Solo el par piso puede ser T, y hay a lo sumo un par piso.

Así el Paso 4 tampoco actúa. La única movida posible es la del punto 3 del Lema X.

**Control.** En las 353.340 construcciones de la §4.3 no hubo ningún par G, ni M1, ni fusiones, ni Paso 5. Los tipos tras el Paso 2 fueron solo Z, Q, U−, U, Y, Y1 y T. Lo mismo pasó en los perfiles justos de la §4.4. La clase amplia de la §4.4 cumple solo $x_q + \delta_q \le 1$. Allí hubo fusiones T, T, nunca un par G. La salida máxima fue 1 en todos los casos.

**Consecuencias.**

1. La regla del Paso 5 nunca actúa. El Teorema R′ usa el Teorema P+ sin cambios.
2. Basta la condición (F″): $\operatorname{acc}(F) \ge \min(1, T)$. Vale $\operatorname{acc}(F) = 0$ solo si $c = v = 0$. Con $T \ge 1$, (F″) excluye solo $F = (0, 0, m)$.
3. $F = (0, \mu, 1)$ cumple (F″). Esto resuelve el tercer punto de "Lo que falta probar" (§7) y el segundo intento de la §8.
4. La Proposición R′1 se extiende. Sea $0 \le c \le \delta + 1$, con $z = \delta + 1 - c$ y $v = (m - \delta - 1)/2 - c$. Vale $\Delta - z = N - T - 2H$. Supongamos $\Delta \ge z$, $T \le N$, $c \le V_3$, $0 \le v \le V$ y $c + v \ge 1$. Entonces $F = (c, v, z)$ cumple R′ con (F″). Lo comprobé en 26.870 casos.
5. Ningún par lleva colgante: el Lema T da $g = 1$ solo en P y G. Lo comprobé en 52.808 soluciones.
6. En los rangos de la tabla del Lema S, (F″) agrega 15.277 vectores y 34.207 construcciones. Todas pasaron la verificación. En el residuo, (F″) no agrega vectores.

**Cambio propuesto.** Reemplazar el Lema S por el Lema S′. Cambiar (F′) por (F″) en la hipótesis R′ y en el Teorema R′. Borrar la regla extra del Paso 5. Resolver con O1 el tercer punto de "Lo que falta probar" y el segundo intento de la §8.

### O2 (error). La salida 2 no ocurre y ningún dador llega a ser $j$

1. La Observación de la §3 dice: "La salida 2 queda posible en la fila T4 del Lema G." Es falso. Con $m$ impar y $x_q + \delta_q \le 1$ no hay pares G (O1). La fila T4 nunca se aplica.
2. El primer intento fallido de la §8 dice: "Un par puede ser dador en el Paso 4 y luego $j$ en el Paso 5." Eso no ocurre si todo par tiene $x \le 3$ al salir del Paso 2, con $m$ par o impar:
   - El par G tiene $x = 2$, luego $c_R = 0$. Su única $2a$ es la del colgante, en la fila $E - 1 = 1$.
   - Todo dador queda Z o U con $c_L \ge 1$. La fila 1 de su $L$ es de una terna: no es nula.
   - Así todo dador acepta al par G. Si hubo una fusión, el par G tiene aceptante. Entonces el Paso 5 no corre.
3. El control con $m$ par lo confirma (§4.5, control a). El Paso 5 corrió 1.563 veces y nunca eligió un dador. Ni siquiera la regla que prefiere dadores halló uno flexible. Con perfiles generales de P+ corrió 8.486 veces más, con el mismo resultado.

**Cambio propuesto.** Borrar la frase de la Observación de la §3. Decir en la §8 que el caso no ocurre con $x \le 3$.

### O3 (redacción). La prueba del Lema S tiene ramas vacías y una omisión

- Los puntos 2, 4, 5 y 6 tratan pares G. Con $m$ impar no existen (O1).
- El punto 3 trata fusiones con S y P. Con $m$ impar no existen. En un empaque justo tampoco hay fusiones T, T (O1).
- El punto 5 dice: "El par $j$ no fue dador, luego su $x$ no subió." M1 también sube $x$: deja U con $x = 4$. Ese U tiene $h = \nu = 0$. No es flexible, así que no puede ser $j$. El punto 3 del Lema X sube $x_A$ a 3. La prueba no menciona estos dos casos. Ninguno cambia la conclusión.

**Cambio propuesto.** Usar la prueba del Lema S′ (O1). Si la nota conserva la prueba actual, agregar una frase sobre M1 y el Lema X en el punto 5.

### O4 (hueco). La Proposición R′1 pide $\delta \ge 0$ y $\Delta \ge 0$

- El enunciado de la §5 no pide $c \ge 0$. Con $\delta < 0$ vale $c < 0$, y $F$ no es una columna. Ejemplo: $(5, 3, 0, 1, 3, 1)$ da $\delta = -2$, $c = -1$ y $v = 3$. Las cuatro hipótesis escritas valen. Con $n \le 11$, $m$ impar y $nm \le 110$ hay 4.640 vectores así.
- La prueba usa "Como $\Delta \ge 0$". El enunciado no lo pide. Ejemplo: $(5, 5, 1, 1, 4, 4)$ tiene $\Delta = -1$ y $\delta = 0$. Las cuatro hipótesis valen con $F = (1, 1, 0)$. El empaque no es justo.
- Los Resultados dicen "si es una columna posible". Eso cubre $c \ge 0$, pero no $\Delta \ge 0$.
- En el modelo por punto valen las dos. $\Delta \ge 0$ sale de sumar las celdas de las cajas. $\delta \ge 0$ sale del párrafo del signo de $\delta$ (O5).

**Cambio propuesto.** Agregar "$\delta \ge 0$ y $\Delta \ge 0$" a las hipótesis de la §5. Otra opción: pedir que el vector sea del modelo por punto. Con eso la prueba vale. La comprobé en 7.716 vectores, todos construidos y verificados.

### O5 (redacción). El signo de $\delta$: falta el caso $V_3 > n$

La §5 dice: "Si $V_3 \le n$, el Lema E da $\Delta \ge n - V_3 - 2H$, es decir $\delta \ge 0$." Si $V_3 > n$, vale $\delta = \Delta + 2H + V_3 - n > 0$ sin el Lema E. El párrafo usa además el modelo por punto, y no lo nombra.

**Cambio propuesto.** Agregar el caso $V_3 > n$. Nombrar el modelo por punto. Control: con $n = 5$, $m \le 11$ y $n = 7$, $m \le 9$ hay 402 candidatos con $\delta < 0$. Ninguno está en el modelo por punto.

### O6 (redacción). "Todo par tiene $x \le 3$"

Los Resultados dicen: "Todo par de los Teoremas P y P+ tiene $x \le 3$." La §2 lo prueba solo para los pares del Paso 1. La prueba del Lema S admite $x \le 5$ tras el Paso 5. Por O1 la cota vale en todo paso: las únicas movidas dejan $x = 3$, $x = 1$ o $x = 0$.

**Cambio propuesto.** Escribir "al salir del Paso 1", o citar el Lema S′.

### O7 (redacción). El párrafo "Teorema P" de la §3

Con $m$ impar, $E = m - 2s$ es impar. Con $E \le 3$ queda $E \in \{1, 3\}$: solo U y Z. F y G piden $E \equiv 2 \pmod 3$, es decir $E = 2$: imposible. M1 y M2 no se aplican.

**Cambio propuesto.** Reemplazar el párrafo por esas frases. La conclusión no cambia: la última $R$ sale por a lo sumo 1.

### O8 (redacción). "Paso 7, antes de la quita" (§6)

La §6 dice: "La salida máxima medida es la de los pares en el Paso 7, antes de la quita." En el Teorema P (SEGMENTOS, §8) el Paso 7 es la quita.

**Cambio propuesto.** Escribir "tras el orden del Lema O, antes de la quita".

### O9 (redacción). La tabla del residuo cuenta como saturados los vectores de las dos familias

Reproduje la tabla del residuo de la §6 cifra por cifra (§4.6). Coinciden las columnas de residuo, de R′ y de "otros". Las columnas "quedan con $\Delta \le 1$" y "quedan saturados" coinciden con una convención: un vector de las dos familias cuenta como saturado. Son 46 vectores: 15 con $n = 5$, 22 con $n = 7$ y 9 con $n = 9$. Con la convención inversa, la tabla daría 301 con $\Delta \le 1$ y 88 saturados. La tabla de modos de la §7 usa la misma convención: 220 y 95.

**Cambio propuesto.** Agregar bajo la tabla: "Un vector con $\Delta \le 1$ y $C \ge p\mu - 1$ cuenta como saturado."

### O10 (redacción). "Con a lo sumo un cero" (§6)

La §6 dice: "Allí ninguna columna de ternas y verticales llena $F$ con a lo sumo un cero." "Allí" son los 251 vectores con $\Delta \le 1$, $V \le 1$ y $3 \nmid m$. Leída con $z \le 1$, la frase es falsa en 123 de ellos. Ejemplo: $(5, 7, 7, 1, 1, 5)$ tiene $\Delta = 0$, y $F = (2, 0, 1)$ llena la columna con un cero. Pero (E) pide $z \le \Delta = 0$. Leída con $z \le \Delta$, la frase vale en los 251. La cifra 251 de 255 es correcta.

**Cambio propuesto.** Escribir "con a lo sumo $\Delta$ ceros".

### O11 (redacción). Cifras de la parte 3 del residuo

1. La §8 dice: "En el residuo de muchas verticales construyó en 42 de 45 vectores. Los otros tres tienen $V = 3 < \mu$." Esas son las cifras de $m = 9$. En los rangos de la §6, la parte 3 tiene 71 vectores: 19 con $(n, m) = (7, 9)$, 26 con $(9, 9)$ y 26 con $(7, 11)$. $F = (0, \mu, 1)$ cumple R′ con (F″) en 67. Construí y verifiqué esas 67 soluciones. Los otros cuatro tienen $V < \mu$: tres con $V = 3$ y $\mu = 4$, uno con $V = 4$ y $\mu = 5$.
2. La frase de la §5 vale en los 71: todos tienen $\delta = 0$ y $V \ge \mu - 1$. La Proposición R′1 los cubre a todos.
3. TEOREMA_R, §6 describe la parte 3 con $H = 0$. Con $(n, m) = (9, 9)$, 12 de sus 26 vectores tienen $H = 1$.

**Cambio propuesto.** Escribir "67 de 71" y "Los otros cuatro tienen $V < \mu$". Avisar en TEOREMA_R que la parte 3 incluye vectores con $H = 1$.

### O12 (redacción). Enunciados que difieren

- Los Resultados dicen: "toda $R$ de los pares sale por a lo sumo 2." La §3 dice: "toda $R$ de un par sin G". Con O1 no hay pares G, y las dos versiones coinciden.
- Los Resultados dicen: "DS′ tiene solución con $es = ew = 0$." La §1 agrega $g_\ell = 0$. Con O1 vale $g = 0$ en todo par.

**Cambio propuesto.** Unificar los enunciados.

## 4. Control computacional

### 4.1 Programas

Todos están en [revision_r_prima/](revision_r_prima/).

- `rp_lib.py`: acceso, $O(N, m, T)$, hipótesis R y R′, empaque justo desde la prueba del Lema E, normalización con la regla del Lema S, caso de solo cuadrados, armado de la solución de $n$ columnas y verificación. La normalización llama dador al par cuyo $x$ sube en el Paso 4.
- `barrido_rp.py`: la tabla del Lema S, la cota 1 y empaques al azar.
- `colgantes.py`: colgantes y tipos finales.
- `todos_perfiles.py`: todos los perfiles de un empaque justo, y la clase amplia.
- `controles.py`: controles negativos a, a2, b y c.
- `dadores_G.py` y `ejemplo_salida2.py`: complementos del control a.
- `sobra_minima.py`: la menor sobra que da cada salida, sin empaque justo.
- `residuo_rp.py`, `z3_por_vector.py`, `clasifica_residuo.py` y `lista_otros.py`: el residuo del Teorema R y la hipótesis R′.
- `identidades.py`: la identidad de la §5, la Proposición R′1, su extensión y el signo de $\delta$.

Cada solución del Teorema R′ pasa dos verificadores para todo $w \ge a$: `ds_alineada.verificar` sobre la cuadrícula de `ds_prima.construir2`, y `lib_seg.comprueba_sol`, con su propio constructor. Los dos constructores dan la misma cuadrícula.

### 4.2 La tabla del Lema S

`barrido_rp.py` recorre todo vector con $m$ impar, $C \ge 1$, $V_3 \ge 1$ y $\Delta \ge 0$. Para cada $F$ de la hipótesis R′ arma la solución con el empaque canónico. Mis cifras coinciden con las de la nota en las dieciocho filas.

| $n$ | $m$ | vectores con R′ | $F$ (P+ / P / solo cuadrados) | salida máxima 0 / 1 | fallas |
|---|---|---|---|---|---|
| 5 | 3 | 12 | 13 / 2 / 1 | 8 / 8 | 0 |
| 5 | 5 | 78 | 86 / 2 / 2 | 48 / 42 | 0 |
| 5 | 7 | 354 | 402 / 6 / 4 | 192 / 220 | 0 |
| 5 | 9 | 1.054 | 1.283 / 12 / 7 | 560 / 742 | 0 |
| 5 | 11 | 2.322 | 2.900 / 18 / 10 | 1.200 / 1.728 | 0 |
| 5 | 13 | 4.494 | 5.898 / 26 / 14 | 2.352 / 3.586 | 0 |
| 5 | 15 | 7.906 | 10.961 / 36 / 19 | 4.256 / 6.760 | 0 |
| 7 | 3 | 38 | 49 / 4 / 1 | 18 / 36 | 0 |
| 7 | 5 | 213 | 238 / 3 / 2 | 108 / 135 | 0 |
| 7 | 7 | 1.016 | 1.163 / 9 / 4 | 432 / 744 | 0 |
| 7 | 9 | 3.025 | 3.776 / 18 / 7 | 1.260 / 2.541 | 0 |
| 7 | 11 | 6.672 | 8.585 / 27 / 10 | 2.700 / 5.922 | 0 |
| 7 | 13 | 12.821 | 17.530 / 39 / 14 | 5.292 / 12.291 | 0 |
| 9 | 3 | 88 | 121 / 6 / 1 | 32 / 96 | 0 |
| 9 | 5 | 444 | 494 / 4 / 2 | 192 / 308 | 0 |
| 9 | 7 | 2.196 | 2.512 / 12 / 4 | 768 / 1.760 | 0 |
| 9 | 9 | 6.540 | 8.269 / 24 / 7 | 2.240 / 6.060 | 0 |
| 9 | 11 | 14.436 | 18.890 / 36 / 10 | 4.800 / 14.136 | 0 |

Total: 63.709 vectores y 83.573 construcciones: 83.170 por P+, 284 por P y 119 de solo cuadrados. La salida máxima fue 0 en 26.458 y 1 en 57.115.

### 4.3 Cota 1, empaques al azar y colgantes

El mismo barrido prueba toda $F$ con (F″) en lugar de (F′).

- Con (F″) hay 78.986 vectores y 117.780 construcciones. Son 15.277 vectores y 34.207 construcciones más que con (F′): 33.994 por P+ y 213 por P.
- Las 34.207 construcciones nuevas tienen $\operatorname{acc}(F) = 1 < \min(2, T)$. Son el control c con acceso 1. Ninguna falló.
- Cada una de las 117.780 se repitió con dos empaques justos al azar: orden de cajas y reparto de los doses al azar. Son 235.560 construcciones más.
- Total: 353.340 construcciones verificadas. No hubo fallas.
- Salida de la última $R$ en la solución final: 0 en 79.374 y 1 en 273.966.
- Registro de la normalización: ningún par G, ninguna M1, ninguna fusión, ningún Paso 5.
- Hubo pares T tras el Paso 2. Con el registro vacío, siguieron T al final.

`colgantes.py` repite las construcciones con (F″) y empaque canónico: $n = 5$ con $m \le 13$, $n = 7$ con $m \le 11$ y $n = 9$ con $m \le 9$. Son 52.808 soluciones. Ninguna lleva colgante. Los tipos finales fueron solo Z, Q, U−, U e Y1. En esos rangos, los pares T salieron solo de empaques al azar.

### 4.4 Todos los perfiles de un empaque justo

`todos_perfiles.py` recorre todo multiconjunto de $N$ cajas $(k, h, v, x, \delta)$ con $h + 2k + 2v + 3x + \delta = m$ y $C \ge 1$.

- **Clase justa:** $x + \delta \le 1$ y $\sum \delta = \max(0, N - T - 2H)$. Son todos los perfiles de un empaque justo.
- **Clase amplia:** $x + \delta \le 1$, sin la igualdad. Usa solo la consecuencia del Lema J.

Cada perfil pasa por la vía del Teorema R′. Con $m \ge 5$ agrego $F_1 = (0, 2, m - 4)$, de acceso 1, y verifico la cuadrícula celda por celda. Pruebo además la regla de enfrentamiento contra $F_2 = (1, 0, m - 3)$, de acceso 1, y contra $F_0 = (0, 0, m)$, de acceso 0.

| clase | $N$ | $m$ | perfiles | P+ / P / solo cuadrados | verificados con $F_1$ | salida máxima 0 / 1 | fallas | $F_0$ falla |
|---|---|---|---|---|---|---|---|---|
| justa | 4 | 3 a 15 | 291.592 | 291.572 / 13 / 7 | 291.577 | 65.601 / 225.976 | 0 | 225.981 |
| justa | 6 | 3 a 9 | 170.547 | 170.532 / 11 / 4 | 170.495 | 23.676 / 146.819 | 0 | 146.845 |
| justa | 8 | 3 a 9 | 2.814.200 | 2.814.181 / 15 / 4 | 2.814.070 | 180.351 / 2.633.719 | 0 | 2.633.797 |
| amplia | 4 | 3 a 13 | 554.491 | 554.474 / 11 / 6 | 554.464 | 171.881 / 382.583 | 0 | 382.591 |
| amplia | 6 | 3 a 9 | 2.222.872 | 2.222.857 / 11 / 4 | 2.222.721 | 471.673 / 1.751.048 | 0 | 1.751.115 |

Son 3.276.339 perfiles justos y 2.777.363 amplios. La salida máxima es la mayor salida de las $R$ en la solución final. Con $m = 3$ no hay $F_1$: esos perfiles quedan fuera de las columnas de verificación y de salida.

- En la clase justa no hubo movidas tras el Paso 2.
- En la clase amplia hubo 7.374 fusiones T, T, con dador $+1$. Nunca hubo un par G.
- Con $F_1$ y $F_2$ no hubo fallas. Con $m \ge 5$, $F_0$ falló exactamente en los perfiles cuya última $R$ sale por 1.

### 4.5 Controles negativos

**Control a: $j$ entre los dadores.** Con las hipótesis del Lema S el Paso 5 nunca corre (O1). Corrí el control fuera de ellas. `controles.py a` usa tres reglas para $j$: no dador (Lema S), dador primero y primer flexible.

- Con $m$ par y $x_q + \delta_q \le 1$: $N = 4$ con $m = 4$ a 12, y $N = 6$ con $m = 4$ a 8. Son 784.501 perfiles. Cada cuadrícula de $N$ columnas pasó `ds_alineada.verificar`.
- El Paso 5 corrió 1.563 veces: 193 con $N = 4$ y 1.370 con $N = 6$. Las tres reglas eligieron el mismo $j$, y nunca fue un dador.
- La salida antes de la quita llegó a 2 en 158 perfiles con $N = 6$. Con $m$ par, la cota 2 del Lema S se alcanza.
- Ejemplo de `ejemplo_salida2.py`, con $N = 6$ y $m = 6$: perfil $(0,0,3,0)$, $(3,0,0,0)$, $(0,1,2,0)$, $(0,1,2,0)$, $(0,1,1,1)$, $(1,1,0,1)$. Tras el Paso 2 hay un Y1 con $x = 2$, un G y un Q. El Lema G sube $x_j$ a 4. Queda U− con $\nu$ impar, de salida 2.
- `dadores_G.py`, con $N = 4$ ($m \le 12$) y $N = 6$ ($m \le 6$): nunca hubo un par G junto a un dador tras el Paso 4.
- `controles.py a2` toma los perfiles de `p_mas.perfiles` y sus bajadas de $x$ en un punto. No pide $x_q + \delta_q \le 1$. Con $N = 6$ ($m = 4$ a 6) y $N = 8$ ($m = 4$) son 1.085.950 perfiles. El Paso 5 corrió 8.486 veces. La regla que prefiere dadores nunca halló un dador flexible. La normalización no falló.

**Control b: celdas de sobra.** Llamo sobra a $W - \max(0, N - T - 2H)$, con $W = \Delta - z$. `controles.py b` usa el empaque de la prueba del Lema E con sobra positiva y $T \le N$. Recorre $n = 5$ con $m \le 13$ y $n = 7$ con $m \le 11$: 436.780 construcciones. Todas armaron los pares.

| sobra | salida 0 | salida 1 | salida 2 | salida 3 | salida 4 |
|---|---|---|---|---|---|
| 1 | 198 | 21.404 | 0 | 0 | 0 |
| 2 | 8.087 | 22.981 | 2.076 | 0 | 0 |
| 3 | 0 | 19.412 | 0 | 0 | 0 |
| 4 | 7.506 | 17.002 | 5.668 | 0 | 0 |
| 5 | 0 | 14.562 | 2.916 | 0 | 0 |
| 6 o más | 56.274 | 94.743 | 96.495 | 64.243 | 3.213 |

La salida es la de la última $R$ en la solución final.

- Con $\operatorname{acc}(F) = \min(2, T)$ hubo 121.256 casos. En 100.307 la regla de enfrentamiento valió, y la solución pasó la verificación. En 20.949 falló, siempre con sobra 6 o más.
- `sobra_minima.py` da la menor sobra de cada salida: 2 para la salida 2, 6 para la salida 3 y 14 para la salida 4.
- La menor sobra con falla de (F′) es 6. Ejemplo: $(5, 9, 0, 1, 8, 5)$ con $F = (1, 1, 4)$. Su perfil es $(2,0,1,1)$, $(0,0,3,1)$, $(0,0,3,1)$, $(0,0,0,1)$. La última caja tiene un tres y seis celdas libres: viola el punto 2 del Lema J.

**Control c: $F$ con $\operatorname{acc}(F) < \min(2, T)$.**

- Con acceso 1: las 34.207 construcciones de la §4.3, y $F_1$ y $F_2$ en la §4.4. Ninguna falló. Esto confirma O1.
- Con acceso 0, $F_0 = (0, 0, m)$: `controles.py c` toma todo vector donde $F_0$ da un empaque justo. Son 6.556 vectores con $n = 5$ ($m \le 15$), $n = 7$ ($m \le 13$) y $n = 9$ ($m \le 11$). En todos, la última $R$ salió por 1 y la regla de enfrentamiento falló. `ds_alineada.verificar` detectó las 6.556 fallas.

### 4.6 Residuo

`residuo_rp.py` toma los vectores con $C \ge 1$, $V_3 \ge 1$ y las cotas globales. El residuo son los del modelo por punto sin hipótesis R. Calculo la hipótesis R desde TEOREMA_R, §1, con $O(N, m, T)$ por programación dinámica. Para el modelo por punto comparo `barrido.factible` (z3) con `lib_seg.modelo_por_punto_dp`.

- Hay 2.591 vectores sin hipótesis R, de $m$ par o impar. z3 respondió en 2.590, y los dos modelos coincidieron en todos.
- Con $(7, 11, 6, 4, 0, 16)$, z3 no respondió en 300 s. La programación dinámica lo deja fuera del modelo.
- Por eso, con $(n, m) = (7, 11)$, `residuo_rp.py` corre con la programación dinámica sola. `z3_por_vector.py` hace la comparación con límite de tiempo.

Para cada vector del residuo con $m$ impar pruebo R′ con (F′) y con (F″). Construí y verifiqué toda $F$ hallada: 353 soluciones, sin fallas.

`clasifica_residuo.py` reparte lo que queda tras R′. La columna "ambas" cuenta los vectores con $\Delta \le 1$ y $C \ge p\mu - 1$. Los cuento como saturados, como la nota (O9).

| $n$ | $m$ | candidatos | con R | residuo | cumplen R′ | quedan con $\Delta \le 1$ | quedan saturados | ambas | otros |
|---|---|---|---|---|---|---|---|---|---|
| 5 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 5 | 165 | 148 | 5 | 0 | 2 | 3 | 2 | 0 |
| 5 | 7 | 1.017 | 953 | 17 | 0 | 10 | 7 | 4 | 0 |
| 5 | 9 | 2.742 | 2.670 | 21 | 12 | 0 | 9 | 4 | 0 |
| 5 | 11 | 5.323 | 5.213 | 54 | 16 | 30 | 8 | 5 | 0 |
| 5 | 13 | 8.806 | 8.694 | 48 | 20 | 28 | 0 | 0 | 0 |
| 7 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | 5 | 352 | 339 | 4 | 0 | 4 | 0 | 0 | 0 |
| 7 | 7 | 3.186 | 3.047 | 30 | 0 | 20 | 10 | 4 | 0 |
| 7 | 9 | 11.357 | 11.058 | 69 | 48 | 2 | 19 | 6 | 0 |
| 7 | 11 | 26.322 | 25.820 | 197 | 76 | 86 | 35 | 12 | 0 |
| 9 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | 5 | 542 | 531 | 4 | 0 | 4 | 0 | 0 | 0 |
| 9 | 7 | 6.017 | 5.873 | 44 | 0 | 31 | 13 | 4 | 0 |
| 9 | 9 | 26.064 | 25.540 | 66 | 40 | 0 | 26 | 5 | 0 |
| 11 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | 5 | 732 | 721 | 4 | 0 | 4 | 0 | 0 | 0 |
| 11 | 7 | 9.081 | 8.973 | 38 | 0 | 34 | 4 | 0 | 0 |
| total | | | | 601 | 212 | 255 | 134 | 46 | 0 |

Mis cifras coinciden con la tabla de la nota en todas las filas. Controlé además las frases bajo la tabla:

- Lo que queda tiene $V \le 3$: vale en los 389 vectores.
- En la holgura $\Delta \le 1$, 251 de los 255 vectores tienen $V \le 1$ y $3 \nmid m$. Vale. Los otros cuatro son $(7, 9, 0, 10, 2, 6)$, $(7, 9, 0, 10, 1, 7)$, $(7, 11, 0, 13, 3, 6)$ y $(7, 11, 0, 13, 2, 7)$.
- Ninguna columna con $c \le V_3$, $v \le V$ y $z \le \Delta$ llena $F$ en esos 251. Con $z \le 1$ la hay en 123 (O10).
- La hipótesis R′ cubre toda la parte 3 y parte de la holgura $\Delta \le 1$. De los 212 vectores con R′, 71 son de la parte 3 y 141 tienen $\Delta \le 1$. Ninguno es saturado con $\Delta \ge 2$.

### 4.7 Identidad y Proposición R′1

- sympy da $\Delta - (n + \delta - V_3 - 2H) = 0$ y, con $c = \delta + 1$, $\Delta - (N - T - 2H) = 0$.
- La identidad vale en los 507.695 vectores con $n \in \{5, 7, 9, 11\}$, $m$ impar y $nm \le 110$.
- Las hipótesis de R′1, con $c \ge 0$, valen en 7.716 vectores. En todos, $F$ cumple R′. Construí y verifiqué las 7.716 soluciones.
- Las cuatro hipótesis escritas valen con $c < 0$ en 4.640 vectores (O4).
- La extensión de O1, consecuencia 4, dio 26.870 columnas con $n = 5, 7, 9$ y $nm \le 100$. Todas cumplen R′ con (F″).

## 5. Reproducción

Desde `revision_r_prima/`, con Python 3, z3, numpy y sympy:

```bash
python3 barrido_rp.py 5 3 15 2        # tabla del Lema S, cota 1 y dos empaques al azar por F
python3 barrido_rp.py 7 3 13 2
python3 barrido_rp.py 9 3 11 2
python3 colgantes.py 5 3 13           # también 7 3 11 y 9 3 9
python3 todos_perfiles.py justo 4 3 15
python3 todos_perfiles.py justo 6 3 9
python3 todos_perfiles.py justo 8 3 9
python3 todos_perfiles.py amplia 4 3 13
python3 todos_perfiles.py amplia 6 3 9
python3 controles.py a 4 4 12          # m par, x + delta <= 1
python3 controles.py a 6 4 8
python3 dadores_G.py 4 4 12
python3 dadores_G.py 6 4 6
python3 ejemplo_salida2.py 6 6
python3 controles.py a2 6 4 6          # perfiles generales de P+
python3 controles.py a2 8 4 4
python3 controles.py b 5 3 13          # celdas de sobra
python3 controles.py b 7 3 11
python3 sobra_minima.py 5 7 13
python3 sobra_minima.py 7 7 11
python3 controles.py c 5 3 15          # F = (0, 0, m)
python3 controles.py c 7 3 13
python3 controles.py c 9 3 11
python3 residuo_rp.py 5 3 13
python3 residuo_rp.py 7 3 10
python3 residuo_rp.py 7 11 11 dp      # sin z3
python3 z3_por_vector.py 7 11 300     # z3 con límite de 300 s por vector
python3 residuo_rp.py 9 3 9
python3 residuo_rp.py 11 3 7
python3 clasifica_residuo.py 5 3 13   # también 7 3 11, 9 3 9 y 11 3 7
python3 lista_otros.py 7 9            # también 7 11 y 9 9
python3 identidades.py
```

Los registros están en `revision_r_prima/`. Sus nombres siguen el programa y el rango: `barrido_n5.log`, `colgantes.log`, `todos_justo_N4.log`, `control_a.log`, `control_a2.log`, `dadores_G_N4.log`, `ejemplo_salida2.log`, `control_b_n5.log`, `sobra_minima.log`, `control_c.log`, `residuo_n7.log`, `residuo_n7_m11_dp.log`, `z3_por_vector_7_11.log`, `clasifica_n7.log`, `lista_otros_7_9.log`, `identidades.log` y así. Corrí los trabajos largos con la cola de la Mac.
