# PVE multi-torre ($\tau=1$) y cierre completo de planos proyectivos y afines con dos puntos pesados arbitrarios

Fecha: 30 de noviembre de 2026. Revisión: sólo IA y cómputo. Falta revisión humana.
Carpeta: `avances-2026-11-29/algoritmo-t/`.
`RY` abrevia `avances-2026-11-29/rayos/RESULTADO.md`.
`OD` abrevia `avances-2026-11-29/algoritmo-t/TEOREMA_OD.md`.
`CON` abrevia `avances-2026-11-29/pilas-reales/TEOREMA_CONOS.md`.

---

## 0. Estados

| Enunciado | Estado |
|---|---|
| **Teorema MT** (PVE fina multi-torre $\tau=1$ para $r\ge1$ puntos pesados colineales $H_0\subseteq L_0$ con pesos arbitrarios $(a_1,\dots,a_r)\in\mathbb Z_{\ge1}^r$, independiente de los pesos) | **Probado sin computadora.** Generaliza el `Teorema 1` y el `Lema 4` de `RY` de $r=1$ a $r\ge1$ arbitrario. Control: PVE completas + Hilbert exacto $H_\Gamma=H_N$ en 8 instancias de $\mathrm{PG}(2,q)$ y $\mathrm{AG}(2,q)$ con $r\in\{2,3\}$ (`control_teorema_mt.log`). |
| **Lema MT-Tablero** (reducción a un tablero perforado $\mathfrak B^{**}$ vía cualquier inyección $\phi:\mathcal M\to\{1,\dots,k-1\}$ con $\phi(z)\ge z$, con identidad exacta $e^{**}=e_{\mathrm{rem}}-\sum_{z\in\mathcal M}(\phi(z)-z)$) | **Probado sin computadora.** |
| **Teorema $r$H-A** (inflado de $r$ puntos colineales con pesos arbitrarios $(a_1,\dots,a_r)\in\mathbb Z_{\ge1}^r$ en una pila real de 1 eje cuyo último bloque de $r$ pisos coloca $B_j=L_0\cap S_{j-1}$ primero) | **Probado sin computadora.** |
| **Corolario MT-AG-2**: Conjetura de Stanley para **TODO plano afín $\mathcal A_q$** de todo orden $q\ge2$ (desarguesiano o no) con **cualesquiera dos puntos** de pesos arbitrarios $(a_1,a_2)\in\mathbb Z_{\ge1}^2$ | **Probado sin computadora para $q=2$ y todo $q\ge4$** (una línea: $(q^2-7q+12)^2+108>0$); $q=3$ cubierto por `Teorema AG(2,3)` de `CON` (verificación simbólica exacta). |
| **Corolarios MT-PG-$r$ y MT-AG-$r$**: Conjetura de Stanley para **todo plano proyectivo $\Pi_q$ y todo plano afín $\mathcal A_q$** (desarguesianos o no) con **$r\ge2$ puntos pesados colineales** de pesos arbitrarios $(a_1,\dots,a_r)\in\mathbb Z_{\ge1}^r$, para todo $q\ge(r+4)^2$ (y $r=2$ en $\Pi_q$ para todo $q\ge16$) | **Probado sin computadora** vía `Teorema MT` + `Teorema OD`. Control en `control_teorema_mt.log`: $r=2,3,4$ en rangos largos y umbral $q=(r+4)^2$ para $2\le r\le10$. |
| **Corolario MT-PG-2**: Conjetura de Stanley para **TODO plano proyectivo $\Pi_q$** de todo orden $q\ge2$ (desarguesiano o no) con **cualesquiera dos puntos** de pesos arbitrarios $(a_1,a_2)\in\mathbb Z_{\ge1}^2$ | **Probado** ($q=2$ sin computadora por `Teorema Fano-Relax`; $q\ge16$ sin computadora por `MT-PG-r`; $q=3,4$ por pilas reales explícitas de `Teorema 2H-A` verificadas simbólicamente; $5\le q\le15$ por cadenas explícitas `(C1)+(C2)` de D original en $\mathfrak B^{**}$ para todo entero $q$, sin depender de resultados de no existencia de órdenes $6,10,\dots$). |
| Dos puntos pesados arbitrarios en geometrías generales de rango 3; tres o más puntos pesados no colineales en $\Pi_q$ para $q\ge3$ | **Abierto.** |

---

## 1. Teorema MT: PVE fina multi-torre ($\tau=1$)

Sea $N$ una matroide simple de rango 3 (espacio lineal simple), sea $L_0$ una recta de $N$ y sea $H_0=\{v_1,\dots,v_r\}\subseteq L_0$ un subconjunto de $r\ge1$ puntos colineales. Dado cualquier vector de pesos $\mathbf a=(a_1,\dots,a_r)\in\mathbb Z_{\ge1}^r$, denotamos por $N(\mathbf a)$ la matroide ponderada que asigna peso $a_i$ a $v_i$ ($1\le i\le r$) y peso $1$ a todo punto $x\notin H_0$.

Ponemos:
- $u_0:=|L_0\setminus H_0|\ge0$, $K:=\operatorname{masa}(L_0)=u_0+\sum_{i=1}^r a_i$, $k:=|N\setminus L_0|$ y $n:=K+k$ (masa total de $N(\mathbf a)$);
- para cada $v\in H_0$, sean $g_1(v),\dots,g_{d_v-1}(v)\ge1$ los tamaños exteriores (en $N\setminus L_0$) de las $d_v-1$ rectas distintas de $L_0$ que pasan por $v$ (como cada tal recta corta a $L_0$ sólo en $v$, $\sum_{i=1}^{d_v-1}g_i(v)=k$);
- la **torre no creciente** de $v\in H_0$: poniendo $h_v:=\max_i g_i(v)-1$ y, para $1\le c\le h_v$ y $1\le s\le k$,
  $$z_c(v):=\sum_{i=1}^{d_v-1}\big(g_i(v)-c\big)^+,\qquad j_s(v):=\#\{1\le c\le h_v:\ z_c(v)\ge s\},\qquad w_s(v):=a_v+j_s(v);$$
- el multiconjunto de saltos de torres $\mathcal M:=\bigsqcup_{v\in H_0}\{z_1(v),\dots,z_{h_v}(v)\}$ (como $z_1(v)=k-(d_v-1)\le k-1$, todo elemento de $\mathcal M$ pertenece a $\{1,\dots,k-1\}$);
- el **perfil de capacidad remanente** (independiente de $\mathbf a$):
  $$H_s:=u_0+(k-s)-\sum_{v\in H_0}j_s(v)=u_0+(k-s)-\#\{z\in\mathcal M:\ z\ge s\},\qquad 1\le s\le k;$$
- las **rectas remanentes** $\mathcal L_{\mathrm{rem}}:=\{F\in\mathcal L(N):\ F\ne L_0\text{ y }F\cap H_0=\emptyset\}$ (todas formadas únicamente por puntos de peso $1$, con cardinal $e_{\mathrm{rem}}:=|\mathcal L_{\mathrm{rem}}|$), sus conteos $b_\mu^{\mathrm{rem}}:=\#\{F\in\mathcal L_{\mathrm{rem}}:\ |F|>\mu\}$ ($\mu\ge2$) y sus demandas por nivel
  $$E_i^{\mathrm{rem}}:=\sum_{F\in\mathcal L_{\mathrm{rem}}}(|F|-1-i)^+,\qquad 1\le i\le J:=\max\big(0,\,\max_{F\in\mathcal L_{\mathrm{rem}}}|F|-2\big).$$

Una **familia de cadenas** $\mathcal C$ para $\mathcal L_{\mathrm{rem}}$ consiste en listas $(\lambda_1,\dots,\lambda_q)$ en $\{1,\dots,k\}$ ($1\le q\le J$) estrictamente decrecientes salvo posibles empates en $k$. Para cada $1\le s\le k$ definimos su ocupación de piso
$$T_{\mathrm{rem}}(s):=\sum_{\text{ch}\in\mathcal C:\ \lambda_1\ge s}\big(1+\#\{\ell:\ \lambda_\ell\ge s\}\big).$$

**Teorema MT (PVE fina multi-torre $\tau=1$).** Con la notación anterior, supongamos que existe una familia de cadenas $\mathcal C$ que cumple:
- `(M1)` para cada $1\le i\le J$, las etiquetas de nivel $i$ en $\mathcal C$ suman exactamente $E_i^{\mathrm{rem}}$ (vacío si $J=0$, tomando $\mathcal C=\emptyset$);
- `(M2)` $T_{\mathrm{rem}}(s)\le H_s$ para todo $1\le s\le k$;
- `(M3)` $r\ge2$, o bien $r=1$ y $H_s\ge1$ para todo $1\le s\le k$.

Entonces, para **TODO** vector de pesos $\mathbf a=(a_1,\dots,a_r)\in\mathbb Z_{\ge1}^r$, existe una pila fina $(\pi_1,\dots,\pi_k)$ ($\tau=1$) cuyo ideal de orden puro $\Gamma$ tiene función de Hilbert igual a $h(N(\mathbf a)^*)$. En particular, $h(N(\mathbf a)^*)$ es una O-sucesión pura para todo $\mathbf a\in\mathbb Z_{\ge1}^r$. **Probado sin computadora.**

*Prueba.* Fijemos $\mathbf a\in\mathbb Z_{\ge1}^r$ y un orden cualquiera $I_1,\dots,I_m$ ($m=r+|\mathcal C|$) de los $r$ ítems de torre y las $|\mathcal C|$ cadenas de $\mathcal C$. Para cada ítem $i$ y cada piso $1\le s\le k$ definimos su ancho $t_i(s)$:
- si $I_i$ es la torre de $v\in H_0$, $t_i(s):=w_s(v)=a_v+j_s(v)\ge a_v\ge1$; como $z_1(v)>\dots>z_{h_v}(v)\ge1$ son estrictamente decrecientes para un $v$ fijo, vale $t_i(s)-t_i(s+1)\in\{0,1\}$ para todo $1\le s<k$;
- si $I_i$ es una cadena $(\lambda_1,\dots,\lambda_q)\in\mathcal C$, $t_i(s):=1+\#\{\ell:\lambda_\ell\ge s\}$ si $s\le\lambda_1$ y $t_i(s):=0$ si $s>\lambda_1$. Como las etiquetas menores que $k$ son distintas, para todo $1\le s<k$ ocurre exactamente una de cuatro transiciones: $t_i(s+1)=t_i(s)\ge2$; $t_i(s+1)=t_i(s)-1\ge2$; $t_i(s)=2$ y $t_i(s+1)=0$; o $t_i(s)=t_i(s+1)=0$.

Construimos inductivamente composiciones $\pi_1,\dots,\pi_k$ donde cada $\pi_s$ consiste en las partes $t_i(s)>0$ en su orden fijo $i=1,\dots,m$, separadas por bloques de arena (partes de tamaño $1$), con masa total $n-s$.
- *Piso $s=1$:* la suma de anchos vivos es $\sum_{v\in H_0}w_1(v)+T_{\mathrm{rem}}(1)=(n-1)-(H_1-T_{\mathrm{rem}}(1))\le n-1$ por `(M2)`. Colocamos los ítems con $t_i(1)>0$ seguidos de $H_1-T_{\mathrm{rem}}(1)\ge0$ unidades de arena al final.
- *Paso $s\to s+1$ ($1\le s<k$):* decimos que un ítem $i$ está *afectado* si $t_i(s)>t_i(s+1)$ (es decir, $t_i(s+1)=t_i(s)-1\ge1$, o bien $t_i(s)=2$ y $t_i(s+1)=0$).
  1. *(Reemplazo conservando la masa $n-s$.)* En $\pi_s$ reemplazamos simultáneamente cada ítem afectado $i$ de ancho $w=t_i(s)$ por el par $(w-1,1)$ si $t_i(s+1)=w-1\ge1$, o por el par $(1,1)$ si $w=2$ y $t_i(s+1)=0$; dejamos intactos los ítems no afectados y toda la arena. Sea $\tilde\pi_s$ la composición resultante. Si un ítem afectado $i$ ocupaba el intervalo $[x_i,x_i+w_i)$ en $\pi_s$, las sumas parciales de $\tilde\pi_s$ son exactamente las sumas parciales de $\pi_s$ junto con $\{x_i+w_i-1:i\text{ afectado}\}$.
  2. *(Borrado de una unidad de arena para bajar a masa $n-s-1$.)*
     - *Caso 1: existe al menos un ítem afectado.* Sea $i^*$ el último (más a la derecha) ítem afectado. Su reemplazo en $\tilde\pi_s$ termina con una parte $1$ en $[x_{i^*}+w_{i^*}-1,\ x_{i^*}+w_{i^*})$. Borramos esa parte $1$ para obtener $\pi_{s+1}$ (de masa $n-s-1$). Sea $l'$ un corte propio de $\pi_{s+1}$ ($0<l'<n-s-1$):
       - si $l'<x_{i^*}+w_{i^*}-1$, entonces $l'$ es suma parcial propia de $\tilde\pi_s$: o bien $l'$ ya es corte propio de $\pi_s$, o bien $l'=x_i+w_i-1$ para algún afectado $i<i^*$, en cuyo caso $l:=x_i+w_i\le x_{i^*}<n-s$ es corte propio de $\pi_s$ con $l=l'+1$;
       - si $l'=x_{i^*}+w_{i^*}-1$, como $l'<n-s-1$, resulta $l:=x_{i^*}+w_{i^*}=l'+1<n-s$, que es corte propio de $\pi_s$;
       - si $l'>x_{i^*}+w_{i^*}-1$, entonces $l:=l'+1\in(x_{i^*}+w_{i^*},n-s)$ es suma parcial propia de $\tilde\pi_s$ estrictamente a la derecha de $i^*$; como ningún ítem a la derecha de $i^*$ está afectado, $l$ ya es corte propio de $\pi_s$.
     - *Caso 2: ningún ítem está afectado.* Entonces $\tilde\pi_s=\pi_s$ y $\sum_i t_i(s)=\sum_i t_i(s+1)\le n-(s+1)$ por `(M2)` en $s+1$. Luego $\pi_s$ contiene al menos una unidad de arena, digamos en $[u,u+1)$. La borramos para obtener $\pi_{s+1}$. Todo corte propio $l'$ de $\pi_{s+1}$ cumple $l'\le u$ (corte propio de $\pi_s$) o $l'>u$ ($l=l'+1$ es corte propio de $\pi_s$).

En ambos casos se preserva la ventana $\tau=1$ ($l'\le l\le l'+1$) y el orden relativo de los ítems vivos. Además cada $\pi_s$ tiene al menos dos partes por `(M3)` (si $r\ge2$, las $r$ torres tienen $w_s(v)\ge1$ en todo piso; si $r=1$, la torre más la masa remanente $H_s\ge1$ dan al menos dos partes).

*Balance de Hilbert.* Como en la prueba del `Lema 0` de `RY` §2, la serie de Hilbert del ideal puro $\Gamma$ de grado $n-3$ coincide con $H_{N(\mathbf a)}$ (ecuación `(Z)` de `RY` §2, válida para pesos arbitrarios) si y sólo si para todo $\mu\ge2$ el número total $c_\mu$ de partes de tamaño $\mu$ en $\pi_1,\dots,\pi_k$ satisface
$$c_\mu=\#\{F\in\mathcal L(N):\ \operatorname{masa}(F)>\mu\}-\sum_{x\in N}(d_x-1)[a_x>\mu]-[K>\mu].\tag{$C_{\mathbf a}$}$$
En el segundo miembro de $(C_{\mathbf a})$:
- $L_0$ aporta $[K>\mu]$, que cancela $-[K>\mu]$;
- todo $x\notin H_0$ tiene $a_x=1$, luego $[a_x>\mu]=0$ para $\mu\ge2$;
- cada $v\in H_0$ tiene $d_v-1$ rayos $F\ne L_0$ de masas $a_v+g_i(v)$, que junto con $-(d_v-1)[a_v>\mu]$ aportan
  $$\sum_{i=1}^{d_v-1}\big([a_v+g_i(v)>\mu]-[a_v>\mu]\big)=\#\{i:\ a_v\le\mu\le a_v+g_i(v)-1\};$$
- las rectas de $\mathcal L_{\mathrm{rem}}$ tienen sólo puntos de peso $1$ y aportan $b_\mu^{\mathrm{rem}}$.

En el primer miembro de $(C_{\mathbf a})$:
- para cada $v\in H_0$, la torre $(w_s(v))_{s=1}^k$ toma valor $a_v+c$ ($c\ge1$) en $z_c(v)-z_{c+1}(v)=\#\{i:g_i(v)\ge c+1\}$ pisos, y valor $a_v$ en $k-z_1(v)=d_v-1=\#\{i:g_i(v)\ge1\}$ pisos; luego para todo $\mu\ge2$ aporta exactamente $\#\{i:a_v\le\mu\le a_v+g_i(v)-1\}$ partes;
- por `(M1)`, las cadenas de $\mathcal C$ tienen en el piso $s$ tantas partes $\ge\mu$ ($\mu\ge2$) como etiquetas de nivel $\mu-1$ con $\lambda_{\mu-1}\ge s$; sumando en $s=1,\dots,k$ dan $E_{\mu-1}^{\mathrm{rem}}$, luego exactamente $E_{\mu-1}^{\mathrm{rem}}-E_\mu^{\mathrm{rem}}=b_\mu^{\mathrm{rem}}$ partes de tamaño $\mu$;
- la arena sólo aporta partes de tamaño $1$.

Vale $(C_{\mathbf a})$ para todo $\mu\ge2$, luego $P_\Gamma=H_{N(\mathbf a)}$. $\square$

---

### 1.1. Lema MT-Tablero (reducción a un tablero perforado)

**Lema MT-Tablero.** En el marco del Teorema MT, supongamos que $u_0\ge1$ y que existe una aplicación inyectiva $\phi:\mathcal M\to\{1,\dots,k-1\}$ tal que $\phi(z)\ge z$ para todo $z\in\mathcal M$. Sea $Z^*:=\phi(\mathcal M)\subset\{1,\dots,k-1\}$ y sea $\mathfrak B^{**}$ el tablero perforado con $u_0$ filas de longitud $k$ y una fila de cada longitud de $\{1,\dots,k-1\}\setminus Z^*$. Entonces:
1. El área del perfil real $(H_s)_{s=1}^k$ cumple la identidad exacta
   $$\sum_{s=1}^k H_s=2E_1^{\mathrm{rem}}+\sum_{i=2}^J E_i^{\mathrm{rem}}+e_{\mathrm{rem}}.$$
2. La holgura exacta de $\mathfrak B^{**}$ frente a las demandas $E_1^{\mathrm{rem}},\dots,E_J^{\mathrm{rem}}$ es
   $$e^{**}:=\operatorname{area}(\mathfrak B^{**})-\Big(2E_1^{\mathrm{rem}}+\sum_{i=2}^J E_i^{\mathrm{rem}}\Big)=e_{\mathrm{rem}}-\sum_{z\in\mathcal M}\big(\phi(z)-z\big).$$
3. Toda familia de cadenas $\mathcal C$ que cumpla `(C1)+(C2)` en $\mathfrak B^{**}$ (en particular, si $\mathfrak B^{**}$ satisface el `Teorema OD`) cumple `(M1)+(M2)+(M3)` del Teorema MT, certificando la Conjetura de Stanley para $N(\mathbf a)$ en **todo** $\mathbf a\in\mathbb Z_{\ge1}^r$.

**Probado sin computadora.**

*Prueba.*
(1) Contamos de dos maneras los pares no ordenados de puntos en $N\setminus H_0$ que no están ambos en $L_0\setminus H_0$: hay $\binom k2$ pares en $N\setminus L_0$ y $u_0 k$ pares con un punto en $L_0\setminus H_0$ y uno en $N\setminus L_0$. Por otro lado, cada tal par determina una única recta $F\ne L_0$: si $F$ pasa por $v\in H_0$ aporta $\binom{g_i(v)}2$ pares, y si $F\in\mathcal L_{\mathrm{rem}}$ aporta $\binom{|F|}2$ pares. Como $\sum_{c=1}^{h_v}z_c(v)=\sum_{i=1}^{d_v-1}\binom{g_i(v)}2$ y $2(\ell-2)^++\sum_{i\ge2}(\ell-1-i)^+=\binom\ell2-1$ para todo $\ell\ge2$, resulta
$$\sum_{s=1}^k H_s=u_0k+\binom k2-\sum_{z\in\mathcal M}z=\sum_{F\in\mathcal L_{\mathrm{rem}}}\binom{|F|}2=2E_1^{\mathrm{rem}}+\sum_{i=2}^J E_i^{\mathrm{rem}}+e_{\mathrm{rem}}.$$
(2) El tablero $\mathfrak B^{**}$ tiene área $u_0k+\binom k2-\sum_{z\in\mathcal M}\phi(z)=\sum_{s=1}^k H_s-\sum_{z\in\mathcal M}(\phi(z)-z)$, de donde sale la fórmula para $e^{**}$.
(3) Como $\phi(z)\ge z$ para todo $z\in\mathcal M$, vale $\{z\in\mathcal M:z\ge s\}\subseteq\{z\in\mathcal M:\phi(z)\ge s\}$ para cada $1\le s\le k$. Luego el número $H_s^{**}$ de filas de $\mathfrak B^{**}$ de longitud $\ge s$ cumple
$$H_s^{**}=u_0+(k-s)-\#\{z\in\mathcal M:\ \phi(z)\ge s\}\le u_0+(k-s)-\#\{z\in\mathcal M:\ z\ge s\}=H_s.$$
Así `(C2)` en $\mathfrak B^{**}$ implica $T_{\mathrm{rem}}(s)\le H_s^{**}\le H_s$ para todo $1\le s\le k$, es decir `(M2)`. Además $H_s\ge H_k=u_0\ge1$, luego vale `(M3)`. $\square$

---

## 2. Teorema $r$H-A: inflado de una recta en pilas reales de 1 eje

El Teorema MT exige $u_0\ge1$ y suficientemente grande en $\Pi_q$; para los planos pequeños $\mathrm{PG}(2,3)$ y $\mathrm{PG}(2,4)$ (y en general para matroides con $r$ puntos pesados colineales cuando no conviene usar $\tau=1$) disponemos de un mecanismo dual en pilas reales anidadas en 1 eje (`CON` §1, `Lema 1` y `Proposición 1.1`).

**Teorema $r$H-A.** Sea $N$ una matroide simple de rango 3, sea $L_0$ una recta de $N$ y sea $H_0=\{h_1,\dots,h_r\}\subseteq L_0$ ($r\ge1$). Supongamos que el espacio simple $(N,\mathbf 1)$ admite una pila real anidada en un eje (iniciando en una base colineal $L_{\mathrm{base}}\subseteq N\setminus H_0$ de $b\ge2$ puntos) cuyos últimos $r$ puntos insertados son $h_1,\dots,h_r$ en ese orden, y tal que en cada uno de los últimos $r$ pisos $\pi_{s_j}$ ($j=1,\dots,r$, donde $S_{j-1}=(N\setminus H_0)\cup\{h_1,\dots,h_{j-1}\}$), siempre que $B_j:=L_0\cap S_{j-1}$ sea no vacío, la clase $B_j$ de $N_{s_j}/h_j$ ocupa la **primera posición** de $\pi_{s_j}$.
Entonces **esa misma pila** (mismo orden de inserción y mismos órdenes de clases en cada piso) satisface `(Win)` del `Lema 1` de `CON` para $N(\mathbf a)$ en **TODO** vector de pesos $\mathbf a=(a_1,\dots,a_r)\in\mathbb Z_{\ge1}^r$ sobre $H_0$ (y peso $1$ fuera de $H_0$). En particular, $N(\mathbf a)$ cumple la Conjetura A y la Conjetura de Stanley para todo $\mathbf a\in\mathbb Z_{\ge1}^r$. **Probado sin computadora.**

*Prueba.* Verificamos `(Win)` de `CON` §1 en cada transición $\pi_k\to\pi_{k+1}$:
1. Para todo $k<s_1$: todos los puntos involucrados (incluidos $q_k$ y los bloques de $\pi_k,\pi_{k+1}$) pertenecen a $N\setminus H_0$, donde el peso es $1$. Luego `(Win)` vale por hipótesis de validez en $(N,\mathbf 1)$.
2. Para $k=s_j$ con $1\le j\le r-1$ (transición de $h_j$ a $h_{j+1}$, con espesor $a_{h_j}=a_j$):
   - Sea $B_0:=L_0\setminus H_0$. Todo corte interior $W$ de $\pi_{s_j}$ contiene a $B_j=B_0\cup\{h_1,\dots,h_{j-1}\}$ (por ser $B_j$ primera clase si $B_j\ne\emptyset$, y trivialmente si $B_j=\emptyset$ cuando $j=1,B_0=\emptyset$), luego $W=B_j\sqcup U$ con $U\subseteq(N\setminus H_0)\setminus B_0$. Así $a(W)=a(B_j)+|U|$.
   - Como $j+1\ge2$, $B_{j+1}=B_j\cup\{h_j\}$ es no vacío y es primera clase de $\pi_{s_{j+1}}$, luego todo corte interior $W'$ de $\pi_{s_{j+1}}$ tiene la forma $W'=B_j\sqcup\{h_j\}\sqcup U'$ con $U'\subseteq(N\setminus H_0)\setminus B_0$, y $a(W')=a(B_j)+a_j+|U'|$.
   - Por tanto todos los pesos anteriores $a_1,\dots,a_{j-1}$ se cancelan idénticamente:
     $$a(W')-a(W)=a_j+|U'|-|U|.$$
   - Por validez de la pila en $(N,\mathbf 1)$, dado $W$ existe un corte testigo $W'$ de $\pi_{s_{j+1}}$ tal que $0\le 1+|U'|-|U|\le 1$, es decir $|U'|-|U|\in\{-1,0\}$.
   - En consecuencia, para **todo** $a_j\ge1$,
     $$0\le a_j-1\le a_j+(|U'|-|U|)=a(W')-a(W)\le a_j,$$
     que es exactamente `(Win)`.
3. El último peso $a_r$ sólo interviene en el inflado final de `Proposición C` (`Lema 1` de `CON`), válido incondicionalmente para todo $a_r\ge1$. $\square$

---

## 3. Cierre completo de planos afines con dos puntos pesados y planos con $r$ puntos colineales

### 3.1. Corolario MT-AG-2 (todos los planos afines $\mathcal A_q$, cualesquiera dos puntos pesados)

**Corolario MT-AG-2.** Sea $\mathcal A_q$ un plano afín **cualquiera** de orden $q\ge2$ (desarguesiano o no) y sean $v_1,v_2$ dos puntos distintos cualesquiera de $\mathcal A_q$ con pesos arbitrarios $(a_1,a_2)\in\mathbb Z_{\ge1}^2$ (peso $1$ en el resto). Entonces el vector $h$ de $\mathcal A_q(a_1,a_2)^*$ es una O-sucesión pura.
**Probado sin computadora para $q=2$ y para todo $q\ge4$** (para $q=3$ vale además por `Teorema AG(2,3)` de `CON` para todos los vectores de pesos en $\mathbb Z_{\ge1}^9$).

*Prueba.* Para $q=2$, $\mathcal A_2=U_{3,4}$ queda cubierto para todo vector de pesos por el `Corolario PR-Unif` de `CON`. Para $q=3$, $\mathcal A_3\cong\mathrm{AG}(2,3)$ es único y está cubierto para todo $a\in\mathbb Z_{\ge1}^9$ por el `Teorema AG(2,3)` de `CON`.

Sea $q\ge4$. En todo plano afín dos puntos distintos $v_1,v_2$ determinan una única recta $L_0=\overline{v_1v_2}$ de $q$ puntos. Aplicamos el Teorema MT y el Lema MT-Tablero con $r=2$ y $H_0=\{v_1,v_2\}\subseteq L_0$:
- $u_0=q-2\ge2$, $k=q(q-1)$.
- Cada $v\in H_0$ tiene $q$ rectas $\ne L_0$, todas de tamaño exterior $q-1$; luego $h_v=q-2$ y $z_c(v)=q(q-1-c)$ para $1\le c\le q-2$.
- Con la inyección $\phi$ que envía las dos copias de $cq$ a $cq$ y $cq+1$ ($1\le c\le q-2$), resulta $Z^*=\{cq,cq+1:1\le c\le q-2\}\subset[1,k-2]$ (pues $(q-2)q+1=k-q+1\le k-3$), $h=|Z^*|=2(q-2)$ y $\sum_{z\in\mathcal M}(\phi(z)-z)=q-2$.
- Las rectas remanentes son las $u_0q$ rectas por $L_0\setminus H_0$ y las $q-1$ rectas paralelas a $L_0$: $e_{\mathrm{rem}}=(q-1)q-1=q^2-q-1$ rectas, todas de tamaño $q$. Así $J=q-2$, $\nu_i=(q^2-q-1)(q-1-i)$ para $1\le i\le q-2$, y por el Lema MT-Tablero
  $$e^{**}=(q^2-q-1)-(q-2)=(q-1)^2.$$

Verificamos las hipótesis del `Teorema OD` (`OD` §2) sobre $\mathfrak B^{**}$:
1. *(Condición `(N1)`.)* $k=q^2-q\ge 3q-5=2(q-2)+(q-2)+1=h+J+1$, cierto para todo $q\ge4$ (pues $(q-2)^2\ge4>0$).
2. *(Ronda 1 exacta.)* Las $J+1=q-1$ filas mayores de $\mathfrak B^{**}$ son las $u_0=q-2$ filas de longitud $k=q^2-q$ seguidas de $f_{q-2}^{(1)}=k-1=q^2-q-1$ (que no es agujero). Para $1\le i\le q-3$ vale $\nu_i\ge 2(q^2-q-1)>k$, y para $i=q-2$ vale $\nu_{q-2}=q^2-q-1=f_{q-2}^{(1)}$ **exactamente**.
   Luego todos los niveles $1,\dots,q-2$ son regulares en la ronda 1: como $u_0=q-2\ge2$, $f_0^{(1)}=f_1^{(1)}=k$, de modo que **$W_1=0$** y **$R_1=\emptyset$**. El nivel $q-2$ queda en $0$ y se recorta, dejando $q'_1=q-3\ge1$ niveles activos con
   $$\nu_i^{(1)}=(q^2-q-1)(q-2-i)-1\qquad(1\le i\le q-3).$$
   Las filas remanentes cumplen $\max(F_{\mathrm{rem}})=k-2$, $Z_2=Z^*$, $h_2=2(q-2)$.
3. *(Umbral y espaciado.)* Como $\min Z_2=q>q-3=q'_1$, vale $L_{\max}(Z_2,q'_1)=q-3<q$ y **$h_2^{\mathrm{low}}=0$**. Entre bloques consecutivos $\{cq,cq+1\}$ y $\{(c+1)q,(c+1)q+1\}$ hay $q-2$ no-agujeros; para todo $1\le s\le q'_1-1=q-4$ vale $s-1\le q-5<q-2$, luego **$c_2(s)=2$**.
4. *(Cota `(OD-1)`.)* Para $1\le p\le q-3$, el segundo miembro de `(OD-1)` es
   $$\kappa_2+\binom{q-3}2-\binom p2-p+2(q-2)+2(q-3-p),$$
   estrictamente decreciente en $p$, maximizado en $p=1$ donde vale $\kappa_2+\frac{q^2+q-14}2$. Como $e^{**}-\frac{q^2+q-14}2=\frac{q^2-5q+16}2>0$ y $\kappa_2\le\sqrt{\nu_1^{(1)}-1}=\sqrt{(q^2-q-1)(q-3)-2}<\sqrt{q^3-4q^2+2q+1}$, basta comprobar
   $$4(q^3-4q^2+2q+1)<(q^2-5q+16)^2.$$
   La diferencia es idénticamente
   $$(q^2-5q+16)^2-4(q^3-4q^2+2q+1)=q^4-14q^3+73q^2-168q+252=(q^2-7q+12)^2+108>0$$
   para todo $q\in\mathbb R$. Vale `(OD-1)` para todo $q\ge4$.
5. *(Lema OD-2.)* Si $q=4$, $q'_1=1$ y el lema es vacío. Sea $q\ge5$ y $2\le i\le q-3$. Vale $d_i^{(1)}=q^2-q-1$ y $1+h_2+(q'_1-i)\le 1+2(q-2)+(q-5)=3q-8$, luego `(D-gen)` pide $c_2(i)\le q^2-4q+7$. Poniendo $c^*:=q^2-4q+8$, para todo $q\ge5$ valen $c^*-\frac12 q^2=\frac12(q-4)^2>0$ y $25(c^*-1)-12q^2=(q-5)(13q-35)\ge0$, luego
   $$c^*+3\binom{c^*}2>\frac32 c^*(c^*-1)>\frac32\cdot\frac12 q^2\cdot\frac{12}{25}q^2=\frac9{25}q^4\ge\frac95 q^3>q^3>\nu_i^{(1)}-1.$$
   Así $c_2(i)<c^*$ y vale `(D-gen)`. El `Teorema OD` y el Lema MT-Tablero concluyen la prueba. $\square$

---

### 3.2. Corolarios MT-PG-$r$ y MT-AG-$r$ ($r\ge2$ puntos pesados colineales, sin computadora)

**Corolario MT-PG-$r$.** Sea $\Pi_q$ un plano proyectivo cualquiera de orden $q$ (desarguesiano o no) y sea $H_0=\{v_1,\dots,v_r\}\subseteq L_0$ ($r\ge2$) un conjunto de $r$ puntos colineales con pesos arbitrarios $(a_1,\dots,a_r)\in\mathbb Z_{\ge1}^r$ (peso $1$ fuera de $H_0$). Si
$$q\ge(r+4)^2,\qquad\text{o bien }r=2\text{ y }q\ge16,$$
entonces el tablero $\mathfrak B^{**}$ cumple el `Teorema OD`, y $h(\Pi_q(\mathbf a)^*)$ es una O-sucesión pura para todo $\mathbf a\in\mathbb Z_{\ge1}^r$. **Probado sin computadora.**

*Prueba.* En $\Pi_q$ tenemos $u_0=q+1-r$, $k=q^2$, $e_{\mathrm{rem}}=u_0q=(q+1-r)q$, $J=q-1$, $\nu_i=(q+1-r)q(q-i)$ ($1\le i\le q-1$), y $z_c(v)=q(q-c)$ ($1\le c\le q-1$) para cada $v\in H_0$. Las hipótesis implican $q\ge 2r-1$ y $r\le q-1$. Con la inyección $\phi$ que envía las $r$ copias de $cq$ a $cq,cq+1,\dots,cq+r-1$ ($1\le c\le q-1$), tenemos $Z^*=\{cq+j:1\le c\le q-1,\ 0\le j\le r-1\}\subset[1,k-2]$, $h=r(q-1)$, y por el Lema MT-Tablero
$$e^{**}=(q+1-r)q-(q-1)\binom r2=q^2-\frac{r^2+r-2}2\,q+\binom r2.$$
- `(N1)`: $k=q^2\ge (r+1)(q-1)+1=h+J+1$, pues $r\le q-1$.
- *Ronda 1 exacta:* como $q\ge2r-1$, el mayor agujero de $Z^*$ es $q^2-q+r-1<q^2-(r-1)$, luego las $J+1=q$ filas mayores de $\mathfrak B^{**}$ son las $q+1-r$ filas de longitud $q^2$ seguidas de $q^2-1,\dots,q^2-(r-1)$. Como $q-r\ge1$, $f_0^{(1)}=f_1^{(1)}=q^2$ (desperdicio regular $0$). Para $i=q-1$: $\nu_{q-1}=(q+1-r)q=q^2-(r-1)q<q^2-(r-1)=f_{q-1}^{(1)}$, luego el nivel $q-1$ sale. Para $1\le i\le q-2$: $\nu_i\ge 2(q+1-r)q\ge q^2\ge f_i^{(1)}$ (pues $q\ge2r-2$). Así $q_1=q-2$.
  El resto de salida es $\nu_{q-1}=(q-r+1)q$, que es el inicio del bloque de $r$ agujeros $\{(q-r+1)q,\dots,(q-r+1)q+r-1\}\subset Z^*$. El entero siguiente $(q-r+1)q+r$ no es agujero y cumple $(q-r+1)q+r\le q^2-q+r<q^2-(r-2)=f_{q-2}^{(1)}$ (pues $q\ge2r-1$). Luego la única reserva es $R_1=\{(q-r+1)q+r\}$ y **$W_1=r$**.
- *Estructura de $Z_2$:* $Z_2=Z^*\cup R_1$ tiene $h_2=r(q-1)+1$ elementos, organizados en $q-2$ bloques de longitud $r$ y $1$ bloque de longitud $r+1$, separados por brechas de $q-r$ no-agujeros (excepto una brecha de $q-r-1$ tras el bloque ampliado). Como $\min Z_2=q>q-2=q_1$, vale **$h_2^{\mathrm{low}}=0$**.
  Para $1\le s\le q_1-1=q-3$: si $s\le q-r-1$, entonces $s-1<q-r-1$ y toda ventana con $\le s-1$ no-agujeros toca a lo sumo un bloque, dando $c_2(s)=r+1$. Si $q-r\le s\le q-3$ (rango vacío si $r=2$), como dos brechas consecutivas tienen al menos $(q-r-1)+(q-r)=2q-2r-1>q-4\ge s-1$ no-agujeros (pues $q\ge2r-1$), la ventana toca a lo sumo dos bloques adyacentes, dando $c_2(s)\le 2r+1$. Por tanto
  $$\sum_{s=1}^{q-3}c_2(s)\le(q-r-1)(r+1)+(r-2)(2r+1)=(r+1)q+r^2-5r-3$$
  (con igualdad $=3q-9$ para $r=2$).
- *Cota `(OD-1)`:* el segundo miembro de `(OD-1)` se maximiza en $p=1$, donde vale a lo sumo
  $$r+\kappa_2+\binom{q-2}2-1+\big(r(q-1)+1\big)+\big((r+1)q+r^2-5r-3\big)=\kappa_2+\frac{q^2}2+\Big(2r-\frac32\Big)q+r^2-5r.$$
  Restando de $e^{**}$, basta probar
  $$\kappa_2<\frac{q^2-(r^2+5r-5)q-(r^2-9r)}2.$$
  Además $\nu_1^{(1)}=q\big((q+1-r)(q-1)-q\big)=q\big(q^2-(r+1)q+r-1\big)<q^3$.
  - *Caso $r=2$, $q\ge16$:* la desigualdad requerida es $\kappa_2<\frac{q^2-9q+14}2$, con $\kappa_2<\sqrt{q(q^2-3q+1)}$. Con $t:=q-16\ge0$:
    $$(q^2-9q+14)^2-4q(q^2-3q+1)=q^4-22q^3+121q^2-256q+196=t^4+42t^3+601t^2+3104t+2500>0.$$
  - *Caso general $r\ge2$, $q\ge(r+4)^2$:* vale $r^2-9r<r^2<q$, luego el numerador cumple $q^2-(r^2+5r-5)q-(r^2-9r)>q\big(q-(r^2+5r-4)\big)$. Como $q\ge(r+4)^2\ge36$, la función creciente $q-2\sqrt q=(\sqrt q-1)^2-1$ cumple
    $$q-2\sqrt q\ge(r+3)^2-1=r^2+6r+8>r^2+5r-4,$$
    de donde $\frac12 q(q-(r^2+5r-4))>q\sqrt q=\sqrt{q^3}>\sqrt{\nu_1^{(1)}-1}\ge\kappa_2$.
- *Lema OD-2:* para $2\le i\le q-2$, como $f_{i-1}^{(1)}-f_i^{(1)}\in\{0,1\}$, vale $d_i^{(1)}\ge(q+1-r)q-1$. Como $1+h_2+(q_1-i)\le(r+1)q-r-2$, `(D-gen)` pide $c_2(i)\le q^2-2rq+r+1$. Sea $c^*:=q^2-2rq+r+2$. Tanto si $r=2,q\ge16$ (pues $q^2-4q+3>\frac12 q^2$) como si $r\ge2,q\ge(r+4)^2$ (pues $q>4r\implies q(q-2r)>\frac12 q^2$), resulta $c^*>c^*-1>\frac12 q^2$, y por tanto
  $$c^*+3\binom{c^*}2>\frac32 c^*(c^*-1)>\frac38 q^4\ge 6q^3>q^3>\nu_i^{(1)}-1,$$
  luego $c_2(i)<c^*$ y vale `(D-gen)`. El `Teorema OD` termina la prueba. $\square$

**Corolario MT-AG-$r$.** Análogamente, todo plano afín $\mathcal A_q$ (desarguesiano o no) con $r\ge3$ puntos pesados colineales y $q\ge(r+4)^2$ cumple el `Teorema OD` en $\mathfrak B^{**}$ y la Conjetura de Stanley para todo $\mathbf a\in\mathbb Z_{\ge1}^r$. **Probado sin computadora.**

*Prueba.* Aquí $k=q(q-1)$, $u_0=q-r$, $J=q-2$, $b_{\mathrm{rem}}=(q-r+1)q-1$, $h=r(q-2)$ y $e^{**}=q^2-\frac{r^2+r-2}2 q+r^2-r-1$. Para $q\ge(r+4)^2$, las filas mayores de $\mathfrak B^{**}$ son $q-r$ filas de longitud $k$ seguidas de $k-1,\dots,k-(r-1)$; en la ronda 1 sólo sale el nivel $q-2$ con resto $\nu_{q-2}=(q-r)q+(q-1)$, que **no es agujero** (pues $r-1<q-1$), dando **$W_1=0$** y $R_1=\{(q-r)q+(q-1)\}$. Luego $q_1=q-3$, $h_2=r(q-2)+1$, $h_2^{\mathrm{low}}=0$ y $\sum_{s=1}^{q-4}c_2(s)\le(q-r-1)(r+1)+(r-3)(2r+1)=(r+1)q+r^2-7r-4$. En $p=1$, el margen de `(OD-1)` es al menos
$$\frac{q^2-(r^2+5r-7)q+16r-6}2>\frac{q\big(q-(r^2+5r-7)\big)}2>q\sqrt q>\kappa_2$$
(pues $q-2\sqrt q\ge r^2+6r+8>r^2+5r-7$). En el Lema OD-2, $d_i^{(1)}\ge b_{\mathrm{rem}}-1$ y $1+h_2+(q_1-i)\le(r+1)q-2r-3$, dando $c^*:=q^2-2rq+2r+2>\frac12 q^2$ y $\frac32 c^*(c^*-1)>\frac38 q^4>q^3>\nu_i^{(1)}-1$. $\square$

---

### 3.3. Corolario MT-PG-2 (cierre completo de TODOS los planos proyectivos $\Pi_q$ con dos puntos pesados)

**Corolario MT-PG-2.** Sea $\Pi_q$ un plano proyectivo **cualquiera** de orden $q\ge2$ (desarguesiano o no) y sean $v_1,v_2$ dos puntos distintos cualesquiera de $\Pi_q$ con pesos arbitrarios $(a_1,a_2)\in\mathbb Z_{\ge1}^2$ (peso $1$ en el resto). Entonces el vector $h$ de $\Pi_q(a_1,a_2)^*$ es una O-sucesión pura. **Probado.**

*Prueba.* Dos puntos distintos en $\Pi_q$ determinan siempre una única recta $L_0=\overline{v_1v_2}$. Distinguimos cuatro rangos de $q$:
1. **$q=2$ ($\Pi_2\cong F_7$, plano de Fano único):** probado sin computadora para todo vector de pesos en $\mathbb Z_{\ge1}^7$ por el `Teorema Fano-Relax` (`CON` §2).
2. **$q\in\{3,4\}$ ($\Pi_3\cong\mathrm{PG}(2,3)$ y $\Pi_4\cong\mathrm{PG}(2,4)$, planos únicos de órdenes 3 y 4, con grupo $\mathrm{PGL}_3(\mathbb F_q)$ 2-transitivo sobre puntos):** por el `Teorema 2H-A` (§2) basta exhibir una pila real anidada en 1 eje para el espacio simple con últimos dos puntos $(h_1,h_2)$ y clase $B_j=L_0\cap S_{j-1}$ primera en los últimos dos pisos.
   - En $\mathrm{PG}(2,3)$ (13 puntos `0..12`, base colineal `[10,11,12]`, últimos dos puntos `h_1=1, h_2=4` en la recta `L_0={1,4,7,10}`), los 10 pisos verificables a mano son:
     1. `(+9)`: `(12),(11),(10)` [cortes `1,2`]
     2. `(+8)`: `(12),(11),(10),(9)` [cortes `1,2,3`]
     3. `(+7)`: `(8,9),(12),(11),(10)` [cortes `2,3,4`]
     4. `(+6)`: `(9,12),(8,10),(7,11)` [cortes `2,4`]
     5. `(+5)`: `(9,10),(8,11),(6),(7,12)` [cortes `2,4,5`]
     6. `(+3)`: `(9,11),(6,8,10),(5,7,12)` [cortes `2,5`]
     7. `(+2)`: `(8,12),(6,7,11),(5,9,10),(3)` [cortes `2,5,8`]
     8. `(+0)`: `(5,6),(10,11,12),(7,8,9),(2,3)` [cortes `2,5,8`]
     9. `(+1)`: **`(7,10)`**,`(0,2,3),(5,8,11),(6,9,12)` [cortes `2,5,8`]
     10. `(+4)`: **`(1,7,10)`**,`(0,5,6),(2,8,12),(3,9,11)` [cortes `3,6,9`].
   - En $\mathrm{PG}(2,4)$ (21 puntos `0..20`, base colineal `[17,18,19,20]`, últimos puntos `h_1=1, h_2=5`), la pila real de 17 pisos construida y verificada simbólicamente en `control_teorema_mt.py` (sección `[2]`) cumple las hipótesis del `Teorema 2H-A`.
3. **$5\le q\le15$ (todo plano proyectivo $\Pi_q$ de orden $q$, desarguesiano o no, incluidos los 4 planos de orden 9):** el tablero $\mathfrak B^{**}$ del Lema MT-Tablero ($k=q^2$, $u_0=q-1$, $Z^*=\{cq,cq+1:1\le c\le q-1\}$, $\nu_i=(q-1)q(q-i)$) sólo depende del entero $q$ (no de la estructura de incidencia fina de $\Pi_q$). En `control_teorema_mt.py` (sección `[3]`, `registros/control_teorema_mt.log`), el Algoritmo D original produce cadenas explícitas y verificadas independientemente contra `(C1)+(C2)` para **todo entero** $q\in\{5,6,7,8,9,10,11,12,13,14,15\}$ (sin siquiera invocar teoremas de no existencia para $q=6,10,12,14,15$). El Lema MT-Tablero y el Teorema MT concluyen el caso para todo $(a_1,a_2)\in\mathbb Z_{\ge1}^2$.
4. **$q\ge16$:** probado sin computadora por el `Corolario MT-PG-r` (§3.2). $\square$

---

## 4. Control reproducible (`control_teorema_mt.py`)

El script independiente `control_teorema_mt.py` (salida guardada en `registros/control_teorema_mt.log`) verifica:
1. **PVE multi-torre $\tau=1$ y serie de Hilbert grado a grado ($H_\Gamma=H_N$):** 8 instancias concretas de $\mathrm{PG}(2,q)$ ($q=5,7,8,9$; $r=2,3$) y $\mathrm{AG}(2,q)$ ($q=4,5,7,8$; $r=2,3$) con pesos asimétricos y grandes (hasta $n=100, d=97$), comprobando ventanas $\tau=1$, $|\pi_s|\ge2$ y $H_\Gamma=H_N$ grado a grado.
2. **Teorema 2H-A en $\mathrm{PG}(2,3)$ y $\mathrm{PG}(2,4)$:** verificación simbólica de ventanas en pesos unitarios + condición de primera clase + control exacto de $H_{\langle T\rangle}=H_N$ en 6 pares concretos $(a_1,a_2)\in\{(1,1),(1,17),(17,1),(7,19),(19,7),(11,25)\}$ para cada plano.
3. **Cierre de $5\le q\le15$ en $\Pi_q$ ($r=2$):** ejecución de D original y verificación independiente de `(C1)+(C2)` en $\mathfrak B^{**}$ para los 11 enteros $q=5,\dots,15$.
4. **Criterio cerrado `Teorema OD`:** 45/45 en $\Pi_q$ ($r=2, 16\le q\le60$), 36/36 en $\Pi_q$ ($r=3, 29\le q\le64$), 39/39 en $\Pi_q$ ($r=4, 43\le q\le81$), 57/57 en $\mathcal A_q$ ($r=2, 4\le q\le60$), 36/36 en $\mathcal A_q$ ($r=3, 29\le q\le64$), y el umbral exacto $q=(r+4)^2$ para $2\le r\le10$ tanto en $\Pi_q$ como en $\mathcal A_q$.
