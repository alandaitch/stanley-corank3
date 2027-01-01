# Revisión de TEOREMA_PAR.md

9 de diciembre de 2026. Instancia revisora independiente: Claude Opus 5.5. Ningún humano revisó este texto.

Revisé [TEOREMA_PAR.md](TEOREMA_PAR.md) en su versión de 147 líneas, con las cifras completas. Los números de línea remiten a esa versión. Leí TEOREMA_R, §1 a §3, TEOREMA_R_ES, §1 y §2, y FRANJA, §1. Escribí mis programas desde esos textos. Recién después leí [segmentos/par.py](segmentos/par.py). Usé `barrido.factible` como modelo por punto. Armé las cuadrículas con la construcción del autor. Las controlé con un verificador propio. Mis programas y registros están en [revision_par/](revision_par/).

"Probado" indica una prueba a mano. "Comprobado" indica un cómputo finito.

## Dictamen

No hallé errores ni huecos de prueba. El Lema R par y la regla de $O$ son correctos. Mi codificación z3 propia da `unsat` en a1 y en a2. El Corolario m par vale con las citas que da. Hay siete hallazgos menores. Ninguno cambia un enunciado. Reproduje todas las cifras de la §2 y la §4.

| afirmación | dictamen | base |
|---|---|---|
| Regla de $O$ con $m$ par (§1) | correcta | probada; 2.352 casos contra fuerza bruta; ver M2 |
| Hechos H1 a H5 (§1) | correctos | probados; 1.703 soluciones por punto |
| Lema R par (§1) | correcto | probado; 2.582.493 vectores del conjunto relajado |
| Teorema m par (§2) | correcto | codificación z3 propia: `unsat` en a1 y a2 |
| $P$ libre con tres cotas lineales | legítimo | las cotas valen con $P = pM$ |
| Candidatos de la tabla (§2) | alguno sirve | 1.703 vectores a1 o a2 del modelo, $n \le 9$ |
| Corolario m par (§3) | correcto | sin hipótesis ocultas; ver M6 |
| Cifras de la §2 y la §4 | reproducidas | ver M1 |
| Observación de la §5 | no afirma de más | comprobada en sus rangos; ver M7 |

## 1. La regla de $O$

Probada. Revisé las dos ramas.

- Una caja con $t$ treses tiene resto $m - 3t \equiv t \pmod 2$.
- Así $O$ cuenta las cajas con $t$ impar.
- Con $M$ impar, el mayor $t$ par es $M - 1$. Así $\tau \le K(M - 1) + j$.
- Con $M$ par, el mayor $t$ impar es $M - 1$. Así $\tau \le KM - j$.
- Esas cotas dan $O \ge$ regla. El Lema R par usa $O \le$ regla.
- Esa dirección pide alcanzar cada suma. La da TEOREMA_R, §3. Ver M2.
- $K(M - 1)$ es par porque $M - 1$ es par. No hace falta $K$ par.

Comprobado con `regla_o.py`. Compara tres cálculos de $O(K, m, \tau)$: fuerza bruta, programación dinámica y la regla.

- $K \in \{2, 4, 6, 8, 10\}$, $m$ par hasta 30, $\tau \le KM + 3$: 2.352 casos, sin diferencias.
- Con $K = 10$ el recorrido llega a $m = 26$.
- Con $K \in \{3, 5, 7\}$ y $m \le 24$ hay 852 casos, sin diferencias.
- `cruce_autor.py` compara mi $O$ con `reduccion_r.omin` en 252 casos. Coinciden.

## 2. Hechos H1 a H5

Probados.

- H1: $3t_q \le m$ da $t_q \le M$. La suma da $V_3 \le nM$.
- H2: $2h_r + 2c_r \le n$ con $n$ impar da $h_r + c_r \le p$. La suma da $H + 2C \le pm$.
- H3: $4C + 2H + 2V$ y $nm$ son pares. Además $3V_3 \equiv V_3$.
- H4: un solo punto con $c_q \ge 1$ tendría $c_q = 2C > C$.
- H5, primera cota: sale de H1 punto por punto. Vale con todo $r$.
- H5 con $r = 1$: un punto con $t_q = M$ cumple $h_q + \sigma_q = 1$. La suma da $T \le 2H + \Delta$.
- H5 con $r = 1$: los dos puntos de H4 tienen $t_q < M$. Luego $T \le n - 2$. Ver M3.

Comprobado con `hechos_modelo.py`. Tomé los 1.703 vectores a1 o a2 del modelo con $n \le 9$. z3 dio una solución por punto de cada uno. H1 a H5 valen en las 1.703 soluciones.

## 3. Lema R par

Probado caso por caso.

- $V_3 < M$ con $v = V$: vale $\Delta - z = 2(pm - 2C - H) \ge 0$ por H2.
- $V_3 < M$ con $v < V$: vale $z = V_3 \bmod 2 \le \Delta$ por H3.
- $V_3 \ge M$, $r = 0$: $F = (M, 0, 0)$ tiene acceso $\infty$. $M$ par da $\tau \equiv \Delta$.
- En ese caso la finitud sale de H1 y de $NM$ par.
- $r = 2$, $V \ge 1$: $F = (M, 1, 0)$ tiene acceso $\infty$. Vale lo mismo que con $r = 0$.
- $r = 2$, $V = 0$: toda $F$ tiene $z \ge 2$. Con $\Delta \le 1$ es a1. Con $\Delta \ge 2$ sirve $(M, 0, 2)$.
- $r = 1$, $V \ge 2$: $F = (M - 1, 2, 0)$ tiene acceso $M$. H5 da (E).
- En ese caso la finitud pide $V_3 \le nM - 1$. H5 da $V_3 \le nM - 2$.
- $r = 1$, $V \le 1$: toda $F$ tiene $z \ge 1$. Con $\Delta = 0$ es a2. Con $\Delta \ge 1$ sirve $(M, 0, 1)$.

Comprobado con `recorrido.py`. Recorre el conjunto relajado de la §4. Ese conjunto pide $m$ par, $C \ge 1$, $V_3 \ge 1$, $\Delta \ge 0$, H1 y H2. Contiene al modelo. Mi hipótesis R sale de TEOREMA_R, §1. Calcula $O$ por programación dinámica.

| rango | vectores | la $F$ del lema sirve | fuera de a1 y a2, sin la $F$ | a1 o a2 | R en a1 o a2 |
|---|---|---|---|---|---|
| $5 \le n \le 7$, $m \le 16$ | 346.935 | 345.510 | 117 | 1.308 | 0 |
| $n = 9$, $m \le 20$ | 2.235.558 | 2.232.612 | 276 | 2.670 | 0 |

- Los 393 vectores sin la $F$ del lema no cumplen R con ninguna $F$.
- Ninguno de los 393 está en el modelo. Todos violan H5 (`fallas_h5.py`).
- En los 3.978 vectores a1 o a2, ninguna $F$ cumple R.
- Así R vale en el modelo fuera de a1 y a2, en estos rangos. En a1 y a2 no vale.
- `cruce_autor.py` compara mi hipótesis R con la del autor en 88.522 vectores. Coinciden.

## 4. Teorema m par

**Codificación propia.** Está en `z3_par.py`. Escribí R-es y R-ew desde TEOREMA_R_ES, §1. El acceso usa las formas cerradas de TEOREMA_R y TEOREMA_R_ES. $O(N - 2, m, \tau^*)$ usa la regla de la §1. Los candidatos siguen la tabla de la §2. (P\*) entra con $n = 5$ como $p = 2$.

**Hechos propios.** Los deduje del modelo:

- $p \ge 2$, $M \ge 1$, $C \ge 1$, $H, V \ge 0$, $V_3 \ge 1$, $0 \le T \le n$ y $\Delta \ge 0$;
- la identidad $4C + 2H + 2V + 3V_3 + \Delta = nm$;
- H2 y $V_3 \le n(M - 1) + T$, que implica H1;
- en a1: $M$ par, $V = 0$, $\Delta \le 1$ y $V_3 \ge M$;
- en a2: $M$ impar, $V \le 1$, $\Delta = 0$, $V_3 \ge M$, $T \le 2H + \Delta$ y $T \le n - 2$.

Coinciden con los de la nota.

**Resultado.** z3 da `unsat` en a1 y en a2.

**Controles de la codificación.**

- Los hechos solos son satisfacibles con $P = pM$ y $p \in \{2, 3, 4\}$. Así el `unsat` no es vacío.
- Ejemplos: $(5, 8, 13, 1, 0, 3)$ en a1 y $(5, 4, 2, 2, 1, 2)$ en a2.
- `compara.py hip` compara mis fórmulas con mi programa en Python. El programa calcula $O$ y el acceso de otro modo.
- Usa los rangos de la línea 99. Son 63.788 pares (vector, $F$, $Z^*$), con $x^* \ge 0$ múltiplo de 3.
- `compara.py cand` recorre 4.821 vectores a1 o a2 relajados, con $n \le 9$ y $m \le 20$.
- Compara la lista de candidatos y el valor de cada hipótesis. Son 165.546 candidatos.
- Los dos controles dan cero diferencias.
- Mis pares $(F, Z^*)$ coinciden con `reduccion_es.admitidas` en 18.934 vectores con $\Delta \le 3$.
- Con $p$ fijo de 2 a 12 y $P = pM$ exacto, z3 da `unsat`.

**$P$ libre.** Es legítimo. $P$ aparece solo en $nm$, $pm$, $n(M - 1)$, $(N - 2)M$ y $(N - 2)(M - 1)$. Con $P = pM$ esas expresiones son exactas. Las tres cotas valen con $P = pM$, pues $p \ge 2$ y $M \ge 1$. Así la fórmula con $P$ libre admite todo punto verdadero. Un `unsat` con $P$ libre vale con $P = pM$.

**Ablación.** `z3_par.py ablacion` quita un hecho por vez.

| hecho quitado | a1 | a2 |
|---|---|---|
| $\Delta \ge 0$ | sat, con $\Delta = -1$ | unsat |
| H2 | unsat | unsat |
| $V_3 \le n(M - 1) + T$ | sat: $(5, 8, 1, 1, 0, 11)$ | sat: $(25, 4, 0, 7, 0, 24)$ |
| el anterior, cambiado por H1 | unsat | — |
| $T \le 2H + \Delta$ | — | sat: $(7, 4, 0, 4, 0, 4)$ |
| $T \le n - 2$ | — | sat: $(5, 4, 2, 1, 0, 4)$ |
| $P \ge 2M$ | unsat | unsat |
| $P \ge p$ | unsat | unsat |
| $P - p - 2M + 2 \ge 0$ | unsat | sat, con $P \ne pM$ |
| las tres cotas de $P$ | sat, con $P \ne pM$ | sat, con $P \ne pM$ |

- H2 sobra en el Teorema m par. El Lema R par sí la usa.
- En a1 basta H1 en lugar de H5.
- En a2 no basta H1: el vector $(25, 4, 0, 7, 0, 24)$ cumple H1.
- Cada modelo sat con $P = pM$ viola el hecho quitado. Así ninguno está en el modelo.
- Sin las cotas de $P$, z3 halla puntos falsos. Las cotas hacen falta.

**Candidatos necesarios.** `z3_par.py candidatos` quita una parte por vez. `z3_par.py minimo` prueba subfamilias.

- Cada fila de la tabla hace falta.
- El valor $y_F - 2$ sobra en a1 y en a2.
- De las opciones de $s$, solo $s_0$ de R-es hace falta por sí sola.
- Basta esta subfamilia: $y \in \{y_F, y_F - 1\}$, $s = s_0$ en R-es y $s = s_1$ en R-ew.
- Esa subfamilia tiene 4 candidatos en a1 y 6 en a2. z3 da `unsat` con ella.

## 5. Los candidatos en el modelo

`modelo_a.py` toma cada vector a1 o a2 del conjunto relajado. Consulta `factible`. En los del modelo busca el primer candidato que sirve. También busca toda $(F, Z^*)$ de R-es y de R-ew.

| rango | a1 del modelo | primer candidato R-es / R-ew | a2 del modelo | primer candidato R-es / R-ew |
|---|---|---|---|---|
| $5 \le n \le 7$, $m \le 16$ | 203 | 192 / 11 | 250 | 234 / 16 |
| $n = 9$, $m \le 20$ | 748 | 717 / 31 | 502 | 488 / 14 |

- Algún candidato sirve en los 1.703 vectores.
- En 72 vectores el primero es R-ew. En esos 72 ninguna $(F, Z^*)$ cumple R-es.
- Así la tabla halla R-es cuando existe, en estos rangos.
- Con $m = 4$ y $n \le 9$ no hay vectores a2 en el modelo.
- Los conteos coinciden con el residuo con $m$ par de TEOREMA_R, §5: 24, 23, 38, 68 y 57.

En el conjunto relajado, algún candidato sirve en todo vector a1. En a2 fallan 30 vectores con $n \le 7$ y 30 con $n = 9$. En los 60 ninguna $(F, Z^*)$ cumple R-es ni R-ew. Los 60 violan H5 y no están en el modelo.

**DS′ y el Lema de orden.** R-ew da una solución de DS′. R-es la da solo con $h^* \le 1$. Con $h^* \ge 2$ la cuadrícula usa el Lema de orden (TEOREMA_R_ES, §2). `orden_necesario.py` mira los candidatos que sirven.

- En 42 vectores el primer candidato es R-es con $h^* \ge 2$.
- En los 1.703 vectores algún candidato da una solución de DS′.
- z3 con solo esos candidatos da `unsat` en a1.
- En a2 da sat con $(5, 4, 3, 2, 0, 2)$. Ese vector no está en el modelo.
- Así la prueba general usa el Lema de orden en a2. El Corolario de TEOREMA_R_ES lo cubre.

## 6. El Corolario m par

Revisé la cadena de citas. Busqué hipótesis sobre la paridad de $m$.

- Corolario R (TEOREMA_R, §1): pide $n \ge 5$ impar, $C \ge 1$, $V_3 \ge 1$ y la hipótesis R.
- El Teorema R usa el Lema E, P o P+ y el Lema de frente. Ninguno pide $m$ impar.
- Corolario de TEOREMA_R_ES: pide lo mismo, con R-es o R-ew. Usa el Lema de orden si $h^* \ge 2$.
- TEOREMA_R_ES corrige ahora el error O1 y el hueco O2 de su revisión.
- Ahora enuncia el Lema de orden para cuadrículas, no para soluciones de DS′.
- Paso Stanley del Teorema S: pide $C \ge 1$ y $V_3 \ge 1$. De ahí saca $m \ge 4$.
- Con $C \ge 1$ y $V_3 \ge 1$ vale $\operatorname{rk}(Q) = 3$. El Lema 4 da la unidad $(n - 3, 0, 0)$.
- La regla de $O$ se usa con $K = N$ y $K = N - 2$. Los dos son pares y $\ge 2$.

No hallé hipótesis ocultas. Faltan dos citas. Ver M6.

**Cuadrículas.** `cuadriculas_a.py` arma cuadrículas con la construcción del autor. `verificador_propio.py` las controla. Lo escribí desde SEGMENTOS, §1, y CUADRADOS_UNO_TRES, §1. Controla las reglas para todo $w \ge a$ y el multiconjunto.

| qué | rango | cuadrículas | fallas |
|---|---|---|---|
| a1 y a2 del modelo, cada candidato que sirve | $n \le 9$, $m \le 20$ | 22.278 | 0 |
| hipótesis R con la $F$ del lema, sin unidades | $n \in \{5, 7\}$, $m \in \{14, 16\}$ | 257.428 | 0 |
| hipótesis R con la $F$ del lema, sin unidades | $n = 9$, $m$ par de 4 a 12 | 196.430 | 0 |
| control: una celda cambiada o dos permutadas | a1 y a2, $n \le 9$ | 6.820 | coinciden |

- Las 22.278 cuadrículas pasan también el verificador del autor.
- En las 6.820 cuadrículas alteradas, los dos verificadores dan el mismo veredicto.
- Estos rangos amplían los de la §4: $n \le 7$ y $m \le 12$.

## 7. Cifras de la §2 y la §4

| cifra | nota | propia | programa |
|---|---|---|---|
| elecciones del control de hipótesis | 207.276 | 207.276 | `cifras_control.py` |
| vectores del control de candidatos | 3.074 | 3.074 | `cifras_control.py` |
| vectores, $5 \le n \le 7$, $m \le 16$ | 346.935 | 346.935 | `recorrido.py` |
| la $F$ del lema sirve | 345.510 | 345.510 | `recorrido.py` |
| a1: R-es / R-ew | 192 / 11 | 192 / 11, en el modelo | `modelo_a.py` |
| a2: R-es / R-ew | 234 / 16 | 234 / 16, en el modelo | `modelo_a.py` |
| fuera del modelo | 972 | 972 = 117 + 855 | los dos |
| vectores, $n = 9$, $m \le 20$ | 2.235.558 | 2.235.558 | `recorrido.py` |
| la $F$ del lema sirve | 2.232.612 | 2.232.612 | `recorrido.py` |
| a1: R-es / R-ew | 717 / 31 | 717 / 31, en el modelo | `modelo_a.py` |
| a2: R-es / R-ew | 488 / 14 | 488 / 14, en el modelo | `modelo_a.py` |
| fuera del modelo | 1.696 | 1.696 = 276 + 1.420 | los dos |
| cuadrículas por R, $n \le 7$, $m \le 12$ | 88.082 | 88.082 vectores con la $F$ del lema | `recorrido.py` |
| cuadrículas por R-es / R-ew | 147 / 6 | 147 / 6 primeros candidatos, en el modelo | `modelo_a.py` |

- Los cuatro conteos de a1 y a2 cuentan solo vectores del modelo. Ver M1.
- 855 y 1.420 son vectores a1 o a2 fuera del modelo. 117 y 276 son vectores sin la $F$ del lema.
- No rehíce las 88.082 cuadrículas por R de `par.py cuadriculas 7 12`. Armé las de R en rangos mayores.
- Las de a1 y a2 de ese rango están entre mis 22.278.

## 8. La observación de la §5

Comprobado con `impar_fuera.py`. Recorre $m$ impar con $\delta > p$, en los rangos de la nota. Con $m = 3$ y $C \ge 1$ no hay vectores con $\delta > p$. Filtra con cotas probadas: $\Delta \ge 0$, H1, H2, y (N2) y (N3) de FRANJA, §1. Sin R, consulta `factible`. Escribí R′ desde TEOREMA_R_PRIMA, §1.

| $n$ | $m$ impar | sin R, en el modelo | clase 1 | clase 2 | otra | clase 1 con R-es o R-ew | clase 2 con R′ |
|---|---|---|---|---|---|---|---|
| 5 | 5 a 17 | 190 | 102 | 88 | 0 | 102 | 88 |
| 7 | 5 a 15 | 563 | 213 | 350 | 0 | 213 | 350 |
| 9 | 5 a 13 | 866 | 428 | 438 | 0 | 428 | 438 |

- La clase 1 es $V \le 1$ y $\Delta \le 1$. La clase 2 es $V \ge 3$ y $\delta_R \le 2$.
- Las dos afirmaciones de la §5 valen en esos rangos.
- R′ no cubre ningún vector de la clase 1.
- La §5 presenta todo como cómputo y como paso siguiente. No afirma de más.
- Falta citar el programa y el registro. Una frase es ambigua. Ver M7.

## 9. Hallazgos

La gravedad es error, hueco o menor. No hallé errores ni huecos. Los siete hallazgos son menores.

### M1. La §4 describe mal el recorrido en a1 y a2

Gravedad: menor. Afecta la descripción del cómputo, no la prueba.

La línea 114 dice: "En a1 y a2 busca el primer candidato que sirve. Ante una falla, consulta `factible`." `par.py modelo` hace otra cosa. En a1 y a2 consulta `factible` primero. Prueba candidatos solo en vectores del modelo.

- En a1 y a2, el recorrido no cubre más vectores que el modelo.
- La frase "cubre más vectores" vale solo fuera de a1 y a2.
- Los 972 vectores "fuera del modelo" incluyen 855 vectores a1 o a2. Allí no se probó ningún candidato.
- Con $n = 9$, son 1.420 de los 1.696.
- Mi recorrido prueba los candidatos en todo el conjunto relajado.
- Sirven en 825 de los 855 y en 1.390 de los 1.420.
- Los 60 vectores restantes son de a2. Violan H5 y no están en el modelo.

Arreglo: escribir "En a1 y a2 consulta `factible` y prueba los candidatos en el modelo". Otra opción: probar los candidatos antes de consultar `factible`.

### M2. La prueba de la regla de $O$ da la dirección que no se usa

Gravedad: menor. La cita de TEOREMA_R, §3, cubre la dirección que falta.

La línea 38 prueba $j \ge \max(\tau \bmod 2, \tau - K(M - 1))$. Eso da $O \ge$ regla. El Lema R par y el Teorema m par usan $O \le$ regla. Esa dirección pide alcanzar cada suma con ese $j$. TEOREMA_R, §3, lo afirma: "se alcanzan las sumas". La nota cita esa sección, pero no esa frase.

Arreglo: agregar una frase. Por ejemplo: "Con $j$ cajas impares se alcanza toda suma $\tau \equiv j$ hasta la cota (TEOREMA_R, §3)." Además, la hipótesis "$K$ par" sobra.

### M3. H5 mezcla un hecho general con uno de $r = 1$

Gravedad: menor, de redacción.

En la línea 31, la primera cota vale con todo $r$. Las cotas $T \le 2H + \Delta$ y $T \le n - 2$ valen solo con $r = 1$. El texto lo deja implícito en la frase final. La §2 las usa bien: solo en a2.

Arreglo: separar H5 en dos hechos. Escribir "Con $r = 1$" delante de las dos cotas de $T$.

### M4. La descripción del modelo omite restricciones y repite una letra

Gravedad: menor.

- La línea 21 lista parte de `factible`.
- Faltan $h_q \le H$, $h_q + c_q \le n - 1$ y $v_r + c_r + 2t_r \le m - 1$.
- Faltan también los filtros globales de `factible`.
- Los hechos usan solo las restricciones listadas. Así nada falla.
- La línea 21 cita FRANJA, §1. Esa sección omite $c_q \le C$, y H4 la usa.
- La letra $r$ nombra el resto $m - 3M$ (línea 7). También nombra los puntos de peso $a$ (línea 21).

Arreglo: escribir "Usamos estas restricciones de `factible`, entre otras". Usar otra letra para los puntos de peso $a$.

### M5. La prueba del Teorema m par remite al programa

Gravedad: menor.

- La línea 95 dice: "Las hipótesis R-es y R-ew entran como en `reduccion_es.admitidas`."
- La definición está en TEOREMA_R_ES, §1. La prueba debe citar el texto.
- La línea 100 dice: "Coinciden en los 3.074 vectores." `compara` compara solo las listas de candidatos.
- El valor de las hipótesis se compara solo en vectores con $n \le 7$ y $m \le 10$.
- La línea 13 llama "fórmula de Presburger" al teorema. Lo es la negación con $P$ libre.
- La lista de hechos incluye H2. z3 da `unsat` sin ella.

Arreglo: citar TEOREMA_R_ES, §1. Decir qué compara el control de candidatos. Escribir "la prueba reduce el teorema a una fórmula de Presburger".

### M6. Faltan dos citas en el Corolario m par

Gravedad: menor.

- La línea 108 dice: "El vector de una configuración está en el modelo por punto."
- No cita la fuente: SEGMENTOS, §4, y CUADRADOS_UNO_TRES, §5.
- Algunos candidatos de R-es tienen $h^* \ge 2$. Su cuadrícula usa el Lema de orden (TEOREMA_R_ES, §2).
- La prueba no lo nombra. En a2 la prueba general lo necesita (§5 de esta revisión).

Arreglo: agregar las dos citas.

### M7. La §5 no da su fuente y tiene una frase ambigua

Gravedad: menor.

- Las líneas 129 a 134 no citan programa ni registro. Mi cómputo reproduce las dos clases.
- La línea 129 dice "FRANJA.md cubre la franja". No dice cómo.
- FRANJA da DS′, DS″ o la cuadrícula de su §4.
- Con $k \ge 1$ bandas, Stanley pide unidades de TEOREMA_R_SAT_BANDAS.
- Con $n \ge 19$ esas unidades siguen abiertas (FRANJA, §8).

Arreglo: citar el programa y el registro. Escribir "FRANJA da DS′, DS″ o la cuadrícula de su §4".

### Observaciones

- **O1.** H2 sobra en el Teorema m par. En a1 basta H1 en lugar de H5. En a2 no basta.
- **O2.** Bastan 4 candidatos en a1 y 6 en a2 (§4 de esta revisión).
- **O3.** La línea 49 dice "(E) pide $\Delta \ge \tau \bmod 2$". Esa cota basta. (E) pide $\Delta \ge \max(0, \tau \bmod 2 - 2H)$.
- **O4.** Todo vector a1 o a2 medido del modelo tiene solución de DS′. La prueba general la da solo en a1.

## 10. Lo que no revisé

- Las pruebas de los Teoremas R, R-es, R-ew, P, P+ y S. Tampoco las de los Lemas 3, 4, E y de frente.
- De esos enunciados busqué solo hipótesis sobre $m$.
- La versión corregida de TEOREMA_R_ES. Su revisión controló el Lema de orden para cuadrículas (su O2).
- La construcción de las cuadrículas. Usé el código del autor. Verifiqué cada cuadrícula con mi verificador.
- Que el modelo por punto contenga toda configuración realizable. Lo afirman SEGMENTOS y CUADRADOS_UNO_TRES.
- La cita de la Proposición R′1 en la §5 (TEOREMA_R_PRIMA, §5).
- El `unsat` de z3 no trae certificado. Mi codificación y la del autor coinciden.

## 11. Reproducción

Desde `revision_par/`. Cada comando escribe en la salida estándar. Entre corchetes va el registro.

```
python3 regla_o.py                         # [regla_o.log]
python3 recorrido.py 5 7 16                # [recorrido_n5_n7_m16.log]
python3 recorrido.py 9 9 20                # [recorrido_n9_m20.log]
python3 modelo_a.py 5 7 16                 # [modelo_a_n5_n7_m16.log]
python3 modelo_a.py 9 9 20                 # [modelo_a_n9_m20.log]
python3 hechos_modelo.py modelo_a_n5_n7_m16.log modelo_a_n9_m20.log     # [hechos_modelo.log]
python3 fallas_h5.py 9 20                  # [fallas_h5.log]
python3 z3_par.py teorema                  # [z3_teorema.log]
python3 z3_par.py ablacion                 # [z3_ablacion.log]
python3 z3_par.py candidatos               # [z3_candidatos.log]
python3 z3_par.py vacuidad                 # [z3_vacuidad_minimo.log]
python3 z3_par.py minimo                   # [z3_vacuidad_minimo.log]
python3 z3_par.py solo_ds                  # [z3_solo_ds_p_fijo.log]
python3 z3_par.py p_fijo 12                # [z3_solo_ds_p_fijo.log]
python3 compara.py hip                     # [compara_hip.log]
python3 compara.py cand 9 20               # [compara_cand.log]
python3 cruce_autor.py 7 12 3              # [cruce_autor.log]
python3 cifras_control.py                  # [cifras_control.log]
python3 orden_necesario.py modelo_a_n5_n7_m16.log modelo_a_n9_m20.log   # [orden_necesario.log]
python3 cuadriculas_a.py a modelo_a_n5_n7_m16.log modelo_a_n9_m20.log       # [cuadriculas_a.log]
python3 cuadriculas_a.py mutar modelo_a_n5_n7_m16.log modelo_a_n9_m20.log   # [cuadriculas_a.log]
python3 cuadriculas_a.py R 5 14            # y los otros ocho pares (n, m) de la §6 [cuadriculas_R.log]
python3 impar_fuera.py 5 17                # [impar_fuera_n5.log]
python3 impar_fuera.py 7 15                # [impar_fuera_n7.log]
python3 impar_fuera.py 9 13                # [impar_fuera_n9.log]
```

z3 puede dar otros testigos sat en otra corrida. Los veredictos sat y `unsat` no cambian. La biblioteca común es `lib_par.py`. El verificador de cuadrículas es `verificador_propio.py`.
