# Proceso impar en filas finas (Teorema OF), prueba completa del Teorema P‴ y cierre de los arcos de Denniston ($J_E=0$)

Fecha: 30 de noviembre de 2026. Revisión: sólo IA y cómputo. Falta revisión humana.
Carpeta: `avances-2026-11-29/bicolor/`.
`BIC` abrevia `avances-2026-11-29/bicolor/RESULTADO.md`. `DC` abrevia `avances-2026-11-29/dos-capas/RESULTADO.md`.
`MA` abrevia `avances-2026-11-28/m-arriba/RESULTADO.md`. `OD` abrevia `avances-2026-11-29/algoritmo-t/TEOREMA_OD.md`.

---

## 0. Estados

| Enunciado | Estado |
|---|---|
| **Teorema OF** (terminación incondicional del proceso impar en filas finas para **todo** $u_0\ge1$ y $a_0\ge0$, sin corrimientos de filas unitarias) | **Probado sin computadora.** Cierra completamente el problema abierto #2 de `BIC` §8. Control: 7.227/7.227 instancias de `bicolor/corridas_*.pkl`. |
| **Teorema P‴** (arena corregida con condición `(B3*)` $\Pi\le b_O$ y $n_E\le b_E$: prueba completa de ventanas línea por línea) | **Probado sin computadora.** Elimina el estado "probado salvo detalles" de `BIC` §3.2. |
| **Corolario OF-JE0**: Conjetura de Stanley con pesos $\{1,2\}$ cuando todas las unidades están en $L_0$ de masa máxima, $J_E=0$ y $2u_0\ge K-1$ (incluye **todo** $a_0=0$, y en particular **todos los arcos maximales de Denniston** de grado $n'\mid q$ en $\mathrm{PG}(2,2^h)$ con $L_0$ recta exterior de unidades) | **Probado sin computadora.** Control: PVE verificadas (ventanas + `(7.1)`) en todos los arcos de Denniston con $q\le32$ y función de Hilbert del ideal verificada grado a grado en el hiperóvalo dual de $\mathrm{PG}(2,8)$ ($n=65$, $d=62$). |
| **Corolario OF-OD**: combinación de `OF` (sin corrimientos) con el Teorema OD de `OD` para el proceso par con $u_0\ge2$ | **Probado sin computadora** (bajo hipótesis cerradas de OD y `(B3*)`). Control: `OF + Ev_OrigD + P'''` construye PVE verificadas en **7.227/7.227** instancias de `bicolor`; el criterio cerrado `OD` (o $J_E\le1$) certifica **7.211/7.227** (99,78 %; las 16 no cubiertas por `OD` son 15 casos chicos $k=4,J_E=2$ que terminan en ronda 1 y 1 arco de $q=16$ con margen de descenso `0`). |
| Conjetura B* completa para $u_0\ge2$, $J_E\ge1$ (sin hipótesis cerrada en el proceso par ni en `(B3*)` cuando $b_O<x$) | **Abierto.** |

---

## 1. Marco y motivación

Sea $N$ una matroide de rango 3 con pesos en $\{1,2\}$, todas sus $u_0\ge1$ unidades sobre una recta $L_0$ de masa máxima $K=2a_0+u_0$ ($a_0\ge0$), y $x\ge1$ dobles exteriores $X$.
Usamos la notación de `BIC` §1 y `DC` §14:
- Una recta secundaria $L\ne L_0$ es *impar* si pasa por una unidad de $L_0$ ($b_O$ rectas, con $d_L$ dobles en $X$, $J_O=\max d_L-1$, $R^O_c=\sum_{L\text{ impar}}(d_L-c)^+$) y *par* si no ($b_E$ rectas, con $d_L$ dobles totales, $J_E=\max d_L-2$, $R^E_c=\sum_{L\text{ par}}(d_L-1-c)^+$).
- El tablero de *filas unitarias* tiene $K$ filas de longitud $x$ y dos filas de cada longitud $1,\dots,x-1$. Su área es $Kx+x(x-1)$.
- Por la identidad de área de `BIC` §1:
  $$3R^O_1+2\sum_{c\ge2}R^O_c+4R^E_1+2\sum_{c\ge2}R^E_c+(b_O+2b_E)=Kx+x(x-1).\tag{A}$$

En el algoritmo `OE` de `MA`/`BIC`, cada cadena impar retira un número **impar** ($2q+1$) de filas unitarias; esto desalinea los pares de filas unitarias y produce un desperdicio de $1$ unidad por nivel en cada ronda corrida que no puede cargarse a ninguna reserva (`BIC` §8, problema 2).

**Idea del Algoritmo OF (emparejamiento de bases en filas finas).** Agrupamos el tablero en:
- $K_f:=a_0+\lfloor u_0/2\rfloor$ **filas finas** de longitud $x$ y una fila fina de cada longitud $1,\dots,x-1$ (cada fila fina equivale a dos filas unitarias iguales);
- más $\varepsilon:=u_0\bmod 2\in\{0,1\}$ fila unitaria suelta (*reserva de base* `spare`) de longitud $x$.

En lugar de desalinear el tablero, el proceso impar **empareja las bases de dos rondas consecutivas dentro de una sola fila fina**:
- **Caso A (hay `spare` disponible, de longitud $L_{\mathrm{sav}}$):** la ronda usa `spare` como base y retira $q$ filas finas $f_0,\dots,f_{q-1}$ para los niveles $1,\dots,q$ (dejando `spare = vacío`). Las ofertas son $u_i=\min(x,\,f_{p-1}+p-i)$ para $1\le i\le p$.
- **Caso B (no hay `spare`):** la ronda retira $q+1$ filas finas $f_0,\dots,f_q$; usa la mitad de $f_0$ como base, guarda la otra mitad como `spare` de longitud $f_0$ para la ronda siguiente, y usa $f_1,\dots,f_q$ para los niveles $1,\dots,q$. Las ofertas son $u_i=\min(x,\,f_p+p-i)$ para $0\le i\le p$.
- **Recorte y salidas:** al inicio de cada ronda se recortan ceros finales ($\nu_p=0$). Si $q<p$, cada nivel saliente $i=q+1,\dots,p$ (con $\nu_i>0$) recibe su resto $\nu_i$: para $i\ge2$ retira la menor fila fina libre $w\ge\nu_i$; para $i=1$ (última ronda), en Caso A usa `spare` como base y retira una fila fina $w\ge\nu_1$, y en Caso B retira las dos menores filas finas $w_1,w_2\ge\nu_1$ (usando $w_1$ para el nivel 1, la mitad de $w_2$ como base y dejando la otra mitad como `spare` final).

El tablero restante tras `OF` consiste **exclusivamente en filas finas completas sin ningún corrimiento** (más a lo sumo una fila unitaria sobrante `spare` si $u_0-n_O$ es impar).

---

## 2. Teorema OF: terminación incondicional del proceso impar

**Lema OF-1 (dos cotas universales de holgura).** Supongamos $J_O\ge1$. Entonces valen sin hipótesis adicionales:
$$b_O+2b_E\ge 2x+1\qquad\text{y}\qquad b_O+2b_E\ge 2(J_O+1)^2+1.\tag{H-OF}$$
En particular, promediando ambas cotas,
$$b_O+2b_E\ge x+(J_O+1)^2+1=x+J_O^2+2J_O+2.\tag{H-OF′}$$
**Probado sin computadora.**

*Prueba.* Como $J_O\ge1$, existe una recta impar $L_1$ con $d_1=J_O+1\ge2$ dobles en $X$ y una unidad $u_1\in L_0$. Por maximalidad de $L_0$, $K\ge 2d_1+1=2J_O+3\ge5$.

*Primera cota.* Por cada unidad $u\in L_0$, las rectas impares por $u$ parten $X$, y cada una contiene a lo sumo $(K-1)/2$ dobles de $X$; luego pasan al menos $2x/(K-1)$ rectas impares por $u$. Dos unidades de $L_0$ no comparten recta secundaria, así $b_O\ge u_0\cdot\frac{2x}{K-1}$.
Por cada doble $v\in L_0$, las rectas pares por $v$ parten $X$, y cada una contiene a lo sumo $(K-2)/2$ dobles en $X$; luego pasan al menos $2x/(K-2)>2x/(K-1)$ rectas pares por $v$. Dos dobles de $L_0$ no comparten recta secundaria, así $b_E\ge a_0\cdot\frac{2x}{K-1}$.
Sumando con pesos $1$ y $2$:
$$b_O+2b_E\ge\frac{2(u_0+2a_0)}{K-1}\,x=\frac{2K}{K-1}\,x>2x.$$
Como ambos miembros son enteros, $b_O+2b_E\ge 2x+1$.

*Segunda cota.* Todo par $(u',y)$ con $u'\in L_0\setminus\{u_1\}$ unidad y $y\in L_1\cap X$ determina una recta impar distinta de $L_1$, todas distintas entre sí (dos pares en una misma recta compartirían dos puntos de $L_0$ o dos de $L_1$). Sumando $L_1$: $b_O\ge (u_0-1)(J_O+1)+1$.
Todo par $(v,y)$ con $v\in L_0$ doble y $y\in L_1\cap X$ determina una recta par, todas distintas: $b_E\ge a_0(J_O+1)$.
Sumando:
$$b_O+2b_E\ge (u_0-1+2a_0)(J_O+1)+1=(K-1)(J_O+1)+1\ge (2J_O+2)(J_O+1)+1=2(J_O+1)^2+1.\quad\square$$

**Teorema OF.** Para toda matroide $N$ de rango 3 con pesos en $\{1,2\}$ cuyas $u_0\ge1$ unidades estén en una recta $L_0$ de masa máxima, el Algoritmo OF termina con cadenas impares válidas (estrictamente decrecientes salvo empates en $x$) que pagan exactamente $R^O_1,\dots,R^O_{J_O}$, ocupando filas unitarias distintas y suficientes (base + dos filas por nivel), y deja un tablero de filas finas puras sin corrimientos (más a lo sumo una fila unitaria sobrante). **Probado sin computadora.**

*Prueba.* Si $J_O=0$, no hay rondas y el enunciado es trivial. Supongamos $J_O\ge1$. Notemos $x\ge d_1=J_O+1$.

**Paso 1 (ronda 1).** De $2J_O+3\le K=2K_f+\varepsilon$ sigue: si $\varepsilon=1$ (Caso A), $K_f\ge J_O+1>J_O$; si $\varepsilon=0$ (Caso B), $2J_O+4\le 2K_f$, o sea $K_f\ge J_O+2>J_O+1$. En ambos casos la ronda 1 tiene todas sus filas de longitud $x$ y ofrece $u_i=x$ en todos los niveles $1\le i\le J_O$.

**Paso 2 (descenso estricto).** Supongamos que las rondas $1,\dots,t-1$ terminaron válidamente y el nivel $i\ge2$ sigue activo en $t$ con $\nu_i>0$. En cada ronda anterior, los niveles $i-1$ e $i$ fueron regulares; su diferencia inicial $\beta^O_{i-1}$ bajó en $1$ exactamente en las $c$ rondas con $u_i<x$ (la ronda 1 ofreció $x$ y el nivel $i$ ya pagó $x$).
Sean $s_1<\dots<s_c$ las rondas anteriores con $u_i<x$. En la ronda $s_j$, quedan $d=c-j+1$ rondas contadas (incluida $s_j$), que alternan estrictamente entre Caso A (retira $\ge i$ filas finas) y Caso B (retira $\ge i+1$ filas finas).
- Si $s_j$ es Caso B: quedan a lo sumo $p+f_p=i+u_i$ filas finas, y las $d$ rondas retiran al menos $\lceil d/2\rceil(i+1)+\lfloor d/2\rfloor i=di+\lceil d/2\rceil$ filas finas. Luego $u_i\ge i(d-1)+\lceil d/2\rceil\ge i(d-1)+1$.
- Si $s_j$ es Caso A: quedan a lo sumo $(p-1)+f_{p-1}=i-1+u_i$ filas finas, y las $d$ rondas retiran al menos $\lceil d/2\rceil i+\lfloor d/2\rfloor(i+1)=di+\lfloor d/2\rfloor$ filas finas. Luego $u_i\ge i(d-1)+1+\lfloor d/2\rfloor\ge i(d-1)+1$.
Sumando sobre $d=1,\dots,c$ y usando el Lema S2 de `MA` ($R^O_i-x\le\binom{B}{2}-iB$ con $B=\beta^O_i$):
$$c+i\binom{c}{2}\le R^O_i-x-1<\binom{B}{2}-iB.$$
Si $c\ge B$, resultaría $(i+1)B+(i-1)\binom{B}{2}<0$, absurdo. Luego $c<B\le\beta^O_{i-1}$, y $\nu_{i-1}-\nu_i=\beta^O_{i-1}-c\ge1$.

**Paso 3 (siempre quedan suficientes filas finas).** Supongamos por absurdo una primera ronda $t\ge2$ con $p\ge1$ niveles activos ($\nu_1>\dots>\nu_p\ge1$) que falla por filas: quedan $m\le p$ filas finas si $t$ es Caso B, o $m\le p-1$ si $t$ es Caso A.
En ambos casos, el nivel 1 sigue activo, luego hubo $z\le J_O-p$ reservas (salidas de niveles $\ge2$). Si sobreviviera una fila fina de longitud $x$ en $t$, entonces $m\ge x-z\ge (J_O+1)-(J_O-p)=p+1$, absurdo. Luego ninguna fila fina libre mide $x$, y el área libre en filas finas es $F_f=\binom{m+1}{2}+X_f\le\binom{p+1}{2}+X_f$, donde $X_f$ cuenta pares `(reserva, fila fina libre mayor)`.

Por (A), la identidad de área en filas unitarias en la ronda $t$ da
$$D_O+D_E^{\mathrm{init}}+(b_O+2b_E)=2F_f+\mathrm{spare}_t+W_u,\tag{1}$$
donde $D_O=3\nu_1+2\sum_{c=2}^p\nu_c\ge 3p+2\binom{p}{2}=2\binom{p+1}{2}+p$, $D_E^{\mathrm{init}}\ge0$, y $W_u$ es el desperdicio acumulado en filas unitarias.
Separamos $W_u+\mathrm{spare}_t$ en dos partes:

1. *Base, incrementos y `spare` final.* Escribamos $f_0^{(s)}$ para la mayor fila fina libre al comenzar la ronda $s$ ($1\le s\le t-1$) y $f_0^{(0)}:=x$. En una ronda regular $s<t$:
   - En Caso A: el desperdicio de base es $f_0^{(s-1)}-u_1^{(s)}=(f_0^{(s-1)}-f_0^{(s)})+(f_0^{(s)}-u_1^{(s)})$; el primer sumando va a la suma telescópica y el segundo se carga a reservas.
   - En Caso B: el desperdicio de base es $f_0^{(s)}-u_1^{(s)}=(f_0^{(s)}-u_0^{(s)})+\delta_s$ con $\delta_s:=u_0^{(s)}-u_1^{(s)}\in\{0,1\}$; el primer sumando se carga a reservas.
   Para cada ronda Caso B con $\delta_s=1$ (necesariamente $s\ge2$, pues $u_1^{(1)}=x$):
   - *Tipo 1 ($f_0^{(s)}<x$):* la ronda anterior $s-1$ (Caso A) retiró $f_0^{(s-1)}$; si $f_0^{(s-1)}<x$, toda fila posterior es estrictamente menor que $f_0^{(s-1)}$, y si $f_0^{(s-1)}=x$, también vale $f_0^{(s-1)}-f_0^{(s)}\ge 1=\delta_s$.
   - *Tipo 2 ($f_0^{(s)}=x$ y $u_1^{(s)}<x$):* en la primera ronda Tipo 2 vale $f_p<x$, luego quedan a lo sumo $p\le J_O$ filas finas de longitud $x$. Cada ronda Tipo 2 anterior a la última tiene $f_1=x$, retira al menos $2$ filas de longitud $x$ y la ronda Caso A siguiente retira al menos $1$ más; la última retira al menos $1$. Si hay $k_2$ rondas Tipo 2, entonces $3(k_2-1)+1\le J_O$, es decir $k_2\le\lfloor(J_O+2)/3\rfloor$.
   Además, $\mathrm{spare}_t=f_0^{(t-1)}$ si $t$ es Caso A y $0$ si $t$ es Caso B. Sumando todas las contribuciones telescópicas y de Tipo 1 más $\mathrm{spare}_t$:
   $$\sum_{\text{Caso A }s<t}(f_0^{(s-1)}-f_0^{(s)})+\sum_{\text{Tipo 1 }s<t}\delta_s+\mathrm{spare}_t\le\sum_{s=1}^{t-1}(f_0^{(s-1)}-f_0^{(s)})+f_0^{(t-1)}=f_0^{(0)}=x.$$
   Agregando las rondas Tipo 2, esta parte suma a lo sumo $x+\lfloor(J_O+2)/3\rfloor$.

2. *Cargos a reservas y pares pendientes $2X_f$.* Numeramos las $z\le J_O-p$ reservas por orden de creación $\ell=1,\dots,z$, y fijamos la reserva $\ell$ (longitud $r_\ell$). Sea $T_\ell\le t$ la primera ronda posterior a su creación con a lo sumo $p'$ filas finas libres mayores que $r_\ell$ ($p'$ niveles activos en $T_\ell$).
   - Antes de $T_\ell$, ninguna ronda regular carga $r_\ell$ (en Caso B hay $>p_s$ filas $>r_\ell$, luego $f_{p_s}>r_\ell$; en Caso A hay $>p_s>p_s-1$, luego $f_{p_s-1}>r_\ell$). Sólo cargan salidas posteriores hasta $T_\ell$: a lo sumo $z'-\ell$ salidas, cada una a razón de $2$ unidades.
   - Desde $T_\ell$, quedan $a\le p'$ filas finas libres $>r_\ell$. Cada cargo posterior o par de $2X_f$ usa una fila fina distinta entre esas $a$ filas, con peso $2$ unidades — salvo la fila tope $f_0$ de una ronda Caso A (que contribuye $1$ unidad por base más $2$ por nivel 1: peso $3$) y la fila tope $f_0$ de una ronda Caso B (que contribuye $1$ unidad por base si carga, o $0$ si $f_{p_s}>r_\ell$: peso $\le 1$). Como las rondas regulares alternan estrictamente entre Caso A y Caso B, toda ronda Caso A con $f_0>r_\ell$ que no sea la última ronda con $f_0>r_\ell$ va seguida de una ronda Caso B cuya $f_0>r_\ell$ pesa $\le 1$, compensando el exceso ($3+1=4=2+2$). Por tanto el exceso total sobre $2$ por fila fina para la reserva $\ell$ es a lo sumo $+1$ unidad.
   En total, la reserva $\ell$ recibe a lo sumo $2(z'-\ell)+2p'+1\le 2(J_O-\ell)+1$ unidades. Sumando sobre $\ell=1,\dots,z\le J_O-p$:
   $$\sum_{\ell=1}^z\big(2(J_O-\ell)+1\big)\le 2\binom{J_O}{2}-2\binom{p}{2}+(J_O-p).$$

Sustituyendo ambas partes y $2F_f\le 2\binom{p+1}{2}+2X_f$ en (1), cancelando $2\binom{p+1}{2}$ y aplicando (H-OF′):
$$x+J_O^2+2J_O+2+p\le b_O+2b_E+p\le x+\frac{J_O+2}{3}+2\binom{J_O}{2}+(J_O-p)-2\binom{p}{2}=x+J_O^2+\frac{J_O+2}{3}-p-2\binom{p}{2}.$$
Reordenando queda $\frac53 J_O+\frac43+2p+2\binom{p}{2}\le0$, absurdo para todo $J_O\ge1$ y $p\ge1$.

**Paso 4 (salidas y terminación).** Por descenso estricto (Paso 2) y porque $u_{i-1}-u_i\in\{0,1\}$, en toda ronda con $q<p$ los restos positivos cumplen $\nu_{q+1}<u_{q+1}\le f_{\text{niv }q+1}$ y $\nu_{i}<u_i\le f_{\text{niv }i}$ para todo $q+1\le i\le p$ (y si $i=1$, `spare` $\ge f_0>\nu_1$ en Caso A, o $f_0\ge f_1>\nu_1$ en Caso B). Luego todas las salidas disponen de filas libres suficientes y el intercambio voraz (`C27`, Proposición 4) garantiza que la elección de la menor fila libre suficiente siempre completa. Cada ronda regular retira al menos $1$ fila fina (y cada par de rondas al menos $3$), luego `OF` termina pagando exactamente $R^O_1,\dots,R^O_{J_O}$. $\square$

---

## 3. Prueba completa del Teorema P‴ (ventanas línea por línea)

Reproducimos y completamos la demostración del Teorema P‴ de `BIC` §3.2, incluyendo el control exacto de ventanas en los bolsillos (eliminando el aviso "salvo detalles").

**Teorema P‴.** Sea un sistema de cadenas pares e impares con `(B1)` (sumas por nivel $R^E_c, R^O_c$), `(B2)` (caben en las filas unitarias del tablero), `(B3*)` ($\Pi:=\#\{1\le s\le x: A_s\text{ impar}\}\le b_O$ y $n_E\le b_E$) y `(B4)` (ningún piso consiste en un solo ladrillo). Entonces existe una PVE de $x$ pisos gruesos que realiza $H_N$, y el vector $h$ de $N^*$ es una O-sucesión pura. **Probado sin computadora.**

*Prueba.*
1. *Orden y evolución de bolsillos.* En el piso 1 colocamos primero todas las cadenas pares (en cualquier orden), luego las impares con primera etiqueta $\ell_1$ no creciente de izquierda a derecha, y toda la arena en el último bolsillo (a la derecha del último ítem). Al pasar del piso $s$ al piso $s+1$ ($1\le s<x$):
   - cada ladrillo vivo pierde $\Delta_t\in\{0,2\}$ unidades depositándolas en el bolsillo a su derecha;
   - un ladrillo par que pasa de tamaño 4 a morir deja un *resto* forzado de tamaño 2 (dura un piso) y deposita 2 a su derecha ($\Delta_t=2$); en el paso siguiente ese resto se funde en la arena uniendo sus bolsillos vecinos;
   - un ladrillo impar que muere (tamaño 3) es el ítem vivo más a la derecha (los posteriores tienen $\ell_1$ menor o igual, ya muertos o muriendo simultáneamente) y se funde con el último bolsillo;
   - para bajar la masa total en 2, quitamos 2 unidades del último bolsillo si mide $\ge2$; si no, del bolsillo que sigue al ítem afectado ($\Delta_t=2$) más a la derecha (que acaba de recibir un depósito de 2); si no hay ítems afectados, de algún bolsillo interior de masa $\ge2$ (existe por `(B2)`, ya que la arena total tras los depósitos mide $A_{s+1}+2\ge2$ y el último bolsillo mide $\le1$).

2. *Invariante de paridad.* Todo bolsillo interior tiene masa par en todos los pisos: vale en el piso 1 (masas 0), cada depósito suma 2, quitar 2 conserva la paridad, un resto par que se disuelve suma 2 y une dos bolsillos interiores pares, y todo ladrillo impar que muere se funde con el último bolsillo. Luego el piso $s$ tiene a lo sumo un bolsillo impar (el último), y la cantidad mínima de unos en el piso $s$ es $\pi_s=[A_s\text{ impar}]$.

3. *Reparto de unos y doses.* En cada bolsillo $q$ de masa $\mu_q$ ponemos $u_q$ unos y $(\mu_q-u_q)/2$ doses (con $u_q\equiv\mu_q\pmod 2$). En el piso $s$, el total $o_s$ de unos puede elegirse con $o_s\equiv A_s\pmod 2$ y $\pi_s\le o_s\le A_s-2\rho_s$, donde $\rho_s$ cuenta los restos pares forzados. Como $\sum_s\pi_s=\Pi\le b_O$, $\sum_s(A_s-2\rho_s)=b_O+2(b_E-n_E)\ge b_O$ (por $n_E\le b_E$) y $\sum_s A_s=b_O+2b_E\equiv b_O\pmod 2$, elegimos $(o_s)$ con $\sum_s o_s=b_O$.

4. *Control exacto de ventanas ($\tau=2$).* Fijemos un paso de $s$ a $s+1$. Sea $D_t\in\{0,2\}$ la masa quitada a la izquierda del ítem $t$ (ladrillo o resto). Por la regla de borrado, $D_t=0$ a la izquierda del bolsillo elegido y $D_t=2$ a su derecha; además, todo ítem a la derecha del bolsillo elegido tiene $\Delta_t=0$. Así $0\le D_t\le D_t+\Delta_t\le2$ para todo $t$.
   Sea $l'$ un corte propio del piso $s+1$. Hay que hallar un corte $l$ del piso $s$ con $l'\le l\le l'+2$.
   - *Extremo izquierdo de un ítem $t$ (ladrillo o resto):* su posición en $s$ era $l=l'+D_t\in\{l',l'+2\}\subset[l',l'+2]$.
   - *Extremo derecho de un ítem $t$:* su posición en $s$ era $l=l'+D_t+\Delta_t\in\{l',l'+2\}\subset[l',l'+2]$.
   - *Corte interior a un bolsillo $Q'$ de $s+1$:* sea $Q'$ contenido en el intervalo $[a',b']$ entre dos ítems consecutivos $t$ y $t+1$ (o extremos del piso). En el piso $s$, la región correspondiente entre el extremo derecho $a$ del ítem $t$ y el extremo izquierdo $b$ del ítem $t+1$ (que incluye eventuales restos de tamaño 2 que se disolvieron y ladrillos impares de tamaño 3 al final que murieron) cumple $a'=a-(D_t+\Delta_t)$ y $b'=b-D_{t+1}$ con $D_{t+1}\ge D_t$. Además, en el piso $s$, todo intervalo entre $a$ y $b$ está particionado en partes de tamaño $\le 2$ (salvo eventualmente un ladrillo impar moribundo de tamaño 3 en el extremo derecho del piso, donde $b=W_s$ y el resto de tamaño 3 ocupa $[b-3,b]$).
     - Si $l'+D_t<a$: entonces $D_t=0$, $\Delta_t=2$ y $a'=a-2$, luego $l'=a-1$; sirve $l=a=l'+1$, que es el extremo derecho del ítem $t$ en $s$.
     - Si $a\le l'+D_t<b$ y $l'+D_t$ no cae dentro de un ladrillo impar moribundo de tamaño 3 al final:
       - si $D_t=0$, $l'\in[a,b)$ y las partes de $[a,b]$ miden $\le2$, luego existe un corte $l$ de $s$ en $\{l',l'+1\}\subset[l',l'+2]$;
       - si $D_t=2$, entonces $\Delta_t=0$, luego $a'=a-2$ y $l'>a'\implies l'+1\ge a$; como $l'+2<b$, los dos enteros consecutivos $l'+1,l'+2$ caen en $[a,b]$, y al medir todas las partes de $[a,b]$ a lo sumo $2$, al menos uno de $\{l'+1,l'+2\}\subset[l',l'+2]$ es un corte de $s$.
     - Si $l'+D_t$ cae dentro de un ladrillo impar moribundo de tamaño 3 (al final del piso $s$, ocupando $[c,c+3]$ con $c$ y $c+3$ cortes de $s$, o varios moribundos consecutivos): al morir un ladrillo impar, el último bolsillo recibe al menos $3\ge2$ unidades, luego la regla borra del último bolsillo y $D_t=0$ para todo $t$. Así $l'\in\{c+1,c+2\}$; como $l'$ es un corte propio del piso $s+1$, vale $l'\le W_{s+1}-1=W_s-3$, de modo que $c+3\le l'+2\le W_s-1<W_s$, y $l=c+3\in\{l'+1,l'+2\}\subset[l',l'+2]$ es un corte propio de $s$.

5. *Conteo y cierre.* Por `(B4)`, todo piso tiene $\ge2$ partes. Por `(B1)` y la elección $\sum o_s=b_O$, se cumple `(7.1)` exactamente igual que en el Paso 5 del Teorema P″ (`MA` 10.3). El Lema 1 de `PROPUESTA.md` concluye que $h(N^*)$ es una O-sucesión pura. $\square$

---

## 4. Corolarios: arcos maximales de Denniston ($J_E=0$) y combinación `OF + OD`

**Corolario OF-JE0.** Sea $N$ una matroide de rango 3 con pesos en $\{1,2\}$ tal que:
1. todas sus $u_0\ge1$ unidades están en una recta $L_0$ de masa máxima $K=2a_0+u_0$;
2. toda recta par (sin unidades) contiene a lo sumo dos dobles ($J_E=0$);
3. $2u_0\ge K-1$ (o equivalentemente $2a_0\le u_0+1$; en particular vale siempre si $a_0=0$).

Entonces el vector $h$ de $N^*$ es una O-sucesión pura. **Probado sin computadora.**

*Prueba.* El Teorema OF produce las cadenas impares válidas sin necesidad de proceso par ($J_E=0$, $n_E=0\le b_E$). Como $2u_0\ge K-1$, la Proposición 3.2(a) de `BIC` da $b_O\ge\frac{2u_0 x}{K-1}\ge x\ge\Pi$, luego vale `(B3*)`. Para `(B4)`, toda recta por una unidad de $L_0$ y un doble de $X$ tiene masa $\ge3$, así $W_s=n-2s\ge K\ge3$ en todo piso $1\le s\le x$: si $J_O=0$, toda parte mide $\le2<W_s$; si $J_O\ge1$, todo ladrillo impar mide a lo sumo $2J_O+1\le K-2<K\le W_s$. En ambos casos todo piso tiene al menos $2$ partes. El Teorema P‴ termina. $\square$

**Observación.** El Corolario OF-JE0 cubre en particular **todos los arcos maximales de Denniston** $\mathcal K$ de grado $n'\mid q$ en $\mathrm{PG}(2,q)$ ($q=2^h$) con $L_0$ una recta exterior formada por $q+1$ unidades ($a_0=0$, $u_0=q+1$, $x=q(n'-1)+n'$), que eran precisamente la familia de contraejemplos a la vieja Conjetura B y a `(F4)` en `BIC` §3.1.

**Corolario OF-OD (combinación general para $u_0\ge1$ y $J_E\ge1$).** Para toda $N$ con todas las unidades en $L_0$ de masa máxima, corremos el Algoritmo OF (que siempre termina por el Teorema OF) obteniendo un tablero fino perforado sin corrimientos $\mathfrak B^*_f$ para el proceso par. Si $\mathfrak B^*_f$ con demandas $R^E_i$ cumple el Teorema OD de `OD` (o tiene $J_E\le1$ con filas suficientes), y además valen `(B3*)` (automática si $b_O\ge x$, $u_0=1$ o $n_O\le u_0$) y $n_E\le b_E$, entonces el vector $h$ de $N^*$ es una O-sucesión pura. **Probado sin computadora** (por Teoremas OF, OD y P‴).

---

## 5. Controles (`control_teorema_of.py`, `control_teorema_of.log`)

1. **Todas las 7.227 instancias de `bicolor/corridas_*.pkl` (todo $u_0\ge1$, catálogo + al azar + 464 arcos):**
   - `OF` termina y satisface todas las cotas de la prueba (`(H-OF)`, identidad de área en cada ronda, suma telescópica $\le x$, rondas Tipo 2 $\le\lfloor(J_O+2)/3\rfloor$) en **7.227 / 7.227**.
   - `OF + Ev_OrigD + Teorema P'''` construye PVE verificadas (ventanas gruesas + conteo `(7.1)` + `(B3*)` + $n_E\le b_E$) en **7.227 / 7.227**.
   - El criterio cerrado `OD` (junto con $J_E\le1$) certifica **7.211 / 7.227** (99,78 %; las 16 instancias no cubiertas por `OD` son 15 casos chicos $k=4,r=4,h=2,J_E=2$ que violan `(N1)` y terminan en ronda 1, más 1 arco de $q=16$ con margen de descenso `0`, donde `Ev_OrigD` igual termina).
2. **Todos los arcos maximales de Denniston con $a_0=0$ para $q\in\{4,8,16,32\}$ (Corolario OF-JE0):** 10/10 arcos ($n$ hasta 1.025) con PVE verificadas (ventanas + `(7.1)`).
3. **Hiperóvalo dual de $\mathrm{PG}(2,8)$ ($n=65$, $K=9$, $u_0=9$, $a_0=0$):** construcción explícita del ideal puro de la PVE de `OF + P'''` y verificación de anidamiento, pureza y función de Hilbert $h_0,\dots,h_{62}$ idéntica a la fórmula exacta `(Z)` de $H_N(y)$.
