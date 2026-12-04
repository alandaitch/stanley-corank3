# Revisión adversarial: Lema N, Teorema RP y prueba por casos del Teorema G2

Fecha: 4 de diciembre de 2026. Revisor: Claude Opus 5.5 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.
Notas revisadas:
- `avances-2026-12-04/w2-fichas/RESULTADO.md`, §2 (Lema N) y §3 (Teorema RP).
- `avances-2026-12-02/insercion/RESULTADO.md`, §4: Lema de transporte y prueba por casos del Teorema G2.

Contexto leído: `H4R` §1 a §3 y `H2R` §1 y §2. No leí `w2fichas.py`, `recta_pesada.py`, `prueba_necesidad.py` ni `gp5_4_ag_*.py`.

## 0. Veredicto corto

| Pieza | Veredicto |
|---|---|
| 1. Lema N | **Correcto.** Sin errores matemáticos. Dos huecos menores de redacción en el Paso 1. Una afirmación de alcance exagerada (§2.2, última línea) |
| 2. Teorema RP | **Correcto.** Sin errores matemáticos. Cada transición cierra. No hallé contraejemplo. Imprecisiones de notación |
| 3. Transporte y G2 | **Correcto.** La clasificación da exactamente los 6 núcleos. Falta escribir el argumento de la matriz `2 × 2`. Imprecisiones menores |

No hallé ningún contraejemplo.

---

## 1. Pieza 1: Lema N (`w2-fichas` §2)

### Paso por paso

**Enunciado.** Correcto con las hipótesis dichas.
- `|L| ≥ 2` es automático: `L` es una recta.
- Los pesos de `R` deben ser `≥ 0`. Los de `L` quedan `> a(R)` por (N2), con `S = {u}` y `S' = ∅`.
- `k = 1` es trivial: `(F)` es vacía y la pila existe.
- Con (N1) y `k ≥ 3`, vale `|L| ≥ 3`: las tres rectas de un triángulo de `R` se cortan dos a dos en `R`. Entonces el caso `|L| = 2` solo aparece con `k ≤ 2`. No afecta la prueba.

**Ejemplo de (N2).** Implica (N2). Prueba: sea `S ≠ S'` y `i` el índice máximo de la diferencia simétrica, con `u_i ∈ S ∖ S'`. Entonces `a(S) − a(S') ≥ a(u_i) − (a(u_1) + … + a(u_{i−1})) > a(R)`. Con `i = 1` la cota es `a(u_1) > a(R)`.

**`2 ⇒ 1`.** Correcto. Es el Lema de fichas.

**Paso 1.** Conclusión correcta. Dos huecos de redacción (§4, H1 y H2).
- Toda recta de `N` por `r_s` tiene exactamente un punto de `L`. Si tiene dos puntos de `R` en `N`, (N1) da el punto. Si no, su segundo punto está en `L`.
- La pila no borra `L`. Entonces cada clase contiene su punto de `L`, y cada punto `u ∈ L` da la clase de la recta `r_s u`.
- Puntos libres de `L`: dan clases `{u}` sin fichas. Correcto.
- Rectas de 2 puntos de `R`: (N1) las prohíbe. Una recta `{r_s, r_t}` sin punto de `L` sería un fantasma.

**Paso 2.** Correcto. En la etapa `s` vale además `t ≤ a(R) − a(r_1) − … − a(r_s) < a(R)`.

**Paso 3.** Correcto, incluidas `s = 1` y la última transición.
- El testigo `l` puede ser el corte número `i'' ≠ i`. La prueba lo admite: `S` es un segmento inicial de cualquier largo. (N2) da `S = S'` y por lo tanto `i'' = i`.
- Cota superior: `l − l' + t' − t ≤ a(r_{s+1}) + t' ≤ a(R) − a(r_1) − … − a(r_s) < a(R)`.
- Cota inferior: `≥ −t > −a(R)`.
- Última transición (`s + 1 = k`): no hay fichas, `t' = 0`. La cota vale igual.
- Las dos cotas son estrictas. (N2) podría pedir `≥ a(R)`. No cambia nada.

**Paso 4.** Correcto.
- Con `|L| = 2` solo hay `i = 1`. El primer punto fija el orden.
- Etapa final sin fichas: los cortes son `a(S')`. El Paso 3 vale con `t' = 0`.
- El testigo del corte de `P` es el corte de `P` en la etapa `s`. Su diferencia es `D_s(P)`, por la cuenta de la prueba del Lema de fichas.

### Control por cómputo propio

Programa: `revision_nrp_ln.py` (con `revision_nrp_base.py`). Código propio; no leí los programas del autor.
- Arma matroides abstractas con (N1), `k ∈ {3, 4}`, `|L| ≤ 5`, fusiones al azar y de 0 a 1 punto libre.
- Para cada `σ`, decide por fuerza bruta si existe pila `(P1)` y si existe `ω` con `(F)`.
- Pesos separados con margen mínimo: `2.484` pares `(instancia, σ)`. Las dos respuestas coinciden en todos.
- Control negativo, pesos de `L` hasta `3 a(R)` sin separar: `173` de `1.098` pares tienen pila `(P1)` sin `(F)`. (N2) es necesaria para el enunciado.

---

## 2. Pieza 2: Teorema RP (`w2-fichas` §3)

### Clases de cada etapa

Correctas en todos los casos.
- Rango: `N_s ⊇ R` en todas las etapas de `L`. `R` tiene `k ≥ 3` puntos sin tres colineales. Entonces `N_s` tiene rango 3, aunque quede un solo punto de `L` o ninguno.
- Etapa `u ∈ L`: las rectas por `u` son `L` y las rectas `u r`. Cada una corta a `R` en 1 o 2 puntos (posición general). Las fusiones de 3 o más rectas no cambian esto.
- Etapa `v` libre: todos los rayos son puntos sueltos. Correcto por la definición de libre.
- Etapa `j_s`: `R ∖ \{j_1, …, j_{s−1}\}` es uniforme. Las clases son puntos sueltos. El resto `\{j_{k−1}, j_k\}` tiene 2 puntos y es colineal.

### Transiciones

**Libre a libre.** Correcta. La clase de `L` de la etapa `v_j` contiene a `v_{j+1}`. Luego `a(R)` es corte de `v_j` siempre que lo sea de `v_{j+1}`.

**Libre a `u_1`.** Correcta. Si `m = 1`, la etapa `u_1` no tiene clase de `L` ni corte `a(R)`. Sus cortes son sumas prefijas propias de `τ`.

**`u_i → u_{i+1}`.** Correcta.
- `L_i ∋ u_{i+1}` no es vacía. `R ≠ ∅` da al menos un rayo. Luego `a(R)` es corte propio de la etapa `u_i`.
- La cota `l' ≥ a(B_1) ≥ a(j_1)` usa que `B_1` va primero. Alcanza la hipótesis dicha.

**Unión `u_m → j_1`.** Correcta en todos los subcasos pedidos.
- `q ≥ 2` siempre: un solo rayo tendría `k ≥ 3` puntos.
- `B_1(u_m) = \{j_1\}`: el corte "al final de `B_1`" vale `0`. No es corte. No hace falta testigo.
- Empates de peso máximo: la diferencia `a(j_1) − a(x)` vale `0`. Sigue en la ventana.
- Un solo rayo de dos puntos y el resto sueltos: entran en los casos de la lista.
- El testigo `a(B_1) + … + a(B_{i−1})` es corte propio porque `1 ≤ i − 1 < q`.

**`m = 0`.** Correcto. La unión libre a `j_1` da diferencia exacta `a(j_1)`. No usa que `j_1` sea máximo.

**`m = 1` sin puntos libres.** No ocurre: daría `|L| = 1`. Con `m = 1` hay al menos un punto libre.

**`k = 3`.** Correcto. Hay una sola etapa de `R`, la de `j_1`, con clases `\{j_2\}, \{j_3\}`.

**Dentro de `R`.** Correcta.

### Control por cómputo propio

Programa: `revision_nrp_rp.py`. Construcción escrita solo desde el texto.
- Matroides abstractas con `3 ≤ k ≤ 7`, fusiones de 2 o más rectas, fantasmas y de 0 a 2 puntos libres.
- Pesos de `R` entre 1 y 6, con muchos empates. Pesos de `u_i` (`i ≥ 2`) en la cota exacta `a(R) − a(j_1)` o apenas arriba.
- Chequeo directo: clases contra la matroide, rango, resto colineal y Lema 4.
- `4.000` pilas con "el más liviano primero" y `3.000` con "el más pesado primero": `0` fallas.
- Con `a(u_i) = a(R) − a(j_1) − 1`, fuera de la hipótesis: `0` fallas en `4.000`. La hipótesis no es justa; la prueba no lo pretende.
- Control negativo: con `a(u_i) = a(R) − a(j_1) − 6`, fallan `678` de `2.000`.

---

## 3. Pieza 3: Lema de transporte y Teorema G2 (`insercion` §4)

### (a) Lema de transporte

Correcto para una biyección entre núcleos distintos.
- `g` biyecta pares en pares. Si lleva grupos en grupos, también lleva pares sin fusión en pares sin fusión. Induce una biyección de posiciones.
- Una posición de `C` sin fusión puede ser punto de `L` o fantasma. El modelo de fichas no los distingue. El transporte no necesita conservarlo.
- `(F)` y `(NA)` usan solo `D_s` y los segmentos `S_s(t)`. Se transportan término a término.
- La forma "primer punto libre, resto decreciente" se conserva: `g r_2, …, g r_n` es decreciente en `g·o`.

### (b) Clasificación por la matriz `2 × 2`

Correcta y completa. La nota no escribe el argumento (§4, H3).
- Fusiones `\{e_1, e_2\}` y `\{f_1, f_2\}`. Los pares de cada fusión son disjuntos. Las cuatro rectas son distintas.
- Matriz `M_{ij} = |e_i ∩ f_j| ∈ \{0, 1\}`. Cada `1` identifica un punto de `e_i` con uno de `f_j`.
- Dos `1` en una fila usan los dos puntos de `e_i`, porque `f_1 ∩ f_2 = ∅`. Igual por columnas. Entonces `M` fija el núcleo salvo isomorfismo.
- `|C| = 8 −` (cantidad de unos).
- Clases de `M` por permutar filas, permutar columnas y trasponer: 0 unos (`d8`); 1 (`n7`); 2 en una fila o columna (`n6a`); 2 en diagonal (`n6b`); 3 (`n5`); 4 (`paralelogramo`). Son 6, sin repetidos.
- Control propio (`revision_nrp_cls.py`): enumera todos los pares de fusiones de pares sobre 8 etiquetas, salvo isomorfismo. Salen 6 clases. Sus formas canónicas son literalmente las de la tabla.
- `una` es el caso de una fusión. Corresponde a G1.

### (c) Cobertura de la prueba por casos

Completa.
- Sin fusiones: Teorema T. Una fusión de dos rectas: G1 ("ninguna otra recta pasa por `A`" es "exactamente dos rectas").
- Dos fusiones: `C` es la unión de las cuatro rectas fusionadas. Todo punto fuera de `C` es privado.
- `|R|` chico: `C ⊆ R` por definición. No existe una configuración con menos puntos que su núcleo. Con `|R| ≤ 3` no hay fusiones.
- Empates: NUC usa cámaras cerradas y un orden estricto que refina los pesos.
- "Exactamente dos rectas" excluye las fusiones triples. Una tercera fusión (por ejemplo `03|12` en el paralelogramo) queda excluida por "a lo sumo 2".

### (d) Posiciones distintas

Correcto. Una fusión es un punto de `L`. Dos fusiones son dos puntos distintos por definición. El orden lógico de la frase está invertido (§4, R6).

---

## 4. Hallazgos

### 4.1 Errores matemáticos

Ninguno en las tres piezas.

### 4.2 Huecos de prueba

**H1. Lema N, Paso 1: falta justificar el caso "si no".**
El texto dice "si no, es una recta `{r_s, u}` con `u ∈ L`" sin razón.
Corrección: "Si no, la recta de `N` tiene un solo punto de `R`. Toda recta tiene al menos dos puntos. El otro está en `L`".

**H2. Lema N, Paso 1: "dos puntos de `R`" es ambiguo entre `N` y `N_s`.**
Si se lee en `N_s`, la recta `{r_s, r_t, u}` con `r_t` borrado cae en el caso "si no", que habla de una recta `{r_s, u}`. Esa recta no existe en `N`.
Corrección: "Sea `ℓ` la recta de `N` que da la clase. Si `ℓ` tiene dos puntos de `R` en `N`, es una recta de `R`…". Agregar: "La clase es `ℓ ∩ N_s ∖ r_s` y contiene `ℓ ∩ L`".

**H3. G2: falta el argumento de la matriz.**
"Determina `C` salvo isomorfismo" y "da los 6 núcleos" están afirmados sin prueba.
Corrección: insertar los cinco puntos de §3 (b) de esta revisión. Son cinco líneas.

### 4.3 Imprecisiones de redacción

**R1. Lema N, §2.2, línea final.** "Esto prueba la observación que `H4R` §2 dejaba sin prueba formal."
La observación de `H4R` no pide (N1). Sin (N1) es falsa: la Observación F′ (§2.4) da 9 contraejemplos.
Corrección: "Esto prueba la observación de `H4R` §2 bajo (N1). Sin (N1) la observación es falsa (§2.4)".

**R2. Lema N, enunciado 1.** Conviene decir que una pila `(P1)` borra todo `R`.
Razón: el resto final contiene `L` y es colineal. Luego es `L`.
Corrección: agregar esa frase antes del Paso 1.

**R3. Teorema RP: choque de notación.** En `H2R` §1, `j_1` es el primer borrado de la pila. En RP, `j_1` es el punto más pesado de `R`. El primer borrado de RP es `v_1` o `u_1`.
Corrección: llamar `ρ_1, …, ρ_k` al orden de `R`, o avisar el cambio.

**R4. Teorema RP: "el más liviano primero" sobra.** La unión solo usa `a(x) ≤ a(j_1)`. Cualquier orden dentro de `B_i` sirve. El control propio lo confirma.
Corrección: "Después los puntos de `B_2(u_m)`, en cualquier orden".

**R5. Teorema RP, §3.5.** "Es el caso (P2) del Teorema E2 repetido." E2 pide `|L| ≥ 3` y una pila base `(P2)`. No es la misma construcción.
Corrección: "Se parece al caso (P2) del Teorema E2". Agregar en §3.3 que `m = 1` implica al menos un punto libre.

**R6. G2, "posiciones distintas".** El orden lógico está invertido.
Corrección: "Las dos fusiones son dos puntos distintos de `L`. Una recta tiene una sola posición. Entonces las cuatro rectas son distintas".

**R7. Lema de transporte.** `g·o` no está definido. La prueba define `a'` desde `a`. Para cubrir todo `a'` de la cámara de `g·o` hay que ir al revés.
Corrección: "`g·o` pone `gx` antes que `gy` si `o` pone `x` antes que `y`. Dado `a'` en la cámara cerrada de `g·o`, definí `a = a' ∘ g`. Está en la cámara cerrada de `o`".

---

## 5. Qué NO revisé

- `w2-fichas` §2.3 (los 16 casos sin pila `(P1)`), §2.4, §4, §5 y §6. Tampoco los programas `prueba_necesidad.py`, `recta_pesada.py`, `w2fichas.py` ni sus registros. Solo comprobé a mano que los pesos de `L` de la primera instancia de §2.3 son separados y cumplen la hipótesis de RP.
- `insercion`: los Hechos 1 a 3, el Lema INS, el Corolario de rango, G1 y NUC. Ya tenían revisión.
- Las tablas de `insercion` §5: que cada núcleo tenga fila insertable por órbita. Confié en el control independiente citado.
- Que el grupo de automorfismos usado por las tablas sea el de grupos de fusión. Solo comprobé que `k! / |órbitas|` da órdenes de grupo plausibles (8, 8, 2, 4, 4, 8, 128).
- El Lema 4 y el Teorema 1′ de la raíz, y el paso de pila a ideal.
- La realizabilidad: mis programas usan matroides abstractas definidas por sus rectas. No pide representación.

## 6. Programas de esta revisión

En esta carpeta. Código propio, escrito solo desde los textos.

```
python3 revision_nrp_ln.py 1 150 1    # Lema N, pesos separados
python3 revision_nrp_ln.py 2 60 0     # control negativo sin (N2)
python3 revision_nrp_rp.py 1 3000 0 1 # Teorema RP
python3 revision_nrp_rp.py 5 2000 -6 1 # control negativo de RP
python3 revision_nrp_cls.py           # núcleos de dos fusiones
```
