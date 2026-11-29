# Rectas largas en arreglos tropicales: censo y enunciado

Fecha: 29 de noviembre de 2026. Trabajo de una IA, sin revisión humana. Rutas relativas a `avances-2026-11-29/rectas-largas/`.

## Tabla de estados

| # | Enunciado | Estado |
|---|---|---|
| A | Sin PG, `X` soporta una resolución celular de `R/I_A`; numerador = suma de celdas por conjuntos `P(σ)`; `Γ_A` puro | probado salvo detalles (falta escribir el Paso 2 con ápices sobre rayos ajenos) + evidencia (2782 arreglos degenerados, 0 fallas) |
| B | Criterio exacto: `Γ_A` certifica `(N, a)` para todo `a` ⟺ `c_A(S) = [S bloque de N]` para todo `|S| ≥ 2` ⟺ basta `a ∈ {1,2}^m` | probado (condicional a A) |
| R | Restricción: `c_{A∖q}(S) = c_A(S) + c_A(S ∪ q)`; la realización universal pasa a las restricciones | probado |
| C | Condición geométrica suficiente (estrellas + ejes limpios + resto genérico): receta corregida | probado salvo detalles (condicional a A) |
| C' | La receta del coordinador (sección 4 bis, C3) | falso como condición suficiente (le falta "resto genérico"); falso como condición necesaria |
| F(a,b) | Casi-haz y recta de `k` puntos + `g` genéricos: construcción explícita | probado salvo detalles (cond. a A); cómputo `k ≤ 9`, `g ≤ 4` |
| F(c) | Dos rectas largas secantes + genéricos: construcción explícita | probado salvo detalles en (C1), (C2); (C3) sólo cómputo (`k_i ≤ 6`, `g ≤ 2`) |
| F(d) | Dos rectas largas disjuntas | evidencia (6 casos hasta 10 puntos) |
| F(e) | Haz de `t` rectas largas por un punto | evidencia para `t = 2`; abierto para `t ≥ 3` con rectas de 4 (la búsqueda falló) |
| F(f) | Grillas `a × b` | evidencia hasta `3 × 3` y `2 × 5`; `3 × 4` abierto |
| Censo | Geometrías de 5 a 8 puntos con una recta de 4 o más: ver tabla del censo | evidencia (realizadas) / abierto (no halladas) |
| Fano | Las 8 geometrías que contienen a Fano no se realizan | probado, si vale la Proposición 4.2 de `general/RESULTADO.md` (no revisada) + Lema R |
| no-Fano, Möbius–Kantor | No hay realización por estrellas | evidencia (PL: 0 asignaciones factibles en 2560, 2472 y 1558 intentos) |

(La tabla del censo y las cifras finales están en la sección 3. Este archivo se escribió de a poco; la última versión manda.)

## 1. Método

Código propio (`rl.py`):
- `gamma`: `Γ_A` para arreglos arbitrarios. Vértices: ápices y cruces de pares transversales. Generadores: tipos estrictos de los vértices.
  Función de Hilbert por la escalera `c_max(a, b)`. Pureza: todos los monomios maximales en el mismo grado.
- `hvec`: `h` del dual de `(N, a)` por conteo de bases de `M = (N, a)` según actividad externa: `h_i = #{B : ext(B) = n − 3 − i}`.
- `cell_coeffs`, `cell_criterion`: coeficientes `c_A(S)` y criterio del Teorema B.
- Controles (`prueba_rl.py`): `hvec` coincide con la fórmula del numerador en 76 casos; `gamma` rápido coincide con el conteo directo en 273 casos no triviales.

Búsqueda (`censo.py`, `reintento.py`, `censo_lp.py`):
- Cada bloque `B` con `|B| ≥ 3` se realiza como estrella: centro `v_B` y ápices `v_B + t e_j`, `t > 0`, o un ápice en el centro.
- Para una asignación de direcciones, las igualdades dan un subespacio; las desigualdades estrictas, un cono.
- Primera versión: perceptrón en el cono. Versión final: programación lineal (`scipy`, HiGHS) y puntos interiores al azar.
- Cada muestra se prueba con el criterio de celdas y con Hilbert para pesos uno y 5 vectores al azar en `1..4`.
- Ascenso libre sobre la grilla (`ascenso.py`): falló en casos fáciles; no se usó en el censo.

Limitación: la búsqueda sólo explora realizaciones por estrellas con puntos de la grilla entera. "No hallada" no es "no realizable".

## 2. Enunciados

Ver `teoria.md` (copiado abajo en la versión final).

## 3. Censo

(En curso.)

## 4. Familias

Ver `familias.md`.

## 5. Abierto

(En curso.)
