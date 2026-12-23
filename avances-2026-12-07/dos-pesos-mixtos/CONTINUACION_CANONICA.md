# La continuación canónica: dos criterios para el caso de dos parejas

*23 de diciembre de 2026. Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.*

Esta nota sigue a [La pareja liviana: un caso mínimo tiene a lo sumo dos parejas](PAREJA_LIVIANA.md). Usa su marco y sus lemas. Trata el caso que esa nota deja: un origen con dos parejas, en dos esquemas.

*Alcance del título.* La nota prueba a mano dos criterios para partir una pareja. Con ellos achica el caso que queda. No lo cierra. No prueba la Hipótesis U. No responde la Pregunta W.

## Resumen

- **Lema M (§2; a mano).** Sea $Q$ una pareja de $S$ en los lugares $p-1$ y $p$. Si valen tres condiciones sobre $S$, hay una continuación *canónica*: las letras sueltas van de la más pesada a la más liviana, $\{e,f\}$ va sobre $Q$ y $\{a,b\}$ va antes de las letras de rango 0 del final. Entonces toda pareja de $S$ distinta de $Q$ es partible.
- **Lema M′ (§3; a mano).** Es el inverso.
- **Lema A (§4; a mano).** Sea $Y$ una continuación con $\{a,b\}$ en el segundo hueco. Sea $Q$ una pareja de $S$ en $p-1$ y $p$, con $h_1+2\le p\le h_2$. Si vale el modo II en $[h_1,p-2]$ y vale una cuenta, la pareja $\{a,b\}$ pasa a los lugares $p$ y $p+1$. Entonces toda pareja de $S$ anterior a $Q$ es partible.
- **Proposición R (§5; a mano).** En el caso que queda, un origen sin parejas partibles cumple tres condiciones: falla la cuenta (M1), falla la cuenta (A2) y las dos letras de la pareja central tienen rango menor que el de la letra suelta del corte.
- **Datos (§6).** Un programa comprueba los Lemas M y A. Cuenta qué criterios valen en el caso que queda.
- **Lo que queda (§7).** El caso con las tres condiciones de la Proposición R. El revisor aporta un dato: el Lema A no falla sin su cuenta, con hasta cuatro letras de más. Si vale siempre, cierra el caso.

## 1. Marco

Las definiciones son las de la [decimocuarta nota](PAREJA_LIVIANA.md), §1, y las de la [decimotercera](VARIAS_PAREJAS.md), §3 a §5.

*Vectores.* Para una letra $y$, $\mathbf 1_y$ es el vector con $(\mathbf 1_y)_t=[\operatorname{rango}(y)<t]$, con $t=1,\dots,9$. Para un conjunto $X$, $L(X)$ es la suma de los $\mathbf 1_y$ de sus letras. Vale $L(\{a,b\})_t=[1<t]+[3<t]$ y $L(\{e,f\})_t=[5<t]+[7<t]$. Las desigualdades entre vectores valen en cada $t$.

*Letras sueltas.* Las letras sueltas de un destino son las letras de más de $S$ y la letra $g$. Son $k+1=N-3$. Las escribimos $\lambda_1,\dots,\lambda_{k+1}$, de la más pesada a la más liviana. Vale $\lambda_1=g$.

*Las más pesadas.* Sea $W^*_n$ el conjunto $\{\lambda_1,\dots,\lambda_n\}$. Sea $W$ un conjunto de $n$ letras sueltas. Entonces
$$L(W^*_n)\le L(W).\tag{2}$$
En efecto, sea $n_t$ la cantidad de letras sueltas de rango al menos $t$. Entonces $L_t(W^*_n)=\max(0,n-n_t)$. $W$ tiene a lo sumo $n_t$ letras de rango al menos $t$: $L_t(W)\ge n-n_t$.

*Lo que usamos.* De la decimocuarta nota: la cuenta (1), el hecho simple de §1, el Paso 1 del Lema L, el Lema C′ y el Lema L′. De las notas anteriores: los Lemas del puente, el Lema de la pareja interior, el Lema de inversión y el Corolario R.

## 2. El Lema M

Sea $Q$ una pareja de $S$ en los lugares $p-1$ y $p$. Sea $W^*=W^*_{p-2}$.

**Lema M.** Supongamos tres cosas.

- (M0) $S$ tiene una letra de rango al menos 1 después del lugar $p$.
- (M1) $L(W^*)\le L(S_{p-2})$.
- (M2) $L(W^*)+L(\{e,f\})\le L(S_p)$.

Entonces $S$ tiene continuación. Toda pareja de $S$ distinta de $Q$ es partible.

*Nota.* El lema no pide una continuación de $S$: la construye. Por (M0), $p\le N-1$: $W^*$ está bien definido. El revisor observó que (M0) sale de (M2) cuando $p\le N-1$. La dejamos: la prueba la usa de entrada.

*Prueba.*

*Definiciones.* Son las del Lema L. Sea $D$ el último bloque de $S$ que tiene una letra de rango al menos 1. Por (M0), $D$ es posterior a $Q$. Sea $\ell$ la cantidad de letras de $S$ posteriores a $D$. Todas tienen rango 0. Sea $c=N-\ell$: es el último lugar de $D$. Vale $c\ge p+1$. Si $D$ es una pareja, $c\ge p+2$.

Si $D$ es una letra suelta, $S^\circ=S$. Si $D$ es una pareja, $S^\circ$ es $S$ con $D$ partida, con una letra de rango al menos 1 en el segundo lugar. Sea $\beta$ la letra del lugar $c$ de $S^\circ$. Su rango es al menos 1. Los lugares $c-1$ y $c$ están en $\partial S^\circ$.

*Las letras de rango 0.* Las $\ell$ letras finales de $S$ son letras de más. Entonces hay al menos $\ell$ letras sueltas de rango 0, y $\ell\le k$. Las $\ell$ letras sueltas más livianas tienen rango 0.

*El destino $Y^C$.*

- Los lugares $1,\dots,p-2$ tienen $\lambda_1,\dots,\lambda_{p-2}$.
- Los lugares $p-1$ y $p$ tienen la pareja $\{e,f\}$.
- Los lugares $p+1,\dots,c-1$ tienen $\lambda_{p-1},\dots,\lambda_{c-3}$.
- Los lugares $c$ y $c+1$ tienen la pareja $\{a,b\}$.
- Los lugares $c+2,\dots,N+1$ tienen $\lambda_{c-2},\dots,\lambda_{k+1}$. Son $k+1-(c-3)=\ell$ letras. Tienen rango 0.

$Y^C$ es un destino. Sus huecos son $p-1$ y $c$, con $c\ge p+1$.

*$Y^C$ continúa a $S^\circ$.*

- *Vale $\mathrm{I}(p-2)$.* Es (M1): $Y^C_{p-2}=W^*$ y $S^\circ_{p-2}=S_{p-2}$.
- *Vale $\mathrm{I}(p)$.* Es (M2): $Y^C_p=W^*\cup\{e,f\}$ y $S^\circ_p=S_p$.
- *Vale $\mathrm{I}(c-1)$.* $Y^C_{c-1}$ tiene todas las letras de $Y^C$, salvo $a$, $b$ y $\ell$ letras de rango 0. Tiene a $g$, que no cuenta. $S^\circ_{c-1}$ tiene todas las letras de $S$, salvo $\beta$ y $\ell$ letras de rango 0. Entonces $L(S^\circ_{c-1})-L(Y^C_{c-1})=L(\{a,b\})-\mathbf 1_\beta\ge 0$, por la cuenta (1).
- *Vale $\mathrm{I}(n)$ para $0\le n\le p-2$ y para $p\le n\le c-1$.* Vale $\mathrm{I}(0)$. Los lugares $1,\dots,p-2$ y $p+1,\dots,c-1$ de $Y^C$ son de letras sueltas. Ya están de la más pesada a la más liviana. Son dos usos del Lema del puente I, para $S^\circ$ e $Y^C$. Un puente de un solo lugar no hace nada: pasa con $p=2$ y con $c=p+1$.
- *Vale $\mathrm{II}(m)$ para $c\le m\le N$.* A $Y^C_{m+1}$ y a $S^\circ_m$ les faltan $N-m$ letras de rango 0. Entonces $L(Y^C_{m+1})=L(S^\circ_m)$.

Sea $m\in\partial S^\circ$ con $1\le m\le N-1$. El lugar $p-1$ no está en $\partial S^\circ$. Si $m\le p-2$ o $p\le m\le c-1$: vale $\mathrm{I}(m)$, y $m\in\partial Y^C$ porque $m\ne p-1$ y $m\ne c$. Si $m\ge c$: vale $\mathrm{II}(m)$, y $m+1\in\partial Y^C$. Entonces $Y^C$ continúa a $S^\circ$. Por el hecho simple, continúa a $S$.

*Las parejas.* Sea $Q'$ una pareja de $S$ distinta de $Q$, en los lugares $j$ y $j+1$.

- *$j+1\le p-2$.* Valen $\mathrm{I}(j-1)$ e $\mathrm{I}(j+1)$ para $S^\circ$ e $Y^C$. Los lugares $j$ y $j+1$ de $Y^C$ son de letras sueltas. Por el Lema de la pareja interior, caso (a), $S^\circ$ con $Q'$ partida tiene continuación. Esa continuación sirve a $S$ con $Q'$ partida.
- *$Q'$ posterior a $Q$ y anterior a $D$.* Vale $p\le j-1$ y $j+1\le c-1$. Los lugares $j$ y $j+1$ de $Y^C$ están entre $p+1$ y $c-1$: son de letras sueltas. Vale el caso (a), igual.
- *$Q'=D$.* $S^\circ$ es $S$ con $Q'$ partida, y tiene la continuación $Y^C$.
- *$Q'$ posterior a $D$.* Vale $j\ge c+1$. Valen $\mathrm{II}(j-1)$ e $\mathrm{II}(j+1)$. Los lugares $j+1$ y $j+2$ de $Y^C$ son posteriores a $c+1$: son de letras sueltas. Vale el caso (b). $\blacksquare$

*Lectura de (M1).* Sea $t$ un umbral. La cuenta (M1) falla en $t$ si $n_t<$ la cantidad de letras de $S_{p-2}$ de rango al menos $t$. Las letras de más de $S_{p-2}$ están contadas en $n_t$, y $g$ también. Entonces (M1) falla en $t$ si y solo si
$$\#\{\text{especiales de rango}\ge t\text{ en }S_{p-2}\}\ \ge\ 2+\#\{\text{letras de más de rango}\ge t\text{ posteriores al lugar }p-2\}.$$
La cuenta (M1) falla solo si $S_{p-2}$ tiene dos letras especiales o más.

## 3. El Lema M′

Sea $Q$ una pareja de $S$ en los lugares $q$ y $q+1$. Sea $T$ el conjunto de las letras de $S$ posteriores a $Q$. Son $\tau=N-q-1$. Sea $W^*=W^*_\tau$. Con (M0′), $q\ge 2$ y $\tau\le N-3$: $W^*$ está bien definido.

**Lema M′.** Supongamos tres cosas.

- (M0′) $S$ tiene una letra de rango al menos 1 antes de $Q$.
- (M1′) $L(W^*)\le L(T)$.
- (M2′) $L(W^*)+L(\{e,f\})\le L(T)+L(Q)$.

Entonces $S$ tiene continuación. Toda pareja de $S$ distinta de $Q$ es partible.

*Prueba.* En $S^R$, la pareja $Q$ ocupa los lugares $N-q$ y $N-q+1$. Sea $p=N-q+1$. Entonces $p-2=\tau$, $S^R_{p-2}=T$ y $S^R_p=T\cup Q$. Las letras sueltas son las mismas. Las tres hipótesis son (M0), (M1) y (M2) para $S^R$. Por el Lema M, $S^R$ tiene continuación y toda pareja distinta de $Q$ es partible en $S^R$. Por el Lema de inversión y el Corolario R, lo mismo vale en $S$. $\blacksquare$

## 4. El Lema A

Sea $Y$ una continuación de $S$, con $\{a,b\}$ en el segundo hueco. Sea $Q$ una pareja de $S$ en los lugares $p-1$ y $p$, con $h_1+2\le p\le h_2$. Sea $E=L(Y_{p-1})-L(S_{p-2})$.

**Lema A.** Supongamos dos cosas.

- (A1) El modo II sirve a todo lugar de $[h_1,p-2]$ que pide.
- (A2) $E+L(\{a,b\})\ge L(Q)$.

Entonces toda pareja de $S$ en lugares $j$ y $j+1$, con $j+1\le p-2$, es partible.

*Nota.* El lugar $p-2$ pide: está en $\partial S$ y $p-2\ge h_1\ge 1$. Por (A1) vale $\mathrm{II}(p-2)$: $E\ge 0$.

*Prueba.*

*El destino $Y^\#$.* Los lugares $1,\dots,p-1$ son los de $Y$. Los lugares $p$ y $p+1$ tienen la pareja $\{a,b\}$. Los lugares $p+2,\dots,N+1$ tienen las demás letras de $Y$ posteriores a $p-1$, de la más liviana a la más pesada. Son letras sueltas: la pareja $\{e,f\}$ está en $Y_{p-1}$, porque $h_1+1\le p-1$. $Y^\#$ es un destino, con huecos $h_1$ y $p$.

*$Y^\#$ continúa a $S$.* Sea $m$ un lugar que pide.

- *$m\le p-2$.* $m$ usaba $Y_m$ o $Y_{m+1}$, con $m+1\le p-1$. Esos conjuntos no cambiaron. La frontera de $Y^\#$ hasta $p-1$ es la de $Y$: solo excluye a $h_1$.
- *$m=p-1$.* No pide: no está en $\partial S$.
- *$m\ge p$.* Vale $\mathrm{II}(p)$: $L(Y^\#_{p+1})=L(Y_{p-1})+L(\{a,b\})\ge L(S_{p-2})+L(Q)=L(S_p)$, por (A2). Vale $\mathrm{II}(N)$: $Y^\#_{N+1}$ tiene todas las letras. Los lugares $p+2,\dots,N+1$ de $Y^\#$ son de letras sueltas, de la más liviana a la más pesada. Por el Lema del puente II, vale $\mathrm{II}(m)$. Con $p=N$ el puente tiene un solo lugar y no hace nada. Vale $m+1\in\partial Y^\#$, porque $m+1\ge p+1$.

*Cambio de parejas.* En $Y^\#$, la pareja $\{a,b\}$ está en el segundo hueco, que es $p$. Los lugares de $[h_1+1,p-1]$ que piden están en $[h_1+1,p-2]$. El modo II los sirve en $Y$, por (A1). Los sirve en $Y^\#$, con los mismos conjuntos. Por el Lema C′, el destino con las parejas cambiadas continúa a $S$. Tiene a $\{a,b\}$ en el primer hueco $h_1$ y a $\{e,f\}$ en el segundo hueco $p$. El modo II sigue sirviendo a $p-2$.

*La pareja.* Sea $x=p-2$. Vale $x\in\partial S$, $h_1\le x\le p-2$ y $\mathrm{II}(x)$. Por el Lema L′, toda pareja de $S$ en $j$ y $j+1$ con $j+1\le p-2$ es partible. $\blacksquare$

*Lectura de (A2).* Con $E\ge 0$, la cuenta (A2) vale en todo $t\ge 4$. Falla si y solo si vale una de tres cosas: $E_1$ es menor que la cantidad de letras de $Q$ de rango 0; $E_2=0$ y las dos letras de $Q$ tienen rango a lo sumo 1; $E_3=0$ y las dos letras de $Q$ tienen rango a lo sumo 2.

## 5. El caso que queda

Es el de la decimocuarta nota, §7. $Y^*$ es una forma de $S$ con esquema KP.K1.H o AII.K1.H. La pareja $\{e,f\}$ está en el primer hueco y $\{a,b\}$ en el segundo. $S$ tiene dos parejas: $Q_1$, alineada con el primer hueco, y la central $Q_c$, en los lugares $p-1$ y $p$. Vale el modo II en $[b_1,p-2]$ y el modo I en $[p,a_2]$. Sea $x$ la letra de $Y^*$ del lugar $p$: es la letra suelta del corte. Sea $E=L(Y^*_{p-1})-L(S_{p-2})$.

**Proposición R.** Si $S$ no tiene parejas partibles, valen estas tres condiciones.

- (R1) Falla (M1) para $Q_c$: hay $t$ con $L_t(W^*_{p-2})>L_t(S_{p-2})$.
- (R2) Falla (A2) para $Q_c$: hay $t$ con $E_t+[1<t]+[3<t]<L_t(Q_c)$.
- (R3) Las dos letras de $Q_c$ tienen rango menor que el de $x$.

*Prueba.*

*(R1).* Usamos el Lema M con $Q=Q_c$. Vale $p\in\partial S$, $h_1+1\le p\le h_2-1$ y $\mathrm{I}(p)$. Por el Paso 1 del Lema L, $S$ tiene una letra de rango al menos 1 después de $p$: vale (M0). $Y^*_p$ tiene a $e$, a $f$ y un conjunto $W$ de $p-2$ letras sueltas. Por (2) y por $\mathrm{I}(p)$: $L(W^*)+L(\{e,f\})\le L(Y^*_p)\le L(S_p)$. Vale (M2). Si valiera (M1), la pareja $Q_1$ sería partible.

*(R2).* Usamos el Lema A con $Y=Y^*$ y $Q=Q_c$. Vale $h_1+2\le p\le h_2-1$. Los lugares de $\partial S$ en $[h_1,p-2]$ están en $[b_1,p-2]$: el modo II los sirve. Vale (A1). La pareja $Q_1$ termina en $b_1\le p-2$. Si valiera (A2), $Q_1$ sería partible.

*(R3).* Es la cuenta del centro K1 de la decimotercera nota, §8. Si una letra de $Q_c$ tuviera rango mayor o igual que el de $x$, $Q_c$ sería partible. $\blacksquare$

*Lectura.* Por (R2) y la lectura de (A2): $Q_c$ tiene una letra de rango 0, o sus dos letras tienen rango a lo sumo 2. Por (R1) y la lectura de (M1): $S_{p-2}$ tiene dos letras especiales o más. Las letras de más pesadas posteriores a $p-2$ son pocas.

*La cuenta K1 completa.* La cuenta de (R3) tiene una forma más fuerte. $Q_c$ es partible con la misma $Y^*$ si y solo si una letra $u'$ de $Q_c$ cumple $E\le\mathbf 1_{u'}$ o $E+\mathbf 1_x\ge\mathbf 1_{u'}$. La letra $u'$ va primero. La primera cuenta es $\mathrm{I}(p-1)$ y la segunda es $\mathrm{II}(p-1)$, para $S$ con $Q_c$ partida. Los lugares $p-1$ y $p$ están en $\partial Y^*$: vale $h_1+1\le p-1$ y $p\le h_2-1$. Los demás lugares usan los mismos conjuntos.

## 6. Datos

El programa [`control_continuacion_canonica.cpp`](control_continuacion_canonica.cpp) recorre orígenes por rangos. Decide «partible» con una búsqueda directa: no usa los lemas.

- *Lema M.* Para cada origen y cada pareja con (M0), (M1) y (M2): arma $Y^C$. Comprueba que continúa a $S$ y a $S^\circ$. Comprueba que toda otra pareja es partible.
- *Lema A.* Para cada continuación con $\{a,b\}$ en el segundo hueco y cada pareja con (A1) y (A2): arma $Y^\#$. Comprueba que continúa a $S$. Comprueba que toda pareja anterior es partible.
- *Situaciones R.* Son las del caso que queda, con una condición más débil que la forma. $S$ tiene dos parejas. $\{a,b\}$ está en el segundo hueco. Una pareja está alineada con el primer hueco. La otra ocupa $p-1$ y $p$, con $b_1\le p-2$ y $p\le h_2-1$. Valen $\mathrm{II}(p-2)$ e $\mathrm{I}(p)$. Toda forma del caso que queda da una situación R. Una situación R no pide (A1): es más débil que una forma.

*Recorrido completo.* Todos los orígenes con hasta cuatro letras de más.

| Letras de más | Casos del Lema M | Casos del Lema A | Fallas | Situaciones R | Escapan |
|---|---|---|---|---|---|
| 0 | 20 | 8 | 0 | 0 | 0 |
| 1 | 1 000 | 1 338 | 0 | 80 | 0 |
| 2 | 28 434 | 119 781 | 0 | 13 217 | 0 |
| 3 | 597 494 | 8 387 387 | 0 | 1 009 917 | 28 |
| 4 | 10 377 162 | 513 759 724 | 0 | 55 852 737 | 6 111 |

Ningún destino armado falla. Ninguna pareja que un lema da por partible deja de serlo. En toda situación R vale (M2), como dice la prueba de (R1).

*Criterios.* Una situación *escapa* si fallan cuatro criterios: (M1), (A2), la partición de la pareja central con la misma $Y$ y la partición de la pareja alineada con la misma $Y$. Con cuatro letras de más escapan 6 111 situaciones de 55 852 737. Vale (M1) en 43 722 279. Vale (A2) en 48 082 452. Vale (M1) o (A2) en 54 085 702.

*(M1) o (A2) alcanza.* Es una observación del revisor. Sea una situación R. Valen (M0) y (M2), como en la prueba de (R1). Si falla $\mathrm{II}(b_1)$: el modo I sirve a $b_1$, y $b_1=h_1+1$. Por el Lema L con $x=b_1$, la pareja central es partible. Si vale $\mathrm{II}(b_1)$: el puente II de $b_1$ a $p-2$ reordena los lugares $b_1+2,\dots,p-1$. No cambia $Y_{p-1}$ como conjunto, ni $E$, ni $x$. Da (A1). Entonces, con (M1) o con (A2), una pareja de $S$ es partible. La cuenta (A2) sola no es el Lema A: con cuatro letras de más, (A1) falla en 5 376 445 de las situaciones con (A2). Esa cifra es del revisor.

*En las que escapan.* Las dos parejas son partibles en los ejemplos impresos. Con hasta cuatro letras de más, todo origen con dos parejas y con continuación tiene una pareja partible: es el dato de la decimotercera nota, §7.

*Al azar.* Con cinco letras de más: 20 000 casos, 12 994 868 casos del Lema A. Con seis: 4 000 casos, 12 091 015 casos del Lema A. No hay fallas. Con cinco escapan 26 situaciones de 192 631.

Los registros están en [`continuacion_canonica.log`](continuacion_canonica.log).

*Un ejemplo que escapa.* Va por rangos, con tres letras de más. $S=1,\{2,5\},\{0,0\},3,7$. $Y=0,0,\{5,7\},9,2,\{1,3\}$. Es una forma AII.K1.H con $\{a,b\}$ en el segundo hueco. Vale $p=5$ y $x=9$. Fallan (M1), (A2) y la cuenta K1 completa. Ninguna pareja se parte con esa $Y$. Las dos parejas son partibles. El destino $Y'=\{1,3\},9,\{5,7\},2,0,0$ continúa a $S$, y a $S$ con $\{2,5\}$ partida en el orden $2,5$. $Y'$ es una forma H.K1.AI con $\{a,b\}$ en el primer hueco. Su pareja central es $\{2,5\}$. Allí la pareja central se parte con la misma $Y'$: vale la primera cuenta, con $u'=2$.

*Lectura del ejemplo.* Los dos esquemas que quedan y sus inversos no se separan. Un origen puede tener formas de los dos tipos. Un criterio puede fallar en una forma y valer en otra.

## 7. Lo que queda

*El enunciado que falta.* Es el mismo de la decimocuarta nota, §7: todo origen con exactamente dos parejas y con continuación tiene una pareja partible.

*Lo que falta probar.* Por la Proposición R, alcanza el caso con (R1), (R2) y (R3). Hay que probar que alguna pareja es partible. El revisor contó las formas con las tres condiciones: 74, 8 002 y 473 765, con dos, tres y cuatro letras de más. No todas las situaciones que escapan en §6 son de ese caso: en 543 de las 6 111 falla $\mathrm{II}(b_1)$, y el Lema L parte la pareja central.

*Un dato del revisor: el Lema A sin (A2).* Con (A1) y sin (A2), la conclusión del Lema A no falló nunca. Son 24 516 186 parejas, con hasta cuatro letras de más. Es un dato, no una prueba. La pregunta es: ¿vale el Lema A sin (A2)? Si vale, la pareja $Q_1$ es partible en el caso que queda, y el caso se cierra.

*Qué parejas importan en esa pregunta.* Sea $Q'$ una pareja en $j$ y $j+1$, con $j-1\ge h_1$ y $j+1\le p-2$. Por (A1) valen $\mathrm{II}(j-1)$ e $\mathrm{II}(j+1)$. Los lugares $j+1$ y $j+2$ de $Y$ están entre $h_1+2$ y $p-1$: son de letras sueltas. Por el Lema de la pareja interior, caso (b), $Q'$ es partible. Entonces la pregunta solo toca a la pareja alineada con el primer hueco y a las parejas anteriores.

*Un camino.* El ejemplo de §6 lo sugiere. Con (R1), (R2) y (R3), buscar una forma del esquema inverso, con $\{a,b\}$ en el primer hueco. El Lema M′ y el inverso del Lema A son candidatos. Esta nota no enuncia el inverso del Lema A.

*Para la Pregunta W.* No cambia.

## 8. Qué no dice

- No prueba que un caso mínimo tenga a lo sumo una pareja.
- No prueba la Hipótesis U. No responde la Pregunta W. No descarta el cuadro.
- Los cuatro criterios de §6 no cubren todas las situaciones R: §6 da un ejemplo.
- Los datos de §6 son finitos. No son una prueba.
- No hay prueba general de la conjetura de Stanley ni de la Conjetura A.

## 9. Programas

- [`control_continuacion_canonica.cpp`](control_continuacion_canonica.cpp). Orden `exh K [PARTE PARTES]`: todos los orígenes con $K$ letras de más. Orden `azar K CASOS SEMILLA NMIN`: orígenes al azar con `NMIN` parejas o más.
- [`suma_pareja_liviana.py`](suma_pareja_liviana.py). Es el de la decimocuarta nota. Suma los registros de las partes de una corrida.
- [`continuacion_canonica.log`](continuacion_canonica.log). Registros de las corridas.

## 10. Revisión

[Revisión independiente](REVISION_CONTINUACION_CANONICA.md) de Claude Opus 5.6, con programas propios en [revision_continuacion_canonica](revision_continuacion_canonica/). El revisor rehízo las pruebas desde el texto. No usó el programa del autor. Al final comparó sus cifras con el registro.

- *Veredicto.* Las pruebas de los Lemas M, M′ y A y de la Proposición R son correctas. No halló huecos ni contraejemplos. El ejemplo de §6 es correcto. Dio un hallazgo medio y ocho menores. Ninguno toca una prueba.
- *Por cómputo.* Recorrido completo hasta cuatro letras de más, para los tres lemas. Con cinco: uno de cada 40 orígenes para M y M′, y 360 000 orígenes al azar. Con seis: 50 000 orígenes al azar. No halló fallas.
- *Proposición R.* (M0), (M2) y (A1) valen en todas las formas del caso que queda, con hasta cuatro letras de más.
- *Control del control.* Sin (M1), sin (M2) o sin (A1), su programa halla fallas. Sin (A2) no halla ninguna.
- *Comparación.* Sus cifras coinciden con el registro del autor: casos de M y de A, situaciones R y todas las filas de la tabla de criterios.
- *Qué no cubrió.* Un recorrido completo con cinco letras de más o más. El enunciado que falta. Las pruebas de las notas anteriores. Los esquemas inversos, recorridos aparte.

*Hallazgos aplicados.* Son nueve.

1. Medio. La situación R no pide (A1), y (A2) sola no es el Lema A. §6 lo dice ahora, con la observación del revisor: (M1) o (A2) alcanza. §7 dice cuántas situaciones que escapan no son del caso que queda.
2. §8 habla de los cuatro criterios de §6.
3. (R3) dice «rango menor».
4. La nota del Lema M dice que (M0) sale de (M2).
5. Las pruebas dicen que un puente de un solo lugar no hace nada.
6. §3 dice por qué $W^*_\tau$ está bien definido.
7. El Resumen del Lema A copia la condición sobre $p$.
8. La cuenta K1 completa dice que $p-1$ y $p$ están en $\partial Y^*$.
9. Los comentarios del programa usan los nombres (A1) y (A2) de la nota.

*Cambios que el revisor no vio.* El autor completó §6 durante la revisión; el revisor leyó esa versión. Después de la revisión, el autor aplicó los nueve hallazgos y escribió esta sección. Agregó en §7 el dato del revisor y el párrafo «Qué parejas importan en esa pregunta»: ese párrafo no tiene revisión.

Ningún humano revisó este texto.
