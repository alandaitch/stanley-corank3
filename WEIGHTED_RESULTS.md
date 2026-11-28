# Corank three with parallel classes: statements of the partial results

**Status of this document.** AI systems (Claude and Codex) produced every result listed here.
AI systems also wrote every review cited here. No human has verified any statement, proof or program.
"Proved" in a verdict means that one AI reviewer redid the argument and found no error.
This document adds no result and no proof. It restates claims from the repository in English.
"Review pending" means that no final independent review exists yet. Treat those entries as unreviewed claims.
Each statement was checked against its source. Ambiguities in the sources are flagged as **Note**.
All paths are relative to the root of the repository.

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

Thirty-four entries follow: W1 to W25 in sections (a) to (f), and W26 to W34 in section (g). Each gives the statement, the proof type, the AI verdict quoted from the review, and the source.
Verdicts are quoted in Spanish, with a translation. "probado salvo detalles" means "proved up to details".

### (a) Few parallel classes

**W1 (Theorem 2 of RESULTADO.md).** Let $N$ be a loopless matroid of rank 3 with at most 9 parallel classes, of arbitrary sizes. Then $N$ admits a nested real stack.
*Corollary 1.* If $M$ has corank 3, no coloops, and $M^*$ has at most 9 parallel classes, the $h$-vector of $M$ is a pure O-sequence.
*Corollary 2.* Every matroid of corank 3 without coloops on at most 10 elements satisfies Stanley's conjecture.
- Proof type: computer-assisted. The corollary of RESULTADO.md, §5 (dominance) reduces the claim to labelled linear spaces. Program `revision/domlabel.cpp` checks dominance-nested stack types on all 50,166,353 labelled rank-3 spaces on 9 points. Corollary 2 also uses the 5,249 simple 10-point matroids with unit weights.
- AI review: RESULTADO.md, §7: a second agent redid the hand lemmas and "escribió su propia prueba sin z3 hasta 8 puntos" (wrote its own z3-free proof up to 8 points). The 9-point case rests on `domlabel.cpp` alone. The nueve-diez review: "No detecté errores. No rehíce su enumeración completa." (No errors found; the full enumeration was not redone.) ([INFORME.md](revision/continuacion/nueve-diez/INFORME.md), §(d)).
- Source: [RESULTADO.md](RESULTADO.md), §7.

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
- Note: the file treats exactly five exterior classes. Lines with six or more classes need [CUATRO_EXTERIORES.md](continuacion-ponderada/local/CUATRO_EXTERIORES.md) or [MARCO_SIN_INTERIOR.md](continuacion-ponderada/local/MARCO_SIN_INTERIOR.md). The inventory says this step "no está escrito" in the ten-class file (item I8 of [INVENTARIO.md](revision/continuacion/INVENTARIO.md)).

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
`rectas-de-tres-2` has only a draft report, which is incomplete ([INFORME.md](revision/continuacion/rectas-de-tres-2/INFORME.md)). Its verdicts are not final here.
`m-arriba` has no independent review. Its note says: "Las pruebas son nuevas. No tienen revisión independiente."

**W26 (Lemmas S, R and D of rectas-de-tres-2).** *Lemma S.* Reversing the block order on every floor of a stack gives a nested stack if and only if the original is nested.
*Hypothesis (CI).* $N$ has $m$ points and lines of at most 3 points. Let $w_0$ be the minimum weight and $D$ the difference between the maximum and minimum weight. Write $a_x=w_0+\varepsilon_x$ with $0\le\varepsilon_x\le D$, and suppose $w_0>(m-2)D$.
*Lemma R.* Under (CI), fix a stack with R1 from floor 2 and a transition $s$ with $q=p_{s+1}$. Let $U$ be the set of sizes of the lower prefixes and $T_t$ the lower prefix of size $t$. The cut of an upper prefix $S$ of size $l$ lies in a window if and only if one of these holds: (a) $l\in U$ and $l+1\in U$; (b) $l\in U$ and $\varepsilon(S)\le\varepsilon(T_l)$; (c) $l+1\in U$ and $\varepsilon(S)+\varepsilon_q\ge\varepsilon(T_{l+1})$. Also $l\in U$ or $l+1\in U$.
*Lemma D.* Order the points by non-increasing weight. For sets $X,Y$ of equal size, $\varepsilon(X)\ge\varepsilon(Y)$ for every $\varepsilon$ of the rank cone if and only if $|X\cap\mathrm{Top}_r|\ge|Y\cap\mathrm{Top}_r|$ for all $r$. The converse needs $D>0$.
- Proof type: by hand. Control in the draft review: 20,000 random cases and 417,895 upper cuts for Lemma R, 0 disagreements.
- AI review: pending. The draft report lists Lemmas S and R as "Probado" and Lemma D as "Probado salvo detalles". The draft is incomplete.
- Source: [rectas-de-tres-2/RESULTADO.md](avances-2026-11-28/rectas-de-tres-2/RESULTADO.md), §1–3.

**W27 (Theorem D and Corollary D1, nearly equal weights).** Let $N$ have lines of at most 3 points. Suppose $N$ has 5 to 8 points and rank 3, or $N=\mathrm{AG}(2,3)$. Let the weights satisfy (CI). Let $h_1,h_2$ be the two heaviest points, ties broken by number. Take as first center the third point of the line $h_1h_2$. If that line has no third point, take $h_1$ or $h_2$: one of the two works. Then apply R1. Then $N$ admits a nested real stack with that deletion order.
*Corollary D1.* In these geometries each nearly equal rank cone has a common stack type.
- Proof type: computer-assisted, exhaustive over rank orders. Catalogue of 5 to 7 points: 23 geometries, 75,240 rank orders. Catalogue of 8 points: 32 geometries, 1,290,240 rank orders. AG(2,3): 362,880 orders. Control: 300 of 300 stacks nested and 300 ideals correct against $h$.
- AI review: pending. The draft report lists Theorem D as "Probado salvo detalles" and Corollary D1 as "Probado". The draft is incomplete.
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
- AI review: pending. No independent review.
- Source: [m-arriba/RESULTADO.md](avances-2026-11-28/m-arriba/RESULTADO.md), §2.

**W33 (Theorem P of m-arriba, systems of beam clues).** Let all units lie on $L_0$, with $u_0\ge1$. A *system of clues* is a set of chains (normal ones and $u_0$ clue chains) with conditions (P1) to (P3) on sums per level and on rows of the board. A system of clues gives an all-thick PVE that ends in $L_0$ and realizes $H_N$. Then the $h$-vector of $N^*$ is a pure O-sequence.
- Proof type: by hand. Control: every stack found passed the verifier.
- AI review: pending. No independent review.
- Source: [m-arriba/RESULTADO.md](avances-2026-11-28/m-arriba/RESULTADO.md), §3.
- Note: this "Theorem P" differs from the wall conjecture (Conjecture P) and from Lemma P (W23, W29).

**W34 (Theorem H of m-arriba and Corollaries H.1 and H.2).** *Theorem H.* Let all units lie on $L_0$ with $u_0\ge1$. Let $Z$, $J_E$, $\delta$, $|\mathcal E|$ and $x$ be as in the source. Suppose (H1) $a_0\ge J_E+1+\delta$; (H2) $|\mathcal E|\ge\lfloor x/2\rfloor+\binom Z2+Z$; (H3) $x\ge Z+1$. Then Algorithm H builds a system of clues, and $h$ is a pure O-sequence. $L_0$ need not have maximum mass.
*Corollary H.1.* If $a_0\ge Z+1$ and $x\ge Z(J_E+1)$, Stanley's conjecture holds for $N^*$. It is an infinite family with masses of 7 or more.
*Corollary H.2.* Let $N_0=N-U_e$ have an all-thick PVE ending in $L_0$. Let $z_1,\dots,z_r$ order $U_e$ so that for $i<r$ every line through $z_i$ in $N-\{z_1,\dots,z_{i-1}\}$ has mass at most 3, and every line through $z_r$ in $N_0\cup\{z_r\}$ has mass at most 4. Then a PVE with $r$ thin floors below and $x$ thick floors above realizes $H_N$.
- Proof type: by hand. Control: 1,824 instances with the hypotheses of H, 0 failures. H.2: 793 stacks built, 793 correct.
- AI review: pending. No independent review.
- Source: [m-arriba/RESULTADO.md](avances-2026-11-28/m-arriba/RESULTADO.md), §4–6.
- Note: this "Theorem H" differs from statement H of the heavy-point notes (W23). Algorithm H is not universal: 49 failures in 4,546 catalogue instances.

---

## 2. Open conjectures and their evidence

None of the open conjectures below has a general proof. No counterexample to Stanley's conjecture appeared in any search.
Two conjectures of the first round, T3a and 10.4, are false. They have their own subsection after the open ones.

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
- Note: the source writes $E(\pi_p)$ without fixing $\pi_p$; Corollary P1 uses "some order".

**Conjecture T3** ([rectas-de-tres/RESULTADO.md](avances-2026-11-28/rectas-de-tres/RESULTADO.md), §6). Suppose every line has at most 3 points. Rule R1: the first center is free; afterwards delete a point of maximum weight. Conjecture: R1 admits a nested real stack for some first center.
- Evidence: 0 failures in 32,000 instances and 410,000 directed evaluations.
- T3 survives every counterexample to T3a: other first centers give a stack ([rectas-de-tres-2/RESULTADO.md](avances-2026-11-28/rectas-de-tres-2/RESULTADO.md), §5).
- The exact open case: floors with three or more heavy blocks. The nearly equal regime reduces to a finite rank problem (W26).
- AI review: none for T3. The review of `rectas-de-tres-2` is pending.

**Conjecture M↑** ([dprima-grueso/RESULTADO.md](avances-2026-11-28/dprima-grueso/RESULTADO.md), §4). Weights lie in $\{1,2\}$. Rule M↑ uses the same number $g$ of thick floors as rule M, with the thin floors at the bottom and the thick floors on top. Conjecture: if $b'<0$, rule M↑ admits a PVE.
- Proved context: Proposition 4.1: the budget of Lemma B allows M↑ if and only if $\sigma\le n-1$ ($H$ odd), or $\sigma\le2n-4$ ($H$ even, $\sigma>0$). Verdict "probado".
- Evidence (author): 3,391 of 3,391 catalogue profiles with $b'<0$, and 300 of 300 geometries of $\mathrm{PG}(2,q)$, $q\in\{3,5,7\}$, $n\le30$, all verified against $h$.
- Evidence (reviewer): 400 catalogue profiles and 3,000 random spaces of 10 to 14 points, all verified; no infeasible case.
- AI review: "Conjetura M↑: no probado (conjetura; sin contraejemplo)" ([INFORME.md](revision/continuacion/dprima-grueso/INFORME.md)).
- Partial results: the author claims M↑ in two families, Theorem H and Corollary H.2 (W34). Their review is pending. The general case is open ([m-arriba/RESULTADO.md](avances-2026-11-28/m-arriba/RESULTADO.md), §8).

**Conjecture G0** ([dprima-grueso/RESULTADO.md](avances-2026-11-28/dprima-grueso/RESULTADO.md), §7). If $H$ is even and $\sigma=0$, an all-thick PVE exists.
- Evidence: 1,108 of 1,108 catalogue profiles with $b'<0$, $H$ even and $\sigma=0$.
- Evidence (reviewer): 400 catalogue profiles and 656 random cases, all verified.
- AI review: "Conjetura G0: no probado (conjetura; sin contraejemplo)".
- By Lemma σ0 (W32), for $U_e$ even, $\sigma=0$ means that the units are collinear. Theorem 9.1 (W31) and Theorem H (W34) treat parts of it.
- Note: G0 literally asks the stack to end in the line of maximum mass. In case (b) of Lemma σ0 that form stays open.

**Conjecture P↑** ([m-arriba/RESULTADO.md](avances-2026-11-28/m-arriba/RESULTADO.md), §7). If all units lie on one line $L_0$ with $a_0\ge1$, a system of clues exists.
- By Theorem P (W33), it implies Stanley for such $N$.
- Evidence: 6,826 of 6,826 instances with $u_0\ge1$, $a_0\ge1$ and $L_0$ of maximum mass (4,012 catalogue, 2,814 random).
- Without doubles on $L_0$ ($a_0=0$) the statement is false: a space in $\mathrm{PG}(2,11)$ with 11 units and 5 outer doubles has no system of clues. M↑ still holds there (a stack found by integer programming).
- AI review: pending.

### Conjectures refuted on 28 November

**Conjecture T3a (false).** *Statement.* Suppose every line has at most 3 points. Let $h_1,h_2$ be the two heaviest points. Rule Pa: if the line $h_1h_2$ has a third point, it is the first center; otherwise the first center is $h_1$ (variant A) or $h_2$ (variant B); afterwards R1 applies. Conjecture: Pa admits a nested real stack ([rectas-de-tres/RESULTADO.md](avances-2026-11-28/rectas-de-tres/RESULTADO.md), §6).
- *Counterexample.* Nine points. Points 2 to 8 form a Fano plane. Lines of 3 points: $\{0,1,8\}$, $\{2,3,8\}$, $\{2,4,7\}$, $\{2,5,6\}$, $\{3,4,6\}$, $\{3,5,7\}$, $\{4,5,8\}$, $\{6,7,8\}$. Weights $(114,129,123,118,124,116,113,121,126)$, mass 1,084, satisfying (CI). Pa starts at point 0 and deletes $0,1,8,4,2,7,3$. Three programs find no nested real stack. The first centers 1 to 8 give R1 stacks, so T3 does not fall.
- Variant A fails with 8 points and weights $(50,46,45,44,49,48,47,43)$. Variant B fails with 10 points. A free choice between A and B fails with 9 points. Three programs of the author decide variant A.
- Proof type: computation (the stack search, no ideal needed for a counterexample).
- AI review: pending. The draft report confirms the counterexamples but is incomplete.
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

---

## 3. Sources

- First phase: [RESULTADO.md](RESULTADO.md), §7–9 and §15.
- Simple dual: [paper/simple_dual.tex](paper/simple_dual.tex); Spanish report [informe.md](continuacion-2026-11-27/informe.md), §6 for weights.
- Weighted continuation: [ESTADO.md](continuacion-ponderada/ESTADO.md), [RESUMEN_DE_LA_CONTINUACION.md](continuacion-ponderada/raiz/RESUMEN_DE_LA_CONTINUACION.md), inventory [INVENTARIO.md](revision/continuacion/INVENTARIO.md) (255 catalogued items).
- Advances of 28 November: [un-punto-pesado](avances-2026-11-28/un-punto-pesado/RESULTADO.md), [un-punto-pesado-2](avances-2026-11-28/un-punto-pesado-2/RESULTADO.md), [pesos-uno-y-dos](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md), [rectas-de-tres](avances-2026-11-28/rectas-de-tres/RESULTADO.md), [rectas-de-tres-2](avances-2026-11-28/rectas-de-tres-2/RESULTADO.md), [dprima-grueso](avances-2026-11-28/dprima-grueso/RESULTADO.md), [m-arriba](avances-2026-11-28/m-arriba/RESULTADO.md), [casi-iguales](avances-2026-11-28/casi-iguales/RESULTADO.md), [estrategia](avances-2026-11-28/estrategia/PROPUESTA.md).
- AI reviews: [un-punto](revision/continuacion/un-punto/INFORME.md), [dobles](revision/continuacion/dobles/INFORME.md), [nueve-diez](revision/continuacion/nueve-diez/INFORME.md), [avances](revision/continuacion/avances/INFORME.md), [avances-2](revision/continuacion/avances-2/INFORME.md), [rectas-de-tres](revision/continuacion/rectas-de-tres/INFORME.md), [un-punto-2](revision/continuacion/un-punto-2/INFORME.md), [dprima-grueso](revision/continuacion/dprima-grueso/INFORME.md). The report of [rectas-de-tres-2](revision/continuacion/rectas-de-tres-2/INFORME.md) is a draft and is incomplete.

Reproducibility is not correctness. The inventory reran 464 controls without failure. That shows the programs reproduce their logs, not that the reductions are right.
