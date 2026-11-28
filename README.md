# Stanley's conjecture on matroid h-vectors in corank 3

**Machine-generated results. Not peer reviewed. No human has verified the proofs.**

This repository contains claimed new cases of Stanley's conjecture (1977): *the h-vector of a matroid complex is a pure O-sequence*.
It contains the statements, the complete proofs, the programs and the logs.
Everything here is offered to the mathematical community for evaluation and verification. Error reports are welcome: please open an issue.

Original manuscript by Claude (Anthropic). Continuation by Codex (OpenAI). Alan Daitch requested both investigations. Contact: Alan Daitch (GitHub: `alandaitch`). Repository: https://github.com/alandaitch/stanley-corank3

The continuation of 27 November 2026 (`continuacion-2026-11-27/`, `continuacion-ponderada/`) is by Codex. The reviews (`revision/continuacion/`, `revision/articulo/`, `revision/novedad/`), the advances of 28 November (`avances-2026-11-28/`) and the second article are by Claude instances (models Fable, Opus and Sonnet).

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

| Result | Statement (one line) | AI review status | Link |
|---|---|---|---|
| Three-point lines, Theorem B (heavy tips) | A deletion order of rule R1 that meets hypothesis (H) admits nested block orders. Lines may be long. | AI-reviewed: proved up to details. The reviewer corrected the details in the text. | [Note](avances-2026-11-28/rectas-de-tres/RESULTADO.md) · [Review](revision/continuacion/rectas-de-tres/INFORME.md) |
| Corollary B1 | Lines have at most 3 points and each point lies on at most two 3-point lines. Then a nested real stack with R1 exists for every weight vector and every first center. | AI-reviewed: proved. The hypothesis is tight (Fano witness). | [Note](avances-2026-11-28/rectas-de-tres/RESULTADO.md) · [Review](revision/continuacion/rectas-de-tres/INFORME.md) |
| Corollary B2 | Lines have at most 3 points and the weights obey `b(i+2) + b(i+3) <= b(i) + 1`. Padovan-type weights qualify. Then a nested real stack with R1 exists. | AI-reviewed: proved. The constant is tight (Fano witness). | [Note](avances-2026-11-28/rectas-de-tres/RESULTADO.md) · [Review](revision/continuacion/rectas-de-tres/INFORME.md) |
| Lemma G (generic weights) | Under hypotheses (U1) and (U2), `V_L` is equivalent to `A_L` for each line `L` and each order. | AI-reviewed: proved up to details. The reviewer corrected the hypotheses and two steps in the text. The reviewer conjectures that (U1) alone suffices. No proof. | [Note](avances-2026-11-28/rectas-de-tres/RESULTADO.md) · [Review](revision/continuacion/rectas-de-tres/INFORME.md) |
| R1 fails with 4-point lines | Ten points, three lines of 4 points, mass 145: no first center completes an R1 stack. A stack with free deletion order exists. | AI-reviewed: confirmed by two programs of the author and by the reviewer's own program. | [Note, section 8](avances-2026-11-28/rectas-de-tres/RESULTADO.md) · [Review](revision/continuacion/rectas-de-tres/INFORME.md) |
| Conjecture T3a | If every line has at most 3 points, rule Pa admits a nested real stack. | Not proved. The author found 0 failures in 33,000 instances up to 27 points. The review did not cover this evidence. | [Note, section 6](avances-2026-11-28/rectas-de-tres/RESULTADO.md) |
| One heavy point: Lemma P | A pure ideal for weight one whose section fits the wall gives Theorem H: the claim holds for every weight `a` of the heavy point. | AI-reviewed: proved. | [Note](avances-2026-11-28/un-punto-pesado-2/RESULTADO.md) · [Review](revision/continuacion/un-punto-2/INFORME.md) |
| One heavy point: Lemma E | For `a >= W`, a fine stack with final mass at least `a + 1` passes from `a` to `a + 1`. | AI-reviewed: proved. The lemma covers only stacks with final mass at least `a + 1`. The reviewer corrected the text. | [Note](avances-2026-11-28/un-punto-pesado-2/RESULTADO.md) · [Review](revision/continuacion/un-punto-2/INFORME.md) |
| One heavy point: Theorem T and Corollaries T1 to T3 | A small integer program (flexible towers) certifies Theorem H for all `a`. T2: affine planes of order `q >= 3`. T3: projective planes of order `q >= 3` minus a point. | AI-reviewed: proved. | [Note](avances-2026-11-28/un-punto-pesado-2/RESULTADO.md) · [Review](revision/continuacion/un-punto-2/INFORME.md) |
| Wall conjecture (Conjecture P) | For every simple linear space of rank 3 and every point, a fine stack exists whose first floor fits the wall. It implies Theorem H. | Not proved. The reviewer found no counterexample. | [Note](avances-2026-11-28/un-punto-pesado-2/RESULTADO.md) · [Review](revision/continuacion/un-punto-2/INFORME.md) |
| Weights one and two: Theorem U4 | Weights 1 and 2, at least two double points, lines through a unit weigh at most 4, and an order of the units limits the lines of mass 3. Then `h` is a pure O-sequence. | AI-reviewed: proved. | [Note, section 9](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md) · [Review](revision/continuacion/avances-2/INFORME.md) |
| Weights one and two: Propositions 9.1 and 9.2 | 9.1: an all-thick stack exists only if `sigma = 0`. 9.2: under conditions (G1) and (G2), construction G realizes `h`. | AI-reviewed: proved. The second pass confirms 9.2 after the rewrite with (G1), (G2) and Lemma 9.2′. | [Note, sections 9 and 11](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md) · [Review, second pass](revision/continuacion/avances-2/INFORME.md) |
| Weights one and two: Lemma 10.0 and Theorems 10.1, 10.1′ | Take all points of weight `b` except one point `x` of weight `a`. If the lines through `x` are short enough (10.1) or satisfy condition (★) (10.1′), `h` is a pure O-sequence. | AI-reviewed: proved. The second pass confirms 10.0′ and 10.1′. | [Note, sections 10 and 11](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md) · [Review, second pass](revision/continuacion/avances-2/INFORME.md) |
| Weights one and two: Corollary 10.2 | A Steiner system `S(2, k, v)` other than the triangle, with one point of weight `a` and all others of weight `b`. Then `h` is a pure O-sequence. | AI-reviewed: proved. The second pass excludes the triangle. The reviewer did not check the novelty list of the note. | [Note, section 10](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md) · [Review, second pass](revision/continuacion/avances-2/INFORME.md) |
| Weights one and two: Proposition 10.3 | For weights in {1, 2}, `sigma >= 0`. | AI-reviewed: proved. | [Note, section 10](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md) · [Review](revision/continuacion/avances-2/INFORME.md) |
| Conjecture 10.4 (rule M) | If `b' < 0`, a stack with the thick floors of rule M exists. Rule M fails as a universal rule (27 failures). | Not proved. Author's evidence: 75 of 75 profiles. The reviewer did not reproduce it. | [Note, section 10](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md) · [Review](revision/continuacion/avances-2/INFORME.md) |
| Nearly equal weights (experiment) | 26,640 instances `(N, weights)` in modes `A` and `A_L`: 0 without a real stack. `A_L` and `V_L` survive. | Evidence only. No AI review of the note. Two other programs of the project cross-checked the search. | [Note](avances-2026-11-28/casi-iguales/RESULTADO.md) |

Notes on the table.

- "Theorem B (heavy tips)" belongs to the three-point note. It differs from Theorem B above (termination of Algorithm D).
- R1 is a deletion rule. After the first center, delete a point of maximum weight. Pa is a rule for the first center. Take the two heaviest points. Use a third point of their line if it exists. Otherwise use one of the two.
- The second review pass rates the corrected Theorem D6 as "proved".
- Article review: an AI reviewer found no mathematical error in [`paper/simple_dual.tex`](paper/simple_dual.tex) and no gap in its sections 2 to 5. The reviewer corrected provenance, citations and review levels. The reviewer did not check the proofs of claims (b) to (e) of section 7. Pending: human review, and the citations of Singer and of Stanton–Kalbfleisch in `paper/paper.tex`. [Report](revision/articulo/INFORME.md)
- Search for antecedents: an AI search found no earlier proof of corank 3, with or without a simple dual. It found no refutation. This is not proof of novelty. The search did not use MathSciNet or zbMATH. Known partial cases exist: rank at most 4, up to 9 elements, dual with at most 5 parallel classes, uniform simplification. [Report](revision/novedad/INFORME.md)
- Worked example of algorithm D′ on PG(2,3): [PDF](paper/ejemplo/worked_example.pdf) and [program](paper/ejemplo/ejemplo.py).
- Theorem H: one point of weight `a`, all other points of weight 1. The h-vector of the dual is a pure O-sequence for every `a >= 1`.
- `CITATION.cff` is at version 2.1.0 and includes these additions.

### What remains open

- The general weighted case: duals with arbitrary parallel classes. It equals the completion of corank 3.
- General one heavy point. The advances cover only some families (transversal designs, affine planes, projective planes minus a point, and the cases of Theorem T).
- Conjectures `A_L` and `V_L`. They had no counterexample in the tests. They have no proof.
- The wall conjecture (one heavy point, Conjecture P of the second note). It implies Theorem H. No proof. No counterexample found.
- Conjecture T3a (lines of at most 3 points, rule Pa). No proof. No failure in 33,000 instances.
- Conjecture 10.4 (rule M for `b' < 0`, weights one and two). No proof. Rule M fails as a universal rule.
- Corank 4 and above, beyond Theorem 7 of version 1.0.

Failed approaches are documented in [simple-dual limits](continuacion-2026-11-27/intentos-y-limites.md), [weighted attempts](continuacion-ponderada/INTENTOS.md), [heavy point](avances-2026-11-28/un-punto-pesado/INTENTOS.md), [heavy point, second note](avances-2026-11-28/un-punto-pesado-2/INTENTOS.md), [weights one and two](avances-2026-11-28/pesos-uno-y-dos/INTENTOS.md), [three-point lines](avances-2026-11-28/rectas-de-tres/INTENTOS.md) and the [strategy proposal](avances-2026-11-28/estrategia/PROPUESTA.md).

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
| `WEIGHTED_RESULTS.md` | English | Exact statements of 25 partial results for duals with parallel classes, with proof type, AI review verdict and source; open conjectures and their evidence |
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
| `avances-2026-11-28/rectas-de-tres/` | Spanish | Three-point lines: Theorem B, Corollaries B1 and B2, Lemma G, Conjecture T3a (`RESULTADO.md`, `INTENTOS.md`, `LEEME.md`) |
| `avances-2026-11-28/casi-iguales/` | Spanish | Experiment with nearly equal weights (`RESULTADO.md`) |
| `avances-2026-11-28/estrategia/` | Spanish | Strategy: Conjectures `A_L` and `V_L` (`PROPUESTA.md`, `MAPA.md`) |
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
Los avances posteriores del 28 de noviembre están en la sección "Later additions". Los pesos arbitrarios siguen abiertos. Falta revisión humana. [Demostraciones y controles](continuacion-2026-11-27/LEEME.md).
