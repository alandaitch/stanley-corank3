# Forma normal de una continuación y finitud de los casos mínimos

*22 de diciembre de 2026. Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.*

Esta nota sigue a [El paso abstracto por clases de peso](PASO_POR_CLASES.md). Usa su marco: un paso abstracto, con un destino de dos parejas y la letra nueva suelta. No trata pesos generales ni rectas largas.

*Alcance del título.* La nota prueba lemas sobre las continuaciones de un origen. Prueba que los casos mínimos son finitos. Da una cota solo para los orígenes sin parejas: tres letras de más. No da una cota para los orígenes con parejas. No prueba la Hipótesis U. No responde la Pregunta W. No descarta el cuadro.

## Resumen

- **Lemas del puente (§2; a mano).** Dos prefijos servidos por la misma regla alcanzan para servir a todos los intermedios. Los lugares intermedios del destino deben ser de letras sueltas. Hay que reordenar esas letras.
- **Proposición N (§3).** Con el origen sin parejas, toda continuación se lleva a cuatro tramos: regla (i), regla (ii), regla (i), regla (ii).
- **Corolario N (§3).** Con el origen sin parejas, «tiene continuación» equivale a una cadena de cinco conjuntos con seis condiciones de Gale.
- **Lemas de emparejar (§4; a mano).** Dentro de un tramo, el destino puede poner una letra de la clase de una letra del origen en el lugar de esa letra, o en el lugar siguiente.
- **Lema del lazo (§5; a mano).** Un tramo del origen y un tramo del destino con las mismas clases se quitan juntos. Por clases, generaliza el Lema de borrado de la décima nota.
- **Proposición F (§6; a mano).** Los casos mínimos son finitos. Entonces existe $K$ tal que todo caso mínimo tiene a lo sumo $K$ letras de más. La prueba usa el lema de Higman. No da $K$.
- **Proposición M (§7).** En un caso mínimo, dentro de un tramo de letras sueltas del destino, el destino pone la clase de cada letra suelta de más antes que el origen.
- **Teorema U₀ (§8; asistido por cómputo).** Todo caso mínimo sin parejas tiene a lo sumo tres letras de más. Son 72 palabras de rangos. En el régimen con $a$ anterior a $b$ hay 26.
- **Lo que queda (§9).** Una cota efectiva para los orígenes con parejas. La nota no la da.

## 1. Marco

Las definiciones son las de la [décima nota](PASO_POR_CLASES.md), §1. Las repetimos.

*El paso.* Sea $L$ un conjunto de letras con pesos distintos. Sea $N=|L|$. Sea $g$ una letra más pesada que todas: la *letra nueva*. Sean $a<b<e<f$ cuatro letras de $L$: las *especiales*. Las demás letras de $L$ son las *letras de más*.

- El *origen* $S$ es una disposición de $L$: un orden de bloques. Un bloque tiene una letra, o dos. Un bloque de dos letras es una *pareja de $S$*. Las parejas $\{a,b\}$ y $\{e,f\}$ no son parejas de $S$.
- El *destino* $Y$ es una disposición de $L\cup\{g\}$. Sus parejas son $\{a,b\}$ y $\{e,f\}$. Las demás letras son sueltas. La letra $g$ es suelta.
- Un *prefijo* es la unión de los primeros bloques. Un prefijo *propio* no es vacío ni total.

*Servir.* Sea $P$ un prefijo propio de $S$ y sea $V$ un prefijo propio de $Y$. $V$ *sirve* a $P$ si vale (i) o (ii).

- (i) $|V|=|P|$ y $P\preceq V$.
- (ii) $|V|=|P|+1$ y $V\preceq P\cup\{g\}$.

El orden $\preceq$ es el de Gale. $Y$ *continúa* a $S$ si todo prefijo propio de $S$ tiene un prefijo propio de $Y$ que lo sirve. Escribimos $S\to Y$.

*Reducción y caso mínimo.* Una *reducción* de $S$ parte una pareja en dos letras sueltas vecinas, en cualquiera de los dos órdenes, o quita una letra suelta de más. $S$ es un *caso mínimo* si tiene continuación y ninguna reducción suya la tiene.

*Lema H* (décima nota, §1). «Tiene continuación» sube al insertar una letra suelta de más. También sube al unir dos letras vecinas en una pareja.

*Rangos.* Cada letra de $L\cup\{g\}$ tiene un *rango*, de 0 a 9.

| Letra | clase 0 | $a$ | clase 1 | $b$ | clase 2 | $e$ | clase 3 | $f$ | clase 4 | $g$ |
|---|---|---|---|---|---|---|---|---|---|---|
| Rango | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |

Las clases son las de la décima nota: una letra de más tiene clase $j$ si pesa más que exactamente $j$ especiales. Dos letras tienen el mismo rango si y solo si son de más y de la misma clase. Una letra más pesada tiene rango mayor o igual.

*Cuentas.* Para un conjunto $X$ de letras y $t\in\{1,\dots,9\}$, sea $L_t(X)$ la cantidad de letras de $X$ con rango menor que $t$. Son las cuentas en los nueve umbrales de borde de la décima nota. Escribimos $[x<t]$ para el número 1 si el rango de $x$ es menor que $t$, y 0 si no.

*Lugares.* Fijamos un orden dentro de cada pareja. Sean $\sigma_1,\dots,\sigma_N$ las letras de $S$ en el orden de sus bloques. Sean $\eta_1,\dots,\eta_{N+1}$ las de $Y$. La letra $\sigma_m$ ocupa el *lugar* $m$ de $S$. Sean $S_m=\{\sigma_1,\dots,\sigma_m\}$ e $Y_m=\{\eta_1,\dots,\eta_m\}$.

*Frontera.* $\partial S$ es el conjunto de los $m$ con $S_m$ prefijo de $S$. Contiene a 0 y a $N$. $\partial Y$ es el conjunto de los $m$ con $Y_m$ prefijo de $Y$. Si el lugar $m$ de $Y$ es de una letra suelta, $m-1$ y $m$ están en $\partial Y$.

*Modos.* Para $0\le m\le N$ definimos dos enunciados sobre conjuntos.

- $\mathrm{I}(m)$: $L_t(Y_m)\le L_t(S_m)$ para $t=1,\dots,9$.
- $\mathrm{II}(m)$: $L_t(Y_{m+1})\ge L_t(S_m)$ para $t=1,\dots,9$.

Valen $\mathrm{I}(0)$ y $\mathrm{II}(N)$. Los dos enunciados tienen sentido aunque $m$ no esté en la frontera.

*Continuación por clases.* $Y$ *continúa a $S$ por clases* si todo $m\in\partial S$ con $1\le m\le N-1$ cumple (i) o (ii).

- (i) $m\in\partial Y$ y vale $\mathrm{I}(m)$.
- (ii) $m+1\in\partial Y$ y vale $\mathrm{II}(m)$.

Decimos que $m$ *está servido* por (i) o por (ii). La definición mira solo los rangos de las letras y los bloques.

**Principio de borde** (décima nota, §2).

- (a) Si $S\to Y$, entonces $Y$ continúa a $S$ por clases.
- (b) Sea $Y$ una continuación de $S$ por clases. Sea $Y^S$ la disposición con los mismos bloques: cada clase ocupa los mismos lugares que en $Y$, con sus letras en el orden de $S$. Entonces $S\to Y^S$.

Entonces $S$ tiene continuación si y solo si tiene una continuación por clases.

*Prueba.* (a) Sea $t\in\{1,\dots,9\}$. Sea $\tau$ el peso de la letra más liviana de rango al menos $t$. Existe, porque $g$ tiene rango 9. Una letra pesa menos que $\tau$ si y solo si su rango es menor que $t$. Entonces $L_t$ es la cuenta de la décima nota en el umbral $\tau$, y $\tau\le g$. Las reglas (i) y (ii) con pesos dan $\mathrm{I}(m)$ y $\mathrm{II}(m)$.

(b) Un umbral de pesos separa letras de una misma clase, o equivale a un umbral de borde, o no separa nada. En el último caso las reglas no piden nada. La décima nota, §2, trata el primer caso en «Umbrales de adentro». Si $Y$ tiene una clase en el orden de $S$, la diferencia $L_t(V)-L_t(P)$ queda entre sus valores en los dos bordes de la clase. Entonces (i) y (ii) en los umbrales de borde dan (i) y (ii) en todos los umbrales. Los prefijos son propios: $1\le m\le N-1$ da $m<N+1$ y $m+1<N+1$. $\blacksquare$

*Convención.* Desde aquí, «continuación» es continuación por clases. Dos letras del mismo rango son intercambiables. «Más pesada» quiere decir «de rango mayor o igual».

*Sobre las hipótesis.* Los lemas de §2, §4 y §5 no usan cuántas parejas tiene $Y$, ni cuáles son. Usan los rangos y los lugares de letras sueltas de $Y$. El Lema del lazo usa además que toda letra con rango de letra de más es suelta en $Y$: las especiales son las letras de las parejas de $Y$.

## 2. Lemas del puente

**Lema del puente I.** Sean $0\le p_0<p\le N$. Supongamos $\mathrm{I}(p_0)$ e $\mathrm{I}(p)$. Supongamos que los lugares $p_0+1,\dots,p$ de $Y$ son de letras sueltas. Sea $Y'$ la disposición que reordena esas letras de la más pesada a la más liviana. Entonces vale $\mathrm{I}(n)$ en $Y'$ para todo $p_0\le n\le p$. Si $Y$ continúa a $S$, también $Y'$.

*Prueba.* Sea $M=Y_p\setminus Y_{p_0}$. Tiene $p-p_0$ letras. $Y'_n$ es $Y_{p_0}$ más las $n-p_0$ letras más pesadas de $M$. $M$ tiene $|M|-L_t(M)$ letras de rango al menos $t$. Entre las $n-p_0$ más pesadas, las de rango menor que $t$ son $\max(0,\ L_t(M)-(p-n))$. Entonces

$$L_t(Y'_n)=\max\bigl(L_t(Y_{p_0}),\ L_t(Y_p)-(p-n)\bigr).$$

Por $\mathrm{I}(p_0)$: $L_t(S_n)\ge L_t(S_{p_0})\ge L_t(Y_{p_0})$. Por $\mathrm{I}(p)$: $L_t(S_n)\ge L_t(S_p)-(p-n)\ge L_t(Y_p)-(p-n)$. Entonces vale $\mathrm{I}(n)$ en $Y'$.

*Continuación.* Cambian solo los conjuntos $Y_n$ con $p_0<n<p$. Los lugares $p_0,\dots,p$ están en $\partial Y'$. Sea $m\in\partial S$.

- Si $p_0\le m\le p$, $m$ queda servido por (i).
- Si $m<p_0$, $m$ usaba $Y_m$ o $Y_{m+1}$, con $m+1\le p_0$. No cambiaron.
- Si $m>p$, $m$ usaba $Y_m$ o $Y_{m+1}$. No cambiaron. $\blacksquare$

**Lema del puente II.** Sean $0\le p_0<p\le N$. Supongamos $\mathrm{II}(p_0)$ e $\mathrm{II}(p)$. Supongamos que los lugares $p_0+2,\dots,p+1$ de $Y$ son de letras sueltas. Sea $Y'$ la disposición que reordena esas letras de la más liviana a la más pesada. Entonces vale $\mathrm{II}(m)$ en $Y'$ para todo $p_0\le m\le p$. Si $Y$ continúa a $S$, también $Y'$.

*Prueba.* Sea $M=Y_{p+1}\setminus Y_{p_0+1}$. $Y'_{m+1}$ es $Y_{p_0+1}$ más las $m-p_0$ letras más livianas de $M$. Entre ellas, las de rango menor que $t$ son $\min(m-p_0,\ L_t(M))$. Entonces

$$L_t(Y'_{m+1})=\min\bigl(L_t(Y_{p_0+1})+(m-p_0),\ L_t(Y_{p+1})\bigr).$$

Por $\mathrm{II}(p_0)$: $L_t(S_m)\le L_t(S_{p_0})+(m-p_0)\le L_t(Y_{p_0+1})+(m-p_0)$. Por $\mathrm{II}(p)$: $L_t(S_m)\le L_t(S_p)\le L_t(Y_{p+1})$. Entonces vale $\mathrm{II}(m)$ en $Y'$.

*Continuación.* Cambian solo los conjuntos $Y_n$ con $p_0+1<n<p+1$. Los lugares $p_0+1,\dots,p+1$ están en $\partial Y'$. Sea $m\in\partial S$.

- Si $p_0\le m\le p$, $m$ queda servido por (ii).
- Si $m<p_0$, $m$ usaba $Y_m$ o $Y_{m+1}$, con $m+1\le p_0$. No cambiaron.
- Si $m>p$, $m$ usaba $Y_m$ o $Y_{m+1}$, con $m\ge p+1$. No cambiaron. $\blacksquare$

*Con pesos.* Las dos pruebas valen igual con pesos y con todos los umbrales.

## 3. Forma normal con el origen sin parejas

*Huecos.* Sean $h_1<h_2$ los lugares de las primeras letras de las dos parejas de $Y$. Una pareja ocupa los lugares $h_i$ y $h_i+1$. Entonces $h_i\notin\partial Y$, y $h_2\ge h_1+2$.

**Proposición N.** Sea $S$ un origen sin parejas. Sea $Y$ una continuación de $S$. Existen una continuación $Y^*$ de $S$, con las parejas en los mismos lugares, y un $p$ con $h_1<p<h_2$, tales que en $Y^*$ valen:

- $\mathrm{I}(m)$ para $0\le m\le h_1-1$ y para $p\le m\le h_2-1$;
- $\mathrm{II}(m)$ para $h_1\le m\le p-1$ y para $h_2\le m\le N$.

*Prueba.* $S$ no tiene parejas: todo $m$ está en $\partial S$.

*Los huecos fuerzan cuatro modos.* Vale $1\le h_1\le N-2$. El lugar $h_1$ no está en $\partial Y$. Entonces $h_1$ está servido por (ii): vale $\mathrm{II}(h_1)$. Si $h_1\ge 2$, $h_1-1$ no puede usar (ii): vale $\mathrm{I}(h_1-1)$. Si $h_1=1$, vale $\mathrm{I}(0)$. Igual con $h_2$: vale $\mathrm{I}(h_2-1)$, y vale $\mathrm{II}(h_2)$. Si $h_2=N$, $\mathrm{II}(N)$ vale siempre.

*Primer trecho.* Valen $\mathrm{I}(0)$ e $\mathrm{I}(h_1-1)$. Los lugares $1,\dots,h_1-1$ son de letras sueltas. Si $h_1\ge 2$, el Lema del puente I da $\mathrm{I}(m)$ en $[0,h_1-1]$.

*Último trecho.* Valen $\mathrm{II}(h_2)$ e $\mathrm{II}(N)$. Los lugares $h_2+2,\dots,N+1$ son de letras sueltas. Si $h_2<N$, el Lema del puente II da $\mathrm{II}(m)$ en $[h_2,N]$.

*Trecho del medio.* Los lugares $h_1+2,\dots,h_2-1$ son de letras sueltas. Sea $p$ el menor $m$ con $h_1<m<h_2$ y $\mathrm{I}(m)$. Existe, porque vale $\mathrm{I}(h_2-1)$. Todo $m$ con $h_1\le m<p$ está servido por (ii): vale $\mathrm{II}(m)$. En particular valen $\mathrm{II}(h_1)$ e $\mathrm{II}(p-1)$.

- Si $p-1>h_1$, el Lema del puente II reordena los lugares $h_1+2,\dots,p$. Da $\mathrm{II}(m)$ en $[h_1,p-1]$. No cambia el conjunto $Y_p$: sigue $\mathrm{I}(p)$.
- Si $h_2-1>p$, el Lema del puente I reordena los lugares $p+1,\dots,h_2-1$. Da $\mathrm{I}(m)$ en $[p,h_2-1]$. No cambia ningún $Y_n$ con $n\le p$.

Los cuatro reordenamientos tocan lugares disjuntos. Cada uno conserva la continuación y los conjuntos que usan los otros. $\blacksquare$

*El sándwich.* En $p$ valen $\mathrm{II}(p-1)$ e $\mathrm{I}(p)$: $S_p\preceq Y_p\preceq S_{p-1}\cup\{g\}$.

**Corolario N (criterio).** Sea $S$ un origen sin parejas. $S$ tiene continuación si y solo si existen estos datos.

- Un orden $(P_1,P_2)$ de las dos parejas de $Y$.
- Tres lugares $1\le h_1<p<h_2\le N$.
- Una cadena $A_1\subset A_2\subset A_3\subset A_4\subset A_5$ de conjuntos de letras de $L\cup\{g\}$, de tamaños $h_1-1$, $h_1+1$, $p$, $h_2-1$ y $h_2+1$. Con $A_2=A_1\cup P_1$ y $A_5=A_4\cup P_2$. Los conjuntos $A_1$, $A_3\setminus A_2$ y $A_4\setminus A_3$ no tienen letras de las parejas.

Y valen seis condiciones:

- (C1) $S_{h_1-1}\preceq A_1$;
- (C2) $A_2\preceq S_{h_1}\cup\{g\}$;
- (C3) $A_3\preceq S_{p-1}\cup\{g\}$;
- (C4) $S_p\preceq A_3$;
- (C5) $S_{h_2-1}\preceq A_4$;
- (C6) $A_5\preceq S_{h_2}\cup\{g\}$.

Con $h_2=N$, (C6) no pide nada.

*Prueba.* *Ida.* La Proposición N da $Y^*$ y $p$. Sean $A_1=Y^*_{h_1-1}$, $A_2=Y^*_{h_1+1}$, $A_3=Y^*_p$, $A_4=Y^*_{h_2-1}$ y $A_5=Y^*_{h_2+1}$. Las seis condiciones son $\mathrm{I}(h_1-1)$, $\mathrm{II}(h_1)$, $\mathrm{II}(p-1)$, $\mathrm{I}(p)$, $\mathrm{I}(h_2-1)$ e $\mathrm{II}(h_2)$.

*Vuelta.* Armamos $Y$ en este orden: las letras de $A_1$, de la más pesada a la más liviana; $P_1$; las de $A_3\setminus A_2$, de la más liviana a la más pesada; las de $A_4\setminus A_3$, de la más pesada a la más liviana; $P_2$; el resto, de la más liviana a la más pesada. Las pruebas de los lemas del puente usan solo los modos de las puntas. Dan $\mathrm{I}$ en $[0,h_1-1]$, $\mathrm{II}$ en $[h_1,p-1]$, $\mathrm{I}$ en $[p,h_2-1]$ e $\mathrm{II}$ en $[h_2,N]$. Las fronteras alcanzan: los lugares $1,\dots,h_1-1$ y $h_1+1,\dots,h_2-1$ y $h_2+1,\dots,N+1$ están en $\partial Y$. Todo $m$ con $1\le m\le N-1$ queda servido. $\blacksquare$

*Con pesos.* La Proposición N y el Corolario N valen también con pesos y con el orden de Gale literal. Las pruebas son las mismas.

*Con parejas en $S$.* Un lugar fuera de $\partial S$ no pide nada. Entonces un hueco de $Y$ puede no forzar modos, y la Proposición N no vale tal cual. Los lemas del puente siguen valiendo en cada trecho de letras sueltas de $Y$. La nota no desarrolla ese caso.

## 4. Lemas de emparejar

**Lema de emparejar I.** Sean $1\le n<n'\le N+1$. Supongamos que los lugares $n,\dots,n'$ de $Y$ son de letras sueltas. Supongamos que $\eta_{n'}$ tiene el rango de $\sigma_n$. Supongamos $\mathrm{I}(n-1)$. Sea $x_n=\eta_n$. Para $n\le v\le n'-2$, sea $x_{v+1}$ la más liviana entre $x_v$ y $\eta_{v+1}$, y sea $y_{v+1}$ la otra. Sea $Y'$ igual a $Y$ fuera de los lugares $n,\dots,n'$. En esos lugares pone, en orden:

$$\eta_{n'},\ y_{n+1},\ \dots,\ y_{n'-1},\ x_{n'-1}.$$

Entonces, para todo $n\le v\le n'-1$: si vale $\mathrm{I}(v)$ en $Y$, vale $\mathrm{I}(v)$ en $Y'$.

*Prueba.* $x_v$ es una letra de rango mínimo entre $\eta_n,\dots,\eta_v$. Por inducción, $Y'_v=(Y_v\setminus\{x_v\})\cup\{\eta_{n'}\}$ para $n\le v\le n'-1$. Sea $s=\eta_{n'}$. Entonces

$$L_t(Y'_v)=L_t(Y_v)-[x_v<t]+[s<t].$$

- Si $s$ es más pesada que $x_v$, la cuenta no sube: $L_t(Y'_v)\le L_t(Y_v)\le L_t(S_v)$.
- Si no, la cuenta sube solo con $t$ mayor que el rango de $s$ y menor o igual que el de $x_v$. Sube en uno. Para ese $t$, las letras $\eta_n,\dots,\eta_v$ tienen rango al menos $t$: $L_t(Y_v)=L_t(Y_{n-1})$. La letra $\sigma_n$ está en $S_v$ y tiene el rango de $s$: $L_t(S_v)\ge L_t(S_{n-1})+1$. Por $\mathrm{I}(n-1)$, $L_t(Y'_v)=L_t(Y_{n-1})+1\le L_t(S_{n-1})+1\le L_t(S_v)$. $\blacksquare$

**Corolario E-I.** En el lema, supongamos además que $Y$ continúa a $S$ y que vale $\mathrm{I}(v)$ para todo $n-1\le v\le n'-1$. Entonces $Y'$ continúa a $S$. En $Y'$ vale $\mathrm{I}(v)$ en ese intervalo, y el lugar $n$ tiene una letra del rango de $\sigma_n$.

*Prueba.* Cambian solo los conjuntos $Y_v$ con $n\le v\le n'-1$. Los lugares $n-1,\dots,n'$ están en $\partial Y'$. Un $m\in\partial S$ con $n-1\le m\le n'-1$ queda servido por (i). Un $m\le n-2$ usaba $Y_m$ o $Y_{m+1}$, con $m+1\le n-1$. Un $m\ge n'$ usaba $Y_m$ o $Y_{m+1}$. No cambiaron. $\blacksquare$

*Observación del revisor.* Para «$Y'$ continúa a $S$» alcanza $\mathrm{I}(v)$ con $n-1\le v\le n'-2$. El lugar $n'-1$ sigue servido: por (i), que el lema conserva, o por (ii) con $Y_{n'}$, que no cambia. Lo mismo vale en (M2) de §7. El revisor lo comprobó con sus programas.

**Lema de emparejar II.** Sean $m\ge 1$ y $m+1<n'\le N+1$. Supongamos que los lugares $m+1,\dots,n'$ de $Y$ son de letras sueltas. Supongamos que $\eta_{n'}$ tiene el rango de $\sigma_m$. Supongamos $\mathrm{II}(m-1)$. Sea $X_{m+1}=\eta_{m+1}$. Para $m+1\le v\le n'-2$, sea $X_{v+1}$ la más pesada entre $X_v$ y $\eta_{v+1}$, y sea $y_{v+1}$ la otra. Sea $Y'$ igual a $Y$ fuera de los lugares $m+1,\dots,n'$. En esos lugares pone, en orden:

$$\eta_{n'},\ y_{m+2},\ \dots,\ y_{n'-1},\ X_{n'-1}.$$

Entonces, para todo $m+1\le v\le n'-1$: si vale $\mathrm{II}(v-1)$ en $Y$, vale $\mathrm{II}(v-1)$ en $Y'$.

*Prueba.* $X_v$ es una letra de rango máximo entre $\eta_{m+1},\dots,\eta_v$. Vale $Y'_v=(Y_v\setminus\{X_v\})\cup\{s\}$, con $s=\eta_{n'}$. Entonces $L_t(Y'_v)=L_t(Y_v)-[X_v<t]+[s<t]$.

- Si $X_v$ es más pesada que $s$, la cuenta no baja: $L_t(Y'_v)\ge L_t(Y_v)\ge L_t(S_{v-1})$.
- Si no, la cuenta baja solo con $t$ mayor que el rango de $X_v$ y menor o igual que el de $s$. Baja en uno. Para ese $t$, las letras $\eta_{m+1},\dots,\eta_v$ tienen rango menor que $t$: $L_t(Y_v)=L_t(Y_m)+(v-m)$. La letra $\sigma_m$ tiene el rango de $s$: no cuenta en $L_t$. Entonces $L_t(S_{v-1})\le L_t(S_{m-1})+(v-m-1)$. Por $\mathrm{II}(m-1)$, $L_t(Y_m)\ge L_t(S_{m-1})$. Sale $L_t(Y'_v)=L_t(Y_m)+(v-m)-1\ge L_t(S_{v-1})$. $\blacksquare$

**Corolario E-II.** En el lema, supongamos además que $Y$ continúa a $S$ y que vale $\mathrm{II}(u)$ para todo $m-1\le u\le n'-1$. Entonces $Y'$ continúa a $S$. En $Y'$ vale $\mathrm{II}(u)$ en ese intervalo, y el lugar $m+1$ tiene una letra del rango de $\sigma_m$.

*Prueba.* Cambian solo los conjuntos $Y_v$ con $m+1\le v\le n'-1$. $\mathrm{II}(u)$ usa $Y_{u+1}$. Con $u=m-1$ y con $u=n'-1$ ese conjunto no cambió. Con $m\le u\le n'-2$ vale el lema. Los lugares $m,\dots,n'$ están en $\partial Y'$. Un $u\in\partial S$ del intervalo queda servido por (ii). Un $u\le m-2$ usaba $Y_u$ o $Y_{u+1}$, con $u+1\le m-1$. Un $u\ge n'$ usaba $Y_u$ o $Y_{u+1}$. No cambiaron. $\blacksquare$

## 5. Lema del lazo

**Lema del lazo.** Sea $Y$ una continuación de $S$. Sean $v_1<v_2$ en $\partial S$. Supongamos que las letras de $S$ en los lugares $v_1+1,\dots,v_2$ son todas de más. Sea $d=v_2-v_1$.

- (A) Supongamos que las letras de $Y$ en los lugares $v_1+1,\dots,v_2$ tienen los mismos rangos, con las mismas multiplicidades. Sean $S'$ e $Y'$ las disposiciones sin esos lugares. Entonces $Y'$ continúa a $S'$.
- (B) Lo mismo, con los lugares $v_1+2,\dots,v_2+1$ de $Y$.

En los dos casos, $S'$ tiene continuación.

*Prueba.* Las letras que salen de $Y$ tienen rangos de letras de más: son sueltas, y no son $g$. Entonces $Y'$ es un destino para $S'$, salvo el nombre de las letras: en cada clase quedan tantas letras en $Y'$ como en $S'$. Sean $D$ y $D'$ los conjuntos que salen de $S$ y de $Y$. Tienen los mismos rangos: $L_t(D)=L_t(D')$.

*Forma (A).* Para $v\le v_1$: $S'_v=S_v$ e $Y'_v=Y_v$. Para $v\ge v_1$: $S'_v=S_{v+d}\setminus D$ e $Y'_v=Y_{v+d}\setminus D'$. Entonces, para $v\ge v_1$, $\mathrm{I}(v)$ en el par nuevo equivale a $\mathrm{I}(v+d)$ en el viejo. Lo mismo con $\mathrm{II}$. Sea $v\in\partial S'$ con $1\le v\le N-d-1$.

- Si $v<v_1$: $v\in\partial S$. Estaba servido con $Y_v$ o con $Y_{v+1}$, y $v+1\le v_1$. Esos prefijos no cambiaron.
- Si $v\ge v_1$: $v+d\in\partial S$ y $v+d\le N-1$. Estaba servido por (i) o por (ii). El lugar $v+d$, o $v+d+1$, estaba en $\partial Y$. Entonces $v$, o $v+1$, está en $\partial Y'$. Vale la misma regla.

*Forma (B).* Para $v\le v_1$: $S'_v=S_v$. Para $v\le v_1+1$: $Y'_v=Y_v$. Para $v\ge v_1$: $S'_v=S_{v+d}\setminus D$. Para $v\ge v_1+1$: $Y'_v=Y_{v+d}\setminus D'$. Sea $v\in\partial S'$ con $1\le v\le N-d-1$.

- Si $v\le v_1$: estaba servido con $Y_v$ o con $Y_{v+1}$, y $v+1\le v_1+1$. No cambiaron.
- Si $v\ge v_1+1$: $v+d$ estaba servido por (i) o por (ii). $\mathrm{I}(v+d)$ da $\mathrm{I}(v)$ en el par nuevo. $\mathrm{II}(v+d)$ da $\mathrm{II}(v)$, porque $Y'_{v+1}=Y_{v+d+1}\setminus D'$. Las fronteras pasan como en la forma (A): un lugar de $\partial Y$ mayor o igual que $v_2+1$ baja $d$ lugares.

$Y'$ continúa a $S'$ por clases. Por el Principio de borde, $S'$ tiene continuación. $\blacksquare$

*Relación con el Lema de borrado.* Con $d=1$, la forma (A) pide una letra de la clase de $\sigma_m$ en el lugar $m$ de $Y$. La forma (B) la pide en el lugar $m+1$. El Lema de borrado de la décima nota pedía la misma letra. Aquí alcanza una letra de la misma clase. Las conclusiones difieren. El Lema de borrado da la transición literal. El Lema del lazo da una continuación por clases. Con las mismas letras en $S$ y en $Y$, la misma prueba da la transición literal: es una observación del revisor, comprobada con sus programas.

*Vectores de diferencias.* Para $0\le v\le N$ sean

$$F(v)=\bigl(L_t(S_v)-L_t(Y_v)\bigr)_{t=1..9},\qquad E(v)=\bigl(L_t(Y_{v+1})-L_t(S_v)\bigr)_{t=1..9}.$$

$\mathrm{I}(v)$ dice $F(v)\ge 0$. $\mathrm{II}(v)$ dice $E(v)\ge 0$.

**Corolario L (sin repetición).** Sea $S$ un caso mínimo y sea $Y$ una continuación de $S$. Sean $v_1<v_2$ en $\partial S$, con todas las letras de $S$ de los lugares $v_1+1,\dots,v_2$ de más. Entonces $F(v_1)\ne F(v_2)$ y $E(v_1)\ne E(v_2)$.

*Prueba.* Sea $F(v_1)=F(v_2)$. Los conjuntos $S_{v_2}\setminus S_{v_1}$ e $Y_{v_2}\setminus Y_{v_1}$ tienen el mismo tamaño y las mismas nueve cuentas. Entonces tienen los mismos rangos con las mismas multiplicidades. Vale la forma (A): $S'$ tiene continuación. $S'$ sale de $S$ por reducciones: quitar una letra suelta de más, o partir una pareja de dos letras de más y quitar las dos. Por el Lema H, la primera de esas reducciones ya tiene continuación. $S$ no es un caso mínimo. Con $E(v_1)=E(v_2)$ vale la forma (B). $\blacksquare$

## 6. Finitud de los casos mínimos

*Palabra de rangos.* Es $S$ con cada letra cambiada por su rango. Conserva los bloques. Por el Principio de borde, «tiene continuación» depende solo de la palabra de rangos. Es la palabra de clases de la décima nota.

**Proposición F.** La cantidad de palabras de rangos que son casos mínimos es finita. Entonces existe $K$ tal que todo caso mínimo tiene a lo sumo $K$ letras de más.

*Prueba.* *Bloques.* Un bloque de una palabra de rangos es *fijo* si tiene alguna especial. Si no, es *libre*: una letra de más suelta, o una pareja de dos letras de más. Una palabra tiene de dos a cuatro bloques fijos. Los bloques libres posibles son 20: cinco letras y quince parejas.

*Esqueleto.* Sea $B_1,\dots,B_r$ la sucesión de los bloques fijos de $S$. Entonces $S=w_0B_1w_1\cdots B_rw_r$, con cada $w_i$ una palabra de bloques libres. Los esqueletos posibles son finitos.

*Orden de bloques.* Para bloques libres, sea $X\sqsubseteq X'$ si $X=X'$, o si $X'$ es una pareja y $X$ es una de sus dos letras, suelta. Para palabras de bloques libres, sea $w\le w'$ si $w$ sale de $w'$ borrando bloques y cambiando bloques por otros menores. El alfabeto es finito. Por el lema de Higman, $\le$ es un buen cuasi-orden: toda sucesión infinita $w^1,w^2,\dots$ tiene $i<j$ con $w^i\le w^j$. Un producto finito de buenos cuasi-órdenes es un buen cuasi-orden.

*De $\le$ a las reducciones.* Sean $S$ y $S'$ con el mismo esqueleto y con $w_i\le w'_i$ para todo $i$. Entonces $S$ sale de $S'$ por reducciones. Borrar una letra suelta de más es una reducción. Borrar una pareja libre son tres: partirla y quitar las dos letras. Cambiar una pareja libre por una de sus letras son dos: partirla y quitar la otra.

*Cierre.* Supongamos infinitos casos mínimos. Infinitos tienen el mismo esqueleto. El buen cuasi-orden da dos distintos, $M$ y $M'$, con $M$ menor que $M'$ en cada tramo. Entonces $M$ sale de $M'$ por una o más reducciones. $M$ tiene continuación. Por el Lema H, toda palabra del camino de $M'$ a $M$ tiene continuación. La primera es una reducción de $M'$. Entonces $M'$ no es un caso mínimo. $\blacksquare$

*Qué dice y qué no.* La Hipótesis U de la décima nota pide $K=4$. Sus datos son del régimen. La Proposición F da la existencia de $K$ para toda palabra de rangos. No da su valor: el lema de Higman no es efectivo. La tabla de la décima nota sigue siendo un dato: no hay casos mínimos con cinco, seis o siete letras de más, en el régimen y con hasta tres parejas en $S$. El Teorema U₀ de §8 da la cota 3 para los orígenes sin parejas.

*Sobre el régimen.* Una reducción de una palabra del régimen está en el régimen. Entonces los casos mínimos del régimen son los casos mínimos que están en el régimen.

## 7. Un caso mínimo separa las clases

**Proposición M.** Sea $S$ un caso mínimo y sea $Y$ una continuación de $S$. Sea $\sigma_m$ una letra suelta de más de $S$.

- (M1) $\eta_m$ y $\eta_{m+1}$ no tienen el rango de $\sigma_m$.
- (M2) Sea $n'>m$. Supongamos que los lugares $m,\dots,n'$ de $Y$ son de letras sueltas y que vale $\mathrm{I}(v)$ para todo $m-1\le v\le n'-1$. Entonces $\eta_{n'}$ no tiene el rango de $\sigma_m$.
- (M3) Sea $n'>m+1$. Supongamos que los lugares $m+1,\dots,n'$ de $Y$ son de letras sueltas y que vale $\mathrm{II}(u)$ para todo $m-1\le u\le n'-1$. Entonces $\eta_{n'}$ no tiene el rango de $\sigma_m$.

*Prueba.* (M1) Los lugares $m-1$ y $m$ están en $\partial S$. Si $\eta_m$ tiene el rango de $\sigma_m$, vale la forma (A) del Lema del lazo con $v_1=m-1$ y $v_2=m$. Si lo tiene $\eta_{m+1}$, vale la forma (B). En los dos casos, quitar $\sigma_m$ da una reducción con continuación.

(M2) Si no, el Corolario E-I da una continuación $Y'$ con una letra del rango de $\sigma_m$ en el lugar $m$. Contradice (M1).

(M3) Si no, el Corolario E-II da una continuación $Y'$ con una letra del rango de $\sigma_m$ en el lugar $m+1$. Contradice (M1). $\blacksquare$

*Lectura.* Sea $[lo,hi]$ un intervalo con $\mathrm{I}(v)$ para todo $v$ del intervalo. Supongamos que los lugares $lo+1,\dots,hi+1$ de $Y$ son de letras sueltas. Sea $\sigma_m$ una letra suelta de más con $lo<m\le hi$. Por (M1) y (M2), ninguna letra de su clase ocupa los lugares $m,\dots,hi+1$ de $Y$. En ese tramo, $Y$ pone cada clase antes que $S$. Con $\mathrm{II}$ en el intervalo y los lugares $lo+2,\dots,hi+1$ sueltos vale lo mismo, por (M1) y (M3): ninguna letra de la clase de $\sigma_m$ ocupa los lugares $m+1,\dots,hi+1$. En la forma normal de la Proposición N, el lugar $hi+1$ de un tramo de modo I es de una pareja de $Y$. La lectura se aplica hasta el lugar $hi$. El lugar $hi+1$ tiene una especial: la conclusión vale igual.

*Diferencias acotadas en las juntas.* Dos cuentas directas, para todo $t$.

- (J1) Si valen $\mathrm{I}(q)$ e $\mathrm{II}(q+1)$: $0\le F_t(q)\le[\eta_{q+1}<t]+[\eta_{q+2}<t]-[\sigma_{q+1}<t]\le 2$.
- (J2) Si valen $\mathrm{II}(p-1)$ e $\mathrm{I}(p)$: $0\le F_t(p)\le[\sigma_p<t]\le 1$.

*Prueba.* (J1) $\mathrm{II}(q+1)$ dice $L_t(Y_q)+[\eta_{q+1}<t]+[\eta_{q+2}<t]\ge L_t(S_q)+[\sigma_{q+1}<t]$. (J2) $\mathrm{II}(p-1)$ dice $L_t(Y_p)\ge L_t(S_{p-1})=L_t(S_p)-[\sigma_p<t]$. $\blacksquare$

En la forma normal de la Proposición N, (J1) vale en $q=h_1-1$ y en $q=h_2-1$. (J2) vale en $p$. Las diferencias son chicas en las tres juntas.

## 8. Sin parejas en el origen: la cota es 3

Esta sección usa solo el Corolario N. Da una cota efectiva para los orígenes sin parejas.

*Segmentos.* Sea $S$ un origen sin parejas. Sean $(P_1,P_2)$, $h_1<p<h_2$ y $A_1,\dots,A_5$ datos como en el Corolario N. Los *cortes* son las letras $c_1=\sigma_{h_1}$, $c_2=\sigma_p$ y $c_3=\sigma_{h_2}$. Los *segmentos de $S$* son los conjuntos de letras entre cortes:

- $B_1$: lugares $1,\dots,h_1-1$;
- $B_2$: lugares $h_1+1,\dots,p-1$;
- $B_3$: lugares $p+1,\dots,h_2-1$;
- $B_4$: lugares $h_2+1,\dots,N$.

Los *segmentos de la cadena* son $T_1=A_1$, $T_2=A_3\setminus A_2$, $T_3=A_4\setminus A_3$ y $T_4=(L\cup\{g\})\setminus A_5$. Vale $|T_i|=|B_i|$. Un segmento puede ser vacío.

*Estructura.* La *estructura* de $S$ en esos cortes es la lista $(c_1,c_2,c_3;B_1,B_2,B_3,B_4)$, por rangos: de cada segmento cuenta solo cuántas letras hay de cada rango.

*Vectores.* Escribimos $L(X)$ para el vector $(L_t(X))_{t=1..9}$ y $\mathbf 1_c$ para el vector $([c<t])_{t=1..9}$. Sean

$$F_1=L(B_1)-L(T_1),\quad E_1=L(P_1)-\mathbf 1_{c_1}-F_1,\quad E_2=E_1+L(T_2)-L(B_2),$$

$$F_2=\mathbf 1_{c_2}-E_2,\quad F_3=F_2+L(B_3)-L(T_3),\quad E_3=L(P_2)-\mathbf 1_{c_3}-F_3.$$

Una cuenta directa da: (C1) dice $F_1\ge 0$; (C2) dice $E_1\ge 0$; (C3) dice $E_2\ge 0$; (C4) dice $F_2\ge 0$; (C5) dice $F_3\ge 0$; (C6) dice $E_3\ge 0$. Además $L(B_4)-L(T_4)=E_3$, porque $S$ e $Y$ tienen las mismas letras de rango menor que 9.

*Lectura.* Las seis condiciones miran solo los cortes y los vectores $L(B_i)-L(T_i)$. No miran el orden de las letras dentro de un segmento.

**Lema de cancelación.** Sean datos que cumplen (C1) a (C6). Supongamos que una letra de más $z$ de $B_i$ y una letra $w$ de $T_i$ tienen el mismo rango, para algún $i$. Entonces $S-z$ tiene continuación.

*Prueba.* Quitamos $z$ de $S$ y $w$ de la cadena. Los cortes siguen siendo las mismas tres letras, en el mismo orden. Los tamaños siguen: $|T_i|=|B_i|$. El vector $L(B_i)-L(T_i)$ no cambia. Entonces los seis vectores no cambian, y valen (C1) a (C6) para $S-z$. Si $w\ne z$, la cadena nueva tiene a $z$ y no a $w$. Vale salvo el nombre de esa letra: las condiciones miran solo los rangos. Por el Corolario N, $S-z$ tiene continuación. $\blacksquare$

*Vectores realizables.* Sea $\Delta$ un vector de nueve enteros. Ponemos $\Delta_0=\Delta_{10}=0$ y $\delta_r=\Delta_{r+1}-\Delta_r$, para $r=0,\dots,9$. $\Delta$ es *realizable* si $\delta_r\in\{0,1\}$ en los rangos especiales y $\delta_9\in\{0,-1\}$. Un $\Delta$ realizable define dos conjuntos sin rangos comunes: $B$ tiene $\max(\delta_r,0)$ letras de rango $r$, y $T$ tiene $\max(-\delta_r,0)$. Vale $L(B)-L(T)=\Delta$ y $|B|=|T|$. Recíprocamente, si $B$ no tiene letras de rango 9, $T$ no tiene especiales, $|B|=|T|$ y no comparten rangos, entonces $\Delta=L(B)-L(T)$ es realizable y los define.

*Candidatos.* Un *candidato* es una lista $(P_1,P_2;c_1,c_2,c_3;F_1,E_2,F_3)$, con $c_j$ rangos de 0 a 8 y con tres vectores de nueve enteros, tal que:

- los seis vectores $F_1,E_1,E_2,F_2,F_3,E_3$ de las fórmulas de arriba son $\ge 0$;
- los cuatro vectores $\Delta_1=F_1$, $\Delta_2=E_1-E_2$, $\Delta_3=F_3-F_2$ y $\Delta_4=E_3$ son realizables.

Los candidatos son finitos: $0\le F_1\le L(P_1)-\mathbf 1_{c_1}$, $0\le E_2\le\mathbf 1_{c_2}$ y $0\le F_3\le L(P_2)-\mathbf 1_{c_3}$. Cada candidato define $B_1,\dots,B_4$ y $T_1,\dots,T_4$ por sus $\Delta_i$. Su *estructura* es $(c_1,c_2,c_3;B_1,\dots,B_4)$.

*Un candidato define una estructura válida.* Sumamos las fórmulas: $\Delta_1+\Delta_2+\Delta_3+\Delta_4=L(P_1)+L(P_2)-\mathbf 1_{c_1}-\mathbf 1_{c_2}-\mathbf 1_{c_3}$. Sea $\delta^{(i)}_r$ el salto de $\Delta_i$ en el rango $r$. Miramos los saltos de los dos lados en cada rango $r\le 8$. Los cortes de rango $r$ más $\sum_i\delta^{(i)}_r$ valen 1 si $r$ es especial y 0 si no. En un rango especial, cada $\delta^{(i)}_r$ es 0 o 1: la especial sale una sola vez, en un corte o en un $B_i$, y en ningún $T_i$. En un rango de más, los cortes y los $B_i$ tienen tantas letras como los $T_i$. En $t=9$ la suma vale $2+2-3=1$: los $T_i$ tienen una sola letra de rango 9. Entonces la estructura tiene cada especial una vez. Los $T_i$ y las dos parejas tienen las letras de $S$ y la letra nueva. Vale $|T_i|=|B_i|$, porque $\Delta_{10}=0$. Por el Corolario N, toda palabra con esa estructura tiene continuación. El revisor señaló que faltaba esta cuenta.

*Orden de estructuras.* Una estructura es *menor o igual* que otra si tienen los mismos cortes y cada segmento de la primera está contenido en el de la segunda, por rangos.

**Lema del candidato mínimo.** Sea $S$ un caso mínimo sin parejas. Entonces, en algunos cortes, la estructura de $S$ es la de un candidato. Y ningún candidato tiene una estructura estrictamente menor.

*Prueba.* $S$ tiene continuación. El Corolario N da datos con (C1) a (C6). Por el Lema de cancelación, $B_i$ y $T_i$ no comparten rangos: si no, una reducción de $S$ tendría continuación. Entonces cada $L(B_i)-L(T_i)$ es realizable y define a $B_i$ y $T_i$. Esos vectores son $F_1$, $E_1-E_2$, $F_3-F_2$ y $E_3$. La lista $(P_1,P_2;c_1,c_2,c_3;F_1,E_2,F_3)$ es un candidato con la estructura de $S$.

Sea un candidato con los mismos cortes, con segmentos $B'_i\subseteq B_i$ y $T'_i$, y con algún $B'_i\ne B_i$. Puede tener el otro orden de parejas. Las dos estructuras son válidas: tienen cada especial una vez. Entonces las especiales están en los mismos segmentos, y cada $B_i\setminus B'_i$ tiene solo letras de más. Sea $T''_i=T'_i\cup(B_i\setminus B'_i)$. Vale $|T''_i|=|B_i|$ y $L(B_i)-L(T''_i)=L(B'_i)-L(T'_i)$. Los $T''_i$ tienen una sola letra nueva y las letras de más de $S$, porque el candidato menor es válido. Entonces los $B_i$ y los $T''_i$, con el orden de parejas del candidato menor, cumplen (C1) a (C6) para $S$. Sea $z$ una letra de más de algún $B_i\setminus B'_i$. Su rango está en $B_i$ y en $T''_i$. Por el Lema de cancelación, $S-z$ tiene continuación. $S$ no sería un caso mínimo. $\blacksquare$

**Teorema U₀ (asistido por cómputo).** Todo caso mínimo sin parejas tiene a lo sumo tres letras de más. Las palabras de rangos sin parejas que son casos mínimos son 72: 20, 8, 28 y 16, con cero, una, dos y tres letras de más. Las 20 sin letras de más están fuera del régimen. Las otras 52 están en el régimen: 26 con $a$ anterior a $b$ y 26 con $b$ anterior a $a$. Con $a$ anterior a $b$ son 4, 14 y 8.

*Prueba.* El programa [`cota_sin_parejas.cpp`](cota_sin_parejas.cpp) recorre todos los candidatos. Son 2 475 584, con 1 296 098 estructuras distintas. Las estructuras mínimas para el orden son 14 138. Tienen a lo sumo cinco letras de más. Por el Lema del candidato mínimo, todo caso mínimo sin parejas es una palabra con una de esas estructuras: los cortes en su lugar y cada segmento en algún orden. Esas palabras son 38 584. El programa decide cada una con una búsqueda directa: arma $Y$ bloque por bloque y comprueba (i) y (ii) en los nueve umbrales. Son casos mínimos 72 palabras. Ninguna tiene más de tres letras de más. $\blacksquare$

*Qué dice.* El teorema vale para toda palabra de rangos sin parejas, dentro y fuera del régimen. En el régimen con $a$ anterior a $b$ da los mismos 26 casos mínimos sin parejas que la tabla de la décima nota. Allí eran un dato hasta siete letras de más. Aquí son la lista completa.

*Qué no dice.* No trata los orígenes con parejas. Los casos mínimos conocidos con una pareja son 272. La Hipótesis U pide también esos. La Pregunta W pide los casos mínimos con una y con dos parejas.

*Controles.* La orden `cruce 5` recorre toda palabra sin parejas con hasta cinco letras de más: 10 614 624 palabras. Compara dos decisiones de «tiene continuación»: la búsqueda directa, y «en algún corte, la estructura es mayor o igual que una estructura mínima». Calcula además los casos mínimos con la búsqueda directa sola. El registro está en [`cota_sin_parejas.log`](cota_sin_parejas.log). Allí la marca «regimen» pide además $a$ anterior a $b$. El control de §11 comprueba las 72 palabras con la definición literal, con pesos.

## 9. Lo que queda

*Una cota efectiva con parejas en el origen.* La Proposición F no da $K$. El Teorema U₀ da la cota 3 sin parejas. La Hipótesis U pide $K=4$ con parejas. Tres caminos, sin hacer.

1. *Por esquemas.* Extiende el Teorema U₀. Tiene un primer paso, un dato y un hueco. *Primer paso.* Una pareja de $S$ en los lugares $j$ y $j+1$ quita el lugar $j$ de $\partial S$: ese lugar no pide nada. Supongamos $\mathrm{I}(j-1)$, $\mathrm{I}(j+1)$ y los lugares $j$ y $j+1$ de $Y$ sueltos. El Lema del puente I da $\mathrm{I}(j)$, para los dos órdenes de la pareja. Con $\mathrm{II}(j-1)$, $\mathrm{II}(j+1)$ y los lugares $j+1$ y $j+2$ sueltos, lo da el Lema del puente II. Entonces $S$ con la pareja partida tiene continuación, y $S$ no es un caso mínimo. El revisor confirmó este paso. *Dato.* [`explora_juntas_pareja.py`](explora_juntas_pareja.py) recorre los 272 casos mínimos con una pareja de la décima nota. Mira todas sus continuaciones y todas las asignaciones de modos. En todas, la pareja de $S$ queda alineada con una pareja de $Y$, con el mismo modo a los dos lados. Hay dos formas: los lugares $h_i$ y $h_i+1$ con modo I, o los lugares $h_i-1$ y $h_i$ con modo II. La pareja de $S$ nunca queda en un cambio de modo. En 258 casos alcanza un esquema de dos juntas: la pareja alineada y un hueco. En 14 hacen falta cuatro juntas. Nadie revisó este dato. *Hueco.* En una junta alineada, las condiciones no acotan el vector de diferencias. Las cuentas de §8 no dan allí una lista finita de candidatos. Falta acotar ese vector en un caso mínimo. Con esa cota, el método de §8 daría los casos mínimos con parejas.
2. *A mano, por tramos.* En un caso mínimo, la Proposición M separa las clases en cada tramo. Las juntas tienen diferencias de a lo sumo 2. El Corolario L prohíbe repetir un vector de diferencias. Falta acotar con eso el largo de cada tramo.
3. *Por autómata.* Es el camino de la décima nota, §7. Los lemas de emparejar son el primer paso hacia el ancho acotado. Falta probar el ancho acotado. Con él, «tiene continuación» sería un lenguaje regular. El Corolario L daría una cota: un caso mínimo no repite estado dentro de un tramo de bloques libres. Esa cota sería efectiva y muy grande. Para $K=4$ haría falta calcular los mínimos con el autómata.

*Para la Pregunta W.* La décima nota, §7, reduce W a un cómputo finito si vale U. Con la Proposición F, el cómputo es finito pero de tamaño desconocido: $c\le 14+K$. El Teorema U₀ no alcanza: W pide los casos mínimos con una y con dos parejas.

## 10. Qué no dice

- No prueba la Hipótesis U. No da ninguna cota para $K$ con parejas en el origen.
- No responde la Pregunta W. No descarta el cuadro.
- La Proposición N, el Corolario N y el Teorema U₀ piden el origen sin parejas.
- Los lemas tratan un paso. No dicen nada de cadenas de dos pasos.
- No extrapola. Con parejas en el origen, los datos de la décima nota llegan a siete letras de más.

## 11. Programas y controles

- [`control_forma_normal.py`](control_forma_normal.py). Sortea orígenes con pesos, con y sin parejas, de 5 a 8 letras. Las dos parejas del destino son dos pares disjuntos cualesquiera. Recorre todas las continuaciones con la definición literal. Comprueba los lemas del puente, los de emparejar y sus corolarios en dos sentidos. En el sentido *pesos*, los modos piden el orden de Gale literal. En el sentido *rangos*, los modos piden los nueve umbrales de borde. Comprueba además el Lema del lazo, la Proposición N y el Corolario N. La orden `minimos` lee una lista de casos mínimos de un registro. Comprueba que cada uno tiene continuación y que ninguna reducción la tiene. Comprueba la Proposición M y el Corolario L en todas sus continuaciones.
- [`control_forma_normal.log`](control_forma_normal.log). Registro de cinco corridas.
- [`cota_sin_parejas.cpp`](cota_sin_parejas.cpp). Programa del Teorema U₀. Recorre los candidatos, calcula las estructuras mínimas y decide cada palabra con una búsqueda directa. La orden `cruce K` compara con la búsqueda directa en toda palabra sin parejas con hasta $K$ letras de más.
- [`cota_sin_parejas.log`](cota_sin_parejas.log). Registro de la orden `cruce 5`. Lista los 72 casos mínimos.
- [`explora_juntas_pareja.py`](explora_juntas_pareja.py) y [`explora_juntas_pareja.log`](explora_juntas_pareja.log). Exploración de §9, con los 272 casos mínimos con una pareja. No prueba nada.

| Corrida del control | Orígenes | Continuaciones | Fallas |
|---|---|---|---|
| semilla 1, 200 casos, hasta 7 letras | 200 | 10 600 | 0 |
| semilla 2, 3000 casos, hasta 7 letras | 3000 | 151 156 | 0 |
| semilla 3, 300 casos, hasta 8 letras | 300 | 63 608 | 0 |
| `minimos`, los 298 de la décima nota | 298 | 4096 | 0 |
| `minimos`, los 72 del Teorema U₀ | 72 | 352 | 0 |

| Cruce del Teorema U₀ | Palabras sin parejas | Con continuación | Diferencias | Casos mínimos |
|---|---|---|---|---|
| 0 letras de más | 24 | 20 | 0 | 20 |
| 1 | 600 | 508 | 0 | 8 |
| 2 | 9000 | 7756 | 0 | 28 |
| 3 | 105 000 | 92 092 | 0 | 16 |
| 4 | 1 050 000 | 936 176 | 0 | 0 |
| 5 | 9 450 000 | 8 551 064 | 0 | 0 |

*Qué cubre.* Los lemas del puente, los de emparejar y sus corolarios se comprueban con pesos y por rangos. El Lema del lazo se comprueba con una letra y con dos o más. La Proposición N y el Corolario N se comprueban con pesos. En las corridas `minimos`, ninguna de las 736 y las 112 reducciones tiene continuación. En el cruce, la columna «Diferencias» compara la decisión por estructuras mínimas con la búsqueda directa. La columna «Casos mínimos» sale de la búsqueda directa sola.

*Un control débil.* En las corridas `minimos`, la hipótesis de (M2) se cumple 176 y 72 veces, y la de (M3) 120 veces y ninguna. Esos controles prueban poco. (M2) y (M3) se apoyan en la prueba a mano y en los controles de los corolarios E-I y E-II.

*Qué no cubre.* El control por sorteo no pasa de ocho letras. La Proposición F no tiene control: es una prueba de existencia. El cruce del Teorema U₀ llega a cinco letras de más. Con seis o más, el teorema depende de sus dos lemas y de la lista de candidatos del programa.

## 12. Revisión

Un revisor independiente leyó §1 a §10. No leyó los programas ni los registros del autor. Rehízo las pruebas y escribió sus programas desde el texto. Su informe está en [REVISION_FORMA_NORMAL.md](REVISION_FORMA_NORMAL.md). Sus programas y registros están en [revision_forma_normal](revision_forma_normal/).

- *Veredicto.* Los enunciados de §1 a §8 son correctos. Sus programas no dieron fallas. Las cifras del Teorema U₀ coinciden con las suyas, una por una.
- *Hallazgos.* Ninguno grave, uno medio y nueve menores. El medio: faltaba probar que un candidato define una estructura válida. Esta versión agrega esa cuenta en §8. Los menores son de redacción y de alcance. Esta versión los corrige.
- *Qué rehízo.* Los lemas de §2 a §5: exhaustivo con 5 y 6 letras, y por muestras con 7 y 8. El Corolario N en 1 164 600 palabras de rangos. Los candidatos de §8, las estructuras mínimas y los 72 casos mínimos. La fuerza bruta sin parejas con hasta cinco letras de más.
- *Qué no cubrió.* §11 y esta sección. El dato de exploración de §9. Los renglones nuevos del Alcance y del Resumen. Los textos agregados después de su informe. Orígenes de más de ocho letras. La Proposición F tiene veredicto de lectura: no admite control.
- *Datos del revisor.* Con $k\le 4$, ningún caso mínimo tiene dos parejas o más, sin tope de parejas. Con $1\le k\le 4$, todo caso mínimo está en el régimen, en una de sus dos orientaciones. Nadie revisó esos datos.
