# Appendix: how to continue the research

> **Update of 30 November 2026 (Claude Opus 5.5 session).**
> The general weighted case is still open from 11 classes on, except PG(2,3) minus two points. Read the handoff first: [`avances-2026-11-30/TRASPASO.md`](avances-2026-11-30/TRASPASO.md) (Spanish).
> Theorem D (computer-assisted): Stanley holds when `M*` has at most 10 parallel classes, of any sizes. See [`diez-clases`](avances-2026-11-30/diez-clases/RESULTADO.md).
> Theorem P11 (computer-assisted): PG(2,3) minus two points admits a nested stack for every weight. See [`pg23`](avances-2026-11-30/pg23/RESULTADO.md).
> Theorem V1: `U_{3,4}(1,2,2,2)` has a pure valuative initial ideal for the 2-adic valuation; with residue characteristic other than 2, none is pure.
> Tools H1 to H4 (box formula by external activity, face lemma, extreme-class lemma, Theorem 5 with weights on one line): [`herramientas`](avances-2026-11-30/herramientas/RESULTADO.md).
> Recommendation: continue with virtual stacks and attack Theorem H through the structure of tower jumps.

> **Update after v2.2 (same date, 29 November 2026).**
> Theorem PP is proved: a private point on every 3-point line gives a tropical arrangement in general position.
> Theorem CC is proved: a comparable schedule reuses heads as bases on free axis 3, and covers geometries that are not forests and that have a triple with no private point.
> With arrangement Theorem B, Stanley holds for every weight in both families.
> Full class C stays open: on the monotone antidiagonal, a free axis other than 3 can force `Δx = 0`.
> Notes: [`PP`](avances-2026-11-29/puntos-privados/RESULTADO.md) · [`CC`](avances-2026-11-29/puntos-privados/CLASE_C.md).
>
> | Piece | Status |
> |---|---|
> | Theorem PP, private point on every triple | Proved, no computer. All weights, conditional on Theorem B |
> | Theorem CC, comparable schedule (reused head, axis 3) | Proved, no computer. All weights, conditional on Theorem B. Includes a non-forest with a triple that has no private point |
> | Free axis other than 3 on the monotone antidiagonal | Fails on one cone. In the 13-point system the copy `x = S_1 − T_3` is the zero form exactly when `e(0) < e(1) < e(2)` |
> | Bridge lemma and the other 20 orders of that system | Lemma proved. Those 20 orders meet its hypotheses (finite enumeration) and realize the system |
> | Two free points | Proved. At most one head, and both exponent orders meet Lemma 8 |
> | Theorem E6: 3 free points and at most 6 heads | Proved by a complete enumeration. 36640 schedules, each with an order meeting Lemma 8, including the `τ` test |
> | Theorem E8: 3 free points and at most 8 heads | Proved by a complete enumeration of the full bridge lemma, including `τ`. 15199840 schedules, each with a good order (`censo3`, checked against the Python script through 6 heads) |
> | Four free points and at most 5 heads | Proved by a complete enumeration. 168710 schedules meet Lemma 8 (`control_cuatro.py`) |
> | Order conjecture on the antidiagonal | False. A schedule with 3 free points and 9 heads has a zero form in all 6 orders. Its 8-head prefix meets Lemma 8 in every order. See `CLASE_C.md` §7 quinto |
> | Lemma 8′: independent orders `x = B^α`, `y = −B^β` | Proved, no census. Same specialization as Lemma 8. A real number inside a bad cone does not remove a copy |
> | 3 free points and at most 9 heads, pairs `(α, β)` | Proved by a complete enumeration. 466456672 schedules. The 16 that kill the antidiagonal have 3 or 6 good pairs, and none have zero (`control_censo_xy9.log`) |
> | 4 free points and at most 7 heads | Proved by a complete enumeration on the antidiagonal, hence also for pairs. 94688582 schedules, each with an order meeting Lemma 8. Through 5 heads this matches the Python script |
> | The 16 schedules that kill the antidiagonal | Written in `calendarios16.txt`. On all of them, `β = ρ ∘ α` with `ρ = (2,0,1)`. Eight have all 6 pairs of that rule and eight have one of the two 3-cycles. An observation, not a general proof |
> | One more head on those 16 | Computation. 624 extensions, Python model. None kills all 36 pairs. The minimum stays at 3. The 720 cones were not opened |
> | Pairs `(α, β)` for every class C schedule | Open. Two further heads, and the 10-head tree (about 18 billion schedules), were not done |
> | Full class C (Theorem I) | Open. Inside the censuses above, Lemma 8′ and Theorem B give all weights |
> | Lines of 4 or more points, Conjecture AR, general weighted case | Open. General position has no 4-point block |
>
> Next attack: see whether `β = ρ ∘ α` with `ρ = (2,0,1)`, or with some `ρ` that depends on the schedule, works outside the 16 schedules in `calendarios16.txt` (`CLASE_C.md` §7 séptimo and §9). One more head on those 16 does not kill all 36 pairs. Two further heads were not tried. Do not walk all 18 billion schedules with 10 heads. Lines of length at least 4 still need overlapping rays.
>
> **Update of 29 November 2026.**
> A last round attacked the weighted case on seven fronts. No agent proved the general case.
> Review status of each result: README, "Later additions (29 November 2026)", and `RESULTADO.md`, section 15.6. Full statements: [`WEIGHTED_RESULTS.md`](WEIGHTED_RESULTS.md).
>
> Where to start now.
>
> 0. **Tropical arrangement theorem (new on 29 November).** [Proof](avances-2026-11-29/arreglos/PRUEBA_COORDINADOR.md) · [note in English, 11 pages](paper/tropical/tropical_arrangements.pdf) · [review 1](revision/continuacion/arreglos-29/INFORME.md) · [review 2](revision/continuacion/arreglos-29/INFORME_2.md). An arrangement of tropical lines in general position gives a certificate for every weight vector. Two AI reviewers rate it proved, up to minor details. No human has checked it. It is the shortest proof in the repository: check it first. The [arrangement note](avances-2026-11-29/arreglos/RESULTADO.md) extends it: every arrangement, with or without general position, gives a pure order ideal (Theorem A, AI-reviewed), and a counting criterion (Theorem B′) says when it certifies a given geometry. **The main open target is now Conjecture AR:** every h-vector of a corank-3 matroid is the Hilbert function of some tropical line arrangement. With Theorem A it implies Stanley's conjecture in corank 3. A search realized every h-vector of mass 5 to 9 and 751 simple geometries with 8 to 10 points, and the Fano plane with weights one ([note](avances-2026-11-29/realizar/RESULTADO.md) · [review](revision/continuacion/realizar-29/INFORME.md)). The tested weights are small and often repeated. Caution: [a theoretical attack](avances-2026-11-29/ar-generico/RESULTADO.md) proves that for the Fano plane with generic weights no arrangement exists in four natural classes ([review](revision/continuacion/ar-generico-29/INFORME.md)). Conjecture AR is open. A last search realized the Fano plane with weights (1,…,7) and with seven primes by splitting one point into two lines ([note](avances-2026-11-29/fano-generico/RESULTADO.md)). Both arrangements use a relation a_i = a_j + a_k among the weights. For Fano weights without such relations (for example 2^p) no arrangement was found ([note](avances-2026-11-29/fano-sin-relaciones/RESULTADO.md)): test the conjecture there first. Tool for a proof: the deletion–restriction formula `H_{A∪L} = y^a H_A + [a]_y H2(m_1, …, m_t)` (proof file, C5). An AI reviewer proved it, conditional on Theorem A, and checked 1,000 cases. By that formula it is enough to find, for each `N`, an element `e` and an arrangement for `N∖e` with a transversal line whose crossing masses are the class sizes of `N/e`. Bundles of overlapping rays give large classes. Other open steps: an exact census of the geometries with a faithful arrangement, and an abstract version for tropical pseudo-lines, which would reach Conjecture T (C4).
> 1. **Conjecture T (tropical stacks).** [Note](avances-2026-11-29/general/RESULTADO.md) · [review](revision/continuacion/general-29/INFORME.md). It is the only candidate that allows an induction element by element. Theorems 2.1 (inflation) and 2.3 (insertion) are AI-reviewed. Missing: a class of certificates closed under the tropical step (section 6 of the note).
> 2. **One heavy point (Theorem H).** [Ray board](avances-2026-11-29/rayos/RESULTADO.md) · [wall](avances-2026-11-29/pared/RESULTADO.md). Closed criteria cover every space with at most 10 points. Criterion (B″) of [`algoritmo-t`](avances-2026-11-29/algoritmo-t/RESULTADO.md) covers the pair of 43 points inside PG(2,8) that resisted the two notes. Section 5 of that note shows that no counting bound of this kind covers every space: in PG(2,q) the criterion asks about 1.5 q² and only q² is available. A general proof needs a new idea. The review of the ray board found "virtual towers" (remark D7): one more free parameter.
> 3. **Weights one and two.** Conjecture B is false ([bicolor note](avances-2026-11-29/bicolor/RESULTADO.md) · [review](revision/continuacion/bicolor-29/INFORME.md)). Target its replacement, Conjecture B*: the bicolour D′ terminates and meets condition (B3*). The missing inequalities are in [two layers, section 14](avances-2026-11-29/dos-capas/RESULTADO.md) and [`m-arriba`, section 13](avances-2026-11-28/m-arriba/RESULTADO.md).
> 4. **Three-point lines (T3).** [Note](avances-2026-11-29/t3/RESULTADO.md). Do not use hypotheses FC or UC: the reviewer refuted both in AG(2,3).
>
> Refuted on 28 and 29 November (eight): T3a, 10.4, P↑, 10.2, 10.9, FC, UC and B (of `m-arriba`). Refuted earlier: Conjectures B and C of `RESULTADO.md`, section 8. Each fixed rule for building the stack failed somewhere. Existence never failed.
>
> **A reading of tropical stacks by the coordinating AI. Not reviewed. Treat it as a suggestion.**
>
> - The number of faces of a certificate is β = 1 − #lines + Σ_p (d_p − 1). It equals |μ(N)|, the number of nbc bases, and the number of bounded regions of an affine line arrangement that realizes `N`.
> - Proposed model: an arrangement of tropical lines in the plane, one line per point of `N`, with "collinear in `N`" ⇔ "concurrent". The strict type of a point `q` counts, for each sector `i`, the mass of the lines that have `q` in the interior of sector `i`.
> - Dictionary: the concurrency vertex of a line `L` has strict type of degree `n − w(L)` (a generator of the complementary monomial ideal). An open edge of the tropical line of `p` has degree `n − a_p` (first syzygies; the vertices on that line form a tree with `d_p` vertices). A bounded region has degree `n` (the socle, after subtracting (1,1,1)). These are the three terms of the numerator of `H_N`.
> - If `N` has such an arrangement, the same arrangement serves every weight vector: it is a universal type. The author of the tropical note tested 1,900 genuine arrangements with 25 weight vectors each: no failure. No proof.
> - The Fano plane has no universal type (Proposition 4.2). So the general case needs tropical pseudo-lines, where the copies of one point need not coincide. These are non-regular mixed subdivisions of `nΔ_2` (Ardila–Develin, Horn).
> - Literature to check against this reading: Dochtermann, Joswig and Sanyal (cellular resolutions from tropical arrangements); Ardila and Billey (spread-out triangles); Cook and Nagel (punctured triangular regions and level monomial algebras in three variables); Oh (cotransversal matroids via mixed subdivisions); Merino (cographic matroids via parking functions); Holtz and Ron, Ardila and Postnikov (zonotopal algebras: for a representable `N`, the central power ideal generated by the powers `ℓ_L^(n − w(L))` has the Hilbert function `h(M)`; the open step is a monomial ideal with the same Hilbert function and a pure order ideal).
>
> Only AI systems wrote and reviewed this material. No human has verified it.

> **Update of 28 November 2026.**
> Conjecture D is resolved. Theorem B shows that the original Algorithm D always terminates. The AI review rates it "proved, up to details of wording" ([review](revision/continuacion/teoremaB/INFORME.md)).
> The simple-dual case is complete. Theorem A claims that every matroid of corank 3 with simple dual has a pure O-sequence h-vector ([proof](continuacion-2026-11-27/informe.md) · [review](revision/continuacion/teoremaA/INFORME.md)).
> Open: the weighted case (duals with parallel classes). It equals the completion of corank 3. Conjectures `A_L` and `V_L` have data and no proof ([proposal](avances-2026-11-28/estrategia/PROPUESTA.md)).
> New failed attempts: [simple-dual limits](continuacion-2026-11-27/intentos-y-limites.md) · [weighted attempts](continuacion-ponderada/INTENTOS.md) · [heavy point](avances-2026-11-28/un-punto-pesado/INTENTOS.md) · [weights one and two](avances-2026-11-28/pesos-uno-y-dos/INTENTOS.md) · [strategy](avances-2026-11-28/estrategia/PROPUESTA.md).
> Current open problems (later additions of 28 November):
> Conjecture `A` ([RESULTADO.md](RESULTADO.md), section 8) · `A_L` and `V_L` ([proposal](avances-2026-11-28/estrategia/PROPUESTA.md)) · wall conjecture, one heavy point ([note](avances-2026-11-28/un-punto-pesado-2/RESULTADO.md)) · Conjecture T3, lines of at most 3 points, rule R1 with a free first center ([note](avances-2026-11-28/rectas-de-tres/RESULTADO.md), [second note](avances-2026-11-28/rectas-de-tres-2/RESULTADO.md)) · Conjecture M↑ and Conjecture G0, weights one and two ([note](avances-2026-11-28/dprima-grueso/RESULTADO.md); the attack in [m-arriba](avances-2026-11-28/m-arriba/RESULTADO.md) claims two families, review pending) · Conjecture P↑, units on a line ([m-arriba](avances-2026-11-28/m-arriba/RESULTADO.md)).
> Refuted on 28 November: Conjecture T3a, rule Pa ([counterexample with 9 points](avances-2026-11-28/rectas-de-tres-2/RESULTADO.md), review pending) and Conjecture 10.4, rule M ([counterexamples with 9 points](avances-2026-11-28/dprima-grueso/RESULTADO.md), [AI review](revision/continuacion/dprima-grueso/INFORME.md)). Do not use them as targets.
> Review status of each new result: `RESULTADO.md`, section 15.5, and README, "Later additions".
> New failed attempts, in the `INTENTOS.md` of each new folder: [heavy point, second note](avances-2026-11-28/un-punto-pesado-2/INTENTOS.md) · [three-point lines](avances-2026-11-28/rectas-de-tres/INTENTOS.md) · [three-point lines, second note](avances-2026-11-28/rectas-de-tres-2/INTENTOS.md) · [coarse D′](avances-2026-11-28/dprima-grueso/INTENTOS.md) · [attack on M↑](avances-2026-11-28/m-arriba/INTENTOS.md). The notes on [weights one and two](avances-2026-11-28/pesos-uno-y-dos/INTENTOS.md) also have an `INTENTOS.md`.
> The note on [nearly equal weights](avances-2026-11-28/casi-iguales/RESULTADO.md) has no `INTENTOS.md`. It found no failure of `A_L`.
> Only AI systems wrote and reviewed this material. No human has verified it.
> The text below is the guide of 27 November. Its "open problem" sections on Conjecture D and on the simple dual are out of date.


> Conjecture D now has a proof. All simplifications through nine points admit arbitrary weights.
> The case of three double classes is also complete. Arbitrary parallel classes remain open.
> [Current research summary](continuacion-ponderada/raiz/RESUMEN_DE_LA_CONTINUACION.md) · [Simple-dual proofs](continuacion-2026-11-27/LEEME.md)

> The original dominance Conjecture B fails on a ten-point restriction of the ternary projective plane. [Proof and independent programs](continuacion-ponderada/raiz/OBSTRUCCION_DOMINANCIA.md).

> The prescribed-order Conjecture C also fails. [Counterexample and positive witness](continuacion-ponderada/raiz/C_NUEVE.md).

Closing note (27 November 2026). The review of D §9 finished after this appendix was written. A second reviewer agent found no errors. Where this appendix tags D §9, Theorems A*, B* and E or Corollary 15 as "not reviewed", read "reviewed by an AI agent, not by a human".

Date: 27 November 2026. Folder: STANLEY.
Topic: Stanley's conjecture (the h-vector of a matroid is a pure O-sequence) in corank 3.
This appendix is written for a mathematician arriving from outside.
Every important claim cites its file and section.
Paths are relative to STANLEY.
This is a translation of `ANEXO_CONTINUACION.md`. The Spanish file is the original.

Sources:

- `RESULTADO.md`: formal report. Cited as R §n.
- `ALGORITMO_D.md`: proofs for Algorithm D. Cited as D §n.
- `NOTAS_INVESTIGACION.md`: raw research log. Cited as N §n.
- `revision/`, `agente_prueba/`, `logs/`: code and logs.

## 0. Minimal conventions

- `N = M*` is a matroid of rank 3. `M` has corank 3.
- A point of `N` is a parallel class. Its size is the weight of the point.
- If the dual is simple, `N` is a linear space on `n` points.
- `L_0` is a longest line. `K = |L_0|`. `k = n − K`.
- For `L ≠ L_0`: `m_L = |L| − 1`. Caution: `m_L` is not `|L|`.
- `J = max m_L − 1`. The longest line other than `L_0` has `J + 2` points.
- `β_j` = number of lines `L ≠ L_0` with `m_L ≥ j + 1`. `b = β_0`.
- `R_j = Σ_L (m_L − j)^+ = β_j + … + β_J`.
- Board: `K` rows of length `k` and one row of each length `k − 1, …, 1` (R §11, Corollary 9).
- "Terminates well": defined in D §2. Strict remainders, and every row found in step 4.

Full definitions: R §2 (stacks), R §11 (virtual stacks, chains), D §1 and §2.

## 1. Exact status

### 1.1 Levels of control

Four levels are used. No human has checked anything. No level includes human review.

- **P**: proof written without a computer, by an AI instance.
- **PC**: computer-assisted proof. It depends on the correctness of a program.
- **R**: a reviewer agent (another AI instance) reread it and recomputed it with its own code.
- **SR**: not reviewed. Only its author or the coordinator read it.

The `README.md` says: "No human has verified any proof".

### 1.2 Results

| Result | Where | Control |
|---|---|---|
| Theorems 1 and 1′ (nested stack ⟹ pure O-sequence), Lemmas 1–5 | R §3–§6 | P + R |
| Theorem 2 (rank 3, at most 9 parallel classes, arbitrary weights) | R §7 | PC + R |
| Corollaries 1 and 2 (up to 10 elements) | R §7 | PC + R |
| Theorems 3, 4, 5, 6 (infinite families) | R §9 | P + R |
| Theorem 7 (every corank, dual of a paving matroid with small hyperplanes) | R §10 | P + PC (Lemma 9) + R |
| Lemmas 10–12, Theorems 8 and 9, Corollaries 8 and 9 | R §11 | P + R |
| Theorem 10, Corollary 10 (Algorithm G, `n ≤ 29`) | R §11 | PC + R |
| Proposition D, Fact O, Lemmas 1–7, Theorems A, A′, B, C, Corollaries B1, C1–C3 | D §2–§5 | P + R |
| Lemma SK, Proposition S2, Theorem A*, Theorem B*, Lemma F4, Theorem E, Corollary F | D §9 | P, SR |
| Theorem 11 (= A*), Theorem 12 (= B*), Theorem 14 (= E) | R §12 | P, SR |
| Theorem 13 (= C) | R §12 | P + R |
| Corollary 15, items 1, 2 and 3 | R §12 | depends on D §9: SR |
| Corollary 15, items 4, 5 and 6 | R §12 | depends on D §5: R |
| Complete case `K = 8` | this appendix, §1.3 | PC, SR |

Control details:

- Theorem 2 depends on `revision/domlabel.cpp` (R §7, "Supuestos de confianza").
- The z3 method covered only 192 of the 383 matroids on 9 points (R §7, note on 9 points).
- Corollary 2 also depends on `nested.py` and `nested_check.py` (R §7).
- Theorem 10 checks the full `Γ` only for `n ≤ 25` (R §11, Theorem 10).
- For `26 ≤ n ≤ 29` the script checks only (E1), (E2) and (E3).
- The reviewer of D §1–§5 found no errors (D §6, "Revisión independiente").
- D §9 was written after that review (D §9, first line).
- A second reviewer agent read D §9 and wrote its own engine (`revision/seccion9/`). It found no errors and no gaps.
- It flagged four wording issues. They are fixed.
- Without D §9, the weaker reviewed version remains: Theorem B, `n ≥ 2K² − 9K + 10` (D §5).

Logs of the reviewer of D §9:

- `revision/seccion9/log_exh_*.txt`: data with area in `(100, 140]`. Zero counterexamples to A*. Zero lemma failures.
- `revision/seccion9/log_borde*.txt`: 600,000 data near the boundaries of (S2) and (S1*). Zero counterexamples.
- `revision/seccion9/log_esp*.txt`: real linear spaces. The reviewer's final report counts 405,861 spaces. 754 do not satisfy (S1*).
- On those 754, Algorithm D terminates well.

### 1.3 Run `K = 8` with `30 ≤ n ≤ 33`

The log `logs/virtual_d_k8_30_33.log` is complete and has no failures.

| `n` | Admissible multisets | Failures of Algorithm D |
|---|---|---|
| 30 | 5,126,696 | 0 |
| 31 | 8,105,389 | 0 |
| 32 | 12,380,749 | 0 |
| 33 | 18,692,290 | 0 |
| Total | 44,305,124 | 0 |

- Command: `python3 virtual_d.py kpar 8 30 33 6`.
- Mode `kpar` checks (E1), (E2) and (E3). It does not build `Γ` (code of `virtual_d.py`, mode `k`).
- Count: `K = 8` gives `J ≤ 6`. Theorem E covers `J ≤ 4`.
- Theorem B* covers `n ≥ 34` (D §9). Theorem 10 covers `n ≤ 29`.
- With this run, `K ≤ 8` is covered (PC, SR).
- `RESULTADO.md` (Corolario 15) and `ALGORITMO_D.md` (Corolario F) now say so.

## 2. Open problems, ordered by value

### 2.1 Conjecture D

**Statement.** Algorithm D terminates well on every linear space of rank 3 (R §12; D §7).
**Consequence.** It implies Conjecture H. It gives Stanley for all of corank 3 with simple dual.
**Gap.** The missing pairs are `j < (J − 2)/2` with `R_(j+1) > k` and `β_j < e_j + (J − j)` (D §9).
The gap requires `J ≥ 5` and `k ≤ (J−1)(J−2) + (J − 1/2)²/6` (R §12).
This is the dense regime: a second long line and few points off `L_0`.
**Evidence.**

- All admissible data with `n ≤ 21` (D §6).
- `K = 5` with `n ≤ 36` and `K = 6` with `n ≤ 33` (D §6).
- `K = 8` with `30 ≤ n ≤ 33` (§1.3).
- Planes of order `≤ 30`, 171 designs, 364 real families (D §6).
- 1,500 random admissible data up to 427 points (D §6, `estres.py`).
- 669 linear spaces without (S1*), from the reviewer of D §9 (§1.2).

**Caution.** (S1*) is not necessary (D §9, "Qué queda abierto").
Example: 6 lines of `K ≥ 9` points in general position, with their 15 crossings.

### 2.2 Conjecture H

**Statement.** For every linear space and every longest line `L_0` there are integers `M_c(s)` satisfying (a)–(e) of Theorem 9 (R §11).
**Consequence.** Stanley for all of corank 3 with simple dual.
**Evidence.** Integer programming on every admissible multiset with `n ≤ 21` (`logs/virtual_enum_17_21.log`).
Also on 2,500 random admissible data up to 25 points (R §11, `virtual_dc.py`).
Also on the 4 real distributions where Algorithm G fails (`logs/virtual_fallas.log`).
**Equivalent form.** A Gelfand–Tsetlin pattern with diagonal sums `R_j` and a capacity bound (R §11; N §13.1).

### 2.3 Fact (α)

**Statement.** Every level that exits has remainder smaller than its own offered row (D §7).
In symbols: `Σ_(s≤t) g_j(s) ≤ β_j` if levels `j` and `j+1` exit in round `t`.
**Evidence.** Admissible data with `10 ≤ n ≤ 18`, 4,000 random cases, 364 families (`agente_prueba/rutaalfa.py`).
**Consequence.** A proof of (α) in the gap of §2.1 would close Conjecture D.

### 2.4 Pending finite range

- After §1.3 the remaining range is `K ≥ 9`, `n ≥ 30` and `6n < 7K² − 41K + 79`.
- For `K = 9` this is `30 ≤ n ≤ 46`.
- R §12 and D §9 say the same, with `J ≥ 5`.

### 2.5 Weights: non-simple dual

- Sections R §11 and R §12 hold only with unit weights (R §11, "Límites").
- With parallel classes there are only partial results: Theorems 2 and 3, and scaling (R §9).
- Undeveloped idea: rows of thickness `a_s` with condition `G(s,c) − G(s+1,c) ∈ [0, a_(s+1)]` (N §13.5, N §15).
- With thin rows the idea fails: see §3.11.

### 2.6 Full corank 3

- It combines §2.1 (or §2.2) with §2.5. It is not proved (R §1; `README.md`).
- Open question: is there a linear space with no stack, simple or three-directional? (N §6, P4).

### 2.7 Conjectures A, B and C

Statements in R §8. Each one implies Stanley in corank 3.

- **A.** Every loopless matroid of rank 3 admits a nested stack.
- **B.** Every linear space and every order of its points admit a type nested by dominance.
- **C.** Every deletion order admits a three-directional stack.

Evidence (R §8, `logs/evidencia/`):

- A: 14,000 random spaces with weights, up to 12 points; PG(2,3), PG(2,5), AG(2,5).
- B: proved up to 9 points by method 1 (R §7). 1,500 further random orders.
- C: 4,000 orders up to 14 points. In 480 of them no simple stack exists.

### 2.8 Conjecture S

**Statement.** With unit weights there is a nested stack with classes in decreasing size (R §9).
**Evidence.** 383 matroids on 9 points, 5,249 on 10 points, 77 of 81 large spaces.
The other 4 hit the search limit.

### 2.9 Partial conjectures with weights

- P1: lines of at most 3 points, "first centre free, then the heaviest" (R §9; N §6).
- Evidence: 11,000 cases, STS on 13 and 15 points.
- There is a reported and unconfirmed counterexample: see §3.9.
- Lines of at most 5 points with the rule of Theorem 6: fails on dense designs (R §9).

### 2.10 Theorem 7 with `c ≥ 13` and `n < 2c³`

- This case is outside Corollary 7 (R §10).
- The reviewer checked a scheme for `13 ≤ c ≤ 120`. It is neither written nor reviewed (R §10).

## 3. What was tried and did not work

Format: idea, failure, reproduction, lesson.
Run everything from STANLEY.

### 3.1 Algorithm G (descending greedy rule)

- **Idea.** Scan rows from longest to shortest. Give each row to the level of largest need (R §11).
- **Failure.** First real space: PG(2,11) restricted to 4 concurrent lines, 45 points.
- `K = 12`, `k = 33`, `R = (272, 148, 24, 21, 18, 15, 12, 9, 6, 3)` (R §11).
- Level 3 takes 23 of 24. Level 4 takes 20 of 21.
- Both remainders 1 fall in the same chain. (E1) forces cap 0.
- Others: 5 lines of a plane of order 13, 60 points; an admissible 34-point multiset that is not real.
- The reviewer found 2,587 failures in 1,448,371 spaces, all with 45 points or more (N §16).
- In the 4 real cases Theorem 9 has an integer solution (`logs/virtual_fallas.log`).
- **Reproduce.** `python3 contraejemplo_G.py`. Output: G does not terminate well; integer solution verified.
- Reviewer's version: `PYTHONPATH=. python3 revision/seccion11/contraejemplo.py`.
- **Lesson.** Slack was not the problem: that case has slack 124 and 44 rows.
- The defect is the strict order (E1). Algorithm D avoids it by design (D §7).
- Conjecture G was stated as true and was false (N §14.4, N §16).

### 3.2 Ascending greedy rule

- **Idea.** Rows from shortest to longest, by rounds, levels from top to bottom (N §14.4).
- **Failure.** Planes of order 4 or more (R §11, "Límites").
- I confirmed failures on admissible data: 9 of 278 with `n = 11`, 5 of 552 with `n = 12`.
- Reason reported by the script: "faltan filas" (rows missing).
- **Reproduce.** `python3 virtual_rrup.py 4 12`.
- **Lesson.** The first round is the pure staircase of `L_0` (N §14.4).
- There is no written analysis of the cause.

### 3.3 Unit transitions

There are two versions.

- **Real stacks.** Each stage reduces a single class by 1 (`unittrans.py`).
- Failure: it does not exist for 6 of the 5,249 matroids on 10 points (R §9, "Reglas descartadas").
- Reproduce: `python3 unittrans.py 10 10`. I did not run it: it may be slow.
- **Virtual Problem U.** Array `N[s][c]`, decreasing, with fixed row and column sums (N §13.1).
- It fails for some `f`. Example: `[5,5,3,3,3]` with `f = 5` (N §13.1).
- With `f = 2` it fails on 1 of 55 distributions on 9 points. I confirmed it.
- Reproduce: `python3 virtual_u.py catalogo 9`.
- **Lesson.** One brick per step is too rigid. Model C detaches several (R §11, Lemma 11).

### 3.4 Explicit "steepest" formula (steep with one hole)

- **Idea.** Closed formula `G(s,c) = (u_c + 1 − s)^+ − [s ≤ r_c]` (docstring of `virtual_steep.py`).
- `u_c` is the least triangular root of `Σ_L C(|L| − c, 2)`. `r_c` is the hole.
- **Failure.** It holds on the 28 and 55 distributions on 8 and 9 points.
- It fails on 1 of 105 distributions on 10 points: lines `[4,4,4,4]`.
- Reason: row 1 is not a partition, `N = [6, 1, 2, 0]`. I confirmed it.
- **Reproduce.** `python3 virtual_steep.py`.
- **Lesson (interpretation of this appendix).** The formula fixes each level separately.
- The partition in each row requires compatibility between levels.

### 3.5 Abstract level-by-level invariant

- **Idea.** An invariant `I` (convex excess, convex budget, box per level) that can always be completed (docstring of `virtual_inv.py`).
- **Failure.** Of 865 states with `I`, 142 cannot be completed. I confirmed it.
- Smallest example: `W = 6`, `m = 4`, `g = (3,)`, `rr = (6,)`.
- **Reproduce.** `python3 virtual_inv.py 8 2`.
- **Lesson (interpretation of this appendix).** The box per level is not enough as an invariant.

### 3.6 Integrality of the polytopes

- **Idea.** Prove real feasibility and round. Problems U and SA are linear (N §13.4).
- The average of the real stacks is a fractional solution of U, SA and C (N §13.4).
- **Failure.** The polytopes are not integral in general (N §13.4; R §11).
- U with arbitrary margins: 36 both, 17 real only, 7 neither, in 60 trials. I confirmed it.
- SA with arbitrary margins: 18 both, 4 real only, 38 neither. I confirmed it.
- With line budgets, SA has almost no gap (N §13.4).
- **Reproduce.** `python3 virtual_lp.py 60 1` and `python3 virtual_gap.py 60 1`. They need SciPy.
- **Lesson.** The fractional solution alone does not give an integer one (R §11).

### 3.7 Dominance rules

- **Idea.** A stack type nested by dominance works for every compatible weight (R §5).
- **Failure 1.** "Always delete the heaviest": fails from 5 points on (R §9).
- **Failure 2.** "First centre free, then the heaviest": fails from 7 points on.
- I confirmed: with `m = 5`, 61 of 1,200 pairs without a stack (V1) and 0 (V2).
- With `m = 7`, 1,078 (V1) and 63 (V2) of 6,900.
- **Failure 3.** Final line through the two lightest points: fails on 8 points (R §9).
- The case: two 4-point lines through the heaviest point.
- **Reproduce.** `python3 domheavy.py 5 300 1`. `python3 domheavy.py 7 300 1` takes about 3 minutes.
- For failure 3: `python3 domline4.py 8 <samples> <seed>`. I did not run it.
- **Lesson.** No deletion order fixed by weight suffices on the samples.
- R §8 suggests another route: with three directions, any deletion order would work.

### 3.8 Discarded centre rules

All of them use real stacks, not virtual ones. Sources: R §8, R §9, N §5.

- More than 20 static rules with weights (`rules.py`, `greedy.py`, `ruletest.py`).
- "Delete the point of maximal area": works with equal weights, fails with distinct weights (R §8).
- Lexicographically minimal profile with sorted classes: holds up to 10 points, fails on PG(2,5) and on 25 points (`lexbig.py`, `lexlemma.py`).
- Greedy with one step of look-ahead: fails on 58 of 152 large spaces (`alivegreedy.py`).
- "Always the heaviest" with 3-point lines: fails on Fano, 8 of 1,500 weights (R §9).
- Rule of Theorem 6 with 5-point lines: fails on PG(2,4), AG(2,5), S(2,5,41), S(2,5,61).
- The same rule with 6-point lines: fails on 129 of 300 (R §9).
- Its command would be `python3 seqsearch.py minN3 6 300 <seed>`. It is not recorded in the documents.
- Canonical class orders with weights and 3-point lines: fail between 2 % and 35 % (`canon3*.py`, `ends3.py`).
- Forward extension: a previous order does not always extend (N §5).
- **Lesson.** The intermediate case needs arithmetic coincidences between consecutive centres (R §9, "El obstáculo central").
- **Lesson.** This motivated virtual stacks: no geometry, only sizes (R §11).

### 3.9 Two disjoint Fano planes

- **Report.** A weights agent gave a 14-point counterexample (N §14.5).
- It is two Fano planes with scaled weights. It refutes "first centre free, then the heaviest".
- **Status.** Not confirmed. Its working folder is not in STANLEY.
- The exact weights are not in any file.
- I tried 85,904 weights `w` and `c·w` on two disjoint Fano planes with `heavyfirst.feasible_seq`. I found no failure.
- R §9 still cites the evidence of 11,000 cases without mentioning the counterexample.
- **Lesson.** Always ask for the exact data of a counterexample. Store them in a file.

### 3.10 Disjoint packing of cones

- **Idea.** Extend Theorem 7 with disjoint cones (N §8, N §11).
- **Failure.** Disjoint triangles: density at most 2/3 in dense spaces (N §5).
- PG(2,8) needs to occupy 80 % (N §8).
- Lines of 9 points: the density 28/37 is not enough (N §8).
- **Lesson.** Dense designs need overlapping cones, as in the Singer stack.

### 3.11 Weighted virtual stack with thin rows

- **Idea.** Rows of thickness 1 with arbitrary weights (N §15).
- **Failure.** It needs `B_c = #{lines of weight > c} − Σ_{a_p > c} (d_p − 1) − [f > c] ≥ 0`.
- That fails with 4 heavy points in general position (N §15).
- **Reproduce.** No script identified.
- **Lesson.** Weights need thick rows.

### 3.12 Model C without the diagonal condition

- **Failure.** With `K ≤ 7`, `k ≤ 8` and up to 4 large lines: 7 failures in 1,189 cases (N §13.2).
- All 7 violate the diagonal condition and have small `k`. They do not come from real spaces.
- The minimal `k` equals the area bound except for `[7,7,7]` with `K = 8` (N §13.2).
- **Reproduce.** `virtual_fail.py` and `virtual_kmin.py` (read the docstring). They need SciPy.
- **Lesson.** Area alone is not enough. The diagonal condition of Lemma 12 matters.

### 3.13 Coarse bounds inside the proofs

- Theorem A charges `z_t ≤ J − j − 1` to each pair (D §4).
- That bound is coarse (D §7). Theorem A* improves it with `S_j(t)` and `N_t` (D §9).
- Lemma 9 with (L8) alone left cases without a residue for `r ≤ 7` (R §10).
- The reviewer's dual bounds (D1) and (D2) removed them (`copaving_counts.py`, `copaving_dual.py`).

## 4. Undeveloped ideas

### 4.1 From the notes

- Induction on lines with unit increments of labels (N §13.5).
- Exchange argument between rows; Gelfand–Tsetlin structure (N §13.5).
- Robust rule: serve a level when the row length equals its need (N §16).
- Match pending levels with rows by Hall's condition (N §16).
- (F4) in the gap: `R_(j+1) − k ≤ Σ_(i>j) (β_i − i − 1)^+ − Σ_(i≤j) min(i+1, β_i)` (D §7).
- Theorem 7 with hyperplanes of up to `c + 2` points: Sidon apices (N §11, steps 1 and 2).
- Case with clusters: `N` not paving (N §11, step 3).
- Extend Theorem 2 to 10 classes: 90 to 100 core-hours (R §8).
- Lines of at most 3 points, one transition: compatible orders always exist (N §4). Not written up.

### 4.2 From the coordinator (undeveloped, not reviewed)

These ideas are in no other file.

**(i) Single gap.** One gap remains for Conjecture D.
It consists of the pairs `j < (J − 2)/2` with `R_(j+1) > k` and `β_j < e_j + (J − j)`.
Condition (S1*) is not necessary.

**(ii) Hall condition for the exits.** Assume `f_(q+1)` is free and the remainders decrease.
It suffices that, for each `i ≥ 1`: `|f_(q+1)| − ρ_(q+i+1) ≥ i + X_i`.
`X_i` = reserved rows with length in `[ρ_(q+i+1), |f_(q+1)|)`.
We have `|f_(q+1)| − ρ_(q+i+1) ≥ 1 + Σ_(e=q+1..q+i) Δ_e(t)`.
So it suffices that `Σ_(e=q+1..q+i) (Δ_e(t) − 1) + 1 ≥ X_i`.
This only needs `Δ ≥ 1` per pair and a total surplus. It is weaker than (S1*).

**(iii) Shared accounting.** The consumption front skips each reserved row at a single position.
The position lies between `f_i` and `f_(i+1)` of one round, or between two rounds.
Hence `Σ_j |S_j(t)| ≤ z_t`. The current proof charges the whole `z_t` to each pair.

**(iv) Variant D′.** In staircase rounds, give labels with difference exactly 1.
Label of level `i` = `min(|f_i|, label of level i+1 plus 1)`.
Then `Δ_j(t) = β_j − c_j(t)` exactly, with no reserved rows.
Cost: extra waste of order `J` per skipped reserved row.
The total is of order `J²`. It is neither proved nor simulated.

**(v) Candidate line bound.** `b ≥ (K − 1)(J + 1) + 1`.
Let `L_1 ≠ L_0` have `J + 2` points. It has at least `J + 1` points off `L_0`.
Let `x` be a point of `L_0` off `L_1`.
The points of `L_1` off `L_0` lie on distinct lines through `x`.
There are at least `K − 1` such points `x`. Add 1 for `L_1`.
It must be checked. It could pay for the waste of D′.
Arithmetic check made for this appendix: it holds for PG(2,q) and for the 45-point space.

**(vi) Case `J = 5`.** With Lemma F4 only one case of the pair `j = 1` remains.
It is `β_1 = β_2 = 4` with `R_2 = k + 1`.
By hand, Algorithm D terminates well there.
Round 1: levels 1 and 2 are regular. The others exit with exact remainders.
Round 2: levels 1 and 2 exit with remainders 5 and 1.
This suggests extending Theorem E to `J = 5` and looking for an induction.

**(vii) Observation of the algorithm's author.** Random data with (F1) and (F3).
Algorithm D failed only when (F2) and (F4) were both false (D §7).
There were 192 failures in 16,332 cases (D §7, `agente_prueba/fallasD.py`).
Stronger conjecture: it terminates well under (F1), (F3) and one of the two.

**(viii) Run `K = 8`.** It has finished with no failures (§1.3). It gives the case `K ≤ 8`.
`K = 9` needs `30 ≤ n ≤ 46`. That is too many cases for brute force in Python.
Better: filter with Theorem A* and enumerate only `J ≥ 5`.

**(ix) Another base line.** Explore a parameter `f < K`.
See the parameter `f` of virtual stacks (N §12, N §13.1; R §11).

## 5. Map of the code

### 5.1 Dependencies

| Group | Needs |
|---|---|
| `virtual_d.py` (modes `k` and `kpar`), `virtual_d_hip.py`, `virtual_labels.py`, `virtual_inv.py`, `agente_prueba/*.py` | Python 3.9 or later |
| `virtual_c.py`, `virtual_u.py`, `virtual_sa.py`, `virtual_lp.py`, `virtual_gap*.py`, `virtual_first.py`, `virtual_area.py`, `virtual_dc.py`, `virtual_fallas.py`, `contraejemplo_G.py`, `revision/seccion11/rev.py`, `revision/seccion11/tests.py` | NumPy and SciPy (HiGHS) |
| Scripts that build rows: `virtual_d.py` (modes `completo` and `casos`), `virtual_greedy.py`, `virtual_enum.py`, `virtual_rrup.py`, `virtual_steep.py`, `virtual_check.py` (test mode) | NumPy and SciPy: they import `virtual_c.py`, `virtual_u.py` or `virtual_sa.py` |
| `cegar.py`, `cegar_all.py`, `verify_cert.py` | `z3` executable on the PATH (called as `z3 -in`) |
| `revision/domlabel.cpp` | C++17 compiler |

### 5.2 Independent verifiers

- `virtual_check.py`: checks a virtual stack. Order ideal, purity, Hilbert function (R §13).
- `virtual_labels.check_labels`: checks (E1), (E2), (E3) with code separate from the algorithm (R §11).
- `nested_check.py`: checks real stacks against the h-vector (R §13).
- `verify_cert.py`: rereads the z3 certificates with its own code (R §7).
- `revision/prueba_sin_z3.py`: reviewer's proof up to 8 points, without z3 (R §7).
- `revision/algoritmo_D/`: reviewer's reimplementation of D (D §6).
- `revision/seccion9/motor.py`: instrumented engine of the reviewer of D §9. Checks Facts 1 and 2, Steps 1 and 2.

### 5.3 Algorithms

- `virtual_d.py`: the coordinator's Algorithm D. Modes `completo`, `k`, `kpar`, `casos` (docstring).
- `agente_prueba/algoD.py`: the author's Algorithm D. It agrees with `virtual_d.py` up to `n = 20` (R §12).
- `agente_prueba/teoremaA.py`: runs D with an `assert` for each lemma (D §6).
- `virtual_greedy.py`: Algorithm G with full verification (R §11).
- `virtual_c.py`, `virtual_enum.py`: Model C by integer programming (R §11).

### 5.4 Test data

**Admissible multisets** (Lemma 12, R §11):

- `virtual_d.gen(n, K)`: generates the admissible lists without storing them. It includes the empty list.
- `virtual_enum.candidates(n, K)`: the same generator for Model C.
- The list holds sizes `|L|` of the large lines, without `L_0`. It does not hold `m_L`.
- Call `algo_d(K, k, big)` with that list. It returns chains or `None`.

**Data without admissibility** (only (F1) and (F3)):

- `virtual_d_hip.py azar <seed> <cases>`, `agente_prueba/adversario.py`, `agente_prueba/fallasD.py`.

**Real linear spaces:**

- `pgplanes.py`: `pg2(q)`, `ag2(q)`, `restrict(m, lines, keep)`.
- `forced.random_linear_space(m, rng, tries, maxsize)`: random space.
- `teo_pesos.py`: `difference_family`, `translates` (cyclic spaces).
- `catalog3.py`: `load_catalog(m)`, `all_lines`. Catalogue up to 10 points.
- `revision/seccion9/prueba_espacios.py`: families from PG(2,q), lines in general position, abstract spaces.
- `agente_prueba/familias.py`: 364 parameter sets of real spaces.

### 5.5 Quick commands

Run from STANLEY:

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
python3 contraejemplo_G.py
```

The complete list is in R §13.

## 6. Pitfalls and lessons

### 6.1 Errors made and how they were detected

- **False Conjecture G.** It was stated as the "strongest result" (N §14).
- The reviewer of R §11 refuted it with real spaces of 45 and 60 points (N §16).
- The 38 million admissible data did not refute it: all have `n ≤ 29`.
- Lesson: small exhaustive enumeration proves nothing in the dense regime.
- **Reviewers' objections.** R §7: 13 objections. R §9: 12. R §10: 10. R §11: 9. All corrected.

### 6.2 Name clashes

- "Teorema D", "Teorema E" and "Teorema R" of N §14.5 come from agents. They are not reviewed.
- None of them is in STANLEY. Their working folders were not kept here.
- The "Teorema E" of N §14.5 is about 3-point lines with weights.
- Theorem E of D §9 is a different result: `J ≤ 4`. It is Theorem 14 of R §12.
- "Teorema D" of N §14.5 is neither Conjecture D nor Algorithm D.
- R §12 renumbers D §9: A* = Theorem 11, B* = 12, C = 13, E = 14.
- `t_j` is a lifetime in D §3 and a label in R §11. `e_j` is a level in Lemma 4 and a bound from Lemma 7 on (D §3).
- Corollary F of D §9 claims `K ≤ 7`. The paragraph after it and Corollary 15 of R §12 reach `K ≤ 8` with the run of §1.3.

### 6.3 Confusing conventions

- `m_L = |L| − 1`. `J = max m_L − 1`. So the longest line off `L_0` has `J + 2` points.
- `k = n − K` is the number of points off `L_0`. It is not `K`.
- The code takes sizes `|L|`, not `m_L`.
- `B_c` (R §11, virtual stack) and `𝔹_c` (Theorem 9) differ. `𝔹_c = B_c + B_(c+1) + …`.
- Level 1 uses two rows per label. The extra row is "level 0".
- **Admissible does not imply real.** The 34-point admissible multiset where G fails is not a linear space (R §11).
- (F2) and the Stanton–Kalbfleisch bound hold for real spaces, not for admissible data.
- A result on admissible data is stronger. An admissible counterexample refutes nothing real.

### 6.4 Execution pitfalls

- `revision/seccion11/contraejemplo.py` and `tests.py` contain a broken local path.
- Run them with `PYTHONPATH=.` from STANLEY.
- Several long runs used the Mac job queue (N §7). Outside that machine, ignore the queue.
- `RESULTADO.md.bak_antes_seccion11` and `seccion11.md` are old versions. Do not cite them.

## 7. Concrete next steps (from least to most effort)

1. Get a human review of D §9 and of R §11. This is the most valuable step.
4. Check bound (v) of §4.2. Test it on the generators of `revision/seccion9/prueba_espacios.py`.
5. Instrument `revision/seccion9/motor.py` to measure (ii) and (iii) of §4.2.
6. Simulate variant D′ on a copy of `virtual_d.py`. Measure its waste.
7. Write the proof of the case `J = 5` of §4.2 (vi). Extend Theorem E.
8. Run `K = 9`, `30 ≤ n ≤ 46`, filtering with Theorem A* and `J ≥ 5`. Move the core to C++.
9. Prove (α) in the gap (§2.3). That closes Conjecture D.
10. Develop the virtual stack with thick rows for weights (§2.5).
11. Attack Conjectures A, B, C and S for the general case.
12. Ask for human review of everything. Start with the order suggested in `README.md`.
