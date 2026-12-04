# Fusiones disjuntas: informe

Fecha: 4 de diciembre de 2026.
Trabajo de una IA. Ningún humano revisó este texto.
Referencia: `RESULTADO.md` de esta carpeta. Uso sus definiciones, los Hechos 1 a 3, el Lema INS, G1 y el Lema de fichas de `H4R`.
Programas propios: `disjuntas_ag_*.py`. No leí los otros `.py` de la carpeta.

## 0. Estado

| # | Enunciado | Estado |
|---|---|---|
| LOC | Localidad: una transición depende solo de las posiciones de sus dos etapas | Probado (§2). Es inmediato |
| HF | `(NA)` solo puede fallar en un hueco fusionado. Con cuádruplas disjuntas, el único hueco fusionado posible de `Q` es `(α, β)` en los tipos 2 y 3 | Probado (§2), con los Hechos 1 y 2 |
| DES | Lema de desdoble: fusionar dos posiciones que actúan en transiciones disjuntas | Probado (§2) |
| R1 | Inserción de una cuádrupla, caso no adyacente | Probado (§4), con DES e INS |
| R2 | Inserción de una cuádrupla, caso adyacente | Probado (§5), transición por transición |
| D | **Teorema D**: la conjetura de fusiones disjuntas, para todo `m`, todo peso `≥ 0` y cualquier cantidad de privados | Probado (§6), con G1, INS, R1 y R2 |
| EV | Control numérico de la construcción | `3.800` instancias al azar con `m ≤ 6`, y todos los órdenes de pesos para `m = 2` sin privados (`40.320`) y para `m = 1` con 3 privados (`5.040`). `0` fallas (§7) |

Lectura corta.
- La conjetura sale. La regla es explícita (§3).
- Hay dos recetas. R1 cubre el caso común. R2 cubre el caso en que los dos puntos más pesados de la cuádrupla son consecutivos en `σ` y están en pares distintos.
- La prueba de R1 es corta: reduce a INS con un lema de desdoble. La prueba de R2 es directa y más larga.
- Nadie revisó las pruebas. Las pruebas numéricas usan mis propios verificadores.

---

## 1. Enunciado

**Configuración.** `R` está en posición general. Hay `m ≥ 1` fusiones de dos rectas. La fusión `i` usa la cuádrupla `Q_i`: rectas `{p_i, q_i}` y `{r_i, s_i}` con posición común `A_i`. Las cuádruplas son disjuntas dos a dos. Todas las demás rectas tienen posición propia. Los puntos fuera de las cuádruplas son privados.

**Teorema D.** Para todo vector de pesos `≥ 0` hay una fila `(σ, ω)` insertable de la forma "primer punto libre, resto en peso decreciente".
Con el Lema de fichas de `H4R`, `(N, a)` admite una pila anidada en 1 eje con `(P1)`, para todo `|R|`, todo `|L|` y todo peso `≥ 0`.

**Primer punto.** Elegí una cuádrupla base `Q_0`. Sea `q` su punto más pesado. El primer punto es la pareja de `q`.

---

## 2. Herramientas

Notación.
- `x ≺ y` significa "`x` va antes que `y` en `σ`".
- La recta `{x, y}` con `x ≺ y` tiene su ficha `y` en la etapa `x`. Digo que `pos(x, y)` es una posición **de la etapa `x`**.
- En una transición `s → s'` (consecutivos en `σ`), las posiciones **relevantes** son las de la etapa `s` y las de la etapa `s'`.
- Una posición privada es de una sola etapa. La posición `A_i` es de dos etapas: la del punto de cada par que va antes en `σ`.

**Lema LOC (localidad).** `D_s(P)` depende solo de las posiciones relevantes que están en `P`, y de la ficha que cada una lleva en las etapas `s` y `s'`.
Una posición fusionada es relevante para `s` si alguna de sus rectas es de la etapa `s` o `s'`.
Entonces `(F)` en la transición `s` y `(NA)` en el hueco `s` dependen solo del orden de `ω` restringido a las posiciones relevantes, y de esas fichas.
Dos configuraciones con el mismo `σ`, las mismas fichas en las posiciones relevantes y el mismo orden restringido dan las mismas desigualdades en `s`.
*Prueba.* `D_s` suma fichas de las etapas `s` y `s'`. Una ficha de la etapa `x` está en una posición de la etapa `x`. Los cortes de `P` con las posiciones relevantes recorren los segmentos iniciales de `ω` restringido. Las anclas del hueco `s` son posiciones de la etapa `s`. ∎

**Hueco fusionado.** El hueco `(s, s')` es fusionado si `pos(s, t) = pos(s', t'')` con `t, t''` después de `s'`.
Es decir: `s` y `s'` están en una misma cuádrupla, en pares distintos, y sus dos parejas van después de `s'`.

**Lema HF.**
1. Si `(σ, ω)` cumple `(F)`, cumple `(NA)` en todo hueco no fusionado.
2. Sea `Q` una cuádrupla que no contiene al primer punto. Nombrá sus puntos `α ≺ β ≺ γ ≺ δ` según `σ`, es decir, por el orden estricto refinado de los pesos. Con empates, ese es el orden de `σ`. El único hueco fusionado posible de `Q` es `(α, β)`. Ocurre si `α` y `β` son consecutivos en `σ` y están en pares distintos.
3. La cuádrupla base `Q_0` de G1 no tiene huecos fusionados.

*Prueba.* (1) es el Hecho 1 con el Hecho 2: si nadie llega al ancla, `(NA)` vale.
(2) Los dos puntos del hueco son de `Q` y consecutivos en `σ`. Sus parejas van después del segundo. Si el segundo es `γ`, las dos parejas serían `δ`: imposible. Si el segundo es `δ`, no queda nadie. Si es `β`, el primero es `α`, y `α` y `β` deben estar en pares distintos.
(3) En `σ`, `Q_0` aparece en el orden `p, q, r, s`. Los pares de consecutivos posibles de `Q_0` en pares distintos son `(q, r)`. Ahí la pareja `p` de `q` ya murió. ∎

**Tipos de una cuádrupla.** Con `α ≺ β ≺ γ ≺ δ`:
- Tipo 1: pares `{α, β}` y `{γ, δ}`.
- Tipo 2: pares `{α, γ}` y `{β, δ}`.
- Tipo 3: pares `{α, δ}` y `{β, γ}`.
- **Adyacente**: tipo 2 o 3, con `β` inmediatamente después de `α` en `σ`.

**Lema DES (desdoble).** Sean `N` y `N*` dos configuraciones con los mismos puntos y el mismo `σ`. Difieren en una sola cosa: en `N*` los dos pares de una fusión tienen posiciones distintas `A_1` y `A_2`; en `N` comparten la posición `A`.
Sea `k_i` la etapa de `A_i`: el punto de su par que va antes en `σ`. Sea `T_i` el conjunto de transiciones que tocan la etapa `k_i`: la que llega a `k_i` y la que sale.
Suponé:
- (D1) `T_1 ∩ T_2 = ∅`;
- (D2) en `ω*`, ninguna posición relevante para una transición de `T_2` está estrictamente entre `A_1` y `A_2`.
Sea `ω` igual a `ω*` sin `A_2`, con `A_1` renombrada `A`. Entonces `(σ, ω)` cumple `(F)` y `(NA)` en cada hueco si y solo si `(σ, ω*)` los cumple.

*Prueba.* Uso LOC transición por transición.
- Si `s ∉ T_1 ∪ T_2`, ni `A` ni `A_1`, `A_2` son relevantes. Las restricciones coinciden.
- Si `s ∈ T_1`: por (D1), `s` no toca la etapa `k_2`. En `s`, `A` lleva solo la ficha que `A_1` lleva en `N*`. `A_2` no es relevante. Las restricciones coinciden.
- Si `s ∈ T_2`: `A` lleva solo la ficha de `A_2`. `A_1` no es relevante. Por (D2), `A` ocupa entre las posiciones relevantes el mismo lugar que `A_2`. Las restricciones coinciden.
`(F)` y `(NA)` son funciones de la restricción, con los mismos pesos. ∎

---

## 3. La construcción

Fijá un orden estricto que refine los pesos. Todo lo que sigue depende solo de ese orden.
"Insertar `e` con INS" significa: Lema INS con `e` en su rango (Corolario de rango).

**Paso 0.** Fila de G1 para la cuádrupla base `Q_0`: `σ = (p, q, r, s)`, `ω = (u_ps, u_qs, A_0, u_qr, u_pr)`. Acá `q` es el más pesado de `Q_0`, `p` su pareja y `a(r) ≥ a(s)`.

**Paso 1.** Insertá los privados con INS, en cualquier orden. Hacelo en cualquier momento entre dos recetas, nunca dentro de R1 o de R2.

**Paso 2.** Insertá las otras cuádruplas, de a una y en cualquier orden. Para cada `Q`, nombrá sus puntos `α ≻ β ≻ γ ≻ δ` por peso.
Decidí si es adyacente: `Q` es de tipo 2 o 3 y, en la fila actual con `α` y `β` agregados, ningún punto queda entre `α` y `β`.

**Receta R1** (tipo 1, o tipo 2 o 3 no adyacente).
- Sea `r` la pareja de `α`. Sea `{pe, ql}` el otro par, con `pe` más pesado. Sea `A = pos(pe, ql) = pos(α, r)`.
- Insertá `pe`, después `r`, después `ql`, cada uno con INS.
- Insertá `α` con la construcción de INS, salvo una cosa: no agregues `f_r`. La posición `A` queda donde está.

**Receta R2** (adyacente).
- Insertá `α`, después `β`, después `γ`, cada uno con INS. Ahora `ω'` empieza con el bloque `B_γ` de la última inserción. `B_γ` contiene `pos(α, γ)` y `pos(β, γ)` consecutivas.
- Insertá `δ` en su rango: después de `r_j`. Escribí `g_x = pos(δ, x)`.
  - `temprano` = `(g_x : x ≺ α)`, en el orden de `σ`.
  - `tardío` = `(g_x : β ≺ x ⪯ r_j)`, en el orden de `σ`.
  - Para `t` después de `δ`: `g_t` inmediatamente antes de `pos(r_j, t)`, como en INS.
  - **Tipo 2** (`A = pos(α, γ) = g_β`): justo después de `A` poné `tardío`, `temprano`, `g_α`.
  - **Tipo 3** (`A = pos(β, γ) = g_α`): justo después de `pos(α, γ)` poné `temprano`, `g_β`, `tardío`.

`σ` es siempre: primer punto `p` de `Q_0`, y el resto en peso decreciente.
El programa `disjuntas_ag_cons.py` implementa esta regla.

---

## 4. Prueba de R1

**Lema R1.** Sea `(σ_0, ω_0)` una fila insertable de `R'`. Sea `Q` una cuádrupla cuyas rectas hacia `R'` son privadas. Suponé que `Q` es de tipo 1, o no es adyacente. Entonces R1 da una fila insertable de `R' ∪ Q`, de la misma forma.

*Prueba.*
**Paso a.** Mientras falte `α`, la recta `{pe, ql}` no está fusionada. Entonces `pe`, `r` y `ql` son privados al entrar. INS da una fila insertable `(σ', ω')` de `R'' = R' ∪ {pe, r, ql}`.

**Paso b. Nombres.** `α` va después de `y` en `σ`. Como `α` es el más pesado de `Q`, `y ∈ R'`. Sea `z` el punto que sigue a `α`. En `σ'`, `y` y `z` son consecutivos.
- `pe ≠ y`, porque `pe` va después de `α`.
- `pe ≠ z`. En el tipo 1, `pe = γ` y `β` está entre `α` y `γ`. En los tipos 2 y 3, `pe = β`, y `Q` no es adyacente.

**Paso c. La condición (H3).** En `ω'`, `A` va antes que `pos(y, r)`, y entre ellas no hay posiciones de la etapa `y` ni de la etapa `z`.
- Al insertar `ql`, INS pone `B_ql = (pos(x, ql) : x ≺ ql)` al frente. `A = pos(pe, ql)` está en `B_ql`, en el lugar de `pe`.
- Justo antes se insertó `r`. Su bloque `B_r = (pos(x, r) : x ≺ r)` estaba al frente. Contiene `pos(y, r)`, porque `y ≺ α ≺ r`.
- INS de `ql` agrega además posiciones `pos(ql, t)` antes de anclas. Son de la etapa `ql`. Como `z ⪯ pe ≺ ql`, `ql ∉ {y, z}`.
- Entre la inserción de `r` y la de `ql` no entra nada más. Entonces, entre `A` y `pos(y, r)` quedan solo: las `pos(x, ql)` con `pe ≺ x ≺ ql`, posiciones `pos(ql, t)`, y las `pos(x, r)` con `x ≺ y`.
- `pos(x, ql)` es de la etapa `x`, con `pe ≺ x`. Como `z ⪯ pe` y `z ≠ pe`, `x ∉ {y, z}`.
- `pos(x, r)` es de la etapa `x ≺ y`. Luego `x ∉ {y, z}`.

**Paso d. Desdoble.** Sea `N*` la configuración con `pos(α, r)` como posición nueva `A*`. En `N*`, `α` es privado.
INS inserta `α` en `(σ', ω')`. Da `(σ, ω*)` insertable para `N*`. En `ω*`, `A* = f_r` está inmediatamente antes de `pos(y, r)`.
La fila de R1 es `ω = ω*` sin `A*`. Aplico DES con `A_1 = A` (etapa `pe`) y `A_2 = A*` (etapa `α`).
- (D1): `T_2 = {y → α, α → z}`. `T_1` son las dos transiciones que tocan `pe`. Son disjuntas porque `pe ∉ {y, α, z}` (paso b).
- (D2): las posiciones relevantes para `T_2` son las de las etapas `y`, `α` y `z`. En `ω*`, `A` va antes de `A*`: `A` va antes de `pos(y, r)`, y `A*` es su vecina inmediata.
  - Las posiciones viejas entre `A` y `A*` no son de las etapas `y` ni `z` (H3). No son de la etapa `α`, que es nueva.
  - Las posiciones nuevas son el bloque `B` del frente, antes de `A`, y las `f_t` inmediatamente antes de anclas `pos(y, t)`. Una `f_t` quedaría entre `A` y `A*` solo si `pos(y, t)` estuviera entre `A` y `pos(y, r)`. (H3) lo excluye.
DES da que `(σ, ω)` es insertable. La forma "primer punto libre, resto decreciente" se conserva: `α` entra en su rango. ∎

---

## 5. Prueba de R2

**Lema R2.** Mismos datos que R1, pero `Q` es adyacente. Entonces R2 da una fila insertable de `R' ∪ Q`, de la misma forma.

**Datos.** Tras insertar `α`, `β`, `γ` con INS, la fila `(σ', ω')` es insertable (son privados al entrar). En `σ'`, `α = r_a` y `β = r_{a+1}`.
- `a ≥ 2`: el primer punto está en `Q_0`.
- `ω'` empieza con `B_γ = (pos(r_1, γ), …, pos(pred(γ), γ))`. Ahí `pos(α, γ)` y `pos(β, γ)` son consecutivas.
- `δ` va después de `r_j`, con `γ ⪯ r_j`: en los tipos 2 y 3, `γ ≺ δ`.
- `y = r_{a-1}`. Sea `w` el punto que sigue a `β`.
- Pesos (cámara cerrada): `a(β) ≥ a(γ) ≥ a(δ)`; `a(δ) ≤ a(x)` si `x ≺ δ`; `a(δ) ≥ a(t)` si `t` va después.

**Fórmula base.** Para una transición `s → s'` con `s' ⪯ r_j`, sea `D'` la de `σ'`. Las fichas distintas de `δ` son las mismas, en las mismas posiciones. Luego
$$D_s(P) = D'_s(P ∩ \text{viejas}) + a(δ)\,χ(P), \qquad χ(P) = [\mathrm{pos}(s, δ) ∈ P] − [\mathrm{pos}(s', δ) ∈ P].$$
Acá `pos(x, δ)` es `g_x`, salvo `pos(\text{pareja de } δ, δ) = A`.
Si `χ(P) = 0`, `D_s(P) = D'_s(P ∩ \text{viejas})` y vale `(F)` de `σ'`. Reviso los `P` con `χ(P) ≠ 0`.

**Prefijo viejo.** Los bloques nuevos están dentro de `B_γ`. Las posiciones viejas antes de ellos son un tramo inicial de `B_γ`:
- tipo 2: `B_γ` hasta `A = pos(α, γ)`, inclusive;
- tipo 3: `B_γ` hasta `pos(α, γ)`, inclusive.
Son posiciones `pos(x, γ)` de la etapa `x`, con `x ⪯ α`. Además, en `σ'`, `A` es solo de la etapa `α` (tipo 2) o `β` (tipo 3).
Ninguna `g_t` con `t` después de `δ` cae ahí. El prefijo solo contiene posiciones `pos(x, γ)` con `x ⪯ α`, y `t ≻ δ`. Entonces el ancla `pos(r_j, t)` no está en el prefijo.

**(a) Transición `r_i → r_{i+1}`, con `i + 1 ≤ a − 1`.** `δ` pasa de `g_{r_i}` a `g_{r_{i+1}}`, vecinas en `temprano`. `χ = 1` solo si `P` termina en `g_{r_i}`.
Entonces `P ∩ \text{viejas}` es el prefijo viejo. En él están `pos(r_i, γ)` y `pos(r_{i+1}, γ)`: la ficha `γ` sale y llega dentro. El resto no es relevante. `D' = 0` y `D = a(δ) ≤ a(r_{i+1})`.

**(b) Transición `y → α`.**
- Tipo 2: `δ` pasa de `g_y` (último de `temprano`) a `g_α`, vecinas. Si `P` termina en `g_y`, el prefijo viejo contiene `pos(y, γ)` y `A = pos(α, γ)`: `γ` sale y llega dentro. `D = a(δ) ≤ a(α)`.
- Tipo 3: `δ` pasa de `g_y` a `A = pos(α, δ)`. En medio están `g_β` y `tardío`, que no son relevantes acá. Si `χ = 1`, el prefijo viejo contiene `pos(y, γ)` y `pos(α, γ)`. `D = a(δ) ≤ a(α)`.

**(c) Transición `α → β` (el hueco fusionado).**
- Tipo 2. En `σ'`, `γ` pasa de `A` a `pos(β, γ)`. `δ` pasa de `g_α` a `A`. El orden es `A`, `tardío`, `temprano`, `g_α`, `pos(β, γ)`. Los bloques no son relevantes. `χ = −1` si `P` contiene `A` y no `g_α`. Ahí el prefijo viejo da `D' = a(γ)`. Luego `D = a(γ) − a(δ) ∈ [0, a(β)]`.
  - `(NA)`, ficha `γ` (ancla `A`): antes de `A`, `D = 0`. Pide `a(γ) ≤ a(β)`.
  - `(NA)`, ficha `δ` (ancla `g_α`): antes de `g_α`, `D = a(γ) − a(δ)`. Pide `a(γ) ≤ a(β)`.
- Tipo 3. En `σ'`, `γ` pasa de `pos(α, γ)` a `A`. `δ` pasa de `A` a `g_β`. El orden es `pos(α, γ)`, `temprano`, `g_β`, `tardío`, `A`. `χ = −1` si `P` contiene `g_β` y no `A`. Ahí `D' = a(γ)`. Luego `D = a(γ) − a(δ)`. Entre `pos(α, γ)` y `g_β`, `D = a(γ)`.
  - `(NA)`, ficha `γ` (ancla `pos(α, γ)`): antes, `D = 0`. Pide `a(γ) ≤ a(β)`.
  - `(NA)`, ficha `δ` (ancla `A`): antes de `A`, `D = a(γ) − a(δ)`. Pide `a(γ) ≤ a(β)`.
- Las demás fichas del hueco: nadie llega a su ancla. Vale `(NA)` por HF.

**(d) Transición `β → w`.**
- Tipo 2: `δ` pasa de `A` a `g_w`, la primera de `tardío`, vecina de `A`. Si `P` termina en `A`, el prefijo viejo no tiene posiciones relevantes: en `σ'`, `A` es de la etapa `α`, y `pos(β, γ)` y `pos(w, γ)` van después. `D = a(δ) ≤ a(w)`.
- Tipo 3: `δ` pasa de `g_β` a `g_w`, vecinas. Si `P` termina en `g_β`, el prefijo viejo termina en `pos(α, γ)`. `A = pos(β, γ)` va después. `D = a(δ) ≤ a(w)`.

**(e) Transición `s → s'`, con `w ⪯ s` y `s' ⪯ r_j`.** `δ` avanza un lugar en `tardío`. El prefijo viejo tiene solo posiciones de etapas `x ⪯ α`, y `A`. Ninguna es relevante. `D = a(δ) ≤ a(s')`.

**(f) Transición `r_j → δ`.** Muere `δ` en `g_{r_j}`, la última de `tardío`. Cada `t` después de `δ` pasa de `pos(r_j, t)` a `g_t`, su vecina anterior.
Antes de `g_{r_j}` no hay posiciones de la etapa `r_j` ni de la etapa `δ`. El prefijo viejo tiene etapas `x ⪯ α ≺ r_j`. Las `g_x` de los bloques anteriores a `g_{r_j}` son de etapas `x ≠ r_j`, porque `r_j` es el último punto de `tardío`. Las `g_t` con `t ≻ δ` están justo antes de anclas fuera del prefijo viejo. Entonces `D(P) = a(δ)[g_{r_j} ∈ P] − a(t)[P \text{ termina en } g_t]`. Si `P` termina en `g_t`, contiene `g_{r_j}`. Luego `D ∈ \{0, a(δ), a(δ) − a(t)\} ⊂ [0, a(δ)]`.

**(g) Transición `δ → r_{j+1}`.** Es (T3) de INS. Las posiciones de los bloques y `A` no son relevantes: son de etapas anteriores a `δ`, y `r_{j+1} ∉ Q`.
`D(P) = D'_{r_j}(P) + a(t)[P \text{ termina en } g_t]`. Si `P` termina en `g_t`, `P ∩ \text{viejas} = S_{r_j}(t)`. Para `t > j + 1` usa `(NA)` de `σ'` en el hueco `j`. Para `t = j + 1` usa el Hecho 3.

**(h) Transiciones después de `r_{j+1}`.** Las posiciones nuevas no tienen fichas. Son las de `σ'`.

**`(NA)`.** Por HF basta revisar los huecos fusionados.
- El de `Q` es `(α, β)`: hecho en (c).
- Los huecos `(r_j, δ)` y `(δ, r_{j+1})` no son fusionados: la pareja de `δ` ya murió, y `r_{j+1} ∉ Q`.
- El hueco fusionado `(α', β')` de otra cuádrupla, antes de `δ`: `δ` avanza entre posiciones nuevas vecinas. Un prefijo que termina justo antes de un ancla vieja tiene `χ = 0`. Luego `D = D'` y vale `(NA)` de `σ'`. El ancla nueva `g_{α'}` es privada: vale por HF.
- Después de `δ`, los huecos son los de `σ'`. ∎

---

## 6. Prueba del Teorema D

Fijá un orden estricto que refine los pesos.
- La fila de G1 para `Q_0` es insertable en toda la cámara cerrada de su orden (`RESULTADO.md` §3).
- Cada privado entra con INS, entre dos recetas. Sigue privado en todo subconjunto.
- Cada cuádrupla entra con R1 o R2. Sus rectas hacia lo ya construido son privadas, porque las cuádruplas son disjuntas.
- Cada paso conserva "insertable" y la forma "primer punto libre, resto decreciente".
- Todas las desigualdades usadas son de la forma `a(x) ≥ a(x')` para `x ≺ x'` con `x ≠ r_1`, o `a ≥ 0`. El peso de `r_1` es libre y no aparece. Valen en la cámara cerrada. Con empates, la fila del orden refinado sirve.
- El Lema de fichas de `H4R` da la pila. ∎

**Comentarios.**
- El orden de inserción de las cuádruplas es libre. Cada inserción deja una fila insertable completa, sin huecos defectuosos.
- La adyacencia se decide en el momento de insertar `Q`. Puntos que entren después entre `α` y `β` no rompen nada: la fila ya es insertable en ese hueco.
- La base puede ser cualquier cuádrupla. El primer punto es la pareja de su punto más pesado.

---

## 7. Experimentos

Verificadores propios (`disjuntas_ag_lib.py`):
- `check`: `(F)` y `(NA)` con pesos concretos.
- `check_sym`: chequeo simbólico en la cámara, con el criterio de sumas prefijas.
Control del verificador (`disjuntas_ag_t0.py`): las `315` filas de `filas_d8_na.json` pasan; en `filas_d8_f.json`, `83` filas fallan `(NA)`. Coincide con `RESULTADO.md` §5.

**Camino a la regla.**
- `disjuntas_ag_e1.py`, `disjuntas_ag_e2.py`: INS en los tres primeros e INS en el cuarto, con todas las órdenes de inserción y `A` en todos los lugares. Ningún orden sirve siempre. Solo el tipo 1 sale siempre.
- `disjuntas_ag_e4.py`: la receta R1. `476` de `476` en el caso no adyacente. `0` de `177` en el adyacente. Eso aisló el caso adyacente.
- `disjuntas_ag_e3.py`, `disjuntas_ag_enum.py`, `disjuntas_ag_search.py`: con un privado primero y `Q` detrás, hay fila insertable en los `24` órdenes. Las `48` a `80` filas por orden mostraron el bloque local del hueco `(α, β)`.

**Prueba de la regla final** (`disjuntas_ag_cons.py`, `disjuntas_ag_e5.py`).
- Familias de pesos: uniformes, enteros de 1 a 3 (muchos empates), potencias de 2, y valores `1, 2, 10, 100`.
- Chequeo simbólico en la cámara del orden refinado, y chequeo numérico con los pesos originales, con empates.
- Orden de las cuádruplas al azar. Privados antes o después, al azar.

| Corrida | Instancias | `m` | Privados | Fallas | Log |
|---|---:|---|---|---:|---|
| `e5`, semilla 7 | 3.000 | 1 a 5 | 0 a 3 | 0 | `disjuntas_ag_e5.log` |
| `e5`, semilla 11 | 800 | 1 a 6 | 0 a 5 | 0 | `disjuntas_ag_e5b.log` |
| Todos los órdenes, `m = 2`, sin privados | 40.320 | 2 | 0 | 0 | `disjuntas_ag_e6_exhaustivo.log` |
| Todos los órdenes, `m = 1`, 3 privados | 5.040 | 1 | 3 | 0 | `disjuntas_ag_e6_exhaustivo.log` |

Recetas usadas en la corrida de 3.000: R1 tipo 1: `2.024`; R1 tipo 2: `1.262`; R1 tipo 3: `1.295`; R2 tipo 2: `765`; R2 tipo 3: `761`.

**Controles negativos** (`disjuntas_ag_e6_controles.log`, 400 instancias cada uno, `m` de 2 a 4).

| Variante | Fallas |
|---|---:|
| R1 siempre, también en el caso adyacente | 179 |
| R2 con el bloque de `δ` al frente, como INS | 179 |
| R1 con orden de inserción `r`, `pe`, `ql` | 350 |
| R2 tipo 2 con `temprano` antes de `tardío` | 0 |

La última variante también funciona. La prueba de §5 lo explica. Los dos bloques no son relevantes en `α → β`. En `y → α`, `tardío` queda entre `g_y` y `g_α`, y no es relevante. En `β → w`, `temprano` queda entre `A` y `g_w`, y no es relevante en esa transición.

Cómo correr:
```
python3 disjuntas_ag_t0.py          # control del verificador
python3 disjuntas_ag_e5.py 3000 7   # regla final, al azar
python3 disjuntas_ag_e6.py exh      # todos los órdenes, unos 30 s
python3 disjuntas_ag_e6.py ctl      # controles negativos
```

---

## 8. Límites

- Nadie revisó las pruebas de §2, §4 y §5. Hace falta una revisión independiente, como la de `revision_INS.md`.
- Los puntos más delicados para revisar:
  - el paso c de R1: la ubicación de `A` y `pos(y, r)` tras tres inserciones INS;
  - en R2, que los bloques nuevos no sean relevantes en cada transición donde lo afirmo;
  - el Lema HF (2): la lista de huecos fusionados.
- El teorema cubre solo fusiones de dos rectas sobre cuádruplas disjuntas. No cubre fusiones que comparten puntos ni fusiones de tres rectas.
- Los verificadores son míos. Coinciden con las tablas de `RESULTADO.md`, pero no son un control independiente de mis definiciones.

---

## Correcciones tras la revisión del 4 de diciembre

Revisión: `revision_DISJ.md`, hecha por otra IA. No halló errores matemáticos.
**La versión anterior tenía una frase falsa.** §3, Paso 1 decía "insertá los privados en cualquier momento". Un privado insertado dentro de R1 o de R2 rompe `(F)` o `(NA)`: `302` de `1.500` y `443` de `1.500` (`revision_disj_momento.py`). Las pruebas de R1 (paso c) y R2 ya suponían lo correcto.

Cambios:
1. §3, Paso 1: los privados entran en cualquier momento entre dos recetas, nunca dentro de R1 o de R2. §6: la misma aclaración en "Cada privado entra con INS".
2. §2, Notación y Lema DES: la etapa de `A_i` es el punto de su par que va antes en `σ`. Antes decía "el más pesado". Difieren en el par `{p, q}` de `Q_0`.
3. §6: la desigualdad `a(x) ≥ a(x')` excluye `x = r_1`, de peso libre. §0 y §1: el Teorema D pide pesos `≥ 0`. R2 (c) usa `a(δ) ≥ 0`.
4. §3: la adyacencia se decide en la fila actual con `α` y `β` agregados. Antes decía "con `β` agregado".
5. §5, prefijo viejo: nueva razón de por qué ninguna `g_t` cae ahí. La anterior fallaba literal si `r_j = γ`.
6. Explicaciones completadas: Lema LOC (fichas por posición y posiciones fusionadas); Lema HF (2) (orden estricto refinado); R2 (f) (etapas de las `g_x` anteriores a `g_{r_j}`); §7 (variante `temprano` antes de `tardío`: transiciones `y → α` y `β → w`).

No cambió ningún enunciado matemático salvo el agregado "pesos `≥ 0`". No cambió la evidencia.
