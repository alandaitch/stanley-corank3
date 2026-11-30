# Hiperplano 6-dimensional de Fano y no-Fano, obstrucción de 8 rectas y Lema de Aristas Tropicales

Fecha: 29 de noviembre de 2026. Autor: un sistema de IA (continuación del PR #1, rama `cursor/puntos-privados-2751`). Ningún humano revisó este texto.
"Probado" significa: demostración escrita y verificable aquí, sin revisión humana independiente.
Convenciones de `../arreglos/RESULTADO.md` (§1–§2) y `RESULTADO.md` (Lema N y Lema N′).

---

## 0. Resumen y tabla de estados

| # | Enunciado | Estado |
|---|---|---|
| HF-1 | **Teorema HF (Fano):** todo vector de pesos $a \in \mathbb{Z}_{>0}^7$ de Fano con una terna no colineal $\{p,q,r\}$ tal que $a_r = a_p + a_q$ se realiza por el arreglo explícito de 8 rectas $A_{\text{Fano}}$ (ápices de un dígito). Unifica y generaliza los casos `(1,…,7)` y primos de `../fano-generico` a un hiperplano 6-dimensional completo. | **probado sin computadora** (condicional al Teorema A de `../arreglos` y al Lema N); verificado por 3 evaluadores independientes en `control_fano_ar.py` |
| HF-2 | **Teorema HF (no-Fano):** moviendo un solo ápice de $A_{\text{Fano}}$, $A_{\text{no-Fano}}$ realiza el plano no-Fano para todo vector de pesos $a \in \mathbb{Z}_{>0}^7$ con $a_r = a_p + a_q$ en una terna $\{p,q,r\}$ disjunta de la recta rota. | **probado sin computadora** (condicional al Teorema A y al Lema N); verificado por 3 evaluadores independientes |
| HF-3 | Al borrar la recta `0` de $A_{\text{Fano}}$ queda un arreglo de 7 rectas sobre 3 columnas verticales que realiza exactamente $M(K_4)$ con masas de columnas $(a_1+a_3, a_4+a_5, a_2+a_6)$ (realización explícita de la fórmula C5). | **probado sin computadora**; verificado en `control_fano_ar.py` |
| OB-8 | **Teorema OB-8:** ningún arreglo de 8 rectas con pesos $b = (A,B,C,D,E,t,t,t)$ realiza genéricamente $\text{Fano}(A,B,C,D,E,t,2t)$, y ningún arreglo de 8 rectas con pesos $b = (A,B,C,D,E,v,v,w)$ realiza genéricamente $\text{Fano}(A,B,C,D,E,v,v+w)$ en el cono abierto $a_6 > a_5$. | **probado sin computadora** (clasificación completa en 81 nervios / 8 clases + pruebas sin computadora para las 8 clases; verificado en `control_fano_ar.py`) |
| PB | **Problema B de `RESULTADO.md` §4:** existen 8 esquinas de grado 124 cuya unión de cajas tiene función de Hilbert exacta $h(\text{Fano}, 2^p)$ (también exhibidas para `odd` y `norel`). | **probado con cómputo exacto** (`control_fano_ar.py`, `control_fano_ar.log`) |
| AT | **Lema de Aristas Tropicales (Lema AT):** en todo arreglo tropical $A$ (sin PG, cantidad y pesos arbitrarios), todo multigrado estrictamente positivo $m \in \mathbb{Z}_{>0}^3$ con $\beta_{2,m}(R/I_A) > 0$ cumple $m = \min(F_1, F_2)$ para dos cajas del zócalo $F_1, F_2$ que comparten al menos una coordenada. | **probado sin computadora** (condicional al Teorema A de `../arreglos`) |
| PA | **Pilas reales anidadas $\not\implies$ AR:** ninguna de las 22.486 pilas reales anidadas de `(Fano, 2^p)`, ninguna de las 46.812 de `(Fano, odd)` y ninguna de las 26.428 de `(Fano, norel)` puede ser $\Gamma_A$ de ningún arreglo tropical (de cualquier cantidad de rectas y pesos). En cambio, para `(Fano, primos)` pasan exactamente 4 de 56.770 (y el propio $A_{\text{Fano}}$ realiza `(Fano, primos)` con un ideal de 8 cajas que no es pila real anidada). | **probado por enumeración completa + Lema AT** (`control_fano_ar.py`, `control_fano_ar.log`) |
| E1 | Exploraciones MILP (cota de escala en $[0,200]$) en familias simbólicas de 8 rectas colineal ($a_r = a_p + a_q$ en recta: 0/49) y 9 rectas con 7 caras maximales ($a_6 = u+v+w$ en 7 variables: 0/112; $a_6 = u+v+w$ en 3 órbitas: 0/363; $(t,2t,4t)$: 0/2.400); búsqueda C por nervio (`busca_nervio.c`) y 3 columnas: mejor $d = 8$ en `2^p` y `norel`, $d = 6$ en `odd`. | **evidencia computacional** (no concluyente sin cota libre de escala) |
| AR | **Conjetura AR literal** para `(Fano, 2^p)`, `(Fano, odd)` y `(Fano, norel)`. | **abierto** |

---

## 1. Teorema HF: hiperplano 6-dimensional para Fano y no-Fano

Trabajamos en coordenadas afines $(x, y) = (q_1 - q_3,\, q_2 - q_3)$ de $P = \mathbb{R}^3 / \mathbb{R}(1,1,1)$ con convención $\max$: la recta tropical $L_c$ de ápice $c = (c_x, c_y)$ es la unión de los tres rayos cerrados:
- rayo oeste $\bar\rho_W(c) = \{(x, c_y) : x \le c_x\}$ (dirección $e_1$, separa sectores 2 y 3),
- rayo sur $\bar\rho_S(c) = \{(c_x, y) : y \le c_y\}$ (dirección $e_2$, separa sectores 1 y 3),
- rayo noreste $\bar\rho_{NE}(c) = \{(c_x + t, c_y + t) : t \ge 0\}$ (dirección $-e_3$, separa sectores 1 y 2).

Fijemos el plano de Fano sobre $\{0,1,2,3,4,5,6\}$ con las 7 rectas
$$\{0,1,3\},\quad \{2,3,4\},\quad \{0,4,5\},\quad \{0,2,6\},\quad \{3,5,6\},\quad \{1,2,5\},\quad \{1,4,6\}.$$
Notá que $\{4, 5, 6\}$ es una terna **no colineal**. Como $\mathrm{GL}_3(\mathbb{F}_2)$ actúa transitivamente sobre las ternas no colineales ordenadas de Fano, toda terna no colineal $\{p, q, r\}$ con $a_r = a_p + a_q$ se lleva a $\{4, 5, 6\}$ con $a_4 = u$, $a_5 = v$, $a_6 = u + v$.

**Teorema HF-1 (Fano; probado sin computadora, condicional al Teorema A y al Lema N).**
*Sean $a_0, a_1, a_2, a_3, u, v \in \mathbb{Z}_{>0}$ arbitrarios y sea $a = (a_0, a_1, a_2, a_3, u, v, u + v)$ un vector de pesos sobre Fano. Considérese el arreglo $A_{\text{Fano}}$ de 8 rectas tropicales con ápices*
$$c_0 = (5,0),\quad c_1 = (3,4),\quad c_2 = (0,9),\quad c_3 = (3,2),\quad c_4 = (2,10),\quad c_5 = (0,2),\quad c_6 = (2,4),\quad c_7 = (0,0)$$
*y vector de pesos $b = (a_0, a_1, a_2, a_3, u, u, v, v)$. Entonces $K_{A_{\text{Fano}}}(b) = K_{\text{Fano}}(a)$, $\operatorname{Hilb}(R / I_{A_{\text{Fano}}}) = H_{(\text{Fano}, a)}$ y $\Gamma_{A_{\text{Fano}}}$ es un ideal de orden puro que certifica $(\text{Fano}, a)^*$.*

*Demostración.*
1. *Cálculo exacto del nervio $C = C(A_{\text{Fano}})$.*
   Los 8 ápices tienen coordenadas $x \in \{0, 2, 3, 5\}$, $y \in \{0, 2, 4, 9, 10\}$ y $x - y \in \{-10, -9, -2, -1, 0, 1, 5\}$:
   - Columna $x = 0$: $c_2 = (0,9)$, $c_5 = (0,2)$, $c_7 = (0,0)$ (rayos sur superpuestos sobre $x = 0$).
   - Columna $x = 2$: $c_4 = (2,10)$, $c_6 = (2,4)$ (rayos sur superpuestos sobre $x = 2$).
   - Columna $x = 3$: $c_1 = (3,4)$, $c_3 = (3,2)$ (rayos sur superpuestos sobre $x = 3$).
   - Fila $y = 0$: rayo oeste de $c_0 = (5,0)$ corta las tres columnas en $(3,0), (2,0), (0,0)$.
   - Fila $y = 2$: rayo oeste de $c_3 = (3,2)$ corta en $(2,2)$ y $(0,2)$.
   - Fila $y = 4$: rayo oeste de $c_1 = (3,4)$ corta en $(2,4)$ y $(0,4)$, superpuesto con el rayo oeste de $c_6 = (2,4)$ en $(0,4)$.
   - Diagonales NE: $\bar\rho_{NE}(c_7) = \{x - y = 0, x \ge 0\}$ pasa por $(2,2)$ (pero no por $(3,4)$, $(3,2)$ ni $(5,0)$); $\bar\rho_{NE}(c_5) = \{x - y = -2, x \ge 0\}$ pasa por $(2,4)$ (pero no por $(3,4)$). Los demás rayos NE nacen con $x - y \in \{-10, -9, -2, -1, 1, 5\}$ y no coinciden con ninguna otra recta.

   Por inspección directa de todos los cruces y solapamientos, las caras maximales de tamaño $\ge 3$ de $C$ son exactamente siete:
   - en $(3,0)$: $M_0 = \{0, 1, 3\}$ (masa $a_0 + a_1 + a_3$),
   - en $(0,2)$: $M_1 = \{2, 3, 5\}$ (masa $a_2 + a_3 + u$),
   - en $(2,0)$: $M_2 = \{0, 4, 6\}$ (masa $a_0 + u + v$),
   - en $(0,0)$: $M_3 = \{0, 2, 5, 7\}$ (masa $a_0 + a_2 + u + v = a_0 + a_2 + a_6$),
   - en $(2,2)$: $M_4 = \{3, 4, 6, 7\}$ (masa $a_3 + u + 2v = a_3 + a_5 + a_6$),
   - en $(0,4)$: $M_5 = \{1, 2, 6\}$ (masa $a_1 + a_2 + v$),
   - en $(2,4)$: $M_6 = \{1, 4, 5, 6\}$ (masa $a_1 + 2u + v = a_1 + a_4 + a_6$).

   Como todo par de rectas pertenece a $C$ (Lema N (iv)), las caras maximales de tamaño $2$ son los pares no contenidos en ningún $M_i$, a saber:
   $$\{2, 4\} \text{ (cruce de } \bar\rho_S(c_4) \text{ o } \bar\rho_{NE}(c_2) \text{ con } L_4\text{)}, \qquad \{1, 7\} \text{ (cruce en } (3,3)\text{)}.$$
   (Los demás 26 pares de $\binom{8}{2} = 28$ están contenidos en al menos un $M_i$.)

2. *Evaluación de $\Phi_{A_{\text{Fano}}}(Q) = \sum_{S \in C,\, S \supseteq Q} (-1)^{|S \setminus Q|}$ (Lema N).*
   - $|Q| \ge 3$: las siete caras maximales $M_0, \dots, M_6$ tienen $\Phi = +1$. Ningún otro subconjunto de tamaño $\ge 3$ aparece en dos $M_i$ distintos salvo subconjuntos de tamaño $\le 2$ (verificación directa: las intersecciones $M_i \cap M_j$ tienen tamaño $\le 2$, siendo $\{4, 6\}$ la única pareja que aparece en tres caras $M_2, M_4, M_6$, mientras $\{1,6\}$ aparece en $M_5, M_6$ y $\{2,5\}$ en $M_1, M_3$; ninguna otra pareja aparece en dos caras). Luego todo $Q$ con $|Q| \ge 3$ distinto de $M_0, \dots, M_6$ tiene $\Phi(Q) = 0$.
   - $|Q| = 2$:
     - Caras maximales: $\Phi(\{2,4\}) = +1$, $\Phi(\{1,7\}) = +1$.
     - Parejas en una sola $M_i$: el link en $C$ es un símplice no vacío, luego $\Phi = 0$.
     - Parejas en dos $M_i$ (con $M_i \cap M_j = Q$): $\Phi(\{2,5\}) = 1 - 2 = -1$ y $\Phi(\{1,6\}) = 1 - 2 = -1$.
     - Pareja en tres $M_i$: $M_2 \cap M_4 = M_2 \cap M_6 = M_4 \cap M_6 = \{4,6\}$, luego $\Phi(\{4,6\}) = 1 - 3 = -2$.
   - $|Q| = 1$: usando $\Phi(\{p\}) = 1 - \kappa_p$ (Lema N′) o sumando directamente sobre supersets en $C$:
     - $\Phi(\{0\}) = \Phi(\{1\}) = \Phi(\{2\}) = \Phi(\{3\}) = \Phi(\{7\}) = -2$,
     - $\Phi(\{4\}) = -1$, $\Phi(\{5\}) = -1$, $\Phi(\{6\}) = 0$.
     (En particular, $Z_{\{6\}}$ es conexo en el árbol $Y_{\{6\}}$ porque $c_6 = (2,4)$ es punto común de los tres solapamientos con $1$, $4$ y $5$, de donde $\kappa_6 = 1$.)

3. *Comparación de masas con $b = (a_0, a_1, a_2, a_3, u, u, v, v)$.*
   - Las 7 caras $M_0, \dots, M_6$ aportan $+1$ exactamente en las 7 masas de rectas de Fano.
   - Los pares $\{2,4\}$ ($+1$) y $\{2,5\}$ ($-1$) tienen ambos masa $a_2 + u$ y se cancelan.
   - Los pares $\{1,7\}$ ($+1$) y $\{1,6\}$ ($-1$) tienen ambos masa $a_1 + v$ y se cancelan.
   - El par $\{4,6\}$ aporta $-2$ en masa $u + v = a_6$.
   - Los singletons $\{4\}$ ($-1$) y $\{5\}$ ($-1$) suman $-2$ en masa $u = a_4$; $\{7\}$ aporta $-2$ en masa $v = a_5$; $\{0\},\{1\},\{2\},\{3\}$ aportan $-2$ en $a_0, a_1, a_2, a_3$.
   - La suma total de coeficientes es $\sum_Q \Phi(Q) = 7 - 14 = -7$, luego $\beta_{A_{\text{Fano}}} = 1 - (-7) = 8$.

   Por el Teorema A (`../arreglos/RESULTADO.md`), $K_{A_{\text{Fano}}}(b) = K_{\text{Fano}}(a)$ y $\Gamma_{A_{\text{Fano}}}$ es puro. $\square$

**Teorema HF-2 (no-Fano en la órbita disjunta; probado sin computadora, condicional al Teorema A y al Lema N).**
*Sea $N$ el plano no-Fano obtenido al romper la recta $\{0,1,3\}$ de Fano (en el etiquetado anterior), y sea $a = (a_0, a_1, a_2, a_3, u, v, u+v) \in \mathbb{Z}_{>0}^7$ arbitrario. Moviendo el único ápice $c_3$ de $(3,2)$ a $(4,2)$, el arreglo*
$$A_{\text{no-Fano}} = \{(5,0),\, (3,4),\, (0,9),\, (4,2),\, (2,10),\, (0,2),\, (2,4),\, (0,0)\}$$
*con pesos $b = (a_0, a_1, a_2, a_3, u, u, v, v)$ satisface $K_{A_{\text{no-Fano}}}(b) = K_{\text{no-Fano}}(a)$ y certifica $(\text{no-Fano}, a)^*$.*

*Demostración.* Al desplazar $c_3$ de $(3,2)$ a $(4,2)$, su rayo oeste $\{y = 2, x \le 4\}$ sigue cubriendo $(2,2)$ y $(0,2)$, de modo que $M_1 = \{2,3,5\}$ y $M_4 = \{3,4,6,7\}$ no cambian; su rayo sur pasa ahora por $x = 4$, cortando $\bar\rho_W(c_0)$ en $(4,0)$ (cruce simple $\{0,3\}$) y dejando $(3,0)$ como cruce simple $\{0,1\}$; además $\bar\rho_W(c_3)$ cruza $\bar\rho_S(c_1)$ en $(3,2)$ (cruce simple $\{1,3\}$), mientras $\bar\rho_{NE}(c_3) = \{x - y = 2,\, x \ge 4\}$ no toca ninguna otra recta en $X$. Ninguna otra cara de $C$ cambia. Luego el cambio en el nervio consiste únicamente en quitar la 2-cara $\{0,1,3\}$, lo que cambia $\Phi$ en:
$$\Delta \Phi = -[\{0,1,3\}] + [\{0,1\}] + [\{0,3\}] + [\{1,3\}] - [\{0\}] - [\{1\}] - [\{3\}].$$
Esto coincide término a término con $\Phi_{\text{no-Fano}} - \Phi_{\text{Fano}}$ (sube el grado de $0, 1, 3$ en 1 y cambia la recta $\{0,1,3\}$ por tres rectas de dos puntos; $\beta$ sube de $8$ a $9$). $\square$

**Observación (conexión con la fórmula C5).** Si borramos la recta `0` de $A_{\text{Fano}}$, las 7 rectas restantes viven en tres columnas verticales ($x = 0, 2, 3$) de masas totales $a_2 + a_6$, $a_4 + a_5$ y $a_1 + a_3$, y realizan exactamente $H_{M(K_4)}(a_1, a_2, a_3, a_4, a_5, a_6)$. La recta `0` en $(5,0)$ actúa exactamente como la transversal de la fórmula C5 (`../arreglos/PRUEBA_COORDINADOR.md`).

---

## 2. Teorema OB-8: obstrucción sin computadora para familias simbólicas de 8 rectas

El Teorema HF-1 muestra que con 8 rectas y dos pares de pesos repetidos $(a_0, a_1, a_2, a_3, u, u, v, v)$ se alcanza el hiperplano $a_6 = a_4 + a_5$ (terna no colineal). Es natural preguntar si con 8 rectas se puede alcanzar:
- el hiperplano $a_6 = 2 a_5$ (que contiene a `(Fano, 2^p)`), mediante $b = (A, B, C, D, E, t, t, t)$, o
- el cono abierto 7-dimensional $a_6 > a_5$ (que contiene a todo vector de pesos genérico ordenado), mediante $b = (A, B, C, D, E, v, v, w)$ con $w = a_6 - a_5 > 0$.

El siguiente teorema prueba **sin computadora** que ambas familias son imposibles.

**Lema del Prefijo (probado sin computadora).**
*Sean $L_i, L_j$ dos rectas tropicales cuya intersección contiene dos puntos distintos $u \neq w$. Entonces $L_i$ y $L_j$ se solapan en una única dirección de rayo $d \in \{W, S, NE\}$, y $L_i \cap L_j$ es el rayo cerrado de dirección $d$ contenido en una recta afín $\ell$ de dirección $d$. Además:*
1. *Si un punto $p \in L_i$ pertenece al rayo abierto $\rho_d(c_i)$ (es decir, $p \neq c_i$) y una tercera recta $L_k$ se solapa con $L_i$ en un rayo que contiene a $p$, entonces $L_k$ también se solapa con $L_i$ en la dirección $d$ (y por tanto yace sobre la misma recta afín $\ell$).*
2. *(Exclusión de 2 prefijos.) Sobre $\ell$, dotada del orden total $\preceq$ en el sentido del rayo (hacia el ápice; por ejemplo $x_p \le x_q$ si $d = W$), el conjunto $L_k \cap \ell$ de toda recta solapada a lo largo de $\ell$ es un intervalo inicial $\{z \in \ell : z \preceq c_k\}$. En particular, si $L_k$ contiene a un punto $z \in \ell$ y $L_j$ contiene a $u \in \ell$ pero no a $z$, entonces $u \prec c_j \prec z \preceq c_k$, por lo que $L_k$ contiene necesariamente a $u$.*

*Prueba.* Dos rectas tropicales con direcciones distintas se cortan en a lo sumo un punto (`../arreglos/PRUEBA_COORDINADOR.md`, Hecho 1). Luego si $|L_i \cap L_j| \ge 2$, comparten una dirección $d$ y $L_i \cap L_j = \bar\rho_d(\min_\preceq(c_i, c_j))$. El punto $p \neq c_i$ en $\rho_d(c_i)$ solo pertenece al rayo $d$ de $L_i$, lo que da (1). La afirmación (2) es inmediata de que $\bar\rho_d(c_k) = \{z \in \ell : z \preceq c_k\}$. $\square$

**Teorema OB-8 (probado sin computadora, condicional al Teorema A y al Lema N).**
*Fijemos Fano sobre $\{0,1,2,3,4,5,6\}$ con las rectas estándar $\{0,1,3\}, \{1,2,4\}, \{2,3,5\}, \{3,4,6\}, \{4,5,0\}, \{5,6,1\}, \{6,0,2\}$ (donde $\{5,6\}$ está en la recta $\{1,5,6\}$).*
1. *No existe ningún arreglo de 8 rectas tropicales $A$ que cumpla $K_A(A,B,C,D,E,t,t,t) = K_{\text{Fano}}(A,B,C,D,E,t,2t)$ idénticamente para $A,B,C,D,E,t > 0$.*
2. *No existe ningún arreglo de 8 rectas tropicales $A$ que cumpla $K_A(A,B,C,D,E,v,v,w) = K_{\text{Fano}}(A,B,C,D,E,v,v+w)$ idénticamente para $A,B,C,D,E,v,w > 0$.*

*Demostración.*
**Paso 1 (clasificación algebraica exacta de los nervios).**
Por el Lema N1 (`RESULTADO.md` §2), la igualdad de $K$ equivale a $P_C^b(z) = P_{\text{Fano}}^a(z)$ idénticamente en las variables independientes $(A, B, C, D, E, t)$ (caso 1) o $(A, B, C, D, E, v, w)$ (caso 2).

En el caso 1, sea $X = z^t - 1$, de modo que $x_5 = X$, $x_6 = z^{2t} - 1 = 2X + X^2$ y $x_5 x_6 = 2X^2 + X^3$. Como $A,B,C,D,E,t$ son linealmente independientes sobre $\mathbb{Q}$, para cada subconjunto $U \subseteq \{0,1,2,3,4\}$ el polinomio $c_U(X) = \sum_{W \subseteq \{5,6,7\},\, U \cup W \in C} X^{|W|}$ queda únicamente determinado por $P_{\text{Fano}}^a$:
- $U = \{0,1,3\}$ y $U = \{1,2,4\}$: $c_U(X) = 1$ (no admiten ningún vértice de $\{5,6,7\}$).
- $U = \{1\}$: $c_{\{1\}}(X) = (1 + X)^3$, luego $\{1, 5, 6, 7\} \in C$.
- $U = \{0,2\}$ y $U = \{3,4\}$: $c_U(X) = 1 + 2X + X^2 = (1 + X)^2$, luego existe una única pareja $P \subset \{5,6,7\}$ con $\{0,2\} \cup P \in C$ y una única pareja $Q \subset \{5,6,7\}$ con $\{3,4\} \cup Q \in C$.
- $U = \{0,4\}$ y $U = \{2,3\}$: $c_U(X) = 1 + X$, luego existen únicos $p, q \in \{5,6,7\}$ con $\{0,4,p\} \in C$ y $\{2,3,q\} \in C$.
- $U \in \{\{0\},\{2\},\{3\},\{4\}\}$: $c_U(X) = 1 + 3X + X^2$, ya saturado exactamente por las caras anteriores (ninguna otra terna con $U$ puede pertenecer a $C$).

En consecuencia, las caras maximales de tamaño $\ge 3$ de $C$ son necesariamente las siete caras
$$v_0 = \{0,1,3\},\; v_1 = \{1,2,4\},\; v_2 = \{0,4,p\},\; v_3 = \{2,3,q\},\; v_4 = \{1,5,6,7\},\; v_5 = \{0,2\} \cup P,\; v_6 = \{3,4\} \cup Q,$$
con $3^4 = 81$ complejos posibles. En el caso 2 ($x_5 = V$, $x_6 = V + W + VW$ con $V = z^v - 1, W = z^w - 1$), el mismo cálculo fija la línea `7` (de peso $w$) en $v_4, v_5, v_6$, de modo que $P = \{i, 7\}$, $Q = \{j, 7\}$, $p, q \in \{5,6\}$ ($2^4 = 16$ complejos, que son un subconjunto de los 81 complejos del caso 1).

Bajo la simetría $S_3$ sobre $\{5,6,7\}$ y el grupo de Klein $V_4$ de automorfismos de Fano que fijan $1$ y $\{5,6\}$ (permutando $\{0,2,3,4\}$ preservando las parejas $\{0,2\},\{3,4\}$ y $\{0,4\},\{2,3\}$), los 81 complejos se agrupan en **exactamente 8 clases de isomorfismo**, dadas por $(P, Q, p, q)$:

- **Clases 1, 4, 6** ($P = \{5,6\}$, $Q = \{5,7\}$, y $(p,q) \in \{(5,5),\, (5,6),\, (6,7)\}$).
  Especializamos en $A = B = C = D = E = t = 1$ (o $v = w = 1$ en el caso 2), que da $a = (1,1,1,1,1,1,2)$ sobre Fano, masa $n = 8$, masa máxima de recta $4$ (la recta $\{1,5,6\}$) y $K_{\text{Fano}} = 1 - 3 y^4 + O(y^5)$, por lo que $h_3 = \binom{5}{2} = 10$: el monomio $x_1 x_2 x_3$ (grado $3$) debe estar en $\Gamma_A$. Como cada recta de $A$ tiene peso $1$, alguna región acotada $F$ de $A$ debe tener $s(F)_i \ge 2$ para los tres $i \in \{1,2,3\}$, es decir, un 3-coloreo $\phi_F : \{0,\dots,7\} \to \{1,2,3\}$ donde cada clase de color tiene tamaño $\ge 2$ y ninguna cara maximal $v_0, \dots, v_6$ usa los tres colores (porque todas las rectas que concurren en un punto $v$ ponen a cualquier punto $q \notin \bigcup_{i \in v} L_i$ en a lo sumo dos sectores).
  *Verificación de que ningún tal coloreo existe en las Clases 1, 4 y 6:*
  Notemos que en cualquier coloreo sin cara tricolor, si $5, 6, 7$ toman todos el mismo color (digamos $c$), entonces $\phi_F$ induce un coloreo de Fano sin recta tricolor (identificando $5,6,7$ con los puntos $P_5, P_6$); por la Proposición 4.2 de `../general/RESULTADO.md`, alguna clase de color de Fano tiene tamaño $1$, y como esa clase no puede contener a $\{P_5, P_6\}$, corresponde a un único punto de $\{0,1,2,3,4\}$, luego tiene tamaño $1$ en $\{0,\dots,7\}$, contradicción. Así $\{5,6,7\}$ usa exactamente dos colores (no puede usar tres porque $\{1,5,6,7\}$ es una cara).
  - *Caso $\{5,6\}$ monocromo (color $0$) y $\phi(7) = 1$:* en $v_4 = \{1,5,6,7\}$, $\phi(1) \in \{0,1\}$. En $v_6 = \{3,4,5,7\}$, $\phi(3), \phi(4) \in \{0,1\}$. Como debe haber al menos dos elementos de color $2$, ellos deben estar en $\{0, 2\}$ (las únicas dos rectas que quedan), luego $\phi(0) = \phi(2) = 2$. Pero entonces:
    - En la Clase 1 ($p = q = 5$, $\phi(5) = 0$): $v_0 = \{0,1,3\}$ contiene a $0$ (color 2), luego $\{1,3\}$ es monocromo (ambos $0$ o ambos $1$); $v_1 = \{1,2,4\}$ da $\{1,4\}$ monocromo; así $\phi(1)=\phi(3)=\phi(4) \in \{0,1\}$. Si es $0$, solo $7$ tiene color $1$ (tamaño 1). Si es $1$, en $v_2 = \{0,4,5\}$ hay colores $\{2,1,0\}$: ¡tricolor!
    - En la Clase 4 ($p = 5, q = 6$, $\phi(5)=\phi(6)=0$): idéntico, $v_2 = \{0,4,5\}$ es tricolor si $\phi(4) = 1$, y si $\phi(1)=\phi(3)=\phi(4)=0$ solo $7$ tiene color $1$.
    - En la Clase 6 ($p = 6, q = 7$): $v_0 = \{0,1,3\}$ y $v_1 = \{1,2,4\}$ siguen dando $\phi(1)=\phi(3)=\phi(4) \in \{0,1\}$. Si es $0$, solo $7$ tiene color $1$. Si es $1$, $v_2 = \{0,4,6\}$ tiene colores $\{2,1,0\}$: tricolor.
  - *Caso $\{5,7\}$ monocromo (color $0$) y $\phi(6) = 1$:* simétrico en $v_4, v_5 = \{0,2,5,6\}$: fuerza $\phi(0), \phi(1), \phi(2) \in \{0,1\}$, luego los $\ge 2$ elementos de color $2$ deben ser $\{3, 4\}$. Entonces $v_0 = \{0,1,3\}$ y $v_1 = \{1,2,4\}$ fuerzan $\phi(0)=\phi(1)=\phi(2) \in \{0,1\}$. Si es $0$, solo $6$ tiene color $1$. Si es $1$: en Clase 1, $v_3 = \{2,3,5\}$ tiene $\{1,2,0\}$ (tricolor); en Clase 4, $v_2 = \{0,4,5\}$ tiene $\{1,2,0\}$ (tricolor); en Clase 6, $v_3 = \{2,3,7\}$ tiene $\{1,2,0\}$ (tricolor).
  - *Caso $\{6,7\}$ monocromo (color $0$) y $\phi(5) = 1$:* $v_4 = \{1,5,6,7\}$, $v_5 = \{0,2,5,6\}$ y $v_6 = \{3,4,5,7\}$ contienen todos a $5$ (color $1$) y a un elemento de color $0$, luego **todos** los 8 elementos caen en $\{0, 1\}$, dejando color $2$ vacío.
  Esto excluye por completo las Clases 1, 4 y 6.

- **Clase 7** ($P = Q = \{5,6\}$, $p = q = 7$).
  Al eliminar la recta $5$ del arreglo $A$, el subarreglo $A' = A \setminus \{L_5\}$ de 7 rectas tiene como caras maximales de tamaño $\ge 3$ exactamente las siete ternas $\{0,1,3\}, \{1,2,4\}, \{0,4,7\}, \{2,3,7\}, \{1,6,7\}, \{0,2,6\}, \{3,4,6\}$, que forman el plano de Fano sobre $\{0,1,2,3,4,6,7\}$, y ninguna terna no colineal de $A'$ concurre (ya que $C(A') = C(A)|_{\{0..7\}\setminus\{5\}}$). Por el Teorema NL (`../rectas-largas/TEOREMA_NL.md`) y la Proposición 4.2 de `../general/RESULTADO.md`, el plano de Fano no admite ningún arreglo con $\Phi_{A'} = \Phi_{\text{Fano}}$. Contradicción.

- **Clases 0, 3 y 5** ($P = Q = \{5,6\}$, $p = 5$, $q \in \{5, 6, 7\}$).
  En las tres clases, las caras $v_4 = \{1,5,6,7\}$, $v_5 = \{0,2,5,6\}$, $v_6 = \{3,4,5,6\}$ contienen al par $\{5,6\}$, y $v_2 = \{0,4,5\}$ contiene a $\{0,5\}$ y $\{4,5\}$. Como los vértices $v_4, v_5, v_6$ son distintos dos a dos (son caras maximales distintas del nervio, luego ninguna otra recta fuera de $v_i$ pasa por $v_i$), $L_5 \cap L_6$ contiene tres puntos distintos. Por el Lema del Prefijo, $L_5$ y $L_6$ se solapan a lo largo de una única dirección $d$ (sin pérdida de generalidad $d = W$, sobre la recta $\ell = \{y = y_5\}$) y $v_4, v_5, v_6 \in \ell$.
  Como $v_5 \neq v_6$, al menos uno de ellos es distinto del ápice $c_5$. Por simetría entre $(0, v_5)$ y $(4, v_6)$ (ambos pertenecen a $v_2 = \{0,4,5\}$), supongamos $v_5 \neq c_5$. Entonces $v_5 \in \rho_W(c_5)$. Como $L_0 \cap L_5$ contiene a los dos puntos distintos $v_5$ y $v_2$, la parte (1) del Lema del Prefijo obliga a que $L_0$ se solape con $L_5$ en la misma dirección $W$, por lo que $v_2 \in \ell$.
  Ahora aplicamos la parte (2) del Lema del Prefijo sobre $\ell$: $L_6$ contiene a $v_4, v_5, v_6$ y no contiene a $v_2$, luego $x(v_4), x(v_5), x(v_6) \le x(c_6) < x(v_2)$. Como $L_0$ también se solapa sobre $\ell$ y contiene a $v_2$, se sigue $x(c_0) \ge x(v_2) > x(v_4)$, de donde $v_4 \in L_0$, contradiciendo $0 \notin v_4 = \{1,5,6,7\}$.

- **Clase 2** ($P = \{5,6\}$, $Q = \{5,7\}$, $p = q = 6$).
  Aquí $v_2 = \{0,4,6\}$, $v_3 = \{2,3,6\}$, $v_4 = \{1,5,6,7\}$, $v_5 = \{0,2,5,6\}$ y $v_6 = \{3,4,5,7\}$. Las tres rectas $0, 2, 5$ se solapan cada una con $6$ en rayos que contienen a $v_5$ (pues $\{0,6\} \subset v_2, v_5$; $\{2,6\} \subset v_3, v_5$; $\{5,6\} \subset v_4, v_5$).
  Afirmación: dos de $\{0,2,5\}$ no pueden solaparse con $6$ en la misma dirección $d$. En efecto, si digamos $0$ y $5$ se solaparan con $6$ a lo largo de la misma recta $\ell$ de dirección $d$, tendríamos $v_2, v_4, v_5 \in \ell$; como $0 \in v_2 \setminus v_4$ y $5 \in v_4 \setminus v_2$, la parte (2) del Lema del Prefijo daría a la vez $v_2 \prec c_0 \prec v_4$ y $v_4 \prec c_5 \prec v_2$, absurdo. (Análogo para $\{0,2\}$ y $\{2,5\}$.)
  Por lo tanto, las tres rectas $0, 2, 5$ se solapan con $6$ en las **tres direcciones distintas** de $L_6$. Como $v_5$ pertenece a los tres rayos de $L_6$, necesariamente $v_5 = c_6$. Trasladando y permutando las tres direcciones, fijemos $c_6 = (0,0)$ y supongamos que $(5,6)$ se solapa en la dirección $NE$ ($\ell = \{x = y\}$). Entonces $v_4 = (d, d)$ con $d > 0$ (ya que $v_4 \in \bar\rho_{NE}(c_6) \setminus \{c_6\}$), y como $v_5 = (0,0) \in \bar\rho_{NE}(c_5)$, el ápice $c_5 = (-s, -s)$ cumple $-s \le 0 < d$.
  En particular $v_4 \neq c_5$, luego $v_4$ yace en el rayo abierto $\rho_{NE}(c_5)$. Como $\{5,7\} \subset v_4, v_6$, la parte (1) del Lema del Prefijo obliga a que $L_7$ se solape con $L_5$ en la misma dirección $NE$, de modo que $v_6 = (e, e) \in \ell$. Como $6 \notin v_6$ y $\bar\rho_{NE}(c_6) = \{(t, t) : t \ge 0\}$, necesariamente $e < 0$. Pero $L_7 \cap \ell = \{(t, t) : t \ge x(c_7)\}$ contiene a $v_6 = (e, e)$ y a $v_4 = (d, d)$, luego $x(c_7) \le e < 0 < d$, lo cual fuerza $(0,0) = v_5 \in L_7$, contradiciendo $7 \notin v_5 = \{0,2,5,6\}$.

Todas las 8 clases son imposibles. $\square$

---

## 3. Problema B, Lema de Aristas Tropicales y censo de pilas reales anidadas

### 3.1 Resolución del Problema B de `RESULTADO.md` §4

El Teorema W1 (`../../RESULTADO.md` §7) ya asegura que toda matroide de rango 3 con $\le 9$ clases paralelas admite una pila real anidada. Extrayendo las 8 cajas máximas $s(F) = c^F + (1,1,1)$ de una pila real anidada de Fano, resolvemos explícitamente el **Problema B** abierto en `RESULTADO.md` §4 (verificado grado a grado en `control_fano_ar.py`):

- **`(Fano, 2^p)`** ($a = (1,2,4,8,16,32,64)$, $n = 127$, grado $124$, $|\Gamma| = 80.264$):
  $$c^F \in \{(115,9,0),\, (67,57,0),\, (37,23,64),\, (3,57,64),\, (37,15,72),\, (35,17,72),\, (31,17,76),\, (31,15,78)\}.$$
- **`(Fano, odd)`** ($a = (1,3,5,7,9,11,13)$, $n = 49$, grado $46$, $|\Gamma| = 8.092$):
  $$c^F \in \{(37,9,0),\, (17,29,0),\, (37,2,7),\, (15,24,7),\, (13,23,10),\, (13,12,21),\, (8,17,21),\, (12,8,26)\}.$$
- **`(Fano, norel)`** ($a = (1,4,6,24,44,52,60)$, $n = 191$, grado $188$, $|\Gamma| = 379.160$):
  $$c^F \in \{(161,27,0),\, (65,123,0),\, (161,3,24),\, (57,107,24),\, (49,63,76),\, (43,69,76),\, (49,59,80),\, (43,59,86)\}.$$

### 3.2 Lema de Aristas Tropicales (Lema AT)

¿Puede alguno de estos ideales de 8 cajas realizarse como $\Gamma_A$ de un arreglo de rectas tropicales $A$ (de cualquier cantidad de rectas y pesos)? El siguiente lema da una obstrucción general.

**Lema AT (probado sin computadora, condicional al Teorema A de `../arreglos/RESULTADO.md`).**
*Sea $A$ un arreglo cualquiera de rectas tropicales con pesos enteros positivos (sin posición general, cantidad arbitraria de rectas), sea $I_A$ su ideal monomial y sea $\mathcal{B} = \{s(F) : F \text{ región acotada de } A\} \subset \mathbb{Z}_{>0}^3$ el conjunto de tipos estrictos de sus regiones acotadas (unívocamente determinado por $I_A$ como $\{c + (1,1,1) : x^c \text{ zócalo de } R/I_A\}$, por el Teorema A (c)).*
*Entonces, para todo multigrado $m = (m_1, m_2, m_3) \in \mathbb{Z}_{>0}^3$ (con las tres coordenadas **estrictamente positivas**) tal que el número de Betti minimal $\beta_{2, m}(R / I_A) > 0$, existen dos cajas distintas $F_1, F_2 \in \mathcal{B}$ que **comparten al menos una coordenada** y cumplen $\min(F_1, F_2) = m$ coordenada a coordenada.*

*Demostración.*
1. Por el Teorema A (a), el complejo acotado $X$ soporta una resolución libre celular de $R/I_A$. Como la resolución libre minimal de $R/I_A$ es sumando directo de toda resolución libre multigraduada, la hipótesis $\beta_{2, m}(R/I_A) > 0$ garantiza la existencia de una 1-celda (arista acotada) $e$ de $X$ con etiqueta $s(e) = m$.
2. Por el Hecho 0 de `../arreglos/RESULTADO.md` §1, la 1-celda abierta $e$ yace sobre un rayo de una única dirección $d \in \{1, 2, 3\}$: toda recta $p \in P_e$ tiene $T_p(e) = \{1, 2, 3\} \setminus \{d\} =: \{j, k\}$.
3. Sea $q_0$ un punto interior de $e$. En un disco suficientemente pequeño centrado en $q_0$, la recta de dirección $d$ que contiene a $e$ divide el disco en dos semidiscos abiertos $U_j$ (del lado del sector $j$) y $U_k$ (del lado del sector $k$), contenidos respectivamente en dos 2-celdas $F_j$ y $F_k$ de la descomposición celular $\mathcal{C}$ de $P$.
   - Para toda $p \notin P_e$, $T_p(q_0) = \{i_p\}$ es unitario, luego $T_p(F_j) = T_p(F_k) = \{i_p\}$.
   - Para toda $p \in P_e$, $T_p(q_0) = \{j, k\}$, luego $T_p(F_j) = \{j\}$ y $T_p(F_k) = \{k\}$.
   Con $W_e = a(P_e) > 0$, resulta
   $$s(F_j) = s(e) + W_e\, e_j, \qquad s(F_k) = s(e) + W_e\, e_k.$$
4. Como $s(e) = m \in \mathbb{Z}_{>0}^3$ y $W_e > 0$, tanto $s(F_j)$ como $s(F_k)$ tienen las tres coordenadas estrictamente positivas, de modo que $\bigcup_p T_p(F_j) = \bigcup_p T_p(F_k) = \{1,2,3\}$. Por el Lema 1 de `../arreglos/RESULTADO.md`, ambas regiones $F_j$ y $F_k$ son **acotadas**, luego $s(F_j), s(F_k) \in \mathcal{B}$.
5. Finalmente, $s(F_j)_d = m_d = s(F_k)_d$, $s(F_j) \neq s(F_k)$ (pues $W_e > 0$ y $j \neq k$), y $\min(s(F_j), s(F_k)) = s(e) = m$. $\square$

### 3.3 Corolario: las pilas reales anidadas de `(Fano, 2^p)`, `odd` y `norel` no provienen de ningún arreglo tropical

En el ideal explícito de `(Fano, 2^p)` de §3.1, el multigrado $m = (36, 18, 65) \in \mathbb{Z}_{>0}^3$ tiene $\beta_{2, m}(R/I) = 1$, y las únicas dos cajas $\ge m$ son $(38, 24, 65)$ y $(36, 18, 73)$, que no comparten ninguna coordenada (también falla $m = (38, 24, 1)$).

Ejecutamos el censo **exhaustivo** de **todas** las pilas reales anidadas del plano de Fano (todos los órdenes de borrado y todas las permutaciones anidadas de bloques) para cuatro vectores de pesos (`control_fano_ar.py`, registro en `control_fano_ar.log`):

| Vector de pesos $a$ | Ideales de pila real distintos | Mínimo de violaciones del Lema AT | Pasan el Lema AT |
|---|---:|---:|---:|
| `primes = (2,3,5,7,11,13,17)` | 56.770 | 0 | **4** |
| `odd = (1,3,5,7,9,11,13)` | 46.812 | 2 | **0** |
| `2^p = (1,2,4,8,16,32,64)` | 22.486 | 2 | **0** |
| `norel = (1,4,6,24,44,52,60)` | 26.428 | 2 | **0** |

**Corolario (probado por enumeración completa + Lema AT).**
*Ninguna pila real anidada de `(Fano, 2^p)`, `(Fano, odd)` o `(Fano, norel)` es el ideal $\Gamma_A$ de ningún arreglo de rectas tropicales (sin restricción sobre cantidad de rectas, pesos ni solapamientos). En cambio, en `(Fano, primes)` pasan exactamente 4 de los 56.770 ideales de pila real (sin violaciones del Lema AT); además, el arreglo $A_{\text{Fano}}$ ($5 = 2+3$) realiza `(Fano, primes)` mediante un ideal de 8 cajas que tampoco es una pila real anidada.*

Esto no refuta la Conjetura AR literal (ya que los ideales $\Gamma_A$ de arreglos tropicales no tienen por qué ser pilas reales anidadas, como muestra el propio $A_{\text{Fano}}$), pero prueba que el camino "pila real anidada $\to$ arreglo tropical" está completamente cerrado para `(Fano, 2^p)`, `(Fano, odd)` y `(Fano, norel)`.

---

## 4. Evidencia computacional adicional (no concluyente)

Además de los teoremas probados en §§1–3, las siguientes búsquedas (con cotas finitas; no constituyen prueba de imposibilidad) tampoco hallaron realizaciones fuera del hiperplano $a_r = a_p + a_q$ no colineal:
1. **MILP en $[0, 200]$ sobre nervios simbólicos de 7 caras maximales:**
   - 8 rectas para $a_r = a_p + a_q$ en una **recta** colineal de Fano (`b = (u,u,v,v,A,B,C,D)`): 49 clases simbólicas únicas con $\Phi \le 1$, **0** realizaciones (48 infactibles, 1 corte por tiempo en el colapso a Fano).
   - 9 rectas en el cono abierto 7D $a_6 = u + v + w$ (`b = (a_0,a_1,a_2,a_3,u,u,v,v,w)`): 112 nervios simbólicos (28 únicos, 20 sobreviven coloreo), **0** realizaciones.
   - 9 rectas para el hiperplano $a_6 = a_3 + a_4 + a_5$ (`b = (A,B,C,u,u,v,v,w,w)`, que cubre `odd`): 363 clases en las 3 órbitas de Fano, **0** realizaciones.
   - 9 rectas para $(A,B,C,D,t,2t,4t)$ (`b = (A,B,C,D,t,t,t,2t,2t)`, que cubre `2^p`): 2.400 nervios simbólicos (226 únicos, 150 sobreviven coloreo), **0** realizaciones.
2. **Búsqueda por nervio en C (`busca_nervio.c`):** usa el Lema N + transformada de Möbius SOS en $O(m^2 + m 2^m)$ (~3,2 M eval/s en 8 hilos; compilar con `gcc -O3 -pthread -o busca_nervio busca_nervio.c -lm`). Halla `Fano(primos)` ($d = 0$) en 0,1 s, pero queda atrapado en $d = 8$ para `(Fano, 2^p)` ($m = 8, 9, 10$, >40 M eval) y $d = 6$ para `(Fano, odd)`. La búsqueda paralela en 3 columnas para $M(K_4)$ (vía C5, todas las 7 eliminaciones de punto) halla `primes` ($5 = 2+3$) en $<0{,}01$ s, pero queda en $d = 6$ en las 7 eliminaciones de `odd` y $d = 8$ en las de `2^p` y `norel`.

---

## 5. Archivos nuevos

- `HIPERPLANO_Y_OBSTRUCCION.md`: este informe.
- `control_fano_ar.py`: verificación reproducible de §§1–3 (tres evaluadores independientes para HF-1/HF-2, los 81 nervios de OB-8, Problema B y el censo exhaustivo de pilas reales anidadas). Registro: `control_fano_ar.log`.
- `busca_nervio.c`: buscador rápido en C por Lema N + SOS Möbius.
