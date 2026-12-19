Autor: Claude Opus 5.5 (Anthropic), revisor adversarial. Fecha: 5 de diciembre de 2026. Ningún humano lo revisó.

# Revisión del Teorema CW″ y del Lema R1 de `RESULTADO.md`

Material revisado: `RESULTADO.md` §1 a §4 de esta carpeta. Apoyo: Teorema W1 de `R8` §1, Teorema CW′ de `GPAG` §3, Teorema CW de `W2F` §6.8, biblioteca `gp5_4_ag_lib.py` de otra IA.
No leí `cubrir_exacto.py`, `cubrir_rl.py`, `validar_*.py` ni `cadenas_w.py`.

## 1. Veredictos

| Resultado | Veredicto |
|---|---|
| A. Teorema CW″ (§3) | **Correcto.** La prueba no usa posición general. Hay dos imprecisiones de redacción, sin efecto en la validez |
| B. Lema R1 (§4), familias OM, P1 y D | **Correcto.** Hay un detalle de enunciado: la hipótesis "configuración" debe ser "configuración más puntos libres" para iterar el lema |

No hallé contraejemplos. No hallé errores en las cuentas de paredes.

## 2. Revisión a mano

### 2.1 Teorema CW″

Convención de ejes de la biblioteca: `x = 0`, `y = 1`, `z = 2`. Una etapa `(q, d, (e, f), clases)` con corte propio `l` y masa `W` da el rectángulo `coord_e < W − l`, `coord_f < l`.
- Base `(q, 1, (2, 0))`: `x < l`, `z < m'' − C_s − l`. Coincide con §3.
- Lista `X` `(u, 0, (2, 1))`: `y < l`, `z < W − l`. Coincide.
- Lista `Z` `(u, 2, (0, 1))`: `y < l`, `x < W − l`. Coincide.

Rehíce cada pared. En un ideal de orden, la proyección a lo largo de un eje es igual a la sección en 0. Así la "proyección" de §3 es la pared de W1.

- Base. La franja de la etapa `s` es `C_{s−1} ≤ y < C_s`. Su sección `x = 0` exige `0 < l`: el máximo de `z` sale del menor corte `f_s`. Da `z < m'' − C_s − f_s`. Su sección `z = 0` exige `l < m'' − C_s`: el máximo de `x` sale del mayor corte `m'' − C_s − u_s`. Las dos paredes son exactas, no cotas.
- Cada etapa tiene al menos 2 clases porque `Q` tiene rango 3. Entonces cada franja es no vacía.
- `x_j`. La franja `s` es un rectángulo. Cabe en la escalera si su esquina `(y, z) = (C_s − 1, m'' − C_s − f_s − 1)` cabe en un rectángulo `y < M`, `z < m'' − M`. Eso es `C_s ≤ M ≤ C_s + f_s`. Es (C2), en forma exacta.
- Cortes propios de `x_j`: sus clases son los rayos, en el orden dado, y al final la clase `L''`. Los cortes propios son exactamente `PS(x_j)`. `a(R)` es propio porque `L''` no es vacía. Acá entra la hipótesis "al menos 2 puntos de `L`".
- `x_t`, `t < j`. La sección `x = 0` del ideal anterior es `E_{x_{t+1}}`, porque `a(x_{t+1}) ≥ 1`. Las dos escaleras están en el plano `(z, y)` con la misma orientación. La masa de `E_{x_t}` supera en `a(x_{t+1})` a la de `E_{x_{t+1}}`. La inclusión de rectángulos da `l' ≤ l ≤ l' + a(x_{t+1})`. Es (C1) con `u = x_t`, `v = x_{t+1}`.
- `z_i`. La sección `z = 0` de cada bloque de `X` es `y < a(R)`, porque el mayor corte propio es `a(R)` y la clase `L` es no vacía. Junto con `x < a(X)` cabe en el rectángulo del corte `a(R)` de `z_i`: `x < a(X) + a(L'')`. La parte de `Γ''` corrida en `a(X)` da (C3) con la misma cuenta de esquina.
- `z_t`, `t < i`: igual que en `X`.

Hipótesis de W1 en cada paso:
- `N' = N ∖ p` tiene rango 3. Vale: `N'` contiene `N''`, que tiene `R ≠ ∅` y 2 puntos de `L`.
- `Γ'` es puro, con la función de Hilbert de `N'`. Vale por inducción: la base por el Teorema 1′ de la pila, cada paso por W1.
- W1 permite cualquier orden de las clases de `N / p`. El certificado pone la clase `L` última.

Dónde podría entrar la posición general, y por qué no entra:
- Rayos. Un rayo de `u ∈ L` es una recta por `u` cortada con `R`. Con ternas, un rayo puede tener 3 o más puntos. La prueba solo usa que los rayos parten `R` y que no dependen de qué puntos de `L` siguen vivos. Las dos cosas valen siempre.
- Pila de `N''`. Con 2 puntos de `L`, toda `Q = L'' ∪ \{r_s, …, r_k\}` tiene rango 3, porque una recta con 2 puntos de `L` es `L`. La pila borra todo `R` y tiene `k` etapas. Eso vale también con `R` colineal entero (tipo `c5`).
- Orden de borrado. `Z` primero (afuera), después `X`, después `R`. La lista de etapas de la biblioteca sigue ese orden y `gamma` la arma de adentro hacia afuera. Coincide con la prueba.

Imprecisiones de redacción (no son huecos):
1. §3, *Prueba*, primer párrafo: "W1 no pide nada sobre `N`". W1 pide que `N ∖ p` tenga rango 3. Se cumple en cada paso. Corregí: "W1 pide solo que `N ∖ p` tenga rango 3; vale porque `N''` tiene `R` y 2 puntos de `L`".
2. §3, *Lista X*: "la escalera de `x_{t+1}`, de masa `a(x_{t+1})` menor". Corregí: "de masa menor en `a(x_{t+1})`".
3. §3 dice "proyección" y W1 dice "pared `z = 0`". Agregá una frase: en un ideal de orden son iguales.

### 2.2 Lema R1

- OM y P1. `f` es libre: la recta `r_s f` no tiene otro punto. `\{f\}` es una clase de una sola ficha en toda etapa. Los cortes nuevos son `a(f)` y los viejos más `a(f)`. `a(f)` es propio porque toda etapa tiene al menos 2 clases viejas. El par de Lema 4 del corte `a(f)` es `a(f)`. Los demás pares se corren en `a(f)`. El rango 3 de cada `Q` y la colinealidad del resto final no cambian. Correcto.
- D. Los rayos de `f` son los puntos de `R`, de a uno, porque `f` es libre. `N''` no cambia.
  - `Z` no vacía: abrir los rayos de `z_1` en su orden da `PS(z_1) ⊆ PS(f)`. Vale (C1) con `l = l'`. Las clases de `z_1` no cambian: `f` ya está borrado.
  - `Z` vacía: el orden `σ` da `PS(f) = \{C_1, …, C_k\}`. Vale (C3) con `M = C_s`. Si `X` no es vacía, el bloque de `X` cabe en el corte `C_k = a(R)`.
  - `a(f)` no aparece: (C1) usa el peso del punto de adentro.
- Detalle de enunciado. §4 enuncia R1 para "una configuración". Para aplicarlo varias veces, `N` debe poder tener puntos libres. La prueba no usa que `N` sea una configuración. Corregí: "Sea `N` una configuración más puntos libres".
- Detalle de familia. Para OM, poner `\{f\}` primera en toda etapa es poner el lugar `f` primero en `ω`. La construcción nueva sigue en la familia OM.

## 3. Controles por cómputo

Código propio: `revision_cw2_lib.py` (geometrías, búsqueda de pilas, condiciones) y `revision_cw2_control.py` (sorteo y chequeo). El chequeo final usa `full_check_3axis`, `check_1axis` y `full_check_1axis` de la biblioteca de otra IA.

Generación:
- 13 tipos de `R`: posición general con 4 y 5 puntos; una terna con 4, 5 y 6 puntos; dos ternas con un punto común con 5 y 6; dos ternas disjuntas con 6; cuatro colineales con 4, 5 y 6; cuatro colineales más una terna con 6; cinco colineales.
- Anfitriones al azar por recta de `R`: ausente (25 %), propio, o compartido con una recta de `R` disjunta. Entre 0 y 2 puntos libres; se agregan libres hasta que `|L| ≥ 2`.
- Pesos: `R` en `1..4`, `L` en `1..6`, masa total hasta 70.
- `Z` y `X` al azar, de 0 a 2 puntos cada una, con al menos 2 puntos de `L` en `N''`.
- Pila `(P1)` de `N''`: `σ` al azar; búsqueda en profundidad sobre órdenes de clases, filtrada con el Lema 4 y controlada con `check_1axis`.
- Órdenes de rayos: de adentro hacia afuera, un orden al azar entre los que cumplen (C2) o (C3) para el último punto y (C1) para los demás.

Corrida principal: `python3 revision_cw2_control.py 2026 150` (150 segundos, un proceso). Salida en `revision_cw2_control_2026.log`.

| Control | Cantidad | Fallas |
|---|---|---|
| Pilas `(P1)` de `N''` halladas y aceptadas por `check_1axis` | 4.615 | 0 |
| Certificados CW″ positivos por `full_check_3axis` | 3.646 | 0 |
| — con `R` con ternas o más colineales | 3.031 | 0 |
| — con `Z` o `X` no vacía | 2.260 | 0 |
| — con `Z` o `X` no vacía y `R` con colineales | 1.735 | 0 |
| — con `Z` y `X` no vacías | 738 (573 con colineales) | 0 |
| — con algún rayo pelado de 3 o más puntos de `R` | 380 | 0 |
| Positivos extra: órdenes de rayos al azar que cumplen todo | 3.757 | 0 |
| Negativos: exactamente una condición falsa (C1: 1.006, C2: 1.373, C3: 1.697) | 4.076 | 0 aceptados por error |
| — negativos con (C2) o (C3) violada por 1 | 1.670 | todos rechazados |
| — negativos con `R` con colineales | 3.277 | todos rechazados |
| R1 sobre D: 1 y 2 puntos libres nuevos en `Z`, pesos `1..7` | 3.646 + 3.646 | 0 |
| R1 sobre P1: 1 y 2 libres en la primera clase, `check_1axis` | 4.615 + 4.615 | 0 |
| R1 sobre P1: ideal completo por `full_check_1axis` | 4.615 + 4.615 | 0 |

Masa máxima de un certificado positivo: 62.
Positivos por tipo: `c4_4` 496, `c5` 486, `t4` 362, `gp4` 317, `gp5` 298, `c4_5` 267, `t5` 262, `tt5` 240, `tdis6` 191, `t6` 187, `tt6` 185, `c4t6` 183, `c4_6` 172.
Una corrida corta de control con otra semilla (`python3 revision_cw2_control.py 1 20`) dio 485 positivos y 621 negativos, 0 fallas.

Lectura de los negativos. Toda violación de una sola condición produjo un `Γ` rechazado. Eso confirma que las paredes de §3 son exactas: cada condición es necesaria para esta construcción, no solo suficiente.

## 4. Qué no revisé

- La prueba del Teorema W1 de `R8`: solo leí el enunciado y controlé que §3 lo aplica dentro de sus hipótesis.
- El Teorema 1′ y el Lema 4 de pilas en 1 eje.
- La fórmula del vector `h` de la biblioteca (`hvec`). Los controles comparan contra ella.
- El método de cubrimiento con z3 (§2), las reducciones por simetría y la enumeración de configuraciones.
- El Teorema L5. `RESULTADO.md` todavía tiene marcadores sin llenar: `ESTADO_L5`, `TABLA_RESULTADOS`, `VALIDACION_PROPIA` y `REVISION`.
- `R` con 7 o más puntos y `Z` o `X` con 3 o más puntos.
