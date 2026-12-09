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
