Autor: Claude Opus 5.5 (Anthropic), revisor adversarial. Fecha: 5 de diciembre de 2026. Ningún humano lo revisó.

# Revisión de la lógica de reducción de `RESULTADO.md`

Alcance: secciones 1, 4 (Simetría), 5 (prueba de L5, corolarios de 8 y 9 puntos, barrido de 9 puntos) y la frase dual.
Leí también `barrer_9puntos.py`, `barrer_rl.py` y las funciones `configuraciones`, `GeoRL` y `cubrir_config` de `cubrir_rl.py`.
Leí el enunciado del Teorema H2 en `avances-2026-12-04/w2-fichas/RESULTADO.md` §6.2.

## Veredictos

| Punto | Veredicto |
|---|---|
| A. Marco (§1) | Correcto. Un hueco de redacción menor |
| B. Simetría (§4) | Correcto |
| C1. Prueba del Teorema L5 | Correcta. Dos huecos de redacción menores |
| C2. Corolario de 8 puntos | Correcto. H2 se aplica |
| C3. Barrido y corolario de 9 puntos | Correcto. Conteos repetidos con código propio. Dos huecos de redacción |
| D. Frase dual | Correcta en contenido. Redacción ambigua |

No encontré errores. Los huecos son de redacción. Ninguno cambia un resultado.

## A. Marco

- Una recta de `R` corta a `L` en a lo sumo un punto. Correcto: una recta con dos puntos de `L` es `L`, porque `L` es un flat; y `L` no tiene puntos de `R`.
- Un anfitrión está en a lo sumo 2 rectas de `R` si `k ≤ 5`. Correcto: las rectas por `u` son disjuntas fuera de `u`. Cada una tiene al menos 2 puntos de `R`. Entonces caben `⌊k/2⌋ ≤ 2`.
- Los cinco tipos con `k = 5` agotan los casos. Correcto. Dos ternas en 5 puntos comparten exactamente un punto. Tres ternas no caben. Una recta de 4 no admite una terna aparte.
- Toda `N` es una configuración más puntos libres. Correcto. Los datos `(M, S)` determinan `N`. Toda estructura `(M, S)` da un espacio lineal: el programa lo controla con un `assert` en `GeoRL`.
- Relleno y Lema R1. Correcto. `L` tiene al menos 2 puntos. Si hay 0 anfitriones, hay al menos 2 libres. Si hay 1, hay al menos 1 libre. El relleno usa `nfree = max(0, 2 − |anfitriones|)`. R1 agrega los libres que sobran.
- Control propio (`revision_logica_configs.py`). Enumeré los espacios lineales sobre `k ≤ 5` puntos desde cero. Enumeré los anfitriones sin tope de tamaño. Resultado:
  - tipos de `R`: 1, 1, 2, 3 y 5 para `k = 1, …, 5`. Coinciden con la tabla;
  - máximo de rectas de `R` por anfitrión: 2;
  - configuraciones y cámaras por tipo: `188/12.350`, `150/9.900`, `31/1.500`, `10/160`, `2/2`, `21/125`, `8/64`, `2/2`, `4/8`, `2/2`, `2/2`, `1/1`. Coinciden todas con la tabla de §5.
- Hueco menor (§1, línea "Toda `N` con `|N ∖ L| = k` es una configuración…"). Falta "salvo isomorfismo". Falta decir que `L` es el flat completo.
  Corrección: "Toda `N` con `|N ∖ L| = k`, con `L` el conjunto de todos los puntos de la recta, es isomorfa a una configuración más puntos libres de `L`."

## B. Simetría

Correcto.
- Las construcciones OM, P1 y D se definen solo con la estructura de rectas. Un automorfismo de la configuración las transporta. Los pesos de `L` se transportan junto con los de `R`; z3 los trata como variables libres.
- `camaras(conf)` toma una órbita del estabilizador sobre los `k!` órdenes. La acción `o ↦ g(o)` es la correcta para `a ↦ a ∘ g⁻¹`.
- Las cámaras son cerradas (`>=` en `cubrir_config`). Los empates quedan cubiertos.
- `reps` toma un representante por órbita de `Aut(tipo)`. Con los anfitriones sin etiqueta, eso es una `N` por clase de isomorfismo de pares `(N, L)`.
- El estabilizador actúa libremente sobre los órdenes. Por eso cámaras = estructuras etiquetadas × `k!/|Aut(tipo)|`. Mi control lo confirma: por ejemplo `990 × 10 = 9.900`.

## C. Sección 5

### C1. Prueba del Teorema L5

Correcta.
- `k = 0`: `N` tiene rango 2, fuera de la hipótesis. `k = 1` y `k = 2` están en la tabla (`r1`, `gp2`). No hay caso de `R` vacío con rango 3.
- Pesos reales positivos: el `unsat` sobre los reales positivos excluye en particular todo punto entero. Las regiones son condiciones suficientes en puntos enteros. Alcanza.
- Hueco menor 1 ("Si no, `N` es una configuración de la tabla más puntos libres"). Falta "salvo isomorfismo, con `L` como flat completo".
- Hueco menor 2 ("Si `k = 0`, `N` tiene rango 2"). Corrección: "Como `N` tiene rango 3, `k ≥ 1`."

### C2. Corolario de 8 puntos

Correcto.
- Con una recta de 3 o más puntos quedan `≤ 5` fuera.
- Con todas las rectas de 2 puntos, `N = U_{3,n}`. `R` está en posición general. `L` tiene 2 puntos, así que "a lo sumo dos puntos de `L` con peso distinto de 1" vale siempre. H2 pide "todo `|L|`, todo `|R|`". Se aplica.
- Sugerencia: decir que H2 da una pila `(P1)` y que el Lema 4 da la O-sucesión pura.

### C3. Barrido y corolario de 9 puntos

(i) Descripción completa. Correcto. Con recta más larga de 3, toda recta por `u ∈ L` y dos puntos de `R` tiene solo esos dos. Los pares de `u` son disjuntos. Un par no está en dos anfitriones ni dentro de una terna de `R`. Esos datos determinan `N`, y todo dato admisible da un espacio lineal.

Control propio (`revision_logica_9p.py`, `13` s). Enumeré de otra forma: empaquetamientos de ternas sobre 9 puntos que contienen `L = {6,7,8}`. Conté con `L` sin orden por Burnside.
- Sin filtro: `1.750.096` etiquetadas con `L` ordenado; `294.571` con `L` sin orden. Coincide con la nota.
- Con el filtro: `545.026` y `90.931`. Coincide con la nota.
- Los registros `certs_9p/resumen_9p_*.jsonl` tienen exactamente los índices `0 … 90.930`, cada uno una vez, todos `ok`.

(ii) Cámara `012345`. Correcto. La lista contiene todas las configuraciones etiquetadas. Es cerrada por permutaciones de `R`. El filtro es invariante por esas permutaciones: control con `310 × 20` permutaciones, `0` diferencias. La cámara es cerrada.
Hueco de redacción (§5, "una permutación de `R` lleva cualquier orden de pesos a ese"). Corrección: "La lista es cerrada por permutaciones de `R` y el filtro es invariante. Entonces una permutación lleva el par (configuración, orden) a uno de la lista con el orden `012345`."

(iii) Filtro. Correcto. El grado cuenta todas las rectas de 3 puntos, `L` incluida. El código compara tuplas en orden lexicográfico y acepta empates (`==` con el máximo).
Hueco de redacción: el texto no dice qué orden usa el "máximo". Corrección: "máximo en orden lexicográfico; con empate, se corren todas las ternas empatadas".

(iv) Puntos libres. Correcto. El barrido no usa R1. `L` tiene siempre 3 puntos. Un punto sin pares entra como punto libre (`nfree`). Los casos con dos o tres libres están en la lista (`i0 = i1 = i2 = 0` para tres). El filtro los descarta solo si otra terna tiene invariante mayor; esa otra terna se corre como `L`.

Corolario de 9 puntos: los cuatro casos (`≤ 8`, recta de `≥ 4`, todas de 2, más larga de 3) agotan las posibilidades. Correcto.

## D. Frase dual

Contenido: correcto.
Sea `M` de corrango 3. Entonces `M^*` tiene rango 3. `M^* ∖ lazos` es `N(a)`, con `N = si(M^*)` simple de rango 3 y `a` los tamaños de las clases de paralelismo.
- Lazos de `M^*` = colazos de `M`. Un colazo es un cono: no cambia `h(M)`. Entonces `h(M) = h(N(a)^*)`.
- Colazos de `M^*` = lazos de `M`. No se borran. Dan un punto `p` de `N` con `a(p) = 1` y `N ∖ p` de rango 2. Es el tipo `r1`; ya está cubierto.
- Dual de rango menor que 3: no es corrango 3. Queda fuera de la frase, y no hace falta.

Hueco de redacción. "cuyo dual, sin lazos," se puede leer como hipótesis ("el dual no tiene lazos"). Esa lectura pide que `M` no tenga colazos. Da un enunciado más débil.
Redacción propuesta (mínima):
"Dicho con el dual: vale la conjetura de Stanley para todo matroide `M` de corrango 3 cuya simplificación del dual, `si(M^*)`, tiene a lo sumo 8 puntos (9 en el corolario siguiente). Los lazos y colazos de `M` están permitidos."

## Controles

| Control | Programa | Resultado |
|---|---|---|
| Tipos, configuraciones y cámaras con `k ≤ 5` | `revision_logica_configs.py` | 12 filas, todas iguales a la tabla de §5 |
| Máximo de rectas por anfitrión con `k ≤ 5` | `revision_logica_configs.py` | 2 |
| Configuraciones de 9 puntos, sin filtro y con filtro | `revision_logica_9p.py` | `294.571` y `90.931`, iguales a la nota |
| Invariancia del filtro por permutaciones de `R` | `revision_logica_9p.py` | `6.200` pruebas, `0` diferencias |
| Índices del barrido de 9 puntos | lectura de `resumen_9p_*.jsonl` | `90.931` índices distintos, todos `ok` |

Registros: `revision_logica_configs.log` y `revision_logica_9p.log`.

## Qué no revisé

- Los certificados, las fórmulas de las regiones y las respuestas de z3.
- El Teorema CW″, el Lema R1, el Lema 4 y el Teorema W1.
- La prueba del Teorema H2. Solo leí su enunciado.
- Que `cubrir_config` interprete el orden `012345` como `a(r_0) ≥ … ≥ a(r_5)`. Leí las líneas que lo arman y lo hacen así, pero no seguí el resto del programa.
- No enumeré las matroides de 9 puntos módulo isomorfismo. No hace falta: el barrido recorre todas las etiquetadas.
