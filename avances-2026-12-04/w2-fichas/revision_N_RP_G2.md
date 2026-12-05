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

---

## Segunda revisión: sección 6 (4 de diciembre)

Revisé §6.1 a §6.5 de `RESULTADO.md` y la frase "El número dos es justo". No leí `dos_pesados_en_L.py` ni `recta_liviana.py`.

### Veredicto

| Resultado | Veredicto |
|---|---|
| LD | **Correcto.** El enunciado es más débil que su uso en H2 y en el Lema de lados (H4) |
| H2 | **Correcto.** Cubre todos los bordes pedidos |
| LU | **Correcto** para todo `σ`. El conteo de cortes propios cierra en los bordes |
| RS | **Correcto.** Cubre `s = 1`, `u = 0` y la última transición con fusión o con punto ausente |
| Lema de lados | **Correcto.** La Lectura "equivale a `(F)`" es cierta con `H = L` y (N1) |
| "El número dos es justo" | **Confirmado** por fuerza bruta propia |

No hallé errores matemáticos ni contraejemplos.

### LD

- La receptora existe siempre. Es la clase de `π'` que contiene el intervalo `(izq(X), izq(X) + 1]`.
- `izq(X) = 0`: sirve la primera clase de `π'`. `X` última: vale `izq(X) ≤ M' − 1`. `π'` con una sola clase: es la receptora.
- `M' = 0`: ninguna clase de `π` excede `δ`. No hace falta receptora.
- Hace falta que `π'` tenga masa exactamente `M − δ` y cortes enteros. El enunciado lo dice. `izq(X)` también debe ser entero: los pesos de `π` son enteros.
- `δ = 0` no estorba al lema. En los usos vale `δ = a(r_{s+1}) ≥ 1`.

### H2

- "A lo sumo un punto de `R` por clase": vale con fusiones de cualquier cantidad de rectas y con fantasmas. Solo usa posición general.
- Cota `a(r_t) ≤ a(r_{s+1})`: vale en `s = 1`. Las fichas son `t ≥ 2`. `r_1` nunca es ficha.
- `h_1` o `h_2` sin ficha: la diferencia vale `0` o es negativa. La condición pide solo `≤ δ`.
- Ficha de `h_1` más pesada en la etapa `s + 1`: diferencia negativa. Sirve.
- Clase de `h_1` con la ficha que muere: diferencia `≤ a(r_{s+1}) = δ`. Sirve.
- `L = \{h_1, h_2\}`: las clases del medio son fantasmas de peso `≤ δ`.
- Un solo punto pesado, o ninguno: casos particulares.
- Última transición: la etapa `k` tiene clases `\{u\}`. El argumento vale sin cambios.
- Pesos de `L` en `Z_{≥1}`: "igual a 1" y "`≤ 1`" coinciden. `|L| ≥ 2` es automático. `k = 1` es trivial.

### LU

- (N1) se usa dos veces: cada clase con ficha lleva un punto de `L`, y la cantidad de clases es `|L|` en toda etapa.
- Posición general: cada clase tiene a lo sumo una ficha.
- La etapa `s` tiene exactamente una clase sin ficha menos que la etapa `s + 1`.
- Sin clases sin ficha en la etapa `s`: la etapa `s + 1` tiene una sola. Su único corte "después de las fichas" es el de `i = 0`, que entra en el primer caso. No hay `i ≥ 1` propio.
- Última etapa: no hay fichas. Los cortes son `i g`. El testigo es el corte tras `r_k` y `i − 1` clases. Es propio.
- No usa ningún orden de pesos de `R`. Vale para todo `σ`.

### RS

- `s = 1`: la ventana es `a(r_2)`. Las fichas son `t ≥ 3`. La cota `a(r_t) + g ≤ a(r_2)` sale de `a(r_2) − a(r_3) ≥ g`.
- `u = 0`: la clase de `r_{s+1}` pesa `δ`. No excede la ventana. El texto lo deja implícito (R9).
- Última transición: en la etapa `k`, cada clase es un punto de `L`. Una fusión no cambia nada. Si el punto falta, `u = 0`.
- `a(r_k) ≥ g` se usa en la última transición: clases sin ficha de peso `≤ g ≤ a(r_k)`, y receptora de peso `≥ u`.
- Con diferencias `g − 1` y `a(r_k) = g − 1`, la misma construcción falla en `216` de `2.000`. La hipótesis está cerca de ser justa para este orden.

### Lema de lados

- El enunciado está completo como criterio suficiente.
- Una clase de `h_j` que no excede la ventana no necesita receptora. Pedir las desigualdades para ese `j` es más de lo necesario. No es un error.
- `m = 1` y huecos vacíos: sin problema.
- **Lectura "equivale a `(F)`".** Cierta, con esta lectura de las hipótesis.
  - Ninguna clase sin punto de `H` obliga a `H = L`: cada punto de `L ∖ H` da una clase en toda etapa.
  - Todas las posiciones en `H` es (N1). Entonces el orden `(h_1, …, h_m)` es un `ω` común a todas las etapas.
  - `izq_s(h_j) − izq_{s+1}(h_j) = D_s(P_{j−1})`, con `P_{j−1} = \{h_1, …, h_{j−1}\}`.
  - `der_{s+1}(h_j) ≤ der_s(h_j)` equivale a `D_s(P_j) ≤ a(r_{s+1})`, porque `M_s − M_{s+1} = a(r_{s+1})`.
  - Con `j = 1, …, m` salen las dos cotas para todo segmento de largo `1` a `m − 1`. Los extremos son triviales: `D_s(∅) = 0` y `D_s(L) = a(r_{s+1})`.
  - Control propio: `3.000` instancias con (N1), `H = L`, `σ` y `ω` al azar. Las dos condiciones coinciden en todas (`134` verdaderas, `2.866` falsas).

### "El número dos es justo"

- Cuadrángulo tipo Fano: 4 puntos de `R`, 3 puntos diagonales en `L`, sin otros puntos. `a(r) = (6, 3, 2, 1)`. Pesos diagonales `5, 19, 12`.
- La nota no dice qué diagonal lleva cada peso. Probé las 6 asignaciones.
- Fuerza bruta propia sobre los 24 órdenes `σ` y todos los órdenes de clases: **ninguna** pila `(P1)` en las 6.
- Control positivo del buscador: con un peso diagonal igual a 1, hay pila `(P1)` en 8 o 9 órdenes `σ`, como predice H2.
- Alcance: confirma que no hay pila `(P1)`. No dice nada de pilas en 1 eje que borran puntos de `L`.

### Errores matemáticos

Ninguno.

### Huecos de prueba

**H4. LD se usa clase por clase, pero está enunciado para todas las clases.**
H2 y el Lema de lados aplican LD a una clase de peso `≤ δ + 1`, mientras otras clases pesan más. El enunciado de LD pide que **toda** clase de `π` pese `≤ δ + 1`. La prueba sí funciona clase por clase.
Corrección: enunciar LD así. "Sean `π`, `π'` de masas `M` y `M − δ`, con pesos enteros. Toda clase `X` de `π` con `a(X) = δ + 1` tiene receptora en `π'`. En particular, si toda clase pesa `≤ δ + 1`, vale el Lema 4."

### Imprecisiones de redacción

**R8. Lema de lados, "Qué falta".** Dice que el lema pide peso 1 fuera de `H`. El lema pide que cada clase sin punto de `H` pese `≤ a(r_{s+1}) + 1`.
Corrección: "El lema pide que las clases sin punto de `H` pesen a lo sumo la ventana más 1. Con pesos de `R` decrecientes, esto vale si los puntos fuera de `H` pesan 1."

**R9. RS, prueba.** Falta el caso `u = 0`.
Corrección: agregar "Si `u = 0`, la clase pesa `δ` y no necesita receptora."

**R10. Lema de lados, Lectura.** "No hay clases libres" es ambiguo.
Corrección: "Si `H = L` y toda recta de `R` tiene su punto en `L` (N1), las desigualdades equivalen a `(F)` con `ω = (h_1, …, h_m)`." Y en la última Lectura: "El Lema N dice que, con (N1) y pesos separados, las condiciones son necesarias."

**R11. H2, primera viñeta.** "Su receptora existe como en el Lema LD" depende de H4.
Corrección: citar la versión por clase de LD.

### Controles de la segunda revisión

Programas nuevos en esta carpeta, con prefijo `revision_s6_`. Código propio, escrito solo desde el texto.
Matroides abstractas con `3 ≤ k ≤ 7`, fusiones de 2 o más rectas, fantasmas y de 0 a 2 puntos libres. Chequeo directo: clases, rango, resto y Lema 4.

| Prueba | Casos | Fallas |
|---|---:|---:|
| H2: `h_1`, `h_2` de 1 a 30 (a veces ausentes), `R` de 1 a 8 con empates, medio al azar | 3.000 | 0 |
| H2, negativo: un tercer punto de peso 2 a 30 en el medio | 1.500 | 1.310 |
| LU: (N1), `σ` al azar, `g` de 1 a 20 | 2.000 | 0 |
| LU, negativo: un punto de `L` con otro peso | 1.000 | 911 |
| RS en el borde: diferencias exactamente `g`, `a(r_k) = g`, punto de `L` de peso `g` | 2.000 | 0 |
| RS, negativo: una diferencia (o `a(r_k)`) baja en 1 | 1.000 | 31 |
| RS, negativo fuerte: todas las diferencias `g − 1` / `g − 2` | 2.000 / 2.000 | 216 / 710 |
| Lectura del Lema de lados contra `(F)` | 3.000 | 0 discrepancias |

El negativo de RS que baja una sola diferencia falla poco: la clase que excede en 1 tiene receptora por LD.

```
python3 revision_s6_h2.py 1 3000 0     # H2
python3 revision_s6_h2.py 2 1500 1     # negativo
python3 revision_s6_lu.py 1 2000 0     # LU
python3 revision_s6_lu.py 2 1000 1     # negativo
python3 revision_s6_rs.py 1 2000 0     # RS en el borde
python3 revision_s6_rs.py 2 1000 1     # negativo
python3 revision_s6_rs2.py 3 2000 1    # diferencias g - 1
python3 revision_s6_lados.py 1 3000    # Lectura del Lema de lados
python3 revision_s6_fano.py            # cuadrángulo tipo Fano
```

### Qué NO revisé en la segunda ronda

- §6.6 (Conjetura RL y su evidencia), §4.4 y los controles del autor.
- Si mis correcciones H1 a H3 y R1 a R7 quedaron bien aplicadas en la nota.
- El paso de pila a ideal y el chequeo de `Γ`.

---

## Tercera revisión: 6.6 bis, 6.7 y 6.8 (4 de diciembre)

Revisé §6.6 bis, §6.7 (Teorema HX) y §6.8 (Teorema CW, Lema de saltos, Teorema HX′ y Corolario "`R` unitario").
Contexto leído: `R8` §1 (Teorema W1) y §4 (Teorema W2), y `H2R` §1 (paredes de una pila por el eje `y`).
No leí `cadenas_w.py`, `tres_ejes_hx.py` ni `tres_intermedios.py`.

### Veredicto

| Resultado | Veredicto |
|---|---|
| 6.6 bis | **Correcto** para `k ≥ 2`. Equivalencia confirmada por cómputo |
| HX | **Correcto.** Ejes, escaleras y cuentas cierran en los dos casos |
| CW | **Correcto.** Las paredes y las contenciones están bien orientadas |
| Lema de saltos | **Correcto**, incluidos los bordes `l' = 1` y `l' = a(R)` |
| HX′ | **Paso falso en la prueba (E1).** La definición de `ρ` no acota `ρ(u)`. Enunciado no refutado |
| Corolario `R` unitario | **Correcto.** Con `R` unitario, `ρ(u) ≤ 2` con cualquier definición |

### E1. HX′: la definición de `ρ` no acota los rayos

**Error.** La nota define `ρ` como el máximo de `a(r) + a(r')` sobre los pares con punto en `L`. Los puntos sueltos no cuentan.
Un punto `r ∈ R` cuyas rectas son todas fantasmas es un rayo suelto de **todo** `u ∈ L`. Si `a(r) > ρ`, entonces `ρ(u) ≥ a(r) > ρ`.
La prueba dice "las tres condiciones salen del Lema de saltos". El Lema pide `a(v) ≥ ρ(u) − 1`, y la hipótesis solo da `a(v) ≥ ρ − 1`.

**Ejemplo con números** (`revision_s7_ejemplo_rho.py`).
- `R = \{r_0, r_1, r_2\}`. La recta `r_0 r_1` corta a `L` en `A`. Las rectas `r_0 r_2` y `r_1 r_2` son fantasmas.
- `L = \{A, B, C, D\}`, con `B, C, D` libres. Pesos `a(r) = (1, 1, 8)` y `a(A) = a(B) = a(C) = a(D) = 2`.
- `ρ` de la nota `= 2`. La hipótesis de HX′ vale para todo peso de `L`. Pero `ρ(B) = 8`.
- Certificado de la forma de la prueba: extremos `A, B`; `Z = (C, D)`; `σ = (r_0, r_2, r_1)`.
- Con órdenes de rayos `PS(C) = (8, 9, 10)` y `PS(D) = (1, 2, 10)`, falla (C1): el corte `1` no tiene testigo en `[1, 3]`. El `Γ` armado **no es ideal de orden**.
- El Lema de saltos permite esos órdenes. Entonces la prueba no cierra tal como está escrita.

**Alcance.** No refuté el enunciado. Busqué por fuerza bruta certificados con la forma de la prueba (extremos, cadenas, `r_1` y todos los órdenes de rayos) en `400` instancias con `ρ` de la nota menor que el real. Siempre hubo alguno. En el ejemplo sirve ordenar los rayos como `σ`.

**Corrección exacta.** Definir `ρ = máx_{u ∈ L} ρ(u)`. Equivale a `ρ = máx(máx_{r ∈ R} a(r), máx \{a(r) + a(r') : la recta rr' tiene punto en L\})`.
Con esa definición la prueba cierra: (C1), (C2) y (C3) salen del Lema de saltos.
El Corolario `R` unitario no cambia: `ρ ≤ 2` igual.
Si se quiere conservar la definición de la nota, hace falta un argumento nuevo sobre el orden de los rayos sueltos. No lo tengo.

### Revisión por punto

**1. Ejes y escaleras.** Correctos.
- W1 es simétrico por permutación de coordenadas. W2 ya lo usa por el eje `x`.
- La escalera `E_p` puede ir en cualquiera de las dos orientaciones: invertir el orden de las clases la refleja. Las dos realizan el mismo `h` de `N / p`.
- Cadena `X`: W1 por el eje `x`, con `E_{x_t}` en `(y, z)`, rectángulos `y < M`, `z < m − M`. Recibe la pared `x = 0`.
- Cadena `Z`: W1 por el eje `z`, con `E_{z_t}` en `(x, y)`, rectángulos `x < m − M`, `y < M`. Recibe la pared `z = 0`.
- Mi código arma `Γ` exactamente así y pasa todos los chequeos.

**2. Paredes de `Γ''`.** Correctas.
- En la franja de la etapa `s`, la escalera es `z < m'' − C_s − l`, `x < l`, con `l` corte de `π_s`. La masa de la etapa es `m'' − C_s`.
- Pared `x = 0`: el corte menor es `l = f_s`. Pared `z = 0`: el corte mayor es `l = m'' − C_s − u_s`.
- `h_1` y `h_2` siempre existen en CW y en HX. Están en `L''` y no se borran.
- Toda etapa tiene al menos dos clases: las de `h_1` y `h_2`.
- La etapa `k` tiene clases `\{u\}`. Vale `f_k = a(h_1)` y `u_k = a(h_2)`.

**3. Pared `z = 0` tras la cadena `X`.** Correcta.
- Cada prisma `[0, a(x_t)) × E_{x_t}` aporta `x < a(x_t)`, `y < a(R)` en `z = 0`. Usa que `a(R)` es el mayor corte propio de `E_{x_t}`.
- Por inducción, la pared es `\{x < a(X), y < a(R)\}` unida a la pared de `Γ''` corrida en `a(X)`.
- **Sí hace falta** que la clase `Λ` de `L` vaya última (o primera, con la orientación inversa) en cada `E_{x_t}` y `E_{z_t}`. Si no, el mayor corte supera `a(R)` y la cuenta cambia. La nota lo da por hecho con "la última es `a(R)`" (R12).

**4. Contención de escaleras.** Correcta.
- `E_v ⊆ E_u`, con masas `m_v` y `m_u = m_v + a(v)`, equivale a esto: para cada corte `l'` de `v` hay un corte `l` de `u` con `l ≥ l'` y `m_u − l ≥ m_v − l'`. Es decir, `l' ≤ l ≤ l' + a(v)`.
- La dirección es la de (C1): `v` es el de adentro.
- `a(R)` es corte propio de las dos: `Λ` contiene `h_1` y `h_2` y no es vacía.
- "Si y solo si" vale porque todos los rectángulos son no vacíos. En (C2) y (C3) la equivalencia falla solo si la franja es vacía (`m'' − C_s − f_s = 0`). Ahí la condición sobra. No afecta la suficiencia.

**5. Hipótesis de W1.** Se cumplen.
- Rango 3 en cada paso: `N'' ⊇ R ∪ \{h_1, h_2\}` y `R ⊄ L`.
- `Γ''` tiene la función de Hilbert de `N''` por el Teorema 1′. Cada paso de W1 la propaga.
- Clases de `z_i` o `x_t`: son `Λ` y las rectas `z_i r`. Cada una corta a `R` en 1 o 2 puntos por posición general. Una fusión de 3 o más rectas solo da más pares. Un punto libre da todos los rayos sueltos.

**6. Lema de saltos.** Correcto.
- La menor suma prefija `l ≥ l'` cumple `PS_{r−1} < l' ≤ PS_r`. Luego `l − l' ≤ PS_r − PS_{r−1} − 1 ≤ ρ(u) − 1`.
- `l' = 1` da `PS_1 − 1 ≤ ρ(u) − 1`. `l' = a(R)` da `0`.
- (C2) y (C3) usan `l' = C_s ∈ [1, a(R)]`.
- HX′: `ρ − 1 = 1` y `ρ − 1 = 0` funcionan: `V` es el conjunto de pesos `≥ 2` y `P` queda vacío. El problema de `ρ` es E1.

**7. Elección de extremos y cadenas.** Correcta en HX y en HX′ (con `ρ` corregido).
- `|V| = 1`, `|P| = 2`: solo usa (C2), con `h_1 ∈ V`. No hace falta nada sobre `h_2`.
- `|V| ≥ 2`: (C1) usa el peso del punto de adentro, que está en `V`. (C3) usa `h_2 ∈ V`. (C2) usa `h_1 ∈ V`.
- Ninguna condición usa `a(z_1)` ni `a(x_1)`.
- HX: si `a(R) = 1` (`k = 1`), los puntos de peso 1 caen en `V`. No rompe nada (R13).

**8. 6.6 bis.** Las tres condiciones equivalen a la hipótesis de la prueba de H2, con `k ≥ 2`.
- Clase `\{u\}` sola: la peor etapa es `k − 1`. Ahí `u` está sola, salvo que esté en la recta `r_{k−1} r_k`, y entonces la segunda condición da `a(u) ≤ 1`.
- Clase `\{r_t, u\}`: da la segunda (`t = s + 1`) o la tercera (`t ≥ s + 2`). Vale en `s = 1` con `r_1` cualquiera.
- Clase de un fantasma: pesa `a(r_t) ≤ a(r_{s+1})`. No pide nada.
- Con `k = 1` no hay transiciones. La primera condición sobra (R14).

### Huecos de prueba

Ninguno nuevo, salvo E1.

### Imprecisiones de redacción

**R12. CW, "Datos".** Decir que la clase de `L` va última en cada escalera de las cadenas.
Corrección: "El orden de clases de `u` es su orden de rayos y, al final, la clase de los puntos de `L` presentes. Sus cortes propios son `PS(u)`. El último es `a(R)`".

**R13. HX, "Notación".** Con `a(R) ≤ 1`, `V` incluye puntos de peso 1.
Corrección: "`V` es el conjunto de puntos de `L` con peso `≥ máx(2, a(R))`", como en HX′.

**R14. 6.6 bis.** Agregar "con `k ≥ 2`". Agregar que las tres condiciones solo miran pares con punto en `L`.

**R15. CW.** Decir que `h_1`, `h_2`, `Z` y `X` son disjuntos dos a dos.

**R16. CW, prueba.** "Si y solo si" en (C2) y (C3) vale cuando la franja no es vacía.
Corrección: cambiar por "si", o agregar "cuando `m'' − C_s − f_s > 0`".

### Controles de la tercera revisión

Programas nuevos con prefijo `revision_s7_`. Código propio, escrito solo desde el texto.
- `revision_s7_lib.py` arma `Γ`: pila H2 por el eje `y`, cadena `X` por el eje `x`, cadena `Z` por el eje `z`.
- Chequea ideal de orden, pureza (todo maximal de grado `a(N) − 3`) y conteo por grado.
- La función de Hilbert `H_N` sale de la recursión de borrado y contracción del Teorema 1′. Control: con órdenes de borrado distintos da lo mismo en `60` de `60` casos.
- Control de la base: `100` pilas H2 solas, `0` fallas.
- Matroides abstractas con `3 ≤ k ≤ 6`, fusiones de 2 o más rectas, fantasmas, puntos libres, de 3 a 6 puntos de `L` con peso distinto de 1, masa total `≤ 60`.

| Prueba | Certificados con (C1) a (C3) | `Γ` correcto | Fallas |
|---|---:|---:|---:|
| CW libre: extremos, cadenas y órdenes de rayos al azar | 1.000 | 1.000 | 0 |
| HX′ en el borde (`ρ` corregido; 70 % de los pesados en `ρ − 1`) | 800 | 800 | 0 |
| `R` unitario, pesos de `L` de 1 a 8 | 800 | 800 | 0 |

- En HX′ y `R` unitario, el certificado de la prueba cumplió (C1) a (C3) en todos los casos.
- Control negativo (en la corrida libre), con una sola condición falsa: solo (C1) en `72` casos, solo (C2) en `28` y solo (C3) en `32`. En los `132` el `Γ` deja de ser ideal puro con la `h` correcta.
- 6.6 bis (`revision_s7_66bis.py`): `5.000` instancias. Las tres condiciones y la cota por clase coinciden en todas (`1.612` verdaderas, `3.388` falsas).
- E1 (`revision_s7_rho.py`): `400` instancias con `ρ` de la nota menor que el real. Siempre hay algún certificado de la forma de la prueba.

```
python3 revision_s7_cw.py 1 1000 libre
python3 revision_s7_cw.py 2 800 hxp
python3 revision_s7_cw.py 3 800 unitario
python3 revision_s7_66bis.py 1 5000
python3 revision_s7_ejemplo_rho.py
python3 revision_s7_rho.py 1 150
```

### Qué NO revisé en la tercera ronda

- La prueba del Teorema W1 de `R8` §1. La leí; no la rehice. Mi cómputo la usa como caja negra solo a través de los chequeos de `Γ`.
- El Teorema 1′ de la raíz: lo uso para la recursión de `H_N`.
- §6.9 (Conjetura GP y sondeos) y los controles del autor en §6.7 y §6.8.
- Si las correcciones H4 y R8 a R11 quedaron bien aplicadas.

---

## Cuarta revisión: gp_ag_INFORME, Teoremas RS1 y CW′ (4 de diciembre)

Revisé `gp_ag_INFORME.md` §1, §2 (Teorema RS1, prueba y lecturas) y §3 (Teorema CW′). No leí los programas `gp_ag_*.py`.

### Veredicto

| Resultado | Veredicto |
|---|---|
| Hecho P | **Correcto**, también con fusiones de 3 rectas y con `u_s = h` |
| Teorema RS1 | **Correcto.** Cada receptora existe. (C) es casi redundante (E2) |
| §2.3, segunda viñeta | **Falsa** (E2): (H) ya acota `a(u_s) ≤ a(r_{s+2}) + 1` |
| Teorema CW′ | **Correcto.** Falta pedir `L'' ≠ ∅` (H5) |

No hallé contraejemplos a los teoremas.

### Revisión de RS1 por punto

- **Hecho P.** La única recta por `r_{s+1}` y `u_s` es `r_s r_{s+1}`. Las otras rectas de una fusión pasan por `u_s` pero no por `r_{s+1}`. En la etapa `s + 1` la clase es `\{u_s\}`. Si `u_s = h`, esa clase es `H_{s+1}`. El caso B la excluye de "último" con `u_{s−1} ≠ h`.
- **Compatibilidad de las reglas.** "Último `\{u_{s−1}\}`" del caso B es la clase que pide (ii) en la etapa `s − 1`. No puede valer `h ∈ D_{s−1}` y `h ∈ D_s` a la vez: daría `r_{s−1}, r_s, r_{s+1}` colineales. En el caso A, `H_s ≠ D_s`. En el caso B, `\{u_{s−1}\} ≠ H_s` por la regla, y `\{u_{s−1}\} ≠ D_s` porque `D_s` tiene ficha.
- **Receptora de `D_s`** (último, `h ∉ D_s`). Si la última clase de `s + 1` es `D_{s+1}`, usa (C). Si es `\{u_s\}`, pesa `a(u_s)`. Si `u_s` no existe, `a(D_s) = δ` y no pide nada.
- **Receptora de `H_s` cuando `h` lleva la ficha que muere.** Es `D_s = H_s` primera. Excede en `a(h)`. `H_{s+1}` pesa `≥ a(h)`.
- **Última transición** (`s + 1 = k`). Etapa `k` en caso B: último `\{u_{k−1}\}`, con `u_{k−1} ≠ h` porque `h ∉ D_{k−1}`.
- **Sin `h`.** El caso B solo ocurre en `s = k`. La prueba no usa (i).
- **Empates.** La prueba solo usa `a(r_t) ≤ a(r_{s+1})` para `t ≥ s + 2`. Vale con cualquier desempate.
- **Medio en cualquier orden.** Correcto con la versión por clase del Lema LD (H4, ya aplicada en la nota).
- **(C).** Es exactamente lo que usa el tercer caso de (ii). Pero ver E2.

### E2. (C) es casi redundante, y la lectura de §2.3 es falsa

**Hecho.** Sea `s + 1 < k`, con `u_s` existente y `h ∉ D_s ∪ D_{s+1}`. Por el Hecho P, `\{u_s\}` es una clase de la etapa `s + 1`, distinta de `H_{s+1}` y de `D_{s+1}`. Entonces (H) en la etapa `s + 1` da `a(u_s) ≤ a(r_{s+2}) + 1`.
- Si `u_{s+1}` existe, `a(D_{s+1}) = a(r_{s+2}) + a(u_{s+1}) ≥ a(r_{s+2}) + 1 ≥ a(u_s)`. (C) se deduce de (H).
- Si la recta `r_{s+1} r_{s+2}` es fantasma, (C) pide `a(u_s) ≤ a(r_{s+2})`. Es (H) menos 1.

**Error de lectura.** §2.3 dice que RS1 amplía H2 porque "el punto de `L` de cada recta `r_s r_{s+1}` puede pesar hasta `a(D_{s+1})`". Es falso para `s + 1 ≤ k − 1`: la hipótesis (H) del propio teorema lo limita a `a(r_{s+2}) + 1`. También es engañoso "La recta `r_s r_{s+1}` no pide nada en (H)": no pide nada en la etapa `s`, pero sí en la `s + 1`.

**Correcciones exactas.**
- Reemplazar (C) por: "(C′) si `s + 1 < k`, `u_s` existe, `h ∉ D_s ∪ D_{s+1}` y la recta `r_{s+1} r_{s+2}` no tiene punto en `L`, entonces `a(u_s) ≤ a(r_{s+2})`." Con (H), (C′) equivale a (C).
- §2.3, segunda viñeta: "el punto de `L` de la recta `r_s r_{s+1}` no tiene tope en la etapa `s`. En la etapa `s + 1` queda puro y (H) le pide `a(u_s) ≤ a(r_{s+2}) + 1`".
- §2.3, "Forma explícita": agregar que `u_s` es puro en la etapa `s + 1`.

El teorema no cambia: solo su lectura y la forma de la hipótesis.

### Revisión de CW′

- La prueba de CW usa de la base solo tres cosas: la función de Hilbert de `Γ''`, que la pila borra `R` en el orden `σ` (franjas `C_{s−1} ≤ y < C_s`), y las dos paredes. Lo confirmé releyendo §6.8.
- Paredes de una pila `(P1)` cualquiera por el eje `y`: la franja `s` es la unión de `z < m'' − C_s − l`, `x < l` sobre los cortes `l` de `π_s`. El menor corte es `f_s` y el mayor es `m'' − C_s − u_s`. Vale para cualquier composición.
- Las condiciones de cadena (C1) no dependen de la base. (C2) y (C3) solo cambian por `f_s` y `u_s`.
- La cuenta de la primera parte de la pared `z = 0` solo usa `X ⊆ Λ`. No usa la base.

### H5. CW′: falta pedir `L'' ≠ ∅`

CW usaba `h_1, h_2 ∈ L''`. Así la clase `Λ` de cada escalera de las cadenas no es vacía y `a(R)` es corte propio.
CW′ quita los extremos. Con `L'' = ∅`, el punto de más adentro de cada cadena no tiene clase `Λ`. Entonces `a(R)` deja de ser corte y la cuenta de la pared `z = 0` cambia.
Corrección: agregar "con `|L''| ≥ 2`" al enunciado. Con al menos un punto en `L''` la prueba ya cierra. Con dos, `L''` es una recta, como pide el marco de §1.

### Imprecisiones

**R17. RS1, prueba, punto 4.** "Por el Lema LD" debe citar la versión por clase.
**R18. CW′.** Decir si `h_1`, `h_2` siguen en los datos. Sugerencia: "Los extremos `h_1, h_2` de CW se omiten. `f_s` y `u_s` son de la base".

### Controles de la cuarta revisión

Programas con prefijo `revision_s8_`. Código propio, escrito solo desde el informe.

| Prueba | Instancias | Fallas del Lema 4 | `Γ` completos | `Γ` incorrectos |
|---|---:|---:|---:|---:|
| RS1 en el borde: 70 % de los puntos de `L` en el tope de (H), luego bajados hasta (C) | 1.500 | 0 | 896 | 0 |
| Negativo: (C) violada con (H) válida | 500 | 500 | 316 | 316 |
| Negativo: (H) violada en 1 a 3 | 500 | 319 | 271 | 170 |

- Composición de las 1.500: `872` con `h`, `347` con fusión de 3 rectas o más, `1.077` con fantasmas, `1.204` con empates en `R`. `3 ≤ k ≤ 7`.
- El Hecho P se chequeó con una aserción en cada etapa: `0` fallas.
- Negativo de (C): en los `500` casos la recta `r_{s+1} r_{s+2}` es fantasma. No hubo ninguno sin fantasma. Confirma E2.
- CW′ con base RS1 (`revision_s8_cwp.py`): `400` certificados con (C1) a (C3), armados como ideales completos en 3 ejes. `0` fallas. En `491` de `686` intentos la base tenía 3 o más puntos de `L''` con peso distinto de 1: no es una base H2.
- Negativo de CW′: `286` casos sin alguna condición, `286` `Γ` incorrectos.

```
python3 revision_s8_rs1.py 1 1500 pos
python3 revision_s8_rs1.py 2 500 negC
python3 revision_s8_rs1.py 3 500 negH
python3 revision_s8_cwp.py 1 400
```

### Qué NO revisé en la cuarta ronda

- `gp_ag_INFORME.md` §0 y §4 a §7, y sus programas.
- Que la tabla de estados del informe refleje estos veredictos.
