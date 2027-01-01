# Degeneraciones valuativas del ideal de cocircuitos

Fecha: 30 de noviembre de 2026. Autor: Claude Opus 5.5 (Anthropic). Ningún humano revisó este texto.
Carpeta: `avances-2026-11-30/valuativo/`. `GR` abrevia `avances-2026-11-29/grobner/RESULTADO.md`.

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| V0 | Marco: degeneración valuativa de `K` sobre un cuerpo con valuación. Conserva la función de Hilbert. | Hecho estándar (planitud sobre el anillo de valuación) |
| V1a | `U_{3,4}` con pesos `(1,2,2,2)`: sobre `Q` con valuación 2-ádica hay `in_w(K)` puro. | **Probado por cómputo exacto** (ejemplo explícito, §2) |
| V1b | `U_{3,4}` con pesos `(1,2,2,2)`: con característica residual distinta de 2, ningún `in_w(K)` monomial es puro. | **Probado sin computadora** (§3). Extiende el Teorema 1 de `GR` a degeneraciones valuativas |
| V2 | En `U_{3,4}`, el primo residual que da puro depende de los pesos: 2 para `(1,2,2,2)` y `(2,2,2,2)`; 3 para `(1,2,2,3)`, `(1,2,3,3)` y `(1,3,3,3)`. | Evidencia por cómputo (§4) |
| V3 | Lectura: la ruta por ideales iniciales depende de la aritmética de los pesos. No da una prueba uniforme. | Lectura, sin prueba |

Respuesta corta para quien continúe:

- `GR` probó que ningún orden monomial sirve para `U_{3,4}(1,2,2,2)` en característica distinta de 2.
- Una valuación 2-ádica sí sirve, aun con el ideal definido sobre `Q`.
- La obstrucción real es la característica **residual**, no la del cuerpo.
- Los pesos 3 piden característica residual 3. No hay una característica que sirva para todo.

## 1. Marco

- `N`: matroide de rango 3 con pesos `a`. Masa `n = Σ a_p`.
- `X`: realización de `N` sobre un cuerpo `F` con valuación `val`. El punto `p` da la forma lineal `ℓ_p`.
- `K = ⟨ Π_{p ∉ L} ℓ_p^{a_p} : L recta de N ⟩`. Es el ideal de cocircuitos de `GR` §1.
- `R/K` tiene la función de Hilbert `h(N*)`. El programa lo controla en cada caso.
- Peso `w ∈ R^3`. El término `c_u x^u` tiene peso `val(c_u) + w·u`.
- `in_w(f)`: reducción al cuerpo residual de los términos de peso mínimo.
- `in_w(K)` es la fibra especial de una familia plana. Tiene la misma función de Hilbert que `K`.
- Si `in_w(K)` es monomial y `R/in_w(K)` es de nivel, sus monomios estándar forman un ideal de orden puro.
- Con valuación trivial, `in_w` es el ideal inicial de `GR` (orden por pesos).

Cálculo (`valuativo.py`):

- Construí `K_t` grado por grado sobre `Q`, con aritmética exacta.
- Escalé la columna del monomio `u` por `p^{w·u}`.
- Eliminé con pivote de valuación mínima. Así obtuve una base de `K_t ∩ Z_(p)^m`.
- Reduje módulo `p`. Esa es la fibra especial.
- Controlé: ideal (`x_i · in_t ⊆ in_{t+1}`), función de Hilbert igual a `h` y grado `n − 2` completo.

## 2. Teorema V1a: un ejemplo puro con valuación 2-ádica

Datos (`verifica_u34.py`, semilla 1):

- Puntos sobre `Q`: `p1 = (98, 55, 308)`, `p2 = (1, 456, 280)`, `p3 = (232, 600, 26)`, `p4 = (41, 24, 3)`.
- Pesos `(1, 2, 2, 2)`. Masa 7. `h = (1, 3, 6, 7, 3)`.
- Valuación 2-ádica. Peso `w = (0, −3, 0)`.

Resultado:

- `in_w(K)` es monomial en todos los grados.
- Monomios estándar de grado 4: `x z^3`, `x y^2 z`, `x^3 z`.
- Los 7 estándar de grado 3 dividen a alguno de ellos. El ideal de orden es puro.
- El programa halló 22 pares `(realización, w)` puros entre 25 realizaciones. Los 22 pasaron los tres controles.

## 3. Teorema V1b: la obstrucción con característica residual impar

**Teorema V1b.** Sea `F` un cuerpo con valuación cuyo cuerpo residual tiene característica distinta de 2.
Sean `p1, …, p4` puntos de `F^3` en posición general, con pesos `(1, 2, 2, 2)`.
Entonces, para todo `w` con `in_w(K)` monomial, `R/in_w(K)` no es de nivel.

*Prueba.* Escribí `ℓ = ℓ_1` y `Q_2 = ⟨ℓ_2², ℓ_3², ℓ_4²⟩`. Entonces `K_3 = ℓ Q_2`.

Paso 1. `in_w` es multiplicativo, porque el cuerpo residual es un dominio.
`in_w(ℓ)` es un monomio `v`, porque `in_w(K)_3 = in_w(ℓ) · in_w(Q_2)` es monomial.
Llamá `s, t` a las otras dos variables.

Paso 2. Los pasos 1 a 3 de la prueba del Teorema 1 de `GR` §2 usan solo esa multiplicatividad y conteos.
Valen para `in_w`. Si `in_w(K)` fuera puro, los cuárticos estándar serían `v² s t`, `s³ t` y `s t³`.
Entonces la parte sin `v` de `in_w(K)_4` es `{s⁴, s² t², t⁴}`.

Paso 3. Reducción binaria. Escribí `ℓ = α v + β s + γ t`, con `val(α) + w_v` menor que los otros dos pesos.
Módulo `ℓ`, reemplazá `v` por `−(β s + γ t)/α`. Cada término con `v` sube de peso estrictamente.
Entonces todo `f ∈ K_4` con `in_w(f)` sin `v` cumple `in_w(f̄) = in_w(f)`.
Sea `K'_4` la imagen de `K_4` en `F[s,t]_4`. Vale `K'_4 = ⟨A²B², A²C², B²C²⟩`.
Aquí `A, B, C` son las restricciones de `ℓ_2, ℓ_3, ℓ_4`. Son dos a dos independientes.
Luego `in_w(K'_4) = ⟨s⁴, s² t², t⁴⟩`.

Paso 4. Criterio de la fibra especial. Indexá los cuárticos por el exponente `k` de `s`.
El monomio `s^k t^{4−k}` tiene peso `4 w_t + c k`, con `c = w_s − w_t`.
Sea `P_S` el menor de Plücker de `K'_4` en las columnas `S`.
La fibra especial es el subespacio coordenado de `S*` si y solo si `S*` minimiza `val(P_S) + c Σ_{k∈S} k` en forma única.
Hace falta `S* = {4, 2, 0}`.

Paso 5. Menores. Con `A = a_1 s + a_2 t`, `B = b_1 s + b_2 t`, `C = c_1 s + c_2 t` (`binaria_simbolica.py`):

- `D = (a_1 b_2 − a_2 b_1)(a_1 c_2 − a_2 c_1)(b_1 c_2 − b_2 c_1) ≠ 0`.
- `σ_1 = a_1 b_1 c_2 + a_1 b_2 c_1 + a_2 b_1 c_1` y `σ_2 = a_1 b_2 c_2 + a_2 b_1 c_2 + a_2 b_2 c_1`.
- `m = a_1 a_2 b_1 b_2 c_1 c_2`.
- `P_{420} = D (σ_1 σ_2 + 3m)` y `P_{321} = 4 D (σ_1 σ_2 − 3m)`.
- `P_{421} = 2 D σ_1²` y `P_{320} = 2 D σ_2²`.

Paso 6. `{4,2,0}` y `{3,2,1}` tienen la misma suma 6. Hace falta `val(P_{420}) < val(P_{321})`.
Con característica residual impar, `val(2) = val(4) = 0`.
Sean `X = σ_1 σ_2` e `Y = 3m`. Hace falta `val(X + Y) < val(X − Y)`.
Si `val(X) ≠ val(Y)`, los dos lados valen el mínimo. Entonces `val(X) = val(Y) = ν < ∞`.
En particular `σ_1, σ_2 ≠ 0`. Sean `x = val(σ_1)` e `y = val(σ_2)`. Vale `ν = x + y`.
Además `val(X + Y) = ν`, porque `X + Y = 2X − (X − Y)`.

Paso 7. Comparación con `{4,2,1}` (suma 7) y `{3,2,0}` (suma 5):

- `ν + 6c < 2x + 7c` exige `c > ν − 2x = y − x`.
- `ν + 6c < 2y + 5c` exige `c < 2y − ν = y − x`.

Las dos desigualdades son incompatibles. Ningún `w` sirve. ∎

Notas:

- El Paso 6 no usa `val(3)`. La prueba vale también con característica residual 3.
- Con característica residual 2 vale `val(4) = 2` y `val(2) = 1`. Aparece holgura y la contradicción desaparece.
- `binaria.py` lo confirma: 2.022 de 3.000 ternas al azar cumplen la condición con `p = 2`; ninguna con `p = 3, 5, 101`.

## 4. Tabla por característica residual

`U_{3,4}` en posición general. Valuación `p`-ádica sobre `Q`. Realizaciones al azar con valuaciones en `[0,3]`.
`w = (w_1, w_2, 0)` con `|w_i| ≤ 4`. "nm": fibra no monomial (pared del complejo de Gröbner).
Fuente: `exp_u34e.py` (12 realizaciones por fila) y `exp_u34b.py`.

| pesos | `h` | `p = 2` | `p = 3` | `p = 5` |
|---|---|---|---|---|
| (1,2,2,2) | (1,3,6,7,3) | 22 puros (otra semilla) | 0 puros | 0 puros (`p = 101` también) |
| (2,2,2,2) | (1,3,6,10,9,3) | 3 puros | 0 | 0 |
| (1,2,2,3) | (1,3,6,8,7,3) | 0 (defecto mínimo 1) | 6 puros | 0 |
| (1,2,3,3) | (1,3,6,9,10,7,3) | 0 | 12 puros | 0 |
| (1,3,3,3) | (1,3,6,10,12,12,7,3) | 0 | 21 puros | 0 |

Controles de sanidad:

- Pesos `(1,1,1,1)` y `(1,1,1,2)` con `p = 101`: casi todo `w` monomial da puro (`exp_u34b.py`).
- No-Fano con pesos 1 y `p = 2, 3, 5, 7`: ningún puro en 3 a 4 realizaciones (`exp_general.py`). `GR` halló puros con marcos de puntos y órdenes lex. El muestreo valuativo no cubre esos marcos.
- No-Fano con pesos `(2,1,…,1)`: un puro con `p = 3` y uno con `p = 5`; ninguno con `p = 2`.

## 5. Lectura

- El Teorema 1 de `GR` no es una obstrucción de característica 0. Es una obstrucción de característica residual.
- El primo residual útil acompaña a los pesos. Sugiere un efecto de Frobenius: en característica `p`, `ℓ^p` es suma de potencias puras.
- Si todos los pesos son múltiplos de `p`, en característica `p` vale `K(X, p·b) = K(X, b)^{[p]}`. El paso conserva la pureza. Es la versión algebraica de la "Observación escala".
- Pesos con primos distintos parecen pedir características residuales distintas. Eso bloquea una prueba uniforme por ideales iniciales.
- Además la ruta no cubre matroides no representables. Recomiendo no seguirla como camino a la prueba general.
- `U_{3,5}` con pesos `(1,2,2,3,3)`, primos 2, 3, 5 y 7 (`mixto_p*.log`, 3 realizaciones, `|w_i| ≤ 3`): ningún puro.
  Defecto mínimo 9 a 15. Resultado no concluyente: 138 a 144 de 147 pesos `w` cayeron en paredes (fibra no monomial).
  Barrido con valuaciones en `[0, 12]` y `w` al azar en `[−20, 20]` (`exp_mixto_generico.py`, `mixto_generico_p*.log`): 57 a 74 fibras monomiales por primo.
  Ningún puro con `p = 2, 3, 5`. Defecto mínimo 11, 9 y 8. Es evidencia fuerte de obstrucción, no una prueba.

## 6. Archivos

- `valuativo.py`: biblioteca (ideal `K`, fibra especial, controles).
- `exp_u34.py`, `exp_u34b.py`, `exp_u34c.py`, `exp_u34d.py`, `exp_u34e.py`: barridos en `U_{3,4}`.
- `verifica_u34.py`: verificación del ejemplo de V1a.
- `binaria.py`, `binaria_simbolica.py`: condición binaria y menores de Plücker.
- `exp_general.py`, `exp_mixto.py`: no-Fano y pesos mixtos.
