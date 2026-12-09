# Revisión de TEOREMA_IMPAR.md

9 de diciembre de 2026. Instancia revisora independiente: Claude Opus 5.5. Ningún humano revisó este texto.

Revisé [TEOREMA_IMPAR.md](TEOREMA_IMPAR.md) en su versión de 191 líneas. Los números de línea remiten a esa versión. Leí estas secciones:

- TEOREMA_R, §1 y §3;
- TEOREMA_R_PRIMA, §1;
- TEOREMA_R_ES, §1 y §2;
- TEOREMA_PAR, §1 y §3;
- FRANJA, §1 a §5.

Escribí mis programas desde esos textos. Recién después leí [segmentos/impar.py](segmentos/impar.py). Usé `barrido.factible` como modelo por punto. Armé las cuadrículas con el código del autor. Las controlé con un verificador propio.

"Probado" indica una prueba a mano. "Comprobado" indica un cómputo finito. Una respuesta `unsat` de z3 es un cómputo finito. Vale para todo $n$ y todo $m$, pero no trae certificado.

## Dictamen

No hallé errores ni huecos de prueba. La regla de $O$ y los hechos del modelo son correctos. Mi codificación z3 propia da `unsat` en los quince casos. El Corolario m impar vale con las citas que da. Hay siete hallazgos menores. Ninguno cambia la verdad de un enunciado. Reproduje todas las cifras de la §2 y la §5.

| afirmación | dictamen | base |
|---|---|---|
| Regla de $O$ con $m$ impar (§1) | correcta | probada; 6.190 casos contra fuerza bruta; ver O3 |
| Paridad de $r$ y $M$ (§1) | correcta | probada |
| Hechos (N1) a (N3), (H1), (H5) a (H7) (§1) | correctos | probados; z3 sobre el modelo en 34 pares $(n, m)$ |
| Relajación $P = pM$ (§2) | legítima | las cuatro cotas valen con $P = pM$ |
| Teorema m impar (§2) | correcto | codificación z3 propia: `unsat` en los quince casos |
| Casos no vacíos (§2) | correcto | un vector del modelo en cada caso; ver M5 |
| Ninguna fila sobra (§2) | correcto | vale también en el modelo; ver O2 |
| Control de la codificación (§2) | reproducido | 364.940 elecciones y 407.364 vectores |
| Observación con $m = 3$ (§3) | correcta y vacía | ver M2 |
| Corolario m impar (§3) | correcto | sin hipótesis ocultas; ver M6 |
| Estado del punto 1a (§4) | no afirma de más | dentro de sus hipótesis; ver M7 |
| Cifras de la §5 | reproducidas | seis recorridos y dos lotes de cuadrículas |
| Intentos fallidos (§6) | comprobados | salvo el primero; ver la §8 |

## 1. La regla de $O$ con $m$ impar

Probada en las dos direcciones.

- Una caja con $t$ treses tiene resto $m - 3t$. Con $m$ impar, es impar si y solo si $t$ es par.
- Sea $j$ la cantidad de cajas con $t$ impar. Entonces $O = K - j_{\max}$.
- Necesidad: cada caja con $t$ impar lleva un tres o más. Así $j \le \tau$.
- La suma de los $t$ tiene la paridad de $j$.
- Cada caja lleva a lo sumo $M_i$ o $M_p$ treses. Eso da la cota superior.
- Suficiencia: toda suma con esa paridad entre las cotas se alcanza (TEOREMA_R, §3).
- Con $M$ impar vale $M_p = M - 1$. La cuenta de la línea 44 es correcta.
- Con $M$ par vale $M_i = M - 1$. La cuenta de la línea 46 es correcta.
- Con $M$ impar y $\tau = K$, la regla da $\max(0, K \bmod 2)$. Coincide con $O = 0$ porque $K$ es par.

La hipótesis "$K$ par" hace falta. Con $K$ impar, la regla falla en 573 de 897 casos. La nota usa la regla con $K = N$ y con $K = N - 2$. Los dos son pares y $\ge 2$, pues $p \ge 2$.

Comprobado con [revision_impar/regla_o.py](revision_impar/regla_o.py) en estos casos:

- $K$ par de 2 a 16;
- $m$ impar desde 3 hasta 41, 31 o 21, según $K$;
- $0 \le \tau \le KM + 3$.

Son 6.190 casos, 5.800 finitos. La fuerza bruta, la programación dinámica y la regla coinciden en todos.

## 2. Hechos del modelo

Probados. Cada hecho sale de las restricciones de la línea 20.

- (N1): $\Delta$ es la suma de los $\sigma_q \ge 0$.
- (N2): en cada punto $q$ vale $c_q + v_q + t_q \le \mu$.
  - Si $t_q \ge 1$, sale de $2(c_q + v_q + t_q) \le m - 1$.
  - Si $t_q = 0$, sale de $2(c_q + v_q) \le m$, con $m$ impar.
  - La suma da $2C + V + V_3 \le n\mu$.
- (N3): en cada punto $b$ vale $2(h_b + c_b) \le n$. Como $n$ es impar, $h_b + c_b \le p$. La suma sobre los $m$ puntos da $H + 2C \le pm$.
- (H1): $3t_q \le m$.
- (H5): los $n - T$ puntos restantes tienen $t_q \le M - 1$.
- (H6), con $r = 1$: un punto con $t_q = M$ cumple $h_q + 2c_q + 2v_q + \sigma_q = 1$.
  - Así $c_q = v_q = 0$ y $h_q + \sigma_q = 1$.
  - La suma da $T \le 2H + \Delta$.
  - Dos puntos tienen $c_q \ge 1$, pues $\sum c_q = 2C$ y $c_q \le C$.
  - Esos dos puntos no tienen $t_q = M$. Así $T \le n - 2$.
- (H7), con $r = 0$: un punto con $t_q = M$ tiene $c_q = 0$. Vale el mismo argumento.
- Paridad: $m = 3M + r$ es impar. Luego $M$ y $r$ tienen distinta paridad.

Con $r = 2$, la cota $T \le n - 2$ no vale. Lo confirma el modo `r2` de [revision_impar/hechos_modelo.py](revision_impar/hechos_modelo.py). Ese modo halla vectores del modelo con $\delta > p$ y $V_3 > n(M - 1) + n - 2$. Allí (H5) da $T \ge n - 1$ en toda solución. Ejemplos: $(5, 11, 0, 1, 0, 14)$, $(7, 17, 0, 1, 0, 34)$ y $(9, 17, 0, 1, 0, 44)$.

Comprobado sobre el modelo. El mismo programa copia las restricciones de `barrido.factible`. El modo `simbolico` fija $(n, m)$ y deja libres $H$, $C$, $V$ y $V_3$. Pide $C \ge 1$, $V_3 \ge 1$ y $\delta > p$. z3 busca una solución por punto que viole un hecho. Responde `unsat` en todo hecho y en todo par de esta lista:

- $n \in \{5, 7, 9\}$ y $m \le 19$;
- $n \in \{11, 13\}$ y $m \le 13$.

Son 34 pares $(n, m)$. En cada uno, el modelo con $\delta > p$ tiene vectores.

La copia coincide con `factible`. Lo controlé de dos maneras.

- El modo `vectores` compara la copia y `factible` en todo el conjunto relajado.
  - Recorrió $n = 5$ con $m \le 11$ y $n = 7$ con $m \le 9$.
  - Son 28.591 vectores, 22.690 del modelo. No hay diferencias.
  - En esos vectores del modelo, ninguna solución viola un hecho que usa $T$.
  - Lo detuve en el par $(7, 11)$. Allí avanzaba lento.
- [revision_impar/copia_factible.py](revision_impar/copia_factible.py) toma 100 vectores al azar en 26 pares más. Son 2.600 vectores, 1.528 del modelo. No hay diferencias.
- El par $(7, 11)$ quedó sin este control.

## 3. La relajación $P = pM$

Probada.

- $P \ge 2M$ sale de $p \ge 2$. $P \ge p$ sale de $M \ge 1$.
- $P - p - 2M + 2 = (p - 2)(M - 1) \ge 0$.
- Con $r = 1$, $M$ es par y $M \ge 1$. Luego $M \ge 2$.
- Con $r = 1$ vale $P - 2p - 2M + 4 = (p - 2)(M - 2) \ge 0$.
- Toda solución con $P = pM$ cumple los hechos relajados. Así `unsat` con $P$ libre da `unsat` con $P = pM$.

Con $r$ fijo, los productos de la fórmula quedan lineales:

- $nm = 6P + 2pr + 3M + r$ y $pm = 3P + pr$;
- $n(M - 1) = 2P - 2p + M - 1$;
- $NM = 2P$ y $N(M - 1) = 2P - 2p$;
- $(N - 2)M = 2P - 2M$ y $(N - 2)(M - 1) = 2P - 2p - 2M + 2$.

Comprobado: las cuatro cotas valen con $P = pM$, $2 \le p \le 300$ y $1 \le M \le 300$. La cuarta se controla con $M$ par. Con $m$ impar hasta 2.000, $r = 1$ equivale a $M$ par.

La relajación no sobra. Sin la cuarta cota, z3 halla soluciones con $r = 1$ y $P \ne pM$. Están en la parte B con $\Delta = 0$. Sin $P - p - 2M + 2 \ge 0$, z3 halla soluciones con $r = 2$ y $P \ne pM$. Están en la parte B con $V = 0$. Con $P = pM$ exacto, fijé $p$ de 2 a 12. Mi codificación da `unsat` en los quince casos.

## 4. El Teorema m impar

Comprobado con una codificación z3 propia.

[revision_impar/z3_impar.py](revision_impar/z3_impar.py) sale de cuatro fuentes: TEOREMA_R, §1 y §3; TEOREMA_R_PRIMA, §1; TEOREMA_R_ES, §1; y la tabla de la nota. No usa `impar.py`. Sus parámetros son los de la línea 85, más $\mu$. Agrega el hecho $m \ge 5$.

- Da `unsat` en los quince casos, en 1,5 s.
- Sin el hecho $m \ge 5$, da `unsat` en 4,3 s.
- Con $P = pM$ exacto y $p \le 12$ fijo, da `unsat` en los quince.

**Control de mi codificación.**

- [revision_impar/compara.py](revision_impar/compara.py) fija cada vector en la codificación.
- Lee las coordenadas de cada candidato y el valor de su hipótesis.
- Los compara con mi biblioteca entera, [revision_impar/lib_impar.py](revision_impar/lib_impar.py).
- Con $n \le 7$ y $m \le 13$: 130.767 vectores y 1.243.562 evaluaciones.
- Con $n \le 9$ y $m \le 11$: 190.749 vectores y 1.701.414 evaluaciones.
- No hay diferencias.

**Cruce con el autor.** [revision_impar/cruce_autor.py](revision_impar/cruce_autor.py) compara mi biblioteca con los programas del autor.

- Coinciden los conjuntos de $F$ y $(F, Z^*)$ que cumplen cada hipótesis. La muestra tiene 3.000 vectores al azar.
- Las listas de candidatos coinciden en los 407.364 vectores de `vectores(9, 13)`.
- El primer candidato que sirve coincide en 56.626 vectores, con $n \le 7$ y $m \le 11$.
- Corrí de nuevo `impar.py z3`. El registro coincide línea por línea con `segmentos/impar_z3.log`.

**Casos no vacíos.** Con $P$ libre, los hechos de cada caso son satisfacibles. Mi codificación halla además un testigo con $P = pM$ y $p = 2$ en cada caso. [revision_impar/casos_modelo.py](revision_impar/casos_modelo.py) busca un vector del modelo en cada caso. Lo halla en los quince:

| $r$ | parte A | B, $V = 0$, $\Delta = 0$ | B, $V = 0$, $\Delta = 1$ | B, $V = 1$, $\Delta = 0$ | B, $V = 1$, $\Delta = 1$ |
|---|---|---|---|---|---|
| 0 | (5, 9, 0, 1, 0, 1) | (5, 9, 5, 2, 0, 9) | (5, 9, 6, 2, 0, 8) | (5, 9, 6, 1, 1, 9) | (5, 9, 7, 1, 1, 8) |
| 1 | (5, 7, 0, 1, 0, 1) | (5, 7, 8, 1, 0, 5) | (5, 7, 6, 1, 0, 6) | (5, 7, 7, 1, 1, 5) | (5, 7, 8, 1, 1, 4) |
| 2 | (5, 5, 0, 1, 0, 1) | (5, 11, 6, 1, 0, 13) | (5, 5, 7, 1, 0, 2) | (5, 5, 6, 2, 1, 1) | (5, 5, 6, 1, 1, 2) |

Los vectores son $(n, m, H, C, V, V_3)$, como en la nota.

**Hechos que hacen falta.** Quité un hecho por vez. El registro es `z3_hechos.log`.

- En los tres $r$ sobran $M \ge 1$, $T \ge 0$, $P \ge 2M$ y $P \ge p$.
- Con $r = 0$ sobran además $p \ge 2$, $C \ge 1$, $T \le n$, (H5), (H7) y $P - p - 2M + 2 \ge 0$.
- Con $r = 1$ sobran además $T \le n$ y $P - p - 2M + 2 \ge 0$.
- Los demás hechos hacen falta en algún caso.
- Algunos hacen falta solo con testigos de $P \ne pM$. Así pasa con la paridad de $M$ y con (N2).

**Filas que hacen falta.** Quité una fila por vez. El registro es `z3_filas.log`. Cada quita deja una solución en algún caso. Eso confirma la línea 106 para la fórmula. [revision_impar/filas_necesarias.py](revision_impar/filas_necesarias.py) va más lejos. Busca vectores del modelo donde sirve una sola fila. Los halla para las diez filas (O2).

## 5. La observación con $m = 3$

La prueba es correcta. El enunciado es vacío.

- Probado: la cuenta de la línea 119. Vale $\Delta + 2H - N + \tau = 2(n - 2C - V - V_3)$.
- (N2) vale con $m = 3$. Su prueba en la §2 de esta revisión no pide $m \ge 5$.
- Comprobado: $F = (1, 0, 0)$ cumple R en 163.198 vectores.
- Esos vectores tienen $m = 3$, $n \le 31$, (N1), (N2) y $V_3 \le n$.
- El modelo no tiene vectores con $m = 3$, $C \ge 1$ y $V_3 \ge 1$.
- `factible` rechaza los 7.056 vectores consultados, con $n \le 9$.
- Razón en el modelo: pide $C + V + 3V_3 \le \binom{m}{2} = 3$.
- Razón geométrica: una recta $(1,3)$ contiene todo $T$. Toda recta con dos puntos de $T$ es esa recta. Luego $C = 0$.

Ver M2.

## 6. El Corolario m impar

Correcto con las citas que da. No hallé hipótesis ocultas.

- Corolario R (TEOREMA_R, línea 40): pide $n \ge 5$ impar, $C \ge 1$, $V_3 \ge 1$ y los cuatro tipos. Coincide.
- Corolario R′ (TEOREMA_R_PRIMA, línea 36): agrega $m$ impar. Coincide.
- Corolario de TEOREMA_R_ES (línea 56): pide lo mismo que R. Usa la unidad $(n - 3, 0, 0)$.
- Su prueba saca $\operatorname{rk}(Q) = 3$ de $C \ge 1$ y $V_3 \ge 1$. Así aplica el Lema 4.
- El Teorema m impar pide un vector del modelo. Su prueba usa solo hechos de la línea 20.
- Esas restricciones son conteos directos en una configuración.
  - Las rectas por $q$ cortan $T$ en partes disjuntas.
  - Las rectas por $b$ cortan $Q$ en partes disjuntas.
  - Cada punto $q$ está en a lo sumo $C$ cuadrados.
- Así el primer paso de la prueba no necesita las secciones de cómputo citadas. Ver M6.
- Las cuadrículas usan el Lema de orden. Hay 116 cuadrículas R-es con $h^* \ge 2$ entre las del primer candidato. Mi verificador las acepta.
- Las cuadrículas de R y R′ están en modo plano y no usan la unidad.
- Lo controlé en todo candidato de R o R′ que sirve, con $n \le 7$ y $m \le 9$.
- Son 43.482 cuadrículas de R y 3.262 de R′ ([revision_impar/plano.py](revision_impar/plano.py)).

## 7. El estado del punto 1a (§4)

No afirma de más dentro de las hipótesis de la línea 129. Controlé cada cita.

- $m$ par: el Corolario m par (TEOREMA_PAR, línea 107) tiene las mismas hipótesis.
- Franja alta: FRANJA, §4, pide $m \ge 5$, $V_3 \ge 1$, $1 \le \delta \le p$, $u \ge 1$ y (N1) a (N3).
- FRANJA, línea 88, da $\delta \ge 1$ en la franja alta. Su única unidad es $(n - 3, 0, 0)$, del Lema 4.
- Franja con $H \le p - \delta$: el Teorema de la franja (FRANJA, §2) pide (N1) a (N4). Con $m = 5$ da $k = 0$.
- Unidades con $k \ge 1$: FRANJA, §3 y §5. Con $n \le 17$ las da TEOREMA_R_SAT_BANDAS, §3.
- $n$ par: Teorema P (SEGMENTOS, §8) y Teorema P+ (TEOREMA_P_MAS). Los dos piden $C \ge 1$ y $V_3 \ge 1$.

La cadena usa pruebas asistidas: z3 en TEOREMA_PAR, en la franja alta y en esta nota. La Conjetura F′ con $n \le 17$ es un cómputo. La línea 13 no lo dice (O5). Ver también M7.

## 8. Cifras de la §2, la §5 y la §6

Reproducidas.

- Línea 110: [revision_impar/cifras_control.py](revision_impar/cifras_control.py) cuenta las elecciones del control.
- Da 5.758 de R, 5.758 de R′, 140.536 de R-es y 212.888 de R-ew. La suma es 364.940.
- Línea 111: el mismo programa cuenta 407.364 vectores en `vectores(9, 13)`.
- Primera tabla de la §5: [revision_impar/recorrido.py](revision_impar/recorrido.py) da los mismos totales y 0 fallas.
- Segunda tabla: las seis columnas coinciden en los seis rangos.
- Tres columnas mías valen 0: "A por R-es", "A por R-ew" y "B por R′".
- Línea 166: [revision_impar/cuadriculas.py](revision_impar/cuadriculas.py) arma las cuadrículas con el código del autor. Da las mismas cantidades:

| rango | R | R′ | R-es | R-ew |
|---|---|---|---|---|
| $n \le 7$, $m \le 13$ | 123.123 | 2.341 | 556 | 98 |
| $n = 9$, $m \le 11$ | 124.770 | 1.320 | 360 | 48 |

- [revision_impar/verificador_propio.py](revision_impar/verificador_propio.py) acepta las 252.616 cuadrículas.
- Modo `todos`: arma una cuadrícula por cada candidato que sirve. Con $n \le 7$ y $m \le 11$ son 183.946. Mi verificador acepta todas.
- Modo `mutar`: cambia una celda o permuta dos, en 3.000 cuadrículas.
- Mi verificador y `ds_alineada.verificar` coinciden en las 18.000 mutaciones. Rechazan 14.513 y aceptan 3.487.
- Línea 171: los dos vectores están en el modelo. Solo R-es los cubre. El primer candidato de la tabla final es la fila 9.
- Línea 172: $p = 18$, $M = 14$ y $P = 44$ cumplen las tres cotas. Violan la cuarta: $44 - 36 - 28 + 4 = -16$.
- Línea 173: ver la §2 de esta revisión.
- No reproduje la línea 170. La nota no da la familia de 200 candidatos.

## 9. Hallazgos

La gravedad es error, hueco o menor. No hallé errores ni huecos. Los siete hallazgos son menores.

### M1. La hipótesis R se cita en la sección equivocada

Gravedad: menor. Afecta solo la cita.

Las líneas 54 y 99 dicen "TEOREMA_R, §2". La hipótesis R está en TEOREMA_R, §1 ("Enunciado"). La §2 de TEOREMA_R es el Lema de frente.

Arreglo: escribir "TEOREMA_R, §1" en las líneas 54 y 99.

### M2. La observación con $m = 3$ es vacía

Gravedad: menor. El enunciado es verdadero, pero no cubre ningún vector.

Las líneas 11, 117 a 121 y 131 tratan $m = 3$ con $C \ge 1$ y $V_3 \ge 1$. Las líneas 12 y 123 agregan "o $m = 3$" al corolario. Esos vectores no existen.

- El modelo pide $C + V + 3V_3 \le \binom{m}{2} = 3$. Con $C \ge 1$ y $V_3 \ge 1$ queda $4 \le 3$.
- En una configuración, una recta $(1,3)$ contiene todo $T$. Así $C = 0$.
- `factible` rechaza los 7.056 vectores consultados.

La línea 121 dice "Esta observación cierra $m = 3$". Lo cierra por vacuidad. El texto no lo dice.

Arreglo: reemplazar la observación por esta frase: "Con $m = 3$, $C \ge 1$ y $V_3 \ge 1$ no coexisten, pues $C + V + 3V_3 \le 3$." Quitar "o $m = 3$" de las líneas 12 y 123. Anotar en la línea 131 que el caso es vacío.

### M3. TEOREMA_R también llama $\delta$ a $\delta_R$

Gravedad: menor. Puede confundir la hipótesis $\delta > p$.

La línea 7 dice "TEOREMA_R_PRIMA llama $\delta$ a $\delta_R$". TEOREMA_R, línea 21, define igual $\delta = 2(n\mu - 2C - V - V_3)$. La nota toma la notación de TEOREMA_R. Allí $\delta$ es $\delta_R$.

Arreglo: escribir "TEOREMA_R, §1, y TEOREMA_R_PRIMA llaman $\delta$ a $\delta_R$."

### M4. La línea 81 olvida el tope $y_0 \le M$

Gravedad: menor. Afecta la explicación, no la prueba.

La línea 81 dice "Con $y_0$, $\tau^*$ vale 0 o 1". Vale solo con $y_0 < M$. Si $\lfloor (V_3 - c)/2 \rfloor > M$, entonces $y_0 = M$ y $\tau^* \ge 2$. Ejemplo del modelo: $(5, 11, 0, 1, 0, 11)$. Allí $c = M = 3$, $y_0 = 3$ y $\tau^* = 2$.

Arreglo: escribir "Con $y_0 < M$, $\tau^*$ vale 0 o 1."

### M5. Los casos no vacíos se comprueban con $P$ libre

Gravedad: menor. La conclusión vale. La base que da la nota no alcanza.

La línea 104 dice: "Los hechos solos son satisfacibles en cada caso, así que ningún caso es vacío." El modo `z3` comprueba la satisfacibilidad con $P$ libre. Una solución con $P \ne pM$ no da un vector. Una solución con $P = pM$ da un vector, quizá fuera del modelo.

Mis controles confirman la conclusión. Hallé un testigo con $P = pM$ en cada caso. Hallé también un vector del modelo en cada caso (§4 de esta revisión).

Arreglo: escribir "con $P$ libre" en la línea 104. Agregar la tabla de vectores del modelo de la §4 de esta revisión.

### M6. Faltan citas en la prueba del Corolario m impar

Gravedad: menor. Las fuentes existen. La nota no las nombra.

La línea 125 tiene tres problemas.

- "El Lema 4 la da" no dice dónde está. Es el Lema 4 de TRES_MAS_UNO, línea 144.
- "El Corolario de TEOREMA_R_ES" no da sección. Está en TEOREMA_R_ES, §1.
- "(SEGMENTOS, §4; CUADRADOS_UNO_TRES, §5)" remite a secciones de cómputo. SEGMENTOS, §4, afirma el hecho sin prueba.

El tercer problema tiene un arreglo corto. La prueba del teorema usa solo hechos de la línea 20. Esas restricciones son conteos directos (§6 de esta revisión).

Arreglo: citar "TRES_MAS_UNO, Lema 4" y "TEOREMA_R_ES, §1". Reemplazar la cita del modelo por una frase de conteo. Por ejemplo: "Las rectas por un punto cortan el otro conjunto en partes disjuntas. Eso da las restricciones de la §1."

### M7. La §4 usa un término no definido y omite $n = 3$

Gravedad: menor. Afecta la lectura del estado.

- La línea 137 dice "la franja baja". FRANJA no define ese término.
- La línea 137 dice "Así queda abierto solo esto". Vale bajo las hipótesis de la línea 129: $n \ge 5$, $C \ge 1$ y $V_3 \ge 1$.
- La frase siguiente pasa a $n$ par. Así la lista parece cubrir todo el punto 1a.
- La nota no dice quién cubre $n = 3$. TEOREMA_R, línea 48, dice que su construcción falla con $n = 3$.

Arreglo: escribir "la franja con $H \le p - \delta$". Escribir "Bajo estas hipótesis, queda abierto solo esto". Agregar una frase sobre $n = 3$.

### Observaciones

- **O1.** Sobran hechos en la fórmula. $P \ge 2M$ y $P \ge p$ (línea 96) no hacen falta en ningún caso. Con $r = 0$ tampoco hacen falta (H5) ni (H7). El detalle está en la §4 de esta revisión.
- **O2.** Ninguna fila sobra, también en el modelo. Para cada fila hay un vector del modelo con $\delta > p$ donde solo esa fila sirve:

| fila | vector | caso |
|---|---|---|
| 1 | (5, 5, 0, 1, 0, 1) | A, $r = 2$ |
| 2 | (5, 11, 3, 1, 9, 9) | A, $r = 2$ |
| 3 | (5, 7, 7, 1, 4, 3) | A, $r = 1$ |
| 4 | (5, 9, 0, 1, 15, 3) | A, $r = 0$ |
| 5 | (5, 7, 8, 1, 6, 1) | A, $r = 1$ |
| 6 | (7, 9, 16, 5, 3, 1) | A, $r = 0$ |
| 7 | (7, 11, 9, 10, 0, 6) | B, $r = 2$ |
| 8 | (7, 13, 0, 13, 0, 13) | B, $r = 1$ |
| 9 | (5, 7, 4, 3, 0, 5) | B, $r = 1$ |
| 10 | (5, 5, 7, 1, 0, 2) | B, $r = 2$ |

- **O3.** La línea 42 atribuye a TEOREMA_R, §3, un "si y solo si". TEOREMA_R, §3, dice solo "se alcanzan las sumas". La otra dirección es inmediata. La nota la explica en parte.
- **O4.** La línea 20 dice "entre otras". Las restricciones omitidas no entran en la prueba. Una de ellas vacía el caso $m = 3$ (M2).
- **O5.** La línea 13 enuncia Stanley sin marcar las pruebas asistidas. La §7 de esta revisión las nombra.
- **O6.** La línea 14 dice "recorre el modelo". La línea 141 dice que recorre un conjunto mayor.
- **O7.** Con $r = 0$, la fórmula admite $M = 1$, o sea $m = 3$. El hecho $\delta > p$ lo excluye. Mi codificación da `unsat` con el hecho $m \ge 5$ y sin él.

## 10. Lo que no revisé

- Las pruebas de los Teoremas R, R′, R-es, R-ew y S.
- Las pruebas del Lema 4 y del Lema de orden.
- De esos enunciados busqué solo hipótesis y alcance.
- Las pruebas de FRANJA, TEOREMA_PAR, SEGMENTOS, §8, y TEOREMA_P_MAS.
- El cómputo de la Conjetura F′ (REVISION_BANDAS, §3.3).
- La construcción de las cuadrículas. Usé el código del autor. Verifiqué cada cuadrícula con mi verificador.
- Que `barrido.factible` contenga toda configuración. Los hechos que usa la prueba salen de conteos directos (§6 de esta revisión).
- El `unsat` de z3 no trae certificado. Mi codificación y la del autor coinciden. Con $p \le 12$ comprobé también sin relajación.
- La línea 170 de la §6.
- El caso $n = 3$.

## 11. Reproducción

Desde `revision_impar/`. Cada comando escribe en la salida estándar. Entre corchetes va el registro.

```
python3 regla_o.py                               # [regla_o.log]
python3 recorrido.py 5 7 19                      # [recorrido_n5_n7_m19.log]
python3 recorrido.py 5 5 29                      # [recorrido_n5_m29.log]
python3 recorrido.py 9 9 17                      # [recorrido_n9_m17.log]
python3 recorrido.py 11 11 13                    # [recorrido_n11_m13.log]
python3 recorrido.py 13 13 11                    # [recorrido_n13_m11.log]
python3 recorrido.py 15 15 9                     # [recorrido_n15_m9.log]
python3 hechos_modelo.py simbolico 5 9 19        # [hechos_simbolico_n5_n9.log]
python3 hechos_modelo.py simbolico 11 13 13      # [hechos_simbolico_n11_n13.log]
python3 hechos_modelo.py vectores 5 7 11         # [hechos_vectores_n5_n7_m11.log] lo detuve en n = 7, m = 11
python3 copia_factible.py 100                    # [copia_factible.log]
python3 hechos_modelo.py relajacion              # [hechos_relajacion.log]
python3 hechos_modelo.py r2 9 17                 # [hechos_r2.log]
python3 z3_impar.py teorema                      # [z3_teorema.log]
python3 z3_impar.py sin_m5                       # [z3_sin_m5.log]
python3 z3_impar.py vacuidad                     # [z3_vacuidad.log]
python3 z3_impar.py hechos                       # [z3_hechos.log]
python3 z3_impar.py filas                        # [z3_filas.log]
python3 z3_impar.py p_fijo 12                    # [z3_p_fijo.log]
python3 compara.py 7 13                          # [compara_n7_m13.log]
python3 compara.py 9 11                          # [compara_n9_m11.log]
python3 casos_modelo.py 7 13                     # [casos_modelo.log]
python3 filas_necesarias.py 5 9 17 300           # [filas_necesarias.log]
python3 m3.py 31                                 # [m3.log]
python3 intentos.py                              # [intentos.log]
python3 cifras_control.py                        # [cifras_control.log]
python3 plano.py 7 9                             # [plano.log]
python3 cruce_autor.py 3000                      # [cruce_autor.log]
python3 cuadriculas.py primero 5 7 13            # [cuadriculas_primero_n5_n7_m13.log]
python3 cuadriculas.py primero 9 9 11            # [cuadriculas_primero_n9_m11.log]
python3 cuadriculas.py todos 5 7 11              # [cuadriculas_todos_n5_n7_m11.log]
python3 cuadriculas.py mutar 5 9 11 3000         # [cuadriculas_mutar.log]
cd ../segmentos && python3 impar.py z3           # [../revision_impar/autor_impar_z3.log]
```

z3 puede dar otros testigos sat en otra corrida. Los veredictos no cambian. La biblioteca común es `lib_impar.py`. El verificador de cuadrículas es `verificador_propio.py`. Los programas importan `barrido` desde `busquedas_cuadrados/`. `cuadriculas.py` y `cruce_autor.py` importan los módulos del autor desde `segmentos/`.
