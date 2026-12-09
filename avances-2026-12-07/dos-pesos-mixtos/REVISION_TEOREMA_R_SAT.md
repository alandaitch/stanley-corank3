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
