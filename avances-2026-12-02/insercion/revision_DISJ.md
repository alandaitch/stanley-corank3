# Revisión adversarial de `disjuntas_INFORME.md` (Teorema D)

Fecha: 4 de diciembre de 2026.
Revisión hecha por una IA. Ningún humano revisó este texto.

Alcance: `disjuntas_INFORME.md` completo. Tomo como probados los §1 a §4 de `RESULTADO.md`.
No leí los programas `disjuntas_ag_*.py`. Leí sus `.log` solo al final.
Programas propios: `revision_disj_verif.py`, `revision_disj_des.py`, `revision_disj_cons.py`, `revision_disj_ejemplos.py`, `revision_disj_momento.py`. Salidas en los `.log` con el mismo prefijo.

Convención. `x ≺ y`: `x` va antes que `y` en `σ`. "Etapa de una posición": el primer punto de su recta en `σ`.

---

## A. LOC

**Veredicto: correcto salvo detalles de redacción.**

Revisión.
- `D_s(P)` suma las fichas de la etapa `s` y resta las de la etapa `s'`. Una ficha de la etapa `x` está en una posición de la etapa `x`.
- Entonces `D_s(P)` depende solo de `P ∩ Rel_s`, con `Rel_s` = posiciones de las etapas `s` y `s'`.
- `P ∩ Rel_s` recorre exactamente los segmentos iniciales de `ω|Rel_s`. Luego `(F)` en `s` depende solo de `ω|Rel_s`.
- Para `(NA)`: el ancla es de la etapa `s`. `S_s(t) ∩ Rel_s` es el segmento de `ω|Rel_s` anterior al ancla. Vale.

Sentido exacto en que se usa (en DES): dos configuraciones con el mismo `σ`, las mismas fichas por posición relevante y el mismo orden restringido dan las mismas desigualdades. Eso es lo que la prueba da. Correcto.

Detalles de redacción.
1. El enunciado dice "depende solo de las posiciones". Depende también de qué ficha hay en cada posición, es decir, de la geometría. En DES las geometrías `N` y `N*` difieren. La prueba de DES lo trata bien, pero LOC debería decirlo.
2. Una posición fusionada es de dos etapas. "Relevante para `s`" debe leerse "es de la etapa `s` o `s'` por alguna de sus rectas". Así se usa.

---

## B. HF

**Veredicto: correcto salvo detalles de redacción.**

(1) Si nadie llega al ancla, `(NA)` vale (Hecho 1). Una llegada exige `pos(r_s, r_t) = pos(r_{s+1}, r_{t''})` con `t, t'' > s+1` (Hecho 2). Correcto.

(2) Caso por caso. `Q` sin el primer punto. `α ≺ β ≺ γ ≺ δ` en `σ`, que coincide con el peso refinado decreciente.
Un hueco fusionado de `Q` tiene sus dos puntos en `Q`, consecutivos en `σ`, en pares distintos, con las dos parejas después. Consecutivos en `σ` implica consecutivos en el orden inducido en `Q`.

| Tipo | Pares | `(α,β)` | `(β,γ)` | `(γ,δ)` |
|---|---|---|---|---|
| 1 | `{α,β}{γ,δ}` | mismo par | parejas `α` (antes) y `δ`: no | mismo par |
| 2 | `{α,γ}{β,δ}` | parejas `γ`, `δ` después: **fusionado si consecutivos** | parejas `δ` y `α` (antes): no | parejas `β`, `α`: no |
| 3 | `{α,δ}{β,γ}` | parejas `δ`, `γ` después: **fusionado si consecutivos** | mismo par | parejas `α`, `β`: no |

La lista del autor es exacta. No se escapa ningún hueco.
Huecos con puntos de dos cuádruplas distintas: no son fusionados, porque las fusiones no cruzan cuádruplas.

(3) `Q_0` contiene al primer punto `p`, de peso libre. En `σ` va `p` primero; después `q` (el más pesado de `Q_0`), `r`, `s`.
- `(p, q)`: mismo par. `(q, r)`: pareja de `q` es `p`, ya muerta. `(r, s)`: mismo par.
- `(p, r)` o `(p, s)` no pueden ser consecutivos de `Q_0`: `q` va entre ellos.
- Un hueco `(r_1, x)` con `x` de otra cuádrupla no es fusionado.
Correcto. El peso libre de `r_1` no interviene: HF usa solo el orden de `σ`.

Detalles de redacción.
1. HF(2) dice "por peso decreciente". Debe decir "por el orden estricto refinado". Con empates, el orden de `σ` es el refinado.
2. La prueba de (2) para `(β,γ)` dice "las dos parejas serían `δ`". Es correcto, pero conviene decir: la pareja de `β` y la de `γ` deben ir después de `γ`; solo queda `δ`, y un punto no es pareja de dos.

---

## C. DES

**Veredicto: correcto salvo detalles de redacción.**

Enunciado exacto (como lo leo).
- `N` y `N*`: mismos puntos, mismo `σ`. En `N*` los pares `π_1`, `π_2` de una fusión tienen posiciones `A_1 ≠ A_2`. En `N` comparten `A`.
- `k_i` = el punto de `π_i` que va antes en `σ`. `A_i` lleva una ficha solo en la etapa `k_i`.
- `T_i` = transiciones `pred(k_i) → k_i` y `k_i → succ(k_i)`. Son las únicas donde `A_i` es relevante.
- (D1) `T_1 ∩ T_2 = ∅`. Equivale a: `k_1` y `k_2` no son consecutivos en `σ`.
- (D2) en `ω*`, ninguna posición relevante para una transición de `T_2` está estrictamente entre `A_1` y `A_2`.

Prueba. Revisé los tres casos.
- `s ∉ T_1 ∪ T_2`: ninguna de `A`, `A_1`, `A_2` es relevante.
- `s ∈ T_1`: `A` lleva la ficha de `A_1` y ocupa su lugar. `A_2` no es relevante en `N*`.
- `s ∈ T_2`: `A` lleva la ficha de `A_2`. Por (D2), `A` (en el lugar de `A_1`) tiene, entre las relevantes de `s`, el mismo rango que `A_2`.
`(NA)` en `s` usa anclas de la etapa `s`. Si el ancla es `A_2` (o `A`), (D2) también conserva el segmento anterior restringido. Correcto.

Búsqueda de contraejemplo (`revision_disj_des.py`). Configuraciones de 5 a 7 puntos con una fusión, más fusiones ajenas al azar. `σ`, `ω*` y pesos al azar. Filtro (D1) y (D2). Comparo `(F)` y `(NA)` hueco por hueco entre `(σ, ω*)` y `(σ, ω)`. Resultado abajo, en la sección de cómputo. Además probé que quitar (D1) o (D2) rompe la equivalencia: las dos hipótesis hacen falta.

Detalles de redacción.
1. "`k_i`: el punto más pesado de su par". Debe decir "el que va antes en `σ`". Difieren en el par `{p, q}` de `Q_0`, donde `p` va primero y puede ser más liviano. DES se usa solo en R1, con `Q ≠ Q_0`, así que no afecta la prueba. Lo mismo en la frase "La posición `A_i` es de dos etapas: la del punto más pesado de cada par" (§2, Notación).
2. "Posiciones que actúan en transiciones disjuntas" no aparece definido como tal. El contenido real es (D1).
3. "si y solo si" vale hueco por hueco y transición por transición. Así se usa.

Cómputo (`revision_disj_des.log`): `20.000` casos con (D1) y (D2), `0` diferencias. Sin (D1): `166` de `3.000` difieren. Sin (D2): `905` de `3.000` difieren. No hallé contraejemplo.

---

## D. R1

**Veredicto: correcto salvo detalles de redacción.**

Revisé los pasos a, b, c y d en general. Después seguí un ejemplo a mano. El código lo confirma (`revision_disj_ejemplos.log`, primer bloque).

Revisión general.
- Paso a. Sin `α`, la recta `{pe, ql}` no tiene compañera. `pe`, `r`, `ql` son privados al entrar. Revisé las rectas `{r, pe}`, `{ql, pe}`, `{ql, r}` en los tres tipos: ninguna está fusionada sin `α`. Correcto.
- Paso b. `pe ≠ z`: en el tipo 1, `β` va entre `α` y `γ = pe`; en los tipos 2 y 3, no adyacente. Correcto.
- Paso c (H3). `B_ql` va al frente de todo, delante de `B_r`. Entre `A` y `pos(y, r)` quedan solo: la cola de `B_ql` (etapas `x ≻ pe`), las `pos(ql, t)` (etapa `ql`) y la cabeza de `B_r` (etapas `x ≺ y`). Ninguna es de la etapa `y` ni `z`. Correcto.
  - Depende de que nada entre entre `INS(r)` e `INS(ql)`. La prueba lo dice. El §3 lo contradice (ver G).
- Paso d. `α` es privado en `N*`. INS da `ω*` con `A* = f_r` justo antes de `pos(y, r)`. (D1): `pe ∉ {y, z}`. (D2): entre `A` y `A*` hay solo posiciones viejas cubiertas por (H3), y ninguna `f_t` (su ancla `pos(y,t)` estaría entre `A` y `pos(y,r)`). Correcto.

**Ejemplo a mano.** Puntos `0..7`. `Q_0`: pares `{0,1}`, `{2,3}`. `Q`: pares `{4,5}`, `{6,7}`.
Pesos: `a(0)=1, a(1)=20, a(2)=12, a(3)=4, a(4)=18, a(6)=11, a(5)=8, a(7)=6`.
En `Q`: `α=4, β=6, γ=5, δ=7`. Pares `{α,γ}`, `{β,δ}`: tipo 2. El punto `2` va entre `α` y `β`: no adyacente. R1 con `r=5`, `pe=6`, `ql=7`, `A = pos(6,7) = pos(4,5)`.
`uxy` es la posición privada de `{x,y}`. `A0` es la fusión de `Q_0`.

1. Base: `σ=(0,1,2,3)`, `ω=(u03, u13, A0, u12, u02)`.
2. INS de `6` (después de `2`): `ω=(u06,u16,u26, u03,u13, u36, A0, u12,u02)`.
3. INS de `5` (después de `6`): `ω=(u05,u15,u25,u56, u06,u16,u26,u03,u13, u35,u36, A0,u12,u02)`.
4. INS de `7` (después de `5`): `ω=(u07,u17,u27,A,u57, u05,u15,u25,u56, …, u37,u35,u36, A0,u12,u02)`.
5. `α=4` va después de `1`: `y=1`, `z=2`. Sin `f_5`:
   `ω=(u04,u14, u07,u47,u17, u27, A, u57, u05, u15, u25,u56,u06,u46,u16,u26,u03,u34,u13,u37,u35,u36,A0,u24,u12,u02)`.
   `σ=(0,1,4,2,6,5,7,3)`.

Paso c en el ejemplo: `A` está en el lugar 7 y `pos(y,r) = u15` en el 10. Entre ellas: `u57` (etapa 5) y `u05` (etapa 0). Ninguna es de la etapa `1` ni `2`. (H3) vale.

Valores de `D` en cada segmento inicial (largo 1 a 26). Calculé a mano las cuatro transiciones que tocan `α` y `pe`. El programa da los mismos números.
- `1→4` (cota 18): `0,18,18,12,18,18,10,10,10,18,18,18,18,7,18,18,18,14,18,18,18,18,18,6,18,18`. `(NA)`: fichas `2,6,5,7,3` con `D` antes del ancla `6,7,10,12,14`. Cada suma da `18 ≤ 18`.
- `4→2` (cota 12): máximo `12`, mínimo `0`. `(NA)`: `0+11, 0+8, 0+6, 0+4`.
- `2→6` (cota 11): `D` toma `0, 6, 8, 11, 7`. `(NA)`: `0+8, 0+6, 7+4`.
- `6→5` (cota 8): `D` toma `0, 6, 8, 4`. `(NA)` de la ficha `7` en `A`: `0+6`.
- Las otras tres transiciones también pasan. `0` fallas de `(F)` y de `(NA)`. La fila vale en toda la cámara cerrada (chequeo por rayos).

Detalles de redacción.
1. Paso c: la lista "entre `A` y `pos(y,r)`" incluye `pos(x, ql)` con `x = r` cuando `pe ≺ r ≺ ql` (tipo 2). Está cubierto por "`pe ≺ x`", pero conviene decirlo.
2. Lema R1: "de la misma forma" debe decir "insertable en la cámara cerrada del orden refinado, con la forma primer punto libre, resto decreciente".

---

## E. R2

**Veredicto: correcto salvo detalles de redacción.**

Revisé (a) a (h) y la parte de `(NA)`, transición por transición.
- La fórmula base `D = D' + a(δ)χ` vale para `s' ⪯ r_j`. Las posiciones nuevas solo llevan la ficha `δ`.
- Prefijo viejo: posiciones `pos(x, γ)` con `x ⪯ α`, más `A` en el tipo 2. En `σ'`, `A` es solo de la etapa `α` (tipo 2). En el tipo 3, `A` queda fuera del prefijo.
- (a), (b), (d), (e): `χ = 1` solo en un prefijo que termina en una posición nueva. Su parte vieja tiene `D' = 0` (la ficha `γ` sale y llega dentro, o no hay relevantes). Queda `D = a(δ) ≤` la cota.
- (c): `D = a(γ) − a(δ)` en el tramo nuevo. `(NA)` de `γ` y de `δ` piden `a(γ) ≤ a(β)`. Correcto en los dos tipos.
- (f), (g): son (T2) y (T3) de INS. Las anclas `pos(r_j, t)` están fuera de `B_γ`. Correcto.
- `(NA)` de otro hueco fusionado `(α', β')` antes de `δ`: `g_{α'}` y `g_{β'}` son vecinas (las dos en `temprano` o las dos en `tardío`). Un segmento que termina antes de un ancla vieja tiene `χ = 0`. Correcto.

**"Los bloques nuevos no son relevantes".** Lo verifiqué en cada transición donde se afirma. Los bloques son `g_x = pos(δ, x)`, de la etapa `x`.
- En `r_i → r_{i+1}` (`r_{i+1} ⪯ y`), las únicas relevantes de los bloques son `g_{r_i}`, `g_{r_{i+1}}`: son las que lleva `δ`.
- En `y → α` y `α → β`: idem con `g_y`, `g_α`, `g_β`.
- En `β → w` y en `tardío`: idem.
- En `r_j → δ` y `δ → r_{j+1}`: ninguna `g_x` con `x ≺ δ` es de la etapa `r_j` salvo `g_{r_j}`, ni de la etapa `δ` ni `r_{j+1}`.
Correcto.

**Ejemplo tipo 2.** Mismo `Q_0` y pesos. `Q` con pares `{4,5}`, `{6,7}` y `a(4)=18, a(6)=15, a(5)=8, a(7)=6`. `α=4, β=6, γ=5, δ=7`. Adyacente.
- Tras INS de `4, 6, 5`: `ω=(u05,u15,A,u56,u25, u06,u16,u46,u04,u14,u03,u36,u34,u13,u35,A0,u26,u24,u12,u02)`, con `A = pos(4,5) = pos(6,7)`.
- `δ=7` va después de `r_j = 5 = γ`. `temprano = (u07, u17)`. `tardío = (u27, u57)`. `g_α = u47`. `g_3 = u37` antes de `u35`.
- `ω=(u05,u15,A,u27,u57,u07,u17,u47,u56,u25,u06,u16,u46,u04,u14,u03,u36,u34,u13,u37,u35,A0,u26,u24,u12,u02)`. `σ=(0,1,4,6,2,5,7,3)`.
- Transición `4→6` (cota 15), a mano: `D = 0,0,2,2,2,2,2,8,0,0,0,0,15,15,15,15,11,15,15,15,15,15,3,15,15,15`. En `A`: `+8` (ficha `5` sale) `−6` (ficha `7` llega). En el tramo nuevo, `D = a(γ) − a(δ) = 2`.
- `(NA)` en `4→6`: ficha `5` en `A`: `0+8 ≤ 15`. Ficha `7` en `u47`: `2+6 ≤ 15`. Ficha `2` en `u24`: `3+12 ≤ 15`. Ficha `3` en `u34`: `11+4 ≤ 15`.
- `1→4` (cota 18), `6→2` (cota 12), `2→5`, `5→7`, `7→3`, `0→1`: pasan. `0` fallas. Vale en la cámara cerrada.

**Ejemplo tipo 3.** Pares `{4,7}`, `{5,6}`. Mismos pesos. `A = pos(4,7) = pos(5,6)`.
- `ω=(u05,u15,u45,u07,u17,u67,u27,u57,A,u25,u06,u16,u46,u04,u14,u03,u36,u34,u13,u37,u35,A0,u26,u24,u12,u02)`.
- `4→6` (cota 15): `D = 0,0,8,8,8,2,2,2,0,0,0,0,15,…`. En `u67 = g_β`: llega `δ`, `D = 8 − 6 = 2`. En `A`: sale `δ` y llega `γ`: `+6 −8`.
- `(NA)`: ficha `5` en `u45`: `0+8`. Ficha `7` en `A`: `2+6`. Las dos piden `a(γ) ≤ a(β)`. Correcto.
- Todas las transiciones pasan. `0` fallas.

Detalles de redacción.
1. "Prefijo viejo": "su ancla `pos(r_j, t)` no es de la forma `pos(x, γ)`". Falla literal si `r_j = γ`: `pos(γ, t)` es `pos(t, γ)`. La razón correcta: el prefijo tiene `pos(x, γ)` solo con `x ⪯ α`, y `t ≻ δ`.
2. (f) no menciona que las `g_x` de los bloques anteriores a `g_{r_j}` son de etapas `x ≠ r_j`. Es cierto, pero falta.
3. §7: "la prueba de §5 lo explica: en la transición `α → β`, los dos bloques no son relevantes". La variante `temprano` antes de `tardío` en el tipo 2 también requiere mirar `y → α` y `β → w`, donde un bloque queda entre las dos posiciones de `δ`. Ahí tampoco es relevante. La explicación es incompleta, no falsa.

---

## F. Paso inductivo y teorema final

**Veredicto: correcto salvo detalles de redacción.**

Fila completa tras cada inserción.
- INS: insertable en todos los huecos (Lema INS, ya revisado).
- R1: DES da la equivalencia en **cada** transición y **cada** hueco. Como `(σ, ω*)` es insertable, `(σ, ω)` también. Completa.
- R2: `(F)` en todas las transiciones (a)-(h). `(NA)` por HF(1) en los no fusionados y a mano en los fusionados. Completa.
- Un hueco fusionado viejo `(α', β')` deja de ser fusionado si algo entra en medio. INS, R1 y R2 usan en ese caso `(NA)` de la fila previa en ese hueco (hipótesis (I3)). La fila previa la tiene. Correcto.
- Un `Q` insertado con R1 no se vuelve adyacente después: las inserciones no quitan puntos de entre `α` y `β`.

Caso base y primer punto.
- Con varias cuádruplas y privados más pesados que todo: esos puntos van justo después de `p` (`j = 1`). (I1) es vacía. R1 con `y = p` y R2 con `a = 2` funcionan. Probado en las familias "privados pesados" y "cuádrupla pesada".
- El primer punto `p` es la pareja del más pesado de `Q_0`. Su peso no entra en ninguna desigualdad. El chequeo por rayos incluye el rayo `e_p`.

Empates y cámaras.
- La construcción depende solo del orden estricto refinado, de la elección de `Q_0` y del orden de inserción. Fijados, `(σ, ω)` es fijo.
- Cada condición es una forma lineal en los pesos. Basta comprobarla en los rayos de la cámara cerrada. Mi control lo hace en cada instancia.
- Con empates, los pesos están en la cámara cerrada del orden refinado. La fila vale. Alcanza para todo vector de pesos `≥ 0`, también con ceros.

Detalles de redacción.
1. §6: "Todas las desigualdades usadas son de la forma `a(x) ≥ a(x')` para `x ≺ x'`". Debe excluir `x = r_1`, cuyo peso es libre.
2. §6 y §1 asumen pesos `≥ 0` (R2 (c) usa `a(δ) ≥ 0`). Conviene decirlo en el enunciado.
3. La adyacencia "en la fila actual con `β` agregado" debe decir "con `α` y `β` agregados". Sin `α` la frase no tiene sentido. Mi implementación usa esa lectura.

---

## G. Frases que afirman más de lo que prueban

**Veredicto: hueco de redacción en una frase. Lo demás, correcto.**

1. **§3, Paso 1: "Insertá los privados con INS, en cualquier orden y en cualquier momento."** Leída literal, es falsa.
   - Contraejemplo reproducible (`revision_disj_momento.py`): un privado entre `INS(r)` e `INS(ql)` de R1 rompe `(F)` o `(NA)` en `302` de `1.500` instancias. Un privado entre `INS(γ)` y `δ` de R2 rompe en `443` de `1.500`.
   - Instancia concreta: semilla `21`, primera falla impresa en `revision_disj_momento.log`.
   - La prueba de R1 (paso c) usa que "entre la inserción de `r` y la de `ql` no entra nada más". R2 usa que `ω'` empieza con `B_γ`.
   - **Corrección:** "en cualquier momento entre dos recetas, nunca dentro de R1 o R2".
2. §0: "R2 cubre el caso en que los dos puntos más pesados de la cuádrupla son consecutivos en `σ` y están en pares distintos." Correcto, pero "consecutivos" se decide en el momento de insertar. §6 lo aclara.
3. §7: la explicación de la variante `temprano` antes de `tardío` es incompleta (ver E, detalle 3).
4. §2: "La posición `A_i` es de dos etapas: la del punto más pesado de cada par." Falsa para el par `{p, q}` de `Q_0`. No afecta la prueba (ver C).
5. §0, fila EV: "`0` fallas". Mi control propio lo reproduce. No es una afirmación excesiva.

No hallé frases que afirmen un resultado matemático no probado. El Teorema D, tal como está enunciado en §1, queda probado con las herramientas del informe y los resultados de `RESULTADO.md` §1 a §4.

---

## Control por cómputo propio

Programas escritos desde cero, con biblioteca estándar. No leí los programas del autor.

| Programa | Qué hace | Casos | Fallas | Tiempo |
|---|---|---:|---:|---:|
| `revision_disj_des.py` | Control del verificador con el núcleo de G1 | 2.000 en cámara / 2.000 fuera | 0 / 2.000 (esperado) | 9 s en total |
| `revision_disj_des.py` | DES con (D1) y (D2) | 20.000 | 0 diferencias | |
| `revision_disj_des.py` | DES sin (D1) / sin (D2) | 3.000 / 3.000 | 166 / 905 diferencias | |
| `revision_disj_cons.py azar 2000 13` | Teorema D, `m = 1..3`, 0 a 3 privados, 6 familias | 2.000 | 0 numéricas, 0 en cámara | 9 s |
| `revision_disj_cons.py azar 3000 29` | Idem, otra semilla | 3.000 | 0 numéricas, 0 en cámara | 7 s |
| `revision_disj_cons.py exh` | `m = 2`, sin privados, los `40.320` órdenes de pesos `1..8`, con las 2 bases | 80.640 filas | 0 numéricas, 0 en cámara | 61 s |
| `revision_disj_ejemplos.py` | Ejemplos de D y E con traza | 3 | 0 | <1 s |
| `revision_disj_ejemplos.py` | Controles negativos: R1 siempre / orden `r, pe, ql` / mover `A` | 600 c/u | 291 / 438 / 286 | <5 s |
| `revision_disj_momento.py` | Privado dentro de una receta (G.1) | 1.500 / 1.500 | 302 / 443 | <10 s |

Familias de pesos: racionales uniformes, enteros `1..3` (muchos empates), potencias de 2, privados más pesados que todo, una cuádrupla mucho más pesada, valores en `{0,1,2,10,100}`.
Cada instancia: base `Q_0` al azar, orden de inserción al azar, privados entre recetas.
"En cámara": `(F)` y `(NA)` en cada rayo extremo de la cámara cerrada del orden refinado, con el primer punto libre.

Implementación desde el texto: **sí, sin adivinar**, salvo dos lecturas que anoto.
- Adyacencia: leí "con `α` y `β` agregados" (F, detalle 3).
- "En cualquier momento": leí "entre recetas". La lectura literal falla (G.1).
- El texto no dice cómo romper empates. Usé un desempate al azar. Cualquier refinamiento sirve, como dice §6.

Comparación con los `.log` del autor (leídos al final): coinciden en cifras de orden (3.800 al azar, 40.320 exhaustivo, 0 fallas) y en los controles negativos (R1 siempre falla; orden `r, pe, ql` falla mucho). Mis cifras de negativos son propias y de otra muestra.

---

## Veredicto global

- El Teorema D es correcto para cuádruplas disjuntas, todo `m`, cualquier cantidad de privados y todo peso `≥ 0`.
- LOC, HF, DES, R1 y R2 son correctos. No hallé errores matemáticos ni contraejemplos a lo enunciado.
- Hay un hueco de redacción: "privados en cualquier momento" es falso dentro de una receta. Se corrige con tres palabras.
- El resto son detalles de redacción (lista en A a G). Ninguno toca la prueba.

---

## Relectura de las correcciones (4 de diciembre)

Leí solo el diff de las correcciones y el contexto de cada cambio.

| # | Observación | (a) Aplicada | (b) Texto nuevo |
|---|---|---|---|
| 1 | Privados "en cualquier momento" | Sí: §3 Paso 1 y §6 | Correcto |
| 2 | Etapa de `A_i` | Sí: §2 y DES | Correcto |
| 3 | `x ≠ r_1` y pesos `≥ 0` | Sí: §0, §1, §6 | Correcto |
| 4 | Adyacencia con `α` y `β` | Sí: §3 | Correcto |
| 5 | Prefijo viejo de R2 | Sí: §5 | Correcto. Cubre el caso `r_j = γ` |
| 6 | Explicaciones incompletas | Sí: LOC, HF (2), R2 (f), §7 | Correcto, con un detalle en (f) |

Textos nuevos revisados.
- **LOC ampliado.** Enunciado y prueba correctos. La frase "dos configuraciones con el mismo `σ`, las mismas fichas y el mismo orden restringido dan las mismas desigualdades" es lo que usa DES.
- **R2 (f).** Las tres afirmaciones son ciertas.
  - Antes de `g_{r_j}` no hay posiciones de la etapa `r_j` ni de la etapa `δ`.
  - Las `g_x` anteriores son de etapas `x ≠ r_j`.
  - Detalle: "las `g_t` están justo antes de anclas fuera del prefijo viejo" no dice por qué eso las pone después de `g_{r_j}`. Falta: "los bloques van justo después del prefijo viejo; toda posición vieja fuera del prefijo va después de todos los bloques". Es un detalle de redacción, no un error.
- **§7, variante `temprano` antes de `tardío`.** Correcto. En `y → α`, `tardío` (etapas `x ≻ β`) queda entre `g_y` y `g_α`. En `β → w`, `temprano` (etapas `x ≺ α`) queda entre `A` y `g_w`. Ninguno es relevante ahí.
  - Control con mi código (`revision_disj_variante.py`): `3.000` instancias, `496` usos de la variante, `0` fallas en pesos concretos y en cámara.

Otras observaciones sobre el diff.
- La nueva sección "Correcciones tras la revisión" es fiel a esta revisión.
- Dice "no cambió ningún enunciado matemático salvo pesos `≥ 0`". El Paso 1 también cambió, pero es parte de la construcción y ya figura como cambio 1. Aceptable.

Veredicto: las seis correcciones están bien aplicadas. El texto nuevo no introduce afirmaciones falsas. Queda un detalle de redacción en R2 (f).
