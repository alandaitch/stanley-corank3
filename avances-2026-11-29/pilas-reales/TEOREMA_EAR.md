# Teorema EAR-A: descomposición en orejas de rectas largas en pilas reales de un eje (matroides cotransversales, bosques de grado arbitrario y grafos 2-degenerados)

Fecha: 30 de noviembre de 2026. Revisión: sólo IA y cómputo. Falta revisión humana.
Carpeta: `avances-2026-11-29/pilas-reales/`.
`CON` abrevia `avances-2026-11-29/pilas-reales/TEOREMA_CONOS.md`. `NL` abrevia `avances-2026-11-29/rectas-largas/TEOREMA_NL.md`.

---

## 0. Estados

| Enunciado | Estado |
|---|---|
| **Teorema EAR-A** (descomposición en orejas de rectas largas sobre cualquier base con pila real de 1 eje, para todos los pesos $a\in\mathbb Z_{\ge1}^m$) | **Probado sin computadora.** Incondicional (usa sólo el Teorema EP-A de `CON`). |
| **Corolario EAR-Cotrans**: Conjetura A y Conjetura de Stanley para **toda matroide cotransversal de corrango 3** (dual transversal de rango 3 con clases paralelas arbitrarias) | **Probado sin computadora.** Prueba incondicional de 8 líneas del teorema de Suho Oh en corrango 3, vía pilas reales de 1 eje. |
| **Corolario EAR-BU**: Conjetura A y Stanley para **todo bosque de rectas largas de grado arbitrario** y toda configuración con **componentes árboles o unicíclicos** (pesos arbitrarios) | **Probado sin computadora.** Resuelve incondicionalmente el problema abierto #1 de `NL` §6 para la Conjetura de Stanley (sin necesidad de arreglos tropicales). |
| **Corolario EAR-2D**: Conjetura A y Stanley para toda configuración de rectas largas de un **grafo 2-degenerado** (cada arista es una recta de $\ge3$ puntos con $\ge1$ punto privado; incluye todo grafo serie-paralelo, plano exterior, 2-árbol parcial, $K_{2,t}$ y toda 2-subdivisión de un grafo arbitrario $H$), y sus extensiones sobre Fano, no-Fano, $\mathrm{AG}(2,3)$ o cualquier $m\le8$ | **Probado sin computadora.** Control de Hilbert exacto grado a grado en `control_ear.py` (`control_ear.log`). |

---

## 1. Teorema EAR-A (descomposición en orejas de rectas largas)

Recordemos del Teorema EP-A de `CON` §4 que, si $(N,a)$ admite una pila real anidada en un solo eje (Conjetura A) cuyo último punto insertado es $p_{\mathrm{ult}}$, entonces insertar un punto nuevo $e$ de peso **arbitrario** $a_e\ge1$ conserva una pila real anidada en un eje (con nuevo último punto $e$) en cualquiera de dos casos:
- **EP-A(1) ($d=0$):** $e$ es un punto libre (no cae en ninguna recta que ya tenga $\ge2$ puntos insertados);
- **EP-A(2) ($d=1$ por $p_{\mathrm{ult}}$):** $e$ cae en una única recta $L$ con $\ge2$ puntos ya insertados, y además $p_{\mathrm{ult}}\in L$.

Nótese que en ambos casos **no existe ninguna restricción sobre el peso $a_e$ ni sobre los pesos previos**.

**Teorema EAR-A.** Sea $N_0$ cualquier matroide de rango 3 con pesos arbitrarios que ya admite una pila real anidada en un solo eje (por ejemplo: una base de 3 puntos, un abanico de la Proposición 1.1 de `CON`, Fano $F_7$, no-Fano $F_7^-$, cualquier geometría de $m\le8$ puntos, $\mathrm{AG}(2,3)$, o cualquier matroide del Teorema PR-C).
Si $(N,a)$ se obtiene de $(N_0,a|_{N_0})$ aplicando en cualquier orden y cualquier número de veces las cuatro operaciones siguientes (asignando pesos positivos arbitrarios a todos los puntos nuevos):
1. **Punto libre:** agregar un punto nuevo $e$ que forma rectas de 2 puntos con todos los puntos existentes.
2. **Prolongación de la última recta:** agregar un punto nuevo $e$ a una recta ya existente que contenga al último punto insertado $p_{\mathrm{ult}}$ (sin colinealidades adicionales).
3. **Recta larga nueva con $0$ o $1$ punto viejo:** agregar una recta larga $L$ ($|L|\ge3$) que comparte a lo sumo $1$ punto con los puntos ya existentes (y cuyos $\ge2$ puntos restantes son nuevos, sin colinealidades externas).
4. **Oreja de $g\ge2$ rectas largas nuevas:** elegir dos puntos ya existentes $v_0,v_g$ (posiblemente iguales si $g\ge3$; si $g=2$, $v_0\ne v_g$) y agregar $g$ rectas largas nuevas $L_1,\dots,L_g$ ($|L_j|\ge3$) encadenadas en nuevos vértices de intersección $v_1,\dots,v_{g-1}$ ($L_j\cap L_{j+1}=\{v_j\}$), con $v_0\in L_1$, $v_g\in L_g$, sin otras incidencias con los puntos viejos ni entre las $L_j$, y donde cada $L_j$ contiene al menos un punto interior nuevo $u_j\notin\{v_{j-1},v_j\}$ (automático pues $|L_j|\ge3$).

Entonces $(N,a)$ admite una pila real anidada en un solo eje (Conjetura A), y en particular el vector $h(N^*)$ es una O-sucesión pura. **Probado sin computadora.**

*Prueba.* Por inducción sobre el número de operaciones, basta mostrar que cada operación (1)–(4) se descompone en una sucesión finita de pasos EP-A(1) y EP-A(2).
- **(1) y (2):** son directamente EP-A(1) y EP-A(2).
- **(3):** sea $L$ la recta nueva ($|L|\ge3$).
  - Si $L$ no contiene ningún punto viejo: agregamos sus dos primeros puntos $u_1,u_2\in L$ mediante dos pasos EP-A(1) ($d=0$); queda $p_{\mathrm{ult}}=u_2\in L$, y agregamos los $|L|-2$ puntos restantes de $L$ mediante pasos EP-A(2) sobre $L=\overline{u_1u_2}$.
  - Si $L$ contiene exactamente un punto viejo $v$: agregamos un primer punto nuevo $u_1\in L\setminus\{v\}$ mediante EP-A(1) ($L$ sólo tenía un punto viejo $v$, luego $d=0$); queda $p_{\mathrm{ult}}=u_1\in L$, y agregamos todos los puntos restantes de $L\setminus\{v,u_1\}$ mediante pasos EP-A(2) sobre $L=\overline{vu_1}$.
- **(4):** procesamos la oreja $L_1,\dots,L_g$ en orden $j=1,\dots,g$:
  - Para cada $j=1,\dots,g-1$: al comenzar el tramo $L_j$, el único punto ya insertado de $L_j$ es $v_{j-1}$ (ni $v_j$ ni los puntos interiores de $L_j$ fueron insertados aún). Elegimos un punto interior $u_j\in L_j\setminus\{v_{j-1},v_j\}$ y lo insertamos mediante **EP-A(1)** ($d=0$, pues $L_j$ sólo tenía a $v_{j-1}$ y $u_j$ no incide en ninguna otra recta larga). Queda $p_{\mathrm{ult}}=u_j\in L_j$. Insertamos luego todos los demás puntos interiores de $L_j\setminus\{v_{j-1},u_j,v_j\}$ mediante **EP-A(2)** sobre $L_j=\overline{v_{j-1}u_j}$, y finalmente insertamos el vértice $v_j$ mediante **EP-A(2)** sobre $L_j$ (esto es válido incluso para $j=g-1$: en ese instante, la recta siguiente $L_g$ contiene únicamente un punto viejo $v_g$, de modo que $v_{g-1}$ cae únicamente en la recta $L_{g-1}$ con $\ge2$ puntos previos!).
  - Al terminar $j=g-1$, el último punto insertado es $p_{\mathrm{ult}}=v_{g-1}\in L_g$, y los únicos puntos ya insertados de $L_g$ son precisamente $\{v_{g-1},v_g\}$ (distintos pues $v_{g-1}$ es nuevo y $v_g$ es viejo). Insertamos todos los puntos interiores de $L_g\setminus\{v_{g-1},v_g\}$ uno por uno mediante **EP-A(2)** sobre $L_g=\overline{v_{g-1}v_g}$!

Cada paso satisface EP-A(1) o EP-A(2), luego el Teorema EP-A de `CON` concluye. $\square$

---

## 2. Corolarios incondicionales para familias infinitas (todos los pesos, sin computadora)

**Corolario EAR-Cotrans (todas las matroides cotransversales de corrango 3).** Sea $M$ una matroide cotransversal de corrango 3 (es decir, $N=M^*$ es una matroide transversal de rango 3 con clases paralelas arbitrarias). Entonces $N$ admite una pila real anidada en un solo eje (Conjetura A) y $h(M)$ es una O-sucesión pura. **Probado sin computadora.**

*Prueba.* Por la presentación de rango 3 $(A_1,A_2,A_3)$ de una matroide transversal sin lazos $N$, los cerrados cíclicos de rango 2 de $N$ (rectas de $\ge3$ puntos en la simplificación) son a lo sumo tres rectas $L_1,L_2,L_3$ (contenidas en $E\setminus A_1$, $E\setminus A_2$, $E\setminus A_3$), y todo punto fuera de $L_1\cup L_2\cup L_3$ es un punto libre.
- Si hay $0$, $1$ o $2$ rectas de $\ge3$ puntos, o $3$ rectas que no forman triángulo (alguna disjunta o las tres concurrentes): se construye trivialmente desde una base con las operaciones (1)–(3) del Teorema EAR-A (o la Proposición 1.1 de `CON`).
- Si $L_1,L_2,L_3$ forman un triángulo de vértices $v_1=L_3\cap L_1$, $v_2=L_1\cap L_2$, $v_3=L_2\cap L_3$ (cada lado $|L_j|\ge3$ tiene un punto interior $u_j\notin\{v_j,v_{j+1}\}$): empezamos con la base $N_0=\{v_1,u_2,u_1\}$ ($p_{\mathrm{ult}}=u_1\in L_1$), completamos $L_1$ terminando en $v_2$ por EP-A(2) (en ese instante $L_2$ sólo contiene $u_2$), completamos $L_2=\overline{v_2u_2}$ terminando en $v_3$ por EP-A(2) ($L_3$ sólo contiene $v_1$), completamos $L_3=\overline{v_3v_1}$ por EP-A(2), y agregamos todos los puntos libres por EP-A(1). $\square$

**Corolario EAR-BU (bosques de grado arbitrario y componentes unicíclicos de rectas largas).** Sea $N$ una matroide de rango 3 con pesos arbitrarios $a\in\mathbb Z_{\ge1}^m$ tal que cada componente conexa del grafo bipartito de incidencias entre puntos y rectas largas ($|L|\ge3$) contiene a lo sumo un ciclo (en particular, todo **bosque de rectas largas sin restricción de grado ni de longitud de recta**, estrellas, estrellas dobles, rectas disjuntas y $g$-ágonos con árboles colgantes). Entonces $(N,a)$ admite una pila real anidada en un eje y $h(N^*)$ es una O-sucesión pura. **Probado sin computadora.**

*Prueba.* Si $N$ es un casi-haz ($|L_0|=m-1$), vale la Proposición 1.1 de `CON`. Si no, construimos la primera componente conexa:
- si tiene un ciclo único de $g\ge3$ rectas $L_1,\dots,L_g$ con vértices $v_0,\dots,v_{g-1}$ ($v_j\in L_j\cap L_{j+1}$), elegimos $u_1\in L_1\setminus\{v_0,v_1\}$ y $u_2\in L_2\setminus\{v_1,v_2\}$, iniciamos con la base $\{v_0,u_2,u_1\}$, completamos $L_1$ terminando en $v_1$ y $L_2$ terminando en $v_2$ por EP-A(2), y si $g\ge4$ aplicamos la operación (4) (oreja $L_3,\dots,L_g$ de $g-2\ge2$ rectas entre $v_2$ y $v_0$); si $g=3$, cerramos $L_3=\overline{v_2v_0}$ directamente por EP-A(2);
- si la primera componente es un árbol, iniciamos con dos puntos de una recta $L_0$ y un punto fuera de $L_0$ (eligiendo un punto de una recta vecina $L_1$ si existe, completando $L_0$ terminando en $L_0\cap L_1$ y luego $L_1$).

Todos los árboles colgantes de la primera componente se agregan en preorden mediante la operación (3). Cada componente restante se inicia con sus dos primeros puntos (o el vértice $v_0$ de su ciclo si es unicíclica, usando luego la operación (4) con $v_0=v_g$ para cerrar su ciclo) y se completa con la operación (3). Los puntos libres restantes entran por (1). $\square$

**Corolario EAR-2D (grafos 2-degenerados de rectas largas y 2-subdivisiones).** Sea $H=(V,E)$ un grafo simple y sea $N_H$ una matroide de rango 3 cuyas rectas largas ($|L|\ge3$) corresponden a las aristas $e=xy\in E$, teniendo cada recta $L_e$ los extremos $x,y$ más al menos un punto interior privado ($|L_e|\ge3$), más eventuales puntos libres.
1. Si $H$ es **2-degenerado** (todo subgrafo no vacío tiene un vértice de grado $\le2$; incluye todo **grafo serie-paralelo**, todo **grafo plano exterior**, todo **2-árbol parcial / treewidth $\le2$** y todo $K_{2,t}$), entonces $(N_H,a)$ admite una pila real anidada en un eje para **todo** $a\in\mathbb Z_{\ge1}^m$.
2. Para **CUALQUIER grafo simple $H$** (por ej. $K_r$, grillas, grafos $k$-regulares), si $H^{(2)}$ es la **subdivisión** de $H$ (cada arista de $H$ subdividida en un camino de $\ge2$ aristas), entonces $(N_{H^{(2)}},a)$ admite una pila real anidada en un eje para **todo** $a\in\mathbb Z_{\ge1}^m$.

**Probado sin computadora.**

*Prueba.*
(1) Por inducción sobre $|V|$: si $|V|\le3$, $N_H$ entra en el Corolario EAR-Cotrans (o un abanico). Si $|V|\ge4$, elegimos un vértice $v\in V$ de grado $\le2$ en $H$. Por hipótesis inductiva, $N_{H-v}$ admite una pila real de 1 eje (si tiene rango 2, es una sola recta y basta tomar un abanico o una base con $v$). Al reinsertar $v$: si $\deg_H(v)=0$ es operación (1); si $\deg_H(v)=1$ (arista $vx$) es operación (3); si $\deg_H(v)=2$ (aristas $vx$ y $vy$ con $x\ne y$) es exactamente la **operación (4) con $g=2$** (oreja de dos rectas largas $L_{xv},L_{vy}$ entre $x$ e $y$)!
(2) Empezamos con los vértices $V(H)$ en posición general (base de 3 puntos + $|V|-3$ puntos libres por (1)) y agregamos cada arista subdividida $xy$ de $H$ como una oreja de $g\ge2$ rectas largas entre $x$ e $y$ mediante la operación (4). $\square$

---

## 3. Controles (`control_ear.py`, `control_ear.log`)

El programa `control_ear.py` construye explícitamente las pilas reales de 1 eje paso a paso con EP-A(1)/EP-A(2), verifica las ventanas y clases reales de cada piso, arma el ideal puro $T\subset\mathbb N^3$ y comprueba `H_<T> == H_N` grado a grado en cinco familias representativas con pesos aleatorios:
1. Matroide cotransversal (triángulo de lados $5,4,6$ + 3 libres, $m=15, n=60, |T|=72$): exacto.
2. Árbol de grado 5 de rectas de 4 puntos + 2 ramas ($m=22, n=65, |T|=189$): exacto.
3. $K_{2,4}$ de rectas de 3 puntos (3 ciclos independientes entre los polos, $m=14, n=53, |T|=70$): exacto.
4. 2-subdivisión de $K_4$ (12 rectas largas, 3 ciclos independientes, $m=22, n=63, |T|=198$): exacto.
5. Base no realizable: Fano $F_7$ + oreja $g=2$ + ciclo $g=3$ + punto libre + nueva recta ($m=18, n=83, |T|=121$): exacto.
