# Corank three with parallel classes: statements of the partial results

**Status of this document.** AI systems (Claude and Codex) produced every result listed here.
AI systems also wrote every review cited here. No human has verified any statement, proof or program.
"Proved" in a verdict means that one AI reviewer redid the argument and found no error.
This document adds no result and no proof. It restates claims from the repository in English.
"Review pending" or "AI review pending" means that no final independent review exists yet. Treat those entries as unreviewed claims.
New entries (W35 to W124) carry a status line with one of these labels: "AI-reviewed: proved", "AI-reviewed: proved up to minor details", "AI-reviewed: correct as a criterion (needs a per-case computation)", "AI-reviewed: gap", "AI-reviewed: false", "AI review pending".
Each statement was checked against its source. Ambiguities in the sources are flagged as **Note**.
All paths are relative to the root of the repository.

**Main result of 29 November:** the tropical arrangement theorems of section 1 (s): W81, W82 (general position; AI-reviewed by two reviewers: proved up to minor details) and W85, W96 (every arrangement; AI-reviewed: proved). Open: Conjecture AR (W106, §2), which with W85 would give Stanley in corank 3. No human review.
**State of the general case.** The arrangement theorems (W81, W82, W85, W96) and their extensions (W83, W98 to W100, W109) have AI reviews with verdicts "proved" or "proved up to minor details"; they give Stanley's conjecture, with all weights, only for duals whose simplification is realized by an arrangement. The general weighted case of corank 3 remains open: Conjecture AR is supported only by small repeated weights, and its natural strong form fails for Fano and non-Fano (W118, W119). A stress search with distinct weights did not find Fano with weights $(1,\dots,7)$, primes, or powers of 2 (W124).

The simple-dual case is the Main Theorem of [paper/simple_dual.tex](paper/simple_dual.tex) ("Theorem A" in the Spanish files).
This document covers the case where $M^*$ has parallel classes.

---

## 0. Setting

**Matroids.** $M$ is a matroid of corank 3 and $N=M^*$ has rank 3.
We take $N$ loopless; loops of $N$ do not change the $h$-polynomial ([informe.md](continuacion-2026-11-27/informe.md), §6).

**Points and weights.** A *point* is a parallel class of $N$. Its *weight* $a_p\ge1$ is the size of the class.
$P$ is the set of points. The simplification $S$ of $N$ is a finite linear space on $P$, not contained in a line.
$n=\sum_p a_p=|N|$. For $X\subseteq P$ the *mass* is $a(X)=\sum_{p\in X}a_p$.
Representability is never assumed.

**Lines.** A *line* is a rank-2 flat of $S$. Its *mass* is $w(L)=a(L)$. $d_p$ is the number of lines through $p$.
A line with two points is *ordinary*. As in [simple_dual.tex](paper/simple_dual.tex), $L_0$ is a line of maximum mass $K$ and $k=n-K$.
With weights, $J,\beta_i,R_i,b$ are defined by the formulas of simple_dual.tex, §2, with $|L|$ replaced by $w(L)$ ([informe.md](continuacion-2026-11-27/informe.md), §6.7).
"The second mass" $J+2$ is the second largest line mass, ties counted.

**The $h$-polynomial.** For a matroid $Q$ of rank $r$ on $m$ elements, as in simple_dual.tex, §5:
$$Z_Q(x)=\sum_{A\text{ spans }Q}(x-1)^{|A|},\qquad H_Q(y)=\frac{y^mZ_Q(1/y)}{(1-y)^r}.$$
$H_N$ is the $h$-polynomial of $M$. Its coefficient vector is "the $h$-vector of $M$" below.
For weighted $N$ the numerator is ([informe.md](continuacion-2026-11-27/informe.md), §6.7; [PROPUESTA.md](avances-2026-11-28/estrategia/PROPUESTA.md), Lemma 1):
$$(1-y)^3H_N(y)=1-\sum_L y^{\,n-w(L)}+\sum_p(d_p-1)\,y^{\,n-a_p}+D\,y^n ,$$
summed over all lines of $S$ (ordinary lines included) and all points, with $D$ an integer constant.
The target is a pure order ideal $\Gamma\subset\mathbb N^3$ with $h_i$ elements of degree $i$.

**Staircases.** For a composition $w=(w_1,\dots,w_d)$ of $W$, $d\ge2$, with partial sums $l_i$:
$$E(w)=\bigcup_{i=1}^{d-1}[0,W-l_i)\times[0,l_i)\subset\mathbb N^2 .$$
The $l_i$ with $1\le i\le d-1$ are the *cuts*. $E(w)$ is a pure order ideal of degree $W-2$.

**Real stacks** ([RESULTADO.md](RESULTADO.md), §2–4). A stack is a list $(j_1,\pi_1),\dots,(j_k,\pi_k)$.
$Q_1=P$ and $Q_{s+1}=Q_s-j_s$. $Q_s$ has rank 3 for $s\le k$, and $Q_{k+1}$ is collinear.
The *blocks* (groups) at $j_s$ are the nonempty sets $\ell\cap Q_{s+1}$, $\ell$ a line through $j_s$. They partition $Q_{s+1}$.
$\pi_s$ orders the blocks. $E_s$ is the staircase of their masses. Put $c_s=a_{j_1}+\dots+a_{j_s}$.
The stack is *nested* if $E_{s+1}\subseteq E_s$ for all $s$. By Lemma 4 of RESULTADO.md this holds iff
every cut $l'$ of floor $s+1$ has a cut $l$ of floor $s$ with $l'\le l\le l'+a_{j_{s+1}}$ (the *window*).

**Theorem 1** ([RESULTADO.md](RESULTADO.md), §3). If the stack is nested, $\Gamma=\bigcup_s E_s\times[c_{s-1},c_s)$ is a pure order ideal of degree $n-3$ with $h_i$ elements of degree $i$.
Hand proof. An AI reviewer redid Lemmas 1–5 and Theorems 1 and 1′ and "found no errors" (RESULTADO.md, §7, "Revisión independiente").

**Virtual stacks with thicknesses (PVE)** ([PROPUESTA.md](avances-2026-11-28/estrategia/PROPUESTA.md), §1).
A PVE is a list of floors $(\tau_s,\pi_s)$, $s=1,\dots,k$, with $\tau_s\ge1$, $c_s=\tau_1+\dots+\tau_s$, $W_s=n-c_s$.
$\pi_s$ is a composition of $W_s$ with at least two parts. Windows: every cut $l'$ of $\pi_{s+1}$ has a cut $l$ of $\pi_s$ with $l'\le l\le l'+\tau_{s+1}$.
Its ideal is $\Gamma=\bigcup_s E(\pi_s)\times[c_{s-1},c_s)$. A nested real stack is a PVE with $\tau_s=a_{j_s}$ and block masses as parts.
No points or centers are required in a PVE.

**Lemma 1 and equation (N)** ([PROPUESTA.md](avances-2026-11-28/estrategia/PROPUESTA.md), §1). $\Gamma$ is pure of degree $n-3$.
Its Hilbert function is the $h$-vector of $M$ if and only if, for $3\le\mu\le n$,
$$\#\{(s,w):w\in\pi_s,\ \tau_s+w=\mu\}-\#\{(s,w):w\in\pi_s,\ w=\mu\}-\sum_s(|\pi_s|-1)[\tau_s=\mu]+[W_k=\mu]=\lambda_\mu-\delta_\mu .\tag{N}$$
Here $\lambda_\mu$ counts lines of mass $\mu$ and $\delta_\mu=\sum_{a_p=\mu}(d_p-1)$. (The source writes $\pi_\mu$ for $\delta_\mu$.)
(N) uses only masses of lines and points, not the incidences.
Status: hand proof. PROPUESTA.md, §7, step 1, says "Falta una revisión independiente" (an independent review is missing).
The rectas-de-tres review re-derived the numerator of a PVE and found it equal to (N) ([INFORME.md](revision/continuacion/rectas-de-tres/INFORME.md), §2).
The case $\tau_s\in\{1,2\}$ with weights in $\{1,2\}$ is Lemma 7.1 of [pesos-uno-y-dos](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md), §7. Verdict: "probado" ([INFORME.md](revision/continuacion/avances/INFORME.md)).

**Adding one class** ([informe.md](continuacion-2026-11-27/informe.md), §6.2). Let $p$ have weight $a$, $Q=N-p$ of mass $W$ and rank 3.
Let $P$ be the rank-2 contraction at $p$ and $E$ a staircase of its group masses, in any order. Then
$$H_N(y)=y^aH_Q(y)+[a]_yH_P(y),\quad H_E=H_P.\tag{14}$$
If $I$ realizes $H_Q$, is pure of degree $W-3$, and its section $z=0$ lies in $E$, then $(E\times[0,a))\cup(I+(0,0,a))$ realizes $H_N$ and is pure. (15)
A cell $(x,y)$ lies in $E$ iff $[y+1,W-x-1]$ contains a cut.

---

## 1. Main results

One hundred and twenty-four entries follow: W1 to W25 in sections (a) to (f), W26 to W34 in section (g), and W35 to W124 in sections (h) to (z), (aa) and (bb) (results of 28 and 29 November). Section (s) holds W81 to W85 and W96 to W102.
**Main result of 29 November: group (s)** (tropical line arrangements). For every arrangement of tropical lines in general position, Stanley's conjecture holds with all weights for every corank-3 matroid whose dual simplifies to the associated linear space $N_A$ (W81, W82). Every arrangement, without general position, gives a pure O-sequence (W85), and certifies a matroid $N$ with all weights when $\Phi_A=\Phi_N$ (W96). Families covered: forests of triples, three-direction nets, uniform $U_{3,m}$, and real arrangements with at most three slopes (W83, W98 to W100). Open next step: **Conjecture AR** (W106): every $h$-vector of a rank-3 loopless matroid is the Hilbert function of some arrangement; with W85 it implies Stanley in corank 3. Each gives the statement, the proof type, the AI verdict quoted from the review, and the source.
Verdicts are quoted in Spanish, with a translation. "probado salvo detalles" means "proved up to details".

### (a) Few parallel classes

**W1 (Theorem 2 of RESULTADO.md).** Let $N$ be a loopless matroid of rank 3 with at most 9 parallel classes, of arbitrary sizes. Then $N$ admits a nested real stack.
*Corollary 1.* If $M$ has corank 3, no coloops, and $M^*$ has at most 9 parallel classes, the $h$-vector of $M$ is a pure O-sequence.
*Corollary 2.* Every matroid of corank 3 without coloops on at most 10 elements satisfies Stanley's conjecture.
- Proof type: computer-assisted. The corollary of RESULTADO.md, §5 (dominance) reduces the claim to labelled linear spaces. Program `revision/domlabel.cpp` checks dominance-nested stack types on all 50,166,353 labelled rank-3 spaces on 9 points. Corollary 2 also uses the 5,249 simple 10-point matroids with unit weights.
- AI review: RESULTADO.md, §7: a second agent redid the hand lemmas and "escribió su propia prueba sin z3 hasta 8 puntos" (wrote its own z3-free proof up to 8 points). The 9-point case rests on `domlabel.cpp` alone. The nueve-diez review: "No detecté errores. No rehíce su enumeración completa." (No errors found; the full enumeration was not redone.) ([INFORME.md](revision/continuacion/nueve-diez/INFORME.md), §(d)).
- Source: [RESULTADO.md](RESULTADO.md), §7.
- Update (29 November): an independent verification with its own catalogue and checker covers all 50,166,353 cases (W64).

**W2 (nine classes, second proof).** Let $N$ be loopless of rank 3 whose simplification has 9 points and some line with exactly 4 simplified points. Classes have arbitrary positive sizes. Then the $h$-vector of $N^*$ is a pure O-sequence.
*Corollary.* If the simplification of $N$ has at most nine points, $H_N$ is a pure O-sequence.
- Proof type: hand reduction plus a finite certificate checked in integer arithmetic (26,208 certificates). The corollary combines this with seven earlier results: CUATRO_EXTERIORES, MARCO_SIN_INTERIOR, OCHO_PESOS_Y_FONDO and the NUEVE_* files.
- AI review: "Nueve clases: **probado salvo detalles**. El caso nuevo está probado. Los teoremas previos solo los probé por muestras." (The new case is proved; the earlier theorems were only tested on samples.) ([INFORME.md](revision/continuacion/nueve-diez/INFORME.md)).
- Source: [NUEVE_CON_CUATRO_COLINEALES.md](continuacion-ponderada/local/NUEVE_CON_CUATRO_COLINEALES.md), theorem at top and §6.
- Note: W1 and W2 cover the same family by independent methods. W2 does not cite W1.

**W3 (ten classes, five on a line).** Let $A$ be a line of the simplification of $N$. Suppose exactly five classes lie outside $A$.
Suppose at most five classes of $A$ lie on secants between exterior classes ("effective anchors"). All multiplicities are independent positive integers, and the number of classes on $A$ is arbitrary. Then the $h$-vector admits a pure ideal.
*Consequence claimed* ([simple_dual.tex](paper/simple_dual.tex), §6, claim (d); [RESUMEN](continuacion-ponderada/raiz/RESUMEN_DE_LA_CONTINUACION.md)): Stanley holds when $N$ has ten classes, at least five on one line, with arbitrary sizes.
- Proof type: hand argument plus a finite certificate (190,602,720 combinations of incidences and weight orders checked by a second program).
- AI review: "Diez clases con recta ≥ 5: **probado salvo detalles**. Los dos catálogos están probados. CUATRO_EXTERIORES (|A| ≥ 6) solo lo probé por muestras." ([INFORME.md](revision/continuacion/nueve-diez/INFORME.md)).
- Source: [CINCO_ANCLAS_EFECTIVAS.md](continuacion-ponderada/local/CINCO_ANCLAS_EFECTIVAS.md) (no sections).
- Note: the file treats exactly five exterior classes. Lines with six or more classes need [CUATRO_EXTERIORES.md](continuacion-ponderada/local/CUATRO_EXTERIORES.md) or [MARCO_SIN_INTERIOR.md](continuacion-ponderada/local/MARCO_SIN_INTERIOR.md). The inventory says this step "no está escrito" in the ten-class file (item I8 of [INVENTARIO.md](revision/continuacion/INVENTARIO.md)). Update (29 November): the nueve-completo verifier closes I8, by hand and by its own computation (W65).

**W4 (ten classes of size one or two).** In corank three, let $N$ have ten parallel classes, each of size 1 or 2, in any geometry and with any number of size-2 classes. Then the $h$-vector is a pure O-sequence. All weights may also be multiplied by a common positive integer.
- Proof type: computer-assisted. Hand reductions to earlier results (T3D, dilation, W3, mass six, four doubles), then 8,032 explicit ideals checked degree by degree.
- AI review: "Diez clases con pesos 1 o 2: **probado**. Mi cómputo exhaustivo lo confirma sin las reducciones." (The reviewer's exhaustive computation over 5,249 geometries and 1,024 weight vectors confirms it without the reductions.) ([INFORME.md](revision/continuacion/nueve-diez/INFORME.md)).
- Source: [DIEZ_PESOS_UNO_Y_DOS.md](continuacion-ponderada/raiz/DIEZ_PESOS_UNO_Y_DOS.md), sections "Reducciones", "Inventario", "Vector objetivo".

### (b) Few heavy or double points

Below, a *double* is a point of weight 2 and a *unit* a point of weight 1.

**W5 (one double class).** Let $S$ be any simple matroid of rank 3 and $x$ any point. Replace $x$ by two parallel copies and take the dual. Its $h$-vector is a pure O-sequence.
More generally, weights $2b$ at $x$ and $b$ at every other point are allowed. Line sizes are arbitrary.
- Proof type: by hand ("La demostración es analítica"), with 414 test reconstructions.
- AI review: "Una doble: probado." ([INFORME.md](revision/continuacion/dobles/INFORME.md), §(d)).
- Source: [UNA_CLASE_DOBLE.md](continuacion-ponderada/raiz/UNA_CLASE_DOBLE.md), theorem at top.

**W6 (two double classes).** Let two parallel classes of a rank-3 matroid be doubles and all other classes units. Then the $h$-vector of the dual is a pure O-sequence. A common positive integer multiplier is also allowed.
- Proof type: hand counting without size limit plus a finite enumeration (25,826 final profiles).
- AI review: "Dos dobles: probado salvo detalles. Depende de `RECTA_MAS_UN_CENTRO` y `CUATRO_EXTERIORES`." ([INFORME.md](revision/continuacion/dobles/INFORME.md), §(d)).
- Source: [DOS_CLASES_DOBLES.md](continuacion-ponderada/local/DOS_CLASES_DOBLES.md), theorem at top.

**W7 (three double classes).** If $N$ has rank 3, three double classes and all other classes units, then the $h$-vector of $M=N^*$ is a pure O-sequence. All weights may be multiplied by a common positive integer.
- Proof type: hand reductions plus extensive enumerations. The proof splits by second mass $J+2$: $J\le6$, $J=7,8$, $J=9,10$, $J\ge11$, each in a different file.
- AI review: "Tres dobles: probado salvo detalles, con más riesgo. Depende de enumeraciones extensas y de cinco teoremas externos. Para J≥7 la evidencia es sólo computacional e interna." ([INFORME.md](revision/continuacion/dobles/INFORME.md), §(d)). The review also says the boxes $J=7$ to $10$ received no real geometry.
- Source: [TRES_DOBLES_MASAS_INTERMEDIAS.md](continuacion-ponderada/raiz/TRES_DOBLES_MASAS_INTERMEDIAS.md), "Teorema" and "Demostración".
- Note: intermediate thresholds differ between files, some in $J$ and some in $J+2$ (item I6 of [INVENTARIO.md](revision/continuacion/INVENTARIO.md)).

**W8 (four double classes, partial).** Let $N$ have four doubles and $V$ units. Let $K$ and $J+2$ be the two largest masses on distinct lines.
(i) If $J+2\le5$, the $h$-vector admits a pure ideal. Intersections and the length of the main line are arbitrary. Common dilation is allowed.
(ii) The $h$-vector is a pure O-sequence if $J\ge22$ or $V\ge397$. Common dilation is allowed.
The remaining region is $V\le396$ and second mass between 6 and 23 ([RESUMEN](continuacion-ponderada/raiz/RESUMEN_DE_LA_CONTINUACION.md)).
- Proof type: hand reductions plus finite enumerations and explicit ideals.
- AI review: no verdict in the review reports listed here. The dobles review covers at most three doubles. The inventory lists verifier programs inside the folder.
- Source: (i) [CUATRO_DOBLES_MASAS_CORTAS.md](continuacion-ponderada/raiz/CUATRO_DOBLES_MASAS_CORTAS.md), theorem at top; (ii) [CUATRO_DOBLES_Y_RECTAS_PURAS.md](continuacion-ponderada/raiz/CUATRO_DOBLES_Y_RECTAS_PURAS.md), theorem at top.

**W9 (uniform threshold).** Let $N$ be a weighted linear space of rank 3. Choose $t$ "old" points that span rank 3, with arbitrary positive weights. The other $r$ points have weight 1. Let $K\ge3$ be an integer with $w(L)\le K$ for every line of $N$. Incidences are unrestricted. If
$$r\ge 2^{20}(t+1)(t+K^2)K^3,$$
the $h$-vector of the dual is a pure O-sequence. Both $t$ and $K$ may grow.
- Proof type: by hand, with a numeric control.
- AI review: no verdict in the review reports listed here.
- Source: [UMBRAL_UNIFORME_PARA_MUCHOS_PESOS.md](continuacion-ponderada/raiz/UMBRAL_UNIFORME_PARA_MUCHOS_PESOS.md), theorem at top.

### (c) One heavy point

Notation: $p$ is the heavy point and $W$ the number of other points. *Rays* are the lines through $p$; an *exterior* line avoids $p$.

**W10 (one class of size 3, 4 or 5).** Let $N$ be a loopless matroid of rank 3 with one parallel class of size $a\in\{3,4,5\}$ and all other classes of size 1. Then the $h$-vector of the dual is a pure O-sequence. The conclusion also holds after multiplying all multiplicities by a common positive integer.
- Proof type: $a=3$: by hand, with tests. $a=4,5$: hand inequalities plus finite enumerations. For $a=5$ the reviewer could not rerun a Z3 step, but its own integer enumeration reproduced the result.
- AI review: "a=3: probado salvo detalles"; "a=4: probado salvo detalles"; "a=5: probado salvo detalles (mayor cadena de dependencias)" ([INFORME.md](revision/continuacion/un-punto/INFORME.md), §(d)).
- Source: [UNA_CLASE_TRIPLE.md](continuacion-ponderada/geometry/UNA_CLASE_TRIPLE.md), [UNA_CLASE_CUADRUPLE.md](continuacion-ponderada/geometry/UNA_CLASE_CUADRUPLE.md), [UNA_CLASE_QUINTUPLE.md](continuacion-ponderada/geometry/UNA_CLASE_QUINTUPLE.md), theorem at top of each.
- Note: the triple statement says "sin lazos"; the other two only say "rank three".

**W11 (one heavy class and many unit points).** Let one class $p$ have integer multiplicity $a\ge4$ and the other $W$ classes multiplicity 1. If $W\ge256a^2$, the $h$-vector of the dual is a pure O-sequence. The whole weighting may be multiplied by a positive integer.
- Proof type: by hand, with tests.
- AI review: "UN_PESO_Y_MUCHOS_PUNTOS: probado salvo detalles" ([INFORME.md](revision/continuacion/un-punto/INFORME.md), §(d)).
- Source: [UN_PESO_Y_MUCHOS_PUNTOS.md](continuacion-ponderada/geometry/UN_PESO_Y_MUCHOS_PUNTOS.md), theorem at top.

**W12 (short exterior lines).** Fix a point $p$ of a finite linear space of rank 3. Suppose every line avoiding $p$ has at most six points. Rays may have any length. Give $p$ any positive weight and all other points a common positive weight. Then the $h$-vector of the dual is a pure O-sequence.
The same holds with "at most seven" in place of "at most six" (SIETE_EXTERIORES).
- Proof type: hand reduction plus finite enumeration. For seven, a second program checked 9,553,394 profiles after filters.
- AI review: "SEIS_EXTERIORES: probado salvo detalles"; "SIETE_EXTERIORES: probado salvo detalles; no reejecuté sus 689 M perfiles" ([INFORME.md](revision/continuacion/un-punto/INFORME.md), §(d)).
- Source: [SEIS_EXTERIORES.md](continuacion-ponderada/geometry/SEIS_EXTERIORES.md) and [SIETE_EXTERIORES.md](continuacion-ponderada/hall/SIETE_EXTERIORES.md), theorem at top of each.

**W13 (flexible towers; includes transversal designs).** Let $N$ be a simple linear space of rank 3 and $p$ a point with $Q=N\setminus p$ of rank 3. Order the rays with sizes $g_1,\dots,g_t$ (without $p$). Put $h_j=g_1+\dots+g_{j-1}$ and $b_w=\#\{\text{exterior lines with }|\ell|>w\}$, two-point exteriors included.
*Theorem T.* Suppose integers $n_{w,j}\ge0$ ($w\ge2$, $2\le j\le t$) satisfy
$$\textstyle\sum_w w\,n_{w,j}\le g_j\ \ \forall j,\qquad \sum_j h_j\,n_{w,j}\ge b_w\ \ \forall w\ge2 .$$
Then, for every $a\ge1$, the $h$-vector of $N(a)^*$ is a pure O-sequence, where $N(a)$ gives weight $a$ to $p$ and 1 elsewhere.
*Corollary T1.* The same holds if $g=\min_i g_i\ge\ell^*-1$, with $\ell^*$ the largest exterior line, and at most $g^2$ exterior lines have three or more points.
*Corollary T2.* It holds for every affine plane of order $q\ge3$, desarguesian or not, and any point $p$.
*Corollary T3.* It holds for $\Pi\setminus x$, $\Pi$ a projective plane of order $q\ge3$, and any point $p$.
*Theorem 3 of un-punto-pesado.* Let $t\ge2$ and $g\ge\max(2,t-1)$. Let $N$ be a transversal design $TD(t,g)$ with an added center $p$ (groups plus $p$ and blocks are the lines). Weight $a\ge1$ at $p$ and 1 elsewhere gives a pure O-sequence. T1 contains this theorem.
- Proof type: by hand. It uses the "pasting by marks" Lemma 0 and Lemmas 1 and 3 of un-punto-pesado.
- AI review: Theorem T, T1, T2, T3: "probado" ([INFORME.md](revision/continuacion/un-punto-2/INFORME.md)). Theorem 3 and Lemmas 0–4: "probado" ([INFORME.md](revision/continuacion/avances/INFORME.md), §(d)).
- Source: [un-punto-pesado-2/RESULTADO.md](avances-2026-11-28/un-punto-pesado-2/RESULTADO.md), §6; [un-punto-pesado/RESULTADO.md](avances-2026-11-28/un-punto-pesado/RESULTADO.md), §2–4.
- Note: T2 and T3 are also cases of `PERFORACION_TOTAL_TRANSVERSAL.md`, per the source.

**W14 (one point of different weight on a common-weight core).** Let $S$ be simple of rank 3 and $x\in S$ with $S'=S-x$ of rank 3. Let $q_1=\#\{1\le i\le J:\ R_i\ge k\}$, computed for $S'$ with the data of D′.
Suppose all lines through $x$ except at most one have at most $q_1+3$ points. Let $a,b\ge1$. Put weight $b$ on every point of $S'$ and $a$ on $x$. Then the $h$-vector of the dual is a pure O-sequence.
*Corollary 10.2.* Let $S$ be a Steiner system $S(2,\kappa,v)$ with at least two blocks, other than the triangle $S(2,2,3)$. All points weigh $b$ except one, which weighs $a$. Then Stanley holds. This includes all projective and affine planes.
*Theorem 10.1′* replaces the size bound by a condition (★) on the cuts of the groups of $x$; see the source.
- Proof type: by hand (Lemma 10.0 on the first brick of D′, plus (15)).
- AI review: Lemma 10.0 and Theorem 10.1: "probado". Corollary 10.2: "probado salvo detalles (obs. 11)" in the first pass; "Corolario 10.2 sin el triángulo: probado" in the second pass. Theorem 10.1′: "probado" ([INFORME.md](revision/continuacion/avances-2/INFORME.md), §1 and §4.1).
- Source: [pesos-uno-y-dos/RESULTADO.md](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md), §10.1 and §11.2.
- Note: with $b=2$, $a=1$ this gives "all points double except one unit".

### (d) Weights one and two

**W15 (Theorem C6, D′ with weights one and two).** Let all weights lie in $\{1,2\}$. Define $K,k,m_L=w(L)-1,J,\beta_i,R_i,b$ with masses. If $1\le J<k$ and
$$b'=b-\sum_{a_p=2}(d_p-1)\ \ge\ \lfloor k/2\rfloor+\tbinom J2+J-1,$$
then Algorithm D′ builds a pure ideal realizing $H_N$.
- Proof type: by hand.
- AI review: no verdict in the review reports listed here. The avances review says "No revisé la base 4 (C6)" (C6 was not reviewed). Internal check programs exist ([continuacion-2026-11-27/LEEME.md](continuacion-2026-11-27/LEEME.md)).
- Source: [informe.md](continuacion-2026-11-27/informe.md), §6.7.

**W16 (Theorem U).** Let all weights lie in $\{1,2\}$. Suppose each unit lies on at most one line of mass at least 4. Then the $h$-vector of $N^*$ is a pure O-sequence. The doubles and their number are unrestricted.
- Proof type: by hand, via Theorem I (W25). The cases $t\le1$ doubles use Theorem A and W5.
- AI review: "Teorema U: probado (t ≤ 1 por resultados externos revisados)" ([INFORME.md](revision/continuacion/avances/INFORME.md), §(d)).
- Source: [pesos-uno-y-dos/RESULTADO.md](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md), §4.

**W17 (Theorem U4).** Let all weights lie in $\{1,2\}$ with at least two doubles. Let $D$ be the set of doubles. Suppose every line through a unit has mass at most 4.
Suppose an order $u_1,\dots,u_r$ of the units exists such that, for each $j$, at most one line through $u_j$ has mass 3 in $D\cup\{u_1,\dots,u_{j-1}\}$. Then the $h$-vector of $N^*$ is a pure O-sequence.
*Forest corollary.* Suppose lines through units have mass at most 4 and no line has four units. Let $\Gamma$ be the graph on the units with an edge $uu'$ when $\{d,u,u'\}$ is a line for some double $d$. If $\Gamma$ is a forest, the conclusion holds. The reviewer showed the converse for the hypothesis of U4: without lines of four units, U4 applies iff $\Gamma$ is a forest.
- Proof type: by hand, via Theorem I.
- AI review: "Teorema U4: probado"; "Corolario U4-bosque: probado (obs. 3: es una equivalencia)" ([INFORME.md](revision/continuacion/avances-2/INFORME.md), §1).
- Source: [pesos-uno-y-dos/RESULTADO.md](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md), §9.5.
- Note: U4 and U are incomparable, per the source.

**W18 (Theorems D and D6).** Let all weights lie in $\{1,2\}$ and let $U$ be the set of units.
*Theorem D.* Suppose $U$ has rank 3 or contains at least three collinear units. Suppose each double lies on at most one line of mass at least 5. Then the $h$-vector of $N^*$ is a pure O-sequence.
*Theorem D6.* Suppose $U$ has rank 3. Suppose each double lies on at most one line of mass at least 6. Suppose there is a double $p^*$ such that: if lines of mass $\ge6$ containing doubles exist, $p^*$ lies on one of maximum mass, $\ell^*$; otherwise $\ell^*$ is a line through $p^*$ with the most units; every other line through $p^*$ contains at most two units. Then the same conclusion holds.
- Proof type: by hand, via Theorem I.
- AI review: D: "probado" ([INFORME.md](revision/continuacion/avances/INFORME.md)). D6: "probado salvo detalles (G₁ vacío)" in the first review; after correction, "D6 corregido: probado" in the second pass ([INFORME.md](revision/continuacion/avances-2/INFORME.md), §4.1).
- Source: [pesos-uno-y-dos/RESULTADO.md](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md), §5.
- Note: the summary of that file describes D6 as "rectas de masa hasta cinco". The statement in §5 says "a lo sumo una recta de masa al menos seis". The statement above follows §5.

### (e) Real stacks with arbitrary weights

**W19 (Theorem 3 of RESULTADO.md, fast-growing weights).** Let $p_1,\dots,p_m$ be an order of the points with
$$a(p_i)\ \ge\ a(p_{i+2})+a(p_{i+3})+\dots+a(p_m)\qquad\text{for all } i\ge2 .$$
Then $N$ admits a nested real stack with deletion order $p_1,p_2,\dots$. The weight of $p_1$ is arbitrary. The underlying simple matroid is arbitrary.
- Proof type: by hand.
- AI review: "Un revisor independiente leyó esta sección y escribió su propio código. No encontró errores matemáticos. Sus 12 reparos menores están aplicados." (RESULTADO.md, §9).
- Source: [RESULTADO.md](RESULTADO.md), §9, "Teorema 3" and Corollary 3.

**W20 (Theorem 4 of RESULTADO.md, cyclic spaces).** Let the points be $\mathbb Z_v$, $v\ge3$, and suppose $x\mapsto x+1$ maps lines to lines. If $a_0\ge a_1\ge\dots\ge a_{v-1}$, then $N$ admits a nested real stack with deletion order $0,1,2,\dots$.
*Corollary 4.* For every prime power $q$, the matroid dual of $PG(2,q)$ satisfies Stanley's conjecture. The result also holds with multiplicities nonincreasing along a Singer orbit.
- Proof type: by hand.
- AI review: same section review as W19.
- Source: [RESULTADO.md](RESULTADO.md), §9, "Teorema 4" and Corollary 4.
- Note: rank 3 of the space is implicit in the source.

**W21 (Theorem B of rectas-de-tres, heavy tips).** Rule R1: $p_1$ is free; for $s\ge2$, $p_s$ is a point of maximum weight in $Q_s$. In transition $s$ let $q=p_{s+1}$ and $\tau=a_q$. A block of floor $s$ is *heavy* if its mass is at least $\tau+2$.
Hypothesis (H): the deletion order follows R1, and for each floor $s<k$: (1) floor $s$ has at most two heavy blocks; (2) every heavy block $B$ satisfies $a(B)-\tau\le a_z$ for all $z\in B$, $z\ne q$.
*Theorem B.* Fix an R1 deletion order satisfying (H). Then that order admits nested block orders, with heavy blocks at the two ends of each floor. Any linear space and any first center are allowed, provided the chosen order satisfies (H).
*Corollary B1.* If every line has at most 3 points and each point lies on at most two 3-point lines, $N$ admits a nested real stack with R1, for every weight vector and every first center.
*Corollary B2.* Suppose every line has at most 3 points. Fix $p_1$ and let $b_1\ge\dots\ge b_{m-1}$ be the other weights. If $b_{i+2}+b_{i+3}\le b_i+1$ for $1\le i\le m-4$, then $N$ admits a nested real stack with R1 and first center $p_1$.
- Proof type: by hand.
- AI review: "Teorema B: Probado salvo detalles"; "Corolario B1: Probado. Hipótesis ajustada"; "Corolario B2: Probado. Hipótesis ajustada en la constante" ([INFORME.md](revision/continuacion/rectas-de-tres/INFORME.md), §1). Witnesses show both hypotheses are tight (Fano).
- Source: [rectas-de-tres/RESULTADO.md](avances-2026-11-28/rectas-de-tres/RESULTADO.md), §3.
- Note: (H) depends on the tie-breaking of R1; the corrected statement asks (H) for the chosen order.

**Related first-phase results without arbitrary weights** ([RESULTADO.md](RESULTADO.md), §9–10). These are not counted above.
- Theorem 5: with unit weights, if each point lies on at most two lines of 4 or more points, a nested stack exists.
- Theorem 6: with unit weights, if no line has 5 or more points, a nested stack exists.
- Observation (scaling): Theorems 4, 5 and 6 then hold when all parallel classes of $M^*$ have the same size.
- Theorem 7: for corank $c\ge3$, if $N=M^*$ is paving and every hyperplane has at most $c+1$ elements, Stanley holds when $3\le c\le12$ (any rank) or $c\ge13$ and $n\ge2c^3$. For $c=3$, $N$ is simple, so Theorem 7 involves no parallel classes in corank 3.
- RESULTADO.md, §15.1, item 7: Theorems 5 and 6 are contained in Theorem A; Theorems 2, 3, 4 and 7 are not.

### (f) Structural lemmas

**W22 (Proposition 5, common weight).** Replacing every element by $b$ parallel copies preserves any pure certificate. For rank $r$, with $[b]_y=1+\dots+y^{b-1}$,
$$H_{N[b]}(y)=[b]_y^{\,r}\,H_N(y^b),\qquad I[b]=\{bu+v:\ u\in I,\ 0\le v_j<b\}.$$
With Theorem A this covers every common weight on every rank-3 simplification.
- Proof type: by hand.
- AI review: per [simple_dual.tex](paper/simple_dual.tex), §6, (a): checked by an AI review in the second phase, and by hand and against brute force on small cases by the review of that manuscript.
- Source: [informe.md](continuacion-2026-11-27/informe.md), §6.1.

**W23 (Lemma P, independence of the weight).** Let $N$ be simple of rank 3, $p$ a point, $Q=N\setminus p$ of rank 3 and mass $W$. Let $\pi$ order the rays and $E=E(\pi)$.
Let $\Gamma'\subset\mathbb N^3$ be a pure order ideal with Hilbert function $H_Q$ whose section $z=0$ lies in $E$. Then for every $a\ge1$,
$$\Gamma_a=(E\times[0,a))\cup(\Gamma'+a\,e_3)$$
is a pure order ideal with Hilbert function $H_{N(a)}$.
*Corollary P1.* For a pair $(N,p)$ these are equivalent: (1) such a $\Gamma'$ exists for some order $\pi$; (2) $N(1)$ has a pure ideal with Hilbert function $H_{N(1)}$ whose section $z=0$ equals $E(\pi)$ for some order $\pi$. If they hold, statement H holds for $(N,p)$ and every $a\ge1$.
- Proof type: by hand.
- AI review: "Lema P: probado"; "Corolario P1: probado" ([INFORME.md](revision/continuacion/un-punto-2/INFORME.md)).
- Source: [un-punto-pesado-2/RESULTADO.md](avances-2026-11-28/un-punto-pesado-2/RESULTADO.md), §1.
- Note: the source never defines "teorema H" explicitly. From its use, H for $(N,p)$ reads: for every $a\ge1$ the $h$-vector of $N(a)^*$ is a pure O-sequence.

**W24 (Lemma G, generic weights).** Let $L$ be a line of $N$ and $p_1,\dots,p_k$ an order of the points outside $L$. Put $Q_{s+1}=P-\{p_1,\dots,p_s\}$. Assume:
(U1) distinct subsets of points have distinct masses; (U2) for each $s$, $Q_{s+1}$ is the only multiset of points of mass $W_s$.
Let a PVE have $\tau_s=a(p_s)$, $W_k=a(L)$ and Hilbert function equal to the $h$-vector of $M$. Then, for every $s$, the parts of $\pi_s$ are the masses of the real blocks, and the PVE is a nested real stack with remainder $L$.
*Consequence.* Under (U) (two multisets of mass $\le n$ with equal mass are equal), $V_L$ is equivalent to $A_L$ for each line and each order (see §2).
- Proof type: by hand.
- AI review: "Lema G: Probado salvo detalles (observaciones 11 a 13)" ([INFORME.md](revision/continuacion/rectas-de-tres/INFORME.md), §1). The reviewer found that the proof needs (U1) and (U2), not (U1) alone. The source now states (U1) and (U2).
- Source: [rectas-de-tres/RESULTADO.md](avances-2026-11-28/rectas-de-tres/RESULTADO.md), §5.

**W25 (Theorem I, successive insertion).** A *base* is a pair $(N_0,I_0)$: $N_0$ has rank 3, $I_0$ realizes $H_{N_0}$ and is pure of degree $|N_0|-3$, and some coordinate satisfies $c\le\sigma_0$ on $I_0$. Its slack is $\kappa_0=|N_0|-1-\sigma_0$. (Four kinds of bases are listed in Lemma 2.2 of the source.)
Add classes $p_1,\dots,p_r$ with arbitrary weights $a_1,\dots,a_r$; let $N_j=N_0\cup\{p_1,\dots,p_j\}$, with lines of $N_j$ the traces of lines of $N=N_r$. For each $j$ consider the groups of the contraction of $N_j$ at $p_j$, weighed in $N_{j-1}$, and pick a designated group $G_j$ of weight $g_j$. Suppose:
(a) the non-designated groups of $p_1$ weigh at most 2; (b) for $j\ge2$, the non-designated groups of $p_j$ weigh at most $a_{j-1}+1$; (c) $g_1\le\kappa_0$ and $g_j\le g_{j-1}+a_{j-1}$ for $j\ge2$.
Then $H_N$ is a pure O-sequence. For $j\ge2$ it suffices to designate the heaviest group.
- Proof type: by hand.
- AI review: "Teorema I: probado". The reviewer wrote the missing proof of "the heaviest group suffices" ([INFORME.md](revision/continuacion/avances/INFORME.md), §(b) and §(d)).
- Source: [pesos-uno-y-dos/RESULTADO.md](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md), §2–3.

### (g) Results of the second notes of 28 November

Folders: `rectas-de-tres-2`, `dprima-grueso`, `m-arriba`. All proofs are by AI systems.
The reviews of `dprima-grueso` are in [INFORME.md](revision/continuacion/dprima-grueso/INFORME.md).
The review of `rectas-de-tres-2` (sections 1 to 9) is final ([INFORME.md](revision/continuacion/rectas-de-tres-2/INFORME.md)). It replaces the draft cited in earlier versions of this document.
The first-round review of `m-arriba` (sections 1 to 9) is [INFORME.md](revision/continuacion/m-arriba/INFORME.md).

**W26 (Lemmas S, R and D of rectas-de-tres-2).** *Lemma S.* Reversing the block order on every floor of a stack gives a nested stack if and only if the original is nested.
*Hypothesis (CI).* $N$ has $m$ points and lines of at most 3 points. Let $w_0$ be the minimum weight and $D$ the difference between the maximum and minimum weight. Write $a_x=w_0+\varepsilon_x$ with $0\le\varepsilon_x\le D$, and suppose $w_0>(m-2)D$.
*Lemma R.* Under (CI), fix a stack with R1 from floor 2 and a transition $s$ with $q=p_{s+1}$. Let $U$ be the set of sizes of the lower prefixes and $T_t$ the lower prefix of size $t$. The cut of an upper prefix $S$ of size $l$ lies in a window if and only if one of these holds: (a) $l\in U$ and $l+1\in U$; (b) $l\in U$ and $\varepsilon(S)\le\varepsilon(T_l)$; (c) $l+1\in U$ and $\varepsilon(S)+\varepsilon_q\ge\varepsilon(T_{l+1})$. Also $l\in U$ or $l+1\in U$.
*Lemma D.* Order the points by non-increasing weight. For sets $X,Y$ of equal size, $\varepsilon(X)\ge\varepsilon(Y)$ for every $\varepsilon$ of the rank cone if and only if $|X\cap\mathrm{Top}_r|\ge|Y\cap\mathrm{Top}_r|$ for all $r$. The converse needs $D>0$.
- Proof type: by hand. Control in the draft review: 20,000 random cases and 417,895 upper cuts for Lemma R, 0 disagreements.
- AI review: "Lema S: Probado"; "Lema R: Probado"; "Lema D: Probado salvo detalles (observación 9)". The detail: the converse of Lemma D needs $D>0$; the text was corrected. Corollary R1 and Idea J1 of the same note: "Probado" and "Probado salvo detalles".
- Source: [rectas-de-tres-2/RESULTADO.md](avances-2026-11-28/rectas-de-tres-2/RESULTADO.md), §1–3.

**W27 (Theorem D and Corollary D1, nearly equal weights).** Let $N$ have lines of at most 3 points. Suppose $N$ has 5 to 8 points and rank 3, or $N=\mathrm{AG}(2,3)$. Let the weights satisfy (CI). Let $h_1,h_2$ be the two heaviest points, ties broken by number. Take as first center the third point of the line $h_1h_2$. If that line has no third point, take $h_1$ or $h_2$: one of the two works. Then apply R1. Then $N$ admits a nested real stack with that deletion order.
*Corollary D1.* In these geometries each nearly equal rank cone has a common stack type.
- Proof type: computer-assisted, exhaustive over rank orders. Catalogue of 5 to 7 points: 23 geometries, 75,240 rank orders. Catalogue of 8 points: 32 geometries, 1,290,240 rank orders. AG(2,3): 362,880 orders. Control: 300 of 300 stacks nested and 300 ideals correct against $h$.
- AI review: "Teorema D: Probado por cómputo exhaustivo. Reproduje las cuatro familias con un programa propio"; "Corolario D1: Probado, con el mismo alcance del Teorema D". The reviewer's own catalogue gives 3, 6, 14 and 32 classes for 5 to 8 points, as the author's.
- Source: [rectas-de-tres-2/RESULTADO.md](avances-2026-11-28/rectas-de-tres-2/RESULTADO.md), §4.
- Note: the extension of Theorem D to every geometry with lines of at most 3 points ("Conjecture D" of that note) is false from 9 points. See the refutation of T3a in §2.

*Setting for W28 to W31 (weights 1 and 2).* $L_0$ is the terminal line of mass $K$. Put $H=n-K$. A virtual stack with thicknesses (PVE) has floors of thickness $\tau_s\in\{1,2\}$. The counts $x_c$ and $y_c$ are the numbers of parts of size $c$ in thin and thick floors. $\tau(2m)=m(m-1)$, $\tau(2m+1)=m^2$, $T=\sum_{L\ne L_0}\tau(w_L)$, and $A_T$ is the total area of the thick floors. $\sigma$ is the number of Proposition 9.1 of [pesos-uno-y-dos](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md).

**W28 (Lemma B, balance, and Proposition 3.1).** *Lemma B.* In every PVE that realizes $H_N$,
$$\sum_{c\ge1}\Big\lceil\tfrac{c-1}{2}\Big\rceil x_c=T-A_T.$$
*Proposition 3.1.* If $H$ is odd, the PVE of rule M exists only if $\sigma\le K$. If $H$ is even and $\sigma>0$, it exists only if $\sigma\le2K$.
- Proof type: by hand. Control of Lemma B: 6,344 stored stacks.
- AI review: "Lema B: probado". "Proposición 3.1: probado" ([INFORME.md](revision/continuacion/dprima-grueso/INFORME.md), §1).
- Source: [dprima-grueso/RESULTADO.md](avances-2026-11-28/dprima-grueso/RESULTADO.md), §2–3.

**W29 (Lemma P of dprima-grueso, chains of partitions).** Let $\tau_1,\dots,\tau_k\in\{1,2\}$ with sum $H$, and $W_s=n-\tau_1-\dots-\tau_s$. Let $\lambda^{(1)}\supseteq\dots\supseteq\lambda^{(k)}$ be partitions with $|\lambda^{(s)}|=W_s$ and at least two parts, written in decreasing order. Then $(\tau_s,\lambda^{(s)})$ is a PVE.
- Proof type: by hand.
- AI review: "Lema P: probado".
- Source: [dprima-grueso/RESULTADO.md](avances-2026-11-28/dprima-grueso/RESULTADO.md), §5.
- Note: this "Lemma P" differs from Lemma P (W23) and from Theorem P (W33).

**W30 (Theorem F6, Corollary F6.1 and Lemma N).** *Theorem F6.* Let $N$ have rank 3, weights in $\{1,2\}$ and at least one unit. Suppose all units lie on a line $L_0$ and every line $L\ne L_0$ has mass at most 6. Let $x$ be the number of points off $L_0$, $\lambda_j$ the number of lines of mass $j$ other than $L_0$, and suppose (C): $\lambda_6=0$ or $\lambda_4+\lambda_6\ge x$. Then the $h$-vector of $N^*$ is a pure O-sequence. Condition (C) holds if $L_0$ has at least two doubles. $L_0$ need not have maximum mass.
*Corollary F6.1 (parabolas).* Let $q\ge7$ be odd and $X=\{(t,t^2)\}\subset\mathrm{AG}(2,q)$. Let $L_0$ be the set of the $q$ finite slopes, with $u_0\ge2$ slopes as units. The other $a_0=q-u_0\ge3$ slopes and the points of $X$ are doubles. Then Stanley's conjecture holds.
*Lemma N.* Suppose every class $p$ has two lines with $w(L)-a_p\ge4$, $b'<0$, and both weights occur. Then Theorem I (W25) does not apply, with any base or any order. Neither do U, U4, D and D6.
- Proof type: by hand. Control of F6: 14,596 ideals, all correct.
- AI review: "Teorema F6: probado". "Corolario F6.1: probado salvo detalles (obs. 13: novedad sólo desde $q=9$; corregido)". "Lema N: probado salvo detalles (obs. 15; corregido)". "Condición (C) de F6: no necesaria en todo lo probado (obs. 11)" ([INFORME.md](revision/continuacion/dprima-grueso/INFORME.md), §1).
- Source: [dprima-grueso/RESULTADO.md](avances-2026-11-28/dprima-grueso/RESULTADO.md), §6.
- Note: the review found $q=7$ already covered by [SEIS_EXTERIORES_COMUNES.md](continuacion-ponderada/local/SEIS_EXTERIORES_COMUNES.md) and [OCHO_EXTERIORES_COMUNES.md](continuacion-ponderada/local/OCHO_EXTERIORES_COMUNES.md). It covers every instance of F6 with $x\le8$. The reviewer found no earlier cover for $q\ge9$. The reviewer did not read every file of `continuacion-ponderada`. Novelty is not established.

**W31 (Theorem 9.1 as a criterion, and inequalities D1 to D5).** *Theorem 9.1.* Let weights lie in $\{1,2\}$ with at least one unit, all units on $L_0$, and every line through a unit other than $L_0$ of mass at most 5. Let $S'$ be the simple space of the doubles and run a dilated D′ on $S'$ with main line $L_0'=L_0-U$. Let $r_j$ be the number of units at the end of thin floor $j$ ($r_0=\infty$), $u_0$ the number of units and $E$ the number of secants $\{u,y,y'\}$ through units. If $\sum_j\min(r_j,r_{j-1},u_0)\ge E$, the stated list is an all-thick PVE that realizes $H_N$.
*D1 to D5.* With $k=n-K$, $h=\lfloor k/2\rfloor$, $J=\max_{L\ne L_0}w_L-2$, and $\beta_i,R_i,\beta^T_i,R^T_i$ as in the source: D1: $J\le k$. D2: $R_i-k\le2\binom{\beta_i}2-(i-1)\beta_i$. D3: $R^T_i-h\le\binom{\beta^T_i}2-\lceil((i-1)\beta^T_i-(k\bmod2))/2\rceil$. D4: $b+1\ge$ the number of classes. D5: $b\ge(|L_0|-1)(|L_1|-1)+1$ for every secondary line $L_1$.
*False analogues.* The thick analogues $\Lambda_3\ge\lfloor h/2\rfloor+\binom{J_T}2+J_T$ and $\Lambda_3\ge h$ of inequality (2) fail (2 and 25 failures in the catalogue; witness 379 of the 9-point catalogue).
- Proof type: by hand. Control of 9.1: 2,593 of 2,593 ideals correct. D1 to D5: 0 failures in 217,157 catalogue instances and 3,999 random ones.
- AI review: "Teorema 9.1: probado como criterio; su condición se calcula caso por caso (obs. 17 a 19)". "Desigualdades D1 a D5: probado". "Análogos gruesos de (2) falsos: probado (testigo reproducido)". The reviewer found no proof that the criterion always holds: for an arbitrary fine PVE of $S'$ it held in 4,396 of 6,000 cases.
- Source: [dprima-grueso/RESULTADO.md](avances-2026-11-28/dprima-grueso/RESULTADO.md), §9.

**W32 (Lemma σ0, of m-arriba).** Let $U_e$, the set of units off $L_0$, have even size. Then $\sigma=0$ if and only if either all units lie on $L_0$, or all units lie on one line $L_1\ne L_0$.
- Proof type: by hand. Control: 2,270,304 cases, 0 failures.
- AI review: "Lema σ0: Probado" ([INFORME.md](revision/continuacion/m-arriba/INFORME.md), §0). The reviewer reproduced the 2,270,304 cases and added PG(2,2), PG(2,3) exhaustively and PG(2,5), PG(2,7) at random.
- Source: [m-arriba/RESULTADO.md](avances-2026-11-28/m-arriba/RESULTADO.md), §2.

**W33 (Theorem P of m-arriba, systems of beam clues).** Let all units lie on $L_0$, with $u_0\ge1$. A *system of clues* is a set of chains (normal ones and $u_0$ clue chains) with conditions (P1) to (P3) on sums per level and on rows of the board. A system of clues gives an all-thick PVE that ends in $L_0$ and realizes $H_N$. Then the $h$-vector of $N^*$ is a pure O-sequence.
- Proof type: by hand. Control: every stack found passed the verifier.
- AI review: "Teorema P: Probado. Una precisión de redacción en (P3), ya corregida" ([INFORME.md](revision/continuacion/m-arriba/INFORME.md), §0 and obs. 2). (P3) only guarantees two parts per floor.
- Source: [m-arriba/RESULTADO.md](avances-2026-11-28/m-arriba/RESULTADO.md), §3.
- Note: this "Theorem P" differs from the wall conjecture (Conjecture P) and from Lemma P (W23, W29).

**W34 (Theorem H of m-arriba and Corollaries H.1 and H.2).** *Theorem H.* Let all units lie on $L_0$ with $u_0\ge1$. Let $Z$, $J_E$, $\delta$, $|\mathcal E|$ and $x$ be as in the source. Suppose (H1) $a_0\ge J_E+1+\delta$; (H2) $|\mathcal E|\ge\lfloor x/2\rfloor+\binom Z2+Z$; (H3) $x\ge Z+1$. Then Algorithm H builds a system of clues, and $h$ is a pure O-sequence. $L_0$ need not have maximum mass.
*Corollary H.1.* If $a_0\ge Z+1$ and $x\ge Z(J_E+1)$, Stanley's conjecture holds for $N^*$. It is an infinite family with masses of 7 or more.
*Corollary H.2.* Let $N_0=N-U_e$ have an all-thick PVE ending in $L_0$. Let $z_1,\dots,z_r$ order $U_e$ so that for $i<r$ every line through $z_i$ in $N-\{z_1,\dots,z_{i-1}\}$ has mass at most 3, and every line through $z_r$ in $N_0\cup\{z_r\}$ has mass at most 4. Then a PVE with $r$ thin floors below and $x$ thick floors above realizes $H_N$.
- Proof type: by hand. Control: 1,824 instances with the hypotheses of H, 0 failures. H.2: 793 stacks built, 793 correct.
- AI review: "Teorema H: Probado"; "Corolario H.1 y familia de ejemplo: Probado"; "Corolario H.2: Probado" ([INFORME.md](revision/continuacion/m-arriba/INFORME.md), §0). Reviewer control: 8,224 instances with the hypotheses, 0 failures; H.2: 1,500 of 1,500. Without (H2) Algorithm H fails in 2 of 1,899 instances, so (H2) or a similar bound is needed for the algorithm.
- Source: [m-arriba/RESULTADO.md](avances-2026-11-28/m-arriba/RESULTADO.md), §4–6.
- Note: this "Theorem H" differs from statement H of the heavy-point notes (W23). Algorithm H is not universal: 49 failures in 4,546 catalogue instances.

### (h) dprima-grueso, third round (tails of D′ and virtual units)

Source: [dprima-grueso/RESULTADO.md](avances-2026-11-28/dprima-grueso/RESULTADO.md), §10. Review: [INFORME.md](revision/continuacion/dprima-grueso-2/INFORME.md). No human review.
*Setting.* The hypotheses of Theorem 9.1 (W31): weights in $\{1,2\}$, at least one unit, all units on $L_0$, every line through a unit other than $L_0$ of mass at most 5. $U$ is the set of units, $u_0=|U|$, $a_0=|L_0-U|$.
$S'$ is the simple space of the doubles, $L_0'=L_0-U$, $K'=|L_0'|$, $X$ the points off $L_0$, $x=|X|$. $E$ counts the secants $\{u,y,y'\}$ (lines of mass 5 through a unit).
D′ is run on $S'$ with the ordering rules of Theorem 9.1. $U_j$ is the number of units of thin floor $j$, $r_j$ its *tail* (the final units), $r_0=\infty$. The *tail condition* of Theorem 9.1 is $\sum_j\min(r_j,r_{j-1},u_0)\ge E$.
*Even lines* are the lines of $N$ without units, other than $L_0$.

**W35 (Proposition 10.1).** Under the hypotheses of Theorem 9.1, put $B=\sum_{i=0}^{x-1}\min(u_0,i)$ and $C=u_0\lfloor x/2\rfloor$. Let $b^2_{\rm ext}$ count the 2-point lines of $S'$ that miss $L_0'$. Then $E\le\min(B,C,b^2_{\rm ext})$.
- Proof type: by hand.
- Status: AI-reviewed: proved.
- AI review: "probado". Control: 0 failures in 435,181 catalogue spaces (5 to 10 points) and 10,000 random ones.
- Source: §10.1.

**W36 (Lemma 10.4 and Theorem 10.5).** *Ordering rule (§10.3):* the initial bricks are ordered by decreasing first label, stably. Let $n_j$ count the labels equal to $j$, labels of level one counted twice.
*Lemma 10.4.* (1) $U_j=K'+x-j-\sum_{i\ge j}n_i$, so $U_{j+1}=U_j-1+n_j$. (4) If all labels smaller than $x$ are distinct, there are no middle units, $r_j=U_j$, and $r_{j+1}-r_j\in\{-1,0,1\}$. (Items (2) and (3) describe which bricks dissolve and when a middle unit appears; see the source.)
*Theorem 10.5.* Assume the hypotheses of Theorem 9.1, the ordering rule, and that the labels smaller than $x$ are distinct. If $u_0\ge\max_j\min(r_j,r_{j-1})$, the tail condition holds. Hence the conclusion of Theorem 9.1 holds.
- Proof type: by hand. Control: 550 ideals correct against $h$.
- Status: AI-reviewed: proved (Theorem 10.5: its two hypotheses on D′ are checked per case).
- AI review: Lemma 10.4 "probado". Theorem 10.5 "probado; su hipótesis $u_0\ge\max_j\min(r_j,r_{j-1})$ y la de etiquetas se calculan caso por caso" (both hypotheses are checked by running D′).
- Source: §10.3.
- Note: Theorem 10.5′ of `colas` (W41) removes both hypotheses on D′.

**W37 (Theorem 10.7, criterion G0-C: virtual units).** *Construction.* Units on $L_0$, lines through units of mass at most 5, $x\ge2$. Put $t=\lfloor u_0/2\rfloor$ and $\varepsilon=u_0-2t$.
$S^\circ$ is $S'$ plus $t$ virtual points $v_1,\dots,v_t$ on $L_0'$. Its new lines are $L_0^\circ=L_0'\cup\{v_i\}$ and the pairs $\{v_i,y\}$, $y\in X$. Assume $L_0^\circ$ is a line of maximum size in $S^\circ$, that is, every line of $S'$ has at most $a_0+t$ points.
Run D′ on $S^\circ$ with the ordering rules. Let $r^\circ_j$ be the tail of floor $j$ and $v_j=\min(r^\circ_j,r^\circ_{j-1})$. Put $Z=E+tx$.
*Theorem 10.7.* Suppose integers $c_j\le v_j$ with $\sum_jc_j=Z$ and $s_j\le\lfloor(2c_j+\varepsilon)/3\rfloor$ with $\sum_js_j=E$ exist. Then the following list is an all-thick PVE that realizes $H_N$: thick floor $j$ is the dilation of thin floor $j$ without its last $c_j$ units, followed by a block of total $2c_j+\varepsilon$ made of $s_j$ threes and $2c_j+\varepsilon-3s_j$ ones.
For $u_0=1$ it contains Theorem 9.1 (take $c_j=s_j$).
- Proof type: by hand. Control (author): 35,200 of 35,200 ideals correct.
- Status: AI-reviewed: correct as a criterion (needs a per-case computation).
- AI review: "probado como criterio, salvo detalles (obs. 14 a 16; corregidos)". The missing detail (each floor has two parts) was added to the source. The existence of $c_j,s_j$ is computed by running D′ on $S^\circ$. Reviewer control: 34,157 catalogue instances and 7,903 random ones, all correct; the criterion held in all of them.
- Source: §10.4.

**W38 (Theorem 10.8).** Assume the hypotheses of the construction of §10.4 (W37) and $u_0\ge6$. Assume at least $x-1$ even lines. Assume that D′ on $S^\circ$ has distinct labels smaller than $x$. Then $c_j$ and $s_j$ as in W37 exist, and the conclusion of Theorem 10.7 holds.
- Proof type: by hand. Control: 230 of 230 ideals correct.
- Status: AI-reviewed: proved (the label hypothesis is checked per case).
- AI review: "probado; la hipótesis de etiquetas distintas se calcula caso por caso".
- Source: §10.5.
- Note: `colas` (W42) replaces the label hypothesis by a count of even lines and lowers $u_0\ge6$ to $u_0\ge2$. With the ordering rules of this note and only $x-1$ even lines, dropping the label hypothesis is false (§2, "Conjectures refuted on 29 November").

Refuted in this round (details in §2): Conjecture 10.2, Lemma 10.6, and the claim that the tail condition of Theorem 9.1 always holds.

### (i) colas: the correct bound for the tails of D′

Source: [colas/RESULTADO.md](avances-2026-11-29/colas/RESULTADO.md). Review: [INFORME.md](revision/continuacion/colas-29/INFORME.md). No human review.
*Setting (§1).* $S$ is a simple linear space of rank 3, $L_0$ a line of maximum size $K$, $x$ the number of points off $L_0$. A secondary line is a line $L\ne L_0$, $m_L=|L|-1$, $J=\max_Lm_L-1$ ($J=0$ if all secondary lines have two points). $b$ counts the secondary lines, $b_{\rm ext}$ those missing $L_0$, $b_{\rm mid}=b-b_{\rm ext}$.
D′ is the algorithm of [informe.md](continuacion-2026-11-27/informe.md), §2, on a board with $K$ rows of length $x$ and one row of each length $1,\dots,x-1$. A *final free row* is a row with no label when D′ ends.
$\varphi_j$ counts the final free rows of length $\ge j$, $F=\sum_j\varphi_j$, and $\Lambda(u)=\sum_{j=1}^x\min(\varphi_j,u)$ (the total length of the $u$ longest final free rows).
The *waste* of a row with a label is its length minus its label. $\Omega$ is the total waste (the source writes $W$).
Floors are built by [informe.md](continuacion-2026-11-27/informe.md), §4, with two rules: (O1) on floor 1 the bricks come first and the units after; (O2) a step without losers removes a unit that is not in the final tail, if one exists.
$U_j$, $r_j$, $\mathrm{mid}_j=U_j-r_j$ are the units, the tail and the middle units of floor $j$; $n_j$ counts the labels equal to $j$; $v_j=\min(r_j,r_{j-1})$ with $r_0=\infty$; $A(u_0)=\sum_j\min(v_j,u_0)$. The *loss* is $\sum_j(U_j-v_j)$.
The results hold for any initial order of the bricks.

**W39 (Proposition 1 and Theorem A).** Run D′ to the end and build the floors with (O1) and (O2).
*Proposition 1.* $\text{loss}=\sum_{j=1}^{x-1}(\mathrm{mid}_j+n_j-1)^+$.
*Theorem A.* (1) $r_j\ge\varphi_j$ and $\mathrm{mid}_j\le\omega_j$ for every floor $j$, where $\omega_j$ counts the rows with a label $<j$ and length $\ge j$. (2) $\min(r_j,r_{j-1})\ge\varphi_j$. (3) $A(u_0)\ge\Lambda(u_0)$ for all $u_0\ge1$. (4) $\sum_j\min(r_j,r_{j-1})\ge F=b-\Omega$, that is, loss $\le\Omega$.
- Proof type: by hand. It uses only a finished run of D′ and (O1), (O2), not the geometry. Without (O2), (1) is false.
- Status: AI-reviewed: proved.
- AI review: Proposition 1 "probado"; Theorem A "probado". The reviewer confirmed that without (O2) the inequality $r_j\ge\varphi_j$ fails (15,751 of 30,504 runs).
- Source: §3 and §4.

**W40 (Proposition 3, Corollaries 4 and 5).** *Proposition 3.* In every finished run of D′, $\Omega\le\lfloor x/2\rfloor+\binom{J+1}2$. If there are at most $J$ reserves, $\Omega\le\lfloor x/2\rfloor+\binom J2$. If $J=0$, $\Omega=0$.
*Corollary 4.* For every $u_0\ge1$: (1) $\Lambda(u_0)\le A(u_0)\le\Lambda(u_0)+\Omega$. (2) If $g\le x$ is an integer with $\binom{g+1}2\le F$, then $A(u_0)\ge\sum_{i=0}^{u_0-1}(g-i)^+$. (3) One may take $F\ge b-\lfloor x/2\rfloor-\binom{J+1}2$.
*Corollary 5.* The loss is at most $\lfloor x/2\rfloor+\binom{J+1}2$. If $\binom{J+1}2\le\lceil x/2\rceil-1$, the loss is at most $x-1$ (Conjecture 10.9 holds there). This covers the projective planes of order $q\ge2$.
- Proof type: by hand.
- Status: AI-reviewed: proved.
- AI review: Proposition 3, Corollary 4 and Corollary 5: "probado".
- Source: §5 and §6.
- Note: $\Omega\le\lfloor x/2\rfloor+\binom J2$ without the reserve hypothesis is evidence only in real spaces (174,836 reviewer cases, 0 violations). It is false for purely numerical data.

*Setting for W41 to W43 (§8).* Weights in $\{1,2\}$. (H1): the units form a set $U\ne\emptyset$ inside a line $L_0$, $u_0=|U|$, every line through a unit other than $L_0$ has mass at most 5, and $x=|X|\ge2$ for the set $X$ of points off $L_0$.
$S'$ is the simple space of the doubles, $a_0=|L_0-U|$, $E$ counts the secants of mass 5. Here $J$ is the maximum of $|T|-2$ over the lines $T\ne L_0-U$ of $S'$.
$N_{\rm par}$ counts the lines of $N$ without units, other than $L_0$. G0 is the conjecture of §2 (an all-thick PVE exists when $H$ is even and $\sigma=0$).

**W41 (Theorem 10.5′).** Assume (H1), $a_0\ge2$ and $a_0\ge J+2$ (the hypotheses of Theorem 9.1). Run D′ on $S'$ and let $r_1$ be the tail of the first floor. If $u_0\ge r_1$, then $\sum_j\min(r_j,r_{j-1},u_0)\ge b_{\rm ext}+1>E$, and the conclusion of Theorem 9.1 holds. In particular $u_0\ge a_0+x-1$ suffices.
- Proof type: by hand. No hypothesis on the labels of D′.
- Status: AI-reviewed: proved.
- AI review: "probado".
- Source: §8.1.

**W42 (Theorem C: Theorems 10.7 and 10.8 without hypotheses on D′).** Let $u_0\ge2$, $t=\lfloor u_0/2\rfloor$, and $S^\circ$ as in W37. Put $\delta=(E-(u_0-2)x)^+$; $\delta=0$ if $u_0\ge4$. Assume (H1) and:
(H3) $a_0+t\ge J+2$ and $a_0+t\ge2$ ($L_0^\circ$ is maximal in $S^\circ$);
(H4) $N_{\rm par}\ge\lfloor x/2\rfloor+\binom{J+1}2+\delta$; if $J=0$, $N_{\rm par}\ge\delta$ suffices.
Then $N$ has an all-thick PVE that realizes $H_N$. It is the stack of Theorem 10.7 with $c_j\le\varphi^\circ_j$, where $\varphi^\circ_j$ counts the final free rows of D′ on $S^\circ$ (literal variant of D′).
- Proof type: by hand. Control (author): 16,186 of 16,186 ideals correct.
- Status: AI-reviewed: proved.
- AI review: "probado". Reviewer controls: about 23,000 instances, all ideals correct. With $u_0\in\{2,3\}$ and $a_0=1$, $L_0$ need not have maximum mass in $N$; the statement does not claim it.
- Source: §8.2.

**W43 (Corollary C1).** Assume (H1). G0 holds for $N$ in each case: $u_0\ge4$ and $a_0\ge J+1$, with $a_0\ge1$; $u_0=3$ and $a_0\ge2J+3$; $u_0=2$ and $a_0\ge3J+4$. In particular the hypotheses of Theorem 9.1 together with $u_0\ge4$ give G0.
- Proof type: by hand (Lemma 7 of the source gives (H4)).
- Status: AI-reviewed: proved.
- AI review: "probado (detalle menor fuera del enunciado: obs. 10)". In the three cases $L_0$ has maximum mass in $N$, so G0 holds with a terminal line of maximum mass. The detail: the source's remark "if $x=1$, Theorem 9.1 suffices" fails for $a_0=1$; (H1) already asks $x\ge2$.
- Source: §8.2.

Refuted in this round (details in §2): Conjecture 10.2 (two more counterexamples), Conjecture 10.9, Theorem 10.8 without the label hypothesis (with the ordering rules of `dprima-grueso`, and with any order). Also false: the tail criterion of Theorem 9.1 with $u_0=1$ (an $N$ of mass 243), and the criterion of Theorem 10.7 with only (H1) and (H3) (an $N$ of mass 216, any order).

### (j) m-arriba, second round (bicolour chains with sand)

Source: [m-arriba/RESULTADO.md](avances-2026-11-28/m-arriba/RESULTADO.md), §10 to §16. Review: [INFORME.md](revision/continuacion/m-arriba-2/INFORME.md). No human review.
*Setting (§10.1).* Weights in $\{1,2\}$. $L_0$ is the terminal line, of mass $K$. Assume $H=n-K=2x$ and $\sigma=0$; by Lemma σ0 (W32) the units are collinear, not necessarily on $L_0$.
A secondary line is *odd* if its mass $w$ is odd and *even* otherwise. An odd line with $w=2m+1\ge3$ asks the thick parts $2m-1,\dots,3,1$; an even line with $w=2m+2\ge4$ asks $2m,\dots,4,2$. In both cases $m_L=m$.
$b_O$ counts the odd lines of mass $\ge3$ and $b_E$ the even lines of mass $\ge4$. $R^O_c=\sum_{L\text{ odd}}(m_L-c)^+$ and $R^E_c=\sum_{L\text{ even}}(m_L-c)^+$ for $c\ge1$.
Since $\sigma=0$, the area identity (A) holds: $\sum_{s=1}^x(n-2s)=\sum_{L\text{ odd}}m_L^2+\sum_{L\text{ even}}m_L(m_L+1)$.
A *chain* is a list $x\ge\ell_1\ge\dots\ge\ell_r\ge1$ whose consecutive labels differ unless both equal $x$. On floor $s$ it has $j(s)=\#\{c:\ell_c\ge s\}$ live labels. A live odd chain gives a brick of size $2j(s)+1$; a live even chain gives a brick of size $2j(s)+2$.
A *bicolour system* is a family of odd chains and a family of even chains with:
(B1) for each $c\ge1$, the labels $\ell_c$ of the odd chains sum to $R^O_c$ and those of the even chains to $R^E_c$;
(B2) on each floor $s$ the live bricks sum to at most $n-2s$; the rest $A_s$ is the *sand*;
(B3) with $\epsilon=1$ if $A_1$ is odd and $0$ otherwise, $D_O=\sum_{\text{odd chains}}(x-\ell_1)$, and $n_E$ the number of even chains with $\ell_1<x$: $\epsilon x+D_O\le b_O$ and $n_E\le b_E$;
(B4) $K\ge3$, and no floor consists of a single brick without sand.

**W44 (Theorem P″).** Under the setting above, a bicolour system gives a PVE with $x$ thick floors that ends with total $K$ and realizes $H_N$. Hence the $h$-vector of $N^*$ is a pure O-sequence.
- Proof type: by hand (zone lemma, pockets of sand, Lemma 1 of PROPUESTA.md).
- Status: AI-reviewed: proved.
- AI review: "Probado. No hallé huecos. Control propio: 45.553 sistemas, cero fallas." Detail: the statement does not repeat $H=2x$ and (A); the proof uses them in step 4. This is wording.
- Source: §10.2 and §10.3. The two counterexamples to systems of clues (including the P↑ counterexample) receive bicolour systems (§10.4; reviewer: "Probado").

**W45 (Theorem Q: M↑ with $\sigma>0$).** $L_0$ has maximum mass and the units are arbitrary. M↑ puts $f$ thin floors at the bottom and $x=(H-f)/2$ thick floors on top: $f=1$ if $H$ is odd, $f=2$ if $H$ is even and $\sigma>0$.
$T=\sum_L\tau(w_L)$ (as in W28) and $A_T=\sum_{s=1}^x(n-f-2s)$. A *thin sand floor* has only parts 1, 2 and 3; with two thin floors, the lower has only parts 1 and 2. Let $x_1,x_2,x_3$ count those parts in total. Assume:
(Q1) the thin floors sum to $n-1$ (and $n-2$ for the second); (Q2) $x_3\le b_E$ and $x_2\le b_O+x_3$; (Q3) $x_2+x_3=T-A_T$;
(Q4) a bicolour system exists for the thick floors: (B1) with the same $R^O_c,R^E_c$, (B2) with totals $n-f-2s$, and (B3), (B4) with $b_O'=b_O-x_2+x_3$ and $b_E'=b_E-x_3$ in place of $b_O,b_E$.
Then the list of floors is a PVE with the pattern of M↑ and realizes $H_N$.
- Proof type: by hand.
- Status: AI-reviewed: proved.
- AI review: "Probado. Control propio: 41.091 pilas, cero fallas."
- Source: §12.1.
- Note: the existence of the thin floors and of the bicolour system is not proved in general. The author's explicit recipes are evidence (all 5,985 catalogue profiles of up to 9 points and 15,119 of 10 points received a verified stack). The reviewer confirmed this on samples of 2,900 and 3,300 profiles.

**W46 (Proposition 15.1).** All units lie on $L_0$ and $L_0$ has maximum mass. The even process of the bicolour D′ (§11.1), run before the odd one, terminates. Its chains satisfy (B1) for the even colour, and each label has its own rows.
- Proof type: by hand. It reduces the even process to the thin D′ of the even sub-profile and uses Proposition V1.1 of `dos-capas` (W68) and Lemma 9.2′ of `pesos-uno-y-dos`.
- Status: AI-reviewed: proved up to minor details.
- AI review: "Probado salvo un detalle. La prueba cubre el D′ con recorte. El texto la enuncia para `bicolor.py`, sin recorte." The reviewer's fix: define the bicolour D′ with trimming of null final levels. Lemma 9.2′ already has the verdict "probado" ([INFORME.md](revision/continuacion/avances-2/INFORME.md), obs. 16).
- Source: §15.2.

**W47 (Lemma of arrays and Lemma R).** All units lie on $L_0$; maximum mass is not required.
*Lemma of arrays.* A bicolour system without (B3) and (B4) is equivalent to two integer arrays $a^O_c(s),a^E_c(s)\ge0$ ($c\ge1$, $1\le s\le x$) with: (M1) $a_c(s)\ge a_c(s+1)$; (M2) $a_c(s+1)\ge a_{c+1}(s)$ for $s<x$, and $a_c(x)\ge a_{c+1}(x)$; (M3) $\sum_sa^O_c(s)=R^O_c$ and $\sum_sa^E_c(s)=R^E_c$; (M4) $\sum_c2a^E_c(s)+2a^E_1(s)+\sum_c2a^O_c(s)+a^O_1(s)\le n-2s$.
*Lemma R.* The system (M1) to (M4) always has a real (fractional) solution.
- Proof type: by hand (average of the real stacks over all orders of $X$; hypergeometric argument).
- Status: AI-reviewed: proved.
- AI review: "Lema R: Probado. Rehíce la prueba. Control exacto: 4.328 instancias, cero fallas." The lemma gives only a fractional array, not chains.
- Source: §16.
- Note: Conjecture B of m-arriba asks for an integer solution produced by the bicolour D′. It is false as written (W95); the corrected Conjecture B\* stays open (§2).

### (k) rayos: one heavy point on the final line (ray board and transversal pasting)

Source: [rayos/RESULTADO.md](avances-2026-11-29/rayos/RESULTADO.md). Reviews: [INFORME_parte1.md](revision/continuacion/rayos-29/INFORME_parte1.md) (§1 to §8) and [INFORME_parte2.md](revision/continuacion/rayos-29/INFORME_parte2.md) (§9 to §12). No human review.
*Setting (§1).* $N$ is a simple linear space of rank 3 with $m$ points, $p$ a point, $W=m-1$ (here $W$ is a number of points). $N(a)$ has weight $a\ge1$ at $p$ and 1 elsewhere; $n=W+a$.
*Rays* are the lines through $p$, with sizes without $p$ $g_1\ge\dots\ge g_t$, $t\ge2$. *Exteriors* are the lines avoiding $p$, two-point lines included; there are $e$ of them, of maximum size $H$.
$b_\mu$ counts the exteriors of size $>\mu$, and $E_i=\sum_{\rm ext}(\ell-1-i)^+$. A *fine stack* is a PVE with all thicknesses 1 (W-notation of §0).
For a final ray $L$ put $r=g_L$ and $k=W-r$.
*Tower.* A sequence $j_1,\dots,j_k\ge0$ whose multiset is $\biguplus_{i\ne L}\{0,1,\dots,g_i-1\}$. Its capacities are $H_s=W-s-j_s$.
*Wall.* Compositions $\omega_1,\dots,\omega_k$ with (P1) $\omega_s$ sums to $H_s\ge1$; (P2) each partial sum of $\omega_{s+1}$, total included, is a partial sum of $\omega_s$ or one of them minus one (totals included); (P3) for each $\mu\ge2$ the parts of size $\mu$ in all $\omega_s$ are exactly $b_\mu$.
A *two-sided wall* is a pair of lists with masses $x_s+\rho_s=H_s$, each satisfying (P2), with (P3) counted on both together. A *board* for $(N,p,L)$ is a tower with a wall (one- or two-sided).

**W48 (Theorems 1 and 2, Corollary 2.1: the weight does not matter).** *Theorem 1.* Given a board for $(N,p,L)$ and $a\ge1$, put $\pi_s=(\omega^I_s,\ a+j_s,\ \overline{\omega^D_s})$ (the bar reverses the order). Then $(\pi_s)$ is a fine stack of $N(a)$ whose ideal has Hilbert function $h(N(a)^*)$. So $h(N(a)^*)$ is a pure O-sequence for all $a\ge1$.
*Theorem 2.* Let $a\ge W$. Every fine stack of $N(a)$ with final mass $a+g_L$ and Hilbert function $h(N(a)^*)$ has the form of Theorem 1: a tower and a two-sided wall for $(N,p,L)$.
*Corollary 2.1.* For $(N,p,L)$ these are equivalent: (1) a board exists; (2) $N(a)$ has a fine stack with final line $L$ and Hilbert function $h$ for all $a\ge1$; (3) the same for some $a\ge W$.
- Proof type: by hand (Lemma 0: balance (N) for fine stacks, own proof).
- Status: AI-reviewed: proved.
- AI review: Lemma 0, Theorems 1 and 2: "probado". Corollary 2.1: "probado como está escrito; la lectura 'sin tablero no hay pila fina para $a\ge W$' es incompleta (D2, D7)".
- Source: §2 to §4.
- **Reviewer observation D7 (virtual towers).** For $a\ge W$ there are fine stacks whose final mass $a+g$ is not $a$ plus the size of any ray. Example: 5 points, long lines $\{0,3,4\}$ and $\{1,2,4\}$, $p=4$, $g=(2,2)$; the stack $((1,1,a+1),(1,a+1),(1,a))$ is fine with Hilbert function $h(N(a)^*)$ for all $a$ (checked for $a=1,\dots,7$).
  Such stacks are a tower with multiset $\biguplus_{\text{all rays}}\{0,\dots,g_i-1\}$ minus $\{0,\dots,g-1\}$, $1\le g\le\max_ig_i$, plus a two-sided wall; Theorem 1 holds for them. So the weight-free problem is the board problem for $(N,p,g)$ with $1\le g\le g_{\max}$, not only $g=g_L$. The reviewer does not know a case with a virtual board and no real board.
- Note: Theorem 2 fails for $a=W-1$ (reviewer D1: 23 non-board stacks for $m\le7$). This is a remark on scope, not an error.

**W49 (Theorem 3, weight one).** $(N,p,L)$ has a one-sided board if and only if the simple space $N$ has a fine stack with $k=W-g_L$ floors and Hilbert function $h(N^*)$ in which, for each $c\ge1$, exactly $\#\{i\ne L:g_i>c\}$ floors have last part of size $c+1$.
- Proof type: by hand.
- Status: AI-reviewed: proved.
- AI review: "probado"; enumeration for $m\le7$: 5,417 stacks, no discrepancy.
- Source: §5.

**W50 (Theorem 10 and Corollary 12, sparse criterion).** Let $L$ be a largest ray ($g_L\ge g_i$ for all $i$), $g_2=\max_{i\ne L}g_i$ and $J=H-2$. If
$$e\ \ge\ \lfloor k/2\rfloor+\tbinom J2+J\,g_2,\tag{B}$$
then $h(N(a)^*)$ is a pure O-sequence for all $a\ge1$. *Corollary 12.* (B) holds, with $L$ a largest ray, whenever $W\ge3H(H-1)$.
- Proof type: by hand (algorithm T, a D′ on a board with holes; Lemmas 4 to 8, Proposition 9).
- Status: AI-reviewed: proved.
- AI review: Theorem 10 and Corollary 12: "probado". Lemmas 7 and 8: "probado salvo detalles de redacción". The remark "the forced chain has zero waste" is imprecise and unused (D5).
- Source: §6 to §8.
- Note: this reproves, with all steps, the claim of [TABLERO_DE_RAYOS.md](continuacion-ponderada/raiz/TABLERO_DE_RAYOS.md), which used $Jh$ in place of $Jg_2$. (B) fails in dense spaces: in a projective plane of order $q$ it asks about $2q^2$ while $e=q^2$.

*Setting for W51 to W54.* $Q=N\setminus p$, not collinear. $L_0$ is a line of $Q$ with $K$ points, $k_Q=W-K$, $R_i=\sum_{M\ne L_0}(|M|-1-i)^+$ over the lines $M$ of $Q$, $c_i=\min(k_Q,R_i)$ and $\lambda_s=1+\#\{i\ge1:c_i\ge s\}$.
For a final ray $f$, $T$ is the set of other rays and $k_T=W-g_f$. A *$T$-tower* is a sequence $j_1,\dots,j_{k_T}$ with multiset $\biguplus_{i\in T}\{0,\dots,g_i-1\}$, $j_{s+1}\ge j_s-1$ and $j_{k_T}=0$.
A *corner* is a position $s$ with $s=k_T$ or $j_{s+1}\ge j_s$; it is *defective* if $j_s>0$. $z_u=\sum_{i\in T}(g_i-u)^+$, $n_c=\#\{i\in T:g_i\ge c\}$.

**W51 (Theorem 17, transversal pasting, and Corollaries 18 and 19).** *Theorem 17.* Let $L_0$ be a line of maximum size of $Q$. Let $f$ be a ray with $g_f\le K$ and $(j_s)$ a $T$-tower. Suppose (D) $j_s\le\lambda_s$ for $1\le s\le k_Q$, and (E) every defective corner $s$ has $j_s\ge2$, $s\le k_Q$ and $j_s=\lambda_s$. Then $h(N(a)^*)$ is a pure O-sequence for all $a\ge1$.
*Corollary 18.* Suppose $g_1\ge H\ge3$. Let $T$ be the rays other than the largest and $k=W-g_1$. If for each $1\le i\le H-3$
$$E_i\ge(i+1)(n_{i+2}-1)\quad\text{or}\quad z_{i+1}+E_i\ge k,\tag{♣}$$
then $h(N(a)^*)$ is a pure O-sequence for all $a\ge1$.
*Corollary 19.* Suppose $H\ge g_1$ and $H\ge3$. Let $M_0$ be an exterior with $H$ points, $H_2$ the largest size of the other exteriors, $E'_i=\sum_{{\rm ext}\ne M_0}(\ell-1-i)^+$. Let $f$ be a ray, $\theta\ge\max(2,H_2-1,g_f-1)$, $T$ the other rays, $k=W-H$ and $R_i=z_{i+1}+(g_f-1-i)^++E'_i$. If for each $1\le i\le\theta-2$
$$(g_f-1-i)^++E'_i\ge(i+1)(n_{i+2}-1)\quad\text{or}\quad R_i\ge k,\tag{♠}$$
then $h(N(a)^*)$ is a pure O-sequence for all $a\ge1$.
*Consequence.* Every transversal design $TD(t,g)$ through $p$ with $3\le t\le g+1$ satisfies (♣) or (♠). This includes every projective plane, desarguesian or not, with one heavy point.
- Proof type: by hand. Theorem 17 uses Theorem A of [informe.md](continuacion-2026-11-27/informe.md) (the D′ stack of $Q$) and a sideways pasting lemma (Lemma 14).
- Status: AI-reviewed: proved.
- AI review: Lemmas 13 to 16, Theorem 17, Corollaries 18 and 19: "probado". Theorem 17 "depende del Teorema A de `C27`". (D) and (E) are sufficient, not necessary.
- Source: §9 and §10.

**W52 (Corollary 20 and the computation up to 10 points).** *Corollary 20.* If every line avoiding $p$ has at most 3 points, $h(N(a)^*)$ is a pure O-sequence for all $a\ge1$.
*Computation.* Every pair $(N,p)$ with $N$ simple of rank 3 on at most 10 points and $Q$ not collinear satisfies Corollary 18, 19 or 20. Hence every simple space of rank 3 with at most 10 points satisfies the conjecture with any weight at any one point. Two independent constructions exist: the board (Lemma 4 and Theorem 1) and the pasting (Theorem 17).
- Proof type: Corollary 20 by hand; the rest exhaustive computation over the catalogue (52,489 pairs on 10 points), ideals verified against $h$.
- Status: AI-reviewed: proved.
- AI review: Corollary 20: "probado (el caso $Q$ colineal sale del Teorema 1, ver D1)". Computation: "confirmado", on all 52,489 pairs of 10 points and the full catalogue of 4 to 9 points.
- Source: §10 and §12.
- Note (D1): the source says the collinear case of $Q$ "is known" without reference. The reviewer closes it with Theorem 1: a one-point ray, zero tower and a one-part wall $\omega_s=(W-s)$.

**W53 (Lemma 21 and Corollary 22: any exterior as final line).** *Lemma 21.* Let $L_0$ be any line of $Q$ with $K\ge2$ points, $J_Q=\max_{M\ne L_0}|M|-2$, and $b$ the number of lines of $Q$ other than $L_0$. Suppose (a) $b\ge\lfloor k_Q/2\rfloor+\binom{J_Q}2+J_Q$ and (b) $K\ge J_Q+2$, or $R_{K-1}<k_Q-(J_Q+1-K)$. Then $Q$ has a fine stack of $k_Q$ floors with Hilbert function $H_Q$ whose last part on floor $s$ is $\lambda_s$ if $\lambda_s\ge2$ and at least 1 otherwise.
*Corollary 22.* Let $M_0$ be an exterior with $K$ points satisfying (a) and (b). With $H_2$, $f$ ($g_f\le K$), $\theta$, $T$, $k=W-K$, $E'_i$ and $R_i$ as in Corollary 19, suppose (♠) for $1\le i\le\theta-2$. Then $h(N(a)^*)$ is a pure O-sequence for all $a\ge1$.
- Proof type: by hand.
- Status: AI-reviewed: proved.
- AI review: Lemma 21 and Corollary 22: "probado".
- Source: §10.

**W54 (Theorem 24, Theorem 26 and Corollary 27).** *Theorem 24 (forced chain from a level).* Suppose $g_1\ge H\ge4$. Let $T$ be the rays other than the largest, $k=W-g_1$, $h=\max_Tg_i-1$, $J=H-2$, $t'$ the number of rays of $T$ with at least two points, $1\le q\le J-1$, $\beta_i=b_{i+1}$ and $y=\sum_{i\in T}\min(g_i,q+1)$. Suppose
(R2) some integer $v$ with $1\le v\le\beta_q-y$ satisfies $E_{q+1}-k\le\binom v2-(q+1)v$; (R3) $e+t'\ge\lfloor k/2\rfloor+\binom J2+J\max(h-q,1)$.
Then $h(N(a)^*)$ is a pure O-sequence for all $a\ge1$.
*Theorem 26.* Let $L$ be a largest ray, and $q_1$, $W_1$ the prefix and the waste of the first round of algorithm T. If $q_1=0$, or
$$e\ \ge\ \lfloor k/2\rfloor+\tbinom{q_1}2+q_1(g_2+J-q_1)+W_1,\tag{B′}$$
then $h(N(a)^*)$ is a pure O-sequence for all $a\ge1$.
*Corollary 27.* In Theorem 24, (R3) may be replaced by the first-round condition of Lemma 25 for the remainder; see the source.
- Proof type: by hand ($q_1$ and $W_1$ come from one round of algorithm T, computable by hand).
- Status: AI-reviewed: proved.
- AI review: Theorems 24 and 26: "probado". Lemma 25: "probado salvo detalles de redacción". Corollary 27: "probado (sin ejemplo propio donde aporte)".
- Source: §11.

*Computational finding (§14, union with `pared`).* The author crossed the criteria of this group with those of `pared` (group (q)). With the evaluation made, 2 pairs of $\mathrm{PG}(2,8)$ remain uncovered, of 43 and 48 points. The 43-point pair is the union of six lines of $\mathrm{PG}(2,8)$: three through $p$ and a triangle avoiding $p$.
In both pairs algorithm T terminates and its ideal matches $h$ for $a=1,2$, so the conjecture holds there for all $a$ by Lemma 4 and Theorem 1. This uses the run of algorithm T, not a closed criterion. The searches of orders and towers are not exhaustive, so "the union does not cover" is not a theorem. Update: both pairs now satisfy the closed criterion (B″) (W89).
- Status: AI review pending (§14 is outside both review reports).

### (l) un-punto-pesado-2, third round (towers, slots and bridges)

Source: [un-punto-pesado-2/RESULTADO.md](avances-2026-11-28/un-punto-pesado-2/RESULTADO.md), §9 to §14. Review: [INFORME.md](revision/continuacion/un-punto-3/INFORME.md). No human review.
*Setting.* The notation of Theorem T (W13): a pair $(N,p)$, rays ordered with sizes $g_1,\dots,g_t$, heights $h_j=g_1+\dots+g_{j-1}$, demands $b_w$ (exterior lines with more than $w$ points), $\ell^*$ the largest exterior line. Statement H for $(N,p)$: for every $a\ge1$ the $h$-vector of $N(a)^*$ is a pure O-sequence.
TX, TX′, TP and TL are **criteria**: each says that if an integer program built from the profile of $(N,p)$ has a solution, statement H holds. They prove nothing for a family until the program is solved, case by case. Each solution is a small certificate checkable against $h$.

**W55 (Theorems TX and TX′: compound and sliding slots).** A *compound slot* of type $\kappa$ is a partition $\kappa$ of $u=|\kappa|\le g_j$ living in $u$ contiguous columns of tower $j$. Bottom to top it shows units, then the segments of $\kappa$ during $x$ rows, then one segment of width $u$ during $y$ rows, with $x+y\le h_j$.
*Theorem TX.* Suppose integers $n_{j,\kappa},X_{j,\kappa},Y_{j,\kappa}\ge0$ with $\sum_\kappa|\kappa|n_{j,\kappa}\le g_j$, $X_{j,\kappa}+Y_{j,\kappa}\le h_jn_{j,\kappa}$, and $\sum_{j,\kappa}X_{j,\kappa}\,\mathrm{mult}_w(\kappa)+\sum_{j,|\kappa|=w}Y_{j,\kappa}=b_w$ for all $w\ge2$. Then statement H holds for $(N,p)$.
*Theorem TX′.* Add sliding slots of type $(u,k_0,k_1)$, $u\ge2$, $u>k_0\ge k_1\ge1$: units; the composition $(k,u-k)$ during $r_k\ge1$ rows for $k=k_0,\dots,k_1$; a segment $(u)$ during $y$ rows; at most $h_j$ rows in all. With the corresponding variables and constraints (source, §9.2), if the program has a solution, statement H holds.
- Proof type: by hand (marks pasting, Lemmas 0 and 1 of `un-punto-pesado`), plus a per-case integer program.
- Status: AI-reviewed: correct as a criterion (needs a per-case computation).
- AI review: TX and TX′: "probado, como criterio". The reviewer attacked them with random certificates: no support rule broken, 0 wrong ideals.
- Source: §9.

**W56 (Lemma 10.5: explicit form of condition (★) of Theorem 10.1′).** Theorem 10.1′ of `pesos-uno-y-dos` (see W14) is applied with $S=N$, $x=p$, $S'=Q=N\setminus p$. Let $K'$, $k'=W-K'$, $J$ and $R_l=\sum_{L\ne L_0}(|L|-1-l)^+$ be the D′ data of $Q$. Let $\gamma_1\ge\gamma_2\ge\cdots$ be the non-designated rays, with cuts $c_j=\gamma_1+\dots+\gamma_j$, $c_0=0$.
Then (★) with decreasing order is equivalent to: for each $j\ge1$ with $\gamma_j\ge3$ and $c_{j-1}<\min(k',c_r)$ ($c_r$ the last cut),
$$\gamma_j-2\le J\qquad\text{and}\qquad R_{\gamma_j-2}\ge c_{j-1}+1 .$$
- Proof type: by hand.
- Status: AI-reviewed: proved.
- AI review: "probado". The reviewer adds that it holds for any order, not only the decreasing one; 120,000 random profiles, 0 differences.
- Source: §10.
- Note: (★) fails when the rays are long and the exteriors short, e.g. $TD(t,g)$ with $t<g$ and grids with a point at infinity. Theorem T covers 72 of the 75 measured failures; TP covers the other 3.

**W57 (Theorems TP and TL: bridges between towers).** A *bridge* crosses the border $B$ between tower $j$ and tower $j+1$: of type $(a,c,k_1)$, $1\le a\le g_{j+1}$, $1\le c\le g_j$, $u=a+c$, $k_1\in\{a,a+1\}$, $k_1\le u-1$, it occupies the columns $[B-a,B+c)$. In rows $y<h_j$: units, then $(u)$ during $Y$ rows, then $(k,u-k)$ during $r_k\ge1$ rows for $k=u-1,\dots,k_1$, the last at $y=h_j-1$; then $[B-a,B)$ during the $g_j$ rows $h_j\le y<h_{j+1}$. Each border carries at most one bridge.
*Theorem TP.* Add to the program of TX′ one optional bridge per border (binary $z_{j,\tau}$, integers $Y_{j,\tau},r_{j,\tau,k}$ with $\sum_\tau z_{j,\tau}\le1$, $r_{j,\tau,k}\ge z_{j,\tau}$, $Y_{j,\tau}+\sum_kr_{j,\tau,k}\le h_jz_{j,\tau}$), the ceded widths in both tower bounds, the bridge contributions in the demands $b_w$, and all widths at most $\ell^*-1$. If the program has a solution, statement H holds.
*Theorem TL.* The same with long bridges $(J,s,a,c)$ crossing $s\ge1$ borders (phases in §14 of the source). If the program has a solution, statement H holds.
- Proof type: by hand, plus a per-case integer program.
- Status: AI-reviewed: correct as a criterion (needs a per-case computation).
- AI review: TP: "probado, como criterio; detalles menores (D2)". TL: "probado, como criterio; detalles menores (D3, D4)". Unwritten detail of TL: each crossed tower needs $g_{i+1}\le g_i$; the program imposes it. "With $s=1$ it is TP" is inexact: it is a special case of TP.
- Source: §12 and §14.
- *Coverage (computation).* 10.1′, T and TP cover all measured profiles: 1,020 of the catalogue and 4,139 large spaces (reviewer sample: 30 of 30 and 70 of 70). TL covers the $9\times20$ grid gap (certificate reproduced by the reviewer); $9\times21$ was not reproduced within the reviewer's time limit. For grids with $m\ge10$ the gap is not covered.

### (m) T3 with a free deletion order

Source: [t3/RESULTADO.md](avances-2026-11-29/t3/RESULTADO.md). Review: [INFORME.md](revision/continuacion/t3-29/INFORME.md) (closed at 05:45 UTC). No human review.
*Setting (§1).* Notation of [rectas-de-tres/RESULTADO.md](avances-2026-11-28/rectas-de-tres/RESULTADO.md), §1. Every line has at most 3 points. In transition $s$: $p=p_s$, $q=p_{s+1}$, $\tau=a_q$; $G$ is the lower block containing $q$. A two-point block is a *pair*, a one-point block a *single*. (CI) is the nearly-equal condition of W26.

**W58 (Theorem 7: the lexicographic regime, with Lemma 3c).** *Lexicographic regime.* (CI) holds and the deviations are superincreasing: each deviation exceeds the sum of the smaller ones. For sets $A\ne B$ of equal size, $A\le_{\rm lex}B$ means that the heaviest point of $A\triangle B$ lies in $B$.
*Rule of the theorem.* First center $p$, then R1. Let $q_s$ be the heaviest point of $Q_{s+1}$. On floor $s$, the block $G_s$ of $q_s$ goes first, and the block of the heaviest point outside $G_s$ goes last; the other blocks in any order.
*Harmful triple.* Let $h'_s$ be the heaviest point of $Q_{s+2}$. Transition $s$ has a *triple* if $h'_s\in G_s$; the triple is *harmful* if floor $s$ also has another pair.
*Theorem 7.* Suppose lines of at most 3 points and the lexicographic regime. Let $p$ be a point with $N-p$ of rank 3. Take the stack with first center $p$ and R1. If no transition has a harmful triple, the rule of the theorem gives a nested real stack, for every order of the middle blocks.
*Corollary 7.1.* In the lexicographic regime, T3 holds if some first center has no harmful triple.
*Lemma 3c* (lexicographic form of Lemma R, used in the proof): with $q$ of maximum weight on the lower floor, an upper prefix $S$ of size $l$ is in a window iff (i) $l\in U$ and $q\in T_l$; or (ii) $l+1\in U$ and $q\notin T_{l+1}$; or (iii) $l\in U$, $q\notin T_l$, $S\le_{\rm lex}T_l$; or (iv) $l+1\in U$, $q\in T_{l+1}$, $T_{l+1}-q\le_{\rm lex}S$.
- Proof type: by hand. Control (author): 253,484 stacks without failure.
- Status: AI-reviewed: proved.
- AI review: "Teorema 7 (sección 5.4): Probado. 0 fallas en 275.856 pilas propias. 1.941 ideales coinciden con `h` por Tutte." "Lema 3c: Probado."
- Source: §5.4.
- Note: the extension to triples whose upper floor has no pairs is "probado salvo detalles" by the author, without a complete written proof; it is not in the review table. Some lexicographic instances (3 of 1,500 in STS(13)) have no first center for which Rule A nests.

**W59 (Lemma 6: universal chains).** Fix centers $c=(p_1,\dots,p_{k+1})$ with $Q_i$ of rank 3. An order of the last floor is *sustained* if orders of the lower floors exist with all transitions nested. $c$ is a *universal chain of level $k$* if every order of floor $k+1$ is sustained.
*Lemma 6.* Let $(p_1,\dots,p_{k+1})$ be a universal chain and $N'=N-\{p_1,\dots,p_k\}$. If $N'$ has a nested real stack with first center $p_{k+1}$, then $N$ has one with first center $p_1$. Consequently UC for all geometries implies FC, and FC implies T3.
- Proof type: by hand.
- Status: AI-reviewed: proved up to minor details.
- AI review: "Probado salvo detalle: pedir `k ≥ 1`. La implicación vale. Su hipótesis UC es falsa." With $k=0$ the definition makes $(p)$ universal and the induction circular. The implication is correct, but UC and FC are false (§2, "Conjectures refuted on 29 November"). So the scheme "UC implies FC implies T3" gives nothing.
- Source: §4.2.

**W60 (Lemmas 1 and 1′: universal chains of level 1).** *Lemma 1.* Fix a transition. Suppose the lower floor has at most one pair, and that this pair, if it exists, contains $q$. Then every upper order is nested in some lower order. No condition on the weights. On the first floor, $(p,q)$ is a universal chain of level 1.
*Lemma 1′.* Fix a transition whose lower floor has exactly two pairs $P_1=\{x_1,y_1\}$, $P_2=\{x_2,y_2\}$. Suppose $a(x_1)\ge a(x_2)$, $a(x_1)\ge a(y_2)$ and $a(y_1)\le\max(a(x_2),a(y_2))$, and take $q=x_1$. Then every upper order is nested in some lower order.
*Corollary 1 (hanging point).* Let $p$ lie on at most one 3-point line, $\{p,q,x_0\}$, with $N-p$ of rank 3. If $N-p$ has a nested real stack with first center $q$ (any $q$ if $p$ is on no 3-point line), so does $N$ with first center $p$. Corollary 3 does the same with two 3-point lines under the weight hypothesis of Lemma 1′.
- Proof type: by hand. Control (author): 3,892 and 1,056 abstract transitions.
- Status: AI-reviewed: proved.
- AI review: "Lema 1: Probado"; "Lema 1′: Probado"; "Corolario 1: Probado"; "Corolario 3: Probado". The corollaries use Lemma 6, which is correct as an implication.
- Source: §5.1.

### (n) rectas-de-tres-2, third round (T3 by cones of rank orders)

Source: [rectas-de-tres-2/RESULTADO.md](avances-2026-11-28/rectas-de-tres-2/RESULTADO.md), §10 to §14. Review: [INFORME.md](revision/continuacion/rectas-de-tres-3/INFORME.md) (final version, closed 06:52 UTC). No human review.
*Setting (§10).* $N$ has $m$ points and lines of at most 3 points. A *rank order* $\rho$ is a bijection of the points onto $\{0,\dots,m-1\}$ (rank 0 heaviest). The cone $C_\rho$ is the set of deviation vectors $\varepsilon$ with $\varepsilon_x\ge\varepsilon_y$ when $\rho(x)<\rho(y)$.
For a first center $p_1$, $\pi(p_1,\rho)$ is $p_1$ followed by increasing ranks (rule R1), down to a collinear remainder. (CI), $U$, $T_l$ and the conditions (a), (b), (c) are those of Lemma R (W26), with a comparison system $\sigma$ in place of $\varepsilon$.
T3-CI($N$): for every $\rho$ and every sign system $\sigma$ without zeros realizable in $C_\rho$, some $p_1$ and some block orders satisfy (a)/(b)/(c). A *D-stack* is a stack nested by dominance (Lemma D, W26), valid on the whole cone.

**W61 (Proposition E).** Suppose lines of at most 3 points. These are equivalent: (i) T3 holds for $N$ and every weight vector with (CI); (ii) the same for weight vectors with (CI) and generic deviation $a-w_0$; (iii) T3-CI($N$).
- Proof type: by hand.
- Status: AI-reviewed: proved up to minor details.
- AI review: "Probado salvo detalles (D1, D2). Sin hueco." D1: the limit step should take rational $a_n$ before scaling. D2: each pair $(p_1,\text{orders})$ defines a finite union of closed cones, not one cone.
- Source: §10.

**W62 (Theorem D9).** Let $N$ be a geometry of rank 3 with lines of at most 3 points and at most 9 points. For every rank order $\rho$ some first center $p_1$ has a D-stack. Consequently T3 holds for $N$ in the regime (CI), also with tied weights.
- Proof type: computer-assisted. 5 to 8 points by Theorem D (W27); 9 points by an exhaustive run over the 163 geometries and $9!$ orders (59,149,440 rank orders, 0 without a D-stack, 0 searches cut).
- Status: AI-reviewed: proved.
- AI review: "Probado con cómputo, salvo el detalle D3 (3 y 4 puntos)." The reviewer generated its own 9-point catalogue (163 classes, matching), checked the method and a sample of 5,000 orders; it did not repeat the exhaustive run. D3: the text does not treat 3 and 4 points; the reviewer checked those three geometries.
- Source: §11.

**W63 (Theorem U: all positive weights on small geometries).** Fix $\rho$. The general cone $G_\rho$ is the set of real weights $a\ge0$ with $a_x\ge a_y$ when $\rho(x)<\rho(y)$. A stack is *uniform* for $\rho$ if every upper prefix $S$ has a lower prefix $T$ with $a(T)-a(S)\ge0$ and $a(S)+a_q-a(T)\ge0$ on all of $G_\rho$ (finite check by Lemma U1). A *tree certificate* cuts $G_\rho$ into subcones, each with a uniform stack.
*Theorem U.* Let $N$ have rank 3, lines of at most 3 points, and either 5 to 8 points or $N=\mathrm{AG}(2,3)$. Then every $G_\rho$ has a tree certificate (one leaf suffices for 5 to 8 points). Consequently **T3 holds for $N$ with every positive weight vector**, ties included.
*Theorem U9.* The same holds for the 26 geometries of 9 points with lines of at most 3 points and $|\mathrm{Aut}(N)|\ge24$. They include the geometries of the counterexamples to T3a and to Pa.
- Proof type: computer-assisted (Lemmas U1 to U3 by hand; certificates by orbit of rank orders).
- Status: Theorem U: AI-reviewed: proved. Theorem U9: AI review pending.
- AI review: Theorem U: "Probado con cómputo. El paso de 'certificado por cono' a 'todo peso' es correcto". With its own code the reviewer repeated the full catalogue of 5 to 7 points, Fano, the 840 orbit representatives of AG(2,3), the 17 trees and the 8-point catalogue; 11,340 random weights without failure (updated report). The review report does not cover U9.
- Source: §14.1.
- Note: the false rule "first center of fixed rank" is confirmed numerically by the reviewer: in Fano with weights $(74,73,65,72,67,68,62)$ the heaviest point is not a first center of any nested stack; the other six are.

### (o) Independent verification of "at most nine parallel classes"

Source and review: [INFORME.md](revision/continuacion/nueve-completo/INFORME.md). No human review.

**W64 (independent verification of W1).** Let $M$ have corank 3 and no coloops, and let $M^*$ have at most 9 parallel classes of arbitrary sizes. Then the $h$-vector of $M$ is a pure O-sequence.
- Proof type: computer-assisted, independent of W1's programs. The verifier's own generator gives all rank-3 linear spaces of 3 to 9 points (counts match OEIS A001200 and A056642 and the repository). For each of the 50,166,353 pairs (9-point space, orbit of orders) it finds a stack type nested by dominance; a separate checker, sharing no code, verifies all of them. Same for 3 to 8 points. 0 failures, 0 undecided.
  It uses only Theorem 1 and Lemmas 1 to 5 of RESULTADO.md (reviewed by hand), not `domlabel.cpp`, z3 or the weighted continuation. Ideals were rebuilt for every type with two weight vectors, and 111,544 further weight vectors were checked.
- Status: AI-reviewed: proved.
- AI review: "Verificado por completo con código independiente." The verifier states that no human reviewed its programs.

**W65 (ten classes with a line of at least five points).** Let $N$ be a loopless matroid of rank 3 whose simplification has 10 points and a line with at least 5 points. Parallel classes have arbitrary positive sizes. Then the $h$-vector of $N^*$ is a pure O-sequence.
- Proof type: computer-assisted, same method as W64. Longest line 6 to 9: 40 spaces, 6,038,155 orbits, all with a dominance-nested type. Longest line 5: 290 spaces, 454,275,108 orbits, all passed (ideals not rebuilt for each of the 3,049,194 types; 8,160 numeric weight vectors checked).
  For a line of 6 or more points the verifier also gives a hand reduction to CUATRO_EXTERIORES and MARCO_SIN_INTERIOR. This closes item I8 of the inventory (see the Note of W3).
- Status: AI review pending. The computation is by the verifying agent; no second agent has rechecked it.
- Source: §5 of the report.

### (p) dos-capas: the half profile and bricks

Source: [dos-capas/RESULTADO.md](avances-2026-11-29/dos-capas/RESULTADO.md). Review: [INFORME.md](revision/continuacion/dos-capas-29/INFORME.md). No human review.
*Setting (§1).* Weights in $\{1,2\}$, total mass $n$. $L_0$ is the terminal line, of mass $K$, $H=n-K$. $X$ is the set of doubles off $L_0$, $x=|X|$; $U_e$ the units off $L_0$, $f_e=|U_e|$; $L_0$ has $a_0$ doubles and $u_0$ units; $N_0=N-U_e$; $D$ is the set of doubles.
$\Lambda_l$ counts the lines $\ne L_0$ of mass $\ge l$, $\Phi_c=\sum_{L\ne L_0}(w_L-c)^+$, and $T$ and $\tau$ are as in W28. PVEs have thicknesses $\tau_s\in\{1,2\}$; $x_c,y_c$ count parts of size $c$ in thin and thick floors; by Lemma 7.1 of `pesos-uno-y-dos` the PVE realizes $H_N$ iff $x_c+y_c+y_{c-1}=\Lambda_{c+1}$ for $c\ge2$.

**W66 (Lemmas A and M).** *Lemma A.* Let $\pi$ be a composition of $W$ and $\pi''$ one of $W-2$. These are equivalent: (a) every cut $l''$ of $\pi''$ has a cut $l$ of $\pi$ with $l''\le l\le l''+2$; (b) some composition $\pi'$ of $W-1$ has thin windows from $\pi$ to $\pi'$ and from $\pi'$ to $\pi''$.
*Lemma M.* Let $\pi$ be a composition of $W$ and $\tau\ge1$. (1) Each part $P$ chooses $0\le\delta_P\le\min(\tau,|P|)$ and is replaced by a part of size $|P|-\delta_P$ followed by $\delta_P$ one-part *cells* (only the cells if $\delta_P=|P|$); call the result $\mathcal Q$. (2) Let $\mathcal U$ be a set of size-one parts of $\mathcal Q$ containing all the cells, with $|\mathcal U|\ge\tau$; delete the $\tau$ rightmost elements of $\mathcal U$. (3) Merge groups of adjacent parts at will. The result $\pi'$ is a composition of $W-\tau$, and every cut $l'$ of $\pi'$ has a cut $l$ of $\pi$ with $l'\le l\le l'+\tau$.
- Proof type: by hand.
- Status: AI-reviewed: proved.
- AI review: Lemma A: "Probado" (exhaustive for $W\le10$). Lemma M: "Probado"; deleting at random in $\mathcal U$ instead of the rightmost elements fails (851 of 15,123), so that hypothesis is needed.
- Source: §2 and §3.

**W67 (Theorem C: brick systems).** Fix thicknesses $\tau_1,\dots,\tau_k$ with sum $H$, $W_s=n-\tau_1-\dots-\tau_s$, and $T(s)$ the number of thick floors among $1,\dots,s$. A *brick* is $B=(\beta;\ell_1\ge\dots\ge\ell_r)$ with $1\le\beta\le\ell_r\le k$, in which a value $s<k$ appears at most $\tau_{s+1}$ times; on floor $s$, $b_B(s)=1+\#\{i:\ell_i\ge s\}$, and $B$ is alive for $\beta\le s\le\ell_1$.
A *brick system* is a finite family of bricks with (S1) $\sum_{B:\ell_1\ge s}b_B(s)\le W_s$ for each $s$; (S2) $\sum_{B\text{ alive at }s}(b_B(s)-1)\le W_s-2$; (S3) for each $i\ge2$, $\sum_B(\ell_i-\beta+1)+\sum_B(T(\ell_{i-1})-T(\beta-1))=\Phi_{i+1}$, and for $i=1$, $\sum_B(\ell_1-\beta+1)+\sum_{s\text{ thick}}(W_s-\sum_{B\text{ alive at }s}(b_B(s)-1))=\Phi_2$ (terms with a missing label are zero).
*Theorem C.* A brick system gives a PVE with these thicknesses that realizes $H_N$. Hence the $h$-vector of $N^*$ is a pure O-sequence.
- Proof type: by hand (Lemma M).
- Status: AI-reviewed: proved.
- AI review: "Probado". Reviewer control: 37,891 random systems, 0 failures.
- Source: §4.
- Note: D′, dilated D′, the clues of `m-arriba` and the Young chains of `dprima-grueso` are brick systems. This "Theorem C" differs from Theorem C of `colas` (W42).

**W68 (Propositions V1 and V1.1: the half profile).** $L_0$ has maximum mass. Let $f\le2$ with $f\equiv H\pmod2$ and $g=(H-f)/2$. The *half profile* gives each line $L\ne L_0$ the thin size $p_L=\lfloor w_L/2\rfloor$. The thin board has $K_f=\lfloor K/2\rfloor$ rows of length $g$ and one row of each length $1,\dots,g-1$. Put $R^v_i=\sum_{L\ne L_0}(p_L-1-i)^+$, $J_f=\max_Lp_L-2$ and $b^v=K_fg+\binom g2-\sum_{L:p_L\ge2}(\binom{p_L}2-1)$.
*Proposition V1.* Suppose $J_f\ge1$, (V-a) $J_f<g$, and (V-b) $b^v\ge\lfloor g/2\rfloor+\binom{J_f}2+J_f-1$. Then D′ on the thin board with needs $R^v_i$ terminates; its labels decrease strictly in each chain except ties at $g$; level $i$ sums to $R^v_i$; each label has its own sufficient row, two for level one. (V-a) always holds if $f\le1$.
*Proposition V1.1.* If all units lie on $L_0$, $L_0$ has maximum mass and $J_f\ge1$, then (V-a) and (V-b) hold with $f=0$. No condition on $a_0$.
- Proof type: by hand; V1 uses Lemma 9.2′ of `pesos-uno-y-dos`.
- Status: V1: AI-reviewed: proved up to minor details. V1.1: AI-reviewed: proved.
- AI review: V1 "Probado salvo detalles (D1)": the three chain properties come from the proof of Lemma 9.2′, not its statement; lines with $p_L\le2$ must be discarded first. V1.1 "Probado".
- Source: §5.
- Note: Lemma 9.2′ has an AI review. Its verdict is "probado" in [INFORME.md](revision/continuacion/avances-2/INFORME.md), obs. 16 (second pass). The dos-capas reviewer writes that the lemma has no external review. That remark is out of date.

**W69 (Theorem W and Corollary W.1: many units on the terminal line).** Let $N$ have rank 3 and weights in $\{1,2\}$, with all units on a line $L_0$; $a_0=|L_0\cap D|$, $u_0$ the number of units, $d_L$ the number of doubles of $L$.
(a) If $D$ has rank 3, $a_0\ge d_L$ for every line $L\ne L_0$, and $u_0\ge4|D|+1$, the $h$-vector of $N^*$ is a pure O-sequence.
(b) If $u_0\ge7|D|+4$, the $h$-vector of $N^*$ is a pure O-sequence. No condition on the doubles.
*Corollary W.1.* Let $N_0$ be as in Theorem W. Add exterior units $z_1,\dots,z_r$ such that, for $i<r$, every line through $z_i$ in $N-\{z_1,\dots,z_{i-1}\}$ has mass at most 3, and every line through $z_r$ in $N_0\cup\{z_r\}$ has mass at most 4. Then Stanley holds for $N$, with $r$ thin floors at the bottom.
- Proof type: by hand. (a) uses Proposition 4 of [informe.md](continuacion-2026-11-27/informe.md); (b) also uses Lemma 9.2′ of `pesos-uno-y-dos`. Corollary W.1 uses Corollary H.2 (W34).
- Status: (a) and W.1: AI-reviewed: proved. (b): AI-reviewed: proved up to minor details.
- AI review: "Teorema W (a): Probado"; "Teorema W (b): Probado salvo detalles (D3)" (dependence on Lemma 9.2′; the "pairs of units" rows are only area bookkeeping); "Corolario W.1: Probado". The bound on $u_0$ is not sharp.
- Source: §7.
- Note: for $x\le8$ the family was already covered by `OCHO_EXTERIORES_COMUNES`; novelty starts at $x\ge9$ (author).

**W70 (Proposition X and Corollary X.1).** Let $N$ have rank 3, weights in $\{1,2\}$, and $L_0$ a line with $x\ge1$ doubles off it. Let $p_L=\lfloor w_L/2\rfloor$, $R_i=\sum_{L\ne L_0}(p_L-1-i)^+$, $J=\max_Lp_L-2$,
$$\rho=\sum_{i=1}^J\lceil R_i/x\rceil+\lceil R_1/x\rceil,\qquad A_T=\sum_{j=1}^x(n-f_e-2j),\qquad B=T-A_T .$$
If $u_0\ge2.5\rho+3\Lambda_4/x+5$, and also $u_0\ge2B$ when $f_e\ge1$, the $h$-vector of $N^*$ is a pure O-sequence.
*Corollary X.1.* With $M$ the number of points off $L_0$, $u_0\ge2M^4+5a_0M+9$ suffices.
- Proof type: by hand; no D′.
- Status: AI-reviewed: proved.
- AI review: "Proposición X: Probado"; "Corolario X.1: Probado".
- Source: §7.1.
- Note: a threshold theorem for units and doubles off $L_0$ already existed (`EXTENSION_DE_CUALQUIER_GEOMETRIA.md`), with different hypotheses (author).

Not in this list: Theorem V (conditional correctness of Algorithm V; reviewer: "Probado salvo detalles (D2)… equivale a 'las salidas verificadas son correctas'") and the "false" and evidence rows of §8 to §11 (not reviewed). Algorithm V does not complete on every profile (3,382 of 3,391 profiles with $b'<0$).

### (q) pared: a D′ variant relative to a point (statement H)

Source: [pared/RESULTADO.md](avances-2026-11-29/pared/RESULTADO.md). Reviews: [INFORME_parte1.md](revision/continuacion/pared-29/INFORME_parte1.md) (§1 to §4) and [INFORME_parte2.md](revision/continuacion/pared-29/INFORME_parte2.md) (§5 to §7). No human review.
*Setting (§1).* $N$ simple of rank 3, $p$ a point, $Q=N\setminus p$ with $W$ points and rank 3. Rays have sizes $g_1,\dots,g_t$ in a chosen order; $c_\ell$ counts the exteriors with $\ell$ points; $\ell^*$ is the largest exterior size ($\ell^*\le t$), $m=\ell^*-1$; $b_w$ counts the exteriors with more than $w$ points.
$l_i=g_1+\dots+g_i$, $h_j=l_{j-1}$, $G_i=W-l_i$, $E=E(g_1,\dots,g_t)$; tower $j$ ($2\le j\le t$) is the set of columns $[G_j,G_{j-1})$, of width $g_j$ and height $h_j$. Then $|E|=\sum_{i<j}g_ig_j=\sum_{\rm ext}\binom\ell2$.
*Row criterion* (Lemmas 0 and 1 of `un-punto-pesado`): split each row of $E$ into consecutive segments; if every end $e$ of row $y+1$ has the end $e$ or $e+1$ in row $y$ (support rule) and there are exactly $b_w$ segments of width $w$ for each $w\ge2$, then statement H holds for $(N,p)$: $h(N(a)^*)$ is a pure O-sequence for all $a\ge1$. Such a partition is a *certificate*.
All theorems below conclude statement H for $(N,p)$ and all $a\ge1$.

**W71 (Theorem D and Corollaries D1, D2: interior board).** Order the rays increasingly; $G=g_t$, $g'=g_{t-1}$, $k=W-G$, $K_0=G-g'+1$.
*Theorem D.* Variant 1 (virtual final line): needs $K_0\ge\ell^*$; D′ data $K=K_0$, $k$ levels, secondary lines all exteriors of three or more points. Variant 2 (triangle): $K=\ell^*$, $k'=k-\ell^*+1\ge1$ levels, secondary lines the other exteriors of three or more points. If the data satisfy the four properties of Lemma 1 of [informe.md](continuacion-2026-11-27/informe.md) ($J\le\min(K-2,k_D-1)$, the area identity defining $b$, inequalities (1) and (2)), D′ terminates and gives a certificate.
*Corollary D1.* If $G\ge(\ell^*-1)(g'-\tfrac12)+\binom{\ell^*-1}2$ and $G\ge g'+\ell^*-1$, statement H holds.
*Corollary D2.* With $k'=k-\ell^*+1$, if $k'\ge\binom{\ell^*}2$ and $b_1\ge k(G-1)-\sum_{i<t}\binom{g_i}2+\lfloor k'/2\rfloor+\binom{\ell^*-1}2+1$, statement H holds.
- Proof type: by hand; uses the numerical form of Proposition 4 of [informe.md](continuacion-2026-11-27/informe.md).
- Status: AI-reviewed: proved.
- AI review: Theorem D "probado. El uso numérico de la proposición 4 es correcto (D-D)"; the reviewer checked exhaustively all numerical data with the four properties for $K\le7$, $k\le14$ (249,567 data). Corollaries D1 and D2: "probado". The author had marked D, D1, D2 as "probado salvo detalles" because of that numerical use.
- Source: §4.

**W72 (Lemma S and Theorem M: separation).** *Lemma S.* Let $1\le s<t$, $A$ the rays $1,\dots,s$, $B$ the others, $N_A=p\cup\rho_1\cup\dots\cup\rho_s$. For each exterior $L$ let $\lambda_L=|L\cap N_A|$ and $b''_w=\#\{L:\max(\lambda_L,1)\le w\le|L|-1\}$. Suppose (a) a set of marks $U_A\subseteq E(g_1,\dots,g_s)$ containing the corners and satisfying condition (M) of §2.2 for $(N_A,p)$; (b) a row certificate in $E(l_s,g_{s+1},\dots,g_t)$ with $b''_w$ segments of width $w$ for $w\ge2$. Then statement H holds for $(N,p)$.
*Theorem M.* Suppose a cut $A\mid B$ of the rays such that (a) $(N_A,p)$ has a solution by any method (Theorem 10.1′ of `pesos-uno-y-dos`, a theorem of this note, or a trivial case), and (b) the towers of $B$ satisfy criterion HT (W74) for the demand $b''$. Then statement H holds. Cases of (a) without hypotheses: $A$ is one ray; $Q_A$ is collinear; all rays of $A$ have one point.
- Proof type: by hand.
- Status: AI-reviewed: proved up to minor details.
- AI review: Lemma S "probado salvo un detalle menor (D-S)": the area count $\sum_ww\,b''_w=|E_L|$ must be added. Theorem M "probado salvo detalles (D-M1, D-M2)": the case "all rays of $A$ unitary" is justified wrongly in the source; the reviewer gives the correct proof (variant 2 of Theorem D with a real maximum line of $Q_A$). D-M2: Theorem M also needs that Theorem 10.1′ yields an ideal of the form of Lemma P; not reviewed.
- Source: §3.

**W73 (Theorem C: ribbons, and Corollaries C1, C2).** *Theorem C.* Fix an order of the rays. Suppose integers $n_{a,j}\ge0$ ($a\ge2$, $2\le j\le t$) and $0\le x_\ell\le c_\ell$ ($\ell\ge3$); put $y_a=c_{a+1}-x_{a+1}$, $x_2=0$, $\rho_a=\lceil(x_a(a-1)+y_a(a+1))/2\rceil$ for $a\ge3$ and $\rho_2=y_2$. If $\sum_aa\,n_{a,j}\le g_j$ for all $j$ and $\sum_jh_jn_{a,j}\ge\rho_a$ for all $a\ge2$, statement H holds.
*Corollary C1.* If every exterior has exactly $\ell\ge3$ points and all rays but one have a size of the form $\alpha(\ell-1)+\beta\ell$ with $\alpha,\beta\ge0$, statement H holds. Examples: projective and affine planes of any order, Steiner systems $S(2,\ell,v)$, group divisible designs with blocks of size $\ell$ and groups in $\langle\ell-1,\ell\rangle$ (groups = rays, possibly unequal).
*Corollary C2.* If every exterior has $\ell$ or $\ell+1$ points ($\ell\ge3$), write $g_j=\alpha_j(\ell-1)+\beta_j\ell+\gamma_j(\ell+1)$ for $j\ge2$, $L'=\sum h_j\alpha_j$, $L''=\sum h_j\gamma_j$. If $\ell\mid2L'$, $\ell\mid2L''$, $2L'/\ell\le c_\ell$ and $2L''/\ell\le c_{\ell+1}$, statement H holds. In particular it holds if $\ell$ divides every $g_j$, $j\ge2$.
- Proof type: by hand.
- Status: AI-reviewed: proved.
- AI review: Theorem C and C2: "probado". C1: "probado salvo un detalle: 'con igualdad' es falso para $\ell=3$ (inofensivo)"; Theorem C only needs $\ge$. Groups of unequal size must be congruent mod $\ell-1$, so the possible mixtures are fewer than the wording suggests.
- Source: §5.
- Note: this "Theorem C" differs from W42 and W67.

**W74 (Theorems HT and L).** A *stepped slot* of base $a\ge2$ occupies $a$ adjacent columns of tower $j$, with labels $h_j\ge u_2\ge\dots\ge u_a\ge0$: in its top $u_w$ rows its main segment has width at least $w$; the other cells are units.
*Theorem HT.* Let $b''_w\ge0$ be any demand on $E(g_1,\dots,g_t)$ with $\sum_ww\,b''_w=|E|$, and $S''_w=\sum_{w'\ge w}b''_{w'}$. Suppose stepped slots with bases $a_c$ in towers $j_c$, $\sum_{j_c=j}a_c\le g_j$, and $\sum_{c:a_c\ge w}h_{j_c}\ge S''_w$ for all $w\ge2$. Then a row certificate with $b''_w$ segments of width $w$ exists, every row ending at an end. With $b''=b$ statement H holds.
*Theorem L (long rays).* If all rays but one have at least $(\ell^*-1)|E|/b_1$ points ($b_1$ = number of exteriors), statement H holds. It suffices that they have $\ell^*(\ell^*-1)^2/2$ points, or $t(t-1)^2/2$.
- Proof type: by hand.
- Status: AI-reviewed: proved.
- AI review: HT "probado salvo un detalle de redacción: falta fijar la posición del tramo principal" (it must always stick to the same side of the slot). L "probado".
- Source: §6.1.

**W75 (Theorems E3 and Q, Corollaries E3.1 and Q4).** *Theorem E3.* If every exterior has at most three points, statement H holds. *Corollary E3.1.* If $p$ lies on at most three lines, statement H holds.
*Theorem Q.* Suppose every exterior has at most four points. Order the rays increasingly. If $g_t\ge3$ and $c_4\le\sum_{j=2}^t\lfloor g_j/3\rfloor h_j$, statement H holds.
*Corollary Q4.* If $p$ lies on at most four lines, statement H holds.
- Proof type: by hand. One case of Q4 ($g_4\le2$) uses Theorem 10.1 of `pesos-uno-y-dos` (W14).
- Status: AI-reviewed: proved.
- AI review: E3, Q and Q4: "probado" (Q4: "hipótesis de 10.1 verificadas").
- Source: §6.2.
- Note: E3 overlaps Corollary 20 of `rayos` (W52), proved independently.

**W76 (Theorem R: tiles, for the lower wall).** A *tile* is a rectangle of cells of $E$ with $\alpha$ columns and $\beta$ rows; its top row and right column are marked. With $b=\min(\alpha,\beta)$ and $d=|\alpha-\beta|$, its content is $(1-d)[b]+(d+1)[b+1]$, where $[\ell]$ denotes a line of $\ell$ points and $[1]=0$.
*Theorem R.* Suppose $E(g_1,\dots,g_t)$ is partitioned into tiles whose contents sum to $\sum_\ell c_\ell[\ell]$. Then the marks satisfy (S) and (M) of §2.2, and by Lemma 2.2 $Q$ has a fine stack with wall: the wall conjecture holds for $(N,p)$ in its floor form.
- Proof type: by hand.
- Status: AI-reviewed: proved.
- AI review: "probado (la parte 'pila con pared' depende del lema 2.2 de la parte I; controlada por cómputo)". Lemma 2.2 is "probado" in part I.
- Source: §7.
- Note: tiles do not cover $\mathrm{PG}(2,3)$ (author).

*Coverage (computation, §8 and §10).* Theorems D, M and 10.1′ cover 15,835 of 15,836 measured profiles; the remaining one has a certificate (evidence). Crossed with the criteria of `rayos` (group (k)), one 43-point pair of $\mathrm{PG}(2,8)$ stayed outside the union (see the computational finding of group (k)); it is now covered by the closed criterion (B″) (W89). The general wall conjecture stays open.
- Status: AI review pending (§8 to §10 are outside the review reports).

### (r) general: tropical stacks

Source: [general/RESULTADO.md](avances-2026-11-29/general/RESULTADO.md). Review: [INFORME.md](revision/continuacion/general-29/INFORME.md). No human review.
*Setting (§1).* $N$ is a loopless matroid of rank 3 with $n$ elements; points, weights, lines and masses as in §0. A *certificate* of $N$ is a set $T$ of monomials of degree $n-3$ in $\mathbb N^3$ such that, for each $g$, the number of monomials of degree $g$ dividing some element of $T$ is $h_g(N)$. Its divisor closure $\langle T\rangle$ is a pure order ideal.
*Monotone partition.* $\mathbb N^3=S_1\sqcup S_2\sqcup S_3$ with (M1) $m\in S_i\Rightarrow m+e_i\in S_i$, and (M2) $m\in S_i$, $j\ne i$, $m_j\ge1\Rightarrow m-e_j\in S_i$. Let $s(m)$ be the sector of $m$, $\psi(m)=m+e_{s(m)}$, and the *tropical line* $Y=\mathbb N^3\setminus\psi(\mathbb N^3)$. (Axis example: $S_3=\mathbb N^3$, $Y=\{z=0\}$.)
For a finite set $T$ of monomials of degree $d$, $\Gamma=\langle T\rangle$, $T^{(k)}=\{t+k\,e_{s(t)}:t\in T\}$, $\Gamma^{(k)}=\langle T^{(k)}\rangle$. Condition (C1): $\psi(\Gamma)\subseteq\Gamma^{(1)}$.
*Tropical stack (§3.1).* Input: an order $e_1,\dots,e_n$ of the elements of $N$ with $\{e_1,e_2,e_3\}$ a basis; $N_i$ is the restriction to $\{e_1,\dots,e_i\}$. Start with $T_3=\{(0,0,0)\}$. From $T_i$ to $T_{i+1}$:
(1) choose a *monotone signature* $\sigma:T_i\to\{1,2,3\}$: if $k=\sigma(t)$, $t'_k\ge t_k$ and $t'_j\le t_j$ for both $j\ne k$, then $\sigma(t')=k$;
(2) form $U=\{t+e_{\sigma(t)}:t\in T_i\}$;
(3) choose a set $V$ of monomials of degree $i-2$ with $|V|=h_{i-2}(N_{i+1})-|T_i|$, each satisfying the *line rule* (no $t\in T_i$ with $k=\sigma(t)$, $v_k-1\ge t_k$ and $v_j\le t_j$ for $j\ne k$), and $V=\emptyset$ if $e_{i+1}$ is parallel to an earlier element;
(4) $T_{i+1}=U\cup V$; the step is *valid* if $T_{i+1}$ is a certificate of $N_{i+1}$.
A tropical stack for the order is a sequence $T_3,\dots,T_n$ of valid steps. Then $T_n$ certifies $N$ (Proposition 3.1), so $h(N)$ is a pure O-sequence.

**W77 (Theorem 2.1 and Corollary 2.2: tropical inflation).** *Theorem 2.1.* If (C1) holds, then for all $k\ge0$, $H_{\Gamma^{(k)}}(y)=y^kH_\Gamma(y)+[k]_y\,H_{\Gamma\cap Y}(y)$, with $[k]_y=1+y+\dots+y^{k-1}$.
*Corollary 2.2 (tropical Lemma P).* Let $T$ be a certificate of $N$ and $p$ a point. If a monotone partition satisfies (C1) and $H_{\Gamma\cap Y}=H_{N/p}$, then $T^{(k)}$ certifies $N$ with $k$ more elements in $p$. The classical Lemma P (W23) is the axis case.
- Proof type: by hand (Lemmas A, B, C of the source).
- Status: AI-reviewed: proved.
- AI review: Theorem 2.1 "probado. 0 fallas en 5.500 particiones monótonas no rectas"; Corollary 2.2 "probado". Without (C1) the identity fails (381 of 381).
- Source: §2.

**W78 (Theorem 2.3: insertion).** Let $T_{\rm new}\subset Y$ be a set of monomials of degree $d+1$ and $\Gamma'=\langle\psi(T)\cup T_{\rm new}\rangle$. Assume (C1′) $\psi(\Gamma)\subseteq\Gamma'$ and (C2) if $\psi(m)\le t'$ with $t'\in T_{\rm new}$, then $m\in\Gamma$. Then $H_{\Gamma'}=y\,H_\Gamma+H_{\Gamma'\cap Y}$ and $\Gamma'\cap Y=(\Gamma\cap Y)\cup(\langle T_{\rm new}\rangle\cap Y)$. If moreover $H_{\Gamma'\cap Y}=H_{(N+e)/e}$, then $\psi(T)\cup T_{\rm new}$ certifies $N+e$.
- Proof type: by hand.
- Status: AI-reviewed: proved.
- AI review: "probado. 0 fallas en 4.128 casos con caras nuevas al azar."
- Source: §2.

**W79 (Proposition 3.2: real stacks give axis stacks).** Every nested real stack gives a tropical stack with constant signatures (an *axis stack*) for a suitable order of the elements.
- Proof type: by hand.
- Status: AI-reviewed: proved up to minor details.
- AI review: "probado salvo detalles; los detalles se completan" (D1): the order written in the source starts with three collinear points, while a tropical stack must start with a basis. Corrected order: $u,v,j_k$, the rest of the final line, the copies of $j_k$, then $j_{k-1},\dots,j_1$ ($u,v$ the first two blocks of $\pi_k$). The reviewer wrote the proof for this order. Hence Conjecture A implies the weak Conjecture T.
- Source: §3.1.

**W80 (Lemma 4.1 and Proposition 4.2: no universal type for Fano).** A *type* is a family of colourings $\phi_F:P\to\{1,2,3\}$, one per face, all surjective; for weights $a$ the face $F$ gives $t_F(a)=(a(X_F)-1,a(Y_F)-1,a(Z_F)-1)$, with $X_F,Y_F,Z_F$ the colour classes. The type is *universal* if $\{t_F(a)\}$ certifies $(S,a)$ for every weight vector $a$.
*Lemma 4.1.* In a universal type no line meets the three colours of a face.
*Proposition 4.2.* The Fano plane has no universal type.
- Proof type: by hand.
- Status: AI-reviewed: proved.
- AI review: Lemma 4.1 and Proposition 4.2: "probado". The 126 surjective colourings of Fano without a three-coloured line have class sizes 1, 2, 4. The reviewer notes that surjectivity is used without being stated.
- Source: §4.
- Note: universal types were found for all geometries of 4 to 6 points and 14 of 7 points (evidence). A universal type would be one stack type valid for all weights.

Conjecture T (strong and weak) is in §2. Not in this list: Proposition 3.3 (uniform matroids, "probado salvo detalles; los detalles se completan"), and Statement 5.1 on genuine tropical line arrangements (evidence, 1,900 of 1,900 arrangements; not reviewed). Statement 5.1 is now proved in general position: see group (s), W81 and W82.

### (s) arreglos: tropical line arrangements (main result of 29 November)

Sources: [PRUEBA_COORDINADOR.md](avances-2026-11-29/arreglos/PRUEBA_COORDINADOR.md) (proof, version 2, with the complements of §4 bis) and the English note [tropical_arrangements.tex](paper/tropical/tropical_arrangements.tex). Author's closed note: [RESULTADO.md](avances-2026-11-29/arreglos/RESULTADO.md). Reviews: [INFORME.md](revision/continuacion/arreglos-29/INFORME.md) (reviewer 1), [INFORME_2.md](revision/continuacion/arreglos-29/INFORME_2.md) (reviewer 2) and [INFORME_3.md](revision/continuacion/arreglos-29/INFORME_3.md) (reviewer 3). No human review.
The entries of this group are W81 to W85 and W96 to W102 (added later, kept in this group).
*Setting.* The tropical plane is $P=\mathbb R^3/\mathbb R(1,1,1)$. The *tropical line* with apex $c$ (max convention) is $L_c=\{q:\max_j(q_j-c_j)\text{ is attained at least twice}\}$. It is the apex together with three open rays $\rho_j(c)=\{c-te_j:t>0\}$.
The open *sector* $i$ of $c$ is $S_i(c)=\{q:q_i-c_i>q_j-c_j\ \forall j\ne i\}$.
An *arrangement* $A$ is a family of lines $L_p=L_{c_p}$, $p$ in a finite set of $m\ge3$ elements, not all through one point, with integer weights $a_p\ge1$; $n=\sum_pa_p$.
*General position (GP):* for $p\ne p'$ the three numbers $c_{p',j}-c_{p,j}$ ($j=1,2,3$) are pairwise distinct. Under GP two lines meet in exactly one point, which is not an apex, and at most three lines pass through a point.
$N_A$ is the linear space whose points are the elements $p$ and whose blocks are the sets of lines through a common crossing; its blocks have 2 or 3 points, and it is a simple matroid of rank 3. $w(v)$ is the mass of the block of a crossing $v$, and $d_p$ the number of crossings on $L_p$.
The arrangement cuts $P$ into vertices (apices and crossings), open edges and open regions; $X$ is the complex of bounded cells.
The *strict type* of a point is $s(q)_i=\sum\{a_p:q\in S_i(c_p)\}$; it is constant on each open cell $\sigma$, written $s(\sigma)$.
$I_A=\langle x^{s(v)}:v\text{ a vertex of }X\rangle\subset R=k[x_1,x_2,x_3]$, and $\Gamma_A$ is the set of monomials outside $I_A$.

**W81 (Main Theorem).** Let $A$ be an arrangement in GP of $m\ge3$ tropical lines, not all concurrent. Then:
(a) the complex $X$, with labels $x^{s(\sigma)}$, supports a cellular free resolution of $R/I_A$;
(b) $(1-y)^3\,\mathrm{Hilb}(R/I_A;y)=1-\sum_{v\text{ crossing}}y^{n-w(v)}+\sum_p(d_p-1)y^{n-a_p}-\beta y^n$, where $\beta$ is the number of bounded regions and $\beta=1-\#\text{crossings}+\sum_p(d_p-1)$;
(c) $\mathrm{Hilb}(R/I_A)=H_{(N_A,a)}$. The algebra $R/I_A$ is artinian and level, with socle in degree $n-3$. $\Gamma_A$ is a pure order ideal; its maximal elements are the monomials $x^{s(F)-(1,1,1)}$, $F$ a bounded region.
- Proof type: by hand. The labels of the cells of $X$ are the lcm of the labels of their vertices (Steps 1 to 3). Each $R_b=\{q:s(q)\le b\}$ is tropically convex (Step 4), and its bounded part is contractible (Step 5). The criterion of Bayer and Sturmfels gives (a). Counting cells gives (b), and the minimal resolution gives (c).
- Status: AI-reviewed: proved up to minor details.
- AI review: reviewer 1: "Teorema: probado salvo detalles menores de redacción. No hallé ningún hueco ni contraejemplo". Own computation: 4,000 random GP arrangements (3,312 with 3-point blocks) and 1,510 with 3 lines, 0 failures. Reviewer 2: "Probado salvo detalles"; multigraded Betti numbers checked exactly in 47 arrangements.
- Corrected hypothesis: the source first asked $m\ge4$. Both reviewers replace it by "$m\ge3$, not all concurrent" (with GP and $m\ge4$ the two agree). The remaining details are wording: $D=-\beta$ from the value at $y=1$, the cell structure in Step 5, the multigrade argument in Step 8. The English note states that this version corrects them.
- Source: PRUEBA_COORDINADOR.md, §1 to §3; tropical_arrangements.tex, Main Theorem.

**W82 (Corollary: all weights, universal type).** For every weight vector $a$, the $h$-vector of the matroid $M$ with $M^*=(N_A,a)$ is a pure O-sequence. Hence Stanley's conjecture holds, with all weights, for every corank-3 matroid whose dual simplifies to some $N_A$ (loops of the dual removed; they do not change $h$).
The colourings $\varphi_F(p)=$ the sector of $L_p$ that contains $F$, one per bounded region $F$, form a universal type of $N_A$ (definition in W80).
- Proof type: by hand, from (c). The cells do not depend on $a$, and $s(F)=(a(X_F),a(Y_F),a(Z_F))$ for the colour classes of $\varphi_F$.
- Status: AI-reviewed: proved up to minor details.
- AI review: the Stanley part is (c) of W81, reviewed above. Both reports say they did not review the universal-type sentence; at that time the Spanish file had no proof of it. The English note now gives the two-line deduction above. Reviewer 2 adds: remove the loops of the dual. Update: the universal-type statement is also part of Theorem B′ (W96), reviewed "probado" by reviewer 3.
- Source: tropical_arrangements.tex, Corollary; PRUEBA_COORDINADOR.md, §2.
- Note: this proves Statement 5.1 of `general` in GP. By Proposition 4.2 of `general` (W80), the Fano plane is not of the form $N_A$.

**W83 (forests of triples: Theorem F and Corollary F; with C1 and C2).** A linear space $N$ with lines of at most 3 points is a *forest of triples* if the incidence graph (one node per point, one node per 3-point line, joined by incidence) has no cycle. Equivalently, the triple hypergraph is Berge-acyclic, or the 3-point lines can be ordered so that each shares at most one point with the union of the earlier ones.
*Theorem F.* Every forest of triples with at least 4 points is $N_A$ for an arrangement in GP. The roles of the three points of each triple may be chosen freely.
*Corollary F.* For every forest of triples and every weight vector, the $h$-vector of the dual is a pure O-sequence. Examples: stars of $k$ triples through a point, chains and trees of triples, with free points added. The class is incomparable with Corollary B1 (W21) and with the nets of W98.
*C1 (coordinates).* In $(x,y)=(q_1-q_3,q_2-q_3)$ the rays of a max line point west, south and north-east. GP means that the $x$'s, the $y$'s and the $x-y$'s of the apices are distinct. Three apices form a block iff, with roles (E, N, SW), $x_{SW}<x_N<x_E$, $y_{SW}<y_E<y_N$ and $x_{SW}-y_{SW}=x_N-y_E$; the common vertex is $(x_N,y_E)$.
*C2.* The coordinator's short version of Theorem F.
- Proof type: by hand (affine parametrization along the forest; finitely many proper hyperplanes avoided; median-node argument).
- Status: Theorem F and Corollary F: AI-reviewed: proved. C1 and C2: AI-reviewed: proved up to minor details.
- AI review: reviewer 3 ([INFORME_3.md](revision/continuacion/arreglos-29/INFORME_3.md)): "F: probado", including the median-node argument. C1 "probado salvo dos detalles de redacción": realizability also needs $\ne$ conditions to avoid unwanted triples; $2m-3$ counts coordinates minus translation and scaling. C2 "probado salvo detalles": the short argument omits one family of hyperplanes (a new point through a fixed crossing of two old lines) and needs at least 4 points; reviewer 3 wrote the complete proof. Control: 500 forests, 500 correct.
- Source: [RESULTADO.md](avances-2026-11-29/arreglos/RESULTADO.md), §6.3 and §8.3; PRUEBA_COORDINADOR.md, §4 bis.

**W84 (realizability census).** *Author (§8.2, §8.3).* Realized as $N_A$, with or without GP (criterion $\Phi_A=\Phi_S$, W96): all 15 geometries up to 6 points; 21 of 23 with 7 points (missing: Fano and non-Fano); at least 57 of 68 with 8 points (search; a lower bound).
Exact census in GP by linear programs over role assignments, for lines of at most 3 points: 12 of 14 with 7 points, 28 of 32 with 8 points, 140 of 163 with 9 points. The negative part depends on a floating-point solver (HiGHS).
*Reviewer 1.* 51 of the 57 geometries with 4 to 8 points and 3-point lines realized in GP by search (Fano not found).
- Proof type: computation; each realization found was verified exactly.
- Status: AI review pending (computation of the author; the reviewer's census is search evidence).
- Source: [RESULTADO.md](avances-2026-11-29/arreglos/RESULTADO.md), §8.2 and §8.3; [INFORME.md](revision/continuacion/arreglos-29/INFORME.md), §5.
- Note: up to 7 points, a geometry has a universal type iff an arrangement realizes it (evidence). $M(K_4)$ is realized in GP.

**W85 (Theorem A: every arrangement, without general position).** Let $A$ be any arrangement: a finite set $E$, apices $c_p$ and weights $a_p\ge1$, with no other hypothesis. Here the *fine type* is $T_p(q)=\{j:q_j-c_{p,j}\text{ maximal}\}$, the cells are the common refinement of the fans of the lines, $s(q)_i=a(\{p:T_p(q)=\{i\}\})$, the *support* of a cell is $P_\sigma=\{p:|T_p(\sigma)|\ge2\}$, and $I_A$, $\Gamma_A$, $X$ are as in the setting. Put
$$\Phi_A=\sum_{v}[P_v]-\sum_{e}[P_e]$$
(formal sum over the vertices and edges of $X$, in the free abelian group on the subsets of $E$). Then:
(a) $X$ with labels $x^{s(\sigma)}$ supports a cellular free resolution of $R/I_A$;
(b) $(1-y)^3\,\mathrm{Hilb}(R/I_A;y)=1-\sum_Q\Phi_A(Q)\,y^{n-a(Q)}-\beta_Ay^n$, with $\beta_A$ the number of bounded regions and $\beta_A=1-\#\text{vertices}(X)+\#\text{edges}(X)$;
(c) $R/I_A$ is artinian and level. Its socle has basis $x^{s(F)-(1,1,1)}$, $F$ a bounded region; these $\beta_A$ monomials are distinct and of degree $n-3$, and $\Gamma_A$ is pure.
Moreover $\Gamma_A=\emptyset$ iff all lines pass through one point. *Consequence:* every arrangement whose lines are not all concurrent gives a pure O-sequence (the coefficients of the series in (b)).
- Proof type: by hand (Lemma 1: bounded cells; Lemma 2: labels are lcm's, without GP; Lemma 3: acyclicity of $X_{\le b}$ by vertical fibres and Alexander duality; Bayer–Sturmfels).
- Status: AI-reviewed: proved.
- AI review: reviewer 3: "Teorema A … (Lemas 1, 2, 3): probado"; 1,000 arrangements without GP (460 with repeated lines), 1,000 of 1,000 in each check. It replaces the observation C3 of the coordinator, which reviewer 3 rates "probado salvo detalles": the claim "Steps 1 to 6 do not use GP" is literally false (Step 2 uses GP twice); the fix is simple.
- Source: [RESULTADO.md](avances-2026-11-29/arreglos/RESULTADO.md), §2.
- Note: the earlier evidence for C3 (761 arrangements of reviewer 1, 394 of the coordinator, Hilbert function = $h$ in 426 of 426 linear-space cases) is now explained by W85 and W96.

**W96 (Theorem B′: when $\Gamma_A$ certifies a matroid).** For a linear space $N$ on $E$ put $\Phi_N=\sum_L[L]-\sum_p(d_p-1)[\{p\}]$ (two-point lines included). Let $A$ be an arrangement on $E$ and $N$ a linear space on $E$ (a simple matroid of rank 3). If $\Phi_A=\Phi_N$, then for every weight vector $a$: $\mathrm{Hilb}(R/I_A)=H_{(N,a)}$, $\beta_A=\beta(N)$, the monomials $s(F)-(1,1,1)$ certify $(N,a)$, and the colourings $\varphi_F(p)=i$ if $F\subseteq S_i(c_p)$ form a universal type of $N$.
*Converse.* If $\mathrm{Hilb}(R/I_A)=H_{(N,a)}$ for every $a$, then $\Phi_A=\Phi_N$ (take $a_p=2^p$).
*Theorem B* (GP, $|E|\ge4$): $\Phi_A=\Phi_{N_A}$; this is W81 again.
*Corollary.* If the simplification $S$ of $M^*$ satisfies $\Phi_A=\Phi_S$ for some arrangement $A$, the $h$-vector of $M$ is a pure O-sequence.
- Proof type: by hand, from W85(b).
- Status: AI-reviewed: proved.
- AI review: reviewer 3: "B′: probado"; the converse also checked.
- Source: [RESULTADO.md](avances-2026-11-29/arreglos/RESULTADO.md), §3.

**W97 (bundle rule: lines of 4 or more points).** Let $c_1,\dots,c_k$ lie on a line of direction $e_j$, with $c_{l+1}\in\rho_j(c_l)$. On the common ray, the vertex $c_l$ has $P\supseteq\{1,\dots,l\}$ and the edge $[c_l,c_{l+1}]$ has $P\supseteq\{1,\dots,l\}$. If no other line touches the closed half-line $c_2-te_j$ ($t\ge0$), these supports are exact, and the alternating sum telescopes to $[1\dots k]$: the bundle contributes one line of $k$ points to $N$. Other lines may cross $\rho_j(c_1)$ between $c_1$ and $c_2$; each such crossing is an ordinary line of $N$ through point 1.
- Proof type: by hand; the general case with several bundles and crossings on the other rays is not written (the case of §7 is written; see W100).
- Status: AI review pending (author: "probado salvo detalles").
- Source: [RESULTADO.md](avances-2026-11-29/arreglos/RESULTADO.md), §5.2.

**W98 (Theorem C and Corollary C: three-direction nets).** Let $X,Y,G$ be finite sets of integers with $|X|+|Y|+|G|\ge4$. $N(X,Y,G)$ has points $A_y$ ($y\in Y$), $B_x$ ($x\in X$), $C_g$ ($g\in G$); its 3-point lines are the triples $\{A_y,B_x,C_g\}$ with $x-y=g$, and all other pairs are 2-point lines.
*Theorem C.* $N(X,Y,G)$ is $N_A$ for an arrangement in GP. Write $Y=\{y_1<\dots<y_s\}$, $X=\{x_1<\dots<x_r\}$, $G=\{g_1<\dots<g_t\}$, let $\mu$ be the largest absolute value among them, and $R>3\mu+r+s+t$. The apices (affine coordinates) are $A_i=(R-i,\,y_i)$, $B_j=(x_j,\,R-j)$, $C_k=(g_k-R+k,\,-R+k)$.
*Corollary C.* For all $X,Y,G$ and every weight vector, the $h$-vector of the dual of $(N(X,Y,G),a)$ is a pure O-sequence.
- Proof type: by hand (table of crossings by Fact 1 and a coincidence analysis).
- Status: AI-reviewed: proved.
- AI review: reviewer 3: "C: probado"; the proof also works with real $X,Y,G$; 60 of 60.
- Source: [RESULTADO.md](avances-2026-11-29/arreglos/RESULTADO.md), §6.2.
- Note: with $X=Y=\{1,\dots,k\}$, $G=\{0\}$, $k\ge3$, the space is not uniform, not graphic, not transversal, and outside Corollary B1 (author). With unit weights the paving case was known; the novelty is arbitrary weights.

**W99 (Theorem U: uniform matroids).** The apices $c_p=(p,-p)$, $p=1,\dots,m$, $m\ge4$, are in GP and $N_A=U_{3,m}$. Hence Stanley's conjecture holds for the dual of $U_{3,m}$ with parallel classes of arbitrary sizes.
- Proof type: by hand (the crossing of $p<q$ is $(p,-q)$; no triple points).
- Status: AI-reviewed: proved.
- AI review: reviewer 3: "U: probado"; $m=4,\dots,9$ checked.
- Source: [RESULTADO.md](avances-2026-11-29/arreglos/RESULTADO.md), §6.1. This completes Proposition 3.3 of `general` (W80 note).

**W100 (Theorem H and Corollary H: real arrangements with three slopes).** $N^h(X,Y,G)$ has the points of $N(X,Y,G)$; its lines are the three classes $A=\{A_y\}$, $B=\{B_x\}$, $C=\{C_g\}$, the triples $\{A_y,B_x,C_g\}$ with $x-y=g$, and 2-point lines for the other pairs; no line contains all points. It is the linear matroid of the real lines $y=y_i$, $x=x_j$, $x-y=g_k$.
*Theorem H.* The arrangement $A_i=(R,y_i)$, $B_j=(x_j,R)$, $C_k=(g_k-R,-R)$ satisfies $\Phi_A=\Phi_{N^h(X,Y,G)}$ for $R>2\mu$ (the author asks $R>3\mu$). By W96, $\Gamma_A$ certifies $(N^h(X,Y,G),a)$ for every $a$. $X,Y,G$ may be real.
*Corollary H.* Stanley's conjecture holds, with all weights, for the dual of the matroid of any arrangement of real lines with at most three slopes. These matroids have lines of any size (the three parallel classes).
- Proof type: by hand (cell count with bundles, W97).
- Status: AI-reviewed: proved up to minor details.
- AI review: reviewer 3: "H: probado: los detalles se completan": the author's pending detail (the list of bounded cells) was completed by the reviewer; $R>2\mu$ suffices; real $X,Y,G$ are allowed. 60 of 60.
- Source: [RESULTADO.md](avances-2026-11-29/arreglos/RESULTADO.md), §7.

**W101 (Proposition NF and Fano).** *Proposition NF.* The non-Fano plane has no universal type. Hence no arrangement realizes it, with or without GP.
*Fano.* The Fano plane is not realizable by any arrangement, with or without GP (by W96 every realized geometry has a universal type, and Fano has none, W80).
*Restriction.* Realizability in GP passes to restrictions, so no geometry containing Fano or non-Fano is realizable in GP.
- Proof type: by hand (uses Lemma 4.1 and Proposition 4.2 of `general`).
- Status: NF: AI-reviewed: proved. Fano: AI-reviewed: proved (W80 and W96, both reviewed "probado").
- AI review: reviewer 3: "NF: probado (también la Proposición 4.2 de `general`, que usa)".
- Source: [RESULTADO.md](avances-2026-11-29/arreglos/RESULTADO.md), §9.

**W102 (counterexample E2: "collinear iff concurrent" fails without GP).** Apices $p=(0,0)$, $q=(-2,0)$, $r=(-3,2)$, $r'=(-5,3)$; $q$ lies on the west ray of $p$, and $r,r'$ cross the shared ray beyond $q$. The concurrent sets are $\{p,q,r\}$, $\{p,q,r'\}$, $\{r,r'\}$: not a linear space (the pair $\{p,q\}$ lies in two). $\Phi_A=[pqr]+[pqr']-[pq]+[rr']-[r]-[r']$. $\Gamma_A$ is still pure (W85); with weights $(2,1,3,2)$ its Hilbert function is $(1,3,5,5,3,1)$.
- Status: AI-reviewed: proved (reviewer 3: "confirmado en la parte de concurrencia"; the "collinear" part, min convention, was not checked separately).
- Source: [RESULTADO.md](avances-2026-11-29/arreglos/RESULTADO.md), §5.3.

### (t) algoritmo-t: criterion (B″) for one heavy point

Source: [algoritmo-t/RESULTADO.md](avances-2026-11-29/algoritmo-t/RESULTADO.md). Review: [INFORME.md](revision/continuacion/algoritmo-t-29/INFORME.md). No human review.
*Setting.* The notation of group (k): $S$ simple of rank 3 with $m$ points, $p$ a point, $W=m-1$, rays $g_1\ge g_2\ge\dots\ge g_t$, $e$ exteriors of maximum size $H$, $J=H-2$, $E_i=\sum_{\rm ext}(\ell-1-i)^+$, final line $L$ with $g_L=r$, $k=W-r$, holes $Z$, $h=|Z|$, algorithm T. $S(a)$ is $S$ with weight $a$ at $p$.
*Numerical data of Lemma 23 of `rayos`* (W54 setting): $k$, $r$ rows of length $k$, holes $Z$, demands $\nu_1>\dots>\nu_J>0$, $e=$ area $-(2\nu_1+\nu_2+\dots+\nu_J)$, hypotheses (N1) to (N3).

**W86 (Theorem 1′ and Lemma 1′: virtual towers).** Let $1\le g\le g_1$. The *virtual tower* of final mass $g$ has multiset $\biguplus_i\{0,\dots,g_i-1\}\setminus\{0,\dots,g-1\}$ over all rays; it has $k=W-g$ elements.
*Theorem 1′.* Given a virtual tower $(j_s)$ with $j_{s+1}\ge j_s-1$ and $j_k\le g-1$, and a wall for it with (P1) to (P3) of W48, the compositions $\pi_s=(\omega_s,a+j_s)$ form a fine stack of $S(a)$ with Hilbert function $h(S(a)^*)$, for every $a\ge1$.
*Lemma 1′.* Let $z_u=\sum_i(g_i-u)^+-(g-u)^+$ for $1\le u<g_1$. The layered tower $j_s=\#\{u:z_u\ge s\}$ descends by one at each step iff $g\le g_2$ or $g=g_1$. Then the board has $g$ rows of length $k$ and one row of each length of $[1,k-1]\setminus Z$, $Z=\{z_u\}$, and area $=2E_1+E_2+\dots+E_J+e$.
- Proof type: by hand. It turns observation D7 of the `rayos` review (W48) into a theorem.
- Status: AI-reviewed: proved.
- AI review: Theorem 1′ "probado"; Lemma 1′ "probado (detalle D2 de redacción)": the source states two claims (existence of a virtual tower descending by one, and the behaviour of the layered tower); the proof gives both.
- Source: §2.

**W87 (Lemma 27: bound on rounds).** Run T on data of Lemma 23. Let $t$ be a round such that rounds $1,\dots,t-1$ ended well, and $C$ the set of regular rounds $s<t$ with $u_1^{(s)}<k$. Then $|C|^2\le\sum_{s\in C}u_1^{(s)}$.
- Proof type: by hand.
- Status: AI-reviewed: proved.
- AI review: "probado"; checked on every prefix of every run, 0 violations.
- Source: §3.

**W88 (Lemma 28 and Theorem 29: criterion (B″)).** *Lemma 28.* Take data of Lemma 23 with (N1), (N2), (N3). Let $q_1$ and $W_1$ be the prefix and the waste of the first round (as in Lemma 25 of `rayos`). Let $\delta=1$ if the first round is regular with $u_1<k$, and $\delta=0$ otherwise. Put
$$\kappa=\min\Big(\Big\lfloor\frac k2\Big\rfloor,\ \Big\lfloor\sqrt{\nu_1-1-k\,[q_1\ge1,\ \delta=0]}\Big\rfloor\Big),$$
with $\kappa=0$ if the radicand is negative (reviewer's fix D1). If $q_1=0$, or
$$e\ \ge\ \kappa+\tbinom{q_1}2+q_1(h+J-q_1+1)+W_1-1,\tag{B″}$$
then T terminates, its chains sum to $\nu_i$ on level $i$, and they occupy distinct and sufficient rows.
*Theorem 29.* Let $L$ be a largest ray, $g_2=\max_{i\ne L}g_i$, and $q_1,W_1,\delta$ those of the first round of T. Put $\kappa=\min(\lfloor k/2\rfloor,\lfloor\sqrt{E_1-1-k[q_1\ge1,\delta=0]}\rfloor)$ (0 if the radicand is negative). If $q_1=0$, or $e\ge\kappa+\binom{q_1}2+q_1(g_2+J-q_1)+W_1-1$, then $h(S(a)^*)$ is a pure O-sequence for all $a\ge1$.
If $g_L\ge J+1$, then $\delta=0$, $q_1=\#\{i:E_i\ge k\}$, and $W_1$ has a closed formula (§3), so Theorem 29 is a closed condition on the profile.
- Proof type: by hand. (B″) replaces $\lfloor k/2\rfloor$ in (B′) (W54) by $\kappa$ and subtracts 1; in PG(2,q) the gain is about $q^{3/2}$ against $q^2/2$.
- Status: AI-reviewed: proved up to minor details.
- AI review: "probado salvo un detalle (D1)": $\kappa$ is undefined when $\nu_1=k$; then T already terminates, and $\kappa=0$ fixes it. Reviewer controls: 0 failures of T with (B″) in 1.87 million data, 24,354 of them outside (B′).
- Source: §3.

**W89 (Corollary 30: the two hard pairs of PG(2,8)).** The two pairs of `pared/registros/caza_union_52_resisten.json` satisfy Theorem 29 with $L$ a ray of 8 points, with margin 1. Hence the conjecture holds there for all $a$, by a closed criterion.
43 points: rays $8,8,8,3^6$; exteriors 9: 3, 6: 24, 5: 18, 4: 18, 3: 1; $e=64$; $k=34$, $q_1=4$, $W_1=1$, $\kappa=13$; (B″) asks 63.
48 points: rays $8^4,3^5$; exteriors 9: 2, 8: 1, 7: 12, 6: 28, 5: 14, 4: 7; $e=64$; $k=39$, $q_1=4$, $W_1=0$, $\kappa=14$; (B″) asks 63.
- Proof type: by hand (first round computed by hand).
- Status: AI-reviewed: proved.
- AI review: "probado"; the reviewer rebuilt the 43-point pair in PG(2,8) and took the 48-point pair from the log; all quantities match; T, wall, stack and ideal verified against $h$ for $a=1,2$.
- Source: §4.
- Note: these were the two pairs left outside the union of `rayos` and `pared` (group (k)).

**W90 (Corollary 31: the 758-point space).** The 758-point space of `rayos`, §12 (rays $37^{20},1^{17}$; $e=1{,}369$; $k=720$, $h=36$, $J=32$, $E_1=25{,}271$) satisfies Theorem 29: $q_1=18$, $W_1=1$, $\delta=0$, $\kappa=156$, and (B″) asks $1{,}227\le1{,}369$ ((B′) asked 1,432).
- Proof type: by hand on the profile; the author computed $q_1,W_1$ by program and marked it "up to details".
- Status: AI-reviewed: proved.
- AI review: "probado; el 'salvo detalles' del autor se puede quitar". The reviewer computed $W_1$ by hand and rebuilt the space. It checked the four simple spaces of the family with $s=3$, not the three double ones.
- Source: §4.

**W91 (§5: no universal counting bound of this type).** In the charge scheme of algorithm T, each hole can receive up to $q_1$ charges. In PG(2,q) with $L$ a ray, (B″) asks about $q^{3/2}+q^2/2+q^2$ while $e=q^2$. So no inequality on $e$ of this type covers every space. Moreover (B″) is sharp in the numerical model of Lemma 23: there are data with (N1) to (N3), $e=$(B″)$-1$, and T fails.
- Proof type: computation and counting.
- Status: AI-reviewed: proved.
- AI review: "confirmado": for $q=3,\dots,13$, (B″) asks between 1.19 and 1.56 times $e$ for $q\ge4$ (it holds for $q=3$); the sharp example and 763 exhaustive data with $e=$(B″)$-1$ were reproduced.
- Source: §5.
- Note: dense geometries are covered by the pasting criterion (W51). A single closed criterion for all spaces stays open, and so does the termination of T in general.

### (u) bicolor: third round of the bicolour D′

Source: [bicolor/RESULTADO.md](avances-2026-11-29/bicolor/RESULTADO.md). Review: [INFORME.md](revision/continuacion/bicolor-29/INFORME.md). No human review.
*Setting.* The setting of group (j): all units on $L_0$, $L_0$ of maximum mass, $H=2x$, $\sigma=0$, odd and even lines, $b_O,b_E,R^O_c,R^E_c$, chains, sand $A_s$, conditions (B1) to (B4). `OE` is the bicolour D′ that runs the whole odd process first. $n_O$ and $n_E$ count the odd chains and the even chains with $\ell_1<x$. $J_O,J_E$ are the numbers of levels of each colour.

**W92 (Theorem P‴ and Proposition 3.2).** *Condition* (B3*): $\Pi:=\#\{1\le s\le x:A_s\text{ odd}\}\le b_O$ and $n_E\le b_E$.
*Theorem P‴.* A system with (B1), (B2), (B3*) and (B4) gives a PVE with $x$ thick floors that realizes $H_N$. (On floor 1 the even chains come first, then the odd ones with $\ell_1$ non-increasing; the rule for removing two units of sand is changed; see the source.)
*Proposition 3.2.* $\Pi\le b_O$ holds in each case: (a) $b_O\ge x$, in particular if $2u_0\ge K-1$; (b) $u_0\le1$ and the run is that of `OE`; (c) $n_O\le u_0$ (the old (B3)).
- Proof type: by hand.
- Status: AI-reviewed: proved.
- AI review: Theorem P‴ "Probado. Completé el detalle pendiente (paso 3 de P″ con la regla nueva)"; one wording fix ("ítems afectados" for "restos"). Proposition 3.2: "Probado"; (a) uses that $L_0$ has maximum mass.
- Source: §3.2.

**W93 (Lemma U0 and Theorem U1: one unit).** Let $u_0=1$ (so $K=2a_0+1$) and $L_0$ of maximum mass.
*Lemma U0 (perforated board).* The even process of `OE` is the thin D′ of [informe.md](continuacion-2026-11-27/informe.md) with needs $R^E_i$ on the board $\mathfrak B^*$: $a_0$ thin rows of length $x$ and one row of each length of $\{1,\dots,x-1\}\setminus\{R^O_1,\dots,R^O_{J_O}\}$.
*Theorem U1.* Suppose
$$b_E\ \ge\ \min\Big(\Big\lfloor\frac x2\Big\rfloor,\ \big\lfloor\sqrt{R^E_1-1}\big\rfloor\Big)+\tbinom{J_E}2+J_OJ_E .\tag{U}$$
(If $J_E=0$ there is no even process and (U) is not needed.) Then `OE` terminates and gives a bicolour system with (B1) to (B4). By Theorem P″ (W44), the $h$-vector of $N^*$ is a pure O-sequence.
- Proof type: by hand (Lemma 2 of [informe.md](continuacion-2026-11-27/informe.md) redone with the holes as reserves created at time zero).
- Status: AI-reviewed: proved.
- AI review: Lemma U0 "Probado. El detalle se cierra con un argumento de paridad"; Theorem U1 "Probado"; the reviewer reproved the facts of `dos-capas` §14 used by U1. Coverage is not universal: (U) fails in AG(2,q) minus a line for $q=7,11,13$ and in 10 of 1,500 random instances with $n\le160$; `OE` terminated in all of them.
- Source: §6.

**W94 (Lemmas D1 and D2: descent of needs).** *Lemma D1.* In `OE`, if level $i\ge2$ of the odd process is active with $\nu_i>0$, then $\nu_{i-1}>\nu_i$.
*Lemma D2.* In `OE`, let $i\ge2$ be an active even level with $\nu_i>0$. If level $i$ was paid $x$ in some earlier round, then $\nu_{i-1}>\nu_i$. Without that hypothesis the descent is open.
- Proof type: by hand.
- Status: AI-reviewed: proved.
- AI review: D1 "Probado"; D2 "Probado".
- Source: §4.

**W95 (counterexample to Conjecture B of m-arriba).** In the plane dual to $\mathrm{PG}(2,8)$, let $X$ be the 28 lines exterior to a hyperoval $O$ (doubles), and let $L_0$ be the 9 lines through a point of $O$ (units). Then $n=65$, $K=9$, $u_0=9$, $x=28$. There are 63 odd lines of mass 9 and no even line. $L_0$ has maximum mass.
`OE` terminates with 11 odd chains $(28,28,28)$, $(27,26,25)$, $(24,23,10)$, $(21,20)$, $(19,18)$, $(16,11)$, $(15)$, $(13)$, $(12)$, $(8)$, $(6)$. So $D_O=119>b_O=63$ and (B3) fails, and $11>u_0$ odd chains, so (F4) fails. Conjecture B is false as written.
(B3*) holds ($\Pi=9\le63$), and the P‴ stack is verified against $h$. So the stack exists anyway.
- Proof type: computation on an explicit space.
- Status: AI-reviewed: proved.
- AI review: "Confirmado." The reviewer built the space itself. It also found, by integer programming, another bicolour system with (B3) (9 odd chains), so the failure belongs to `OE`, not to the strategy "bicolour system with (B3)".
- Source: §3.1.

Also false (confirmed by the reviewer): (F4) in general (321 of 2,410 maximal-arc profiles), and (F6) as an invariant of every round.

### (v) grobner: pure initial ideals (negative result)

Source: [grobner/RESULTADO.md](avances-2026-11-29/grobner/RESULTADO.md). Review: [INFORME.md](revision/continuacion/ultimas-29/INFORME.md) (Theorem 1 only). No human review.
*Setting (§1).* $N$ has rank 3 with points $p$ given by linear forms $\ell_p$ in $S=F[x,y,z]$ and weights $a_p$. $K=\langle\prod_{p\notin L}\ell_p^{a_p}:L\text{ a line of }N\rangle$ (all lines, two-point lines included); then $\dim S_t-\dim K_t=h_t(M)$ for $t\le n-3$ and $K_{n-2}=S_{n-2}$. The question was whether some linear change of coordinates and some monomial order always give a pure initial ideal $\mathrm{in}(K)$ (a pure order ideal of standard monomials).

**W103 (Theorem 1: a counterexample to pure initial ideals).** Let $N=U_{3,4}$ with weights $(1,2,2,2)$, so $n=7$ and $h(M)=(1,3,6,7,3)$. If $\mathrm{char}\,F\ne2$, no linear change of coordinates and no monomial order makes $\mathrm{in}(K)$ pure. In characteristic 2, every frame over $\mathbb F_2$ and $\mathbb F_4$ gives a pure $\mathrm{in}(K)$ for some order (E3, exhaustive computation).
- Proof type: by hand; computation agrees over $\mathbb F_3$, $\mathbb F_5$, $\mathbb F_{32003}$.
- Status: AI-reviewed: proved up to minor details (Theorem 1; E3 not reviewed).
- Source: §2 (E2, E3).
- Note: the $h$-vector of this $M$ is a pure O-sequence by other means (for instance W5, W81). The result only says that this Gröbner route does not give a certificate in general.

**W104 (E4: AG(2,3) over $\mathbb F_3$).** For $N=\mathrm{AG}(2,3)$ with unit weights ($n=9$), over $\mathbb F_3$ no linear change of coordinates and no monomial order gives a pure $\mathrm{in}(K)$.
- Proof type: exhaustive computation (234 frames, which cover $GL_3(\mathbb F_3)$ up to diagonal and permutation, times 72 classes of monomial orders, which cover all orders in the relevant degrees).
- Status: AI review pending.
- Source: table E4 and §1.
- Note: over $\mathbb F_7$, $\mathbb F_9$, $\mathbb F_{13}$, $\mathbb F_{31}$ no measured frame gave a pure ideal (evidence, E5); over $\mathbb F_4$, 1,048 of 1,120 frames did.

**W105 (E8 and E10: evidence).** *E8 (conditional rule).* If $N$ has some pure pair (frame, order), then the frame of its three heaviest points gives a pure $\mathrm{in}(K)$ for some order (degrevlex suffices with weights $>1$). Evidence: 26 spaces with weights $>1$ and a pure pair; the statement is empty with unit weights.
*E10.* Pure $\mathrm{in}_{\rm lex}(K)$ are usually PVEs (pure sections): 2,120 of 2,196. The frame (last deleted point, final line) gives a pure $\mathrm{in}_{\rm lex}$ in 58 of 62 spaces with a pure pair, and equals the stack in 22.
- Proof type: computation.
- Status: AI review pending (evidence).
- Source: table E8, E10.

### (w) realizar: Conjecture AR (arrangement realizability)

Sources: [realizar/RESULTADO.md](avances-2026-11-29/realizar/RESULTADO.md) and [PRUEBA_COORDINADOR.md](avances-2026-11-29/arreglos/PRUEBA_COORDINADOR.md), §4 bis, C5 and C6. Review: [INFORME.md](revision/continuacion/realizar-29/INFORME.md). No human review.
*Setting.* An arrangement is any finite family of tropical lines with integer weights (W85); its mass is the sum of the weights. $\mathrm{Hilb}(\Gamma_A)$ counts the monomials of $\Gamma_A$ by degree.

**W106 (Conjecture AR).** For every loopless matroid $N$ of rank 3 and mass $n$ there is an arrangement $A$ of tropical lines with weights, of mass $n$, such that $\mathrm{Hilb}(\Gamma_A)=H_N$. The lines of $A$ need not correspond to the points of $N$.
By Theorem A (W85), every arrangement whose lines are not all concurrent gives a pure order ideal $\Gamma_A$. So Conjecture AR implies Stanley's conjecture in corank 3.
- Caution: the evidence uses small and repeated weights only. With generic weights the picture is mixed: a search with more lines than points realized the Fano plane with weights (1,…,7) and with seven primes (8 lines, one point split into two lines; `avances-2026-11-29/fano-generico/RESULTADO.md`); both use a relation a_i = a_j + a_k among the weights, and for three Fano weight vectors without such relations (2^p included) searches found no arrangement (`avances-2026-11-29/fano-sin-relaciones/RESULTADO.md`). Stronger forms fail: the form "one arrangement, with an assignment of lines to points, for an open set of weights" is false for Fano and non-Fano (W118), and for $(\text{Fano},a_p=2^p)$ four classes of arrangements are excluded (W119).
- Status: open conjecture (listed in §2). The name AR avoids a clash with "Conjecture R" of `inflado` (W115), which is a different statement.
- Source: C6; realizar, E11 and E12.

**W107 (evidence E1 to E8 and E13).** Arrangements were found, and verified by a second program, for:
- E1: the controls (uniform; a line of 3 or 4 points plus generic points), 8 of 8;
- E2: the Fano plane with unit weights, $h=(1,3,6,10,8)$; one arrangement has 7 lines of weight 1 with apices $(6,-1)$, $(3,0)$, $(5,-1)$, $(6,2)$, $(0,-3)$, $(0,2)$, $(6,3)$ (affine coordinates). It does not have the incidence structure of Fano (the author describes two pairs of overlapping rays and two concurrences; the reviewer counts 9 incidences of an apex on a ray). The coordinator verified this arrangement with its own code;
- E3: Fano with weights $(2,1^6)$ and $(2,2,1^5)$;
- E4: the 38 simple geometries of 4 to 7 points with unit weights;
- E5: 67 weighted cases with weights up to 3 (4 to 8 points);
- E6: AG(2,3) with unit weights and the complete quadrilateral with 6 weight vectors;
- E7: the 68 geometries of 8 points, the 383 of 9 points and 300 of 10 points, unit weights (751 of 751);
- E8: for $n=5$ to 9, every $h$-vector of a pair $(N,a)$ of mass $n$ (522 distinct vectors in the author's list; the reviewer found the list incomplete: with the weighted triangle there are 543, all realized and verified by the reviewer);
- E13: each arrangement found certifies Stanley for its $h$-vector directly (purity and Hilbert function checked), without Theorem A: 1,323 certificates.
- Proof type: computation (search, then an independent brute-force check).
- Status: AI-reviewed: proved (as computation).
- AI review: "1323 verificados, 0 fallan" with the reviewer's own code; the target $h$ recomputed independently, 1,323 of 1,323. E8 completed to 543 of 543. Fano with unit weights: correct; the author's description is incomplete (9 apex-on-ray incidences, not 2 overlaps). Attack on AR at mass 10 and 11: 71 of 71 targets realized, no counterexample.
- Source: realizar, §0 to §2.

**W108 (E9 and E10: arrangements versus matroids).** *E9.* Arrangements realize pure O-sequences that are not $h$-vectors of matroids, for example $(1,3,3,1)$.
*E10.* Some pure O-sequences $(1,3,\dots)$ seem not to be realized by any arrangement. Candidate: $(1,3,6,3)$, not found in an exhaustive search of the $5\times5$ grid with weights $\le3$ (412,640 arrangements); 6 more candidates with $n=7$.
- Status: E9: AI review pending (computation). E10: AI review pending (evidence: search without success).
- Source: realizar, §0 and §3.

**W109 (deletion–restriction formula, C5).** Let $A$ be an arrangement of mass $n$ and $L$ a new line of weight $a$, transversal to every line of $A$. Let $m_1,\dots,m_t$ be the masses in $A$ of the vertices of $A\cup L$ on $L$ (a simple crossing contributes the weight of its line; they sum to $n$). Then
$$H_{A\cup L}(y)=y^aH_A(y)+[a]_y\,H_2(m_1,\dots,m_t),$$
where $[a]_y=1+y+\dots+y^{a-1}$ and $(1-y)^2H_2=1-\sum_iy^{n-m_i}+(t-1)y^n$ (the rank-2 matroid with classes of sizes $m_i$). It is the deletion–contraction recursion of matroids.
- Status: AI-reviewed: proved (conditional on Theorem A, W85: numerator as a sum over bounded cells).
- AI review: "Probado (condicional al Teorema A…). Control: 1000 de 1000." With an overlapping line a general formula (J) holds, 400 of 400. Earlier author evidence: 443 of 443.
- Source: C5.
- Note: a route to AR (C6): for each $N$, find an element $e$ and an arrangement of $N\setminus e$ with a transversal line whose crossing masses are the class sizes of $N/e$.

### (x) rectas-largas: census of long lines

Source: [rectas-largas/RESULTADO.md](avances-2026-11-29/rectas-largas/RESULTADO.md). Review: [INFORME.md](revision/continuacion/rectas-largas-29/INFORME.md). No human review.
*Setting.* Arrangements as in W85, with support $P(\sigma)$ of a cell. $c_A(S)=\#\{\text{vertices }v:P(v)=S\}-\#\{\text{bounded edges }e:P(e)=S\}$. A *universal realization* of $N$ is an arrangement whose $\Gamma_A$ certifies $(N,a)$ for all $a$.

**W110 (Theorems A and B, Lemma R).** *Theorem A* (without GP): $X$ supports a cellular resolution of $R/I_A$; the numerator is the cell sum over the sets $P(\sigma)$; $\Gamma_A$ is pure. Author's status: "probado salvo detalles" (Step 2 with apices on other lines' rays not written) plus evidence (2,782 degenerate arrangements). The same statement is W85, reviewed "probado" there.
*Theorem B (criterion).* Let $N$ be a linear space of rank 3 on the indices of $A$. Given Theorem A, these are equivalent: (1) $\mathrm{Hilb}(\Gamma_A;a)=H_{(N,a)}$ for all $a\in\mathbb Z_{\ge1}^m$; (2) the same for all $a\in\{1,2\}^m$; (3) $c_A(S)=1$ if $S$ is a block of $N$ and $c_A(S)=0$ otherwise, for every $|S|\ge2$. Author: "probado (condicional a A)".
*Lemma R (restriction).* For a line $q$ of $A$ and $S\not\ni q$ with $|S|\ge2$: $c_{A\setminus q}(S)=c_A(S)+c_A(S\cup\{q\})$. So a universal realization passes to restrictions of rank 3, and the excluded minors are closed upwards (a geometry containing a non-realizable one is not realizable). Author: "probado".
- Status: Theorem B and the closure under restriction (Corollary R): AI-reviewed: proved (conditional on Theorem A). Lemma R: AI-reviewed: proved up to minor details (the statement holds; one sentence of the proof is false; the reviewer gives the fix).
- Source: §2.
- Note: Theorem B agrees with Theorem B′ of `arreglos` (W96).

**W111 (Corollary C: sufficient condition; and the false recipe C′).** *Corollary C.* Suppose: (C1) stars: for each block $B$ with $|B|\ge3$ there is a centre $v_B$ with $c_p=v_B+t_pe_{j(p)}$, $t_p\ge0$, for $p\in B$, at most one $t_p=0$, two distinct directions or an apex at the centre, and no line outside $B$ through $v_B$; (C2) clean axes: no line outside $B$ meets a point other than $v_B$ lying on two or more lines of $B$; (C3) generic rest: outside the centres and the apices of the stars, each vertex lies on exactly two lines, and two lines not in a common block of $\ge3$ points share no bounded edge. Then $A$ realizes $N$ universally. Author: "probado salvo detalles (condicional a A)".
*C′.* The coordinator's recipe (C3 of PRUEBA_COORDINADOR.md, §4 bis) is false as written: it is not sufficient (it lacks the "generic rest" hypothesis; a sample satisfied it with a different Hilbert function) and not necessary.
- Status: Corollary C: AI-reviewed: false (as written). Counterexample (reviewer): apices $0=(0,1)$, $1=(-1,-1)$, $2=(1,0)$, $3=(1,5)$, $4=(-1,-2)$, $N$ = block $\{0,1,2\}$ on 5 points; (C1) to (C3) hold, but the star apex $(1,0)$ has $P=\{2,3,4\}$, $c_A(\{2,3,4\})=1$, and the Hilbert function with unit weights is $(1,3,4)$ against $h=(1,3,5)$. Correction: (C3′) outside the centres every vertex lies on at most two lines, except star apices with $P(v)\subseteq B$; with (C3′) the written proof works. C′: AI review pending.
- Source: §2.

**W112 (families F(a,b) and F(c)).** *F(a,b).* A line of $k\ge3$ points plus $g\ge1$ generic points is realized universally by the explicit arrangement: centre $(0,0)$, $N=(0,1)$, $SW=(-1,-1)$, $E_i=(i,0)$ for $i=1,\dots,k-2$, generic $G_i=(k-2+i,\,k-1+2i)$. Author: "probado salvo detalles (cond. a A)"; computed for $k\le9$, $g\le4$.
*F(c).* Two long lines meeting in a point, plus generic points: explicit construction (§2(c)). Author: "probado salvo detalles en (C1), (C2); (C3) sólo cómputo ($k_i\le6$, $g\le2$)".
- Status: F(a,b): AI-reviewed: proved up to minor details (conditional on Theorem A; it satisfies (C3′)). F(c): AI-reviewed: gap ((C3) for all $k_1,k_2,g$ not written; evidence in 54 cases).
- Source: §2(b), §2(c).
- Note: two disjoint long lines, pencils of long lines and grids are evidence or open (author).

**W113 (census).** Among the 49 geometries of 5 to 8 points with a line of 4 or more points: 42 realized universally (verified by computation), 1 not realizable (contains Fano), 2 without a realization by stars (contain non-Fano), 4 open. With 7 points: 21 of the 23 linear spaces are realized universally (all but Fano and non-Fano).
- Status: AI review pending for the census (author: evidence). "Fano, $8_{51}$ and $8_{54}$ are not realizable": AI-reviewed: proved up to minor details (conditional on Proposition 4.2 of `general`). The reviewer confirmed 30 sampled realizations (120 of 120 Hilbert comparisons).
- Source: table and §3.

### (y) inflado: one heavy point by tropical inflation

Source: [inflado/RESULTADO.md](avances-2026-11-29/inflado/RESULTADO.md). Review: [INFORME.md](revision/continuacion/ultimas-29/INFORME.md). No human review.
*Setting (§1).* $S$ simple of rank 3 with $n$ points, $W=n-1$, $p$ a point with rays $g_1,\dots,g_t$. For a composition $c$ of $W'$ with partial sums $L_j$, the *notch* of brick $j$ is $n_j=(L_{j-1},W'-L_j)$. A fine stack is $\Gamma=\bigcup_{z<h}E(\pi_z)\times\{z\}$ (nested staircases). Monotone partitions, (C1), the tropical line $Y$ and $s_P$ are as in group (r) (W77).

**W114 (Lemma N, Proposition 4 and Lemma 5).** *Lemma N.* Let $\Gamma$ be a fine stack. Choose a brick $j_z$ on each floor, with notch $n_z$ and value $c_z=\pi_z(j_z)$, and suppose the notches form a chain in the product order; let $P$ be a path through all of them. Then (i) $s_P$ is a monotone partition; (ii) (C1) holds; (iii) $\Gamma\cap Y\cong\{(u,z):u<\ell_z\}$ with $\ell_z=W-z-c_z$ for $z<h$ and $\ell_z=0$ otherwise; (iv) $H_{\Gamma\cap Y}=H_{S/p}$ iff for all $v\ge2$: $\#\{z<h:c_z=v\}+[2\le v\le W-h]=\#\{i:g_i\ge v\}$ (N1).
*Proposition 4.* Let $\Gamma$ be pure with $\Gamma\subset\{z<h\}$, $h\le W-2$. If a partition independent of $z$ satisfies (C1) and the section condition, then $p$ has a ray $g_i\ge W-h$. For D′ ($h=k$): $p$ lies on a line of maximum size.
*Lemma 5.* For a nested real fine stack with final line $L\ni p$, the blocks of $p$ satisfy (N1) with $h=n-|L|$.
- Proof type: by hand.
- Status: Lemma N and Lemma 5: AI-reviewed: proved. Proposition 4: AI-reviewed: proved up to minor details (the proof assumes sector 3 empty). Corollary N: proved up to minor details (the hypothesis "$\Gamma$ certifies $S$" is missing).
- Source: §2 to §4.

**W115 ("Theorem R" and "Conjecture R" of inflado).** *Theorem R.* Let $L$ be a line through $p$. Suppose a nested real fine stack with final line $L$ whose notches of the blocks of $p$ form a chain. Then $S(a)$ has a certificate for every $a\ge1$ (statement H for $(S,p)$).
*Conjecture R (open).* For every $(S,p)$ there is a line $L\ni p$ and a nested real fine stack with final line $L$ whose notches of the blocks of $p$ form a chain. It implies statement H. It is not Conjecture AR (W106): R is about one heavy point and real stacks; AR is about arrangements realizing all $h$-vectors.
- Evidence: rule A (D′ fixed with notches) or rule B (real stack of Theorem R) cover the 4,226 pairs of 5 to 9 points, all verified against base counts for $a=1,\dots,5$; rule B alone also covers all 4,226. The 43- and 48-point pairs of PG(2,8) get verified stacks (not closed criteria).
- False: "the D′ certificate inflates at every point" (5 pairs of 8 points); "rule A alone covers every $p$ on a maximum line" (3 pairs of 8 points, 63 of 9).
- Status: Theorem R: AI-reviewed: proved (conditional on Theorem 1 of RESULTADO.md, which that reviewer did not recheck). Conjecture R: open (evidence).
- Source: §5 and §7.

### (z) extension: extension lemma for tropical stacks

Source: [extension/RESULTADO.md](avances-2026-11-29/extension/RESULTADO.md). Review: [INFORME.md](revision/continuacion/ultimas-29/INFORME.md). No human review.
*Setting (§1).* A *state* is $(N,a,T)$ with $N$ simple of rank 3, weights $a$, mass $n$, and $T$ a certificate of $(N,a)$. An extension adds an element $e$: either *parallel* ($a_p$ grows by one) or a *new point* lying on $d$ pairwise disjoint previous lines $L_1,\dots,L_d$. A *valid step* is a tropical step of group (r). E($d$): every state admits a valid step for every new point with $d$ previous lines. E(par): the same for every parallel element. The strong Conjecture T by states is E($d$) for all $d$ plus E(par).

**W116 (Theorem A, Propositions A′, B and C of extension).** *Proposition A′.* For any state, an order $\pi$ of the points and the axis step $T'=\{t+e_3:t\in T\}\cup\{x^{A_k-1}y^{n-A_k-1}:1\le k\le m-1\}$ (partial sums $A_k$ along $\pi$): the step is valid iff $g_k\notin\Gamma$ for every $k$ with $a_{\pi(k)}\ge3$ (exact criterion; $g_k$ as in the source).
*Theorem A.* If all weights of the state are $\le2$, E(0) holds (axis step with an interval floor, any axis and order).
*Proposition B.* If $w(L)=2$ and the points off $L$ have weight $\le2$, E(1) holds by an axis step.
*Proposition C.* After the step of A′, $T'+k\,e_3$ certifies $N+e$ with weight $1+k$ on $e$, for every $k$. Corollary D: if $(N,a)$ has a certificate and all $a_p\le2$, the free extension $N+e$ has a certificate with every weight on $e$.
- Proof type: by hand (Theorem 2.3 and Corollary 2.2 of `general`).
- Status: AI-reviewed: proved (Proposition A′, Theorem A, Propositions B and C, and the base Lemmas 3.1, 3.2).
- Source: §3 and §4.

**W117 (E(par) false; evidence for E(1) to E(3)).** *E(par) is false.* $N=U_{3,4}$ with weights $(1,1,1,2)$, mass 5, $h=(1,3,3)$, state $T=\{z^2,xz,xy\}$ (reachable by the word $p,q,r,p,s$). Repeating the point of weight 2 asks $h=(1,3,3,3)$, and no step gives it (hand count of divisors). 953 failures are stored.
*The axis step does not suffice for E(1):* a 6-point counterexample (a 3-point line and 3 generic points), where a non-axis step works.
*Evidence:* E(1), E(2), E(3) for new points: 0 failures in 64,450 tests (1 undecided); E(0) with arbitrary weights: 4,411 of 4,411 states; E(0) and E(1) for all small certificates: 30,551 certificates, 241,640 tests of E(1), 0 failures.
- Status: E(par) false: AI-reviewed: proved up to minor details (counterexample correct, state reachable; one detail of the hand proof). The rest is evidence (AI review pending).
- Source: §2, §4, §5.
- Note: the failures occur only in parallel steps. An inductive invariant must restrict the states for repetitions.

### (aa) ar-generico: limits of Conjecture AR

Source: [ar-generico/RESULTADO.md](avances-2026-11-29/ar-generico/RESULTADO.md). Review: [INFORME.md](revision/continuacion/ar-generico-29/INFORME.md). No human review.
*Setting.* $N$ is a linear space on $[m]$ and $A$ an arrangement on a set $E$ with weights $b$. An *assignment* is a partition $E=\bigsqcup_pG_p$ into non-empty groups, with $a_p(b)=b(G_p)$. (H): $K_A(b)=K_N(a(b))$ for every $b\in\mathbb Z_{>0}^E$, where $K$ denotes the numerator of the Hilbert series (W85, W96). By Observation 1 of the source, (H) is equivalent to (H) on a non-empty open set of weights $b$.

**W118 (Lemma 1, Theorems 1 and 1′: no arrangement with assignment for an open set of weights).** *Lemma 1.* Under (H), in each bounded region $F$ every group $G_p$ is monochromatic, and the induced colouring of $[m]$ has no line of $N$ with three colours. So the faces give a universal type of $N$.
*Theorem 1.* No arrangement with an assignment satisfies (H) for $N$ = Fano, nor for $N$ = non-Fano.
*Theorem 1′.* The same holds under the weaker hypothesis (H′): $b(\lambda)=b_0+\sum_p\lambda_p\beta_p$ realizes $(N,a(b(\lambda)))$ for all $\lambda\in\mathbb Z_{\ge0}^m$, with $\beta_p\ge0$ non-zero and supported on $G_p$ (scaling each group separately).
- Proof type: by hand (uses the Claim of Proposition 4.2 of `general`, W80).
- Status: Lemma 1, Corollary 1 and Theorem 1: AI-reviewed: proved. Theorem 1′ and Observation 1: AI-reviewed: proved up to minor details.
- Source: §1 to §3.

**W119 (Theorems 2 to 5: the literal case with $a_p=2^p$).** For Fano with weights $a_p=2^p$:
*Theorem 2.* For any weights $a$ of Fano, no arrangement with any $b$ satisfies $K_A(b)=K_N(a)$ with $\Phi_A=\iota_*\Phi_N$ formally and $b(G_p)=a_p$.
*Theorem 3.* No arrangement whose weights $b$ have distinct partial sums realizes $(\text{Fano},2^p)$.
*Theorem 4.* No arrangement in general position realizes $(\text{Fano},2^p)$.
*Theorem 5.* If a weighted linear space $(N',b)$ has $K_{N'}(b)=K_{\rm Fano}(2^p)$, then $N'$ is Fano with weights $(1,2,\dots,64)$; hence no arrangement with matroidal $\Phi_A$ (including GP and bundles) realizes $(\text{Fano},2^p)$.
- Proof type: by hand (7 and 8 points of Theorem 5 by exhaustive computation).
- Status: Theorems 2 to 5: AI-reviewed: proved (Theorem 4 with Theorem B; $k=8$ of Theorem 5 confirmed by the reviewer's own computation). The reading of Theorem 2, "every realization needs coincidences of masses in $\Phi_A$": AI-reviewed: gap. The bullet "AR universal" of §5 says more than is proved.
- Source: §4 and §5.

**W120 (what remains open).** The literal Conjecture AR for $(\text{Fano},2^p)$ is open. A realization needs an arrangement with non-matroidal $\Phi_A$. The source adds that it needs coincidences of masses; the reviewer marks that claim as a gap ($b(Q)=b(Q')$ for distinct supports). With small repeated weights, such coincidences do realize Fano (evidence).
- Status: open problem and evidence. The reviewer did not check §6 in detail.
- Source: §0 and §6.

**W124 (ar-estres: stress search with distinct weights).** Source: [ar-estres/RESULTADO.md](avances-2026-11-29/ar-estres/RESULTADO.md). Search for arrangements with the Hilbert function of Fano (F), non-Fano (NF) and AG(2,3) under increasingly generic weights (points in the order of the lines $\{0,1,2\},\{0,3,4\},\{0,5,6\},\{1,3,5\},\{1,4,6\},\{2,3,6\},\{2,4,5\}$; NF without $\{2,4,5\}$). Each arrangement found was checked by two other programs.

| Weights | F | NF |
|---|---|---|
| $(2,2,2,1,1,1,1)$, $(3,2,1,1,1,1,1)$, $(2^7)$, $(3,2,2,1,1,1,1)$, $(1,2,3,1,2,3,1)$, $(1,2,3,4,1,2,3)$ | found | found |
| $(1,2,3,4,5,6,7)$, $n=28$ | not found (best distance 1) | found |
| primes $(2,3,5,7,11,13,17)$, $n=58$ | not found (about 2.5 million evaluations) | found |
| $(1,2,4,8,16,32,64)$, $n=127$ | not found | not found |

AG(2,3) with weights $(2,1^8)$ and $(1,2,3,1,2,3,1,2,3)$: found. In all, 16 of 20 targets were found.
- Status: AI review pending (search evidence; no "not found" refutes AR).
- Note: Fano fails before non-Fano under distinct weights; with powers of 2 both fail, consistent with W119.

### (bb) ar-induccion: AR by induction

Source: [ar-induccion/RESULTADO.md](avances-2026-11-29/ar-induccion/RESULTADO.md). Review: [INFORME.md](revision/continuacion/rectas-largas-29/INFORME.md), part B. No human review.

**W121 (lemma of axes and its corollary).** *Lemma.* Let $A$ be an arrangement and $x$ a point. There is a tropical line $L\ni x$, transversal to every line of $A$, with $x$ not the apex of $L$, iff: (1) no line of $A$ has its apex at $x$; (2) the lines of $A$ through $x$ use at most two axes; for a free axis $\beta$, (3) the open half-axis $x-\mathbb R_{>0}e_\beta$ contains no apex of $A$ (read: "there exists a free axis $\beta$").
*Corollary.* In a faithful induction by transversal lines, at most 3 added lines pass through a point; lines of 4 or more points are not built this way.
- Proof type: by hand.
- Status: AI-reviewed: proved (the corollary does not need the lemma).
- Source: §2.

**W122 (Theorem I: a gap).** *Claim.* If $N$ (simple, rank 3) has lines of at most 3 points and an order in which each new point completes at most one line, then $N=N_A$ for an arrangement in GP, hence AR and Stanley hold for $N$ with all weights.
- Status: AI-reviewed: gap. The invariant (Gen) is not preserved; it fails on an open region of parameters, not on a null set. Computation: 100 of 100 computed instances give $N_A=N$ and the correct Hilbert function (42 of them are not forests of triples). The class strictly contains the forests of triples, which are proved (W83).
- Source: §3.

**W123 (K4 → Fano).** Some arrangements with $h=(1,3,6,6)$ (the $h$ of $M(K_4)$) have a transversal line with crossing masses $(2,2,2)$; adding it gives $h=(1,3,6,10,8)$ (Fano). In 1,558 random arrangements with $h=(1,3,6,6)$, 291 have such a transversal; all have an overlapping pair, none is in GP. In 300 faithful arrangements of $K_4$ in GP, no such transversal through the diagonal crossings was found.
- Status: AI review pending (data from computation).
- Source: §4.

---

## 2. Open conjectures and their evidence

None of the open conjectures below has a general proof. No counterexample to Stanley's conjecture appeared in any search.
Open as of 29 November: A, $A_L$, $V_L$, the wall conjecture (statement H: one heavy point), T3, M↑, G0, Conjecture B\* of bicolor (corrected bicolour D′), Conjecture T (strong and weak), Conjecture AR (arrangement realizability), and Conjecture R of inflado (W115; one heavy point).
Refuted: conjectures B and C of RESULTADO.md, §8, T3a, 10.4, P↑, 10.2, 10.9, Conjecture B of m-arriba, and the working hypotheses FC and UC of the T3 note. They have their own subsections after the open ones.
The 29 November task list named UC as open. The T3 review refutes it, so it is listed as refuted.

**Conjecture A** ([RESULTADO.md](RESULTADO.md), §8). Every loopless matroid of rank 3 admits a nested real stack.
- Implies Stanley in corank 3 (Theorem 1). W1 proves it for at most 9 classes.
- Evidence: 14,000 random spaces with random weights up to 12 points; PG(2,3), PG(2,5), AG(2,5) (RESULTADO.md, §8).
- Evidence: zero failures on the full catalogue for $m=6,7$ with weights $\le3$ and $m=8$ with weights $\le2$; hill climbing never brought the slack below ten ([PROPUESTA.md](avances-2026-11-28/estrategia/PROPUESTA.md), §2.1 and §5).
- Evidence: 26,640 near-equal-weight instances, all with a stack ([casi-iguales/RESULTADO.md](avances-2026-11-28/casi-iguales/RESULTADO.md), §4 and §7).

**Conjecture $A_L$** ([PROPUESTA.md](avances-2026-11-28/estrategia/PROPUESTA.md), §3). Every $N$ admits a nested real stack whose final remainder is a complete line $L$ of $N$. Equivalently, some line $L$ and some order of the points outside $L$ give a real stack that deletes exactly those points.
- $A_L$ is a proper subclass of A. $A_L\Rightarrow V_L\Rightarrow$ Stanley in corank 3, by Lemma 1.
- Evidence: 496,449 exhaustive instances ($m=7,8$, weights $\le3$), 4,429 random instances on 9 and 10 points, 39 hard instances, and 112,000 hill-climbing evaluations, all without failure (PROPUESTA.md, §4).
- Evidence: all 26,640 near-equal instances; minimum slack 72 % of the maximum on the catalogues ([casi-iguales/RESULTADO.md](avances-2026-11-28/casi-iguales/RESULTADO.md), §5).
- AI review: "Sin demostración. Sin contraejemplo en las pruebas." (RESULTADO.md, §15.2).

**Conjecture $V_L$** ([PROPUESTA.md](avances-2026-11-28/estrategia/PROPUESTA.md), §3). Every $N$ admits a line $L$ and an order of the points outside $L$ with a PVE whose thicknesses are their weights and with $W_k=w(L)$.
- It contains the two solved cases: unit weights (D′) and common weight (dilated D′).
- With generic weights (U), W24 makes it equivalent to $A_L$. Hence the near-equal search is also evidence for $V_L$.
- Caution from the source: a virtual stack with a prescribed order can fail (masses 16 and 18, PROPUESTA.md, §2.2).

**Wall conjecture (Conjecture P)** ([un-punto-pesado-2/RESULTADO.md](avances-2026-11-28/un-punto-pesado-2/RESULTADO.md), §3). For every simple linear space $N$ of rank 3 and every point $p$, $Q=N\setminus p$ has a fine PVE (all thicknesses 1) with Hilbert function $H_Q$ whose first floor fits into $E(\pi)$ with window 1, for some order $\pi$ of the rays.
- By W23 it implies statement H for every $(N,p)$: one point of arbitrary weight, all others of weight 1.
- *Numeric form.* Let $t\ge2$, $g_i\ge1$ and exterior sizes $3\le\ell_j\le t$ with $\sum_j\binom{\ell_j}2\le\sum_{i<j}g_ig_j$. Then a fine stack with wall $(g_1,\dots,g_t)$, window 1 and the part counts $C_\mu$ exists.
- Evidence: 56,724 pairs $(N,p)$ on the full catalogue of 4 to 10 points (1,020 profiles), zero failures; large spaces up to 57 points; about 1,980 numeric profiles.
- The numeric form fails without its two hypotheses (exterior longer than $t$; too many pairs). Those failures are not geometric.
- AI review: "Conjetura de la pared (conjetura P): no probado; sin contraejemplo en mi búsqueda" ([INFORME.md](revision/continuacion/un-punto-2/INFORME.md)).
- Status of statement H (29 November): proved in many closed classes (groups (k), (l), (q), (t)). Every pair known to fall outside the closed criteria of `rayos` and `pared`, including the 43- and 48-point pairs of PG(2,8), is covered by (B″) (W89). Statement H stays open in general; the termination of algorithm T has no general proof (W91).
- Note: the source writes $E(\pi_p)$ without fixing $\pi_p$; Corollary P1 uses "some order".

**Conjecture T3** ([rectas-de-tres/RESULTADO.md](avances-2026-11-28/rectas-de-tres/RESULTADO.md), §6). Suppose every line has at most 3 points. Rule R1: the first center is free; afterwards delete a point of maximum weight. Conjecture: R1 admits a nested real stack for some first center.
- Evidence: 0 failures in 32,000 instances and 410,000 directed evaluations.
- T3 survives every counterexample to T3a: other first centers give a stack ([rectas-de-tres-2/RESULTADO.md](avances-2026-11-28/rectas-de-tres-2/RESULTADO.md), §5).
- The exact open case: floors with three or more heavy blocks. The nearly equal regime reduces to a finite rank problem (W26).
- Proved cases (29 November): nearly equal weights up to 9 points (Theorem D9, W62); all positive weights on 5 to 8 points and on AG(2,3) (Theorem U, W63); the lexicographic regime without harmful triples (Theorem 7, W58).
- The T3 note proposed an inductive route through FC and UC. Both are false (subsection "Conjectures refuted on 29 November"). T3 itself has no counterexample.
- AI review: none for T3 itself. The second-round review of `rectas-de-tres-2` is final ([INFORME.md](revision/continuacion/rectas-de-tres-2/INFORME.md)).

**Conjecture M↑** ([dprima-grueso/RESULTADO.md](avances-2026-11-28/dprima-grueso/RESULTADO.md), §4). Weights lie in $\{1,2\}$. Rule M↑ uses the same number $g$ of thick floors as rule M, with the thin floors at the bottom and the thick floors on top. Conjecture: if $b'<0$, rule M↑ admits a PVE.
- Proved context: Proposition 4.1: the budget of Lemma B allows M↑ if and only if $\sigma\le n-1$ ($H$ odd), or $\sigma\le2n-4$ ($H$ even, $\sigma>0$). Verdict "probado".
- Evidence (author): 3,391 of 3,391 catalogue profiles with $b'<0$, and 300 of 300 geometries of $\mathrm{PG}(2,q)$, $q\in\{3,5,7\}$, $n\le30$, all verified against $h$.
- Evidence (reviewer): 400 catalogue profiles and 3,000 random spaces of 10 to 14 points, all verified; no infeasible case.
- AI review: "Conjetura M↑: no probado (conjetura; sin contraejemplo)" ([INFORME.md](revision/continuacion/dprima-grueso/INFORME.md)).
- Partial results: Theorem H and Corollary H.2 (W34), reviewed "probado". Theorem Q (W45) reduces M↑ with $\sigma>0$ to thin sand floors plus a bicolour system. The general case is open ([m-arriba/RESULTADO.md](avances-2026-11-28/m-arriba/RESULTADO.md), §13).
- Evidence (second round of m-arriba): an explicit algorithm (bicolour D′ plus thin floors) gave a verified stack for all 3,391 catalogue profiles with $b'<0$ (3,352 with the literal M↑ pattern) and 300 random geometries.

**Conjecture G0** ([dprima-grueso/RESULTADO.md](avances-2026-11-28/dprima-grueso/RESULTADO.md), §7). If $H$ is even and $\sigma=0$, an all-thick PVE exists.
- Evidence: 1,108 of 1,108 catalogue profiles with $b'<0$, $H$ even and $\sigma=0$.
- Evidence (reviewer): 400 catalogue profiles and 656 random cases, all verified.
- AI review: "Conjetura G0: no probado (conjetura; sin contraejemplo)".
- By Lemma σ0 (W32), for $U_e$ even, $\sigma=0$ means that the units are collinear. Theorem 9.1 (W31) and Theorem H (W34) treat parts of it.
- Proved parts (29 November): Theorem C and Corollary C1 of `colas` (W42, W43). Under the hypotheses of Theorem 9.1, G0 holds for every $u_0\ge4$. For $u_0\le3$ it holds under the extra conditions of W42; the rest is open.
- Note: G0 literally asks the stack to end in the line of maximum mass. In case (b) of Lemma σ0 that form stays open.

**Conjecture B\* of bicolor (corrected Conjecture B)** ([bicolor/RESULTADO.md](avances-2026-11-29/bicolor/RESULTADO.md), §7). With all units on $L_0$ and $L_0$ of maximum mass, `OE` never runs out of rows, and its chains satisfy (B3\*) and $n_E\le b_E$ (W92).
- By Theorem P‴ (W92) it gives case (a) of G0. It replaces Conjecture B of m-arriba, which is false (W95 and the refuted subsection).
- Evidence (author): no failure in 5,856 catalogue runs, 450 random ones, 2,410 maximal-arc profiles and 4,400 substructures of arcs.
- Proved parts: Theorem U1 (W93) for $u_0=1$ under (U); Proposition 3.2 gives (B3\*) when $b_O\ge x$ or $u_0\le1$; Lemmas D1, D2 (W94); Proposition 15.1 and Lemma R (W46, W47).
- Missing: the termination of the process that runs second (a bound on $W+Y$ in the first state without rows; (F6) per round is false), the odd process with $u_0\ge2$, the even descent without payment $x$, and (B3\*) with $b_O<x$, $u_0\ge2$.
- AI review: none for the conjecture itself; the proved parts are reviewed in W92 to W94.

**Conjecture AR (arrangement realizability)** ([PRUEBA_COORDINADOR.md](avances-2026-11-29/arreglos/PRUEBA_COORDINADOR.md), §4 bis, C6; W106). For every loopless matroid $N$ of rank 3 and mass $n$ there is an arrangement of tropical lines with weights, of mass $n$, with $\mathrm{Hilb}(\Gamma_A)=H_N$; the lines need not correspond to the points of $N$. With Theorem A (W85) it implies Stanley's conjecture in corank 3.
- Evidence: W107 (all 543 $h$-vectors of mass 5 to 9, after the reviewer's completion of the author's 522; 751 simple geometries of 8 to 10 points; Fano with unit weights and with weights; 1,323 arrangements verified by two programs). Arrangements also realize non-matroidal pure O-sequences (W108).
- A route: the deletion–restriction formula C5 (W109, AI-reviewed: proved, conditional on W85).
- Caution: all evidence uses small and repeated weights. With generic weights the picture is mixed: a search with more lines than points realized the Fano plane with weights (1,…,7) and with seven primes (8 lines, one point split into two lines; `avances-2026-11-29/fano-generico/RESULTADO.md`); both use a relation a_i = a_j + a_k among the weights, and for three Fano weight vectors without such relations (2^p included) searches found no arrangement (`avances-2026-11-29/fano-sin-relaciones/RESULTADO.md`). Stronger forms fail: the form "one arrangement with an assignment of lines to points, for an open set of weights" is false for Fano and non-Fano (W118), and for $(\text{Fano},2^p)$ arrangements in GP, with matroidal $\Phi_A$, or with weights of distinct partial sums are excluded (W119). The literal form stays open (W120).
- The induction route of `ar-induccion` has a gap (W122).
- AI review: the evidence of `realizar` is verified (W107); the conjecture itself is open.

**Conjecture T (strong and weak)** ([general/RESULTADO.md](avances-2026-11-29/general/RESULTADO.md), §3.2). Tropical stacks are defined in the setting of group (r).
*Strong form.* For every loopless $N$ of rank 3 and every order of its elements that starts with a basis, a tropical stack exists. (A typed variant, which implies it, is also stated in the source.)
*Weak form.* For every $N$ some order has a tropical stack.
- Each form implies Stanley's conjecture in corank 3 with arbitrary parallel classes (Proposition 3.1). Conjecture A implies the weak form (W79).
- The analogue for stacks in three axes is Conjecture C, which is false.
- Evidence (author): more than 23,000 orders with a tropical stack and none refuted. Among them: all 6,510 words on 4 points with weights $\le2$; random words on 4 to 8 points; all orders with unit weights on 5 and 6 points and on Fano (12,684); Fano with very unequal weights; PALOMAR with $m=2,3$; MacLane, AG(2,3), PG(2,3), PG(2,4). Searches hit their bounds in 13 cases (undecided).
- Important undecided case: PALOMAR with $m=4$ (mass 128) and the order deleting $x_1,\dots,x_4$ first, where no real stack in three directions exists. Three runs of 1,100 to 1,500 seconds did not decide it.
- In 279 triples $(S,a,p)$ without a real stack with first center $p$, a tropical step inserts $p$ over a certificate of $N-p$ (evidence).
- Evidence (adversary, [TROPICAL.md](avances-2026-11-29/adversario/TROPICAL.md)): all 931,014 words on 4 points with weights $\le3$ have a tropical stack (exhaustive); six large words stayed undecided within the time limits.
- Related: the extension lemmas of group (z). E(par) by states is false (W117), so an inductive proof must restrict the states.
- AI review: the reviewer of `general-29` did not review Conjecture T ("No revisé la Conjetura T"). Proved tools: W77 to W80.

### Conjectures refuted on 28 November

**Conjecture T3a (false).** *Statement.* Suppose every line has at most 3 points. Let $h_1,h_2$ be the two heaviest points. Rule Pa: if the line $h_1h_2$ has a third point, it is the first center; otherwise the first center is $h_1$ (variant A) or $h_2$ (variant B); afterwards R1 applies. Conjecture: Pa admits a nested real stack ([rectas-de-tres/RESULTADO.md](avances-2026-11-28/rectas-de-tres/RESULTADO.md), §6).
- *Counterexample.* Nine points. Points 2 to 8 form a Fano plane. Lines of 3 points: $\{0,1,8\}$, $\{2,3,8\}$, $\{2,4,7\}$, $\{2,5,6\}$, $\{3,4,6\}$, $\{3,5,7\}$, $\{4,5,8\}$, $\{6,7,8\}$. Weights $(114,129,123,118,124,116,113,121,126)$, mass 1,084, satisfying (CI). Pa starts at point 0 and deletes $0,1,8,4,2,7,3$. Three programs find no nested real stack. The first centers 1 to 8 give R1 stacks, so T3 does not fall.
- Variant A fails with 8 points and weights $(50,46,45,44,49,48,47,43)$. Variant B fails with 10 points. A free choice between A and B fails with 9 points. Three programs of the author decide variant A.
- Proof type: computation (the stack search, no ideal needed for a counterexample).
- AI review: "Contraejemplo a T3a (9 puntos): Confirmado. T3a es falsa." Variant A (8 points), the failure of A and B together (9 points, now decided by two programs) and variant B (10 points, new numerical witness $(90,88,81,85,84,89,87,83,91,86)$) are also confirmed ([INFORME.md](revision/continuacion/rectas-de-tres-2/INFORME.md), §1).
- Source: [rectas-de-tres-2/RESULTADO.md](avances-2026-11-28/rectas-de-tres-2/RESULTADO.md), §5.
- Cause: the failure depends on the masses, not only on the rank order. It lifts a failure of "first center of maximum weight" on a Fano plane.

**Conjecture 10.4 (rule M for $b'<0$) (false).** *Statement.* Weights lie in $\{1,2\}$. Let $t$ be the number of doubles, $u_L$ the number of units on $L$, $H=n-K$, $h=\lfloor H/2\rfloor$ and
$$\sigma=t+\sum_L\lfloor u_L/2\rfloor-\lfloor K/2\rfloor-h .$$
Rule M: put $g=\lfloor H/2\rfloor$ floors of thickness 2 at the bottom; if $H$ is even and $\sigma>0$, put $g=H/2-1$; thin floors go on top. Conjecture: if $b'<0$ (with $b'$ as in W15), a PVE with $g$ thick floors at the bottom exists ([pesos-uno-y-dos/RESULTADO.md](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md), §10.3).
- *Counterexamples.* Three spaces of 9 points of the catalogue (positions 70, 97, 147 in `catalog3_9.pkl`). Each has $n=13$, $K=4$ and $H=9$. Their values are $b'=-1,-2,-1$ and $\sigma=6,6,8$. Since $\sigma>K$, Proposition 3.1 (W28) forbids rule M.
- Stanley's conjecture holds in all three (Theorem D of W18). Other patterns, such as $(1,1,1,1,1,2,2)$, give stacks verified against $h$.
- Scope in the catalogue: 3,391 profiles with $b'<0$. Rule M gives a verified stack in 3,388 and fails in exactly these three.
- Proved context: Proposition 9.1 and Proposition 10.3 ("probado", [INFORME.md](revision/continuacion/avances-2/INFORME.md), §1).
- AI review: "Refutación de la Conjetura 10.4: probado (falso el enunciado de 10.4; contraejemplos reproducidos)". The reviewer rebuilt the three spaces and checked the 55 patterns with two exact searchers ([INFORME.md](revision/continuacion/dprima-grueso/INFORME.md), §1 and obs. 4 to 7).
- Source: [dprima-grueso/RESULTADO.md](avances-2026-11-28/dprima-grueso/RESULTADO.md), §3.
- Rule M without the restriction $b'<0$ was already false: 27 failures, all with large $\sigma$.
- A related Conjecture P12 (every geometry with weights 1 and 2 admits a mixed stack of thicknesses 1 and 2) is unproved.

**Conjecture P↑ (false).** *Statement* ([m-arriba/RESULTADO.md](avances-2026-11-28/m-arriba/RESULTADO.md), §7). If all units lie on one line $L_0$ with $a_0\ge1$, a system of clues (W33) exists.
- *Counterexample* (review of `m-arriba`, obs. 6). In $\mathrm{PG}(2,7)$, $L_0$ is a full line of 8 points: 7 units and one double ($a_0=1$, $u_0=7$). $X$ has 7 doubles ($x=7$). $n=23$, $K=9$; $L_0$ has maximum mass, tied with an odd line of mass 9.
  Data: $R^U=(15,2,1)$, $R^E=(2,1)$. After the anchors 7 rows remain; the system needs 8. A hand count and the reviewer's integer programming show that no system of clues exists.
- An all-thick stack exists there (MILP of `pesos-uno-y-dos`, verified by the reviewer). M↑ and Stanley hold for that $N$. The bicolour systems of the second round (W44) cover it.
- Without doubles on $L_0$ ($a_0=0$) the statement was already known to fail: a space in $\mathrm{PG}(2,11)$ with 11 units and 5 outer doubles.
- Proof type: hand count plus integer programming.
- AI review: "Conjetura P↑: Falsa" ([INFORME.md](revision/continuacion/m-arriba/INFORME.md), §0 and obs. 6). The author's second round accepts it (§10.4).

### Conjectures refuted on 29 November

**Conjecture 10.2 of dprima-grueso (tails) (false).** *Statement* ([dprima-grueso/RESULTADO.md](avances-2026-11-28/dprima-grueso/RESULTADO.md), §10.1). Let $S'$ be simple of rank 3 and $L_0'$ a line of maximum size. Run D′ with the ordering rules. Let $A(u_0)=\sum_j\min(r_j,r_{j-1},u_0)$. Then $A(u_0)\ge\min(B,C,b_{\rm ext})$ for all $u_0\ge1$ (notation of group (h); $b_{\rm ext}$ counts all lines of $S'$ missing $L_0'$).
- *Counterexample 1* (review `dprima-grueso-2`, obs. 6). $S'$ is the net of 7 parallel classes of $\mathrm{AG}(2,7)$: 49 points, the 48 affine lines of 7 directions, and 147 two-point lines. $L_0'$ is any 7-point line, $x=42$, $b_{\rm ext}=111$. With $u_0=4$: $A=83<84=C$. With $u_0=5$: $A=101<105$.
- *Counterexamples 2 and 3* (`colas`, §2.2). A projective plane of order 5 plus one point (32 points, $u_0=2$, $A=22<25$; this also refutes the version with $b^2_{\rm ext}$). $\mathrm{PG}(2,11)$ minus five lines in general position (83 points, $u_0=1$, $A=19<28$).
- *Consequence for real $N$* (obs. 8 of the review). Spaces $N$ with the hypotheses of Theorem 9.1 (W31) exist where its tail criterion fails: masses 102, 103 and 169, built on nets. Theorem 10.7 (W37) builds the stack there. So the entry "tail condition of Theorem 9.1 always: open, reduced to 10.2" of the source is false. Stanley is not in doubt.
- Proof type: computation (D′ runs, several independent programs).
- AI review: "Conjetura 10.2 (colas): falso" ([INFORME.md](revision/continuacion/dprima-grueso-2/INFORME.md)); the 32- and 83-point counterexamples: "confirmado" ([INFORME.md](revision/continuacion/colas-29/INFORME.md)).

**Conjecture 10.9 of dprima-grueso (loss) (false).** *Statement* ([dprima-grueso/RESULTADO.md](avances-2026-11-28/dprima-grueso/RESULTADO.md), §10.5). Let $S^\circ$ be simple of rank 3 with a maximum line. With the ordering rule, $\sum_j(U_j-\min(r_j,r_{j-1}))\le x-1$.
- *Counterexample* (`colas`, §7). 24 points $0,\dots,23$. $L_0=\{0,\dots,9\}$ and $L_1=\{0,10,11,\dots,18\}$. Eight 4-point lines: $\{3,15,20,21\}$, $\{4,18,22,23\}$, $\{6,11,21,23\}$, $\{6,13,19,22\}$, $\{7,17,21,22\}$, $\{8,18,19,20\}$, $\{9,12,19,21\}$, $\{9,14,20,23\}$.
  Nineteen 3-point lines: $\{1,11,20\}$, $\{1,15,23\}$, $\{1,17,19\}$, $\{1,18,21\}$, $\{2,12,20\}$, $\{2,15,22\}$, $\{2,16,23\}$, $\{3,10,19\}$, $\{3,12,22\}$, $\{3,17,23\}$, $\{4,10,20\}$, $\{4,13,21\}$, $\{5,14,22\}$, $\{5,15,19\}$, $\{6,17,20\}$, $\{7,10,23\}$, $\{7,16,20\}$, $\{8,16,22\}$, $\{9,10,22\}$. All other pairs are 2-point lines.
  $K=10$, $x=14$. The loss is $14>13=x-1$. A family gives loss $2J-2$ against $x-1=J+5$: the excess is unbounded.
- With another order of bricks this space loses 8. A 76-point space loses 43 against $x-1=42$ with every order of bricks.
- The correct bound is loss $\le\Omega\le\lfloor x/2\rfloor+\binom{J+1}2$ (W39, W40).
- AI review: "confirmado" for the 24-point and 76-point examples ([INFORME.md](revision/continuacion/colas-29/INFORME.md)). The reviewer adds a 10-point catalogue space where one order of bricks loses 5 against $x-1=4$; with the order of `dprima-grueso` it loses 2.

**Lemma 10.6 of dprima-grueso (migration of units) (false; not used).** *Statement* (§10.3). In a thin step, a middle unit can be moved right up to the shift point of the step (the last loser, or the removed unit).
- *Counterexample* (review `dprima-grueso-2`, obs. 13). Floor $(3,3,3,1)$ with three losers. The rule of §4 gives $(2,1,2,1,2,1)$. Moving the first unit just before the last loser gives $(2,2,1,1,2,1)$. The cut 4 has no old cut in $\{4,5\}$.
- Corrected form (reviewer): it holds if no other loser lies between the unit and the shift point.
- The lemma is not used in any proof. Theorems 10.5, 10.7 and 10.8 are not affected.
- AI review: "Lema 10.6 (migración): falso tal como está".

**Theorem 10.8 without the label hypothesis (false).** The statement of W38 without "distinct labels", keeping $u_0\ge6$ and at least $x-1$ even lines.
- With the ordering rules of `dprima-grueso` (`colas`, §8.3): an explicit $N$ of mass 100 ($x=31$, $u_0=38$, $a_0=0$, $E=156$, $N_{\rm par}=30$). $\sum_jv_j=744<745=Z$: no $c_j$ exist. With another order of bricks that $N$ gets a verified stack.
- With every order of bricks (review of `colas`, obs. 13): an explicit $N$ of mass 262 ($X$ is a 55-point line and a 21-point set; $u_0=110$, $a_0=0$, $x=76$, $E=961$, $N_{\rm par}=75=x-1$). $\sum_jv_j\le5140<5141=Z$ for all orders. This says nothing about G0 or Stanley for that $N$.
- AI review: mass 100 "confirmado"; mass 262 built by the reviewer ("resuelto: falso").

**Hypotheses FC and UC of the T3 note (false).** *Statements* ([t3/RESULTADO.md](avances-2026-11-29/t3/RESULTADO.md), §3.1 and §4.1). Lines have at most 3 points; weights are arbitrary; the deletion order is free.
FC: every point $p$ with $N-p$ of rank 3 is the first center of some nested real stack. UC: from every such $p$ there is a chain $(p_1=p,\dots,p_{k+1})$ of level at most 3 that is universal (every order of its last floor is sustained) or terminates.
- *Counterexample* (review `t3-29`). $\mathrm{AG}(2,3)$, weights $(50,46,41,2,14,1,29,23,31)$, first center 4. $N-4$ has rank 3. No nested real stack has $p_1=4$. The other eight points are first centers. T3 does not fall.
- Three programs decide it (two of the reviewer, one of the author used as control). UC fails at every level up to 7.
- The author's evidence had listed FC and UC without failures (119,097 pairs and 80,495 first centers).
- AI review: "UC (hipótesis): Falsa"; "FC (hipótesis): Falsa". Lemma 6 (UC implies FC) stays correct as an implication (W59), but its hypothesis is false.

**Conjecture B of m-arriba (false).** *Statement* ([m-arriba/RESULTADO.md](avances-2026-11-28/m-arriba/RESULTADO.md), §11.3). If all units lie on $L_0$ and $L_0$ has maximum mass, the bicolour D′ with strategy `OE` produces a bicolour system (conditions (B1) to (B4) of group (j)).
- *Counterexample* (W95, `bicolor`, §3.1). The dual of a hyperoval of $\mathrm{PG}(2,8)$: $n=65$, $K=9$, $u_0=9$, $x=28$. `OE` gives 11 odd chains with $D_O=119>b_O=63$, so (B3) fails. The bound (F4) on odd chains also fails.
- The stack exists anyway: (B3\*) holds and the stack of Theorem P‴ (W92) is verified against $h$. The reviewer also found a bicolour system with (B3) by integer programming. So G0 and Stanley hold for that $N$.
- Replaced by Conjecture B\* (open, §2).
- Earlier evidence for it (author, before the counterexample): 4,546 catalogue instances, 5,360 random ones with $n\le136$, and 36 nets. With the units on another line (case (b) of Lemma σ0), `OE` had already failed in 10 of 1,900 random instances. The per-floor route (F5) failed in 3 of 5,557.
- AI review: "Confirmado" ([INFORME.md](revision/continuacion/bicolor-29/INFORME.md)).

### Earlier refutations and failed rules

**Counterexamples to conjectures B and C.** These conjectures were stronger than A. Both are false. A remains open.
- *Conjecture B* (RESULTADO.md, §8): for every linear space and every total order of its points there is a stack type nested by dominance. Dominance: with points ordered from heaviest, $B$ is dominated by $A$ if $|B\cap[k]|\le|A\cap[k]|$ for all $k$.
  Counterexample: a 10-point restriction of PG(2,3) with a fixed order, and all of PG(2,3). Computer-assisted ([OBSTRUCCION_DOMINANCIA.md](continuacion-ponderada/raiz/OBSTRUCCION_DOMINANCIA.md)).
  For the 13-point order, eleven explicit stacks still cover every decreasing weight vector ([CONO_PG13.md](continuacion-ponderada/geometry/CONO_PG13.md)). W1 proves B up to 9 points.
- *Conjecture C* (RESULTADO.md, §8): for every loopless rank-3 matroid and every order of its points there is a stack in three directions with that deletion order.
  (i) [PALOMAR_CONJETURA_C.md](continuacion-ponderada/local/PALOMAR_CONJETURA_C.md): $z=(0,0)$, $x_i=(i,1)$, $a_i=(2i,2)$, weights $x_i=1$, $z=m$, $a_i=2m\,2^{i-1}$, delete $x_1,\dots,x_m$ first. No two of the $m$ rows share an axis; $m=4$ (nine classes, mass 128) refutes C. Hand proof.
  (ii) [C_NUEVE.md](continuacion-ponderada/raiz/C_NUEVE.md): nine rational points, weights $(2,1,1,1,1;7,3,5,1)$, deletion $1,2,3,4,0$. Computer-assisted (41 patterns). Another order gives a pure ideal.
  (iii) [OBSTRUCCION_C.md](continuacion-ponderada/raiz/OBSTRUCCION_C.md): seven exterior points and seven anchors, weights 1 and $8\cdot2^i$, deletion $p_0,\dots,p_6$.
- AI review: no verdict for these refutations in the review reports listed here. The inventory lists check programs inside the folder.

**Counterexamples to rules.** Each rule below fails. In every failure a pure ideal still exists.
- "Always delete the heaviest point": fails from 5 points (dominance version) and on Fano with lines of 3 points (8 of 1,500 weights) (RESULTADO.md, §9).
- "First center free, then the heaviest" (R1): fails with a 5-point line (7 points, weights 5,5,4,15,4,4,3) and with 4-point lines (10 points, mass 145) ([PROPUESTA.md](avances-2026-11-28/estrategia/PROPUESTA.md), §2.1; [rectas-de-tres/RESULTADO.md](avances-2026-11-28/rectas-de-tres/RESULTADO.md), §8).
- Decreasing or increasing group order, and "final line of maximum mass": refuted by hill climbing (PG(2,3), Fano) (PROPUESTA.md, §2.1).
- Rule R (free $L$, delete outside $L$ by nonincreasing weight): passed 496,449 exhaustive instances, then failed on Fano with mass 71 (PROPUESTA.md, §3).
- Rule Pa (first center from the two heaviest points): fails in variants A and B and in the free choice between them (rectas-de-tres-2/RESULTADO.md, §5). T3a was its conjecture.
- Rule M (weights 1 and 2, $b'<0$): fails on three 9-point spaces (dprima-grueso/RESULTADO.md, §3).
- Algorithm H (m-arriba): fails in 49 of 4,546 catalogue instances without its hypotheses (m-arriba/RESULTADO.md, §7).
- No stack type is common to a whole cone of weight orders: two witnesses on Fano (rectas-de-tres/RESULTADO.md, §7). With nearly equal weights, a common type exists on the geometries of W27.
- All-thin stacks fail when $b'<0$; all-thick stacks fail when $\sigma\ne0$ (pesos-uno-y-dos/RESULTADO.md, §9.2).
- Further failed rules are listed in [INTENTOS.md](continuacion-ponderada/INTENTOS.md) and the `INTENTOS.md` files of each folder under `avances-2026-11-28/`.


### Known cases with arbitrary weights (background)

This note is not checked against the original papers by a human. It records published cases that cover arbitrary parallel classes in corank 3.
- $N=M(K_4)$ with arbitrary weights: follows from Merino (2001), cographic matroids.
- $N$ transversal of rank 3: follows from Oh (2013), cotransversal matroids.
- At most 5 points: follows from Constantinescu, Kahle and Varbaro.

---

## 3. Sources

- First phase: [RESULTADO.md](RESULTADO.md), §7–9 and §15.
- Simple dual: [paper/simple_dual.tex](paper/simple_dual.tex); Spanish report [informe.md](continuacion-2026-11-27/informe.md), §6 for weights.
- Weighted continuation: [ESTADO.md](continuacion-ponderada/ESTADO.md), [RESUMEN_DE_LA_CONTINUACION.md](continuacion-ponderada/raiz/RESUMEN_DE_LA_CONTINUACION.md), inventory [INVENTARIO.md](revision/continuacion/INVENTARIO.md) (255 catalogued items).
- Advances of 28 November: [un-punto-pesado](avances-2026-11-28/un-punto-pesado/RESULTADO.md), [un-punto-pesado-2](avances-2026-11-28/un-punto-pesado-2/RESULTADO.md), [pesos-uno-y-dos](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md), [rectas-de-tres](avances-2026-11-28/rectas-de-tres/RESULTADO.md), [rectas-de-tres-2](avances-2026-11-28/rectas-de-tres-2/RESULTADO.md), [dprima-grueso](avances-2026-11-28/dprima-grueso/RESULTADO.md), [m-arriba](avances-2026-11-28/m-arriba/RESULTADO.md), [casi-iguales](avances-2026-11-28/casi-iguales/RESULTADO.md), [estrategia](avances-2026-11-28/estrategia/PROPUESTA.md).
- AI reviews: [un-punto](revision/continuacion/un-punto/INFORME.md), [dobles](revision/continuacion/dobles/INFORME.md), [nueve-diez](revision/continuacion/nueve-diez/INFORME.md), [avances](revision/continuacion/avances/INFORME.md), [avances-2](revision/continuacion/avances-2/INFORME.md), [rectas-de-tres](revision/continuacion/rectas-de-tres/INFORME.md), [un-punto-2](revision/continuacion/un-punto-2/INFORME.md), [dprima-grueso](revision/continuacion/dprima-grueso/INFORME.md), [rectas-de-tres-2](revision/continuacion/rectas-de-tres-2/INFORME.md), [m-arriba](revision/continuacion/m-arriba/INFORME.md).
- Advances of 29 November and their AI reviews: [colas](avances-2026-11-29/colas/RESULTADO.md) ([review](revision/continuacion/colas-29/INFORME.md)), [dos-capas](avances-2026-11-29/dos-capas/RESULTADO.md) ([review](revision/continuacion/dos-capas-29/INFORME.md)), [pared](avances-2026-11-29/pared/RESULTADO.md) ([part 1](revision/continuacion/pared-29/INFORME_parte1.md), [part 2](revision/continuacion/pared-29/INFORME_parte2.md)), [rayos](avances-2026-11-29/rayos/RESULTADO.md) ([part 1](revision/continuacion/rayos-29/INFORME_parte1.md), [part 2](revision/continuacion/rayos-29/INFORME_parte2.md)), [t3](avances-2026-11-29/t3/RESULTADO.md) ([review](revision/continuacion/t3-29/INFORME.md)), [general](avances-2026-11-29/general/RESULTADO.md) ([review](revision/continuacion/general-29/INFORME.md)), [arreglos](avances-2026-11-29/arreglos/RESULTADO.md) and [PRUEBA_COORDINADOR.md](avances-2026-11-29/arreglos/PRUEBA_COORDINADOR.md) (reviews [1](revision/continuacion/arreglos-29/INFORME.md), [2](revision/continuacion/arreglos-29/INFORME_2.md), [3](revision/continuacion/arreglos-29/INFORME_3.md); note [tropical_arrangements.tex](paper/tropical/tropical_arrangements.tex)), [algoritmo-t](avances-2026-11-29/algoritmo-t/RESULTADO.md) ([review](revision/continuacion/algoritmo-t-29/INFORME.md)), [bicolor](avances-2026-11-29/bicolor/RESULTADO.md) ([review](revision/continuacion/bicolor-29/INFORME.md)), [grobner](avances-2026-11-29/grobner/RESULTADO.md) (no review), [realizar](avances-2026-11-29/realizar/RESULTADO.md), [rectas-largas](avances-2026-11-29/rectas-largas/RESULTADO.md), [inflado](avances-2026-11-29/inflado/RESULTADO.md), [extension](avances-2026-11-29/extension/RESULTADO.md), [adversario](avances-2026-11-29/adversario/TROPICAL.md), [ar-generico](avances-2026-11-29/ar-generico/RESULTADO.md), [ar-induccion](avances-2026-11-29/ar-induccion/RESULTADO.md). Reviews: [realizar-29](revision/continuacion/realizar-29/INFORME.md), [rectas-largas-29](revision/continuacion/rectas-largas-29/INFORME.md) (also ar-induccion), [ultimas-29](revision/continuacion/ultimas-29/INFORME.md) (inflado, extension, grobner).
- Later rounds of 28 November notes: reviews [dprima-grueso-2](revision/continuacion/dprima-grueso-2/INFORME.md), [m-arriba-2](revision/continuacion/m-arriba-2/INFORME.md), [un-punto-3](revision/continuacion/un-punto-3/INFORME.md), [rectas-de-tres-3](revision/continuacion/rectas-de-tres-3/INFORME.md); independent verification [nueve-completo](revision/continuacion/nueve-completo/INFORME.md).

Reproducibility is not correctness. The inventory reran 464 controls without failure. That shows the programs reproduce their logs, not that the reductions are right.
