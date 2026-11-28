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

### What remains open

- The general weighted case: duals with arbitrary parallel classes. It equals the completion of corank 3.
- General one heavy point. The advances cover only some families.
- Conjectures `A_L` and `V_L`. They had no counterexample in the tests. They have no proof.
- Corank 4 and above, beyond Theorem 7 of version 1.0.

Failed approaches are documented in [simple-dual limits](continuacion-2026-11-27/intentos-y-limites.md), [weighted attempts](continuacion-ponderada/INTENTOS.md), [heavy point](avances-2026-11-28/un-punto-pesado/INTENTOS.md), [weights one and two](avances-2026-11-28/pesos-uno-y-dos/INTENTOS.md) and the [strategy proposal](avances-2026-11-28/estrategia/PROPUESTA.md).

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
| `CONTINUATION.md` | English | Guide for whoever continues: open problems, failed attempts and why they fail, undeveloped ideas, code map |
| `ANEXO_CONTINUACION.md` | Spanish | The same guide, original text |
| `NOTAS_INVESTIGACION.md` | Spanish | Raw research notes, including failed approaches |
| `paper/simple_dual.pdf`, `paper/simple_dual.tex` | English | Second article (12 pages): Theorem A, proof of the main chain, status and provenance |
| `paper/ejemplo/worked_example.pdf`, `paper/ejemplo/ejemplo.py` | English | Worked example (4 pages): algorithm D′ step by step on PG(2,3), with a program that rebuilds and checks every number |
| `continuacion-2026-11-27/` | Spanish | Continuation: proofs of Theorems A and B (`informe.md`), PDF, reproduction scripts, controls, AI opinions, failed approaches |
| `continuacion-ponderada/` | Spanish | Weighted case: partial results, certificates, failed approaches (`INTENTOS.md`), unproved sketch `geometry/ESCALA_CRITICA.md` |
| `avances-2026-11-28/` | Spanish | Advances of 28 November: heavy point, weights one and two, strategy (`PROPUESTA.md`, `MAPA.md`) |
| `revision/continuacion/` | Spanish | AI reviews of the continuation, with their code and logs; `INVENTARIO.md` lists all weighted results |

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
Los pesos arbitrarios siguen abiertos. Falta revisión humana. [Demostraciones y controles](continuacion-2026-11-27/LEEME.md).
