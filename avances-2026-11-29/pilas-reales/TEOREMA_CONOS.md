# Pilas reales en conos de orden: cierre total de Fano, no-Fano, $\mathrm{AG}(2,3)$, toda matroide con $m\le8$ puntos y pesos supercrecientes

Fecha: 30 de noviembre de 2026. Revisión: sólo IA y cómputo. Falta revisión humana.
Carpeta: `avances-2026-11-29/pilas-reales/`.
`GEN` abrevia `avances-2026-11-29/general/RESULTADO.md`. `EXT` abrevia `avances-2026-11-29/extension/RESULTADO.md`. `NL` abrevia `avances-2026-11-29/rectas-largas/TEOREMA_NL.md`.

---

## 0. Estados

| Enunciado | Estado |
|---|---|
| **Lema 1** (pila real anidada en un eje por inducción ascendente con inflado inmediato, y criterio algebraico exacto en conos de orden $1\le a_{w_1}\le\dots\le a_{w_m}$) | **Probado sin computadora.** (Usa sólo `Teorema 2.3` y `Corolario 2.2` de `GEN`, o equivalentemente `Proposición A'` y `Proposición C` de `EXT`.) |
| **Teorema Fano-Relax**: Conjetura A (pila real anidada en un eje) y Conjetura de Stanley para **el plano de Fano $F_7$**, **el no-Fano $F_7^-$** y **toda relajación** $N_{\mathcal S}$ ($\mathcal S\subseteq\mathcal L(F_7)$) en **TODOS los vectores de pesos $a\in\mathbb Z_{\ge1}^7$** | **Probado sin computadora.** Una única pila explícita de 5 pisos (`Stack I`, fórmula cerrada de 8 monomios para $F_7$), sin división en casos. Control: 5.040/5.040 órdenes en las 128 relajaciones y Hilbert exacto en 50 vectores de pesos (`control_conos.log`). |
| **Teorema PR-C** (pila real monótona en un eje para **toda** matroide de rango 3 bajo la hipótesis $(\star)$) | **Probado sin computadora.** |
| **Corolario PR-Exp**: Conjetura A y Conjetura de Stanley para **TODA matroide de rango 3** (cualquier $m$, cualquier tamaño de recta, representable o no) con pesos supercrecientes $a_k\ge\sum_{i<k}a_i-1$ (en particular **potencias de 2**, $a_i=2^{i-1}$) | **Probado sin computadora.** Control de Hilbert exacto en Fano($2^p$), no-Fano($2^p$), $\mathrm{AG}(2,3)(2^p)$ ($n=511$) y $\mathrm{PG}(2,3)(2^p)$ ($n=8.191$). |
| **Corolario PR-Fib y PR-Unif**: Conjetura A y Stanley para toda matroide con rectas $\le3$ y pesos tipo Fibonacci $a_k\ge a_{k-1}+a_{k-2}-1$ (ej. todo $\mathrm{STS}(v)$), y para toda uniforme ponderada $U_{3,m}$ con pesos arbitrarios | **Probado sin computadora.** Control de Hilbert exacto en $\mathrm{STS}(13)$ con pesos Fibonacci ($n=609$). |
| **Teorema EP-A**: agregar puntos libres ($d=0$) o puntos sobre una recta por el último punto insertado $p_m$ ($d=1$), con **pesos arbitrarios $a_e\ge1$**, conserva la pila real anidada en un eje | **Probado sin computadora.** Cierra en particular `8_51` (Fano + libre), `8_28` (no-Fano + libre) y torres infinitas de puntos libres y cadenas de rectas largas sobre Fano, no-Fano, $\mathrm{AG}(2,3)$ y todo PR-C. |
| **Teorema M8**: Conjetura A y Conjetura de Stanley para **TODAS las matroides de corrango 3 con $m\le8$ clases paralelas** (las 106 geometrías de $4\le m\le8$ y el caso trivial $m=3$), para **TODOS los pesos $a\in\mathbb Z_{\ge1}^m$**, de forma **incondicional** (sin depender de arreglos tropicales) | **Probado con verificación simbólica exacta y exhaustiva del 100 % de las órbitas** (criterio del Lema 1 + reducción `EP-A(1)` y abanico de 1 piso; control `control_conos.log`). |
| **Teorema AG(2,3)**: Conjetura A y Conjetura de Stanley para el plano afín $\mathrm{AG}(2,3)$ ($m=9$) en **TODOS los pesos $a\in\mathbb Z_{\ge1}^9$** | **Probado con verificación simbólica exacta y exhaustiva** de las 840/840 órbitas de $\mathrm{AGL}_2(\mathbb F_3)$ por un cubrimiento finito explícito de pilas reales de 1 eje (`control_conos.log`). |
| Conjetura A y Stanley para geometrías generales con $m\ge9$ y pesos arbitrarios (por ej. $\mathrm{PG}(2,3)$ con pesos no supercrecientes) | **Abierto.** (En $\mathrm{PG}(2,3)$ el criterio puramente de orden de puntos no basta en las 12 pruebas iniciales por las rectas de 4 puntos.) |

---

## 1. Marco: inducción ascendente en un eje y criterio en conos de orden

Sea $N$ una matroide de rango 3 sin lazos sobre $m$ puntos (clases paralelas) con vector de pesos $a=(a_p)_{p\in N}\in\mathbb Z_{\ge1}^m$ y masa total $n=\sum_p a_p$.

Fijemos un orden de inserción $q=(q_1,q_2,\dots,q_m)$ de los puntos de $N$ tal que $\{q_1,q_2,q_3\}$ es una base (no colineal), y sea $N_k:=N|_{\{q_1,\dots,q_k\}}$ con masa $n_k=\sum_{i=1}^k a_{q_i}$.
Para cada $k\in\{3,\dots,m\}$, la contracción $N_k/q_k$ tiene rango 2: sus clases paralelas son los bloques $L\cap\{q_1,\dots,q_{k-1}\}$ para las rectas $L$ de $N$ que pasan por $q_k$ (para $k=3$ son simplemente $\{q_1\}$ y $\{q_2\}$).
Un **piso** $\pi_k=(C_1,\dots,C_{r_k})$ es un ordenamiento de las clases de $N_k/q_k$; sus **cortes interiores** son los subconjuntos acumulados
$$W_j^{(k)}:=C_1\cup\cdots\cup C_j\subsetneq\{q_1,\dots,q_{k-1}\},\qquad 1\le j\le r_k-1,$$
con masa $a(W_j^{(k)})=\sum_{p\in W_j^{(k)}}a_p$.

**Lema 1 (pilas reales en un eje y criterio simbólico en conos de orden).**
1. *(Certificado exacto con inflado inmediato.)* Si para cada $k=3,\dots,m-1$ y cada corte interior $W$ de $\pi_k$ existe un corte interior $W'$ de $\pi_{k+1}$ tal que
   $$a(W)\le a(W')\le a(W)+a_{q_k},\tag{Win}$$
   entonces la sucesión definida recursivamente por $T_3=\{(a_{u_1}-1,a_{u_2}-1,a_{q_3}-1)\}$ (donde $\pi_3=(\{u_1\},\{u_2\})$) y, para $k=3,\dots,m-1$,
   $$T_{k+1}:=\{t+a_{q_{k+1}}e_3:t\in T_k\}\cup\big\{(a(W')-1,\,n_k-a(W')-1,\,a_{q_{k+1}}-1):W'\text{ corte interior de }\pi_{k+1}\big\}$$
   es un certificado puro de $(N,a)$ de grado $n-3$ (equivalente a una pila real anidada en un eje de Conjetura A). En particular, el vector $h(N^*)$ es una O-sucesión pura.
2. *(Criterio algebraico en conos de orden.)* Fijado un orden total $w=(w_1,\dots,w_m)$ de los puntos, una forma lineal $\sum_{p\in N}c_p a_p$ es no negativa para **todo** vector de pesos en el cono $0<a_{w_1}\le a_{w_2}\le\dots\le a_{w_m}$ si y sólo si todas las sumas de sufijos cumplen
   $$\sum_{i=j}^m c_{w_i}\ge0\qquad\text{para todo }j=1,\dots,m.\tag{Cono}$$

**Probado sin computadora.**

*Prueba.*
(1) Probamos por inducción en $k=3,\dots,m$ que $T_k$ certifica $(N_k,a|_{N_k})$ y que $\Gamma_k\cap\{z=0\}=\Delta_{\pi_k}:=\langle(a(W)-1,\,n_{k-1}-a(W)-1,\,0):W\text{ corte de }\pi_k\rangle$.
Para $k=3$: $\Gamma_3=[0,a_{u_1}-1]\times[0,a_{u_2}-1]\times[0,a_{q_3}-1]$ tiene función de Hilbert $[a_{u_1}]_y[a_{u_2}]_y[a_{q_3}]_y=H_{N_3}(y)$ y su corte $z=0$ es $[0,a_{u_1}-1]\times[0,a_{u_2}-1]=\Delta_{\pi_3}$.
Para el paso $k\to k+1$: aplicamos la `Proposición A'` y la `Proposición C` de `EXT` §3 (es decir, `Teorema 2.3` y `Corolario 2.2` de `GEN` §2 con partición de eje $S_3=\mathbb N^3$, $\psi(m)=m+e_3$, $Y=\{z=0\}$). La validez del paso con peso $1$ en $q_{k+1}$ equivale a $\Gamma_k\cap\{z=0\}\subseteq\Delta_{\pi_{k+1}}$, es decir $\Delta_{\pi_k}\subseteq\Delta_{\pi_{k+1}}$, lo cual ocurre si y sólo si cada esquina $(a(W)-1,n_{k-1}-a(W)-1)$ de $\Delta_{\pi_k}$ está dominada por alguna esquina $(a(W')-1,n_k-a(W')-1)$ de $\Delta_{\pi_{k+1}}$:
$$a(W)\le a(W')\quad\text{y}\quad n_{k-1}-a(W)\le n_k-a(W')=n_{k-1}+a_{q_k}-a(W')\iff a(W)\le a(W')\le a(W)+a_{q_k}.$$
El inflado inmediato por `Proposición C` (sumar $(a_{q_{k+1}}-1)e_3$ a todo monomio de $T'_{k+1}$) produce exactamente $T_{k+1}$, que certifica $(N_{k+1},a|_{N_{k+1}})$ para todo $a_{q_{k+1}}\ge1$. Como $a_{q_{k+1}}\ge1$, todo $t+a_{q_{k+1}}e_3$ proyecta en $\Delta_{\pi_k}\subseteq\Delta_{\pi_{k+1}}$ y los monomios nuevos tienen coordenada $z=a_{q_{k+1}}-1\ge0$, luego $\Gamma_{k+1}\cap\{z=0\}=\Delta_{\pi_{k+1}}$.

(2) Escribiendo $\delta_1:=a_{w_1}>0$ y $\delta_j:=a_{w_j}-a_{w_{j-1}}\ge0$ para $2\le j\le m$, vale $a_{w_i}=\sum_{j=1}^i\delta_j$ y por suma por partes
$$\sum_{p\in N}c_p a_p=\sum_{j=1}^m\left(\sum_{i=j}^m c_{w_i}\right)\delta_j,$$
que es $\ge0$ para todo $\delta_1>0,\delta_2,\dots,\delta_m\ge0$ si y sólo si cada coeficiente $\sum_{i=j}^m c_{w_i}\ge0$. $\square$

**Proposición 1.1 (abanico / casi-haz).** Si $N$ consiste en una recta $L_0$ de $m-1$ puntos y un punto $e\notin L_0$, entonces para todo vector de pesos $a\in\mathbb Z_{\ge1}^m$ (con $K=a(L_0)$ y sumas parciales $B_1,\dots,B_{m-2}$ de un orden cualquiera de $L_0$), el conjunto de 1 piso $T=\{(B_j-1,K-B_j-1,a_e-1):1\le j\le m-2\}$ certifica $(N,a)$. **Probado sin computadora.**
*Prueba.* $\langle T\rangle=\Delta_{L_0}\times[0,a_e-1]$ tiene función de Hilbert $[a_e]_y H_{\Delta_{L_0}}(y)=[a_e]_y H_{N/e}(y)=H_N(y)$ por el Lema 3.2 de `EXT` y la fórmula de $N$ como extensión de $L_0$ por un colazo de peso $a_e$. $\square$

---

## 2. Teorema Fano-Relax: Fano $F_7$, no-Fano $F_7^-$ y todas sus relajaciones (todos los pesos, sin computadora)

**Teorema Fano-Relax.** Sea $N_{\mathcal S}$ una matroide de rango 3 sobre 7 puntos cuyas rectas de 3 puntos forman un subconjunto **cualquiera** $\mathcal S\subseteq\mathcal L(F_7)$ de las 7 rectas del plano de Fano (en particular, el **plano de Fano $F_7$** y el **plano no-Fano $F_7^-$**). Entonces para **TODO** vector de pesos $a\in\mathbb Z_{\ge1}^7$, $(N_{\mathcal S},a)$ admite una pila real anidada en un solo eje (Conjetura A), y el vector $h(N_{\mathcal S}^*)$ es una O-sucesión pura. **Probado sin computadora.**

*Prueba.* Identifiquemos los 7 puntos con $\mathbb F_2^3\setminus\{0\}$ en el plano de Fano subyacente $F_7$ mediante el siguiente etiquetado dependiente de $a$:
1. Elegí $p_1$ de peso mínimo en $F_7$ y $p_2\ne p_1$ de peso mínimo en $F_7\setminus\{p_1\}$; sea $p_5$ el tercer punto de la recta de Fano $\overline{p_1p_2}$.
2. Sea $R:=F_7\setminus\{p_1,p_2,p_5\}$ ($|R|=4$). Elegí $p_6\in R$ de peso máximo en $R$.
3. Definí $p_4,p_3,p_0\in R\setminus\{p_6\}$ como los terceros puntos en $F_7$ de las rectas $\overline{p_1p_6}$, $\overline{p_2p_6}$ y $\overline{p_5p_6}$, respectivamente.

Como $p_6\notin\overline{p_1p_2}$, la terna $(p_1,p_2,p_6)$ es una base de $\mathbb F_2^3$; identificando $p_1=(0,1,0)$, $p_2=(0,0,1)$ y $p_6=(1,1,1)$ resulta $p_5=(0,1,1)$, $p_4=(1,0,1)$, $p_3=(1,1,0)$ y $p_0=(1,0,0)$, con las 7 rectas de $F_7$:
$$\{0,1,3\},\ \{0,2,4\},\ \{0,5,6\},\ \{1,2,5\},\ \{1,4,6\},\ \{2,3,6\},\ \{3,4,5\}$$
(abreviando $i$ por $p_i$ y $a_i:=a(p_i)$). Como $p_3,p_4\in R\subseteq F_7\setminus\{p_1,p_2\}$ y $p_6=\arg\max_R a$, valen las cuatro desigualdades
$$a_1\le a_2\le a_3,\qquad a_2\le a_4\le a_6.\tag{F}$$

Consideremos primero el plano de Fano completo ($\mathcal S=\mathcal L(F_7)$) con orden de inserción $q=(0,1,2,3,4,6,5)$ y los cinco pisos (`Stack I`):
$$\begin{aligned}
\pi_3 &= \big((0),(1)\big), &&\tau_3=a_2, &&\text{cortes: }\{0\},\\
\pi_4 &= \big((0,1),(2)\big), &&\tau_4=a_3, &&\text{cortes: }\{0,1\},\\
\pi_5 &= \big((0,2),(1),(3)\big), &&\tau_5=a_4, &&\text{cortes: }\{0,2\},\ \{0,1,2\},\\
\pi_6 &= \big((0),(1,4),(2,3)\big), &&\tau_6=a_6, &&\text{cortes: }\{0\},\ \{0,1,4\},\\
\pi_7 &= \big((0,6),(1,2),(3,4)\big), && &&\text{cortes: }\{0,6\},\ \{0,1,2,6\}.
\end{aligned}$$
Verificamos `(Win)` paso a paso usando únicamente `(F)`:
- $\pi_3\to\pi_4$ ($\tau=a_2$): $\{0\}$ es cubierto por $\{0,1\}$, pues $a_0\le a_0+a_1\le a_0+a_2$ (ya que $a_1\le a_2$).
- $\pi_4\to\pi_5$ ($\tau=a_3$): $\{0,1\}$ es cubierto por $\{0,1,2\}$, pues $a_0+a_1\le a_0+a_1+a_2\le a_0+a_1+a_3$ (ya que $a_2\le a_3$).
- $\pi_5\to\pi_6$ ($\tau=a_4$):
  - $\{0,2\}$ es cubierto por $\{0,1,4\}$, pues $a_0+a_2\le a_0+a_1+a_4\le a_0+a_2+a_4\iff a_2\le a_1+a_4$ y $a_1\le a_2$ (vale por $a_1\le a_2\le a_4$).
  - $\{0,1,2\}$ es cubierto por $\{0,1,4\}$, pues $a_0+a_1+a_2\le a_0+a_1+a_4\le a_0+a_1+a_2+a_4$ (vale por $a_2\le a_4$).
- $\pi_6\to\pi_7$ ($\tau=a_6$):
  - $\{0\}$ es cubierto por $\{0,6\}$, pues $a_0\le a_0+a_6\le a_0+a_6$ (identidad).
  - $\{0,1,4\}$ es cubierto por $\{0,1,2,6\}$, pues $a_0+a_1+a_4\le a_0+a_1+a_2+a_6\le a_0+a_1+a_4+a_6\iff a_4\le a_2+a_6$ y $a_2\le a_4$ (vale por $a_2\le a_4\le a_6$).

Ahora relajemos un subconjunto **arbitrario** $\mathcal R=\mathcal L(F_7)\setminus\mathcal S$ de rectas de $F_7$. Por cada recta $L\in\mathcal R$, en el único piso donde entra su tercer punto, partimos su clase de tamaño 2 en dos singletones adyacentes en el orden exacto siguiente:
- $\{0,1,3\}\in\mathcal R$ (en $\pi_4$): $(0,1)\mapsto (0),(1)$, corte nuevo $\{0\}$, cubierto en $\pi_5$ ($\tau=a_3$) por el corte viejo $\{0,2\}$ pues $a_2\le a_3$.
- $\{0,2,4\}\in\mathcal R$ (en $\pi_5$): $(0,2)\mapsto (0),(2)$, corte nuevo $\{0\}$, cubierto en $\pi_6$ ($\tau=a_4$) por el corte viejo $\{0\}$ (identidad).
- $\{1,4,6\}\in\mathcal R$ (en $\pi_6$): $(1,4)\mapsto (1),(4)$, corte nuevo $\{0,1\}$, cubierto en $\pi_7$ ($\tau=a_6$) por el corte viejo $\{0,6\}$ pues $a_1\le a_6$ (por $a_1\le a_2\le a_4\le a_6$).
- $\{2,3,6\}\in\mathcal R$ (en $\pi_6$): $(2,3)\mapsto (2),(3)$, corte nuevo $\{0,1,2,4\}$, cubierto en $\pi_7$ ($\tau=a_6$) por el corte viejo $\{0,1,2,6\}$ pues $a_4\le a_6$.
- $\{0,5,6\},\{1,2,5\},\{3,4,5\}\in\mathcal R$ (en $\pi_7$, último piso): se parten en cualquier orden, sin piso siguiente que satisfacer.

Como cada partición en singletones adyacentes conserva todos los cortes viejos del piso, y todo corte nuevo queda cubierto por un corte viejo del piso siguiente sin usar ninguna desigualdad fuera de `(F)`, la pila resultante satisface `(Win)` simultáneamente para cualquier $\mathcal S\subseteq\mathcal L(F_7)$. El Lema 1(1) concluye la prueba. $\square$

**Corolario (certificado explícito en forma cerrada para el plano de Fano).** Con el etiquetado anterior, para todo $a\in\mathbb Z_{\ge1}^7$, el ideal puro generado por los 8 monomios de grado $n-3$
$$\begin{aligned}
&(a_0-1,\ a_1-1,\ a_2+a_3+a_4+a_5+a_6-1), &&(a_0+a_1-1,\ a_2-1,\ a_3+a_4+a_5+a_6-1),\\
&(a_0+a_2-1,\ a_1+a_3-1,\ a_4+a_5+a_6-1), &&(a_0+a_1+a_2-1,\ a_3-1,\ a_4+a_5+a_6-1),\\
&(a_0-1,\ a_1+a_2+a_3+a_4-1,\ a_5+a_6-1), &&(a_0+a_1+a_4-1,\ a_2+a_3-1,\ a_5+a_6-1),\\
&(a_0+a_6-1,\ a_1+a_2+a_3+a_4-1,\ a_5-1), &&(a_0+a_1+a_2+a_6-1,\ a_3+a_4-1,\ a_5-1)
\end{aligned}$$
tiene función de Hilbert idéntica a $h(F_7,a)$.

---

## 3. Teorema PR-C: pila real monótona para toda matroide de rango 3 y pesos supercrecientes (sin computadora)

**Teorema PR-C.** Sea $N$ una matroide **cualquiera** de rango 3 sobre $m$ puntos con vector de pesos $a\in\mathbb Z_{\ge1}^m$. Si existe un ordenamiento $q=(p_1,\dots,p_m)$ de los puntos tal que $\{p_1,p_2,p_3\}$ es una base y, para todo $k=3,\dots,m-1$ y toda recta $L$ de $N$ que pasa por $p_{k+1}$ y **no** contiene a $p_k$,
$$a\big(L\cap\{p_1,\dots,p_{k-1}\}\big)\le a_{p_k}+1,\tag{$\star$}$$
entonces $(N,a)$ admite una pila real anidada en un solo eje (Conjetura A) y $h(N^*)$ es una O-sucesión pura. **Probado sin computadora.**

*Prueba.* Abreviamos $a_i:=a_{p_i}$ y $n_k:=\sum_{i=1}^k a_i$. Para cada $k=3,\dots,m-1$, sea $B_k:=\overline{p_kp_{k+1}}\cap\{p_1,\dots,p_{k-1}\}$ (posiblemente vacío); si $B_k\ne\emptyset$, entonces $B_k$ es una clase de $N_k/p_k$, y $C^*_{k+1}:=B_k\cup\{p_k\}$ es la clase de $p_k$ en $N_{k+1}/p_{k+1}$. Para $k=3$, como $\{p_1,p_2,p_3\}$ es base, $B_3\in\{\emptyset,\{p_1\},\{p_2\}\}$; elegimos $\pi_3$ poniendo $B_3$ primero si $B_3\ne\emptyset$.

Inductivamente, para $k=4,\dots,m$, construimos $\pi_k$ manteniendo la siguiente regla de extremos:
- Si $B_{k-1}\ne\emptyset$ fue colocada en el extremo $E\in\{\text{PRIMERO},\text{ÚLTIMO}\}$ de $\pi_{k-1}$, colocamos $C^*_k=B_{k-1}\cup\{p_{k-1}\}$ en ese **mismo** extremo $E$ de $\pi_k$.
- Si además $k<m$ y $B_k\ne\emptyset$:
  - si $B_k=C^*_k$ (es decir, $p_{k-1},p_k,p_{k+1}$ son colineales), $B_k$ ya quedó en el extremo $E$;
  - si $B_k\ne C^*_k$, colocamos $B_k$ en el extremo **opuesto** $\bar E$ de $\pi_k$ (si $B_{k-1}=\emptyset$, ponemos $B_k$ primero).
- Las demás clases de $N_k/p_k$ van en medio en cualquier orden.

Verifiquemos `(Win)` en el paso $k\to k+1$ ($3\le k\le m-1$, $\tau=a_k$). Por $(\star)$, toda clase $C\ne C^*_{k+1}$ de $N_{k+1}/p_{k+1}$ tiene masa $a(C)\le a_k+1$.
- *Caso 1: $B_k=\emptyset$.* Entonces $C^*_{k+1}=\{p_k\}$ también mide $a_k\le a_k+1$, de modo que todas las clases de $\pi_{k+1}$ miden $\le a_k+1$. Para cualquier corte interior $W$ de $\pi_k$ ($1\le a(W)\le n_{k-1}-1$), el intervalo $[a(W),a(W)+a_k]\subseteq[1,n_k-1]$ contiene $a_k+1$ enteros consecutivos; como las sumas parciales de $\pi_{k+1}$ van de $0$ a $n_k$ con saltos $\le a_k+1$, alguna suma parcial interior $a(W')$ cae en $[a(W),a(W)+a_k]$.
- *Caso 2: $B_k\ne\emptyset$ colocada PRIMERO en $\pi_k$, y $C^*_{k+1}=B_k\cup\{p_k\}$ colocada PRIMERO en $\pi_{k+1}$.* El primer corte interior de $\pi_k$ es $a(B_k)$, luego todo corte interior $W$ de $\pi_k$ cumple $a(B_k)\le a(W)\le n_{k-1}-1$. El primer corte interior de $\pi_{k+1}$ es $W'_1=C^*_{k+1}$ con masa $a(B_k)+a_k<n_k$ (pues $N_{k+1}$ tiene rango 3).
  - Si $a(W)\le a(B_k)+a_k$, entonces $a(W)\le a(W'_1)=a(B_k)+a_k\le a(W)+a_k$ y $W'_1$ cubre a $W$.
  - Si $a(W)>a(B_k)+a_k$, entonces $[a(W),a(W)+a_k]\subseteq[a(W'_1)+1,n_k-1]$; las clases restantes de $\pi_{k+1}$ particionan $[a(W'_1),n_k]$ con saltos $\le a_k+1$, luego alguna suma parcial interior cae en $[a(W),a(W)+a_k]$.
- *Caso 3: $B_k\ne\emptyset$ colocada ÚLTIMO en $\pi_k$, y $C^*_{k+1}=B_k\cup\{p_k\}$ colocada ÚLTIMO en $\pi_{k+1}$.* El último corte interior de $\pi_k$ es $W_{\mathrm{ult}}$ de masa $M:=n_{k-1}-a(B_k)\in[1,n_{k-1}-1]$, y todo corte interior $W$ de $\pi_k$ cumple $1\le a(W)\le M$. El último corte interior de $\pi_{k+1}$ tiene masa $n_k-a(C^*_{k+1})=(n_{k-1}+a_k)-(a(B_k)+a_k)=M$!
  - Si $a(W)\ge M-a_k$, entonces $a(W)\le M\le a(W)+a_k$, luego el último corte de $\pi_{k+1}$ cubre a $W$.
  - Si $a(W)<M-a_k$, entonces $[a(W),a(W)+a_k]\subseteq[1,M-1]$; las clases anteriores a $C^*_{k+1}$ en $\pi_{k+1}$ particionan $[0,M]$ con saltos $\le a_k+1$, luego alguna suma parcial interior cae en $[a(W),a(W)+a_k]$.

Por el Lema 1(1), $(N,a)$ admite una pila real anidada en un eje. $\square$

**Corolario PR-Exp (pesos supercrecientes / potencias de 2 en TODA matroide de rango 3).** Para **toda** matroide $N$ de rango 3 (representable o no, rectas de cualquier tamaño) y todo vector de pesos con $a_k\ge\sum_{i=1}^{k-1}a_i-1$ para $k=3,\dots,m-1$ (con $\{p_1,p_2,p_3\}$ base), en particular para **potencias de 2** $a_i=2^{i-1}$ en cualquier ordenación que empiece en una base, vale la Conjetura A y la Conjetura de Stanley. **Probado sin computadora.**
*Prueba.* Para toda $L\ni p_{k+1}$ sin $p_k$, $a(L\cap\{p_1,\dots,p_{k-1}\})\le\sum_{i=1}^{k-1}a_i\le a_k+1$. $\square$

**Corolario PR-Fib (pesos Fibonacci en toda matroide con rectas $\le3$).** Si toda recta de $N$ tiene a lo sumo 3 puntos (ej. sistemas triples de Steiner $\mathrm{STS}(v)$, $\mathrm{AG}(2,3)$, Fano, no-Fano) y los pesos en un orden que empieza en una base cumplen $a_1\le\dots\le a_m$ y $a_k\ge a_{k-1}+a_{k-2}-1$ para $k\ge3$, entonces vale la Conjetura A y Stanley. **Probado sin computadora.**
*Prueba.* Toda recta $L\ni p_{k+1}$ sin $p_k$ contiene a lo sumo $2$ puntos de $\{p_1,\dots,p_{k-1}\}$, de masa $\le a_{k-1}+a_{k-2}\le a_k+1$. $\square$

**Corolario PR-Unif (matroides uniformes).** Para toda matroide uniforme $U_{3,m}$ y todo $a\in\mathbb Z_{\ge1}^m$, ordenando $a_1\le\dots\le a_m$, toda recta $L\ni p_{k+1}$ sin $p_k$ tiene a lo sumo 1 punto previo de masa $\le a_{k-1}\le a_k<a_k+1$, recuperando la Conjetura A y Stanley en 2 líneas. **Probado sin computadora.**

---

## 4. Teorema EP-A: extensiones libres y principales iteradas en pilas reales (sin computadora)

**Teorema EP-A.** Sea $(N,a)$ una matroide de rango 3 que admite una pila real anidada en un eje cuyo último punto insertado es $p_m$ (piso final $\pi_m$). Sea $N'=N+e$ obtenida agregando un nuevo punto $e$ de peso **arbitrario** $a_e\ge1$ en uno de los dos modos siguientes:
1. *(Extensión libre, $d=0$):* $e$ no entra en ninguna recta de $N$ de tamaño $\ge2$ (forma rectas de 2 puntos con cada punto de $N$).
2. *(Extensión principal por $p_m$, $d=1$):* $e$ entra en una única recta $L$ de $N$ que **contiene a $p_m$** (y forma rectas de 2 puntos con cada punto fuera de $L$).

Entonces $(N',a')$ también admite una pila real anidada en un eje con último punto insertado $e$. **Probado sin computadora.**

*Prueba.* Escribamos $\pi_m=(C_1,\dots,C_r)$ para las clases de $N/p_m$.
1. En el caso libre, las clases de $N'/e$ son todos los singletones $\{p\}$ ($p\in N$). Definimos $\pi_{m+1}$ refinando $\pi_m$ (listando los singletones de $C_1$, luego los de $C_2$, …, los de $C_r$, y finalmente $\{p_m\}$). Todo corte interior $W=C_1\cup\cdots\cup C_j$ de $\pi_m$ aparece idénticamente como corte interior $W'=W$ de $\pi_{m+1}$, cumpliendo $a(W)\le a(W')=a(W)\le a(W)+a_{p_m}$.
2. En el caso de una recta $L\ni p_m$, el conjunto $L\setminus\{p_m\}$ es exactamente una clase $C_{j_0}$ de $N/p_m$, y las clases de $N'/e$ son $L=C_{j_0}\cup\{p_m\}$ junto con todos los singletones $\{p\}$ para $p\in N\setminus L$. Definimos $\pi_{m+1}$ listando los singletones de $C_1,\dots,C_{j_0-1}$, luego la clase $L=C_{j_0}\cup\{p_m\}$, y luego los singletones de $C_{j_0+1},\dots,C_r$. Para cada corte interior $W=C_1\cup\cdots\cup C_j$ de $\pi_m$:
   - si $j<j_0$, el corte $W'=W$ de $\pi_{m+1}$ cumple $a(W')=a(W)\in[a(W),a(W)+a_{p_m}]$;
   - si $j\ge j_0$, el corte $W'=W\cup\{p_m\}$ de $\pi_{m+1}$ cumple $a(W')=a(W)+a_{p_m}\in[a(W),a(W)+a_{p_m}]$.

En ambos casos `(Win)` vale idénticamente sin ninguna hipótesis sobre los pesos, y el Lema 1(1) concluye. $\square$

**Corolario.** Las geometrías no realizables `8_51` (Fano + punto libre) y `8_28` (no-Fano + punto libre), así como cualquier torre arbitraria de puntos libres y cadenas de rectas largas con pesos arbitrarios sobre Fano, no-Fano, $\mathrm{AG}(2,3)$ o toda matroide del Teorema PR-C, satisfacen la Conjetura A y la Conjetura de Stanley sin computadora.

---

## 5. Cierre incondicional de $m\le8$ puntos (106/106) y de $\mathrm{AG}(2,3)$ ($m=9$) para todos los pesos

Aplicando el criterio algebraico exacto `(Cono)` del Lema 1(2) sobre las órbitas de permutaciones de pesos $1\le a_{w_1}\le\dots\le a_{w_m}$ módulo $\mathrm{Aut}(N)$, el programa `control_conos.py` construye y verifica independientemente un cubrimiento finito explícito de pilas reales de 1 eje para el **100 % de las órbitas de pesos** de:

1. **Teorema M8 (todas las matroides de corrango 3 con $m\le8$ clases paralelas, pesos arbitrarios $a\in\mathbb Z_{\ge1}^m$).**
   - Para $m=3$: una base ponderada $\{p_1,p_2,p_3\}$ tiene certificado $T_3=\{(a_1-1,a_2-1,a_3-1)\}$.
   - Para $m=4,5,6,7$ (38 geometrías): todas cubiertas al 100 % directamente por pilas reales de 1 eje (más el caso de abanico de la Proposición 1.1). Máximo de pilas por geometría: 1 ($m=4,5$), 2 ($m=6$), 8 ($m=7$).
   - Para $m=8$ (68 geometrías): 1 abanico (Proposición 1.1), 23 geometrías con un punto libre de rango 3 reducidas a $m=7$ por el Teorema EP-A(1) (incluidas `8_28` y `8_51`), y las **44 restantes** (incluidas `8_44, 8_52, 8_54, 8_59, 8_60`) cubiertas al 100 % en todas sus órbitas por pilas reales explícitas de 1 eje (máximo 80 pilas por geometría).
   - **Nota sobre incondicionalidad:** En `NL` §5 se había cerrado la realizabilidad tropical de 97/106 geometrías de $4\le m\le8$ (condicional a los Teoremas A y B′ de arreglos tropicales) quedando 9 no realizables. Aquí las **106/106 geometrías** quedan probadas directamente por pilas reales de 1 eje (Conjetura A), sin usar arreglos tropicales.

2. **Teorema AG(2,3) (plano afín $\mathrm{AG}(2,3)$, $m=9$, pesos arbitrarios $a\in\mathbb Z_{\ge1}^9$).**
   - $\mathrm{AGL}_2(\mathbb F_3)$ tiene orden 432 y parte las $9!=362.880$ permutaciones de pesos en exactamente **840 órbitas** ($720$ cuando los tres puntos más livianos forman base y $120$ cuando son colineales).
   - `control_conos.py` exhibe y verifica un cubrimiento exacto de las **840/840 órbitas** mediante **18 pilas reales explícitas de 1 eje**, cada una verificada simbólicamente con `verify_stack_symbolic` y numéricamente contra la función de Hilbert exacta $H_N$ en vectores concretos (crecientes y potencias de 2, $n=511$).

**Verificación (`control_conos.py`, `control_conos.log`):**
- Fano y sus 128 relajaciones: 5.040/5.040 órdenes de pesos verificados + 50/50 vectores concretos con `H_<T> == H_N` exacto en la fórmula cerrada de 8 monomios y en no-Fano (9 monomios).
- Teorema PR-C: `H_<T> == H_N` exacto en Fano($2^p$, $n=127$), no-Fano($2^p$, $n=127$), $\mathrm{AG}(2,3)(2^p, n=511)$, $\mathrm{PG}(2,3)(2^p, n=8.191)$ y $\mathrm{STS}(13)$ con pesos Fibonacci ($n=609$).
- Teorema EP-A: torre de 11 puntos sobre Fano con `H_<T> == H_N` exacto.
- Teorema M8: 106/106 geometrías ($m=4,\dots,8$), cada pila del cubrimiento verificada simbólicamente y contra `H_N` en un vector concreto de su cono.
- Teorema AG(2,3): 840/840 órbitas cubiertas por 18 pilas, todas verificadas simbólicamente y contra `H_N` en vectores concretos.
