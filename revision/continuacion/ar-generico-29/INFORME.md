# Revisión de `avances-2026-11-29/ar-generico/RESULTADO.md`

Fecha: 29 de noviembre de 2026, 07:22 a 07:30 UTC. Revisor: agente de IA independiente. Sin revisión humana.
Citas aceptadas sin revisar: Teorema A, Teoremas B y B′, Lema 1 de `../arreglos`, Prop. NF, Prop. 4.2 de `../general`.

## Veredictos

| # | Enunciado | Veredicto |
|---|---|---|
| Obs. 1 | (H) equivale a `Φ_A = ι_*Φ_N` formal | probado salvo detalles (1) |
| Lema 1 (i) | cada grupo es monocromo en cada región acotada | probado |
| Lema 1 (ii) | sin recta tricolor | probado |
| Cor. 1 | tipo universal en el cono `a ≥ g` | probado |
| Teo. 1 | Fano y no-Fano: ningún arreglo con asignación cumple (H) | probado (con las citas) |
| Teo. 1′ | basta escalar cada grupo | probado salvo detalles (2) |
| Teo. 2 | `Φ_A = ι_*Φ_N` formal no realiza Fano con ningún `a` | probado |
| "Lectura" del Teo. 2 | toda realización necesita coincidencias de masas en `Φ_A` | hueco (3) |
| Teo. 3 | `a = 2^p`, `b` con sumas parciales distintas: imposible | probado |
| Teo. 4 | `a = 2^p`, posición general: imposible | probado (con Teorema B) |
| Teo. 5 | `a = 2^p`, `Φ_A` matroidal: imposible | probado; `k = 8` confirmado por un cómputo propio (4) |
| Sección 5, viñeta "AR universal" | "un arreglo fijo con asignación realiza `(N,a)` para todo `a`" es falsa | dice más de lo probado (5) |
| Sección 5, "equivale a pedir un tipo universal" | equivalencia | hueco: solo vale la implicación (H) ⇒ tipo universal |
| Conclusión (b) | falsa en una forma natural más fuerte; abierta en la literal | correcta si la forma fuerte es (H); mal enunciada en la sección 5 (5) |
| Sección 6 | caso `b = b(a)` abierto | no revisado en detalle; el autor no afirma nada probado |

## Detalles

**(1) Observación 1.** Un solo `b` con sumas parciales distintas basta para igualar coeficientes.
"Abierto no vacío" de vectores enteros no garantiza ese `b`: una bola chica puede contener solo `(1,…,1)`.
Corrección: pedir un cono abierto, o un conjunto con algún `b` de sumas distintas.
El resto está bien: `Φ_A(E) = 0` porque `K(0) = 1`; los soportes son no vacíos; `β_A = β` sale de `K(1) = 0`.

**Lema 1, línea por línea.** El arreglo (ápices) queda fijo y solo varían los pesos. Las regiones acotadas no dependen de `b`.
- Caja de `F` con lados `s(F)_i ≥ M`: al menos `M^3` monomios. Está en `Γ_A` por el Teorema A (c). Correcto.
- `|Γ_A| = #bases(N, a(b))`. Cada terna no colineal tiene un punto fuera de la recta pesada. Luego `O(M^2)`. Correcto.
  Los casos con puntos repetidos (`u, v ∈ G_p`) dan `a_p ≈ 2M`. La cota `O(M^2)` sigue. Tres en un grupo: `O(M)`.
- Paso "monocromo": con `p = q` o `{p, q}` en una recta, `G_p ∪ G_q` usa a lo sumo dos colores.
  Si `G_p` usa `{X, Y}`, todo grupo cae en `{X, Y}`. La región acotada tendría dos colores. Contradice el Lema 1 de `../arreglos`. Correcto.
- (ii): tres puntos distintos de una recta con tres colores dan la contradicción. Correcto.

**Teorema 1, contradicción final.** `a = M·(1,…,1)` con `M ≥ max g_p` está en el cono.
`K_N = 1 + O(y^{4M})`: las rectas dan `y^{7M−3M}`. Luego `Γ_A` tiene todos los monomios de grado `3M`.
Cada `φ_F` es sobreyectivo (región acotada con tres colores y grupos monocromos). Tiene una clase `{p}`. Ese lado vale `M`.
El exponente máximo en ese lado es `M − 1`. Luego `x^M y^M z^M` no está en ninguna caja. `Γ_A` es la unión de las cajas. Correcto.
No-Fano: las particiones de 7 en tres partes son (5,1,1), (4,2,1), (3,3,1), (3,2,2). La lista está completa.

**(2) Teorema 1′.** Faltan tres detalles.
- El paso "monocromo" no se transfiere. La tercera clase de color puede venir de `b_0` o de rectas fuera de los soportes.
  Arreglo: si los soportes usan dos colores en total, el tercer lado de la caja es `O(1)`. La caja falla igual.
- `b(λ)` debe ser positivo para todo `λ`. Con `λ_s = 0` hace falta `b_0 > 0` en cada grupo.
- `M` debe ser múltiplo de cada `β_p(G_p)`. Faltan las constantes, como dice el autor.

**(3) Lectura del Teorema 2.** "Sin coincidencias" (soportes de `Φ_A` con masas distintas) no implica `Φ_A = ι_*Φ_N`.
Las masas distintas dan una biyección entre términos. No dan `S_L = ∪_{p∈L} S_p`.
El Teorema 2 excluye solo la igualdad formal con una asignación. El Teorema 3 excluye `b` con todas las sumas distintas.
El caso intermedio queda fuera: soportes de masas distintas, `b` con sumas repetidas, `Φ_A` no de la forma `ι_*Φ_N`.
La viñeta "AR sin coincidencias (falsa)" de la sección 5 tiene el mismo problema de nombre.

**Teorema 3.** Revisé la inducción. Un elemento `c < 2^{k+1}` repite una suma de `{1, …, 2^k}`.
La masa `2^{k+1}` usa entonces un elemento `≥ 2^{k+1}`, que vale `2^{k+1}`. `n_A = 127` sale del grado del zócalo.
El Paso 2 iguala coeficientes con la biyección. El Teorema B′ y la Prop. 4.2 cierran. Correcto.

**Teorema 4.** `β = 1 − k + C(k,2) − t`. Revisé `k ≤ 5`, `k = 6`, `k = 7`, `k ≥ 8`.
Masa 1: solo puntos de peso 1 aportan. Hace falta un punto con `d = 3`, compartido. Masa 2: aportes de 3 o 4. Correcto.

**(4) Teorema 5.** Revisé la fórmula `β(N') = β(N'∖e) + d_e − 1`, la cota `k ≤ 10` y los casos `k = 9`, `k = 10`.
El caso `d_e = 2` da `β = m_1 m_2`. La igualdad `β = k − 2` da casi-pluma. Correcto.
Control propio (`k8.py`): con `k = 8` y `β = 8`, los tamaños de rectas posibles son 6 multiconjuntos.
En ninguno existen las rectas de 3 o más puntos con cortes de a lo sumo un punto. Coincide con `m8.txt`.
Los casos `k = 6` y `k = 7` quedan por el cómputo del autor (no repetido).

**(5) Conclusión.** Lo probado falso es (H): un arreglo y una asignación fijos que realizan `(N, a(b))` para todo `b`.
También (H′), salvo detalles. La viñeta dice "para todo `a`". Esa forma permite elegir `b` según `a`.
Es el caso de la sección 6, que el propio autor declara abierto. La viñeta contradice la sección 6.
Enunciado correcto: "AR es falsa si se pide un arreglo con asignación que funcione para todos los pesos de las rectas".

## Qué queda excluido para `(Fano, 2^p)` y qué queda abierto

Excluido de verdad:
- `b` con todas las sumas parciales distintas (Teorema 3).
- `Φ_A = ι_*Φ_{Fano}` para alguna asignación, con cualquier `b` (Teorema 2).
- `Φ_A = Φ_{N'}` para un espacio lineal `N'` sobre `E`; incluye la posición general (Teoremas 4 y 5).

Abierto: arreglos con `Φ_A` no matroidal, que no es `ι_*Φ_{Fano}`, y con `b` con sumas parciales repetidas.
El cómputo del autor no decide este caso (la búsqueda no escala a masa 127).

## Archivos

- `k8.py`: control del caso `k = 8` del Teorema 5.
