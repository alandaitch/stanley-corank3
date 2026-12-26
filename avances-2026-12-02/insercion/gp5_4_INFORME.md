# Clase gp5 4: cuadrángulo tipo Fano más un punto privado

Fecha: 4 de diciembre de 2026.
Trabajo de una IA. Ningún humano revisó este texto.
Carpeta: `avances-2026-12-02/insercion/`. Programas: `gp5_4_ag_*.py`.

## 0. Estados

Leé esta tabla primero. Separa lo probado de lo que solo tiene evidencia.

| # | Enunciado | Estado |
|---|---|---|
| L0 | Lema 0: los puntos ausentes se tratan como peso 0 | **Probado** (§3.1) |
| QF | Lema QF: pila de 4 etapas del cuadrángulo tipo Fano, con condiciones `Y ≤ Z ≤ Y + a(b)` y `Z ≤ a(c)` | **Probado** (§3.2) |
| EU | Lema EU: `e` último, sobre cualquier pila (P1) de `N'` | **Probado** (§3.3) |
| EP | Lema EP: `e` primero (relevo), con cada `h_i` justo después de la clase de `r_i` | **Probado** (§3.4) |
| G | Teorema G: gp5 4 tiene pila (P1) en 1 eje si un rótulo cumple QF y además vale (U), (T), (P) o (P') | **Probado** (§3.5). Control: 2.000 instancias, 0 fallas |
| G1 | Corolario: si `a(e) ≤ μ` y a lo sumo un punto de Fano pesa `≥ μ`, hay pila | **Probado** (§3.6) |
| EV | gp5 4 siempre tiene pila (P1) en 1 eje | **Falso como regla** (nota del coordinador, 4 de diciembre). La evidencia de §4 es cierta para su muestra: 3.449 instancias, 0 sin pila. Con pesos de `L` muy pesados y separados hay instancias sin pila (P1): ver `avances-2026-12-04/w2-fichas/RESULTADO.md` §2.3 |
| AB | Pesos sin cubrir por el Teorema G (cerca del 13 % de las instancias al azar) | **Abierto** (§5) |

Lectura corta.
- La clase entera no quedó probada.
- Probé una familia de construcciones explícitas. Cubren cerca del 87 % de las instancias al azar.
- La búsqueda exhaustiva halló pila (P1) en 1 eje en todas las instancias probadas.
- Eso incluye 300 instancias donde el cuadrángulo solo **no** tiene pila (P1) en 1 eje. Ahí `e` ayuda.
- No hizo falta ningún certificado en 3 ejes en las instancias probadas. No probé ninguna construcción W2 con `e`.

---

## 1. Marco y notación

- `R = {r_1, r_2, r_3, r_4, e}`. Ningún trío de `R` es colineal.
- Puntos de Fano: `A` en `12|34`, `B` en `13|24`, `C` en `14|23`.
- `h_i` es el punto de `L` en la recta `{e, r_i}`. No está en otra recta de `R`.
- `L` tiene además puntos libres.
- `μ = mín a(r_i)`.
- "Pila" significa pila anidada en 1 eje con (P1): solo se borran puntos de `R`.
- Supongo `|L| ≥ 2` en `N`. Así cada etapa tiene rango 3 y el resto final es `L`.

Para un rótulo `(a, b, c, d)` del cuadrángulo uso:
- `X = u_ab = u_cd`, `Y = u_ad = u_bc`, `Z = u_ac = u_bd`.
- Son los tres puntos de Fano. La igualdad viene de la estructura tipo Fano.
- `S` es la lista de los demás puntos de `L`, sin los `h_i`, en un orden fijo.

Un dato del marco: en el tipo Fano el Subcaso 2b de L4 es vacío.
Un punto de Fano está en dos aristas opuestas. Dos puntos de Fano distintos nunca están en aristas opuestas entre sí.

---

## 2. Programas

| Programa | Qué hace |
|---|---|
| `gp5_4_ag_lib.py` | Geometría, vector `h` por la fórmula del enunciado, Lema 4, construcción de `Γ` en 1 y 3 ejes (Teorema 1'), chequeo de ideal, pureza y conteo |
| `gp5_4_ag_buscar.py` | Búsqueda exhaustiva de pilas (P1) en 1 eje. Es exacta: si no halla, no hay |
| `gp5_4_ag_w2.py` | Búsqueda exhaustiva de certificados W2. Verifica `Γ` de cada hallazgo |
| `gp5_4_ag_constr.py` | Construcciones QF, U, T, P, P' |
| `gp5_4_ag_test_constr.py` | Prueba las construcciones con sus hipótesis |
| `gp5_4_ag_contraejemplos.py` | Rechequea los contraejemplos de §6 |
| `gp5_4_ag_sondeo2.py`, `gp5_4_ag_duros.py`, `gp5_4_ag_segundo.py`, `gp5_4_ag_patrones.py`, `gp5_4_ag_cuad.py`, `gp5_4_ag_libre.py`, `gp5_4_ag_huecos.py`, `gp5_4_ag_sondeo.py` | Sondeos (§4) |
| `gp5_4_ag_rango.py`, `gp5_4_ag_w2sondeo.py`, `gp5_4_ag_w2duros.py` | Escritos, sin corrida completa. No aportan datos a este informe |

Controles del verificador.
- El conteo por grado de `Γ` coincide con la fórmula de `h` en todas las pilas halladas que chequeé.
- Controles negativos: al permutar clases de una etapa, el Lema 4 falla y el chequeo de `Γ` también falla.
- El buscador W2 halló un certificado para el cuadrángulo duro de §6 (C1). Su `Γ` pasó el chequeo completo.

Los programas de búsqueda y de construcción los escribí yo. Que coincidan entre sí no es un control independiente.

---

## 3. Probado

### 3.1 Lema 0 (puntos ausentes)

Escribo las etapas con todos los puntos marcados. Un punto ausente pesa 0. Una clase vacía se borra.

**Lema 0.** Sean dos etapas seguidas escritas así, con ventana `a(j')`.
Suponé que cada corte formal `l'` de la segunda que sea un corte real tiene un corte formal `l` de la primera con `l' ≤ l ≤ l' + a(j')`.
Entonces las etapas reales cumplen el Lema 4.

*Prueba.* Un corte real de la segunda es un valor formal. Su pareja `l` vale una suma de clases reales.
`l ≥ l' ≥ 1`, así que `l ≠ 0`.
`l' ≤ W' − 1`, porque la última clase real pesa al menos 1. Luego `l ≤ W' − 1 + a(j') = W − 1`.
Entonces `l` no es `0` ni `W`. Es un corte real. ∎

### 3.2 Lema QF (cuadrángulo tipo Fano)

**Pila.** Para un rótulo `(a, b, c, d)` definí cuatro etapas. Cada una tiene cuatro ranuras y la lista `S` en el medio:

```
etapa a:  [{b,X}]  [{d,Y}]  S  [{c,Z}]
etapa b:  [X]      [{d,Z}]  S  [{c,Y}]
etapa c:  [{d,X}]  [Z]      S  [Y]
etapa d:  [X]      [Z]      S  [Y]
```

Bordes: `b0` (frente), `b1` (tras la ranura 1), `b2` (tras la ranura 2), `b3` (antes de la ranura 4), `b4` (final).
Se pueden insertar listas de clases libres en `b0`, `b2`, `b3` y `b4`. La misma lista en las cuatro etapas.

Las clases son correctas. En la etapa `a` las rectas por `a` son `ab ∋ X`, `ad ∋ Y`, `ac ∋ Z`.
En la etapa `b` la recta `ab` ya no tiene `a`; `bd ∋ Z`; `bc ∋ Y`. En la etapa `c`, `cd ∋ X`.

**Lema QF.** Si `a(Y) ≤ a(Z) ≤ a(Y) + a(b)` y `a(Z) ≤ a(c)`, cada transición cumple el Lema 4.
Vale también con inserciones en `b0`, `b2`, `b3` y `b4`.
No hay condición sobre `a(X)`, ni sobre `S`, ni sobre el orden entre `a(c)` y `a(d)`.

*Prueba.* Sea `β` el peso de lo insertado en `b0`. Sea `M` el peso del tramo entre `b2` y `b3`, con `S` y las inserciones.
Escribo `t` para un corte interno de un tramo común. En cada fila: corte de la etapa posterior, corte de la anterior, diferencia.

Transición `a → b`, ventana `a(b)`:
- dentro de `b0`: iguales, diferencia 0;
- `b1`: `β + X` frente a `β + b + X`. Diferencia `b`;
- `b2` y el tramo medio: `β + X + d + Z + t` frente a `β + b + X + d + Y + t`. Diferencia `b + Y − Z`. Está en `[0, b]` por hipótesis;
- `b4` y lo insertado ahí: `β + X + d + Z + M + c + Y + t` frente a `β + b + X + d + Y + M + c + Z + t`. Diferencia `b`.

Transición `b → c`, ventana `a(c)`:
- dentro de `b0`: 0;
- `b1` de `c` frente a `b2` de `b`: `β + d + X` frente a `β + X + d + Z`. Diferencia `Z ≤ c`;
- `b2` y el tramo medio: `β + d + X + Z + t` frente a `β + X + d + Z + t`. Diferencia 0;
- `b4` y después: `β + d + X + Z + M + Y + t` frente a `β + X + d + Z + M + c + Y + t`. Diferencia `c`.

Transición `c → d`, ventana `a(d)`:
- dentro de `b0`: 0;
- cada corte de `d` desde `b1`, frente al mismo borde de `c`: diferencia `d`.

El Lema 0 cubre los puntos ausentes. ∎

**Observación (borde `b1`).** En `b → c` el corte `b1` de `c` usa el corte `b2` de `b`.
Un libre `v` insertado en `b1` de las dos etapas exige `a(d) ≤ a(v) ≤ a(d) + a(c)` o `a(v) + a(Z) ≤ a(c)`.
Ver la cuenta en §3.5 (P) y el contraejemplo C4 de §6.

**Corolario QF1.** Si a lo sumo un punto de Fano pesa `≥ μ`, el Lema QF vale para algún rótulo.
*Prueba.* Tomá como `X` el punto pesado (o cualquiera). Los otros dos pesan `< μ`.
Elegí `c` y `d` para que `a(Y) ≤ a(Z)`. Entonces `a(Z) − a(Y) < μ ≤ a(b)` y `a(Z) < μ ≤ a(c)`. ∎

QF1 cubre el Subcaso 2a de L4 en el tipo Fano. Además admite puntos libres pesados en cualquier cantidad.
QF no pide que `S` sea liviano. En el tipo Fano mejora al Lema Q-R.

### 3.3 Lema EU (`e` último)

Sea `N' = N ∖ ({e} ∪ {h_1, …, h_4})`. Sea `(s_1, π'_1), …, (s_4, π'_4)` una sucesión de órdenes de las clases de `N'` que cumple el Lema 4 (como sucesiones formales).

**Construcción.** Sea `B = (h_{s_1}, h_{s_2}, h_{s_3}, h_{s_4})`.
- Etapa `s_i` de `N` (`i ≤ 4`): `B` al frente, con `e` unido a `h_{s_i}`. Después `π'_i`.
- Etapa `e`: `B` sin `e`, después `π'_4`.

Las clases son las de `N`. En la etapa `s_i` la recta `{e, s_i}` da `{e, h_{s_i}}`. Cada otro `h_j` está en una recta de dos puntos con `s_i`. En la etapa `e`, todo `L` va en clases sueltas.

**Lema EU.** Si `a(e) ≤ a(s_i)` para `i = 2, 3, 4`, la construcción es una pila de `N`.

*Prueba.* Sea `P_k` la suma de los primeros `k` elementos de `B`, sin `e`.
En la etapa `s_i` el corte tras la posición `k` de `B` vale `P_k + a(e)[k ≥ i]`. Después del bloque, cada corte vale `P_4 + a(e) + l`, con `l` corte de `π'_i`.
- `s_i → s_{i+1}`, ventana `a(s_{i+1})`. En `B`: `P_k + a(e)[k ≥ i+1]` frente a `P_k + a(e)[k ≥ i]`. Diferencia `a(e)[k = i] ≤ a(s_{i+1})`. Después del bloque: la diferencia de `N'`.
- `s_4 → e`, ventana `a(e)`. En `B`: diferencia `a(e)[k = 4]`. Después: `P_4 + l` frente a `P_4 + a(e) + l`. Diferencia `a(e)`.
El Lema 0 cubre los `h` ausentes. Si `h_{s_i}` falta, la clase es `{e}` y el valor existe. ∎

EU sirve con cualquier pila de `N'`, no solo con QF.

### 3.4 Lema EP (`e` primero, relevo)

Sea `s` un punto del cuadrángulo con `a(s) ≥ a(r)` para todo `r` del cuadrángulo.
En `N ∖ e` los `h_i` son libres. Sea una pila de `N ∖ e` que empieza por `s`, con `h_s` al frente de todas las etapas.
Suponé que, en la etapa `s`, cada `h_r` (`r ≠ s`) está **justo después** de la clase `{r} ∪ X_r` de `r`. `X_r` es el punto de `L` en la recta `rs`, o vacío.

**Construcción de `π_e`.** Empezá con `{s, h_s}`. Seguí el orden de la etapa `s`. Cambiá cada par `({r} ∪ X_r, {h_r})` por `(X_r, {r, h_r})`. Dejá igual lo demás.

**Lema EP.** `(e, π_e)` seguida de la pila de `N ∖ e` es una pila de `N`.

*Prueba.* Las clases de `π_e` son las de `N` en `e`: `{r, h_r}` por cada recta `{e, r}`, y sueltos los demás puntos de `L`.
Corte de la etapa `s` fuera de un par: el prefijo de `π_e` tiene los mismos puntos más `s`. Diferencia `a(s)`.
Corte dentro de un par: `b + a(r) + a(X_r)` frente a `a(s) + b + a(X_r)`. Diferencia `a(s) − a(r) ∈ [0, a(s)]`.
El corte `a(h_s)` frente a `a(s) + a(h_s)`: diferencia `a(s)`. ∎

**Variante EP'.** Invertí todos los órdenes. El Lema 4 es simétrico por inversión: `l ↦ W − l`.
Queda: `h_s` al final de todas las etapas; `π_e` termina en `{s, h_s}`; cada `h_r` va **justo antes** de la clase de `r`; el par `({h_r}, {r} ∪ X_r)` pasa a `({r, h_r}, X_r)`.

**Corrección a la cuenta previa del enunciado.** La cuenta "si cada `h_i` va junto a la clase de `r_i`, alcanza con `a(r_i) ≤ a(j_1)`" vale con `h_i` justo **después** de la clase (y `h_{j_1}` al frente), o con la versión invertida.
Con `h_i` justo antes de la clase y `h_{j_1}` al frente es falsa: el corte `b + a(h_i)` queda sin pareja. Contraejemplo C3 de §6.

### 3.5 Teorema G

**Teorema G.** Sea `N` de la clase gp5 4 con `|L| ≥ 2`. Suponé que un rótulo `(a, b, c, d)` cumple QF: `a(Y) ≤ a(Z) ≤ a(Y) + a(b)` y `a(Z) ≤ a(c)`.
Si además vale una de estas condiciones, `N` tiene pila (P1) en 1 eje.
- (U) `a(e) ≤ mín(a(b), a(c), a(d))`.
- (T) `a(d) ≤ a(e) ≤ mín(a(b), a(c))`.
- (P) `a(a) ≥ a(b), a(c), a(d)`, y `h_b` cumple: `a(h_b) = 0`, o `a(d) ≤ a(h_b) ≤ a(d) + a(c)`, o `a(h_b) + a(Z) ≤ a(c)`.
- (P') `a(a) ≥ a(b), a(c), a(d)`, y `h_d` cumple lo mismo que `h_b` en (P).

**(U).** Orden de borrado `a, b, c, d, e`. Lema EU sobre la pila QF de `N'`. Las hipótesis de EU son (U).

**(T).** Orden de borrado `a, b, c, e, d`.
- Etapa `s_i` (`i = 1, 2, 3`): `[h_a, h_b, h_c, h_d]` al frente, con `e` unido a `h_{s_i}`. Después, la etapa QF.
- Etapa `e`: `[h_a, h_b, h_c, {d, h_d}, X, Z, S, Y]`.
- Etapa `d`: `[h_a, h_b, h_c, h_d, X, Z, S, Y]`.

Sea `β_3 = a(h_a) + a(h_b) + a(h_c)`.
- `a → b` y `b → c`: en el bloque, diferencias `a(e)[k = i]`. Piden `a(e) ≤ a(b)` y `a(e) ≤ a(c)`. Después del bloque: Lema QF, con todo desplazado igual.
- `c → e`, ventana `a(e)`. Etapa `e` frente a etapa `c`:
  - `a(h_a)` y `a(h_a) + a(h_b)`: iguales, diferencia 0;
  - `β_3` frente a `β_3 + e`: diferencia `e`;
  - `β_3 + d + h_d` frente a `β_3 + e + h_d`: diferencia `e − d ∈ [0, e]`, por `a(d) ≤ a(e)`;
  - `β_3 + d + h_d + X` y los siguientes, frente a los de `c` (`β_3 + e + h_d + d + X`, …): diferencia `e`.
- `e → d`, ventana `a(d)`. Etapa `d` frente a etapa `e`: `a(h_a)`, `a(h_a) + a(h_b)` y `β_3` iguales; desde `β_3 + h_d` la diferencia es `d`. ∎

**(P).** Orden de borrado `e, a, b, c, d`.
- Pila de `N ∖ e`: la QF con `h_a` en `b0`, `h_b` en `b1`, `h_d` en `b2`, `h_c` en `b4`.
- `π_e = [{a, h_a}, X, {b, h_b}, Y, {d, h_d}, S, Z, {c, h_c}]`.

Prueba por transición.
- `e → a`: es el Lema EP. En la etapa `a`, `h_b`, `h_d` y `h_c` van justo después de `{b,X}`, `{d,Y}` y `{c,Z}`. `h_a` va al frente. `a` es el más pesado.
- `a → b`: Lema QF con inserciones en `b0`, `b2`, `b4`. El libre `h_b` en `b1` de las dos etapas da la diferencia `b` (tramo a tramo), como el corte `b1`.
- `b → c`, ventana `a(c)`. Etapa `c`: `[h_a, {d,X}, h_b, Z, h_d, S, Y, h_c]`. Etapa `b`: `[h_a, X, h_b, {d,Z}, h_d, S, {c,Y}, h_c]`.
  - `h_a`: diferencia 0;
  - `h_a + d + X` necesita `h_a + X + h_b` (pide `d ≤ h_b ≤ d + c`) o `h_a + X + h_b + d + Z` (pide `h_b + Z ≤ c`). Si `h_b` falta, el segundo da `Z ≤ c`;
  - `h_a + d + X + h_b` frente a `h_a + X + h_b + d + Z`: diferencia `Z ≤ c`;
  - siguientes hasta antes de `Y`: diferencia 0; desde `Y`: diferencia `c`.
- `c → d`: cada corte de `d` desde `b1` frente al mismo borde de `c`: diferencia `d`. ∎

**(P').** Es (P) invertido: `h_b` en `b0`, `h_d` en `b1`, `h_c` en `b3`, `h_a` en `b4`.
`π_e = [{b, h_b}, X, {d, h_d}, Y, S, {c, h_c}, Z, {a, h_a}]`.
`e → a` es el Lema EP'. Las demás transiciones son las de (P) con `h_d` en el papel de `h_b` en `b1`. ∎

**Control.** `gp5_4_ag_test_constr.py 7 2000 10`: 2.000 instancias al azar, 24 rótulos cada una.
- Instancias con la hipótesis en algún rótulo: QF solo 1.356; (P) 1.047; (P') 1.108; (U) 696; (T) 688.
- Cada vez que valía la hipótesis, la pila pasó el Lema 4. 0 fallas.
- Chequeo completo de `Γ` (ideal, pureza, conteo contra la fórmula de `h`): 100 pilas por modo, todas bien.
- Cobertura: 1.740 de 2.000 instancias tienen alguna construcción válida.
- Otra corrida (semilla 4, 800 instancias): 696 cubiertas.

### 3.6 Corolarios

**Corolario G1.** Si `a(e) ≤ μ` y QF vale para algún rótulo, `N` tiene pila. En particular, si `a(e) ≤ μ` y a lo sumo un punto de Fano pesa `≥ μ`.
*Prueba.* (U) vale con cualquier rótulo, porque `a(e) ≤ μ`. Para la segunda parte, QF1. ∎

**Corolario G2.** Si QF vale con un rótulo `(a, b, c, d)` y `a(d) ≤ a(e) ≤ mín(a(b), a(c))`, hay pila. Es (T).

---

## 4. Solo evidencia

Todas las búsquedas son exhaustivas para pilas (P1) en 1 eje, con `|L| ≤ 7`.

| Sondeo | Instancias | Sin pila (P1) en 1 eje |
|---|---|---|
| `gp5_4_ag_sondeo2.py` (azar y "duro": `L` pesado), `|L| ≤ 6` | 3.040 | 0 |
| `gp5_4_ag_duros.py`: cuadrángulo **sin** pila en 1 eje, más `e` y `h_i` al azar | 300 | 0 |
| `gp5_4_ag_patrones.py`, `gp5_4_ag_sondeo.py`, pruebas sueltas | 86 | 0 |
| `gp5_4_ag_huecos.py`: instancias no cubiertas por el Teorema G, buscadas | 23 | 0 |
| Total | 3.449 | 0 |

`gp5_4_ag_segundo.py` (120 bases duras) solo probó órdenes restringidos. No entra en el total.

Datos de forma.
- El orden de borrado "`e` primero, el más pesado del cuadrángulo segundo" sirvió en 3.039 de 3.040 instancias de `sondeo2`. Falló en una: C2 de §6.
- En las 300 bases duras, `e` nunca fue primero en la pila hallada. Posición de `e`: segunda 69, tercera 124, cuarta 38, quinta 69.
- En bases duras, "`x`, luego `e`, luego el resto decreciente" sirvió para algún `x` en 108 de 120. El `x` más pesado sirvió en 106. Los 12 fallos tienen `a(e)` chico (`1` a `4`).
- En los ejemplos que miré con `a(e)` chico, la pila borra `e` al final y la clase `{e}` cambia de lugar entre etapas. No va al frente como en EU.

Sobre el cuadrángulo solo (sin `e`).
- Sin pila (P1) en 1 eje: 3 de 2.000 y 4 de 4.000 instancias al azar. 14 de 400 con `A, B, C` pesados y sin libres.
- Con un punto libre: 4 de 400 siguen sin pila.
- Ahí L4 usa W2. Con `e` agregado, siempre apareció pila en 1 eje.

---

## 5. Abierto

El Teorema G no cubre cerca del 13 % de las instancias al azar (260 de 2.000).
`gp5_4_ag_huecos.py` (250 instancias, 42 sin cubrir) las clasifica.
- 31 de 42: ningún rótulo cumple QF. Pasa con `A, B, C` pesados, o con un punto de Fano ausente y los otros pesados.
- 11 de 42: QF vale, pero `a(e)` supera a tres o cuatro puntos del cuadrángulo, y fallan las condiciones de `h_b` y `h_d` en (P) y (P').
- Las 23 que busqué (con `|L| ≤ 6`) tienen pila. Las otras 19 tienen `|L| > 6` y no las busqué.

Por qué se traba.
1. **QF imposible.** Hacen falta otras plantillas del cuadrángulo. Hallé por búsqueda varias (§7), cada una con su región. No probé que cubran todo.
   En los cuadrángulos sin ninguna pila, `e` es imprescindible. Las pilas halladas usan la etapa de `e` como relevo: al borrar `e` con los `h` ausentes, los `r_i` quedan sueltos y se separan de los puntos de Fano. No tengo una construcción general.
2. **`e` pesado, `h_b` y `h_d` pesados.** El borde `b1` de QF no admite un libre pesado (C4). INS en posición 1 o 2 no se traslada: la transición `b → c` de QF no cumple `(F)` en ningún orden común (`D` negativo en el segmento `{X}`). Ver C5.
3. **3 ejes.** No probé W2 con `e`. Al agregar `e` en la pila interna `Γ''` con INS, el bloque de los `h` cambia la primera o la última clase de `Γ''`. Eso estropea `(W2-x)` o `(W2-z)`. El sondeo `gp5_4_ag_w2duros.py` (W2 con `e` en bases duras) no terminó en 25 minutos; lo corté sin resultados.

Lo que falta para cerrar la clase con el método de este informe:
- una o dos plantillas más del cuadrángulo para la región "QF imposible", con su inserción de `e`;
- una inserción de `e` pesado cuando `h_b` y `h_d` son pesados;
- una prueba de que las regiones cubren todos los pesos. Esto último es lo más difícil: son desigualdades lineales en 12 pesos.

---

## 6. Contraejemplos

Todos se rechequean con `gp5_4_ag_contraejemplos.py` (búsqueda exhaustiva o Lema 4 directo).

- **C1. El cuadrángulo solo puede no tener pila (P1) en 1 eje.** `a(r) = (6, 3, 2, 1)`, `A = 5`, `B = 19`, `C = 12`, sin libres.
  Entonces "insertar `e` en una pila en 1 eje del cuadrángulo" no puede cubrir todo. Con `e` de peso 1, 4 o 20 (sin `h`), `N` sí tiene pila. Su `Γ` pasa el chequeo completo.
- **C2. "e primero y el más pesado segundo" falla.** `a(r_1..r_4) = (1, 2, 4, 8)`, `e = 3`, `A = 9`, `B = 17`, `C = 4`, `h_4 = 4`.
  Ningún orden de clases sirve con `σ = (e, r_4, ·, ·, ·)`. Sí sirve `σ = (r_1, r_4, r_3, r_2, e)`.
- **C3. Relevo con `h_b` antes de la clase.** Rótulo `(r_4, r_3, r_1, r_2)`, `a(r) = (4, 7, 1, 9)`, `e = 4`, `A = 30`, `h_1 = 8`, `h_2 = 9`, `h_3 = 36`, un libre de peso 6.
  Con `h_b = h_3` antes de `{r_3, A}`, falla el Lema 4 en `e → a`, corte 36.
- **C4. Borde `b1` inseguro.** Rótulo `(r_1, r_2, r_3, r_4)`, `a(r) = (9, 5, 4, 1)`, `A = 7`, `B = 3`, `C = 2`, libre de peso 20.
  QF vale. Con el libre al final, la pila sirve. Con el libre en `b1`, falla el Lema 4 en `b → c`, corte 8.
- **C5. Un punto libre no rescata al cuadrángulo.** `a(r) = (6, 5, 2, 1)`, `A = 8`, `B = 25`, `C = 16`, libre de peso 7. Sin pila (P1) en 1 eje.
  Un libre no reemplaza a `e`: `e` se borra y su etapa reordena las clases.
- **C6. "x, e, resto decreciente" falla.** `a(r) = (10, 7, 2, 1)`, `A = 11`, `B = 28`, `C = 29`, `e = 4`, sin `h`. Falla para los cuatro `x`. Sirve `σ = (r_1, r_2, e, r_3, r_4)`.
- **C7. INS en posición 2 sobre QF (cuenta).** Con `e` tras `b`, INS pone `h_d` justo antes del ancla `Z` en la etapa `c`.
  El corte `β + d + X` de la etapa `c` queda frente a `β + X` (chico) y `β + X + d + h_d` (sobra `h_d`). Falla si `a(h_d) > a(c)`.
  Causa: QF no es de orden común en `b → c`.

---

## 7. Notas para seguir

- Plantilla QF2, hallada por búsqueda. Rótulo `(a, b, c, d)`, con `Y = u_ad`, `Z = u_ac`:
  `[{b,X}, {d,Y}, {c,Z}]`, `[{c,Y}, X, {d,Z}]`, `[{d,X}, Y, Z]`, `[X, Y, Z]`.
  Pide `X ≤ Y + c ≤ X + b`, `X + d − c ≤ Y ≤ X + d` y `d ≤ c` (cuenta a mano, sin prueba escrita ni control).
- La etapa de `e` como relevo vale en cualquier posición: si `e` va seguido del más pesado de los vivos, el Lema EP se aplica igual a la transición `e → s`. Lo difícil es la transición anterior a `e`.
- Correr: `python3 gp5_4_ag_test_constr.py 7 2000 10` (unos 55 s), `python3 gp5_4_ag_contraejemplos.py` (menos de 1 s).
