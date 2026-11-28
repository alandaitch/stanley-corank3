# Corank three with parallel classes: statements of the partial results

**Status of this document.** AI systems (Claude and Codex) produced every result listed here.
AI systems also wrote every review cited here. No human has verified any statement, proof or program.
"Proved" in a verdict means that one AI reviewer redid the argument and found no error.
This document adds no result and no proof. It restates claims from the repository in English.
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

Twenty-five entries follow. Each gives the statement, the proof type, the AI verdict quoted from the review, and the source.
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

---

## 2. Open conjectures and their evidence

None of the following has a proof. No counterexample to Stanley's conjecture appeared in any search.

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

**Conjecture T3a** ([rectas-de-tres/RESULTADO.md](avances-2026-11-28/rectas-de-tres/RESULTADO.md), §6). Suppose every line has at most 3 points. Let $h_1,h_2$ be the two heaviest points. Rule Pa: if the line $h_1h_2$ has a third point, it is the first center; otherwise the first center is $h_1$ (variant A) or $h_2$ (variant B); afterwards R1 applies. Conjecture: Pa admits a nested real stack.
- Correction: variant A is false (8 points, near-equal weights). The corrected T3a says that one of $h_1$, $h_2$ works, with no known fixed choice ([rectas-de-tres-2/RESULTADO.md](avances-2026-11-28/rectas-de-tres-2/RESULTADO.md), §5).
- Evidence: 0 failures in 33,000 instances up to 27 points with general weights; STS(21), STS(25), STS(27) samples. The companion T3 (rule R1 with free first center) had 0 failures in 32,000 instances and 410,000 directed evaluations.
- Proved by exhaustive computation for near-equal weights on all geometries of 5 to 8 points and AG(2,3) ("Teorema D" of rectas-de-tres-2, no AI review listed).
- Open case named in the source: floors with three or more heavy blocks, which includes all near-equal weights.

**Conjecture 10.4 (rule M for $b'<0$)** ([pesos-uno-y-dos/RESULTADO.md](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md), §10.3). Weights lie in $\{1,2\}$. Let $t$ be the number of doubles, $u_L$ the number of units on $L$, $H=n-K$, $h=\lfloor H/2\rfloor$ and
$$\sigma=t+\sum_L\lfloor u_L/2\rfloor-\lfloor K/2\rfloor-h .$$
Rule M: put $g=\lfloor H/2\rfloor$ floors of thickness 2 at the bottom; if $H$ is even and $\sigma>0$, put $g=H/2-1$; thin floors go on top.
Conjecture: if $b'<0$ (with $b'$ as in W15), a PVE with $g$ thick floors at the bottom exists.
- Proved context: Proposition 9.1 (if $H$ is even, an all-thick PVE with terminal mass $K$ exists only if $\sigma=0$) and Proposition 10.3 ($\sigma\ge0$). Both "probado" ([INFORME.md](revision/continuacion/avances-2/INFORME.md), §1).
- Evidence: rule M gave a verified stack in 75 of 75 profiles with $b'<0$ and matched the feasible maximum in 40 of 40.
- Rule M without the restriction $b'<0$ is false: 27 failures, all with large $\sigma$.
- AI review: "Regla M y Conjetura 10.4: no probado (evidencia del autor; no la reproduje)".
- A related Conjecture P12 (every geometry with weights 1 and 2 admits a mixed stack of thicknesses 1 and 2) is also unproved.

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
- No stack type is common to a whole cone of weight orders: two witnesses on Fano (rectas-de-tres/RESULTADO.md, §7).
- All-thin stacks fail when $b'<0$; all-thick stacks fail when $\sigma\ne0$ (pesos-uno-y-dos/RESULTADO.md, §9.2).
- Further failed rules are listed in [INTENTOS.md](continuacion-ponderada/INTENTOS.md) and the `INTENTOS.md` files of each folder under `avances-2026-11-28/`.

---

## 3. Sources

- First phase: [RESULTADO.md](RESULTADO.md), §7–9 and §15.
- Simple dual: [paper/simple_dual.tex](paper/simple_dual.tex); Spanish report [informe.md](continuacion-2026-11-27/informe.md), §6 for weights.
- Weighted continuation: [ESTADO.md](continuacion-ponderada/ESTADO.md), [RESUMEN_DE_LA_CONTINUACION.md](continuacion-ponderada/raiz/RESUMEN_DE_LA_CONTINUACION.md), inventory [INVENTARIO.md](revision/continuacion/INVENTARIO.md) (255 catalogued items).
- Advances of 28 November: [un-punto-pesado](avances-2026-11-28/un-punto-pesado/RESULTADO.md), [un-punto-pesado-2](avances-2026-11-28/un-punto-pesado-2/RESULTADO.md), [pesos-uno-y-dos](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md), [rectas-de-tres](avances-2026-11-28/rectas-de-tres/RESULTADO.md), [rectas-de-tres-2](avances-2026-11-28/rectas-de-tres-2/RESULTADO.md), [casi-iguales](avances-2026-11-28/casi-iguales/RESULTADO.md), [estrategia](avances-2026-11-28/estrategia/PROPUESTA.md).
- AI reviews: [un-punto](revision/continuacion/un-punto/INFORME.md), [dobles](revision/continuacion/dobles/INFORME.md), [nueve-diez](revision/continuacion/nueve-diez/INFORME.md), [avances](revision/continuacion/avances/INFORME.md), [avances-2](revision/continuacion/avances-2/INFORME.md), [rectas-de-tres](revision/continuacion/rectas-de-tres/INFORME.md), [un-punto-2](revision/continuacion/un-punto-2/INFORME.md).

Reproducibility is not correctness. The inventory reran 464 controls without failure. That shows the programs reproduce their logs, not that the reductions are right.
