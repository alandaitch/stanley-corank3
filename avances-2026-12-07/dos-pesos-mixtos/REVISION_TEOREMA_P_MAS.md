Ningún humano revisó este texto.

# Revisión independiente del Teorema P+

Revisé [TEOREMA_P_MAS.md](TEOREMA_P_MAS.md), §1 a §13. Leí este contexto:

- [SEGMENTOS.md](SEGMENTOS.md), §1, §2 (DS′), §3 (Teorema S) y §8 (Teorema P);
- [CUADRADOS_UNO_TRES.md](CUADRADOS_UNO_TRES.md), §5 (modelo por punto);
- [REVISION_TEOREMA_P.md](REVISION_TEOREMA_P.md);
- [CUATRO.md](CUATRO.md), [IMPARES.md](IMPARES.md) y [TRES_MAS_UNO.md](TRES_MAS_UNO.md), para la §11.

No leí `segmentos/p_mas.py` ni `segmentos/tablas_p_mas.py`. Escribí la construcción y los barridos desde el texto.

## 1. Veredicto

**La prueba es correcta, con huecos menores.** El Teorema P+ vale. El corolario vale.

- No encontré errores.
- Hay dos huecos menores: O1 y O2. Cada uno se cierra con una línea. Ningún enunciado cambia.
- Las filas T5 del Lema G nunca se aplican (O3). Se pueden borrar.
- La §11 debe citar CUATRO.md para $V_3 = 0$ (O4).
- O5 a O12 son de redacción y de control.

Cifras clave:

- Mi construcción hizo 23.719.161 corridas. Cubrió 12.240.529 perfiles distintos en rangos completos y 200.000 al azar. Ninguna corrida falló.
- Cada cuadrícula pasó mi verificador de reglas locales, para todo $w \ge a$.
- Dos verificadores ajenos confirmaron una muestra. z3 confirmó otra.
- 568 espacios lineales dieron 4.544 ideales 3D completos. Todos pasaron grado, cierre, pureza y serie.
- Reproduje las cifras de la §10, salvo las de los Lemas D y X (O10).

## 2. Qué revisé

Revisé cada afirmación a mano. Después la controlé con un barrido local o con la construcción (§4).

| Parte | Resultado |
|---|---|
| Identidad $3T = 2x - \kappa$ (§2) | Correcta. Cuenta las celdas de las dos zonas. |
| Tabla de tipos, 14 filas (§3) | Correcta. Revisé alturas, verticales, $t$, $g$, $\kappa$ y clase de cada fila. |
| Lema T | Correcto. El punto 4 tiene el hueco O2. |
| Paso 1 | Correcto. Las cuatro clases de paridad tienen tamaños de igual paridad. |
| $\tilde D = 2x - 3X$ y $\sum_i \tilde D_i = \Delta$ | Correctas, con piso y techo. |
| Lema D | Correcto en todos los tipos, W y F incluidos. |
| Lema X | Correcto. En el punto 3, los dos pares quedan Z y $\sum \tilde D$ no cambia. |
| M1 y Lema F | Correctos. Revisé M1 y las seis filas del Lema F. |
| Lema G | Correcto: filas, salto $+4$ de T4 y T1, aceptación y cobertura. Ver O3. |
| Lemas N y O | Correctos, con O1. |
| Última columna | Correcta. Solo P y G llevan colgante, y G no queda último. |
| Cuenta (§8) | Correcta. Las movidas conservan $\sum_i x_i = pm - 2C - H - V$. |
| Quita (§9) | Correcta. Revisé la regla de enfrentamiento columna por columna. Ver O9. |
| Corolario | Correcto. Las rectas por $q$ cortan $T$ en conjuntos disjuntos. |
| Alcance (§11) | Correcto, salvo la cita O4. |

## 3. Observaciones

Ninguna observación es un error. Uso tres gravedades. **Hueco**: falta un paso, y el enunciado vale. **Redacción**: el texto confunde o es impreciso. **Alcance**: el control cubre menos de lo que dice.

### O1 (hueco). El aceptante es otro par

La definición de "aceptar" (§5) no excluye al propio par G. El Paso 5, el Lema N y el Lema O usan un aceptante distinto. Si el par G se aceptara, el Paso 5 no actuaría. El Lema O pondría al par G antes de sí mismo.

Cierre. El par G no se acepta. Su $L$ es $(b, 1, 0)$. Su vertical ocupa las filas $E_G - 2$ y $E_G - 1$. Luego $L_G$ es nula en la fila $E_G - 1$. En esa fila, $R_G$ tiene el $2a$ del colgante.

Control. El barrido local lo confirma en los 44 estados G con $m \le 24$.

Cambio propuesto. Agregar a "Aceptar": "El par G no se acepta: $L_G$ es nula en la fila $E_G - 1$." Escribir "otro par lo acepta" en el Lema N.

### O2 (hueco). Filas que no existen, en el Lema T(4)

La prueba del acceso mira las filas $3c$ y $3c + 3$. Dice que cada una es una celda de vertical, un cero suelto o el segmento. Falta un caso: la fila puede caer fuera de la cuadrícula. Solo pasa con $s = h = 0$. Ejemplo: Z con $s = h = \nu = 0$. Allí $L = (x/3, 0, 0)$ y la fila $3c = m$ no existe.

La fórmula del acceso sigue valiendo. Una fila que no existe no es nula. Si ninguna fila $3b$ es nula, el acceso es $\infty$.

Control. El barrido local compara la fórmula con el acceso medido sobre la columna. Coinciden en los 70.861 estados con $m \le 40$.

Cambio propuesto. Agregar "o no existe" a las dos frases.

### O3 (redacción). Las filas T5 del Lema G sobran

El Paso 5 usa el Lema G solo si ningún par acepta al par G. En las tres filas T5, el par $j$ siempre acepta al par G. Luego T5 nunca se aplica.

Prueba. En esas filas vale $s_j = 0$. Luego $m = x_j + \nu_j + h_j$.

- U con $h_j = 1$: $L_j = (a, 0, 1)$. Tiene ternas, un cero en la fila $m - 2$ y una $H$ en la fila $m - 1$.
- Q con $h_j = 1$: $L_j = (x/3, 0, 1)$. Tiene la misma forma.
- U1 con $h_j = 0$: $L_j = (a, 1, 0)$. Tiene ternas y una vertical. El cero de la vertical está en la fila $m - 1$.

Fuera de las filas $\equiv 2$, la única fila nula de $L_j$ es $m - 2$ o $m - 1$. Las filas de $2a$ de $R_G$ son $\equiv 0$ o $\equiv 1$. También valen $\le E_G - 1 \le m - 3$. Luego $j$ acepta al par G.

Esto explica la frase de la §10: "T5 no apareció". El barrido local da 108 casos T5 con $m \le 40$. En los 108, $j$ acepta al par G.

Cambio propuesto. Reemplazar las tres filas T5 por "$j$ acepta al par G". Agregar la prueba a "Las filas de aceptación". Borrar T5 de la lista de estados nuevos. Corregir la frase de la §10.

### O4 (redacción). La cita para $V_3 = 0$, en la §11

Con $|Q|$ par y $V_3 = 0$, la cita directa es [CUATRO.md](CUATRO.md). Su teorema pide $C \le \lfloor n/2 \rfloor \lfloor m/2 \rfloor$. Esa cota es automática con $n$ par. Vale para pesos positivos cualesquiera.

[IMPARES.md](IMPARES.md) prueba el caso con $n$ y $m$ impares y $C > pt$. Su enunciado general cubre el caso par solo a través de CUATRO.md.

La cita de [TRES_MAS_UNO.md](TRES_MAS_UNO.md) para $C = 0$ es correcta. Su Teorema B pide $w \ge a$ y rectas mixtas $(1,3)$, $(2,1)$ y $(1,2)$.

Cambio propuesto. "Con $V_3 = 0$ no hay rectas $(1,3)$: lo cubre CUATRO.md. Su cota de $C$ es automática con $|Q|$ par."

### O5 (redacción). "De cuatro clases", en el corolario

El corolario dice: "son de cuatro clases". Se lee como "aparecen las cuatro". El corolario también cubre $H = V = 0$. La palabra "clase" ya nombra las clases A, D, G y las clases de paridad.

Cambio propuesto. "Supongamos que cada recta mixta de tres o más puntos es de tipo $(2,2)$, $(1,3)$, $(2,1)$ o $(1,2)$." Aplicarlo en Resultados y en la §1.

### O6 (redacción). La definición de $\nu$, en la §2

El texto define $\nu$ como las verticales que el par aporta a $\sum_j v_j = V + \sum_k g_k$. El par aporta $v_L + v_R = \nu + g$ a esa suma.

Cambio propuesto. "$\nu$ es la cantidad de rectas $(1,2)$ del par. Vale $\sum_i \nu_i = V$. El par lleva $\nu + g$ verticales."

### O7 (redacción). La definición de movida, en la §5

La definición pasa "una $S$, una $H$ o una $V$". Varias movidas pasan más. S,S y S,P pasan tres $V$. P,P pasa una $V$ y una $S$. TC pasa una $H$ y devuelve una $S$. El punto 3 del Lema X también es una movida.

Cambio propuesto. "Una movida pasa una o más $S$, $H$ o $V$ entre dos pares."

### O8 (redacción). Notación sobrecargada

- $a$ y $b$ nombran el peso chico, $(x-1)/3$, $(x-2)/3$ y el índice de la fila $3b$.
- $A$ y $B$ nombran los pares cruzados, la clase A y el aceptante "par $B$" de la §5.
- $T$ nombra la cantidad de ternas y un tipo. $S$ nombra una letra del segmento y un tipo.
- $Q$ nombra el conjunto de puntos y un tipo. $P$ nombra el Teorema P y un tipo.
- $D$ nombra la holgura y la clase D.
- "Clase" nombra la paridad de un punto y la clase de un tipo.

Cambio propuesto. Usar $a' = (x-1)/3$ y $b' = (x-2)/3$. Usar $r$ como índice de fila en el acceso. Llamar $j$ al aceptante. Llamar "paridad" a $(k_q \bmod 2,\ h_q \bmod 2)$.

### O9 (redacción). La quita, en la §9

La frase "Su zona baja dos filas" se lee como un desplazamiento. La zona pierde dos filas.

El texto no dice que la $L$ del par ya está vaciada al soltar el colgante. Ese dato justifica cambiar su vertical. Lo da el recorrido de izquierda a derecha.

Cambio propuesto. Escribir "Su zona pierde dos filas." Agregar: "La $L$ del par ya no tiene ternas ni $2a$. Su columna anterior tampoco. El cambio de su vertical no toca la regla de enfrentamiento."

### O10 (redacción). Las cifras de los Lemas D, X y F, en la §10

La §10 no define la caja de los Lemas D y X. No reproduje 20.591, 20.832 ni 1.502. Probé varias convenciones de conteo. Ninguna dio esas cifras.

Mi caja toma todo punto $(k, h, v, x)$ con $m \le 16$. Con $x$ máximo da 34.977 parejas regulares y 65.968 casos cruzados con rol. Con todo $x$ da 133.976 y 258.244. Ningún caso falló.

La cifra del Lema F es 79.715. Cuenta pares ordenados de estados de déficit con igual $m \le 30$. La reproduje.

Cambio propuesto. Definir la caja de cada cifra. Escribir "pares ordenados" en el Lema F.

### O11 (alcance). El control de la construcción usa solo $x$ máximo

La §10 recorre perfiles con $x_q$ máximo. Dice: "Bajar un $x_q$ suma 3 a la holgura". Esa frase no reduce el caso general al de $x$ máximo. El Paso 2 elige la opción según $\tilde D = 2x - 3X$. Con un $x_q$ menor, la opción y el camino pueden cambiar.

La prueba cubre todo $x$. Mis recorridos completos también. No hubo fallas.

Cambio propuesto. Agregar un recorrido con todo $x$. Otra opción: decir que el control no cubre todos los caminos.

### O12 (redacción). El estado prohibido no tiene disposición

La §3 dice: "La tabla no le da disposición". Vale algo más fuerte: no existe ninguna. Con $x = 0$ y $h = 0$, la identidad da $3T = -\kappa$ y $\kappa = z_L + z_R \ge 0$. Luego $T = 0$ y $z_L = z_R = 0$. Así $c_L = 0$ y $2v_L = E = \nu$. Eso contradice $\nu$ impar.

Control. El barrido local lo confirma en los 210 estados prohibidos con $m \le 40$.

Cambio propuesto. Agregar ese párrafo a la §3. Justifica el nombre "prohibido".

## 4. Control computacional

### 4.1 Verificadores

- **Propio.** [revision_p_mas/lib_pmas.py](revision_p_mas/lib_pmas.py) sigue los Pasos 1 a 7. Lleva una aserción por afirmación del texto. Arma la cuadrícula de DS′ con un constructor propio. Verifica la disposición máxima y la final.
- **Reglas para todo $w \ge a$.** Cada regla local es una forma $\alpha w + \beta a \le 0$. Vale para todo $w \ge a \ge 1$ si y solo si $\alpha \le 0$ y $\alpha + \beta \le 0$. El verificador revisa rebaja contra base, descenso horizontal y vertical, bordes y pureza. La pureza pide un sucesor con diferencia exacta $(w, 0)$ o $(0, a)$. El verificador compara el multiconjunto de valores con $(H, C, V, V_3)$.
- **Ajeno 1.** [revision_segmentos/lib_seg.py](revision_segmentos/lib_seg.py), de la revisión de SEGMENTOS. Uso `construye`, `verifica` y el multiconjunto. Cruza una muestra fija de cada recorrido.
- **Ajeno 2.** `segmentos/ds_prima.construir2` y `segmentos/ds_alineada.verificar`. Son infraestructura de DS′, no código del Teorema P+. El encargo permite usarlas. La revisión de SEGMENTOS no las leyó. Por eso las uso solo como cruce.
- **z3.** El modelo de DS′ de `lib_seg.modelo_ds`, con las incógnitas fijas en mi solución.
- **Ideales 3D.** [revision_cuadrados/lib.py](revision_cuadrados/lib.py), de la revisión de CUADRADOS_UNO_TRES. Arma el ideal completo y revisa grado, cierre, pureza y serie por incidencias.

Toda excepción cuenta como falla. Cada falla se guarda en `<nombre>_fallas.jsonl`. Todos esos archivos quedaron vacíos.

### 4.2 Lemas locales

`python3 tablas.py 40 30 40 16` tardó 154 s. No hubo fallas.

| Lema | Caja | Cifras |
|---|---|---|
| T | $m \le 40$ | 70.851 estados con $3 \le m \le 40$, como la §10. 210 prohibidos, sin ninguna disposición. |
| T, $\kappa$ mínimo | $m \le 40$ | En cada estado, el $\kappa$ de la tabla es el mínimo entre todas las disposiciones con $L$ frente a $R$. |
| O local | $m \le 24$ | 10.183.381 pares de estados. Revisa el criterio salida-acceso, el orden por clave, $R$ frente a $L_G$ y la aceptación. |
| M1 | $m \le 40$ | 559 pares ordenados, como la §10. |
| F | $m \le 30$ | 79.715 pares ordenados, como la §10. 61.277 movidas: TT 36.481, TS 14.828, TP 2.565, SS 6.169, SP 1.045, PP 189. |
| G | $m \le 40$ | 359.779 casos. T4 301.037, T1 51.708, T3 3.378, T2 1.175, TC 1.126, T5 108, acepta 1.247. Coincide con la §10. |
| D y X | $m \le 16$ | Con $x$ máximo: 34.977 regulares, 65.968 cruzados con rol, 470 techos con $\kappa > \tilde D$, 7.476 dobles fallas. Con todo $x$: 133.976, 258.244, 470 y 7.476. |

Sobre los 70.861 estados con $m \le 40$, la tabla da: Z 13.552, U− 19.530, Q 11.270, Y1 10.241, Y 9.289, U 3.080, T 1.841, U1 1.029, S 762, G 127, P 114, F 13, W 13.

### 4.3 Construcción

Los perfiles recorren todo multiconjunto de $n$ puntos $(k, h, v, x)$. Piden $h + 2k + 2v + 3x \le m$, $\sum k$ y $\sum h$ pares, y $H + V \ge 1$. "Cota" significa $k + h \le n - 1$. "Todo $x$" significa todo $x$ entre 0 y el máximo.

| $n$ | $m$ | Puntos | Corridas por perfil | Perfiles | Corridas | Fallas |
|---|---|---|---|---|---|---|
| 2 | 1 a 24 | cota, todo $x$ | 1 | 27.352 | 27.352 | 0 |
| 2 | 1 a 16 | sin cota, todo $x$ | 1 | 132.887 | 132.887 | 0 |
| 4 | 1 a 12 | cota, todo $x$ | 1 | 4.705.520 | 4.705.520 | 0 |
| 4 | 1 a 9 | sin cota, todo $x$ | 1 | 2.198.321 | 2.198.321 | 0 |
| 4 | 1 a 10 | cota, todo $x$ | canónica y 3 variantes | 1.026.359 | 4.105.436 | 0 |
| 4 | 1 a 9 | cota, todo $x$ | todas las parejas | 430.329 | 1.534.751 | 0 |
| 6 | 1 a 6 | cota, todo $x$ | 1 | 1.714.095 | 1.714.095 | 0 |
| 6 | 6 | sin cota, todo $x$ | 1 | 1.793.586 | 1.793.586 | 0 |
| 6 | 1 a 5 | cota, todo $x$ | canónica y 3 variantes | 168.617 | 674.468 | 0 |
| 6 | 1 a 5 | cota, todo $x$ | todas las parejas | 168.617 | 1.229.599 | 0 |
| 8 | 1 a 5 | cota, todo $x$ | 1 | 2.796.448 | 2.796.448 | 0 |
| 8 | 1 a 4 | cota, todo $x$ | canónica y 3 variantes | 132.259 | 529.036 | 0 |
| 8 | 1 a 3 | cota, todo $x$ | todas las parejas | 3.699 | 122.085 | 0 |
| 10 | 1 a 4 | cota, todo $x$ | 1 | 852.681 | 852.681 | 0 |
| 2 a 10 | rangos de la §10 | cota, $x$ máximo | 1 | 702.896 | 702.896 | 0 |
| 2 a 20 | 1 a 24 | al azar | canónica y 2 variantes | 100.000 | 300.000 | 0 |
| 2 a 20 | 1 a 24 | al azar, sesgado | canónica y 2 variantes | 100.000 | 300.000 | 0 |
| | | | | | **23.719.161** | **0** |

La fila de los rangos de la §10 repite perfiles de las filas con cota. La cota es automática si $m \le n - 1$, pues $k + h \le h + 2k \le m$. Así, las filas con cota de $n = 6$ y $m \le 5$, de $n = 8$ y de $n = 10$ ya cubren todo perfil.

Las variantes eligen al azar:

- las parejas dentro de cada clase de paridad;
- el par flexible del Paso 5;
- los pares de M1 y del Lema F;
- los empates del orden;
- la opción que el Paso 2 prueba primero.

"Todas las parejas" recorre toda forma de armar las parejas del Paso 1. Cada forma corre dos veces: una canónica y una al azar.

**Rangos de la §10.** Con $x$ máximo y cota, reproduje los perfiles del autor: 693, 246.868, 395.058, 55.127 y 5.150. Ninguno falló. El punto 3 del Lema X apareció en 386 perfiles, como dice la §10. Aparecieron M1 (1.233 veces) y las seis fusiones. Aparecieron T1 (2.864), T2 (421), T3 (136), T4 (1.964) y TC (156). T5 no apareció: ver O3.

**Azar.** Cada recorrido al azar tiene 100.000 perfiles, con $n$ par entre 2 y 20 y $m$ entre 1 y 24. En el 40 % de los puntos, $x$ baja al azar. El recorrido sesgado pone $h = v = 0$ en el 85 % de los puntos. Así abundan los pares G sin aceptante. En el sesgado hubo 2.041 movidas del Lema G y 170.509 de M1.

**Totales.** En todas las corridas hubo 7.155 dobles fallas del Lema X y 210.883 M1. Hubo 435.015 fusiones TT y 789.165 colgantes soltados. Las transferencias se aplicaron así: T1 65.698 veces, T2 14.108, T3 5.926, T4 64.580 y TC 6.382. T5 nunca se aplicó.

**Cruces.** `lib_seg` cruzó 362.258 perfiles. Con $n = 2$ y cota cruzó todos. [revision_p_mas/cruce_externo.py](revision_p_mas/cruce_externo.py) tomó 3.000 perfiles al azar. Tienen $n$ par entre 2 y 12 y $m$ entre 1 y 14. La mitad es sesgada. `ds_prima.construir2` dio mi cuadrícula en los 3.000. `ds_alineada.verificar` los aceptó. z3 aceptó los primeros 600, con la misma cuadrícula y sin solapes. En 442 perfiles quedó un par G con su aceptante.

### 4.4 Ideales 3D

[revision_p_mas/ideales_p_mas.py](revision_p_mas/ideales_p_mas.py) arma espacios lineales al azar con $|Q| \in \{2, 4, 6, 8\}$. Sus rectas mixtas de tres o más puntos son de tipo $(2,2)$, $(1,3)$, $(2,1)$ o $(1,2)$. Cada espacio cumple $C \ge 1$, $V_3 \ge 1$ y $H + V \ge 1$. Puede haber rectas puras. El programa lee $(k_q, h_q, v_q, x_q)$ de cada punto. Corre la construcción canónica y una variante al azar. Arma el ideal 3D con $(w, a) \in \{(1,1), (2,1), (3,2), (7,2)\}$.

Las semillas 11 y 12 dieron 568 espacios: 142 por cada $|Q|$, con $m$ entre 4 y 10. Hubo $H \ge 1$ en 342, $V \ge 1$ en 497 y rectas puras en 254. Se armaron 4.544 ideales con 26.988.868 monomios. Todos pasaron. Aparecieron los trece tipos, M1, fusiones, T2, T4 y colgantes soltados.

Control negativo: en cada espacio, una celda no nula pasa a cero. El control 3D rechazó las 568 cuadrículas alteradas.

### 4.5 Controles negativos

[revision_p_mas/controles.py](revision_p_mas/controles.py) rompe una regla por vez. Juzga la cuadrícula solo con las reglas locales. Usa $x$ máximo y cota. Los rangos $(n, m_{\max})$ son $(2, 16)$, $(4, 10)$, $(6, 5)$ y $(8, 4)$.

| Regla rota | Perfiles afectados | Fallan |
|---|---|---|
| Ninguna | 203.419 | 0 |
| Sin el punto 3 del Lema X | 85 | 58, por la cuenta |
| Sin M1 | 974 | 449 |
| Sin Lema F | 2.957 | 576 |
| Sin Paso 5 | 1.406 | 1.038 |
| Par G al final | 9.035 | 5.846 |
| Clase D ordenada por salida | 14.573 | 8.473 |
| Quita de derecha a izquierda | 143.823 | 33.960 |
| Última columna: ternas antes que colgante | 207 | 204 |

Cada regla hace falta. El verificador detecta cada ruptura.

### 4.6 Ejemplos

[revision_p_mas/ejemplos.log](revision_p_mas/ejemplos.log) muestra una cuadrícula por rasgo:

- doble falla del Lema X;
- M1;
- fusión P,P;
- T2 con W;
- T3 con U, seguido de una fusión;
- par G con aceptante;
- P último con el colgante soltado.

## 5. Reproducción

Desde `avances-2026-12-07/dos-pesos-mixtos/revision_p_mas/`. Hace falta Python 3 y z3.

```
zsh lanzar.sh 1      # luego 2, 3, 4 y 5; COLA=programa antepone una cola
python3 ejemplos.py
python3 resumen.py   # totales de la §4.3, desde los registros
```

El lote 1 corre `tablas.py 40 30 40 16`. El lote 2 corre `controles.py 2:16 4:10 6:5 8:4`. El lote 5 corre los rangos de la §10, `cruce_externo.py 3000 5` e `ideales_p_mas.py` con las semillas 11 y 12. Los rangos de la §10 usan `recorrido.py todo N 3 MMAX --xmax`. Los pares (N, MMAX) son (2, 16), (4, 12), (6, 6), (8, 4) y (10, 3).

Archivos de `revision_p_mas/`:

- `lib_pmas.py`: tabla de tipos, columnas, construcción, cuadrícula y verificador.
- `tablas.py`: barrido de los lemas locales.
- `recorrido.py`: recorridos completos, al azar, con variantes y con todas las parejas.
- `cruce_externo.py`: cruce con `ds_prima`, `ds_alineada` y z3.
- `ideales_p_mas.py`: ideales 3D sobre espacios lineales.
- `controles.py`: controles negativos.
- `ejemplos.py`: un ejemplo por rasgo.
- `lanzar.sh`: lanza los lotes en segundo plano, con una cola opcional.
- `resumen.py`: suma perfiles, corridas, fallas y cruces de los registros.
- `*.log` y `*_fallas.jsonl`: registros de cada corrida.

— revisión independiente de Claude Opus 5.5, 8 de diciembre de 2026
