# Informe 2: revisión hostil de `PRUEBA_COORDINADOR.md`

Fecha: 29 de noviembre de 2026, 06:10 UTC.
Revisor: segundo revisor independiente. Trabajó solo.
Versión revisada: la actualizada (Hecho 1 versión 2, Paso 5 versión 2).
No edité el archivo revisado.

## Veredicto global

**Probado salvo detalles.** Los detalles son de redacción. Ninguno cambia el enunciado. Lista en la sección final.

## Respuestas

### 1. Complejo X: correcto.
- Cada región es una intersección no vacía de sectores abiertos, uno por recta.
- Cada sector es convexo en el sentido usual: dos semiplanos abiertos `q_i − q_j > c_i − c_j`.
- Luego cada región es convexa, conexa y sin agujeros. Las componentes de `P − ∪L_p` son estas intersecciones.
- Cada arista abierta es un segmento de rayo dentro de sectores de las otras rectas. Es convexa.
- El arreglo es un complejo poliédrico. La clausura de una celda acotada es acotada. Sus caras son acotadas.
- `X` es un subcomplejo poliédrico, luego un complejo CW regular.
- Todo vértice del arreglo (ápice o cruce) es una celda acotada. Todo vértice está en `X`.

### 2. Etiquetas (Pasos 1 a 3): correcto.
- Paso 1: si `τ ⊂ S_i(c_p)`, un entorno toca `σ`. `σ` no está en `L_p`, porque su clausura contiene a `τ`. Luego `σ ⊂ S_i(c_p)`.
- Lema de cruce: correcto. Si `f_j(0)` no es el máximo, no hay cruce. Si hay cruce, antes del cruce `f_j` es el máximo.
- Paso 2: verifiqué los tres casos. `s(e)_j = s(u)_j` y `s(e)_i = s(u')_i` para `i ≠ j`. Ningún otro ápice cae en `L_p` (Hecho 1).
- Paso 3: la clausura de `F` es la intersección de las clausuras de los sectores. Son desigualdades `q_a − q_b ≥ c`.
- Un conjunto así es cerrado por mínimo coordenada a coordenada de representantes. Lo verifiqué.
- Con `f¹_i = f²_i = 0`: `u_i = 0` y `u_j ≤ f¹_j`. Luego `u` maximiza `q_i − q_j`. Igual con `k`.
- `u` está en `S_i(c_q)` para `q ∈ G_i`, con desigualdad estricta. Luego `s(u)_i ≥ s(F)_i`.
- `u` maximiza una función lineal no constante. Luego `u ∈ ∂F`. `∂F` es la unión de caras de `F`, todas acotadas.
- Si `u` está en la arista abierta `e`: `s(u) = s(e)`. El Paso 2 da un extremo `w` con `s(w)_i = s(e)_i`, para cada `i`.
- `w` es vértice de `F`. El Paso 1 da `s(w) ≤ s(F)`. Luego `s(F) = max_w s(w)`.

### 3. Paso 4 y contracción: correcto.
- La convexidad tropical en `P` está bien definida. Cambiar representantes desplaza `λ` y `μ`.
- `R_b` es cerrado: `{s_i > b_i}` es una unión finita de intersecciones de sectores abiertos.
- `R_b` es tropicalmente convexo: la prueba es correcta. Revisé la desigualdad encadenada.
- Cita de Develin–Sturmfels: no la verifiqué textualmente. La versión 2 ya no la usa.
- Prueba directa de la versión 2: correcta. `W` es tropicalmente convexo (desigualdades de diferencias). `K = R_b ∩ W` también.
- `h_t(q) = max(q, p_0 + t(1,1,1))` con `q_3 = 0` fijo. Es continua en `(q, t)`. Está en `K` por convexidad. `K` acotado da `T`.
- Alternativa sin ventana: la misma homotopía con `t` entre `min_i(q_i − p_{0,i})` y `max_i(q_i − p_{0,i})` contrae `R_b` entero.

### 4. Paso 5 (versión 2): correcto.
- `s` es constante en cada celda abierta. El Paso 1 da clausura por caras. `R_b` es unión de celdas cerrada por caras.
- No hay regiones en franja: el arreglo no contiene una recta completa. Los rayos solo van en direcciones `−e_1, −e_2, −e_3`.
- Luego el borde de una región no acotada es un camino: rayo, aristas acotadas (quizás ninguna), rayo.
- `F ∩ W` es un disco. El arco abierto `α_F` está solo en la clausura de `F ∩ W`. El colapso es una retracción por deformación.
- Después, el extremo de cada rayo truncado sobre `∂W` es libre. Si la región vecina no está en `R_b`, ese extremo ya era libre.
- Caso con solo celdas no acotadas: `R_b` contiene siempre el vértice de cada rayo. Ese vértice es una celda acotada. `B_b ≠ ∅`.
- Ejemplo: `R_b` = un rayo y su vértice. Entonces `B_b` = el vértice. Contráctil.
- La versión 1 decía "el arreglo es un cono". Era falsa: los rayos son paralelos. La versión 2 la corrige.

### 5. Paso 6: correcto.
- `X_{≤b}` = celdas acotadas `σ` con `s(σ) ≤ b` = celdas acotadas contenidas en `R_b` = `B_b`.
- Si `R_b = ∅`, `X_{≤b} = ∅`. Si `R_b ≠ ∅`, contiene un vértice y `B_b` es contráctil. Vale para todo `b ∈ N^3`.

### 6. Paso 7: correcto.
- Un rayo con `k` cruces lleva `k` aristas acotadas. Con `k = 0` lleva 0. La suma da `d_p` aristas.
- Todos los cruces en un rayo: `d_p` aristas, todas sobre ese rayo. Correcto.
- El ápice es vértice de `X` siempre. Contribuye `−y^{n−a_p}`. Neto: `(d_p − 1) y^{n−a_p}`.
- `d_p ≥ 1` si `m ≥ 2`, porque dos rectas siempre se cortan (Hecho 1). La fórmula no lo necesita.
- Euler: `(#cruces + m) − Σ d_p + β = 1`. Correcto.

### 7. Paso 8: correcto en (i) a (iv).
- (i) Derivación propia. `h_{M*}(y) = y^{n−r} T_M(1, 1/y) = Σ_{A generador} y^{n−|A|}(1−y)^{|A|−r}`.
  Con `B = E − A` y `[cl(E − B) = E] = Σ_{F ⊇ E−B} μ(F, E)`: `(1−y)^r H = Σ_F μ(F, E) y^{n−|F|}`.
  En rango 3: `μ(E,E) = 1`, recta `L`: `−1`, punto `p`: `d_p − 1`, vacío: `−β`. Coincide con (b).
  Los bloques de `N_A` son exactamente los cruces, incluidos los de 2 puntos.
- (ii) `(F⊗k)` en multigrado `b`: el diferencial conserva el multigrado. Ninguna arista tiene grado total `n`.
  Luego `Tor_3(R/I)_b` = regiones con `s(F) = b`. Todo `Tor_3` está en grado `n`.
- (iii) `Tor_3(R/I, k)_b ≅ soc(R/I)_{b − (1,1,1)}` por el complejo de Koszul. Los monomios del zócalo son `x^{s(F)−(1,1,1)}`.
  Consecuencia: regiones distintas tienen etiquetas distintas, y `s(F) ≥ (1,1,1)`.
- (iv) En un álgebra monomial artiniana, el zócalo son los maximales de `Γ`. Nivel implica maximales del mismo grado. Luego `Γ` es puro.
- Artiniana: `Hilb` es polinomio. Luego `β ≥ 1` y `pd = 3`.

### 8. Hipótesis: se arregla así.
- `m ≥ 4` sobra. Lo necesario es "no hay un bloque con todos los puntos" (rango 3).
- Con `m ≥ 4`, PG y el Hecho 2 dan rango 3 automáticamente.
- `m = 3` genérico (triángulo): `N_A = U_{3,3}`, rango 3. El teorema vale. Cómputo: 5 casos correctos.
- `m = 3` concurrente: un cruce con `s(v) = 0`. Luego `I_A = R` y `R/I_A = 0`. El teorema falla, como debe.
- Si `N_A` tiene rango 2, la fórmula (b) da numerador 0. El enunciado debe pedir rango 3.
- Arreglo: reemplazá "`m ≥ 4`" por "`m ≥ 3` y no todas las rectas pasan por un punto".

### 9. Alcance: correcto.
- Hecho 2: por `v` pasan solo rectas con `c = v + t e_j`. Dos con el mismo `j` violan PG. Máximo 3. Correcto.
- Hecho 1 versión 2: verifiqué las ecuaciones. `v − c_p ≡ −(d_β − d_γ)e_γ` y `v − c_{p'} ≡ −(d_α − d_β)e_α`. Correcto.
- Dualidad: los rayos de la recta min de ápice `v` son `v + t e_j`. Luego `v ∈ ρ_j(c)` si y solo si `c` está en el rayo `j` de la recta min de `v`.
- Bajo PG, tres ápices sobre una recta min caen uno en cada rayo. Ninguno cae en el ápice (Hecho 1). La frase es correcta.

## Cómputo

Programa: `revision/continuacion/arreglos-29/r2_betti.py`. Salidas: `r2_log.txt`, `r2_log_extra.txt`.
- Arreglos con 1 a 4 cruces triples, apices enteros, PG verificada, pesos en {1..4}.
- Celdas por muestreo en la triangulación de alcobas. Acotada si el tipo cubre {1,2,3}.
- Betti de `R/I_A` por el complejo de Koszul superior `K^b` (Miller–Sturmfels, Teorema 1.34), sobre Q, en la grilla del mcm.
- Predicción: `β_1` = etiquetas de cruces; `β_2` = etiquetas de aristas menos etiquetas de ápices; `β_3` = etiquetas de regiones.
- Resultado: 42 arreglos con `m ≥ 4` (de 4 a 15 rectas, hasta 7 cruces triples) y 5 triángulos. Igualdad exacta multigraduada en todos.
- También en todos: Hilbert = numerador de bloques, zócalo = `{x^{s(F)−1}}`, `Γ_A` puro, artiniana, `β` = regiones.
- Tres casos `m = 3` concurrentes dieron `I_A = R`, como predice la pregunta 8.
- No hay M2, Singular ni sage instalados.

## Detalles a arreglar

1. Marco: cambiá "`m ≥ 4`" por "`m ≥ 3`, sin bloque total". Ver pregunta 8.
2. Paso 4: la cita de Develin–Sturmfels no se verificó. Basta la homotopía `h_t` del Paso 5.
3. Paso 5: aclarar que el borde de `F` puede no tener aristas acotadas (cuña de dos rayos). El argumento no cambia.
4. Paso 8: citar la derivación de (i) en el texto. Hoy remite a `WEIGHTED_RESULTS.md`. La derivación de la pregunta 7 alcanza.
5. Paso 8 (ii): escribir el argumento por multigrado de `F⊗k`. "Ninguna cancelación toca el último módulo" es correcto pero breve.
6. Corolario: si el dual tiene lazos (coloops de `M`), quitarlos. No cambian el vector `h`.
7. No revisé el enunciado sobre "tipo universal" del Corolario.
