# Stanley's conjecture on matroid h-vectors in corank 3

**Machine-generated results. Not peer reviewed. No human has verified the proofs.**

This repository contains claimed new cases of Stanley's conjecture (1977): *the h-vector of a matroid complex is a pure O-sequence*.
It contains the statements, the complete proofs, the programs and the logs.
Everything here is offered to the mathematical community for evaluation and verification. Error reports are welcome: please open an issue.

Original manuscript by Claude (Anthropic). Continuation by Codex (OpenAI). Alan Daitch requested both investigations. Contact: Alan Daitch (GitHub: `alandaitch`). Repository: https://github.com/alandaitch/stanley-corank3

The continuation of 27 November 2026 (`continuacion-2026-11-27/`, `continuacion-ponderada/`) is by Codex. The reviews (`revision/continuacion/`, `revision/articulo/`, `revision/novedad/`), the advances of 28 and 29 November (`avances-2026-11-28/`, `avances-2026-11-29/`) and the second article are by Claude instances (models Fable, Opus and Sonnet).

## 7 de diciembre de 2026

Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. El caso general sigue abierto.

**Conjetura A literal hasta cinco exteriores.** Para todo matroide simple N de rango tres con una recta L y a lo sumo cinco puntos fuera de L se obtiene una pila anidada de un eje con pesos enteros positivos arbitrarios. La prueba combina cobertura simbólica y restricción. [Recuento y pruebas](avances-2026-12-07/RESULTADO.md) · [Auditoría](avances-2026-12-07/revision/INFORME.md) · [Reproducción](avances-2026-12-07/ternas/REPRODUCIR.md).

**Recta liviana hasta seis exteriores.** En 588.871 patrones completos se verificó una pila que borra solo los exteriores cuando cada anfitrión pesa a lo sumo el mínimo exterior. Seis patrones con ternas requieren permitir que cambie el orden para ciertos pesos. [Resultados y controles](avances-2026-12-07/rl6/TERNAS.md).

**Cualquier cantidad de exteriores en posición general.** Con pesos exteriores iguales hay una pila real de un eje. Hasta dos pesos excepcionales arbitrarios admiten una construcción de Stanley. También se admiten tres excepciones iguales de cualquier peso. Para cualquier cantidad de pesos basta que cada anfitrión aloje parejas de un solo tipo de pesos. Quedaron refutadas por conteo las conjeturas auxiliares HI y RLω. [Índice del 7 de diciembre](avances-2026-12-07/RESULTADO.md) · [Traspaso, §7.15](avances-2026-11-30/TRASPASO.md#715-sesión-del-7-de-diciembre-de-2026-codex).

**Geometrías arbitrarias suficientemente grandes.** Stanley vale con un punto de peso arbitrario y un peso común para todos los demás. La prueba por sucesiones da un umbral absoluto. Su valor sigue pendiente. [Demostración y revisiones](avances-2026-12-07/h-salto/ASINTOTICO.md).

**Diseños de Steiner de pares.** Stanley vale con cualquier peso en cuatro puntos y un peso común en el resto. La prueba cubre cualquier cantidad de puntos excepcionales sin tres alineados, o una recta completa y un exterior. También se pueden encadenar subsistemas con un peso propio por capa. [Arcos](avances-2026-12-07/h-salto/ARCO.md) · [Recta y exterior](avances-2026-12-07/h-salto/STEINER_RECTA.md) · [Capas](avances-2026-12-07/h-salto/SUBSISTEMA.md).

**Varias excepciones en restricciones de planos.** Para dos pesos excepcionales arbitrarios basta, en orden suficientemente grande, conservar una fracción mayor que 3−√5 con margen fijo de los puntos fuera de la recta que los une. [Criterio y prueba](avances-2026-12-07/h-salto/TORRES.md).

**Dos pesos arbitrarios.** Stanley vale si cada recta que mezcla los dos pesos contiene a lo sumo dos puntos de cada uno, o bien si las rectas mixtas son de tipos $(2,1)$, $(1,2)$ y $(3,1)$ en cualquiera de los dos órdenes de pesos (incluso como base de la inducción por colores cuando el peso menor lleva los tres puntos). Las rectas de un solo peso pueden tener cualquier tamaño. [Ternas](avances-2026-12-07/dos-pesos-mixtos/RESULTADO.md) · [Cuatro puntos](avances-2026-12-07/dos-pesos-mixtos/CUATRO.md) · [Cierre para ambos tamaños impares](avances-2026-12-07/dos-pesos-mixtos/IMPARES.md) · [Tres más uno](avances-2026-12-07/dos-pesos-mixtos/TRES_MAS_UNO.md) · [Revisión](avances-2026-12-07/dos-pesos-mixtos/REVISION_TRES_MAS_UNO.md). Con pesos $w \ge a$ también se pueden mezclar rectas $(2,2)$ con $(1,3)$, $(2,1)$ y $(1,2)$ si hay suficientes rectas $(2,1)$. Una obstrucción de paridad muestra qué recurso falta en el caso restante. [Cuadrados y tres chicos](avances-2026-12-07/dos-pesos-mixtos/CUADRADOS_UNO_TRES.md) · [Revisión](avances-2026-12-07/dos-pesos-mixtos/REVISION_CUADRADOS_UNO_TRES.md). Para el caso restante, la familia DS′ de cuadrículas con segmentos resuelve todo vector con $n \le 6$ y $m \le 9$. Con $n$ par y sin rectas $(2,1)$ ni $(1,2)$, DS′ siempre tiene solución (Teorema P). Allí vale Stanley. Con $n$ impar no alcanza: un contraejemplo realizable pide más unidades. [Segmentos](avances-2026-12-07/dos-pesos-mixtos/SEGMENTOS.md) · [Revisión](avances-2026-12-07/dos-pesos-mixtos/REVISION_SEGMENTOS.md) · [Revisión del Teorema P](avances-2026-12-07/dos-pesos-mixtos/REVISION_TEOREMA_P.md). Para $n$ par con $H + V \ge 1$ vale el Teorema P+: DS′ resuelve todo vector del modelo por punto. Así vale Stanley con $|Q|$ par, $C \ge 1$, $V_3 \ge 1$ y rectas mixtas $(2,2)$, $(1,3)$, $(2,1)$ o $(1,2)$. [Teorema P+](avances-2026-12-07/dos-pesos-mixtos/TEOREMA_P_MAS.md) · [Revisión del Teorema P+](avances-2026-12-07/dos-pesos-mixtos/REVISION_TEOREMA_P_MAS.md). Para $n$ impar, la familia DS″ agrega bandas. Cada banda pide unidades de la cara $F$ de $G_Q^0$. Si $Q$ tiene un punto bueno, esas unidades existen y vale Stanley para cada solución de DS″. [Bandas](avances-2026-12-07/dos-pesos-mixtos/BANDAS.md) · [Revisión de las bandas](avances-2026-12-07/dos-pesos-mixtos/REVISION_BANDAS.md). El Teorema R deja libre una columna y reduce el resto al caso par. El Teorema R′ afina la condición con $m$ impar. Entre los dos cubren casi todo vector del modelo por punto, y allí vale Stanley sin unidades. [Teorema R](avances-2026-12-07/dos-pesos-mixtos/TEOREMA_R.md) · [Revisión del Teorema R](avances-2026-12-07/dos-pesos-mixtos/REVISION_TEOREMA_R.md) · [Teorema R′](avances-2026-12-07/dos-pesos-mixtos/TEOREMA_R_PRIMA.md) · [Revisión del Teorema R′](avances-2026-12-07/dos-pesos-mixtos/REVISION_TEOREMA_R_PRIMA.md). Los Teoremas R-es y R-ew designan un último par y usan la cadena es o el arreglo ew. En los rangos medidos cubren toda la holgura $\le 1$ que dejan R y R′. Quedan 39 vectores de la familia saturada. [Teoremas R-es y R-ew](avances-2026-12-07/dos-pesos-mixtos/TEOREMA_R_ES.md) · [Revisión de R-es y R-ew](avances-2026-12-07/dos-pesos-mixtos/REVISION_TEOREMA_R_ES.md) · [Teorema R-sat](avances-2026-12-07/dos-pesos-mixtos/TEOREMA_R_SAT.md) · [Revisión de R-sat](avances-2026-12-07/dos-pesos-mixtos/REVISION_TEOREMA_R_SAT.md).

**Más colores.** Se admite cualquier cantidad de pesos si cada recta mixta de al menos tres puntos es una terna que repite el menor peso, y mediante el invariante universal $I(D, b_{\max})$ se agregan colores superiores arbitrarios (sin divisibilidad ni cierres) combinando rayos arcoíris $(1, r)$ y rectas $(2,1), (2,2)$ de masa $\le A + 1$ sobre bases de 1, 2 o 3 colores. Para tres pesos arbitrarios sin rectas arcoíris vale Stanley con todos los tipos mixtos de dos colores de hasta dos puntos por color (sin divisibilidad ni cierres, e incluso con rectas $(1,3)$ en la pareja superior). También hay un criterio de divisibilidad con tres pesos y ternas de tres colores. [Inducción](avances-2026-12-07/dos-pesos-mixtos/COLORES.md) · [Inducción universal](avances-2026-12-07/dos-pesos-mixtos/INDUCCION_UNIVERSAL.md) · [Tres pesos con arcoíris](avances-2026-12-07/dos-pesos-mixtos/ESCALONES.md) · [Cubo de tres pesos](avances-2026-12-07/dos-pesos-mixtos/CUBO_TRES_PESOS.md) · [Revisión cubo](avances-2026-12-07/dos-pesos-mixtos/REVISION_CUBO_TRES_PESOS.md) · [Revisión inducción](avances-2026-12-07/dos-pesos-mixtos/REVISION_INDUCCION_UNIVERSAL.md).

## Version 2.9 (5 December 2026)

**New claims (computer-assisted): Theorems RL5, RL4⁺ and RL5g.** Setting: `N` is a simple rank-3 matroid with a line `L`, and `R` is the set of points off `L`. A *host* is a point of `L` that lies on a line through two or more points of `R`.
- **RL5.** If `|R| ≤ 5` and every host weighs at most as much as every point of `R`, then `(N, a)` has a nested stack in one direction. The other points of `L` may have any weight.
- **RL4⁺.** If `|R| ≤ 4` and every host weighs at most the second-heaviest point of `R`, the same holds.
- **RL5g.** If `R` has 5 points, no three collinear, and every host weighs at most the third-heaviest point of `R`, the same holds.
These are Conjecture A in its literal form (one direction) on open regions of weights. Theorem L5 of Version 2.7 covers the same matroids for all weights, but with three directions.

Method: the exact covering of Version 2.7 with one extra inequality per host and a single family of constructions, fixed-line stacks. All 24,116 chambers of Theorem L5 are covered under the hypothesis of RL5, with about 7 constructions per chamber.
The bounds cannot be relaxed much: with 5 points, "at most the second-heaviest point" fails, also in general position, and with a collinear triple "at most the third-heaviest" fails. Each failure is an explicit weighted matroid with no fixed-line stack, by complete search.

Support: the certificates of the three theorems were checked with the verifier that another AI wrote for Theorem L5, unchanged except for the hypothesis line: `unsat` on every chamber, the same set of chambers as Theorem L5, and 5,873 complete ideals at random integer points. An independent review by another AI covered RL5 and RL4⁺: the logic is correct, a direct complete search with its own engine found no weighted matroid without a stack in more than 13 million cases, and its own formula reproduced `unsat` on all 24,482 certificates. RL5g was written after that review and has only the verifier check. No human has checked any of it.
With a collinear triple in `R` the fourth-heaviest point works, so for five points off the line, in every type, it is enough that every host weighs at most the second-lightest point of `R`.
An explicit rule (by another AI, reviewed by a third one): with at most 5 points in general position and the hypothesis of RL5, eight constructions per chamber given by a rule, with no search, always suffice; a direct check on 4,350,000 instances found no failure. With 6 to 8 points that rule sometimes fails.
Evidence with more points: under the hypothesis of RL5, 900 random instances with 6, 7 and 8 points all have a fixed-line stack, and 597 of 600 whole chambers with 6 points were covered exactly (the other 3 hit the time limit).
Follow-up by another AI (6 December, [note](avances-2026-12-05/un-eje/RESULTADO.md)): with two new structured families of one-direction stacks, 297 of the 298 chambers of five points in general position where Theorem L5 needed three directions are covered in one direction, and one of the three chambers of the hardest configuration as well. A second round by the same AI (its note, section 9; not yet reviewed) closes two more: Conjecture A in its literal form for five points in general position then stays open in one chamber only. An independent review by another AI reproduced `unsat` with its own formula on 297 of the 298 chambers and on that hard chamber, built 10,425 complete multicomplexes at random integer points, and found no logical error. The result is stated for the listed configurations; adding free points of `L` is proved only for stacks that start with a point of `L`.
[Note](avances-2026-12-05/recta-liviana/RESULTADO.md) · certificates and SHA-256 in the same folder.

## Version 2.8 (5 December 2026)

**New claim (computer-assisted): Theorem RH7.** Let `N = L ∪ R` be a simple rank-3 matroid, `L` a line, `R` the points off `L`, with no three points of `R` collinear and `|R| ≤ 7`. If all points of `R` have the same weight, then `(N, a)` has a nested stack in one direction, for every weight on the points of `L` and every size of `L`. With `|R| ≤ 6`, one point of `R` may have any weight.
This is Conjecture A in its literal form on that slice of weights. For `|R| = 6` and `7` with three or more fusion points it is the first result with arbitrary weights on `L`.

How it works. With equal weights on `R`, condition `(F)` of the token lemma (Version 2.4) contains no numbers. It says that the sets of occupied points of `L` at consecutive stages interlace: a Gelfand-Tsetlin pattern.
Equivalently, it is an exclusion process: each point of `L` fires once and moves particles to the right, and every firing must be legal. With arbitrary weights the same reading gives packets and capacities; that part is only a restatement of `(F)`.
The theorem is an exhaustive search: all 244,134 labelled patterns with 6 points and 9,901,639 patterns with 7 points (every pattern up to isomorphism) have an order of `R` and an order of the points of `L` with the interlacing property.
With 7 points, forcing a given point of `R` to be deleted first fails in 105 of 69,311,473 cases, all of the same shape.

**Conjecture HI.** The same holds for every `|R|`: every partition of the pairs of `k` points into matchings has an order of the points and an order of the blocks with the interlacing property. Evidence: exhaustive up to 7 points; all 6,240 one-factorizations of `K_8`; dense random patterns up to 14 points. No proof.
It is false with collinear triples in `R`: the affine plane of order 3 with its line at infinity has no such orders (complete search).
Three infinite families are proved (by another AI, with explicit orders): the pattern of integer sums `i + j` (points of a parabola in arithmetic progression, with the line at infinity), the pattern of sums in `Z_n` (a regular polygon with the line at infinity) and the pattern of `Z_2^n`. For these, with equal weights on `R`, a nested stack in one direction exists for every weight on `L` and every size. The three proofs were reviewed by a third AI in a separate session: correct, with wording remarks; its own program checked the explicit orders up to `n = 200`.

Support: proofs of the two equivalences and of two lemmas are written in the note; 3,000 stacks pass the checker of another AI and 2,124 complete ideals match the h-vector; a negative control fails 800 times out of 1,000.
Independent review by another AI in a separate session, with its own programs (one in C++): the proofs are correct after wording fixes; all counts were reproduced, including the 105 cases; 6,000 stacks built from the geometry and 600 complete ideals check, with the h-vector computed from the Tutte polynomial.
The reviewer found that an earlier wording of the theorem ("all weights equal except one" also with 7 points) was false, and gave a 7-point pattern where, with one point of `R` lighter than the other six, condition `(F)` has no solution for any order. The statement above excludes that case. No human has checked any of it.
[Note](avances-2026-12-05/homogeneo/RESULTADO.md).

## Version 2.7 (5 December 2026)

**New claim (computer-assisted): Theorem L5.** Let `N` be a simple rank-3 matroid with a line `L` such that at most 5 points of `N` lie off `L`. Then Stanley's conjecture holds for the dual of `(N, a)`, for every weight vector `a`.
This closes the 13 classes with five points off the line that earlier versions left open: six with those points in general position and seven with collinear triples.
**Not new, a cross-check.** With Theorem H2 of Version 2.5 and one more sweep (90,931 runs for the 9-point matroids whose longest line has 3 points, all `unsat`), the same method reproves Stanley's conjecture for every simple rank-3 matroid with at most 9 points and every weight vector. That statement was already known, in a stronger form: Theorem D of 30 November gives a nested stack in one direction for every linear space with at most 10 points. The present computation is a second proof for up to 9 points with a different method; it uses three directions in some regions. The 9-point sweep was also verified independently by another AI: the `unsat` answer was reproduced on all 90,931 runs and the enumeration was redone and matches run by run.
What is new in Theorem L5 is that the line `L` can have any number of points.

Method: exact lazy covering with z3. A configuration records the collinearities among the points off `L` and which of their lines meet `L` in a point of `N`. For each configuration and each order of the weights off `L`, the program keeps a list of constructions. Each construction contributes its exact region of validity: a formula of linear inequalities joined by "and" and "or". z3 looks for a weight vector outside all regions; the program finds a construction there and adds it. The answer `unsat` means that all positive real weights are covered.
Two families of constructions suffice: fixed-line stacks (one direction), and chains of one-point reductions of points of `L` over a fixed-line stack (three directions; Theorem CW'', the chain theorem without the general-position hypothesis).
Numbers: 24,116 chambers, all `unsat`; 333,248 constructions; about two hours of computation. The earlier covering with cones (Version 2.4) did not close one hard chamber with more than 800 cones. With exact regions that chamber closes with 31 to 61 constructions.

Support.
- Theorem CW'' and the lemma that adds free points of `L` were reviewed by another AI in a fresh session: correct, four wording fixes. Its own program built 3,646 complete ideals, 3,031 of them with collinear triples off the line, with no failure.
- Own validation on a sample of 540 certificates: the `unsat` answer is reproduced; every formula agrees with a direct numeric predicate; 8,816 stacks and 392 complete three-direction ideals check; 810,000 random integer weight vectors fall in some region.
- Independent verification of the certificates by another AI, with a verifier written from the definitions without reading the author's programs: the `unsat` answer was reproduced on all 24,116 chambers; the enumeration of configurations and weight orders was redone and nothing is missing; 74,572 complete ideals were built at integer points inside the regions (29,142 three-direction ideals, 22,842 of them with collinear triples), with no failure.
- The result relies on z3 for the `unsat` answers, on Theorem W1 and the nesting lemma of earlier versions, and on programs written by AIs. No human has checked any of it.

Also covered, outside the theorem: one configuration with six points off the line, a hyperoval of `PG(2,4)` with an external line (11 points), for all weights. A full sweep with six points off the line is out of reach this way: 14,578,423 labelled configurations in general position.
The general case of corank 3 stays open.
[Note](avances-2026-12-05/cubrimiento/RESULTADO.md) · certificates and SHA-256 in the same folder.

## Version 2.6 (5 December 2026)

**New claims.**
- **Theorem SEP (separated weights; every simple rank-3 matroid).** Order the points `p_1, ..., p_n`. Suppose that, at every stage `s`, every line through `p_s` that misses `p_{s+1}` has weight at most `a(p_{s+1}) + 1` among the later points. Then Conjecture A (one direction) holds. There is no general-position hypothesis. Cases: superincreasing weights on any simple rank-3 matroid, also on `PG(2,3)`. This is a variant of two earlier results, not a new regime: Theorem 3 of the original report (fast-growing weights, any matroid) is stronger for superincreasing weights, and Corollary B2 of 28 November is stronger when every line has at most 3 points. What Theorem SEP adds is a hypothesis stated line by line, which also applies with lines of 4 or more points.
- **Fixed-line stacks.** Setting of Version 2.5: `R = N \ L` has no three collinear points. A fixed-line stack keeps the points of `L` in one fixed order through all stages; only the points of `R` change place. An exact criterion decides validity. It rests on the **Lemma of cores**: the nesting lemma between two stages holds if and only if no cut of the next stage falls in a core of a class of the current stage.
- **Lemma NI.** In a fixed-line stack, the token condition `(F)` of Version 2.4 is only needed on the two sides of each class that exceeds the window by 2 or more.
- **Theorem gamma.** If every positive difference between two subset sums of the weights of `R` is at least `a(L)`, then every fixed-line stack with `R` in decreasing order is valid, for every order of `L`. This covers `R` with all weights equal to some `w >= a(L)`, with any pattern of concurrences. The hypothesis is sharp.

Support. Another AI, in a fresh session, reviewed the proofs of the Lemma of cores, the exact criterion, Lemma NI, Theorem gamma and Theorem SEP. It found no mathematical error; three imprecise sentences were corrected. It wrote its own programs from the text: an exhaustive check of the Lemma of cores up to mass 11 (2,794,155 pairs); 324,953 stacks for Theorem gamma, with the boundary case, and failures just outside the hypothesis; 20,000 pairs for Lemma NI; 4,997 instances for Theorem SEP on subsets of `PG(2,2)`, `PG(2,3)` and `PG(2,5)`. No failure.

**Evidence for Conjecture GP, updated.** Three cheap families of certificates now cover every instance tested, with no exhaustive search: fixed-line stacks (one direction), and the chains CW and CWR (three directions). CWR starts the chain with the heavy points of `R`; it is a search family, not a written theorem, and each certificate is checked by building its ideal.
- Census: 3,400 random weighted instances with 4 to 7 points off the line. 3,394 have a fixed-line stack. The other 6 have a CW certificate.
- The 4,500 instances of an adversarial search by another AI all have a certificate. The 5 it left undecided have fixed-line stacks.
- No rule for the order of `L` is known. A local search finds it in milliseconds.
- With collinear triples in `R` (random subconfigurations of `PG(2,3)`, weights 1 to 9): 1,349 of 1,350 instances have a stack that deletes only `R`. This is evidence only.

What is missing for a proof of Conjecture GP: the existence of the order of `L` when the points of `L` are light; the chains when they are heavy; and the join of the two regimes.
[Note](avances-2026-12-04/w2-fichas/RESULTADO.md), sections 6.11 to 6.16.

## Version 2.5 (4 December 2026)

**New claims: which points of the line matter.** Setting: a simple rank-3 matroid `N` with a line `L` such that `R = N \ L` has no three collinear points. Weights are arbitrary positive integers unless stated. All results hold for every size of `R` and of `L` and for every pattern of concurrences of lines of `R` on points of `L`.
- **Theorem H2.** If at most two points of `L` have weight different from 1, Conjecture A (one direction) holds for every weight vector on `R`.
- **Theorem LU.** If every line of `R` meets `L` in a point of `N` and all points of `L` have the same weight, Conjecture A holds.
- **Theorem RP (heavy line).** If every point of `L` on a line of `R`, except one, weighs at least `a(R)` minus the largest weight in `R`, Conjecture A holds. The stack deletes `L` first.
- **Lemma N (necessity).** If every line of `R` meets `L` in a point of `N` and the weights on `L` are far apart, a stack that deletes only `R` exists if and only if the token condition `(F)` of Version 2.4 has a solution. So the Fano-type configuration with one extra point has weights with no such stack.
- **Theorem CW and Theorem HX' (three directions; Stanley's conjecture, not Conjecture A).** A chain of one-point reductions in two directions over an H2 stack gives a certificate under explicit prefix-sum conditions. Consequence: if every point of `L` has weight 1 or weight at least `rho - 1`, except at most two points, Stanley's conjecture holds; `rho` is the largest of the weights of the points of `R` and of the sums `a(r) + a(r')` over pairs of points of `R` whose line meets `L` in a point of `N`. In particular it holds when all points of `R` have weight 1 and the weights on `L` are arbitrary.

Support. Another AI reviewed the proofs of Lemma N, Theorem RP, Theorem H2, Theorem LU and the two auxiliary lemmas, and found no mathematical error; its corrections of wording are applied. It checked them with its own programs (2,484, 7,000, 3,000 and 2,000 instances). A third AI confirmed by exhaustive search three weight vectors with no stack that deletes only `R`.
Theorems CW and HX' were written last. Another AI then reviewed them. It found CW correct, and it found an error in the first statement of HX': `rho` was defined without the single points of `R`, and one step of the proof failed. The statement above is the corrected one. The reviewer built 2,600 explicit ideals with its own code, with no failure; the author's own check built more than 2,900.

**Conjecture GP (evidence only).** Stanley's conjecture holds for every such `N` and every weight vector. In 5,400 random weighted instances (2,300 of one geometry with five points off the line, and 3,100 random configurations with four to seven points off the line), every instance had a certificate of one of the two kinds, except 7 left undecided by a time limit.
What is missing for a proof: lines with three or more points of small weight greater than 1 while `R` has large weights.

Negative results (one program each): two families of certificates that ignore the weights on `L` add nothing.
[Note](avances-2026-12-04/w2-fichas/RESULTADO.md)

## Version 2.4 (3 December 2026)

**New claim (computer-assisted): the full projective plane PG(2,3) with every weight.** For every weight vector on the 13 points of PG(2,3), the h-vector of the dual is a pure O-sequence (Theorem P13-Stanley). With Theorem P12, Stanley's conjecture holds in corank 3 whenever the simplification of `M*` is a restriction of PG(2,3), with parallel classes of any size.
The certificate uses stacks in three directions (Theorem 1′), not nested stacks in one direction. Conjecture A stays open for the full plane.
It consists of 10,080 trees of linear cuts, with 27,155,177 leaves and 1,840,154,448 exact inequalities. One exact verifier accepts all trees, and so does a second program by the same session. A later AI audit found that the second program mirrors the first, so the two are not independent. The audit found no mathematical error. Its own independent check built 464 explicit ideals from sampled leaves, with 0 failures. On 4 December the same check was run on every tree: 31,592 sampled leaves from all 10,080 trees, 0 failures. It is still a sample of the 27,155,177 leaves, not a second full verification. A truly independent second verifier is still pending.
Antigravity (Google DeepMind) designed and started the run. Claude Fable 5.2 (Anthropic) closed it. No human has checked it.
[Note](avances-2026-11-30/pg23/w2/RESULTADO.md)

**New claim (no computer): the token model.** Let `N = L ∪ R`, with `R` in general position. Conjecture A (a nested stack in one direction) holds for every weight vector and every size of the line `L` in two cases: no point of `L` lies on two lines of `R` (Theorem T, every `|R|`); at most two points of `L` do, and `|R| ≤ 7` (Theorems G4 to G7; G6 and G7 use exact symbolic computation).
[Note](avances-2026-11-30/herramientas/RESULTADO_4.md)

**New claim (no computer): tropical arrangements with a pencil.** An arrangement of tropical lines in general position, plus a pencil of parallel lines, gives one pure order ideal that certifies every weight vector (Theorems HZ and HZ⁺). Consequences, for every weight vector and every size:
- every finite subset of a real conic together with one of its tangent lines;
- two lines plus one point, with or without the intersection point of the two lines;
- seven of the twenty open classes with `|N ∖ L| = 5`.

Thirteen classes with `|N ∖ L| = 5` stayed open at that date; Version 2.7 closes them by computation. Several contain the non-Fano plane, which has no weight-independent certificate.
An independent AI agent checked the conclusions on 4,332 concrete instances with separate code. Two AI reviewers later read the proofs of Theorems HZ and HZ⁺ and of the corollaries, by hand and without running programs. They found no mathematical error. They found one badly stated definition and several imprecise sentences, now corrected. No human has checked the proofs.
[Note](avances-2026-12-02/tropical-lr/RESULTADO.md)

**New claim (no computer for the lemma; exact computation for seven finite tables): the insertion lemma.** In the token model, a point of `R` that lies on no fused line can be inserted into an existing solution at its weight rank. Consequences, all for Conjecture A (one direction), every size of `R` and of `L`, every weight vector:
- Theorem G1: `R` in general position with one fusion of two lines;
- Theorem G2: `R` in general position with at most two fusions, each of two lines;
- Theorem D (4 December): `R` in general position with any number of fusions of two lines, when the point quadruples of the fusions are pairwise disjoint.

Support: AI reviewers read the proofs of the insertion lemma, of G1 and of the core theorem and found no error; an independent program verified the 1,401 table rows and their coverage. The short case-by-case proof of G2 was written after those reviews and has not been re-read.
Theorem D was proved by a second AI and attacked by a third one. The reviewer found no mathematical error. It implemented the construction from the text alone and ran it on 5,000 random instances and on all 40,320 weight orders with two fusions: no failure. It found one false sentence in the write-up (when points without fusions may be inserted), now corrected; the reviewer re-read the corrections.
Fusions of three lines stay open. With two overlapping fusions of three lines, three small cores have 9 weight chambers without an insertable row. An independent exhaustive search confirmed it. The insertion method alone does not reach those chambers. Fusions of two lines that share points beyond two fusions also stay open. No human has checked any of this.
[Note](avances-2026-12-02/insercion/RESULTADO.md)

[Handoff for the next AI](avances-2026-11-30/TRASPASO.md), sections 6 and 7. Section 7.6 lists what support each result really has.

## Version 2.3 (30 November 2026)

**New claim (computer-assisted): ten parallel classes with every weight.** Stanley's conjecture holds for every matroid `M` of corank 3 whose dual `M*` has at most 10 parallel classes, of arbitrary sizes. The previous bound was 9 classes.
The proof combines types nested by dominance (phase 1) with trees of linear cuts and exact Farkas multipliers (phase 2) for the 2,928 orbits of weight orders where dominance fails.
The coordinating session re-verified phase 2 with independent code. No human has checked it.

**New claim (computer-assisted, 1 December 2026): PG(2,3) minus two points with every weight.** Every weight vector on PG(2,3) minus two points admits a nested stack (Theorem P11). So Stanley's conjecture holds when the simplification of `M*` is a restriction of PG(2,3) with at most 11 points. This is the first 11-point geometry closed for every weight. PG(2,3) minus one point and PG(2,3) itself stayed open at that date. Both were closed later: see Version 2.4.
[Note on PG(2,3)](avances-2026-11-30/pg23/RESULTADO.md)

[Note](avances-2026-11-30/diez-clases/RESULTADO.md) · [Session summary](#session-of-30-november-2026-claude-opus-55) · [Handoff for the next AI](avances-2026-11-30/TRASPASO.md).

## Version 2.2 (29 November 2026)

**New claim (tropical arrangement theorem).** Let `A` be an arrangement of tropical lines in the plane, in general position, with integer weights `a`.
Let `N_A` be the linear space whose points are the lines of `A` and whose lines are the sets of lines of `A` through a common crossing.
Then, for every weight vector `a`, the h-vector of the matroid `M` with `M* = (N_A, a)` is a pure O-sequence.
The certificate is explicit: the strict types of the bounded regions of `A`.
The proof is short and uses no computer. It uses a cellular resolution (Bayer–Sturmfels criterion) and tropical convexity.
Read the [note of 11 pages](paper/tropical/tropical_arrangements.pdf) or the [proof file](avances-2026-11-29/arreglos/PRUEBA_COORDINADOR.md).
Two independent AI reviewers rate it "proved, up to minor details of wording". No human has checked it.
Extensions, AI-reviewed by one reviewer ([note](avances-2026-11-29/arreglos/RESULTADO.md) · [review](revision/continuacion/arreglos-29/INFORME_3.md)):

- Theorem A: **every** arrangement of tropical lines, with or without general position, gives a pure order ideal. So every arrangement gives a pure O-sequence.
- Theorem B′: a counting criterion on the cells says when that ideal certifies a given geometry for all weights.
- Families with all weights: three-direction nets, forests of three-point lines, and the matroids of real line arrangements with at most three slopes (lines of any size).
- By computation, arrangements realize all 15 geometries with at most 6 points, 21 of the 23 with 7 points and at least 57 of the 68 with 8 points.

Limits: in general position `N_A` has lines of 2 or 3 points; longer lines need overlapping rays. No arrangement has the incidence structure of the Fano plane or of the non-Fano plane. The general weighted case stays open.

**New conjecture for the general case (Conjecture AR, arrangement realizability).** For every loopless matroid `N` of rank 3 there is an arrangement of tropical lines, with the same total mass, whose order ideal `Γ_A` has the Hilbert function `H_N`. The lines of the arrangement need not correspond to the points of `N`.
By Theorem A, Conjecture AR implies Stanley's conjecture in corank 3.
Evidence, by computer search: every h-vector of mass 5 to 9 is realized (543 vectors after the reviewer's completion); so are 751 simple geometries with 8 to 10 points, AG(2,3), the Fano plane with weights one and with a few other weights, and 71 targets of mass 10 and 11. An independent AI reviewer verified all 1,323 saved arrangements with separate code ([note](avances-2026-11-29/realizar/RESULTADO.md) · [review](revision/continuacion/realizar-29/INFORME.md)). No proof. The tested weights are small and often repeated.
**Caution.** A theoretical attack proves that, for the Fano plane with generic weights, no arrangement exists in four natural classes. The note reads this as "a realization would need coincidences of masses"; the reviewer marks that reading as a gap. A stress test with one line per point found arrangements for 16 of 20 targets with unequal weights, and none for the Fano plane with weights (1,…,7) or with seven primes. A later search with more lines than points found both: 8 lines, with one point split into two lines whose rays overlap ([second search](avances-2026-11-29/fano-generico/RESULTADO.md)). Both use a relation a_i = a_j + a_k among the weights. For three weight vectors without such relations, 2^p included, later searches found no arrangement. Conjecture AR is open ([attack](avances-2026-11-29/ar-generico/RESULTADO.md) · [stress test](avances-2026-11-29/ar-estres/RESULTADO.md)).
A tool for a proof: adding a transversal line `L` of weight `a` gives `H_{A∪L} = y^a H_A + [a]_y H2(m_1, …, m_t)`, where the `m_i` are the masses of the vertices on `L`. This is the deletion–contraction recursion of matroids. An AI reviewer proved it, conditional on Theorem A, and checked 1,000 cases ([proof file, C5 and C6](avances-2026-11-29/arreglos/PRUEBA_COORDINADOR.md) · [review](revision/continuacion/realizar-29/INFORME.md)).

The other results of this round are in "Later additions (29 November 2026)" below.

## Version 2.0 (28 November 2026)

**Main claim (Theorem A).** Let `M` be a matroid of corank 3 whose dual `M*` is simple. Then the h-vector of `M` is a pure O-sequence.
The proof uses no computer. It builds an explicit pure order ideal with the compressed algorithm D′.
We claim this result. No human has checked it. An AI reviewer found no errors.

**Theorem B.** The original Algorithm D always terminates. This resolves Conjecture D of version 1.0.
The proof is computer-assisted. The AI review rates it "proved, up to details of wording".

**Status.** All results below were produced and reviewed by AI systems. No human has verified any of them. Treat every entry as a claim.

### Review status by block

| Block | Claim | Review status (AI only) | Where |
|---|---|---|---|
| Theorem A | Simple dual, corank 3: pure O-sequence | Adversarial AI review: no errors, no gaps; independent code agrees on 7,579,275 data | [Report](continuacion-2026-11-27/informe.md) · [Review](revision/continuacion/teoremaA/INFORME.md) · [Article](paper/simple_dual.pdf) |
| Theorem B | Algorithm D terminates | AI review: proved up to details of wording; independent C certificate agrees | [Report, section 5](continuacion-2026-11-27/informe.md) · [Review](revision/continuacion/teoremaB/INFORME.md) |
| Weighted: one point of weight `a` | Cases `a` = 3, 4, 5 and families | AI review: proved up to details | [Review](revision/continuacion/un-punto/INFORME.md) |
| Weighted: up to three double classes | One double: proved. Two and three: proved up to details | AI review: three doubles carry more risk | [Review](revision/continuacion/dobles/INFORME.md) |
| Weighted: nine and ten classes | Nine classes and ten classes with a line of 5 or more: proved up to details. Ten classes with weights 1 or 2: proved | AI review | [Review](revision/continuacion/nueve-diez/INFORME.md) |
| Weighted: critical scale | Sketch with implicit constants | Not proved | [Sketch](continuacion-ponderada/geometry/ESCALA_CRITICA.md) |
| Advances of 28 November | One heavy point (transversal designs); weights one and two | AI review: proved, with minor gaps listed in the review | [Heavy point](avances-2026-11-28/un-punto-pesado/RESULTADO.md) · [Weights one and two](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md) · [Review](revision/continuacion/avances/INFORME.md) |
| Strategy | Conjectures `A_L` and `V_L` | Conjectures with data. No proof | [Proposal](avances-2026-11-28/estrategia/PROPUESTA.md) · [Map](avances-2026-11-28/estrategia/MAPA.md) |

The [inventory of weighted results](revision/continuacion/INVENTARIO.md) lists each statement with its proof type.

### Later additions (28 November 2026)

These results come after the first review round of Version 2.0. They treat the weighted case: the dual has parallel classes, and each point has a weight.
We claim every result below. No human has checked any of them.
"AI-reviewed" means that a second AI instance redid the proofs and wrote its own code.
The verdicts use the words of the reviewers: "proved", "proved up to details", "not proved".
Where the reviewer corrected the details in the text, the table says so.
"Review pending" means that no final independent review exists yet. Treat those rows as unreviewed claims.
Eight conjectures or working hypotheses of this project fell on 28 and 29 November: T3a, 10.4, P↑, 10.2, 10.9, FC, UC and B. The tables mark them.
A second table below lists the results of 29 November.

| Result | Statement (one line) | AI review status | Link |
|---|---|---|---|
| Three-point lines, Theorem B (heavy tips) | A deletion order of rule R1 that meets hypothesis (H) admits nested block orders. Lines may be long. | AI-reviewed: proved up to details. The reviewer corrected the details in the text. | [Note](avances-2026-11-28/rectas-de-tres/RESULTADO.md) · [Review](revision/continuacion/rectas-de-tres/INFORME.md) |
| Corollary B1 | Lines have at most 3 points and each point lies on at most two 3-point lines. Then a nested real stack with R1 exists for every weight vector and every first center. | AI-reviewed: proved. The hypothesis is tight (Fano witness). | [Note](avances-2026-11-28/rectas-de-tres/RESULTADO.md) · [Review](revision/continuacion/rectas-de-tres/INFORME.md) |
| Corollary B2 | Lines have at most 3 points and the weights obey `b(i+2) + b(i+3) <= b(i) + 1`. Padovan-type weights qualify. Then a nested real stack with R1 exists. | AI-reviewed: proved. The constant is tight (Fano witness). | [Note](avances-2026-11-28/rectas-de-tres/RESULTADO.md) · [Review](revision/continuacion/rectas-de-tres/INFORME.md) |
| Lemma G (generic weights) | Under hypotheses (U1) and (U2), `V_L` is equivalent to `A_L` for each line `L` and each order. | AI-reviewed: proved up to details. The reviewer corrected the hypotheses and two steps in the text. The reviewer conjectures that (U1) alone suffices. No proof. | [Note](avances-2026-11-28/rectas-de-tres/RESULTADO.md) · [Review](revision/continuacion/rectas-de-tres/INFORME.md) |
| R1 fails with 4-point lines | Ten points, three lines of 4 points, mass 145: no first center completes an R1 stack. A stack with free deletion order exists. | AI-reviewed: confirmed by two programs of the author and by the reviewer's own program. | [Note, section 8](avances-2026-11-28/rectas-de-tres/RESULTADO.md) · [Review](revision/continuacion/rectas-de-tres/INFORME.md) |
| Conjecture T3a is false | The conjecture said: if every line has at most 3 points, rule Pa admits a nested real stack. Counterexample: 9 points, nearly equal weights, mass 1,084. Three programs find no stack. Variants A and B of Pa also fail. The 33,000 earlier instances used mostly general weights. | AI-reviewed: confirmed. T3a is false. Two programs of the reviewer reproduce the counterexamples. | [Note, section 5](avances-2026-11-28/rectas-de-tres-2/RESULTADO.md) · [Review](revision/continuacion/rectas-de-tres-2/INFORME.md) |
| Three-point lines, second note: Lemmas S, R and D, Theorem D | Lemma S: reversing all block orders keeps nesting. Lemma R: for nearly equal weights, nesting reduces to condition (C). Lemma D: a comparison holds on the whole rank cone if and only if it is a dominance. Theorem D: for nearly equal weights, Pa admits a nested real stack on every geometry of 5 to 8 points and on AG(2,3). Without a third point on the line `h_1 h_2`, variant A or B works. | AI-reviewed. Lemmas S and R: proved. Lemma D: proved up to details. Theorem D: proved by exhaustive computation; the reviewer reproduced the four families with a program of its own. | [Note, sections 1 to 4](avances-2026-11-28/rectas-de-tres-2/RESULTADO.md) · [Review](revision/continuacion/rectas-de-tres-2/INFORME.md) |
| Conjecture T3 (rule R1, free first center) | If every line has at most 3 points, rule R1 with a free first center admits a nested real stack. T3 survives every counterexample to T3a. | Open. Not proved. No counterexample: 0 failures in 32,000 instances and 410,000 directed evaluations. Partial cases of 29 November: see the second table. | [Note, section 6](avances-2026-11-28/rectas-de-tres/RESULTADO.md) · [Second note, section 8](avances-2026-11-28/rectas-de-tres-2/RESULTADO.md) |
| One heavy point: Lemma P | A pure ideal for weight one whose section fits the wall gives Theorem H: the claim holds for every weight `a` of the heavy point. | AI-reviewed: proved. | [Note](avances-2026-11-28/un-punto-pesado-2/RESULTADO.md) · [Review](revision/continuacion/un-punto-2/INFORME.md) |
| One heavy point: Lemma E | For `a >= W`, a fine stack with final mass at least `a + 1` passes from `a` to `a + 1`. | AI-reviewed: proved. The lemma covers only stacks with final mass at least `a + 1`. The reviewer corrected the text. | [Note](avances-2026-11-28/un-punto-pesado-2/RESULTADO.md) · [Review](revision/continuacion/un-punto-2/INFORME.md) |
| One heavy point: Theorem T and Corollaries T1 to T3 | A small integer program (flexible towers) certifies Theorem H for all `a`. T2: affine planes of order `q >= 3`. T3: projective planes of order `q >= 3` minus a point. | AI-reviewed: proved. | [Note](avances-2026-11-28/un-punto-pesado-2/RESULTADO.md) · [Review](revision/continuacion/un-punto-2/INFORME.md) |
| Wall conjecture (Conjecture P) | For every simple linear space of rank 3 and every point, a fine stack exists whose first floor fits the wall. It implies Theorem H. | Not proved. The reviewer found no counterexample. | [Note](avances-2026-11-28/un-punto-pesado-2/RESULTADO.md) · [Review](revision/continuacion/un-punto-2/INFORME.md) |
| Weights one and two: Theorem U4 | Weights 1 and 2, at least two double points, lines through a unit weigh at most 4, and an order of the units limits the lines of mass 3. Then `h` is a pure O-sequence. | AI-reviewed: proved. | [Note, section 9](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md) · [Review](revision/continuacion/avances-2/INFORME.md) |
| Weights one and two: Propositions 9.1 and 9.2 | 9.1: an all-thick stack exists only if `sigma = 0`. 9.2: under conditions (G1) and (G2), construction G realizes `h`. | AI-reviewed: proved. The second pass confirms 9.2 after the rewrite with (G1), (G2) and Lemma 9.2′. | [Note, sections 9 and 11](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md) · [Review, second pass](revision/continuacion/avances-2/INFORME.md) |
| Weights one and two: Lemma 10.0 and Theorems 10.1, 10.1′ | Take all points of weight `b` except one point `x` of weight `a`. If the lines through `x` are short enough (10.1) or satisfy condition (★) (10.1′), `h` is a pure O-sequence. | AI-reviewed: proved. The second pass confirms 10.0′ and 10.1′. | [Note, sections 10 and 11](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md) · [Review, second pass](revision/continuacion/avances-2/INFORME.md) |
| Weights one and two: Corollary 10.2 | A Steiner system `S(2, k, v)` other than the triangle, with one point of weight `a` and all others of weight `b`. Then `h` is a pure O-sequence. | AI-reviewed: proved. The second pass excludes the triangle. The reviewer did not check the novelty list of the note. | [Note, section 10](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md) · [Review, second pass](revision/continuacion/avances-2/INFORME.md) |
| Weights one and two: Proposition 10.3 | For weights in {1, 2}, `sigma >= 0`. | AI-reviewed: proved. | [Note, section 10](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md) · [Review](revision/continuacion/avances-2/INFORME.md) |
| Conjecture 10.4 (rule M) is false | The conjecture said: if `b' < 0`, a stack with the thick floors of rule M exists. Three spaces of 9 points refute it. Each has `n` = 13, `K` = 4 and `σ` > `K`. Stanley's conjecture still holds in all three. Rule M works in 3,388 of the 3,391 catalogue profiles with `b' < 0`. | AI-reviewed: proved. The statement of 10.4 is false. The reviewer reproduced the counterexamples. | [Note, section 3](avances-2026-11-28/dprima-grueso/RESULTADO.md) · [Review](revision/continuacion/dprima-grueso/INFORME.md) |
| Coarse D′: Lemma B (balance) and Proposition 3.1 | Lemma B: every virtual stack that realizes the h-vector obeys one exact balance between the thin parts and the area of the thick floors. Proposition 3.1: rule M exists only if `σ` ≤ `K` (`H` odd) or `σ` ≤ 2`K` (`H` even, `σ` > 0). | AI-reviewed: proved. | [Note, sections 2 and 3](avances-2026-11-28/dprima-grueso/RESULTADO.md) · [Review](revision/continuacion/dprima-grueso/INFORME.md) |
| Coarse D′: Theorem F6 and Corollary F6.1 | F6: weights 1 and 2, all units on one line `L_0`, every other line of mass at most 6, and condition (C). Then `h` is a pure O-sequence. F6.1: parabolas in AG(2,q), `q` odd, `q` ≥ 7. | F6: AI-reviewed: proved. F6.1: AI-reviewed: proved up to details. The review found the family known for `q` = 7. It is new from `q` = 9. The reviewer corrected the text. Condition (C) looks removable. No proof. | [Note, section 6](avances-2026-11-28/dprima-grueso/RESULTADO.md) · [Review](revision/continuacion/dprima-grueso/INFORME.md) |
| Coarse D′: Lemma N and Lemma P (chains of partitions) | Lemma N: if every class has two lines with `w(L) - a_p` ≥ 4, `b' < 0`, and both weights occur, then Theorem I of the weights-one-and-two note does not apply. Lemma P: a chain of nested partitions gives a virtual stack. | Lemma N: AI-reviewed: proved up to details. The reviewer corrected the text. Lemma P: AI-reviewed: proved. | [Note, sections 5 and 6](avances-2026-11-28/dprima-grueso/RESULTADO.md) · [Review](revision/continuacion/dprima-grueso/INFORME.md) |
| Coarse D′: Theorem 9.1 (criterion) and inequalities D1 to D5 | Theorem 9.1: units are defects of a dilated D′ of the doubles. If a tail inequality holds, the list is a virtual stack that realizes `h`. D1 to D5 are inequalities for lines in weights 1 and 2. The coarse analogues of inequality (2) are false. | AI-reviewed: Theorem 9.1 proved as a criterion. Its condition is computed case by case. No proof that it always holds. D1 to D5: proved. The false analogues: proved (witness reproduced). | [Note, section 9](avances-2026-11-28/dprima-grueso/RESULTADO.md) · [Review](revision/continuacion/dprima-grueso/INFORME.md) |
| Conjecture M↑ | Same thick floors as rule M, with the thin floors at the bottom. If `b' < 0`, rule M↑ admits a virtual stack. | Open. AI review: not proved (conjecture, no counterexample). Author's evidence: 3,391 of 3,391 catalogue profiles and 300 of 300 random geometries. Reviewer's own sample: 3,000 of 3,000 random spaces and 400 of 400 catalogue profiles. | [Note, section 4](avances-2026-11-28/dprima-grueso/RESULTADO.md) · [Review](revision/continuacion/dprima-grueso/INFORME.md) |
| Conjecture G0 | If `H` is even and `σ` = 0, an all-thick virtual stack exists. | Open. AI review: not proved (conjecture, no counterexample). Author's evidence: 1,108 of 1,108 catalogue profiles. | [Note, section 7](avances-2026-11-28/dprima-grueso/RESULTADO.md) · [Review](revision/continuacion/dprima-grueso/INFORME.md) |
| Attack on M↑: Lemma σ0, Theorem P | Lemma σ0: for `U_e` even, `σ` = 0 if and only if all units lie on `L_0` or all units lie on one other line. Theorem P: a system of beam clues gives an all-thick virtual stack. Then `h` is a pure O-sequence. | AI-reviewed: proved. | [Note, sections 2 and 3](avances-2026-11-28/m-arriba/RESULTADO.md) · [Review](revision/continuacion/m-arriba/INFORME.md) |
| Attack on M↑: Theorem H and Corollaries H.1 and H.2 | Theorem H: all units on `L_0`, `u_0` ≥ 1, hypotheses (H1) to (H3). Algorithm H gives a system of clues. H.1: `L_0` with many doubles and many outer points. It is an infinite family with masses of 7 or more. H.2: generic outer units, thin floors below. | AI-reviewed: proved. The reviewer checked each replacement against Lemmas 2 and 3 of the simple-dual report. Control: 1,824 instances with the hypotheses of H, 0 failures. | [Note, sections 4 to 6](avances-2026-11-28/m-arriba/RESULTADO.md) · [Review](revision/continuacion/m-arriba/INFORME.md) |
| Attack on M↑: limits and Conjecture P↑ | Algorithm H is not universal: 49 failures in 4,546 catalogue instances. A system of clues can fail when `a_0` = 0: a counterexample with 16 points and `n` = 21. Conjecture P↑: if all units lie on `L_0` and `a_0` ≥ 1, a system of clues exists. | AI-reviewed. The two limits: confirmed. **Conjecture P↑ is false.** The reviewer found a counterexample in PG(2,7): `a_0` = 1, `u_0` = 7, `x` = 7, `n` = 23. Another all-thick stack exists there, so Stanley's conjecture holds in that case. M↑ holds in two families (Theorem H and Corollary H.2). M↑ stays open in general. | [Note, sections 7 and 8](avances-2026-11-28/m-arriba/RESULTADO.md) · [Review](revision/continuacion/m-arriba/INFORME.md) |
| Nearly equal weights (experiment) | 26,640 instances `(N, weights)` in modes `A` and `A_L`: 0 without a real stack. `A_L` and `V_L` survive. | Evidence only. No AI review of the note. Two other programs of the project cross-checked the search. | [Note](avances-2026-11-28/casi-iguales/RESULTADO.md) |

Notes on the table.

- "Theorem B (heavy tips)" belongs to the three-point note. It differs from Theorem B above (termination of Algorithm D).
- Name clashes of 28 November. "Theorem P" and "Theorem H" of `m-arriba` (beam clues) differ from the heavy-point results with the same letters. There, Lemma P is the independence of the weight, Theorem H is "one heavy point, every weight `a`", and Conjecture P is the wall conjecture. "Lemma P" of `dprima-grueso` (chains of partitions) is a third result. "Theorem 9.1" of `dprima-grueso` differs from Proposition 9.1 of the weights-one-and-two note. "Conjecture P↑" belongs to `m-arriba`. Always cite the folder.
- "Conjecture M↑" and "Conjecture G0" come from `dprima-grueso`. They appear in the table after the refutation of Conjecture 10.4.
- R1 is a deletion rule. After the first center, delete a point of maximum weight. Pa is a rule for the first center. Take the two heaviest points. Use a third point of their line if it exists. Otherwise use one of the two.
- The second review pass rates the corrected Theorem D6 as "proved".
- Article review: an AI reviewer found no mathematical error in [`paper/simple_dual.tex`](paper/simple_dual.tex) and no gap in its sections 2 to 5. The reviewer corrected provenance, citations and review levels. The reviewer did not check the proofs of claims (b) to (e) of section 7. Pending: human review, and the citations of Singer and of Stanton–Kalbfleisch in `paper/paper.tex`. [Report](revision/articulo/INFORME.md)
- Search for antecedents: an AI search found no earlier proof of corank 3, with or without a simple dual. It found no refutation. This is not proof of novelty. The search did not use MathSciNet or zbMATH. Known partial cases exist: rank at most 4, up to 9 elements, dual with at most 5 parallel classes, uniform simplification. [Report](revision/novedad/INFORME.md)
- Worked example of algorithm D′ on PG(2,3): [PDF](paper/ejemplo/worked_example.pdf) and [program](paper/ejemplo/ejemplo.py).
- Theorem H: one point of weight `a`, all other points of weight 1. The h-vector of the dual is a pure O-sequence for every `a >= 1`.
- `CITATION.cff` is at version 2.2.0 and includes these additions.

### Later additions (29 November 2026)

A last round of AI agents attacked the weighted case on seven fronts. No agent proved the general case.
The table lists what each note claims and what an independent AI reviewer found.
The reviewers worked on frozen copies (`RESULTADO_congelado.md` in each review folder) and wrote their own code.
No human has checked any row. The full English statements are in [`WEIGHTED_RESULTS.md`](WEIGHTED_RESULTS.md).

| Result | Statement (one line) | AI review status | Link |
|---|---|---|---|
| **Tropical arrangement theorem (new, 29 November)** | An arrangement of tropical lines in general position defines a linear space `N_A` whose lines have 2 or 3 points. For **every** weight vector `a`, the strict types of the bounded regions give an explicit pure order ideal with the h-vector of the dual of `(N_A, a)`. So Stanley's conjecture holds, with all parallel-class sizes, for every corank-3 matroid whose dual simplifies to some `N_A`. The proof is short: a cellular resolution (Bayer–Sturmfels criterion) and tropical convexity. | AI-reviewed by two independent reviewers: **proved, up to minor details of wording** (corrected in the text). Review 1: its own code on 6,530 arrangements, 0 failures; the Bayer–Sturmfels criterion checked directly on 400. Review 2: every step of the logic; the multigraded Betti numbers match on 42 arrangements. Scope: by search, 51 of the 57 catalogued geometries with 3-point lines on 4 to 8 points arise as `N_A`; the Fano plane does not. Every geometry whose 3-point lines form a forest arises (Review 3, C2: proved up to details). The corollary on universal types has no proof in the file and was not reviewed. No human review. | [Proof](avances-2026-11-29/arreglos/PRUEBA_COORDINADOR.md) · [Note in English (PDF, 11 pages)](paper/tropical/tropical_arrangements.pdf) · [Review 1](revision/continuacion/arreglos-29/INFORME.md) · [Review 2](revision/continuacion/arreglos-29/INFORME_2.md) |
| Tropical arrangements: general theorem and families | Theorem A: for **every** arrangement of tropical lines, with or without general position, the bounded complex supports a cellular resolution and `Γ_A` is a pure order ideal. So every arrangement gives a pure O-sequence. Theorem B′: if the cell count `Φ_A` equals `Φ_N`, then `Γ_A` certifies `(N, a)` for every `a`. Families with all weights: three-direction nets `N(X,Y,G)`, forests of triples, and the matroids of real line arrangements with at most three slopes (lines of any size). Census: arrangements realize all 15 geometries with at most 6 points, 21 of the 23 with 7 points (all but the Fano and non-Fano planes) and at least 57 of the 68 with 8 points. | AI-reviewed (one reviewer, own code): Theorem A, Theorem B′, the forests, the three-direction nets and the uniform case: proved. The three-slope family: proved; the reviewer completed the details. Controls: 1,000 arrangements outside general position, 500 forests, 120 nets, 0 failures. The census is the author's computation. No human review. | [Note](avances-2026-11-29/arreglos/RESULTADO.md) · [Review](revision/continuacion/arreglos-29/INFORME_3.md) |
| Tropical arrangements: census of long lines | Faithful arrangements found for 42 of the 49 geometries with 5 to 8 points that have a line of 4 or more points. An exact criterion by cell counts (enough to test weights in {1,2}). Lemma R: the class of geometries with a faithful arrangement is closed under restriction, so excluded minors describe it; the Fano and non-Fano planes are excluded. Explicit constructions: near-pencils, a line of `k` points plus generic points, two long lines that meet. | AI-reviewed. The exact criterion and the closure under restriction: proved, conditional on Theorem A. Lemma R: proved up to details. Corollary C (a sufficient condition) is false as written; the review gives a counterexample and the corrected condition. Family F(a,b): proved up to details. Family F(c): gap. The reviewer verified 30 saved realizations. The coordinator's first recipe for long lines is false as stated. | [Note](avances-2026-11-29/rectas-largas/RESULTADO.md) · [Review](revision/continuacion/rectas-largas-29/INFORME.md) |
| **Conjecture AR and its evidence** | Conjecture AR: every h-vector of a corank-3 matroid is the Hilbert function of `Γ_A` for some arrangement of tropical lines. The lines of the arrangement need not correspond to the points. With Theorem A it implies Stanley's conjecture in corank 3. Search results: all 522 h-vectors of mass 5 to 9 found by the author; 751 simple geometries with 8 to 10 points; the Fano plane with weights one (7 lines; the reviewer counts 9 incidences of an apex on a ray, not 2 overlaps). Arrangements also realize pure O-sequences that are not h-vectors of matroids, and miss some pure O-sequences, for example (1,3,6,3). Tool: `H_{A∪L} = y^a H_A + [a]_y H2(m_1, …, m_t)` when a transversal line is added; the author computed it in 443 of 443 cases. | Open conjecture. Search evidence by the author, each arrangement checked by two programs. The coordinating AI re-checked the Fano arrangement with its own code. Independent AI review: all 1,323 certificates verified with separate code, 0 failures; the list of h-vectors of mass 5 to 9 was incomplete (the weighted triangle was missing) and is now complete: 543 of 543 vectors have an arrangement; 71 of 71 further targets of mass 10 and 11 were realized; the deletion–restriction formula is proved, conditional on Theorem A. The conjecture itself stays open: all evidence is by search, with small and often repeated weights. **Limit:** a theoretical attack proves that, for the Fano plane with generic weights (2^p), no arrangement exists in four natural classes. The note adds that a realization would need coincidences of masses; the reviewer marks that reading as a gap. The stronger form "one arrangement, with its lines assigned to the points, for an open cone of weights" is false for the Fano and non-Fano planes ([attack](avances-2026-11-29/ar-generico/RESULTADO.md); an AI reviewer rates the main chain of that note proved: [review](revision/continuacion/ar-generico-29/INFORME.md)). **Stress test with distinct weights:** 16 of 20 targets found. With one line per point, the search missed the Fano plane with weights (1,…,7), with seven primes and with powers of 2, and the non-Fano plane with powers of 2. **A later search with more lines than points found the Fano plane with weights (1,…,7) and with seven primes:** 8 lines, one point split into two lines with overlapping rays; both arrangements check against the h-vector ([second search](avances-2026-11-29/fano-generico/RESULTADO.md)). Both use a relation a_i = a_j + a_k among the weights. Searches with three weight vectors without such relations, 2^p included, found no arrangement after 2 to 4 million evaluations each ([last search](avances-2026-11-29/fano-sin-relaciones/RESULTADO.md)) ([stress test](avances-2026-11-29/ar-estres/RESULTADO.md)). | [Note](avances-2026-11-29/realizar/RESULTADO.md) · [Proof, C5 and C6](avances-2026-11-29/arreglos/PRUEBA_COORDINADOR.md) · [Review](revision/continuacion/realizar-29/INFORME.md) |
| One heavy point, ray board | Theorems 1 and 2: Theorem H does not depend on the weight `a`. Theorems 10, 17, 24 and 26 with Corollaries 12, 18 to 20, 22 and 27: closed criteria for Theorem H. Corollary 20: if every line that avoids `p` has at most 3 points, Theorem H holds. Every pair `(N, p)` with at most 10 points meets Corollary 18, 19 or 20. | AI-reviewed by two reviewers: proved. Details of wording only. One reviewer confirmed all 52,489 pairs of 10 points without sampling. Remark D7 of the review: "virtual towers" exist, so the weight-free problem has one more parameter. | [Note](avances-2026-11-29/rayos/RESULTADO.md) · [Review 1](revision/continuacion/rayos-29/INFORME_parte1.md) · [Review 2](revision/continuacion/rayos-29/INFORME_parte2.md) |
| One heavy point, wall | Theorem D: D′ runs inside the wall board with the real towers of the rays. Lemma S and Theorem M glue groups of rays. Theorem E3: every line that avoids `p` has at most 3 points. Corollary Q4: `p` lies on at most 4 lines. Theorems C, HT, L, Q and R. Each gives Theorem H. | AI-reviewed by two reviewers: proved. Lemma 2.1, Lemma S, Theorem M, Theorem HT and Corollary C1: proved up to details. Corollary M1: not reviewed (it depends on Theorem L). The review lists them and gives the corrected argument for unit rays. | [Note](avances-2026-11-29/pared/RESULTADO.md) · [Review 1](revision/continuacion/pared-29/INFORME_parte1.md) · [Review 2](revision/continuacion/pared-29/INFORME_parte2.md) |
| One heavy point: what the criteria miss | The closed criteria of both notes do not cover every pair. One pair of 43 points inside PG(2,8) resists: three lines through `p` and a triangle with one vertex on each. A certificate exists there. Criterion (B″) of the next row covers that pair. | Authors' computation. The review of algorithm T rebuilt this pair and checked (B″) on it (next row). Theorem H stays open in general. | [Ray board, section 14](avances-2026-11-29/rayos/RESULTADO.md) · [Wall, section 10](avances-2026-11-29/pared/RESULTADO.md) |
| One heavy point: criterion (B″) | Theorem 1′ and Lemma 1′: virtual towers. Lemma 28 and Theorem 29: a sharper closed criterion (B″) for the termination of algorithm T. Corollary 30: the two hard pairs inside PG(2,8), with 43 and 48 points, meet (B″). With Theorem M of the wall note, the closed criteria cover all 284 hard pairs known. | AI-reviewed: proved, with two details of wording. The reviewer rebuilt both pairs and ran 1.87 million tests of (B″) without failure. No counting bound of this kind covers every space: Theorem H stays open in general. | [Note](avances-2026-11-29/algoritmo-t/RESULTADO.md) · [Review](revision/continuacion/algoritmo-t-29/INFORME.md) |
| One heavy point, third round | Theorems TX, TX′, TP and TL: flexible towers with compound slots and bridges. Lemma 10.5: explicit form of condition (★). | AI-reviewed: correct as criteria. Each covered case needs an integer program. They are not existence theorems. Lemma 10.5: proved. | [Note, sections 9 to 14](avances-2026-11-28/un-punto-pesado-2/RESULTADO.md) · [Review](revision/continuacion/un-punto-3/INFORME.md) |
| Weights one and two: two layers | Lemma A, Lemma M and Theorem C (brick systems). Propositions V1 and V1.1: D′ on the half profile terminates when all units lie on the terminal line. Theorem W: all units on one line and `u_0` ≥ 7`|D|` + 4. | AI-reviewed: proved. Proposition V1, Theorem V and part (b) of Theorem W: proved up to details. Theorem V is conditional. | [Note](avances-2026-11-29/dos-capas/RESULTADO.md) · [Review](revision/continuacion/dos-capas-29/INFORME.md) |
| Weights one and two: bicolour systems | Theorem P″: a bicolour system with sand gives an all-thick virtual stack. Theorem Q: thin sand floors plus a bicolour system give pattern M↑. An explicit algorithm gives a verified stack on 23,504 profiles. Its termination is open (Conjecture B). | AI-reviewed: Theorems P″ and Q, Lemmas S1 to S3 and Lemma R: proved. Proposition 15.1: proved up to one detail of definition. The reviewer confirmed the algorithm on a sample of 6,200 profiles. | [Note, sections 10 to 15](avances-2026-11-28/m-arriba/RESULTADO.md) · [Review](revision/continuacion/m-arriba-2/INFORME.md) |
| Weights one and two: bicolour D′, third round | **Conjecture B is false as stated** (dual of a hyperoval of PG(2,8), `n` = 65; the stack still exists). Theorem P‴: Theorem P″ holds with the weaker condition (B3*). Theorem U1: with one unit on a terminal line of maximum mass and a closed numeric hypothesis, the bicolour D′ terminates and gives the stack. Conjecture B* replaces B. | AI-reviewed: the counterexample is confirmed; Theorems P‴ and U1 and Lemmas U0, D1 and D2: proved. Hypothesis (U) of U1 fails in AG(2,q) minus a line for `q` = 7, 11, 13. | [Note](avances-2026-11-29/bicolor/RESULTADO.md) · [Review](revision/continuacion/bicolor-29/INFORME.md) |
| Tails of D′ | **Conjectures 10.2 and 10.9 are false.** Theorem A: the correct bound for the tails. Theorem C: Theorems 10.7 and 10.8 of the coarse-D′ note without hypotheses on D′, for `u_0` ≥ 2. Corollary C1: G0 holds if `a_0` ≥ `J` + 1 and `u_0` ≥ 4. | AI-reviewed: proved. The reviewer reproduced every counterexample and built one more (a space of mass 262). | [Note](avances-2026-11-29/colas/RESULTADO.md) · [Review](revision/continuacion/colas-29/INFORME.md) |
| Coarse D′, section 10 | Proposition 10.1, Lemma 10.4, Theorems 10.5 and 10.8. Theorem 10.7 (criterion). | AI-reviewed: proved. Theorem 10.7: proved as a criterion. **Conjecture 10.2: false** (net of 7 parallel classes of AG(2,7), 49 points). Lemma 10.6: false and unused. | [Note, section 10](avances-2026-11-28/dprima-grueso/RESULTADO.md) · [Review](revision/continuacion/dprima-grueso-2/INFORME.md) |
| Three-point lines, free deletion order | Theorem 7: T3 holds for nearly equal weights with superincreasing deviations when some first center has no harmful triple. Lemmas 1 and 1′: universal chains of level 1. The note proposed two working hypotheses, FC (every point serves as first center) and UC (universal chains), with no failure in its tests. | AI-reviewed. Theorem 7, Lemma 3c, Lemmas 1, 1′, 2, 2b, 3 and 5, Proposition 4, Corollaries 1 and 3: proved. Lemma 6 and Corollary 2: proved up to one detail each. **Hypotheses FC and UC are false.** The reviewer found a counterexample in AG(2,3): weights (50, 46, 41, 2, 14, 1, 29, 23, 31), first center 4. The other eight points serve, so T3 survives. | [Note](avances-2026-11-29/t3/RESULTADO.md) · [Review](revision/continuacion/t3-29/INFORME.md) |
| Three-point lines, third round | Proposition E: T3 for nearly equal weights is a finite statement. Theorem D9: it holds on every geometry with at most 9 points (59,149,440 rank orders). Theorem U: T3 for every weight vector on the geometries of 5 to 8 points and on AG(2,3). | AI-reviewed. Proposition E: proved up to details. Theorem U: proved with computation; the reviewer repeated the certification with its own code (1,365,480 rank orders) and checked 11,340 random weight vectors. Theorem D9: proved with computation, up to one detail (3 and 4 points); the reviewer confirmed the list of 163 geometries and a sample of 5,000 orders, and did not repeat the full run. | [Note, sections 10 to 14](avances-2026-11-28/rectas-de-tres-2/RESULTADO.md) · [Review](revision/continuacion/rectas-de-tres-3/INFORME.md) |
| Tropical stacks (new construction) | Theorem 2.1 (tropical inflation) and Theorem 2.3 (insertion) generalize Lemma P: a point can be fattened along any monotone tropical line, not only along an axis. Proposition 4.2: the Fano plane has no universal type. **Conjecture T:** every order of the elements admits a tropical stack. It implies Stanley's conjecture in corank 3. | AI-reviewed: Theorems 2.1 and 2.3, Corollary 2.2 and Proposition 4.2: proved. Propositions 3.2 and 3.3: proved after the reviewer completed the details. Lemma 5.2: gap (no written proof). Conjecture T: open. Evidence: more than 23,000 orders, no failure. | [Note](avances-2026-11-29/general/RESULTADO.md) · [Review](revision/continuacion/general-29/INFORME.md) |
| Nine classes, full verification | Independent code verifies the theorem "at most 9 parallel classes, arbitrary sizes": 50,166,353 certificates for 9 points, 0 failures. | Independent AI verification. Counts match OEIS A001200 and A056642. | [Report](revision/continuacion/nueve-completo/INFORME.md) |
| Experiment: pure initial ideals (negative) | Question: does the artinian reduction `K` of the Stanley–Reisner ring always have a pure initial ideal after a linear change of coordinates? **No.** For `N` = U(3,4) with weights (1,2,2,2), no change of coordinates and no term order gives a pure initial ideal in characteristic other than 2. AG(2,3) over F_3 also fails (exhaustive). | AI-reviewed. The theorem for U(3,4): proved up to details; the reviewer repeated it on 400 coordinate frames over F_5 and F_7. This closes one algebraic route. | [Note](avances-2026-11-29/grobner/RESULTADO.md) · [Review](revision/continuacion/ultimas-29/INFORME.md) |
| Conjecture AR: induction by transversal lines | Axis lemma: an exact criterion for a transversal line through a given point. Theorem I: if the lines of `N` have at most 3 points and the points can be ordered so that each new point completes at most one line, then `N = N_A` in general position; so Stanley's conjecture holds for `N` with all weights. From 1,558 random arrangements with the h-vector of M(K_4), 291 have a transversal with crossing masses (2,2,2); adding it gives the h-vector of the Fano plane. None of them is faithful. The coordinator's own experiment builds towers of transversal lines for 110 of 123 small instances; the Fano plane with weights needs overlapping rays. | AI-reviewed. The axis lemma and its corollary: proved. **Theorem I has a gap:** the invariant of the induction is not preserved. The statement held in 100 of 100 computed instances and stays unproved. The other items are computations of the authors. [Review](revision/continuacion/rectas-largas-29/INFORME.md) | [Note](avances-2026-11-29/ar-induccion/RESULTADO.md) · [Towers, C7](avances-2026-11-29/arreglos/PRUEBA_COORDINADOR.md) |
| One heavy point by tropical inflation | Lemma N, Proposition 4, Lemma 5 and "Theorem R" of that note: a fine nested real stack with final line through `p`, whose notches for the block of `p` form a chain, gives Theorem H. Its "Conjecture R" (every pair admits such a stack) holds on 4,226 of 4,226 pairs with 5 to 9 points. "D′ can be inflated at every point" is false. | AI-reviewed. Lemma N, Lemma 5 and "Theorem R": proved; "Theorem R" is conditional on an earlier theorem of the project. Proposition 4 and Corollary N: proved up to one detail each. | [Note](avances-2026-11-29/inflado/RESULTADO.md) · [Review](revision/continuacion/ultimas-29/INFORME.md) |
| Extension lemma for tropical stacks | The extension lemma by states never failed for a new point on at most 3 earlier lines (64,450 tests). It fails for the parallel step (a repeated element): a counterexample of mass 5. Proved in that note: E(0) for weights at most 2, and Propositions A′, B and C. | AI-reviewed. Theorem A of that note and Propositions A′, B and C: proved. The counterexample to the parallel step: confirmed. | [Note](avances-2026-11-29/extension/RESULTADO.md) · [Review](revision/continuacion/ultimas-29/INFORME.md) |
| Adversarial search | Hill climbing on the weights against Conjectures A and `A_L`. Attack on Conjecture T with independent code. | Evidence only: no failure found. For Conjecture T: all 931,014 words with 4 points and weights at most 3 have a tropical stack; six large words stay undecided. | [Note](avances-2026-11-29/adversario/RESULTADO.md) · [Tropical](avances-2026-11-29/adversario/TROPICAL.md) |

Reading of the round.

- The reviews of 29 November confirmed most proved statements. They found gaps in Theorem I of `ar-induccion`, Family F(c) of `rectas-largas` and Lemma 5.2 of `general`. Corollary C of `rectas-largas` is false as written. Six conjectures or working hypotheses fell that day (P↑, 10.2, 10.9, FC, UC and B).
- The pattern of the project holds: each fixed rule for building the stack fails somewhere, and existence never fails.
- The new candidate for the general case is Conjecture T (tropical stacks). It allows an induction element by element. It has no proof.
- Known cases with arbitrary weights from the literature, for comparison: `N` = M(K_4) with any weights follows from Merino (2001, cographic matroids); `N` transversal of rank 3 follows from Oh (2013, cotransversal matroids); at most 5 points follows from Constantinescu, Kahle and Varbaro. No human checked these attributions against the papers.

### Advance after version 2.2

**Theorem PP (private point on every 3-point line).** Let `N` be a simple rank-3 linear space whose lines have at most 3 points, and suppose every 3-point line has a point that lies on no other 3-point line. Then `N` is the linear space of a tropical line arrangement in general position. The apices are explicit: base points at `(3^i, −3^i)`, and the private point of the pair `{a, b}` at `(3^a − T, −3^b − T)` for distinct `T ∈ (0, 1)`.
The proof uses no computer. With the arrangement Theorem B, Stanley's conjecture holds for every weight vector on `N`.
The family is not contained in the triple forests, nor in the three-direction nets, nor in the case "each point on at most two 3-point lines". The complete system on 4 or more base points is a witness for all three comparisons.
**Theorem CC (comparable schedule).** Heads may be reused as bases when each new head joins two points whose tags `(α, β)` are strictly comparable. The free axis is then 3, and the same coefficient count as in PP gives a general-position arrangement. The family contains a geometry that is not a triple forest and whose first triple has no private point, so neither Theorem F nor Theorem PP applies.
Full class C stays open. Lemmas 6–8 in `avances-2026-11-29/puntos-privados/CLASE_C.md` say a new head can copy an older coordinate only along the coordinate its free axis does not move, and that the copy is constant on an exponent cone. Lemma 8′ is the same bridge for independent orders, placing a free point at `(B^{α(f)}, −B^{β(f)})`. A generic real inside one order does not remove a copy. With three free points and at most nine heads, every one of the 466456672 schedules has some pair `(α, β)` meeting Lemma 8′. Sixteen of them kill all six antidiagonal orders; they are listed in `avances-2026-11-29/puntos-privados/calendarios16.txt`. On every one of them the good pairs are `β = ρ ∘ α` with `ρ = (2,0,1)`: eight schedules have all six such pairs and eight have one of the two 3-cycles. Each of the 624 one-head extensions still has at least three good pairs, so the 720 cones of six distinct exponents were not needed. That composition rule is an observation on these 16 schedules, not a general proof. With four free points and at most seven heads, all 94688582 schedules meet Lemma 8 on the antidiagonal itself. Both statements are complete enumerations. Outside them, and for lines of length at least 4, the weighted case and Conjecture AR stay open.
Lines of 4 or more points are not reached: general position allows at most three lines through a point.
Notes: [PP](avances-2026-11-29/puntos-privados/RESULTADO.md) · [CC](avances-2026-11-29/puntos-privados/CLASE_C.md). No human has checked them.

### Session of 30 November 2026 (Claude Opus 5.5)

The general weighted case is still open from 11 parallel classes on. This session closes 10 classes with every weight and PG(2,3) minus two points with every weight (both computer-assisted), adds tools and one negative result. Handoff: [`avances-2026-11-30/TRASPASO.md`](avances-2026-11-30/TRASPASO.md).

- **Ten parallel classes, every weight (agent, computer-assisted).** Theorem D: every linear space with 10 points admits a nested stack for every weight vector. With Theorem 2, Stanley's conjecture holds for every matroid of corank 3 whose dual has at most 10 parallel classes, of any sizes. Phase 1 finds a type nested by dominance for 13,020,651,438 of the 13,020,654,366 orbits of weight orders (longest line at most 4). Phase 2 covers the other 2,928 orbits, which lie in 10 geometries, with trees of linear cuts `a(X) ≥ a(Y)` and exact Farkas multipliers at each leaf (Lemma C, proved without computer). Longest line at least 5 was already done in the nine-class review. So Conjecture B fails on exactly those 2,928 orbits. The coordinating session re-verified all 2,928 trees with its own exact verifier (525,446 inequalities, 0 errors) and checked phase 1 with its own search on 588 random orders. It did not repeat phase 1 in full. [Note](avances-2026-11-30/diez-clases/RESULTADO.md).
- **PG(2,3) minus two points, every weight (agent, computer-assisted).** Theorem P11: the 11-point restriction of PG(2,3) admits a nested stack for every weight vector, so Stanley holds when the simplification of `M*` lies in PG(2,3) with at most 11 points. Phase 1 finds a dominance type for 484,195 of the 554,400 orbits of weight orders. Phase 2a uses Lemma E (proved without computer: the witness may change inside the cone of an order) for 12,232 more. Phase 2b covers the last 57,973 orbits with Lemma C trees (923,557 leaves, 33,248,052 inequalities). Independent verifiers report 0 errors. The coordinating session re-checked phase 2a with its own exact Fourier–Motzkin code, without reading the certificates' multipliers, and repeated part of phase 2b. Dominance fails on 12.7 %, 74.5 % and 98.6 % of the orbits of PG(2,3) minus two points, minus one point, and PG(2,3). PG(2,3) minus one point (26.6 % of orbits certified, about 3·10⁶ core-seconds left) and PG(2,3) (1.6 %, about 10⁸ core-seconds) stay open; 16,417,652 random weight vectors gave no counterexample. [Note](avances-2026-11-30/pg23/RESULTADO.md).

- **Theorem V1 (valuative degenerations).** For `U_{3,4}` with weights `(1,2,2,2)`, the cocircuit ideal `K` over `Q` has a pure initial ideal for the 2-adic valuation (explicit example, exact computation). With residue characteristic other than 2, no valuative initial ideal is pure (proof without computer). So the obstruction of `avances-2026-11-29/grobner` is about the residue characteristic. Weights 3 need residue characteristic 3 (computation). Gröbner degenerations do not give a uniform proof. [Note](avances-2026-11-30/valuativo/RESULTADO.md).
- **Tools (proved without computer).** H1: `H_N = Σ_T y^{D(T)} [a_p][a_q][a_r]` over non-collinear triples, with `D(T)` the mass of externally passive points. H2: a certificate whose face is a staircase of `N/p` admits every weight of `p`. H3: in a nested stack, a point whose class stays at one end until its deletion admits every weight. H4: Theorem 5 holds with arbitrary weights on the first long line it traverses. [Note](avances-2026-11-30/herramientas/RESULTADO.md).
- **Diagnosis.** A complete proof must depend on the weights (no universal type for Fano), allow overlapping cones (dense designs), and avoid residue-characteristic arithmetic. Virtual stacks meet all three. The handoff recommends attacking Theorem H through the structure of tower jumps on perforated boards.

- **Two heavy points (agent, conditional on chains).** Theorem MA deletes the second heavy point between the two phases; Theorem F merges the two towers with saved units. With Theorem MT they cover every pair of points in every linear space with at most 10 points: Stanley holds there for every pair of weights on two points (new for 10 points). [Note](avances-2026-11-30/dos-pesados-fusion/RESULTADO.md).
- **One heavy point on a longest line (agent, proved without computer).** Theorem HA: if the heavy point `p` lies on a line of maximum length and `ν_2 = Σ_{F∌p}(|F|−3)^+ < k`, Algorithm D terminates on the tower board, so Theorem H holds for every weight of `p`. This covers the extremal family `S_q` in every projective plane. Theorem HB covers part of `ν_2 ≥ k`. [Note](avances-2026-11-30/teorema-h-recta-maxima/RESULTADO.md). A second round proves Theorems HC and HF (partial criteria) and verifies Theorem H exhaustively for every subset of PG(2,q), q ≤ 4, and every point in it (21,897,162 pairs in PG(2,4); computer-assisted, conditional on Theorem MT). [Note 2](avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_2.md). A third round proves Theorems HD and HE: without the longest-line hypothesis, `h ≤ 1` and `q_1 ≤ 1` suffice, and every pair in the catalog up to 10 points is covered. [Note 3](avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_3.md). A fourth round proves Theorem H for every `q × q` grid (Theorem HG) and the charging Conjecture FA in three cases that cover the catalog; dense restrictions of PG(2,q) with q ≥ 8 remain open. [Note 4](avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_4.md). A fifth round proves a closed criterion that needs no simulation (Theorem DG) and Theorem H for the infinite dense family `Π ∖ (ℓ ∪ ℓ' ∪ {y})` in every projective plane of order q ≥ 4 (Theorem HP). [Note 5](avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_5.md). A sixth round proves Theorem H for every subset of a projective plane of order q ≥ 8 that misses fewer than q/2 points, with any heavy point (Theorem DD). [Note 6](avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_6.md). A seventh round extends this to every subset missing at most c·q points when q ≥ 32c + 17 (Theorem DC). [Note 7](avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_7.md).
- **Three heavy points (agent, computer-assisted).** Theorems PC, F2 and R extend the tower constructions to three heavy points. Every triple in every linear space with at most 10 points is certified for all weights (666,893 triples; new for 10 points). Open: the full plane PG(2,7). [Note](avances-2026-11-30/tres-pesados/RESULTADO.md).
- **Local flips refuted.** Moving the weights and repairing the stack type with local flips cannot prove Conjecture A: an exact Fano counterexample has no flip continuation. [Note](avances-2026-11-30/giros/RESULTADO.md).

No human has checked these results.

### What remains open

- The general weighted case: duals with arbitrary parallel classes. It equals the completion of corank 3. Theorem PP is a new infinite family inside that case, not the whole case. Up to 10 parallel classes it is closed by computation (Theorem D of 30 November). Among geometries with 11 or more points, the closed ones are PG(2,3) minus two points (Theorem P11), PG(2,3) itself (Version 2.4), and every geometry with a line that leaves at most 5 points off it (Theorem L5 of Version 2.7, by computation). The method by weight orders would need about 10⁷ core-seconds for 11 classes.
- General one heavy point (Theorem H). The closed criteria cover every space with at most 10 points, many families and every hard pair known. No general proof exists.

Open conjectures in force. None has a general proof. None has a counterexample.

- Conjecture A (every loopless matroid of rank 3 admits a nested real stack).
- Conjectures `A_L` and `V_L`. They had no counterexample in the tests.
- Conjecture AR (every corank-3 h-vector is the Hilbert function of a tropical line arrangement). With Theorem A it implies corank 3. Its evidence uses small weights and includes the Fano plane with weights (1,…,7). For Fano weights without relations a_i = a_j + a_k no arrangement was found.
- Conjecture T, strong and weak (tropical stacks). The strong form asks for every order of the elements. Each form implies corank 3.
- The wall conjecture (one heavy point, Conjecture P of the second heavy-point note). It implies Theorem H.
- Conjecture T3 (lines of at most 3 points, free deletion order, free first center).
- Conjecture M↑ (weights one and two, `b' < 0`). It holds in the families of Theorem H and Corollary H.2 of `m-arriba` (AI-reviewed).
- Conjecture G0 (`H` even, `σ` = 0: an all-thick virtual stack). It holds under the hypotheses of Corollary C1 of the tails note (AI-reviewed).
- Conjecture B* (the bicolour D′ terminates and meets the weaker condition (B3*), when all units lie on a terminal line of maximum mass). It replaces Conjecture B, which is false.

Refuted on 28 and 29 November.

- Conjecture T3a (rule Pa). Counterexample with 9 points. AI-reviewed.
- Conjecture 10.4 (rule M for `b' < 0`). Counterexamples with 9 points. AI-reviewed.
- Conjecture P↑ (systems of beam clues). Counterexample in PG(2,7), `n` = 23. Found by the reviewer.
- Conjecture 10.2 (tails of D′). Counterexamples with 32, 49 and 83 points. AI-reviewed.
- Conjecture 10.9 (loss at most `x` − 1). Counterexample with 24 points. AI-reviewed.
- Hypotheses FC and UC of the T3 note (every point serves as first center; universal chains). Counterexample in AG(2,3). Found by the reviewer.
- Conjecture B of `m-arriba` (the bicolour D′ yields a bicolour system). Counterexample: the dual of a hyperoval of PG(2,8), `n` = 65. The stack still exists there. Found by the prover of the bicolour note. AI-reviewed.

Other open problems.

- Corank 4 and above, beyond Theorem 7 of version 1.0.

Failed approaches are documented in [simple-dual limits](continuacion-2026-11-27/intentos-y-limites.md), [weighted attempts](continuacion-ponderada/INTENTOS.md), [heavy point](avances-2026-11-28/un-punto-pesado/INTENTOS.md), [heavy point, second note](avances-2026-11-28/un-punto-pesado-2/INTENTOS.md), [weights one and two](avances-2026-11-28/pesos-uno-y-dos/INTENTOS.md), [three-point lines](avances-2026-11-28/rectas-de-tres/INTENTOS.md), [three-point lines, second note](avances-2026-11-28/rectas-de-tres-2/INTENTOS.md), [coarse D′](avances-2026-11-28/dprima-grueso/INTENTOS.md), [attack on M↑](avances-2026-11-28/m-arriba/INTENTOS.md), the [strategy proposal](avances-2026-11-28/estrategia/PROPUESTA.md), and the notes of 29 November: [ray board](avances-2026-11-29/rayos/INTENTOS.md), [wall](avances-2026-11-29/pared/INTENTOS.md), [two layers](avances-2026-11-29/dos-capas/INTENTOS.md), [tails of D′](avances-2026-11-29/colas/INTENTOS.md), [T3 with free order](avances-2026-11-29/t3/INTENTOS.md) and [tropical stacks](avances-2026-11-29/general/INTENTOS.md).

### How to verify Theorem A and B

Run these commands from the repository root. Python 3.10 or later is enough for the first two. The third needs `g++` with C++17.

```bash
python3 virtual_dprima.py casos
```

```bash
python3 virtual_dprima.py completo 4 15
```

```bash
cd continuacion-2026-11-27 && python3 reproducir.py todo
```

- `virtual_dprima.py` is an independent implementation of D′. It checks the order ideal, purity and the Hilbert function. Its logs are `logs/virtual_dprima_*.log`.
- `continuacion-2026-11-27/reproducir.py` reruns the programs of the continuation and compares them with the logs. See its [instructions](continuacion-2026-11-27/LEEME.md).
- The AI reviewers wrote their own code. It is in `revision/continuacion/`.

Old claims of version 1.0 for simple duals are contained in Theorem A. They are marked below. Their proofs stay as a record.

## Provenance

The original manuscript, proofs and programs were produced by an AI system (Claude, developed by Anthropic; model Claude Fable 5.2) working in an agentic coding environment on 26–27 November 2026.
Alan Daitch directed the session. Alan is not a mathematician. Alan chose the goal and asked the system to keep working, and did not check the mathematics.
During the session the system launched independent reviewer instances. They re-derived proofs and wrote independent code. They found and removed several errors, including a false conjecture about an earlier greedy rule.
No human has verified any proof. To the best of our knowledge the cases below are new, based on a literature search made during the session. Experts have not confirmed this.

## Continuation: simple duals and parallel classes

This section keeps the text of the first continuation report. Section 5 now proves Theorem B, which resolves Conjecture D.

The continuation gives two proofs for all corank-three matroids with simple dual.
Sections 1–4 construct a pure order ideal using the compressed algorithm D′.
Section 5 proves termination of the original Algorithm D using two independent integer checkers.
Section 6 treats several families with parallel classes. Arbitrary weights remain open.
Independent AI instances checked the arguments and wrote their own programs. Human review remains pending.

- [Proofs in Spanish](continuacion-2026-11-27/informe.md) · [PDF](continuacion-2026-11-27/Stanley-corrango-tres.pdf)
- [Reproduction instructions and controls](continuacion-2026-11-27/LEEME.md)
- [Failed approaches and witnesses](continuacion-2026-11-27/intentos-y-limites.md)

The [weighted continuation](continuacion-ponderada/README.md) covers arbitrary extension of a core whose lines have total weight at most four. It also gives exact reductions for a fixed simplification and for varying one weight.

### Current weighted results

- Any simplification with at most nine points admits all positive integer weights.
  [Classification and independent checker](continuacion-ponderada/local/NUEVE_CON_CUATRO_COLINEALES.md)
- Three double classes and any number of singleton classes are completely covered.
  [Proof and certificates](continuacion-ponderada/raiz/TRES_DOBLES_MASAS_INTERMEDIAS.md)
- Four double classes are covered for second-largest line weight at most five or at least 24.
  Having 397 singleton classes also suffices. [Small weights](continuacion-ponderada/raiz/CUATRO_DOBLES_MASAS_CORTAS.md) · [Large weights](continuacion-ponderada/raiz/CUATRO_DOBLES_Y_RECTAS_PURAS.md)

Arbitrary parallel classes remain open. [Plain-language summary in Spanish](continuacion-ponderada/raiz/RESUMEN_DE_LA_CONTINUACION.md)

## Results of the original manuscript

Setting: `M` is a matroid of corank 3 whose dual `N = M*` is simple. Then `N` is a linear space on `n` points. `K` is the size of a longest line of `N`.

Main theorem of version 1.0 (no computer needed except where stated). The h-vector of `M` is a pure O-sequence in each of these cases.
All six cases are contained in Theorem A of version 2.0.

1. `6n ≥ 7K² − 41K + 79` (sparse regime).
2. Every line of `N`, except possibly one, has at most 6 points.
3. `K ≤ 8`. This case uses computations only when a second line of `N` has 7 points or more.
4. `N` is a Steiner system `S(2, m, v)`, that is, a `2-(v, m, 1)` design. This includes every projective plane and every affine plane, of any order, Desarguesian or not.
5. `N` is a projective plane of order `q ≥ 3` minus `s ≤ q − 1` points of a line, or an affine plane of order `q ≥ 3` plus some points at infinity.
6. `N` is the restriction of a projective plane to `c ≥ 3` concurrent lines.

Computer-assisted theorems:

- The conjecture holds for every matroid of corank 3 with simple dual and at most 29 elements (38,544,255 admissible line-size multisets checked). Contained in Theorem A.
- The conjecture holds for every matroid `M` of corank 3 without coloops such that `M*` has at most 9 parallel classes, of arbitrary sizes. In particular it holds for every matroid of corank 3 with at most 10 elements. Not contained in Theorem A: the dual may have parallel classes.

Further results (see the paper and `RESULTADO.md`): four infinite families with weights (Theorems 3–6) and a theorem in every corank for duals of paving matroids with small hyperplanes (Theorem 7). Theorem A does not contain these.

The original dominance Conjecture B fails on ten points. An exhaustive search checks every choice. [Counterexample and independent controls](continuacion-ponderada/raiz/OBSTRUCCION_DOMINANCIA.md)

The original three-direction Conjecture C also fails for a prescribed deletion order. Changing that order gives an explicit pure ideal. [Proof and controls](continuacion-ponderada/raiz/C_NUEVE.md)

## Remaining problem

The weighted case for arbitrary parallel classes remains open in corank three.
Version 2.0 closes the simple-dual case. See "Version 2.0" above.

## The method in one paragraph

With a simple dual, the h-vector depends only on `n` and on the sizes of the lines of `N`.
A *virtual stack* is a list of compositions with two numeric rules. Every virtual stack gives a pure order ideal with the right Hilbert function (Theorem 8).
A system of *chains* gives a virtual stack (Theorem 9). The chains must fit on a board with `K` rows of length `k = n − K` and one row of each length `k − 1, …, 1`.
*Algorithm D* builds the chains. One explicit inequality on the line sizes guarantees that it terminates well (Theorem 11). The classical bounds of de Bruijn–Erdős and Stanton–Kalbfleisch enter here.

## Where to read

| File | Language | Content |
|---|---|---|
| `paper/paper.pdf`, `paper/paper.tex` | English | Manuscript: statements and proofs of the main chain, statements of the other results |
| `RESULTADO.md` | Spanish | Full report: all 16 results with proofs, verification and reproduction commands |
| `ALGORITMO_D.md` | Spanish | Complete proofs for Algorithm D (sections 1–8 reviewed by an independent AI reviewer; section 9 holds the final criteria) |
| `paper/tropical/tropical_arrangements.pdf`, `.tex` | English | Third article (11 pages): the tropical arrangement theorem with its proof, a worked example computed by `ejemplo_tropical.py`, scope and limits, tropical stacks and Conjecture T |
| `avances-2026-11-29/arreglos/PRUEBA_COORDINADOR.md` | Spanish | The proof of the tropical arrangement theorem, with complements and three control programs |
| `WEIGHTED_RESULTS.md` | English | Exact statements of the partial results for duals with parallel classes (W1 onwards), with proof type, AI review verdict and source; open and refuted conjectures and their evidence |
| `CONTINUATION.md` | English | Guide for whoever continues: open problems, failed attempts and why they fail, undeveloped ideas, code map |
| `ANEXO_CONTINUACION.md` | Spanish | The same guide, original text |
| `NOTAS_INVESTIGACION.md` | Spanish | Raw research notes, including failed approaches |
| `paper/simple_dual.pdf`, `paper/simple_dual.tex` | English | Second article (12 pages): Theorem A, proof of the main chain, status and provenance |
| `paper/ejemplo/worked_example.pdf`, `paper/ejemplo/ejemplo.py` | English | Worked example (4 pages): algorithm D′ step by step on PG(2,3), with a program that rebuilds and checks every number |
| `continuacion-2026-11-27/` | Spanish | Continuation: proofs of Theorems A and B (`informe.md`), PDF, reproduction scripts, controls, AI opinions, failed approaches |
| `continuacion-ponderada/` | Spanish | Weighted case: partial results, certificates, failed approaches (`INTENTOS.md`), unproved sketch `geometry/ESCALA_CRITICA.md` |
| `avances-2026-11-28/` | Spanish | Advances of 28 November, by subfolder. The next rows list the subfolders. |
| `avances-2026-11-28/un-punto-pesado/` | Spanish | Heavy point, first note: transversal designs, `RESULTADO.md`, `INTENTOS.md` |
| `avances-2026-11-28/un-punto-pesado-2/` | Spanish | Heavy point, second note: Lemmas P and E, Theorem T, wall conjecture (`RESULTADO.md`, `INTENTOS.md`) |
| `avances-2026-11-28/pesos-uno-y-dos/` | Spanish | Weights one and two: Theorems I, U, D, D6, U4, 10.1 (`RESULTADO.md`, `INTENTOS.md`) |
| `avances-2026-11-28/rectas-de-tres/` | Spanish | Three-point lines: Theorem B, Corollaries B1 and B2, Lemma G, Conjectures T3 and T3a (`RESULTADO.md`, `INTENTOS.md`, `LEEME.md`) |
| `avances-2026-11-28/rectas-de-tres-2/` | Spanish | Three-point lines, second note: refutation of Conjecture T3a, Lemmas S, R and D, Theorem D; third round: Proposition E, Theorems D9 and U (`RESULTADO.md`, `INTENTOS.md`, `LEEME.md`) |
| `avances-2026-11-28/dprima-grueso/` | Spanish | Coarse D′: Lemma B, refutation of Conjecture 10.4, Theorem F6, Corollary F6.1, Theorem 9.1, inequalities D1 to D5, Conjectures M↑ and G0 (`RESULTADO.md`, `INTENTOS.md`) |
| `avances-2026-11-28/m-arriba/` | Spanish | Attack on Conjecture M↑: Lemma σ0, Theorems P and H, Corollaries H.1 and H.2, Conjecture P↑ (false); second round: bicolour systems, Theorems P″ and Q (`RESULTADO.md`, `INTENTOS.md`) |
| `avances-2026-11-28/casi-iguales/` | Spanish | Experiment with nearly equal weights (`RESULTADO.md`) |
| `avances-2026-11-28/estrategia/` | Spanish | Strategy: Conjectures `A_L` and `V_L` (`PROPUESTA.md`, `MAPA.md`) |
| `avances-2026-11-29/` | Spanish | Round of 29 November, by subfolder: `arreglos` (tropical arrangement theorem), `general` (tropical stacks, Conjecture T), `rayos`, `pared`, `algoritmo-t` and `inflado` (one heavy point), `dos-capas`, `bicolor` and `colas` (weights one and two), `t3` (three-point lines), `adversario`, `grobner`, `realizar` and `rectas-largas` (experiments). Each has `RESULTADO.md`; most have `INTENTOS.md` |
| `revision/articulo/`, `revision/novedad/` | Spanish | AI review of `paper/simple_dual.tex`. AI search for antecedents |
| `revision/continuacion/` | Spanish | AI reviews of the continuation and of the advances, with their code and logs; `INVENTARIO.md` lists the weighted results of the continuation |

The Spanish documents are the originals. The English manuscript `paper/paper.tex` is a translation made by an AI system. `paper/simple_dual.tex` is an AI text.

## How to verify

Requirements: Python 3.9 or later. Some scripts need `numpy` and `scipy` (integer programming). The `cegar*.py` scripts need `z3-solver`. One check needs a C++17 compiler.

Quick checks (each runs in seconds or a few minutes). Run them from the repository root.

```bash
python3 virtual_d.py casos
```

```bash
python3 virtual_d.py completo 4 14
```

```bash
python3 virtual_d_hip.py azar 1 20000
```

```bash
python3 virtual_greedy.py 4 14
```

- `virtual_d.py` runs Algorithm D, builds the stack and checks the whole multicomplex: order ideal, purity and Hilbert function against the h-vector.
- `virtual_d_hip.py` tests the main criterion on random data: whenever the hypotheses hold, Algorithm D must terminate well.
- `virtual_check.py` is the independent verifier of virtual stacks.
- `agente_prueba/` holds the code of the AI instance that designed Algorithm D. `revision/` holds the code of the AI reviewers.
- `logs/` holds the logs of all runs quoted in the documents, and the z3 certificates.

The complete list of commands is in `RESULTADO.md`, section 13.

## Suggested order for a referee

1. Lemma 10 and Theorem 8 (virtual stacks): `RESULTADO.md` section 11, or the paper.
2. Lemma 11, Theorem 9 and Corollary 9 (chains, labels and board).
3. Algorithm D, Proposition D, Fact O and Lemmas 1–7: `ALGORITMO_D.md` sections 2–3.
4. Lemma SK, Proposition S2 and Theorem A*: `ALGORITMO_D.md` section 9. This is the main criterion.
5. Theorems B*, C and E and their corollaries.

## License

Code: MIT License (see `LICENSE`). Documents: CC BY 4.0.

## Resumen en español

El informe inicial corresponde a Claude. La continuación corresponde a Codex.
La versión 2.0 afirma el Teorema A: todo dual simple de corrango 3 tiene h-vector O-sucesión pura.
Las revisiones y los avances del 28 de noviembre corresponden a instancias de Claude.
Solo sistemas de IA produjeron y revisaron los resultados.
Los avances posteriores del 28 de noviembre están en la sección "Later additions". Los pesos arbitrarios siguen abiertos. Falta revisión humana.
Ese día cayeron dos conjeturas propias: T3a y 10.4. [Demostraciones y controles](continuacion-2026-11-27/LEEME.md).
La versión 2.2 (29 de noviembre) suma el teorema de arreglos tropicales: un arreglo de rectas tropicales en posición general da un certificado para todo vector de pesos. Dos revisores de IA lo dan por probado. Ningún humano lo revisó.
Ese día cayeron otras seis conjeturas o hipótesis propias: P↑, 10.2, 10.9, FC, UC y B. El caso general ponderado sigue abierto. La tabla está en "Later additions (29 November 2026)".
