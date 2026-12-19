# Herramientas generales para el caso ponderado

Fecha: 30 de noviembre de 2026. Autor: Claude Opus 5.5 (Anthropic). Ningún humano revisó este texto.
Carpeta: `avances-2026-11-30/herramientas/`. Notación de `RESULTADO.md` (raíz), secciones 2 a 4.

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| H1 | Fórmula de cajas: `H_N = Σ_T y^{D(T)} [a_p][a_q][a_r]` sobre las ternas no colineales. | **Probado sin computadora**. Control: 150 de 150 casos (`cajas_actividad.py`) |
| H2 | Lema de la cara: un certificado cuya cara `z = 0` es una escalera de `N/p` admite todo peso de `p`. | **Probado sin computadora**. Generaliza "el peso de `p_1` es arbitrario" (Teorema 3) |
| H3 | Lema de clases extremas: si la clase de `x` queda siempre en la misma punta hasta su borrado, el peso de `x` es libre. | **Probado sin computadora** |
| H4 | Corolario: en la pila del Teorema 5, los puntos de la primera recta larga recorrida admiten pesos arbitrarios. | **Probado sin computadora** (consecuencia de H3) |
| H5 | Esquinas como coloreos: toda esquina de una pila o de un arreglo es `Σ_p a_p e_{χ(p)}` para un coloreo `χ: P → {1,2,3}`. | Observación, con prueba breve |

## 1. H1: fórmula de cajas por actividad externa

Fijá un orden total de los puntos. Ordená los elementos de `N` clase por clase, en ese orden.
Para una terna no colineal `T = {p, q, r}` y un punto `c ∉ T`, sea `C(c, T)` el circuito fundamental por clases:

- `{c, u, v}` si `c` está en la recta de dos puntos `u, v` de `T`;
- `{c, p, q, r}` en otro caso.

`c` es **activo** respecto de `T` si es el mínimo de `C(c, T)`. Si no, es **pasivo**.
Sea `D(T)` la masa de los puntos pasivos.

**H1.** `H_N(y) = Σ_{T no colineal} y^{D(T)} [a_p]_y [a_q]_y [a_r]_y`.

*Prueba.* Vale `H_N(y) = Σ_B y^{n − 3 − e(B)}`, donde `B` recorre las bases de `N` y `e(B)` es su actividad externa.
Una base elige un elemento en cada clase de una terna no colineal `T`.
Si elige la copia `i`-ésima de la clase `p`, las `i − 1` copias anteriores son activas. Las posteriores son pasivas.
Un elemento de otra clase `c` es activo si y solo si `c` es activo respecto de `T`. Su circuito fundamental es el de las clases.
Sumá sobre las elecciones: aparece `[a_p]_y [a_q]_y [a_r]_y` multiplicado por `y^{D(T)}`. ∎

Lectura:

- `|Γ| = #bases = Σ_T a_p a_q a_r`. Cada terna aporta una caja de lados `a_p, a_q, a_r`.
- En una pila, la capa de `j_s` es una unión disjunta de cajas: una por terna con primer borrado `j_s`.
- Problema equivalente natural: ubicar una caja por terna, sin solapes, en grado `D(T)`, formando un ideal de orden puro.

## 2. H2: lema de la cara

**H2.** Sea `Γ` un certificado de `(N, a)`. Suponé que su cara `F = {(u,v) : (u,v,0) ∈ Γ}` es una escalera de `N/p`.
Entonces `Γ⁺ = (Γ + e_3) ∪ (F × {0})` es un certificado de `(N, a + e_p)`. Su cara `z = 0` es otra vez `F`.

*Prueba.* `Γ⁺` es un ideal de orden: bajar `z` desde la parte desplazada cae en `Γ + e_3` o en `F × {0}`.
Función de Hilbert: `y H_{(N,a)} + H2(N/p) = H_{(N, a+e_p)}` (Lema 2 de la raíz, un elemento por vez).
Pureza: los máximos de `Γ + e_3` tienen grado `n − 2`. Todo `(u,v,0)` con `(u,v) ∈ F` está debajo de `(u,v,1) ∈ Γ⁺`. ∎

Notas:

- La pureza obliga a `F = cara de Γ`. No sirve una escalera más grande ni más chica.
- Con tres direcciones caben a lo sumo tres puntos así. Ese es el límite del método.

## 3. H3: lema de clases extremas

**H3.** Sea `(j_1, π_1), …, (j_k, π_k)` una pila anidada de `(N, a)`. Sea `x` un punto y `s_x` su etapa de borrado (`s_x = k + 1` si `x` queda en la recta final).
Suponé que, en toda etapa `t < s_x`, la clase de `x` es la última de `π_t`. Entonces el mismo tipo de pila está anidado para `a + c·e_x`, para todo entero `c ≥ 0`.
Vale lo mismo si la clase de `x` es siempre la primera.

*Prueba.* Usá el Lema 4: cada corte `l'` de la etapa `t+1` necesita un corte `l` de la etapa `t` con `l' ≤ l ≤ l' + a(j_{t+1})`.

- Transiciones con `t + 1 < s_x`: la última clase no entra en ningún corte. Los cortes y la ventana no cambian.
  Si la clase es siempre la primera, todos los cortes de las dos etapas suben `c`. Las desigualdades no cambian.
- Transición `s_x − 1 → s_x`: la ventana pasa de `a_x` a `a_x + c`. Los cortes de la etapa `s_x` no contienen a `x`.
  Si la clase era la última, `l` no cambia y la ventana crece. Si era la primera, `l` sube `c` y la ventana también.
- Transiciones posteriores: `x` ya no está. ∎

**H4 (corolario).** En la construcción del Teorema 5 (raíz, sección 9), sea `u_1` la primera recta larga recorrida.
Sus puntos admiten pesos arbitrarios. Los demás puntos pesan 1.

*Prueba.* Un punto `x ∈ u_1` se borra durante el recorrido de `u_1`. Antes de su borrado, los centros son puntos de `u_1`.
En esas etapas la clase de `x` es la clase de `u_1`, que queda en la punta asignada. Aplicá H3 a cada punto, uno por vez. ∎

## 4. H5: esquinas como coloreos

- En una pila, la esquina del corte `L` de la etapa `s` es `(W_s − a(L), a(L), c_s)` más `(1,1,1)` según la convención.
  Es `Σ_p a_p e_{χ(p)}` con `χ = 3` en los borrados, `χ = 2` en `L` y `χ = 1` en el resto.
- En un arreglo tropical, la esquina de la región `F` es el tipo estricto `s(F) = Σ_p a_p e_{φ_F(p)}`.
- Un certificado es entonces un conjunto de `β` coloreos, que puede depender de los pesos.
- Al subir `a_x`, cada esquina se mueve en la dirección `χ(x)`. Si todas las esquinas dan el mismo color a `x`, vale H2.
- `ar-generico` probó que Fano y no-Fano no tienen un conjunto de coloreos válido para todos los pesos.
  Por lo tanto el certificado debe depender de los pesos.

## 5. Archivos

- `cajas_actividad.py`: control de H1 en Fano, `AG(2,3)`, `U_{3,5}` y espacios con recta de 4 puntos, con pesos al azar.
