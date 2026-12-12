# Revisión independiente del Teorema R-sat y la Proposición R-sat0

9 de diciembre de 2026. Claude Opus 5.5, a pedido de Alan Daitch. Ningún humano revisó este texto.

Revisé [TEOREMA_R_SAT.md](TEOREMA_R_SAT.md) completo. Leí este contexto:

- [SEGMENTOS.md](SEGMENTOS.md), §1 a §3: reglas, DS′ y Teorema S;
- `segmentos/ds_prima.py`: el modelo z3 de DS′ y su regla de enfrentamiento;
- [CUADRADOS_UNO_TRES.md](CUADRADOS_UNO_TRES.md), §1: el marco de las reglas;
- [TEOREMA_R_ES.md](TEOREMA_R_ES.md), §1, §5 y §6, y [TEOREMA_R.md](TEOREMA_R.md), §6: el residuo.

No leí `segmentos/saturados.py`, `segmentos/ds_dp.py` ni `segmentos/saturados_*.log`. Escribí desde el texto los bloques, el orden y el armado. Escribí también un verificador propio y un solver exacto propio de DS′. Usé como cajas negras:

- `ds_prima.resolver2` (z3) y `ds_alineada.verificar`;
- `barrido.factible` (modelo por punto);
- las hipótesis de `reduccion_r.py`, `r_prima.py` y `reduccion_es.py`.

Mis programas y registros están en [revision_r_sat/](revision_r_sat/). La nota tiene marcadores COBERTURA, TABLAS y FALTA. No los reviso.

## 1. Veredicto

**El Teorema R-sat vale. La Proposición R-sat0 vale en sus dos direcciones. El Corolario vale.**

- No hallé errores matemáticos ni contraejemplos.
- La prueba del teorema está completa. Tiene detalles de redacción (O1, O2, O5).
- No hay observaciones graves.
- La observación de más peso es O7. Toca la cobertura, no los enunciados.

Cifras clave:

- Armé 11.593 cuadrículas en los rangos de la tarea 2. Vienen de 1.601 vectores con R-sat. Ninguna falló.
- R-sat0 coincide con z3 en los 264 vectores de la tarea 3.
- El residuo saturado tiene 104 vectores con $n \in \{5, 7, 9\}$ y $m \le 13$. R-sat cubre 84.
- z3 no halla solución de DS′ en ninguno de los otros 20.
- Luego, en ese residuo, R-sat cubre todo vector con solución de DS′.
- El residuo tiene además cuatro vectores con $C = p\mu + 2$ (O7).

## 2. Revisión paso a paso

### 2.1. La familia saturada (§1)

- Con la cadena, los $s_k$ suman $p\mu - \delta$. Cada $s_k$ vale a lo sumo $\mu$. Correcto.
- Un par lleno tiene $h \le 1$. Sus zonas miden $1 - h$ y $1 - h + t + 2g$. Correcto.
- En un par lleno solo caben ceros o el colgante. Correcto.
- $X$ es el exceso de la columna libre sin colgantes, con altura $m - 2$. Correcto.

### 2.2. La tabla de bloques (§2)

- Escribí a mano las dos columnas y las variables de DS′ de cada bloque.
- Comparé con la tabla para $\mu$ de 2 a 7. Coinciden las cuatro columnas de conteo y de filas.
- Cada bloque es una forma de DS′: $t \le h$, $g + t \le 1$, $g \le s$ y altura exacta.
- En $D_T$, $D_6$ y $D_5$, la $2a$ de $L$ enfrenta una celda no nula.
- Los demás bloques no tienen $2a$ en $L$.

### 2.3. La hipótesis (§3)

- Controlé esta identidad: $3c_F + 2v_F = 3V_3 + 2V + 2 - (G + 6k_T + 6k_6 + 5k_5 + 4k_4 + 2k_2)$.
- Luego (S4) equivale a la cota con $X$. El aporte de cada bloque es correcto.

### 2.4. El orden (§4)

- Las tres reglas de sucesión de la nota son correctas.
- Las controlé en 56.015 permutaciones de secuencias de R-sat.
- Les agregué el sucesor de $D_6$ de O6. Lo usan 1.185 permutaciones.
- Esa regla predijo el veredicto del verificador en todas las permutaciones.
- Caso A. Con $G \ge k_6 + 1$, cada $D_6$ tiene un $G_0$ detrás. Correcto.
- Caso A. Sobra a lo sumo un $G_0$, y solo con $\varphi = 1$. Correcto.
- En el caso A, (S6) vale sola: (S1) y $G \ge k_6 + 1$ dan $k_6 \le p - \delta - 1$.
- Caso B. Quedan $k_6 - G + 1$ bloques $D_6$ sin $G_0$ detrás. Con $G = 0$ quedan $k_6$.
- Caso B. (S6) da los pares llenos que esos $D_6$ piden. Correcto.
- El título del caso B dice $1 \le G$. El texto trata también $G = 0$ (O1).
- La palabra *aceptores* incluye $D_T$ en su definición. La lista del caso A lo excluye (O2).

### 2.5. La cadena

- Todo bloque cumple $h = t$ y $s \ge 1$. El último par termina en $S$.
- El orden pone un par lleno detrás de cada $D_6$. Luego un $D_6$ nunca queda último.
- Un último par con colgante es un $G_0$, con $s = \mu \ge 2$. Cumple la regla de DS′.
- Las $2a$ de los bloques están en las filas 0 a 2. La cadena cambia las filas $m - 2$ y $m - 1$.
- La frase de la nota invierte la causa (O5).

### 2.6. El conteo

- Los cuadrados suman $(p - \delta)\mu + \delta(\mu - 1) + 1 = C$.
- Las rectas $(2,1)$ son los bloques $H$.
- Las ternas y las verticales cumplen el conteo de DS′. Allí $\sum g = G + k_6$, $es = 1$ y $g_\ell = 0$.
- El control formal de DS′ lo confirmó en cada cuadrícula.

### 2.7. La Proposición R-sat0 (§5)

Dirección directa:

- Sin la cadena caben a lo sumo $p\mu$ cuadrados. Luego $es = 1$ y todo par es lleno.
- Un colgante pide $E_R \ge 3$. Luego su par tiene $h = 0$.
- La columna libre lleva $V + G + 1 + g_\ell \ge 1$ verticales. Luego $g_\ell = 0$.
- (S4) da $G \ge X$. Las ternas dan $G \le V_3$. Los pares dan $G + H \le p$.
- A la derecha de un colgante va una $L$ con fila 0 no nula.
- Esa $L$ es de un par con $h = 1$ o es la columna libre. Luego $G \le H + 1$.
- El par lleno $S^\mu H$, con $t = 0$, también tiene $h = 1$. La prueba lo cubre.

Dirección recíproca:

- Con $G = \max(0, X)$ valen (S1) a (S6) con $\delta = 0$. Correcto.

Las dos direcciones están completas. La condición $H \le p$ sobra (O3).

### 2.8. Otras afirmaciones

- §6. Toda solución de la familia saturada cumple $s_k \ge \mu - 2$. La razón escrita es imprecisa (O4).
- §6. Mi solver exacto dio lo mismo con esa cota y sin ella, en 2.100 vectores.
- §6. En los 39 vectores de TEOREMA_R_ES, DS′ resuelve 35. Mi solver y z3 coinciden.
- §6. R-sat cubre esos 35 vectores.
- §9. Los tres ejemplos son correctos.
- §9. $(7, 5, 0, 5, 0, 1)$ cumple R-sat sin $D_6$. Sus tuplas usan $D_2$, $D_4$ o $D_5$.
- §9. $(7, 9, 0, 11, 0, 6)$ solo admite la tupla de $G_0\,D_T\,D_T$.
- §9. $(7, 11, 0, 15, 0, 5)$ solo admite la tupla de $G_0\,D_6\,G_0$.

## 3. Cómputo

### 3.1. Programas

| programa | uso |
|---|---|
| `nucleo.py` | bloques, hipótesis, orden, armado, control de DS′ y verificador propio |
| `ds_exacto.py` | solver exacto propio de DS′, por programación dinámica sobre los pares |
| `tarea2_construccion.py` | tarea 2: armado y verificación |
| `tarea3_rsat0.py` | tarea 3: R-sat0 contra z3 |
| `tarea4_residuo.py` | tarea 4: residuo saturado |
| `tarea5_alcance.py` | R-sat, orden exacto y DS′ en todo vector saturado |
| `prueba_verificador.py` | permutaciones de secuencias y control del verificador |
| `control_orden.py` | costo del orden de la §4 |
| `control_smin.py` | cota $s \ge \mu - 2$ de la §6 |
| `control_forma_rsat0.py` | forma equivalente de R-sat0 (O9) |
| `tipos_fuera.py` | soluciones de DS′ fuera de los nueve bloques (O8) |

El verificador propio mira estas reglas, para todo $w \ge a$:

- el multiconjunto de rebajas;
- $d \le b$ en cada celda;
- las dos monotonías y la regla de enfrentamiento;
- la pureza con sucesor universal;
- la unidad de $G_Q^0$, solo para una $w$ en $(n - 3, m - 1)$ con $w$ a su derecha;
- la fila $m - 1$ con rebaja $\le w$;
- la última columna con rebaja $\le a$, salvo $2a$ en las filas $3b$.

Cada cuadrícula pasa cuatro controles:

- las restricciones de DS′ sobre sus variables;
- la igualdad con la cuadrícula de DS′ armada desde esas variables;
- el verificador propio;
- `ds_alineada.verificar`.

### 3.2. Tarea 2: la construcción

Recorrí los vectores saturados con $\Delta \ge 0$ y $V_3 \ge 1$. Armé **toda** tupla que cumple (S1) a (S6).

| $n$ | $m$ | vectores saturados | con R-sat | cuadrículas | fallas |
|---|---|---|---|---|---|
| 5 | 5 | 55 | 16 | 44 | 0 |
| 5 | 7 | 88 | 30 | 99 | 0 |
| 5 | 9 | 133 | 47 | 177 | 0 |
| 5 | 11 | 192 | 67 | 288 | 0 |
| 5 | 13 | 267 | 93 | 417 | 0 |
| 7 | 5 | 88 | 29 | 131 | 0 |
| 7 | 7 | 133 | 52 | 282 | 0 |
| 7 | 9 | 192 | 81 | 498 | 0 |
| 7 | 11 | 267 | 115 | 797 | 0 |
| 7 | 13 | 360 | 156 | 1.142 | 0 |
| 9 | 5 | 133 | 42 | 235 | 0 |
| 9 | 7 | 192 | 74 | 517 | 0 |
| 9 | 9 | 267 | 115 | 921 | 0 |
| 9 | 11 | 360 | 164 | 1.475 | 0 |
| 9 | 13 | 473 | 220 | 2.123 | 0 |
| 11 | 5 | 192 | 55 | 336 | 0 |
| 11 | 7 | 267 | 96 | 751 | 0 |
| 11 | 9 | 360 | 149 | 1.360 | 0 |
| total | | 4.019 | 1.601 | 11.593 | 0 |

- De los 1.601 vectores, 224 tienen $\delta = 0$. Otros 559 tienen $\delta = 1$ y 818 tienen $\delta = 2$.
- El caso A armó 9.437 cuadrículas. El caso B armó 2.156.
- Toda cuadrícula usa la unidad de $G_Q^0$.
- Control extra: $n \le 15$, $m \le 17$ y $V_3 \ge 0$. Son 28.644 vectores y 11.948 con R-sat.
- El control extra armó 101.307 cuadrículas, sin fallas.

### 3.3. Tarea 3: R-sat0 contra z3

Recorrí todo vector con $C = p\mu + 1$, $\Delta \ge 0$ y $V_3 \ge 1$. El tope de z3 fue 300 s.

| $n$ | $m$ | vectores | criterio sí, z3 halla | criterio no, z3 no halla | discrepancias |
|---|---|---|---|---|---|
| 5 | 5 | 3 | 0 | 3 | 0 |
| 5 | 7 | 7 | 3 | 4 | 0 |
| 5 | 9 | 14 | 8 | 6 | 0 |
| 5 | 11 | 24 | 14 | 10 | 0 |
| 7 | 5 | 7 | 0 | 7 | 0 |
| 7 | 7 | 14 | 4 | 10 | 0 |
| 7 | 9 | 24 | 11 | 13 | 0 |
| 7 | 11 | 38 | 20 | 18 | 0 |
| 9 | 5 | 14 | 0 | 14 | 0 |
| 9 | 7 | 24 | 5 | 19 | 0 |
| 9 | 9 | 38 | 14 | 24 | 0 |
| 9 | 11 | 57 | 26 | 31 | 0 |
| total | | 264 | 105 | 159 | 0 |

- z3 nunca llegó al tope.
- Las 105 soluciones de z3 usan $es = 1$. Todas pasan el verificador propio.
- Mi solver exacto coincide con z3 en los 264 vectores.
- Control extra con mi solver: $n \le 15$ y $m \le 17$. Son 3.689 vectores con $\delta = 0$, sin discrepancias.

### 3.4. Tarea 4: el residuo saturado

El residuo reúne los vectores del modelo por punto sin R, R′, R-es ni R-ew. Recorrí $C \ge p\mu - 1$. Saturado es $\delta \in \{0, 1, 2\}$. Exceso es $C \ge p\mu + 2$.

| $n$ | $m$ | residuo saturado | con R-sat | sin R-sat | z3 en los sin R-sat | exceso |
|---|---|---|---|---|---|---|
| 5 | 5 | 0 | 0 | 0 | — | 0 |
| 5 | 7 | 1 | 1 | 0 | — | 0 |
| 5 | 9 | 4 | 4 | 0 | — | 0 |
| 5 | 11 | 2 | 1 | 1 | no halla en 1 | 0 |
| 5 | 13 | 0 | 0 | 0 | — | 0 |
| 7 | 5 | 0 | 0 | 0 | — | 0 |
| 7 | 7 | 1 | 1 | 0 | — | 0 |
| 7 | 9 | 7 | 7 | 0 | — | 0 |
| 7 | 11 | 14 | 11 | 3 | no halla en 3 | 0 |
| 7 | 13 | 17 | 13 | 4 | no halla en 4 | 0 |
| 9 | 5 | 0 | 0 | 0 | — | 0 |
| 9 | 7 | 1 | 1 | 0 | — | 0 |
| 9 | 9 | 8 | 8 | 0 | — | 0 |
| 9 | 11 | 20 | 17 | 3 | no halla en 3 | 1 |
| 9 | 13 | 29 | 20 | 9 | no halla en 9 | 3 |
| total | | 104 | 84 | 20 | no halla en 20 | 4 |

- z3 nunca llegó al tope de 300 s. Mi solver exacto coincide en los 20.
- Armé y verifiqué las 172 tuplas de R-sat de los 84 vectores cubiertos.
- En los rangos de TEOREMA_R_ES quedan 39 vectores. R-sat cubre 35. Los otros cuatro son los de TEOREMA_R, §6.
- El orden exacto de los nueve bloques no cubre ninguno de los 20.

Los 20 vectores sin R-sat, con $\delta$ y $\Delta$:

| vector | $\delta$ | $\Delta$ | vector | $\delta$ | $\Delta$ |
|---|---|---|---|---|---|
| $(5, 11, 0, 10, 0, 5)$ | 1 | 0 | $(9, 11, 1, 19, 0, 7)$ | 2 | 0 |
| $(7, 11, 0, 14, 0, 7)$ | 2 | 0 | $(9, 11, 2, 20, 0, 5)$ | 1 | 0 |
| $(7, 11, 1, 15, 0, 5)$ | 1 | 0 | $(9, 11, 0, 21, 0, 3)$ | 0 | 6 |
| $(7, 11, 0, 16, 0, 3)$ | 0 | 4 | $(9, 13, 0, 23, 0, 8)$ | 2 | 1 |
| $(7, 13, 0, 17, 1, 7)$ | 2 | 0 | $(9, 13, 1, 23, 1, 7)$ | 2 | 0 |
| $(7, 13, 0, 18, 0, 6)$ | 1 | 1 | $(9, 13, 0, 24, 0, 6)$ | 1 | 3 |
| $(7, 13, 0, 19, 0, 4)$ | 0 | 3 | $(9, 13, 1, 24, 0, 6)$ | 1 | 1 |
| $(7, 13, 0, 19, 1, 3)$ | 0 | 4 | $(9, 13, 2, 24, 1, 5)$ | 1 | 0 |
| | | | $(9, 13, 0, 25, 0, 4)$ | 0 | 5 |
| | | | $(9, 13, 0, 25, 1, 3)$ | 0 | 6 |
| | | | $(9, 13, 1, 25, 0, 4)$ | 0 | 3 |
| | | | $(9, 13, 2, 25, 0, 4)$ | 0 | 1 |

Los cuatro vectores de exceso son $(9, 11, 0, 22, 0, 1)$, $(9, 13, 0, 26, 0, 1)$, $(9, 13, 0, 26, 0, 2)$ y $(9, 13, 0, 26, 1, 1)$. z3 no halla solución en ninguno.

Control extra con $n = 11$ y $m \le 9$: el residuo saturado tiene 11 vectores. R-sat cubre los 11. No hay exceso. Armé y verifiqué sus 31 tuplas.

### 3.5. Controles extra

- **Verificador.** Permuté las secuencias de R-sat con $n \le 9$ y $m \le 11$. Son 56.015 permutaciones.
- El verificador aceptó 39.309 y rechazó 16.706. `ds_alineada.verificar` dio lo mismo.
- Sin la unidad de $G_Q^0$, el verificador rechazó las 39.309 válidas.
- **Solver exacto.** Coincide con z3 en los 4.019 vectores saturados de la tarea 2.
- **Orden.** Comparé R-sat con todo orden de los mismos nueve bloques (O6).
- **Alcance.** Comparé R-sat con DS′ en todo vector saturado (O8).

## 4. Observaciones

**O1 (menor, redacción).** El caso B lleva el título $1 \le G \le k_6$. El texto trata ahí $G = 0$. Con $k_6 \ge 1$ y $G = 0$ no vale el caso A. Cambio: titular "Caso B: $k_6 \ge 1$ y $G \le k_6$".

**O2 (menor, redacción).** La definición de *aceptores* incluye $D_T$ y la columna libre. La lista del caso A no los incluye. (S5) tampoco cuenta $D_T$. La prueba vale: los $D_T$ van al final. El $G_0$ sobrante va delante de ellos. Cambio: definir los aceptores sin $D_T$. Agregar que el $G_0$ sobrante puede preceder al primer $D_T$.

**O3 (menor, enunciados).** El Corolario y R-sat0 no repiten el marco.

- Falta "$n = 2p + 1 \ge 5$ y $m = 2\mu + 1 \ge 5$". La hipótesis R-sat solo vale ahí.
- En R-sat0, $H \le p$ sobra. La cota $\max(0, X) \le p - H$ ya lo da.
- La frase final de la §5 pide $V_3 \ge 1$. Con $V_3 = 0$ el criterio da $2V \le m - 5$.
- La nota usa $V$ para la cantidad de rectas $(1,2)$ y para el contenido $(a, 0)$. Cambio: renombrar el contenido.

**O4 (menor, redacción).** La §6 dice "$\delta \le 1$ sin la cadena". Es impreciso. Sin la cadena, los déficits suman $\delta - 1 \le 1$. Con la cadena suman $\delta \le 2$. En los dos casos vale $s_k \ge \mu - 2$. La conclusión es correcta: `control_smin.py` no halló diferencias.

**O5 (menor, redacción).** La §4, "La cadena", deduce que un $D_6$ nunca queda último. Lo deduce de "si tiene colgante, es un $G_0$". La causa es la inversa. El orden pone un par lleno detrás de cada $D_6$. Por eso un último par con colgante es un $G_0$. Con $\mu = 2$, un $D_6$ último rompe la regla $s \ge 2$ de la cadena. Con $\mu \ge 3$ puede quedar último (O6). Cambio: invertir la frase.

**O6 (menor, alcance).** La segunda parte de (S5) y (S6) son suficientes, no necesarias.

- Busqué todo orden de los mismos bloques con $n \le 15$ y $m \le 17$. Son 20.433 vectores.
- Hay 1.192 tuplas con un orden válido que fallan esas condiciones. Fallan 546 por (S5) y 646 por (S6).
- Ejemplo: $D_T\,D_2$ con $\varphi = 0$, en $(5, 5, 0, 3, 0, 2)$.
- Ejemplo: $G_0\,D_6$ con el $D_6$ último, en $(5, 7, 0, 6, 0, 3)$.
- En ese ejemplo la columna libre tiene $c_F = 0$ y $v_F = 2$. Su fila 2 no es nula.
- Ningún vector gana cobertura. Cada uno tiene otra tupla de R-sat.

Cambio: decir que las condiciones no cuestan cobertura en esos rangos. Agregar un sucesor de $D_6$: la columna libre con $c_F = 0$ y $v_F \ge 2$. Pide $\mu \ge 3$.

**O7 (moderada, alcance).** Fuera de los rangos de TEOREMA_R_ES, el residuo no es solo saturado.

- Con $n = 9$ aparecen cuatro vectores con $C = p\mu + 2$. Están en la §3.4.
- Quedan fuera de la familia: tienen $\delta = -1$.
- DS′ no los resuelve: admite a lo sumo $p\mu + 1$ cuadrados. z3 lo confirma.
- La Proposición E (SEGMENTOS, §6) da ese tope para $w > 3a$, con sus hipótesis.
- $(9, 11, 0, 22, 0, 1)$ es el exceso realizable de SEGMENTOS, §7.
- La §10 recorre `residuo 9 5 13`. Si el programa mira solo $\delta \in \{0, 1, 2\}$, los pierde.

Cambio: listarlos aparte en la §7. Nombrarlos en "Lo que falta". Limitar a los rangos viejos la frase "todos de la familia saturada".

**O8 (menor, alcance).** R-sat queda lejos de DS′ fuera del residuo.

- En los rangos de la tarea 2, DS′ resuelve 2.849 de los 4.019 vectores saturados. R-sat cubre 1.601.
- Los otros 1.248 tienen $H \ge 1$ y $\delta \ge 1$.
- Con $\delta = 1$, su solución usa un par con $s = \mu - 1$ y $h \ge 1$.
- Con $\delta = 2$, su solución usa un par con $s = \mu - 2$.
- Con $H = 0$, R-sat y DS′ coinciden. Lo medí con $n \le 15$ y $m \le 17$.
- En el residuo, R-sat y DS′ coinciden (§3.4).
- El punto "Bloques" de los Resultados parece hablar de toda solución de DS′.

Cambio: decir que la lista describe la construcción. Anotar la coincidencia con $H = 0$ como dato medido.

**O9 (sugerencia).** Con $C = p\mu + 1$ vale $\Delta = 2p - 2H - X$. Luego el criterio de R-sat0 equivale a cuatro cotas:

$$H \le p, \qquad V + V_3 \le \mu - 2, \qquad 3V_3 + 2V \le m - 3 + H, \qquad \Delta \ge p - H.$$

Lo controlé en 1.947.726 casos. Esta forma muestra el papel de la holgura.

## 5. Qué cambiaría

1. Titular el caso B con $k_6 \ge 1$ y $G \le k_6$ (O1).
2. Definir los aceptores sin $D_T$ (O2).
3. Repetir el marco en el Corolario y en R-sat0. Quitar $H \le p$ o marcarla redundante (O3).
4. Agregar $V_3 \ge 1$ a la frase final de la §5 (O3).
5. Renombrar el contenido $V = (a, 0)$ (O3).
6. Corregir la razón de la cota $s_k \ge \mu - 2$ en la §6 (O4).
7. Invertir la frase sobre el último par en la §4 (O5).
8. Anotar que el orden no cuesta cobertura en los rangos medidos (O6).
9. Listar aparte los vectores con $C = p\mu + 2$ del residuo (O7).
10. Aclarar que la lista de bloques describe la construcción (O8).
11. Dar la forma con la holgura de R-sat0 (O9).

Ninguno de estos cambios toca la validez del teorema ni de la proposición.

## 6. Archivos

Escribí este informe y estos archivos en [revision_r_sat/](revision_r_sat/):

- programas: los once de la §3.1;
- registros de la tarea 2: `tarea2_construccion.log` y `tarea2_construccion_extra.log`;
- registro de la tarea 3: `tarea3_rsat0.log`;
- registros de la tarea 4: `tarea4_residuo_n5.log`, `tarea4_residuo_n7.log`, `tarea4_residuo_n9.log` y `tarea4_residuo_n11.log`;
- registros de alcance: `tarea5_alcance_z3_a.log`, `tarea5_alcance_z3_b.log` y `tarea5_alcance_dp.log`;
- registros de control: `prueba_verificador.log`, `control_orden.log`, `control_smin.log`, `control_forma_rsat0.log`, `tipos_fuera.log` y `tipos_fuera_extra.log`.

Quité de los registros las líneas de la cola.

## 7. Reproducción

```bash
cd revision_r_sat
python3 tarea2_construccion.py                          # tarea 2
python3 tarea2_construccion.py 5,7,9,11,13,15 5 17 0    # control extra, con V3 >= 0
python3 tarea3_rsat0.py 5,7,9 5 11 300                  # tarea 3
python3 tarea4_residuo.py 5 5 13 300                    # tarea 4; igual con 7 y 9
python3 tarea4_residuo.py 11 5 9 300                    # control extra
python3 tarea5_alcance.py 5,7,9 5 13 1                  # alcance, con z3
python3 tarea5_alcance.py 11 5 9 1
python3 tarea5_alcance.py 5,7,9,11,13,15 5 17 0         # alcance, sin z3
python3 prueba_verificador.py
python3 control_orden.py 5,7,9,11,13,15 5 17
python3 control_smin.py 5,7,9 5 11
python3 control_forma_rsat0.py
python3 tipos_fuera.py
python3 tipos_fuera.py 5,7,9,11,13,15 5 17
```

Los programas de z3 pasaron por la cola de la Mac.

## 8. Segunda ronda: δ libre

9 de diciembre de 2026. Ningún humano revisó esta sección.

La nota ahora enuncia el Teorema R-sat y el Corolario con $\delta \ge 0$. El coordinador pidió cuatro tareas. Releí la §3 y la §4 de la versión actual. Usé solo mi código de [revision_r_sat/](revision_r_sat/). No leí `segmentos/saturados.py`, `segmentos/ds_dp.py`, `segmentos/residuo_total.py` ni sus registros.

Escribo las tuplas como $(G, k_T, k_6, k_5, k_4, k_2, k_0)$ y las secuencias de izquierda a derecha.

### 8.1. Veredicto

**El Teorema R-sat vale con todo $\delta \ge 0$. El Corolario vale.**

- La §3 y la §4 no usan $\delta \le 2$. Tampoco usan "a lo sumo dos pares con déficit".
- Armé 98.530 cuadrículas con $0 \le \delta \le p$. Ninguna falló.
- Los seis vectores del coordinador cumplen R-sat. Sus 11 tuplas pasan los controles.
- Los otros cuatro no tienen solución de DS′. Lo confirman mi solver exacto y z3.
- No hay observaciones graves.
- Tres textos fuera de la prueba todavía dicen $\delta \le 2$ (O10, O11).

### 8.2. Tarea 1: la §3 y la §4 con δ libre

Releí cada paso con $\delta$ libre. Ningún paso usa $\delta \le 2$.

- Ninguna de (S1) a (S6) pide $\delta \le 2$. (S1) da $\delta \le p - G - H \le p$.
- Luego $C \ge p(\mu - 1) + 1 \ge 3$. El Corolario pide $C \ge 1$: vale.
- El caso A usa (S5) y $G \ge k_6 + 1$. No usa $\delta$.
- El caso B usa (S6). La cuenta $k_6 - G + 1 \le p - \delta - G$ vale con todo $\delta$.
- Las transiciones dependen solo de la tabla de bloques.
- Los pares suman $\delta + (p - \delta - G - H) + G + H = p$. (S1) da $Z \ge 0$.
- La cadena pide $s \ge 1$ en el último par. Todo bloque tiene $s \ge \mu - 1 \ge 1$.
- La columna libre usa (S2), (S3) y (S4).
- Los cuadrados suman $(p - \delta)\mu + \delta(\mu - 1) + 1 = C$ con todo $\delta$.
- Con $\delta = p$ no hay pares llenos. (S6) da $k_6 = 0$.
- Ahí la secuencia es $D_0^{k_0}\,D_5^{k_5}\,D_4^{k_4}\,D_2^{k_2}\,D_T^{k_T}\,F$. Cumple las transiciones.

Fuera de la §3 y la §4, tres textos usan $\delta \le 2$:

- los Resultados: "$\delta \in \{0, 1, 2\}$" y "casi todo par tiene $\mu$ cuadrados" (O10);
- la §1: "a lo sumo dos pares con menos de $\mu$ cuadrados" (O10);
- la §6: la cota `smin` $= \mu - 2$ del solver exacto (O11).

La prueba de la §4 no cita la §1. La §5 usa la §1 solo con $\delta = 0$.

### 8.3. Tarea 2: la construcción con δ libre

Rangos: $n \in \{5, 7, 9\}$ con $m \le 15$, y $n \in \{11, 13\}$ con $m \le 11$. Todo $m$ es impar y $m \ge 5$. Recorrí todo vector con $0 \le \delta \le p$, $\Delta \ge 0$ y $V_3 \ge 1$. Armé **toda** tupla que cumple (S1) a (S6). Cada cuadrícula pasó los cuatro controles de la §3.1. Esos controles incluyen el verificador propio y `ds_alineada.verificar`.

| $\delta$ | vectores | con R-sat | cuadrículas | caso A | caso B | fallas |
|---|---|---|---|---|---|---|
| 0 | 1.176 | 462 | 821 | 821 | 0 | 0 |
| 1 | 2.340 | 1.053 | 6.349 | 5.531 | 818 | 0 |
| 2 | 4.125 | 1.540 | 17.791 | 13.947 | 3.844 | 0 |
| 3 | 5.589 | 1.627 | 27.192 | 19.978 | 7.214 | 0 |
| 4 | 6.278 | 1.362 | 26.068 | 18.891 | 7.177 | 0 |
| 5 | 5.256 | 863 | 15.374 | 11.812 | 3.562 | 0 |
| 6 | 3.863 | 391 | 4.935 | 4.935 | 0 | 0 |
| total | 28.627 | 7.298 | 98.530 | 75.915 | 22.615 | 0 |

- Toda cuadrícula usa la unidad de $G_Q^0$.
- Con $\delta = p$ no hay caso B: (S6) da $k_6 = 0$.
- Hay tuplas con cinco tipos de bloque con déficit. El orden de la §4 las arma.
- Con $\delta \le 2$ comparé 26 celdas con la tabla "Todo vector saturado" (§7).
- Coinciden los vectores y los vectores con R-sat de cada celda.

### 8.4. Tarea 3: los seis vectores con solución

| vector | $\delta$ | $\Delta$ | tuplas de R-sat | una secuencia |
|---|---|---|---|---|
| $(9, 11, 0, 18, 1, 8)$ | 3 | 1 | $(1, 3, 0, 0, 0, 0, 0)$ | $G_0\,D_T\,D_T\,D_T\,F$ |
| $(9, 13, 0, 22, 2, 8)$ | 3 | 1 | $(1, 3, 0, 0, 0, 0, 0)$ | $G_0\,D_T\,D_T\,D_T\,F$ |
| $(11, 11, 0, 22, 1, 10)$ | 4 | 1 | $(1, 4, 0, 0, 0, 0, 0)$ | $G_0\,D_T\,D_T\,D_T\,D_T\,F$ |
| $(11, 11, 0, 23, 0, 9)$ | 3 | 2 | $(2, 2, 1, 0, 0, 0, 0)$ | $G_0\,D_6\,G_0\,D_T\,D_T\,F$ |
| $(11, 11, 0, 23, 1, 8)$ | 3 | 3 | cinco | $G_0\,D_6\,Z_0\,D_T\,D_T\,F$ |
| $(11, 11, 1, 23, 1, 8)$ | 3 | 1 | dos | $G_0\,D_6\,H\,D_T\,D_T\,F$ |

$F$ es la columna libre.

- Los seis cumplen R-sat con $\delta$ libre. Ninguno la cumple con $\delta \le 2$.
- Las cinco tuplas son $(1, 2, 1, 0, 0, 0, 0)$, $(1, 3, 0, 0, 0, 0, 0)$, $(2, 1, 1, 1, 0, 0, 0)$, $(2, 2, 0, 1, 0, 0, 0)$ y $(2, 2, 1, 0, 0, 0, 0)$.
- Las dos tuplas son $(1, 2, 1, 0, 0, 0, 0)$ y $(1, 3, 0, 0, 0, 0, 0)$.
- Las dos últimas secuencias de la tabla son del caso B.
- Armé las 11 tuplas. Todas pasan los cuatro controles y usan la unidad.
- Mi solver exacto halla solución en los seis.
- Las cajas negras los ubican en el residuo. No cumplen R, R′, R-es ni R-ew.
- El modelo por punto los admite.

### 8.5. Tarea 4: los cuatro vectores sin solución

| vector | $\delta$ | $\Delta$ | $X$ | mayor aporte | mi solver | z3 |
|---|---|---|---|---|---|---|
| $(9, 11, 0, 18, 0, 9)$ | 3 | 0 | 20 | 19 | sin solución | sin solución, 0,1 s |
| $(9, 13, 0, 22, 1, 9)$ | 3 | 0 | 20 | 19 | sin solución | sin solución, 0,2 s |
| $(11, 11, 0, 22, 0, 11)$ | 4 | 0 | 26 | 25 | sin solución | sin solución, 0,2 s |
| $(11, 11, 1, 23, 0, 9)$ | 3 | 0 | 20 | 19 | sin solución | sin solución, 0,4 s |

El aporte es $G + 6(k_T + k_6) + 5k_5 + 4k_4 + 2k_2$. La tabla da su máximo bajo (S1) a (S3).

- Los cuatro fallan en (S4). Ninguna tupla cumple (S1) a (S4).
- Les falta una celda: el mayor aporte vale $X - 1$.
- El orden exacto de los nueve bloques tampoco los cubre.
- Mi solver exacto no halla solución con `smin` $= 0$, sin cota sobre $s$.
- Tampoco la halla con `smin` $= \max(0, \mu - \delta)$.
- z3 no halla solución. Nunca llegó al tope de 300 s.
- Los cuatro tienen $\Delta = 0$.
- Las cajas negras los ubican en el residuo.

### 8.6. Controles extra

**El solver exacto con $\delta \ge 3$.** `ronda2_smin.py` recorre los rangos de la tarea 2 con $3 \le \delta \le p$. Corre mi solver con `smin` $= \mu - 2$, la cota de la §6. Si no halla solución, lo corre con `smin` $= \max(0, \mu - \delta)$, que es exacto.

| $\delta$ | vectores | con DS′ | con R-sat | DS′ sin R-sat | de ellos con $H = 0$ | pérdidas de `smin` $= \mu - 2$ |
|---|---|---|---|---|---|---|
| 3 | 5.589 | 4.695 | 1.627 | 3.068 | 0 | 0 |
| 4 | 6.278 | 5.482 | 1.362 | 4.120 | 0 | 0 |
| 5 | 5.256 | 4.663 | 863 | 3.800 | 0 | 0 |
| 6 | 3.863 | 3.495 | 391 | 3.104 | 0 | 0 |
| total | 20.986 | 18.335 | 4.243 | 14.092 | 0 | 0 |

- Todo vector con R-sat tiene solución de DS′. Las cuentas de R-sat coinciden con la tarea 2.
- `smin` $= \mu - 2$ no perdió ninguna solución en estos rangos.
- Todo vector con DS′ y sin R-sat tiene $H \ge 1$. Con $H = 0$, R-sat y DS′ coinciden.
- El orden exacto de los nueve bloques no agrega vectores.
- Cada solución del solver pasó los cuatro controles.

**El residuo con $3 \le \delta \le p$.** `ronda2_residuo.py` repite la tarea 4 de la primera ronda con $3 \le \delta \le p$. Rangos: $n \in \{7, 9\}$ con $m \le 13$, $n = 11$ con $m \le 11$ y $n = 13$ con $m \le 7$.

| $n$ | $m$ | vectores | residuo | con R-sat | sin R-sat | z3 en los sin R-sat |
|---|---|---|---|---|---|---|
| 7 | 5 a 13 | 1.000 | 0 | 0 | 0 | — |
| 9 | 5 a 9 | 1.508 | 0 | 0 | 0 | — |
| 9 | 11 | 760 | 2 | 1 | 1 | no halla en 1 |
| 9 | 13 | 921 | 2 | 1 | 1 | no halla en 1 |
| 11 | 5 a 9 | 3.525 | 0 | 0 | 0 | — |
| 11 | 11 | 1.683 | 6 | 4 | 2 | no halla en 2 |
| 13 | 5 y 7 | 4.224 | 0 | 0 | 0 | — |
| total | | 13.621 | 10 | 6 | 4 | no halla en 4 |

- Mi residuo con $3 \le \delta \le p$ son los diez vectores del coordinador. No hallé otros.
- R-sat cubre los seis con solución de DS′. Armé y verifiqué sus 11 tuplas.
- Mi solver exacto y z3 coinciden en los cuatro sin R-sat. z3 nunca llegó al tope.
- No miré $\delta > p$. Allí R-sat no vale, por (S1).

### 8.7. Observaciones

**O10 (menor, redacción).** Los Resultados y la §1 todavía dicen $\delta \le 2$.

- Los Resultados definen la familia saturada con $\delta \in \{0, 1, 2\}$. El teorema ahora pide $\delta \ge 0$.
- El punto "Bloques" dice "casi todo par tiene $\mu$ cuadrados". Con $\delta = p$ ningún par lo tiene.
- La §1 dice "a lo sumo dos pares con menos de $\mu$ cuadrados". Con $\delta$ libre son a lo sumo $\delta$.
- La prueba no usa esas frases. El enunciado del teorema tampoco.

Cambio: definir la familia con $0 \le \delta \le p$, o decir que el teorema la excede. Escribir "a lo sumo $\delta$ pares" en la §1.

**O11 (menor, método).** La §6 fija `smin` $= \mu - 2$. Esa cota es exacta solo con $\delta \le 2$.

- Con la cadena, los déficits suman $\delta$. Sin ella suman $\delta - 1$.
- Luego la cota exacta es `smin` $= \max(0, \mu - \delta)$.
- Con $\delta \ge 3$, un "sin DS′" del solver con `smin` $= \mu - 2$ no queda probado.
- En los 20.986 vectores de la §8.6, `smin` $= \mu - 2$ no perdió soluciones. Es un dato, no una prueba.
- Confirmé los cuatro vectores de la tarea 4 con `smin` $= 0$ y con z3.

Cambio: usar `smin` $= \max(0, \mu - \delta)$ con $\delta \ge 3$, o confirmar con z3.

**O12 (menor, alcance).** O6 sigue con $\delta$ libre: (S6) y la segunda parte de (S5) no son necesarias.

- El orden exacto de los nueve bloques halla tuplas que (S6) rechaza.
- Ejemplo: $(9, 11, 0, 18, 1, 8)$ con la tupla $(1, 2, 1, 0, 0, 0, 0)$. Sirve la secuencia $D_T\,D_T\,D_6\,G_0\,F$.
- Ahí un $D_T$ precede a un $D_6$. El $G_0$ sigue al $D_6$ y precede a la columna libre.
- (S6) pide $k_6 \le p - \delta - 1 = 0$, y la rechaza.
- Otro ejemplo: $(11, 11, 0, 23, 1, 8)$ con la tupla $(2, 0, 3, 0, 0, 0, 0)$.
- Sirve la secuencia $D_6\,G_0\,D_6\,G_0\,D_6\,F$, con $c_F = 0$ y $v_F = 4$.
- El último $D_6$ precede a la columna libre de O6.
- En los rangos de la §8.6, el orden exacto no agrega vectores. Cada vector tiene otra tupla de R-sat.

Cambio: el mismo de O6.

**O13 (menor, alcance).** O8 sigue con $\delta$ libre: R-sat queda lejos de DS′ fuera del residuo.

- Con $3 \le \delta \le p$, DS′ resuelve 18.335 de 20.986 vectores. R-sat cubre 4.243 (§8.6).
- Los demás vectores con DS′ tienen $H \ge 1$.
- Con $H = 0$, R-sat y DS′ coinciden en esos rangos.
- En el residuo con $3 \le \delta \le p$, R-sat cubre todo vector con DS′ (§8.6).

Cambio: el mismo de O8. Anotar la coincidencia con $H = 0$ también con $\delta \ge 3$.

**O14 (menor, cobertura).** La §7, la §8 y la §10 todavía miran solo $\delta \le 2$.

- La versión que leí no lista los diez vectores con $\delta \in \{3, 4\}$.
- La §8 dice que `saturados.py residuo` mira solo $\delta \in \{0, 1, 2\}$.
- Los cuatro vectores sin DS′ de la tarea 4 faltan en "Lo que falta".
- Mi residuo con $3 \le \delta \le p$ da los mismos diez vectores (§8.6).

Cambio: agregar los diez vectores a la §7. Agregar los cuatro sin DS′ a la §8. Agregar la corrida a la §10.

### 8.8. Qué cambiaría

1. Definir la familia saturada con $0 \le \delta \le p$, o decir que el teorema la excede (O10).
2. Escribir "a lo sumo $\delta$ pares" en la §1 (O10).
3. Usar `smin` $= \max(0, \mu - \delta)$ en la §6 con $\delta \ge 3$ (O11).
4. Extender a $\delta$ libre las notas de O6 y O8 (O12, O13).
5. Listar los diez vectores con $\delta \in \{3, 4\}$ en la §7 y la §8 (O14).

Ninguno de estos cambios toca la validez del teorema ni del corolario.

### 8.9. Archivos y reproducción

Cambié `nucleo.py` y `ds_exacto.py` sin tocar la primera ronda:

- `tuplas_rsat` y `tuplas_exactas` reciben `dmax`. El valor 2 repite la primera ronda. `None` deja $\delta$ libre.
- `ds_exacto.resolver_delta` usa `smin` $= \max(0, \mu - \delta)$.
- `tarea2_construccion.py` reprodujo su registro de la primera ronda.

Programas nuevos:

| programa | uso |
|---|---|
| `ronda2_construccion.py` | tarea 2: armado y verificación con $0 \le \delta \le p$ |
| `ronda2_vectores.py` | tareas 3 y 4: los diez vectores |
| `ronda2_smin.py` | solver exacto con $\delta \ge 3$ y cota `smin` (O11, O13) |
| `ronda2_residuo.py` | residuo con $3 \le \delta \le p$ (O14) |

Registros nuevos:

- tarea 2: `ronda2_construccion.log`;
- tareas 3 y 4: `ronda2_vectores.log`;
- solver exacto: `ronda2_smin_n7.log`, `ronda2_smin_n9.log`, `ronda2_smin_n11.log` y `ronda2_smin_n13.log`;
- residuo: `ronda2_residuo_n7.log`, `ronda2_residuo_n9.log`, `ronda2_residuo_n11.log`, `ronda2_residuo_n11_m11.log` y `ronda2_residuo_n13.log`.

`ronda2_residuo_n11.log` cubre $m \le 9$. Corté esa corrida al empezar $m = 11$. Sus dos últimas líneas son de ese arranque. La celda $m = 11$ corrió aparte, en `ronda2_residuo_n11_m11.log`.

Quité de los registros las líneas de la cola.

```bash
cd revision_r_sat
python3 ronda2_construccion.py            # tarea 2
python3 ronda2_vectores.py 300            # tareas 3 y 4
python3 ronda2_smin.py 7 5 15             # control extra; igual con 9 5 15, 11 5 11 y 13 5 11
python3 ronda2_residuo.py 9 5 13 300      # control extra; igual con 7 5 13, 11 5 11 y 13 5 7
python3 tarea2_construccion.py            # la primera ronda sigue igual
```

Los programas pasaron por la cola de la Mac.

## 9. Tercera ronda: residuo total

9 de diciembre de 2026. Ningún humano revisó esta sección.

El coordinador pidió el residuo de toda la cadena con todo $C \ge 1$. Pidió también DS′ y DS″ en los vectores que quedan. Después sumó DS″ en el exceso. Usé solo mi código de [revision_r_sat/](revision_r_sat/) y las cajas negras de la primera ronda. Sumé `reduccion_r.resolver_ds` y, para un control, `bandas.resolver3`, `construir3` y `verificar3`. No leí `segmentos/residuo_total.py`, `segmentos/saturados.py`, `segmentos/ds_dp.py`, `segmentos/bandas.py` ni sus registros. No toqué TEOREMA_R_SAT.md ni `segmentos/`.

Escribo $\mu = \lfloor m/2 \rfloor$, $\delta = p\mu + 1 - C$ y $\Delta = nm - 4C - 2H - 2V - 3V_3$.

### 9.1. Veredicto

**En los rangos chicos quedan 13 vectores. Todos estaban en las listas de la §3.4 y la §8.5.**

- Recorrí 436.184 vectores con $C \ge 1$, $V_3 \ge 1$ y $\Delta \ge 0$. Incluí $m$ par.
- Los 13 tienen $m \in \{11, 13\}$ y $-1 \le \delta \le 3$. Ninguno tiene $m$ par ni $\delta > p$.
- El exceso con $n = m = 11$ deja dos vectores, con $\delta = -1$.
- Ningún vector que queda tiene solución de DS′. Mi solver exacto y z3 coinciden.
- `resolver_ds` resuelve con DS″ los 15 vectores que quedan y los seis del coordinador.
- Mi verificador acepta una cuadrícula de DS″ de cada uno, con las unidades de U.
- Las bandas y U dependen del estado del proceso, no solo del vector (O15).
- La prueba de $\mu \le n$ es correcta. El modelo impone $h_q + c_q \le n - 1$.
- No hay observaciones graves.

### 9.2. Tarea 1: residuo total, rangos chicos

Rangos: $n \in \{5, 7\}$ con $4 \le m \le 13$, y $n = 9$ con $4 \le m \le 11$. Apliqué los pasos en el orden pedido. Cada vector cuenta en el primer paso que lo cubre. "Fuera del modelo" cuenta los vectores sin R que el modelo por punto rechaza. R-sat usa $\delta$ libre. Si una caja negra lanzaba una excepción, el vector seguía al paso siguiente. No hubo excepciones.

| $n$ | $m$ | vectores | R | fuera del modelo | R′ | R-es o R-ew | R-sat | quedan |
|---|---|---|---|---|---|---|---|---|
| 5 | 4 | 105 | 89 | 16 | 0 | 0 | 0 | 0 |
| 5 | 5 | 284 | 240 | 39 | 0 | 5 | 0 | 0 |
| 5 | 6 | 595 | 589 | 6 | 0 | 0 | 0 | 0 |
| 5 | 7 | 1.152 | 1.056 | 79 | 0 | 16 | 1 | 0 |
| 5 | 8 | 1.974 | 1.899 | 51 | 0 | 24 | 0 | 0 |
| 5 | 9 | 3.240 | 3.108 | 111 | 12 | 5 | 4 | 0 |
| 5 | 10 | 4.950 | 4.786 | 141 | 0 | 23 | 0 | 0 |
| 5 | 11 | 7.361 | 7.036 | 271 | 16 | 36 | 1 | 1 |
| 5 | 12 | 10.440 | 10.226 | 214 | 0 | 0 | 0 | 0 |
| 5 | 13 | 14.535 | 13.986 | 501 | 20 | 28 | 0 | 0 |
| 7 | 4 | 445 | 391 | 54 | 0 | 0 | 0 | 0 |
| 7 | 5 | 1.152 | 1.005 | 143 | 0 | 4 | 0 | 0 |
| 7 | 6 | 2.415 | 2.406 | 9 | 0 | 0 | 0 | 0 |
| 7 | 7 | 4.592 | 4.315 | 247 | 0 | 29 | 1 | 0 |
| 7 | 8 | 7.875 | 7.718 | 119 | 0 | 38 | 0 | 0 |
| 7 | 9 | 12.800 | 12.443 | 288 | 48 | 14 | 7 | 0 |
| 7 | 10 | 19.569 | 19.253 | 248 | 0 | 68 | 0 | 0 |
| 7 | 11 | 28.920 | 28.159 | 564 | 76 | 107 | 11 | 3 |
| 7 | 12 | 41.041 | 40.725 | 316 | 0 | 0 | 0 | 0 |
| 7 | 13 | 56.897 | 55.726 | 920 | 94 | 140 | 13 | 4 |
| 9 | 4 | 1.275 | 1.142 | 133 | 0 | 0 | 0 | 0 |
| 9 | 5 | 3.240 | 2.864 | 372 | 0 | 4 | 0 | 0 |
| 9 | 6 | 6.786 | 6.774 | 12 | 0 | 0 | 0 | 0 |
| 9 | 7 | 12.800 | 12.148 | 608 | 0 | 43 | 1 | 0 |
| 9 | 8 | 21.945 | 21.658 | 230 | 0 | 57 | 0 | 0 |
| 9 | 9 | 35.511 | 34.680 | 765 | 40 | 18 | 8 | 0 |
| 9 | 10 | 54.285 | 53.748 | 414 | 0 | 123 | 0 | 0 |
| 9 | 11 | 80.000 | 78.420 | 1.157 | 188 | 212 | 18 | 5 |
| total | | 436.184 | 426.590 | 8.028 | 494 | 994 | 65 | 13 |

- Con $m$ par, R′ no cubre ninguno. Ninguno llega a R-sat.
- R-sat cubre 65 vectores. Armé sus 130 tuplas. Todas pasan los cuatro controles de la §3.1.
- En cada celda con $m$ impar, R-sat más "quedan" repite lo ya medido.
- Es el residuo saturado y el exceso de la §3.4, con el de la §8.6.
- Ningún rango tardó más de 15 minutos. El más lento fue $(9, 11)$, con 860 s. No achiqué rangos.

Los 13 vectores que quedan, con $\delta$ y $\Delta$:

| vector | $\delta$ | $\Delta$ | vector | $\delta$ | $\Delta$ |
|---|---|---|---|---|---|
| $(5, 11, 0, 10, 0, 5)$ | 1 | 0 | $(7, 13, 0, 19, 1, 3)$ | 0 | 4 |
| $(7, 11, 0, 14, 0, 7)$ | 2 | 0 | $(9, 11, 0, 18, 0, 9)$ | 3 | 0 |
| $(7, 11, 1, 15, 0, 5)$ | 1 | 0 | $(9, 11, 1, 19, 0, 7)$ | 2 | 0 |
| $(7, 11, 0, 16, 0, 3)$ | 0 | 4 | $(9, 11, 2, 20, 0, 5)$ | 1 | 0 |
| $(7, 13, 0, 17, 1, 7)$ | 2 | 0 | $(9, 11, 0, 21, 0, 3)$ | 0 | 6 |
| $(7, 13, 0, 18, 0, 6)$ | 1 | 1 | $(9, 11, 0, 22, 0, 1)$ | $-1$ | 8 |
| $(7, 13, 0, 19, 0, 4)$ | 0 | 3 | | | |

- Once son los vectores sin R-sat de la §3.4 dentro de estos rangos.
- $(9, 11, 0, 18, 0, 9)$ es el vector de la §8.5 con $\delta = 3$.
- $(9, 11, 0, 22, 0, 1)$ es el exceso de la §3.4.
- No hay vectores nuevos. Ninguno tiene $m$ par, $m = 4$, $\delta > p$ ni $\delta \le -2$.

### 9.3. Tarea 2: el exceso con n = m = 11

Recorrí los vectores con $n = m = 11$ y $C \ge 27$, o sea con $\delta < 0$. Son 55.

- R, R′, R-es, R-ew y R-sat no cubren ninguno. Caen 53 fuera del modelo.
- Quedan dos, los dos con $\delta = -1$.
- $(11, 11, 0, 27, 0, 1)$ tiene $\Delta = 10$. $(11, 11, 1, 27, 0, 1)$ tiene $\Delta = 8$.
- Los 17 vectores con $C \ge 28$ caen fuera del modelo. El modelo da $C \le 27$ (O17).
- La corrida tardó 11 s.

### 9.4. Tarea 3: DS′ y DS″ en lo que queda

Corrí la tarea en los 15 vectores que quedan y en los seis del coordinador.

- Con $\delta \ge 0$ corrí mi solver exacto con `smin` $= \max(0, \mu - \delta)$. Corrí también z3, con tope de 300 s.
- Con $\delta < 0$ corrí mi solver exacto con `smin` $= 0$. `resolver_ds` corre z3 antes de DS″.
- Sin solución de DS′, corrí `reduccion_r.resolver_ds` como caja negra. Capturé su salida: bandas y U.

| vector | $\delta$ | $\Delta$ | `smin` | bandas | U | bandas vistas |
|---|---|---|---|---|---|---|
| $(5, 11, 0, 10, 0, 5)$ | 1 | 0 | 4 | `[1, 1]` | `[0, 1, 2]` | 1 |
| $(7, 11, 0, 14, 0, 7)$ | 2 | 0 | 3 | `[1, 1, 1]` | `[0, 1, 2, 3, 4]` | 4 |
| $(7, 11, 1, 15, 0, 5)$ | 1 | 0 | 4 | `[1, 1, 1]` | `[0, 1, 2, 3, 4]` | 2 |
| $(7, 11, 0, 16, 0, 3)$ | 0 | 4 | 5 | `[1, 1, 1]` | `[0, 1, 2, 3, 4]` | 1 |
| $(7, 13, 0, 17, 1, 7)$ | 2 | 0 | 4 | `[1, 1, 1]` | `[0, 1, 2, 3, 4]` | 2 |
| $(7, 13, 0, 18, 0, 6)$ | 1 | 1 | 5 | `[1, 1, 0]` | `[0, 1, 2, 3]` | 2 |
| $(7, 13, 0, 19, 0, 4)$ | 0 | 3 | 6 | `[1, 1, 1]` | `[0, 1, 2, 3, 4]` | 1 |
| $(7, 13, 0, 19, 1, 3)$ | 0 | 4 | 6 | `[1, 0, 1]` | `[0, 1, 4]` | 3 |
| $(9, 11, 0, 18, 0, 9)$ | 3 | 0 | 2 | `[1, 1, 1, 0]` | `[0, 1, 2, 3, 4, 5]` | 3 |
| $(9, 11, 1, 19, 0, 7)$ | 2 | 0 | 3 | `[0, 1, 1, 0]` | `[2, 3, 4, 5]` | 4 |
| $(9, 11, 2, 20, 0, 5)$ | 1 | 0 | 4 | `[1, 1, 1, 0]` | `[0, 1, 2, 3, 4, 5]` | 4 |
| $(9, 11, 0, 21, 0, 3)$ | 0 | 6 | 5 | `[1, 1, 1, 1]` | `[0, 1, 2, 3, 4, 5, 6]` | 3 |
| $(9, 11, 0, 22, 0, 1)$ | $-1$ | 8 | 0 | `[1, 1, 0, 1]` | `[0, 1, 2, 3, 6]` | 3 |
| $(11, 11, 0, 27, 0, 1)$ | $-1$ | 10 | 0 | `[1, 1, 1, 1, 0]` | `[0, 1, 2, 3, 4, 5, 6, 7]` | 4 |
| $(11, 11, 1, 27, 0, 1)$ | $-1$ | 8 | 0 | `[1, 1, 1, 1, 1]` | `[0, 1, 2, 3, 4, 5, 6, 7, 8]` | 4 |
| $(11, 11, 0, 26, 0, 3)$ | 0 | 8 | 5 | `[1, 1, 1, 1, 1]` | `[0, 1, 2, 3, 4, 5, 6, 7, 8]` | 3 |
| $(11, 11, 2, 24, 0, 7)$ | 2 | 0 | 3 | `[1, 1, 1, 1, 0]` | `[0, 1, 2, 3, 4, 5, 6, 7]` | 3 |
| $(11, 11, 3, 25, 0, 5)$ | 1 | 0 | 4 | `[1, 1, 0, 0, 1]` | `[0, 1, 2, 3, 8]` | 4 |
| $(7, 15, 0, 20, 2, 7)$ | 2 | 0 | 5 | `[1, 1, 0]` | `[0, 1, 2, 3]` | 2 |
| $(7, 15, 0, 21, 0, 7)$ | 1 | 0 | 6 | `[1, 1, 1]` | `[0, 1, 2, 3, 4]` | 1 |
| $(7, 15, 0, 21, 1, 6)$ | 1 | 1 | 6 | `[1, 1, 1]` | `[0, 1, 2, 3, 4]` | 3 |

Las bandas y U de la tabla salen de un proceso nuevo por vector. Así se repiten. "Bandas vistas" cuenta las bandas distintas en siete llamadas de `ronda3_bandas.log` (O15).

- Ningún vector tiene solución de DS′. Mi solver exacto y z3 coinciden en los 18 con $\delta \ge 0$.
- En los tres de exceso, mi solver exacto no halla DS′. El z3 de `resolver_ds` tampoco.
- z3 nunca llegó al tope. Tardó a lo sumo 0,2 s.
- `resolver_ds` devolvió "resuelto por DS″" en sus 126 llamadas. Nunca devolvió "FALLA DS″".
- `resolver_ds` llama a `verificar3` y no atrapa su `AssertionError`. Luego cada respuesta pasó `verificar3`.
- Los seis vectores del coordinador están en el residuo. No cumplen R, R′, R-es, R-ew ni R-sat.
- El modelo por punto admite los seis.
- Siempre vale $U = \{j \le n - 3 : b_{\lfloor j/2 \rfloor} = 1\}$, con $b$ las bandas.
- Lo comprobé en todas las respuestas de `ronda3_bandas.log`.

**Control de los verificadores.** Pedí a `bandas.resolver3` una cuadrícula de DS″ de cada vector. Son 21.

- Corrí sobre ellas mi verificador, `nucleo.verificar_reglas`.
- Sin unidad, solo falla la pureza de las celdas $(j, m - 1)$ con $j \in U$.
- Cada una vale $w$ y tiene $w$ a su derecha. Es la forma de la unidad de DS′.
- Con esa unidad en cada columna de U, mi verificador acepta las 21.
- Después permuté dos celdas distintas de una misma columna, de todas las formas. Son 7.895 cuadrículas.
- `verificar3` y mi verificador coinciden en todas: rechazan 7.879 y aceptan 16.
- Las 16 aceptadas son otras soluciones de DS″ para los dos verificadores.
- Mi verificador no prueba que existan las unidades de U. Eso es teoría de DS″.

### 9.5. Tarea 4: la cota μ ≤ n

**La prueba es correcta.** Repasé cada paso:

- Con $\delta \le p$ vale $C = p\mu + 1 - \delta \ge p(\mu - 1) + 1$. Luego $2C \ge (n - 1)(\mu - 1) + 2$.
- El modelo impone $h_q + c_q \le n - 1$ en cada punto $q$. Es la línea 36 de `busquedas_cuadrados/barrido.py`.
- La línea 37 da $\sum_q h_q = 2H$ y $\sum_q c_q = 2C$. Sumando, $2H + 2C \le n(n - 1)$.
- Con $H \ge 0$ queda $2C \le n(n - 1)$. Luego $(n - 1)(\mu - 1) + 2 \le n(n - 1)$.
- Con $n \ge 2$ sale $\mu - 1 < n$, o sea $\mu \le n$.
- La línea 20 pide $H + C \le n(n - 1)/2$ antes de z3. Esa línea ya basta para la cota.
- La prueba usa $\delta \le p$, no $\delta \ge 0$. La cota vale también con $\delta < 0$.

**Control.** `ronda3_cota.py` recorre $n \in \{5, 7, 9, 11, 13\}$ con $0 \le \delta \le p$.

- Con $\mu = n + 1$ ningún vector es factible. Probé $m = 2n + 2$ y $m = 2n + 3$.
- Todos violan la línea 20. Lo controla un `assert` del programa.
- Con $\mu = n$ la cota se alcanza. Probé $n \in \{5, 7, 9\}$ con $m = 2n$ y $m = 2n + 1$.
- Ejemplos factibles con $\delta = 1$: $(5, 11, 0, 10, 0, 1)$, $(7, 15, 0, 21, 0, 1)$ y $(9, 19, 0, 36, 0, 1)$.
- Los tres vectores $(7, 15, \dots)$ del coordinador también tienen $\mu = n$.

### 9.6. Observaciones

**O15 (menor, método).** Las bandas y U de `resolver_ds` no son función del vector.

- `resolver_ds` devuelve una solución de DS″ entre varias.
- Cuál devuelve depende de lo que corrió antes en el mismo proceso.
- En un proceso nuevo, la respuesta se repite. Pasó en los 21 vectores.
- Tres llamadas seguidas en un proceso cambiaron la respuesta en 16 de 21 vectores.
- Mi corrida en secuencia difiere del proceso nuevo en 12 de 21 vectores.
- Ejemplo: $(9, 11, 0, 22, 0, 1)$ da `[1, 1, 0, 1]` en un proceso nuevo.
- Detrás de los otros cuatro vectores de $(9, 11)$ da `[1, 1, 1, 1]`.
- En la tercera llamada seguida da `[1, 0, 1, 1]`.
- Vi hasta cuatro bandas distintas para un mismo vector. No aislé la causa.
- Toda respuesta es una DS″ válida: pasó `verificar3`.

Cambio: decir que bandas y U son una solución entre varias. Para comparar listas, correr cada vector en un proceso nuevo. Otra opción: fijar una elección canónica, por ejemplo la de menor $|U|$.

**O16 (sugerencia).** La cuenta de la tarea 4 rinde más si conserva $2H$.

- La suma da $2H + 2C \le n(n - 1) = 2pn$.
- Con $C = p\mu + 1 - \delta$ queda $H + 1 \le \delta + p(n - \mu)$.
- Con $\delta \le p$ sale $\mu \le n$ de inmediato.
- Con $\mu = n$ sale $\delta \ge H + 1 \ge 1$. Luego $\delta = 0$ no se da con $\mu = n$.
- Los ejemplos con $\mu = n$ de la §9.4 y la §9.5 cumplen esa cota.

Cambio: escribir la cuenta con $H + 1 \le \delta + p(n - \mu)$. Decir que basta $\delta \le p$.

**O17 (sugerencia).** El modelo acota el exceso: $\delta \ge 1 - \lfloor \mu/2 \rfloor$.

- La línea 35 de `barrido.py` da $2c_q \le m$ en cada punto $q$. Luego $c_q \le \mu$.
- Sumando, $2C \le n\mu$. Luego $C \le p\mu + \lfloor \mu/2 \rfloor$.
- Con $\mu = 5$ queda $\delta \ge -1$. Con $\mu = 6$ queda $\delta \ge -2$.
- Con $n = m = 11$ da $C \le 27$. Explica la tarea 2.
- El exceso de la §3.4 tiene solo $\delta = -1$, aun con $m = 13$.

Cambio: anotar esta cota junto a O7, si la nota trata el exceso.

### 9.7. Qué cambiaría

1. Decir que bandas y U son una solución de DS″ entre varias (O15).
2. Comparar bandas con procesos nuevos o con una elección canónica (O15).
3. Escribir la cuenta de la tarea 4 con $H + 1 \le \delta + p(n - \mu)$ (O16).
4. Anotar la cota del exceso $\delta \ge 1 - \lfloor \mu/2 \rfloor$ junto a O7 (O17).

Ninguno de estos cambios toca la validez del teorema ni del corolario.

### 9.8. Archivos y reproducción

No cambié `nucleo.py` ni `ds_exacto.py` en esta ronda.

Programas nuevos:

| programa | uso |
|---|---|
| `ronda3_residuo.py` | tareas 1 y 2: residuo total con todo $C$ |
| `ronda3_ds.py` | tarea 3: DS′ con mi solver exacto y z3; DS″ con `resolver_ds` |
| `ronda3_bandas.py` | tarea 3: bandas en procesos nuevos y control de verificadores (O15) |
| `ronda3_cota.py` | tarea 4: control de $\mu \le n$ |

Registros nuevos:

- tarea 1: `ronda3_residuo_n5.log`, `ronda3_residuo_n7.log`, `ronda3_residuo_n9_m4a9.log`, `ronda3_residuo_n9_m10.log` y `ronda3_residuo_n9_m11.log`;
- tarea 2: `ronda3_exceso_n11.log`;
- tarea 3: `ronda3_ds_a.log`, `ronda3_ds_b.log` y `ronda3_bandas.log`;
- tarea 4: `ronda3_cota.log`.

`ronda3_ds_b.log` cubre la celda $(9, 11)$. Esa celda terminó última y corrió aparte.

Las bandas de `ronda3_ds_a.log` y `ronda3_ds_b.log` dependen del orden de la corrida (O15). Las de la tabla de la §9.4 salen de `ronda3_bandas.log`.

Las cajas negras no cambiaron durante mis corridas. La más nueva es `reduccion_es.py`, del 9 de diciembre a la 1:46.

Quité de los registros las líneas de la cola.

```bash
cd revision_r_sat
python3 ronda3_residuo.py 5 4 13 > ronda3_residuo_n5.log       # tarea 1; igual con 7 4 13, 9 4 9, 9 10 10 y 9 11 11
python3 ronda3_residuo.py 11 11 11 27 > ronda3_exceso_n11.log  # tarea 2
python3 ronda3_ds.py --extra ronda3_residuo_n5.log ronda3_residuo_n7.log ronda3_residuo_n9_m4a9.log \
    ronda3_residuo_n9_m10.log ronda3_exceso_n11.log > ronda3_ds_a.log   # tarea 3
python3 ronda3_ds.py ronda3_residuo_n9_m11.log > ronda3_ds_b.log
python3 ronda3_bandas.py ronda3_ds_a.log ronda3_ds_b.log > ronda3_bandas.log
python3 ronda3_cota.py > ronda3_cota.log                       # tarea 4
```

Los programas pasaron por la cola de la Mac.

## 10. Cuarta ronda: bandas

9 de diciembre de 2026. Ningún humano revisó esta sección.

El coordinador pidió revisar el Teorema R-sat con bandas de [TEOREMA_R_SAT_BANDAS.md](TEOREMA_R_SAT_BANDAS.md). Usé mi código de [revision_r_sat/](revision_r_sat/). Reusé `nucleo.py` y `ronda3_residuo.py`. Escribí aparte las condiciones de DS″ de BANDAS, §4. Como segunda opinión llamé a `bandas.verificar_cuadricula`, como caja negra. Para el modelo por punto llamé a `barrido.factible`, como en las rondas anteriores. No leí `segmentos/rsat_bandas.py` ni `segmentos/residuo_bandas.py`. De `segmentos/bandas.py` leí solo `verificar_cuadricula`, para llamarla. Leí `segmentos/rsat_bandas_barrido_*.log` al final, para comparar. Comparé con la tabla de la nota al final de cada corrida.

Notación de esta sección:

- $U_k = \{n - 3 - 2k, \dots, n - 3\}$.
- El vector corrido es $(n, m, H, C - k, V + 2k, V_3)$.
- Sea $q \in Q$. Las rectas $(2,1)$, $(2,2)$, $(1,2)$ y $(1,3)$ por $q$ son $h_q$, $c_q$, $v_q$ y $t_q$.
- (B1) a (B6) son las condiciones de la §1 de la nota. Con $k = 0$ son (S1) a (S6) de TEOREMA_R_SAT, §3.
- (B4) equivale a $G + 6(k_T + k_6) + 5k_5 + 4k_4 + 2k_2 \ge X + 4k$, con $X = 3V_3 + 2V + 3 - 2\mu$.
- Mi verificador es `nucleo.verificar_reglas` con las unidades de $U_k$. Admite una $w$ en $(j, m - 1)$, con $j \in U_k$, frente a otra $w$.
- Mi control de DS″ revisa las condiciones de BANDAS, §4. Mira bandas, modos, conteos y $U$.

### 10.1. Veredicto

**La prueba es correcta. Los 36 vectores cumplen la hipótesis con el $k$ de la nota. No hay observaciones graves.**

- Cada paso de la §2 vale. No falta ninguna condición de DS″.
- Con $m = 5$, la excepción del $D_6$ no ocurre nunca. El teorema vale con $m \ge 5$ (O18).
- Armé 317 cuadrículas para los 36 vectores: toda tupla de todo $k \ge 1$ con la hipótesis. Todas pasan mi verificador y usan cada unidad de $U_k$.
- El menor $k$, $U$ y los bloques coinciden con la tabla de la §4. La frase sobre $c_F$ y $v_F$ vale solo para la tabla (O19).
- Cada control negativo detecta la condición quitada. Un pie $(w, w)$ en $L_{j+1}$ también da una cuadrícula válida (O20).
- El argumento del punto bueno es correcto. El modelo por punto fuerza un punto bueno en 15 de los 36 (O21).
- La consecuencia en los rangos se sostiene. Descansa en dos cómputos exhaustivos (O22). Rehice el residuo con mi código en casi todos sus rangos. Quedan solo vectores de los 36.
- La cota $3V_3 + 2V \le 3(\mu - 2)$ es correcta. "Pide $k \ge (\mu - 3)/2$" es falso: es una cota superior (O23).
- El saldo de dos celdas por banda no vale siempre (O24).
- Mi barrido sin el modelo coincide con el del coordinador en las 17 celdas comunes. El menor $k$ iguala siempre mi cota inferior.

### 10.2. Tarea 1: la prueba

**Cada paso vale.** Revisé la §2 contra BANDAS, §4.

- Bandas. Van en los pares $p - 1 - k, \dots, p - 1$. Las de $j \le p - 2$ van en modo 1. La del par $p - 1$ es la cadena es, en modo 3.
- $L_j$ termina en $S$. Todo bloque tiene el segmento $[H]^t S^s$ al pie de $L$, con $h = t$.
- $s_j \ge 1$. Todo bloque tiene $s \in \{\mu - 1, \mu\}$, y $\mu - 1 \ge 2$.
- Colgante. Solo $G_0$ y $D_6$ lo tienen, con $s = \mu$ y $s = \mu - 1$. Ambos cumplen $s \ge 2$.
- Modo 1. El par $j + 1 \le p - 1$ es un bloque. Su $L$ termina en $S$.
- Modo 3. La columna libre termina en $(a, 0)$, por la cadena de R-sat. El arreglo ew no está: $ew = 0$.
- Cuadrados. La solución de partida tiene $\sum s = C - k - 1$. Las $k + 1$ bandas dan $C$.
- Verticales. Las de partida suman $V + 2k + \sum g + 1$. DS″ pide $V + \sum g + 2(k + 1) - 1$. Coinciden.
- Multiconjunto. Cada banda cambia un $a$ y un $0$ por una $w + a$ y una $w$. Mi verificador confirma el multiconjunto del vector original en las 317 cuadrículas.
- Enfrentamiento. Las bandas no ponen $2a$ ni ceros nuevos. La regla sigue valiendo.
- Unidades. El modo 1 del par $j$ pide $2j$ y $2j + 1$. La cadena pide $n - 3$. La unión es $U_k$.
- $U_k \subseteq \{0, \dots, n - 3\}$ pide $k \le p - 1$. Es la cota del enunciado.

**No falta ninguna condición.** Mi control de DS″ pasa en las 317 cuadrículas de la §10.3.

- El $U$ que sale de las variables es $U_k$.
- Los pares $j \le p - 2$ con banda están en modo 1. El par $p - 1$ está en modo 3.
- La cuadrícula coincide con la que dan sus variables más las bandas.
- La celda sobre cada banda vale $0$. La monotonía vertical del Teorema S″ usa ese $0$ (BANDAS, §5).

**El caso $m = 5$.** La nota tiene razón. La prueba vale si ningún par con banda en modo 1 es un $D_6$. Eso se cumple siempre (O18).

- Con $m = 5$, (B4) pide $3c_F + 2v_F \le 3$. Luego $v_F \le 1$.
- Por (B3), $k_5 + 2k_4 + k_2 \ge V + 2k + G \ge 2k$. Luego $k_5 + k_4 + k_2 \ge k$.
- En el orden de TEOREMA_R_SAT, §4, un par lleno sigue a cada $D_6$. Los $D_5$, $D_4$, $D_2$ y $D_T$ van después de todos los $D_6$.
- Así, al último $D_6$ lo siguen al menos $k + 1$ pares. Un par con banda en modo 1 tiene a lo sumo $k$ pares detrás.

`ronda4_negativos.py`, parte 1, lo comprueba sin el modelo por punto. Toma todo vector con $V_3 \ge 1$ y $\Delta \ge 0$, con $n \in \{5, 7, 9, 11\}$ y todo $k \ge 1$:

| $m$ | cuadrículas del teorema | con algún $D_6$ | con un $D_6$ bajo banda | pasan |
|---|---|---|---|---|
| 5 | 1.761 | 236 | 0 | 1.761 |
| 7 | 4.183 | 605 | 0 | 4.183 |

"Pasan" quiere decir que mi verificador y mi control de DS″ no dan errores.

### 10.3. Tarea 2: los 36 vectores

**El menor $k$ coincide con la nota.** `ronda4_bandas.py` prueba $k = 0, \dots, p - 1$ con mi R-sat en el vector corrido.

- Con $k = 0$, ninguno de los 36 cumple R-sat. Tampoco el orden exacto de los nueve bloques da solución.
- Los 30 con $\delta \ge 0$ fallan en (S4). Medí el menor exceso entre las tuplas que cumplen lo demás.
- El exceso es de una celda en 27 vectores. Es de dos en $(7, 13, 0, 19, 0, 4)$, $(7, 15, 0, 21, 0, 7)$ y $(9, 13, 0, 25, 0, 4)$.
- Los seis de exceso tienen $\delta = -1$. R-sat pide $\delta \ge 0$.
- $(7, 15, 0, 21, 0, 7)$ falla también con $k = 1$: (B4) se pasa por una celda. Con $k = 2$ hay una tupla.
- Los otros 35 tienen tuplas con $k = 1$.
- La hipótesis no es monótona en $k$. Catorce vectores tienen tuplas con $k = 1$ y ninguna con $k = 2$. Un ejemplo es $(7, 11, 0, 14, 0, 7)$.

**Toda cuadrícula pasa.** Armé toda tupla de todo $k \ge 1$ con la hipótesis: 317 cuadrículas. Cada una pasó seis controles:

- mi control de DS′ en el vector corrido;
- mi control de DS″ en el vector original, con $U = U_k$;
- la igualdad con la cuadrícula de sus variables más las bandas;
- mi verificador para todo $w \ge a$, con cada unidad de $U_k$ usada;
- un $0$ sobre cada banda;
- la caja negra `bandas.verificar_cuadricula`.

Con el menor $k$ hay 99 tuplas. El registro lista sus bloques, $c_F$, $v_F$ y modos. Muestra además las cuadrículas de $(7, 15, 0, 21, 0, 7)$ y $(9, 11, 0, 22, 0, 1)$.

**Comparación con la tabla de la §4.** La hice al final del registro.

- El menor $k$, $\delta$ y $U$ coinciden en los 36.
- Los bloques de la nota están entre los míos en los 36.
- El par $(c_F, v_F)$ de la nota está entre los míos en los 36.
- En 14 vectores hay además tuplas con $(c_F, v_F) = (0, \mu - 1)$ (O19).

### 10.4. Tarea 3: controles negativos

Quité una condición por vez (`ronda4_negativos.py`). Mi verificador detectó cada falla.

**$m = 5$ con un $D_6$ bajo banda.** El teorema no produce ese caso (§10.2). Lo forcé: agregué una banda en modo 1 sobre un $D_6$ sin banda. El vector pasa a $(H, C + 1, V - 2, V_3)$, y $U$ suma $2j$ y $2j + 1$. Hace falta $V \ge 2$.

- Con $m = 5$ hubo 236 casos. Mi verificador da pureza en la $2a$ del colgante, fila 2 de $R_j$, en todos.
- Mi control de DS″ da "colgante con $s < 2$" en todos.
- Con $m = 7$ hubo 605 casos. Todos pasan: allí el $D_6$ tiene $s = 2$.

**Modo 1 sin $S$ al pie de $L_{j+1}$.** Armé a mano tableros con $n = 5$ y $m = 7$. El par 0 es $S^3$ y lleva la banda. Cambié el pie de $L_1$, filas 5 y 6:

| pie de $L_1$ | mi control de DS″ | mi verificador | caja negra |
|---|---|---|---|
| $S$: $(w + a, w)$ | modo 1 | pasa con $U = \{0, 1\}$ | acepta |
| zona con $(a, 0)$ | modo 2 | pasa con $U = \{0\}$ | acepta |
| zona con $(0, 0)$ | sin modo | monotonía horizontal en $(1, 5)$ | rechaza |
| una $H$ sobre una zona: $(0, w)$ | sin modo | monotonía horizontal en $(1, 5)$ | rechaza |
| $S$ y una $H$: $(w, w)$ | sin modo | pasa con $U = \{0, 1\}$ | acepta |
| $S$ y dos $H$: $(w, w)$ | sin modo | pasa con $U = \{0, 1\}$ | acepta |

Cada tablero sin la banda es una solución de DS′ y pasa mi verificador. En estos seis tableros, falla solo el pie con un $0$ en la fila $m - 2$. Con una $w$ allí no hay falla (O20).

**Sobre las cuadrículas de los 36.** Tomé la primera tupla del menor $k$.

| condición quitada | casos | detectados | falla |
|---|---|---|---|
| una unidad de $U_k$ | 110 | 110 | pureza en $(u, m - 1)$ |
| $U = \{n - 3\}$ | 36 | 36 | pureza |
| $U = \{n - 5, n - 3\}$ | 36 | 36 | pureza |
| una banda de menos | 36 | 36 | multiconjunto |
| una banda de más, mismo vector y $U$ | 34 | 34 | multiconjunto y pureza |
| bandas sin las dos verticales | 36 | 36 | multiconjunto |
| bandas en las filas $m - 4$ y $m - 3$ | 36 | 36 | monotonía vertical y pureza |

- Al quitar una unidad $u$, el único error es la pureza de $(u, m - 1)$.
- "Bandas sin las dos verticales" arma R-sat en $(n, m, H, C - k, V, V_3)$ y agrega las bandas.
- La banda de más va en el par $p - 2 - k$. No cabe con $k = p - 1$: $(5, 11, 0, 10, 0, 5)$ y $(7, 15, 0, 21, 0, 7)$.
- La banda de más pasa en las 34 con el vector formal $(H, C + 1, V - 2, V_3)$. Para eso $U$ suma dos unidades. Así, ese control solo detecta el cambio de vector y de $U$. En 33 de ellas vale $V - 2 < 0$: no es un vector real.

### 10.5. Tarea 4: el punto bueno forzado

**El argumento es correcto.**

- Una recta $(2,1)$ o $(2,2)$ por $q$ tiene otro punto de $Q$. Rectas distintas por $q$ dan puntos distintos. Luego $h_q + c_q \le n - 1$.
- Sea $q$ un punto no bueno. Una recta por $q$ tiene otros dos puntos de $Q$, o más. Esos dos no están en rectas $(2,1)$ ni $(2,2)$ por $q$. Luego $h_q + c_q \le n - 3$.
- Cada recta $(2,1)$ o $(2,2)$ tiene dos puntos de $Q$. Sin punto bueno, la suma da $2(H + C) \le n(n - 3)$.
- En $(7, 15, 0, 21, 0, 7)$ vale $C + H = 21 > 14$. Hay un punto bueno. El Lema F da $F$, que contiene $U_2 = \{0, \dots, 4\}$.

**La cuenta da más.** Sea $g$ el número de puntos buenos. La suma da $2(H + C) \le (n - g)(n - 3) + g(n - 1)$. Luego $g \ge C + H - n(n - 3)/2$.

- En ese vector, $g \ge 7$: todo punto es bueno.
- Se ve también directo. Vale $C + H = 21 = \binom{7}{2}$. Cada par de $Q$ está en una recta con solo dos puntos de $Q$.
- Con $n = 7$, F′ ya da las unidades. El punto bueno es una segunda vía.

**Con el modelo por punto.** `ronda4_cotas.py`, parte A, agrega $h_q + c_q \le n - 3$ en todo $q$ a mi modelo. Mi modelo sigue CUADRADOS_UNO_TRES, §5. Coincide con `barrido.factible` en los 36.

- La suma fuerza un punto bueno en 10 de los 36. Son $(5, 11, 0, 10, 0, 5)$ y los de $n = 7$ salvo $(7, 11, 0, 14, 0, 7)$.
- El modelo lo fuerza en 15. Suma cinco con $n = 9$, $m = 13$ y $H \ge 1$.
- En los otros 21, el modelo admite $Q$ sin punto bueno. Allí las unidades salen de F′.

### 10.6. Tarea 5: la consecuencia en los rangos

**La cadena se sostiene en los rangos.** Repasé cada eslabón.

1. Modelo por punto. Todo vector de una configuración del punto 1a está en él. Revisé `barrido.factible` contra CUADRADOS_UNO_TRES, §5. Cada restricción es necesaria. El tope de ternas es el empaque máximo de triángulos en $K_m$.
2. Residuo total. Recorre todo vector con $C \ge 1$, $V_3 \ge 1$ y $\Delta \ge 0$, desde $m = 4$. La cota $\Delta \ge 0$ es necesaria: cada par de $Q \times P$ está en una sola recta. Con $m \le 3$ no hay vectores. Con $m = 3$, la recta $(1,3)$ tiene todo $P$, y no caben rectas $(2,2)$.
3. R, R′, R-es y R-ew. Tienen revisiones aparte: REVISION_TEOREMA_R, REVISION_TEOREMA_R_PRIMA y REVISION_TEOREMA_R_ES. Aquí los usé como cajas negras. R-sat es código mío desde la primera ronda.
4. Los 36. Cumplen el teorema de esta nota (§10.3).
5. Unidad de R-es, R-ew y R-sat. Es $(n - 3, 0, 0)$, del Lema 4 de TRES_MAS_UNO. REVISION_TRES_MAS_UNO lo revisó. Pide $\operatorname{rk}(Q) = 3$. Vale con $C \ge 1$. Si $Q$ estuviera en una recta, no habría rectas $(2,2)$.
6. Unidades de las bandas. $U_k$ está en la cara $F$. El Lema F la da con un punto bueno. F′ la da con $n \le 17$. En el casi lápiz vale $G_Q^0 = F$.
7. F′ con $n \le 17$. REVISION_BANDAS, §3.3, recorrió 24.505 perfiles, con certificados. Revisé sus cuatro condiciones de perfil. Las cuatro son necesarias.
8. Teorema S″. Pasa de DS″ con unidades a Stanley. No pide cota en $m$. REVISION_BANDAS, §3.4, lo revisó.

**No hallé un hueco lógico.** Hay dos dependencias de cómputo y un detalle (O22).

- El residuo total es un recorrido exhaustivo. Lo rehice con mi código en $n \in \{5, 7\}$ con $m \le 15$ y $n = 9$ con $m \le 13$. Sumé $n = 11$ y $n = 13$ con $m \le 8$, y el exceso de $(11, 11)$ (§9.3). Quedan 31 vectores, todos de los 36. Faltan $n = 11$ con $9 \le m \le 11$ y $n = 13$ con $m = 9$. Los corté tras 40 minutos cada uno. Ahí uso el residuo del coordinador.
- F′ con $n \le 17$ es un recorrido de perfiles. Usa la fórmula de BANDAS, §1, que viene de D′. REVISION_BANDAS la comprobó en 700 espacios, sin reprobar D′.
- `barrido.factible` devuelve `s.check() == z3.sat`. Un `unknown` de z3 contaría como fuera del modelo. Sin tiempo límite no debería pasar.

**El residuo que faltaba.** `ronda3_residuo.py` recorrió los rangos que la §9.2 no cubrió. Usa los mismos pasos, en el mismo orden.

| $n$ | $m$ | vectores | R | fuera del modelo | R′ | R-es o R-ew | R-sat | quedan |
|---|---|---|---|---|---|---|---|---|
| 5 | 14 | 19.569 | 19.014 | 523 | 0 | 32 | 0 | 0 |
| 5 | 15 | 25.992 | 25.262 | 710 | 20 | 0 | 0 | 0 |
| 7 | 14 | 76.636 | 75.703 | 824 | 0 | 109 | 0 | 0 |
| 7 | 15 | 101.475 | 100.064 | 1.240 | 148 | 15 | 5 | 3 |
| 9 | 12 | 113.526 | 113.108 | 418 | 0 | 0 | 0 | 0 |
| 9 | 13 | 157.080 | 154.812 | 1.677 | 256 | 301 | 21 | 13 |
| 11 | 4 | 2.926 | 2.650 | 276 | 0 | 0 | 0 | 0 |
| 11 | 5 | 7.361 | 6.550 | 807 | 0 | 4 | 0 | 0 |
| 11 | 6 | 15.400 | 15.385 | 15 | 0 | 0 | 0 | 0 |
| 11 | 7 | 28.920 | 27.585 | 1.297 | 0 | 37 | 1 | 0 |
| 11 | 8 | 49.560 | 49.075 | 416 | 0 | 69 | 0 | 0 |
| 13 | 4 | 5.814 | 5.303 | 511 | 0 | 0 | 0 | 0 |
| 13 | 5 | 14.535 | 12.984 | 1.547 | 0 | 4 | 0 | 0 |
| 13 | 6 | 30.381 | 30.363 | 18 | 0 | 0 | 0 | 0 |
| 13 | 7 | 56.897 | 54.428 | 2.435 | 0 | 34 | 0 | 0 |
| 13 | 8 | 97.461 | 96.685 | 707 | 0 | 69 | 0 | 0 |
| total | | 803.533 | 788.971 | 13.421 | 424 | 674 | 27 | 16 |

- Quedan 16 vectores. Son los tres de $(7, 15)$ y los 13 de $(9, 13)$ de la nota.
- Con la §9.2 y la §9.3 son 31. Son los 36 de la nota, menos los cinco de $(11, 11)$ con $\delta \ge 0$.
- No hay vectores nuevos. Ninguno de los que quedan tiene $m$ par.
- $(9, 13)$ tardó 3.249 s. Detuve $(11, 9)$ y $(13, 9)$ tras unos 40 minutos cada uno.

### 10.7. Tarea 6: las cotas de la §5

**La cota del modelo es correcta.** Sea $\delta = 0$ y $H = 0$. Entonces $\sum_q c_q = 2C = n\mu - (\mu - 2)$.

- Las rectas por $q$ reparten $P$. Así $2c_q + 2v_q + 3t_q \le m$, y $c_q \le \mu$.
- Los déficits $d_q = \mu - c_q \ge 0$ suman $\mu - 2$.
- La misma cuenta da $2v_q + 3t_q \le 2d_q + 1$. Con $d_q = 0$ quedan $v_q = t_q = 0$.
- La suma da $3V_3 + 2V \le 2(\mu - 2) + \#\{q : d_q \ge 1\} \le 3(\mu - 2)$.
- La igualdad pide $d_q \le 1$ y $2v_q + 3t_q = 3$ donde $d_q = 1$. Luego $V = 0$ y $V_3 = \mu - 2$.

**La cuenta con $D_T$ es correcta.** Con $G = 0$ y $k_T = k$, (B2) a (B4) dan $3V_3 + 2V + 2 - 2k \le m - 2$. Es $2k \ge 3V_3 + 2V + 4 - m$.

**La conclusión es falsa** (O23). Esa cuenta fija $G = 0$ y solo $D_T$. Otras tuplas piden menos bandas.

- La tabla de la §4 lo muestra. $(7, 13, 0, 19, 0, 4)$ y $(9, 13, 0, 25, 0, 4)$ alcanzan la cota con $\mu = 6$. Usan $k = 1 < 3/2$.
- En la cota del modelo, la tupla de $D_T$ con $G = 0$ sirve con $k = \lceil (\mu - 3)/2 \rceil$. Da una cota superior.
- (B5) da $G \le H + 1 + k_6 + k_5 + k_4 + k_2$. Con (B4) sale $3k \ge X - H - 1 - 7\delta$.
- (B1) da $G \le p - \delta - k - H$. Con (B4) sale $k \ge X + H - 5\delta - p$.
- En la cota del modelo, con $\delta = H = 0$, quedan $k \ge \lceil (\mu - 4)/3 \rceil$ y $k \ge \mu - 3 - p$.

**El modelo alcanza la cota.** La nota dice que no lo sabe. `ronda4_cotas.py`, parte B, mira $n \le 13$ y $3 \le \mu \le n - 1$. Con $\delta = H = 0$, la cuenta de la §10.5 da $2C \le n(n - 1)$. Luego $\mu \le n - 1$. Hasta la cota uso `barrido.factible`. Por encima uso mi modelo, con 60 s por vector. Ninguno quedó sin decidir.

- El máximo de $3V_3 + 2V$ es $3(\mu - 2)$ en cada caso. Lo alcanza solo $(V, V_3) = (0, \mu - 2)$.
- Excepción: $(n, \mu) = (13, 3)$. Allí $\delta = 0$ y $V_3 \ge 1$ violan $C + V + 3V_3 \le \binom{m}{2}$.

El menor $k$ en la cota, con su construcción verificada:

| $\mu$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|
| menor $k$ | 0 | 0 | 1 | 1 | 1 | 2 | 2 | 2 | 3 | 3 |
| $\lceil (\mu - 3)/2 \rceil$ | 0 | 1 | 1 | 2 | 2 | 3 | 3 | 4 | 4 | 5 |
| $n$ medidos | 5 a 11 | 5 a 13 | 7 a 13 | 7 a 13 | 9 a 13 | 9 a 13 | 11, 13 | 11, 13 | 13 | 13 |

- El menor $k$ no depende de $n$ en la tabla. Coincide con mi cota inferior en cada caso.
- Con $\mu = n - 1$, el menor $k$ es 0, 1, 2, 2 y 3 para $n = 5, 7, 9, 11, 13$. Allí $p - 1$ vale 1, 2, 3, 4 y 5.
- Con $k \ge 2$ hay nueve vectores. Mi modelo sin punto bueno es factible en cuatro. Un $k$ grande no fuerza un punto bueno en el modelo.

### 10.8. Tarea 7: barrido sin el modelo

`ronda4_barrido.py` recorre $n \in \{5, 7, 9\}$ y $m \in \{7, 9, 11, 13\}$. Después lo extendí a $m \in \{15, 17\}$ con $n \in \{5, 7\}$, y a $m = 15$ con $n = 9$. Toma todo vector con $V_3 \ge 1$, $\delta \le p$ y $\Delta \ge 0$. Incluye $\delta < 0$. No usa el modelo por punto para elegir. Busca el menor $k$ en $0, \dots, p - 1$. Arma y verifica toda tupla de ese $k$, con los seis controles de la §10.3.

| $n$ | $m$ | vectores | $k = 0$ | $k = 1$ | $k = 2$ | sin $k$ | sin $k$, en el modelo | cuadrículas |
|---|---|---|---|---|---|---|---|---|
| 5 | 7 | 89 | 30 | 0 | 0 | 59 | 37 | 99 |
| 5 | 9 | 136 | 47 | 0 | 0 | 89 | 44 | 177 |
| 5 | 11 | 200 | 67 | 6 | 0 | 127 | 22 | 300 |
| 5 | 13 | 284 | 93 | 12 | 0 | 179 | 0 | 437 |
| 5 | 15 | 392 | 122 | 18 | 0 | 252 | 0 | 599 |
| 5 | 17 | 528 | 154 | 30 | 0 | 344 | 0 | 806 |
| 7 | 7 | 284 | 80 | 0 | 0 | 204 | 129 | 408 |
| 7 | 9 | 392 | 116 | 0 | 0 | 276 | 192 | 715 |
| 7 | 11 | 528 | 158 | 8 | 0 | 362 | 249 | 1.159 |
| 7 | 13 | 697 | 208 | 18 | 0 | 471 | 258 | 1.652 |
| 7 | 15 | 903 | 264 | 28 | 8 | 603 | 107 | 2.259 |
| 7 | 17 | 1.152 | 326 | 44 | 18 | 764 | 0 | 3.002 |
| 9 | 7 | 697 | 175 | 0 | 0 | 522 | 272 | 1.305 |
| 9 | 9 | 903 | 240 | 0 | 0 | 663 | 458 | 2.260 |
| 9 | 11 | 1.152 | 315 | 10 | 0 | 827 | 596 | 3.590 |
| 9 | 13 | 1.449 | 400 | 25 | 0 | 1.024 | 732 | 5.053 |
| 9 | 15 | 1.800 | 495 | 40 | 10 | 1.255 | 884 | 6.834 |
| total | | 11.586 | 3.290 | 239 | 36 | 8.021 | 3.980 | 30.655 |

- "Cuadrículas" cuenta las tuplas del menor $k$. Todas pasan los seis controles. La caja negra no rechaza ninguna.
- Con $m \le 13$ ningún vector pide $k \ge 2$. Los de $k = 2$ tienen $m \ge 15$: 26 con $n = 7$ y 10 con $n = 9$.
- En los 3.565 vectores con $k$, el menor $k$ iguala mi cota inferior. Es $\max(0, -\delta, \lceil (X - H - 1 - 7\delta)/3 \rceil, X + H - 5\delta - p)$.
- "Sin $k$" no marca una falla. Muchos de esos vectores caen fuera del modelo por punto.
- El residuo total cubre $n \le 7$ con $m \le 15$ y $n = 9$ con $m \le 13$. Allí R, R′, R-es o R-ew cubren los "sin $k$" del modelo. El residuo no deja otros vectores que los 36.
- Al final comparé con `segmentos/rsat_bandas_barrido_*.log`. Las 17 celdas comunes coinciden en $k = 0$, $k = 1$, $k = 2$ y sin $k$.

### 10.9. Observaciones

**O18 (menor, alcance).** El teorema vale con $m = 5$.

- La nota pide $m \ge 7$ por el $D_6$. Con $m = 5$, la nota pide que ningún par con banda sea un $D_6$.
- Eso pasa siempre. Con $m = 5$, (B3) y (B4) dan $k_5 + k_4 + k_2 \ge k$.
- En el orden de TEOREMA_R_SAT, §4, un par lleno sigue a cada $D_6$. Luego al último $D_6$ lo siguen al menos $k + 1$ pares.
- Los pares con banda en modo 1 tienen a lo sumo $k$ pares detrás. Ninguno es un $D_6$.
- Lo comprobé en 1.761 cuadrículas con $m = 5$ y $n \le 11$, sin el modelo por punto. Ninguna tiene un $D_6$ bajo banda.
- Una banda forzada sobre un $D_6$ con $m = 5$ falla siempre, como dice la nota.
- El Teorema S″ no pide cota en $m$. El corolario vale también con $m \ge 5$.

Cambio: enunciar el teorema y el corolario con $m \ge 5$. Reemplazar la frase de $m = 5$ por esta cuenta.

**O19 (menor, redacción).** "Todas las soluciones tienen $c_F = 1$ y $v_F = \mu - 2$" vale solo para la tabla.

- En 14 de los 36, el menor $k$ admite además tuplas con $(c_F, v_F) = (0, \mu - 1)$.
- Ejemplo: $(7, 11, 0, 16, 0, 3)$ tiene siete tuplas con $k = 1$. Tres dan $(0, 4)$.
- Esas tuplas llenan $m - 3$ celdas de la columna libre, no $m - 2$. Cada una pasó mis controles.

Cambio: escribir "las soluciones de la tabla tienen $c_F = 1$ y $v_F = \mu - 2$".

**O20 (sugerencia, alcance de DS″).** El modo 1 admite un pie $(w, w)$ en $L_{j+1}$.

- La banda del par $j$ pide que la fila $m - 2$ de $L_{j+1}$ no sea $0$. Si no, falla la monotonía horizontal.
- Con $L_{j+1}$ terminada en $S$ y $H$, el pie es $(w, w)$. La $w + a$ de la banda salta $a$ sobre la $w$.
- La $w$ de la banda enfrenta una $w$, como en el modo 1. La cubre la unidad $2j + 1$.
- Mi verificador y la caja negra aceptan dos tableros así (§10.4). DS″ no los describe.
- El Teorema R-sat con bandas no lo necesita: sus bloques terminan en $S$.

Cambio: en BANDAS, §4, admitir el pie $(w, w)$ de $L_{j+1}$ en el modo 1. La prueba del Teorema S″ debe cubrir ese pie.

**O21 (sugerencia).** La cuenta del punto bueno rinde más.

- Da $g \ge C + H - n(n - 3)/2$ puntos buenos. En $(7, 15, 0, 21, 0, 7)$ todo punto es bueno.
- Con el modelo por punto, 15 de los 36 fuerzan un punto bueno. La suma sola da 10.
- Para la §6, "Puntos buenos forzados": un $k$ grande no lo fuerza en el modelo. Ejemplo: $(11, 17, 0, 41, 0, 6)$ pide $k = 2$ y admite $Q$ sin punto bueno.

Cambio: escribir la cota de $g$ en la §4. Sumar el dato del modelo a la §6.

**O22 (menor, alcance).** La consecuencia en los rangos descansa en dos cómputos exhaustivos.

- El residuo total del coordinador. Lo rehice salvo en $n = 11$ con $9 \le m \le 11$ y $n = 13$ con $m = 9$.
- La comprobación de F′ con $n \le 17$. Usa la fórmula de BANDAS, §1, que viene de D′.
- "Sin hipótesis extra" es correcto. No dice que la prueba incluye esos dos recorridos.
- `barrido.factible` trata un `unknown` de z3 como fuera del modelo. Conviene que falle en ese caso.

Cambio: escribir "por cómputo exhaustivo" en la consecuencia. Citar los registros del residuo total y REVISION_BANDAS, §3.3.

**O23 (moderada, enunciados).** La §5 deduce mal el $k$ necesario.

- La cuenta $2k \ge 3V_3 + 2V + 4 - m$ fija $G = 0$ y solo $D_T$. Da un $k$ suficiente, no necesario.
- La propia tabla de la §4 la contradice: $(7, 13, 0, 19, 0, 4)$ alcanza la cota con $\mu = 6$ y usa $k = 1$.
- Necesario, con $\delta = H = 0$: $3k \ge 3V_3 + 2V + 3 - m$ y $k \ge 3V_3 + 2V + 3 - 2\mu - p$.
- En la cota del modelo: $\max(\lceil (\mu - 4)/3 \rceil, \mu - 3 - p) \le k \le \lceil (\mu - 3)/2 \rceil$.
- El modelo alcanza la cota con $n \le 13$ y $3 \le \mu \le n - 1$, salvo $(13, 3)$. El menor $k$ iguala la cota inferior.
- Con $\mu = n - 1$ y $n = 13$, el menor $k$ es 3. No se acerca a $p - 1 = 5$.

Cambio: reescribir "Cuántas bandas" de la §5 con las dos cotas. Borrar "No sabemos si el modelo alcanza la cota". En la §6, cambiar "$(\mu - 3)/2$" por "entre $(\mu - 4)/3$ y $(\mu - 3)/2$".

**O24 (menor, redacción).** El saldo de dos celdas por banda pide un $Z_0$ libre.

- La banda suma 4 a la demanda de (B4). El nuevo $D_T$ aporta 6. El saldo es 2.
- Si no queda $Z_0$, (B1) obliga a bajar $G$ en 1. El saldo cae a 1.
- El $D_T$ toma además dos ternas. Pide $c_F \ge 2$ antes de la banda.
- Pasa en $(7, 15, 0, 21, 0, 7)$. Con $k = 0$ la mejor tupla tiene $G = 2$ y $Z = 0$. Falta 2 en (S4).
- Con $k = 1$ falta 1, y con $k = 2$ alcanza. Por eso pide $k = 2$.

Cambio: en la §5, pedir $Z \ge 1$ y $c_F \ge 2$ para el saldo de dos celdas. Si no, es menor.

### 10.10. Qué cambiaría

1. Enunciar el teorema con $m \ge 5$. Explicar por qué el $D_6$ nunca queda bajo banda (O18).
2. Restringir la frase sobre $c_F$ y $v_F$ a la tabla (O19).
3. Ampliar el modo 1 de BANDAS, §4, al pie $(w, w)$ (O20).
4. Escribir la cota $g \ge C + H - n(n - 3)/2$ y el dato del modelo (O21).
5. Decir que la consecuencia descansa en el residuo total y en F′ con $n \le 17$ (O22).
6. Reescribir "Cuántas bandas" de la §5 con las cotas correctas (O23).
7. Precisar el saldo de dos celdas por banda (O24).

Ninguno de estos cambios toca la validez del teorema ni del corolario.

### 10.11. Archivos y reproducción

No cambié `nucleo.py` ni los programas de rondas anteriores.

Programas nuevos:

| programa | uso |
|---|---|
| `ronda4_bandas.py` | biblioteca de bandas y control de DS″; tareas 1 y 2: los 36 vectores |
| `ronda4_negativos.py` | tareas 1 y 3: el caso $m = 5$ y los controles negativos |
| `ronda4_cotas.py` | tareas 4 y 6: punto bueno forzado y cota del modelo |
| `ronda4_barrido.py` | tarea 7: menor $k$ sin el modelo por punto |

Registros nuevos:

- tareas 1 y 2: `ronda4_36.log`;
- tareas 1 y 3: `ronda4_negativos.log`;
- tareas 4 y 6: `ronda4_cotas.log`;
- tarea 5: `ronda4_residuo_n5.log`, `ronda4_residuo_n7.log`, `ronda4_residuo_n9.log`, `ronda4_residuo_n11.log` y `ronda4_residuo_n13.log`;
- tarea 7: `ronda4_barrido_n5.log`, `ronda4_barrido_n7.log` y `ronda4_barrido_n9.log`;
- tarea 7, con $m \ge 15$: `ronda4_barrido_n5_m15.log`, `ronda4_barrido_n7_m15.log`, `ronda4_barrido_n7_m17.log` y `ronda4_barrido_n9_m15.log`.

Quité de los registros las líneas de la cola.

```bash
cd revision_r_sat
python3 ronda4_bandas.py > ronda4_36.log                # tareas 1 y 2
python3 ronda4_negativos.py > ronda4_negativos.log      # tareas 1 y 3
python3 ronda4_cotas.py > ronda4_cotas.log              # tareas 4 y 6
python3 ronda3_residuo.py 5 14 15 > ronda4_residuo_n5.log     # tarea 5; igual con n = 7
python3 ronda3_residuo.py 9 12 13 > ronda4_residuo_n9.log
python3 ronda3_residuo.py 11 4 11 > ronda4_residuo_n11.log    # detenido en m = 9
python3 ronda3_residuo.py 13 4 9 > ronda4_residuo_n13.log     # detenido en m = 9
python3 ronda4_barrido.py 5 7 13 > ronda4_barrido_n5.log      # tarea 7; igual con 7 y 9
python3 ronda4_barrido.py 5 15 17 > ronda4_barrido_n5_m15.log
python3 ronda4_barrido.py 7 15 15 > ronda4_barrido_n7_m15.log
python3 ronda4_barrido.py 7 17 17 > ronda4_barrido_n7_m17.log
python3 ronda4_barrido.py 9 15 17 > ronda4_barrido_n9_m15.log  # detenido en m = 17
```

Corrí fuera de la cola, con prioridad baja, cuatro trabajos. Son los 36, los controles, las cotas y el barrido con $m \le 13$. El residuo y el barrido con $m \ge 15$ pasaron por la cola de la Mac. Detuve a mano tres corridas por tiempo. Cada registro lo dice al final.
