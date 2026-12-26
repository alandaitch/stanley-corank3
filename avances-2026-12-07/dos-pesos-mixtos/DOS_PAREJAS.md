# Dos parejas en el origen: siempre hay una pareja partible

*23 de diciembre de 2026. Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.*

Esta nota sigue a [La continuación canónica: dos criterios para el caso de dos parejas](CONTINUACION_CANONICA.md). Usa su marco y sus lemas. Cierra el caso que esa nota deja abierto.

*Alcance del título.* La nota da una prueba a mano del enunciado que faltaba: todo origen con exactamente dos parejas y con continuación tiene una pareja partible. La prueba se apoya en las notas décima a decimoquinta. Toda esa cadena tiene revisión de una IA y ninguna revisión humana. El resultado es una **candidata**: pide auditoría. La nota no responde la Pregunta W. No prueba la conjetura de Stanley ni la Conjetura A.

## Resumen

- **Lema S (§2; a mano).** Las condiciones (M1) y (M2) del Lema M tienen una forma simple. Son cuentas de letras de $S$ por rango.
- **Lema Id (§3; a mano).** Si en $S$ las letras $a$ y $b$ están antes que $e$ y $f$, o al revés, un destino sirve todos los lugares. Entonces toda pareja de $S$ es partible.
- **Lema A⁺ (§4; a mano).** En una forma del caso que queda, valen (M0′) y (M2′) para la pareja central. El Lema A de la nota anterior sale del Lema M′.
- **Teorema D (§5; a mano).** Todo origen con exactamente dos parejas y con continuación tiene una pareja partible.
- **Corolarios (§6; candidatos).** Ningún caso mínimo tiene dos parejas o más. Con la duodécima nota, vale la Hipótesis U con $K=4$.
- **Datos (§7).** Un programa sigue los pasos de la prueba en cada forma. El recorrido es completo hasta cuatro letras de más. No hay fallas.

## 1. Marco

Las definiciones son las de la [decimoquinta nota](CONTINUACION_CANONICA.md), §1, y las de la [decimocuarta](PAREJA_LIVIANA.md), §1.

*Vectores.* $\mathbf 1_y$ tiene $(\mathbf 1_y)_t=[\operatorname{rango}(y)<t]$, con $t=1,\dots,9$. $L(X)$ es la suma de los $\mathbf 1_y$ de las letras de $X$. Para una letra de rango 0, $\mathbf 1_0=(1,\dots,1)$. $L_1(X)$ cuenta las letras de rango 0 de $X$. Vale $L(Y)=L(S)$: la letra $g$ no cuenta.

*Cuentas por arriba.* $s_t(X)$ es la cantidad de letras de $X$ de rango al menos $t$. $\varepsilon_t$ es la cantidad de letras especiales de rango al menos $t$:
$$(\varepsilon_1,\dots,\varepsilon_9)=(4,3,3,2,2,1,1,0,0).$$
$n_t$ es la cantidad de letras sueltas de rango al menos $t$. Las letras sueltas son las letras de más y $g$. Entonces $n_t=s_t(S)-\varepsilon_t+1$.

*Lo que usamos.* De la decimoquinta nota: la desigualdad (2), los Lemas M y M′, la prueba de (R1) y la cuenta K1 completa. De la decimocuarta: la cuenta (1), el hecho simple, el Teorema L. De la [decimotercera](VARIAS_PAREJAS.md): las formas y la inversión de esquemas. De la [duodécima](UNA_PAREJA.md): el Lema de inversión y el Corolario R. De la [undécima](FORMA_NORMAL.md): los Lemas del puente.

## 2. El Lema S: las condiciones en forma simple

Sea $Q$ una pareja de $S$ en los lugares $p-1$ y $p$. Sea $A=S_{p-2}$. Sea $B$ el conjunto de las letras de $S$ posteriores a $p$.

**Lema S.** Supongamos $p\le N-1$ en los puntos 1 y 2, y $p\ge 3$ en los puntos 3 y 4. Así $W^*_{p-2}$ y $W^*_{N-p}$ están definidos: hay $N-3$ letras sueltas. Las condiciones (M0) y (M0′) dan esas cotas.

1. (M1) falla en $t$ si y solo si $s_t(Q\cup B)\le\varepsilon_t-2$. Solo puede fallar con $t\le 5$.
2. Con (M0), vale (M2) si y solo si $S_p$ tiene una letra de rango a lo sumo 5 y dos letras de rango a lo sumo 7.
3. (M1′) falla en $t$ si y solo si $s_t(A\cup Q)\le\varepsilon_t-2$.
4. Con (M0′), vale (M2′) si y solo si $Q\cup B$ tiene una letra de rango a lo sumo 5 y dos letras de rango a lo sumo 7.

*Prueba.*

*Punto 1.* Vale $L_t(W^*_{p-2})=\max(0,p-2-n_t)$ y $L_t(A)=p-2-s_t(A)$. Entonces (M1) falla en $t$ si y solo si $n_t<s_t(A)$. Vale $n_t=s_t(A)+s_t(Q\cup B)-\varepsilon_t+1$. La condición es $s_t(Q\cup B)+1<\varepsilon_t$. Pide $\varepsilon_t\ge 2$: $t\le 5$.

*Punto 2.* (M2) en $t$ dice $\max(0,p-2-n_t)+L_t(\{e,f\})\le p-s_t(S_p)$. Son dos desigualdades.

- *La primera:* $p-2-n_t+L_t(\{e,f\})\le p-s_t(S_p)$. Con $n_t=s_t(S_p)+s_t(B)-\varepsilon_t+1$, dice $s_t(B)\ge\varepsilon_t+L_t(\{e,f\})-3$. La suma $\varepsilon_t+L_t(\{e,f\})$ vale 4 con $t=1$, 3 con $t=2,3$ y 2 con $t\ge 4$. La desigualdad pide $s_1(B)\ge 1$ y nada más. Es (M0).
- *La segunda:* $L_t(\{e,f\})\le L_t(S_p)$. Con $t\le 5$ no pide nada. Con $t=6$ pide una letra de rango a lo sumo 5 en $S_p$. Con $t=7$ pide menos. Con $t=8$ pide dos letras de rango a lo sumo 7. Con $t=9$ pide dos letras: vale, porque $p\ge 2$.

*Puntos 3 y 4.* Son los puntos 1 y 2 para $S^R$, como en la prueba del Lema M′. $\blacksquare$

## 3. El Lema Id

Escribimos $S$ como una sucesión de letras $s_1,\dots,s_N$. Cada pareja se escribe en un orden.

**Lema Id.** Supongamos que en la sucesión $a$ y $b$ están antes que $e$ y $f$, o $e$ y $f$ están antes que $a$ y $b$. Entonces hay un destino que sirve todo lugar $m$ con $1\le m\le N-1$. El origen con esa sucesión y sin parejas tiene continuación.

*Consecuencia.* Sea $S$ un origen. Supongamos que la hipótesis vale con cada orden de las letras de sus parejas. Entonces $S$ tiene continuación y toda pareja de $S$ es partible. Es el hecho simple: una continuación del origen sin parejas continúa a todo origen con la misma sucesión.

*Prueba.* Sean $\alpha<\alpha'$ los lugares de $a$ y $b$, en algún orden. Sean $\epsilon<\epsilon'$ los de $e$ y $f$. Supongamos $\alpha'<\epsilon$. El otro caso es igual, con los papeles cambiados.

*El destino.*

- Los lugares $1,\dots,\alpha-1$ tienen $s_1,\dots,s_{\alpha-1}$.
- Los lugares $\alpha$ y $\alpha+1$ tienen la pareja $\{a,b\}$.
- Los lugares $\alpha+2,\dots,\epsilon-1$ tienen las letras $s_{\alpha+1},\dots,s_{\epsilon-1}$, sin $s_{\alpha'}$, en ese orden.
- Los lugares $\epsilon$ y $\epsilon+1$ tienen la pareja $\{e,f\}$.
- Los lugares $\epsilon+2,\dots,N$ tienen las letras $s_{\epsilon+1},\dots,s_N$, sin $s_{\epsilon'}$, en ese orden.
- El lugar $N+1$ tiene $g$.

Los huecos son $\alpha$ y $\epsilon$.

*Los prefijos.* Si $m\le\alpha-1$, o $\alpha'\le m\le\epsilon-1$, o $m\ge\epsilon'$: $Y_m=S_m$. Si $\alpha+1\le m\le\alpha'$: $Y_m=S_{m-1}\cup\{s_{\alpha'}\}$. Si $\epsilon+1\le m\le\epsilon'$: $Y_m=S_{m-1}\cup\{s_{\epsilon'}\}$.

*Los lugares.* Sea $1\le m\le N-1$.

- *$m\le\alpha-1$, o $\alpha'\le m\le\epsilon-1$, o $m\ge\epsilon'$.* Vale $m\ne\alpha$ y $m\ne\epsilon$: $m\in\partial Y$. Vale $L(Y_m)=L(S_m)$. Sirve el modo I.
- *$\alpha\le m\le\alpha'-1$.* Vale $\alpha+1\le m+1\le\alpha'<\epsilon$: $m+1\in\partial Y$. Vale $Y_{m+1}=S_m\cup\{s_{\alpha'}\}$: $L(Y_{m+1})\ge L(S_m)$. Sirve el modo II.
- *$\epsilon\le m\le\epsilon'-1$.* Igual, con $s_{\epsilon'}$. $\blacksquare$

## 4. El Lema A⁺

Sea $Y$ un destino. Sea $Q$ una pareja de $S$ en los lugares $p-1$ y $p$. Sea $T$ el conjunto de las letras de $S$ posteriores a $p$. Son $\tau=N-p$.

**Lema A⁺.** Supongamos tres cosas: $e$ y $f$ están en $Y_{p-1}$; $a$ y $b$ no están en $Y_{p-1}$; vale $L(Y_{p-1})\ge L(S_{p-2})$. Entonces valen (M0′) y (M2′) para $Q$. Si además vale (M1′), toda pareja de $S$ distinta de $Q$ es partible.

*Prueba.*

*(M2′).* Sea $W$ el conjunto de las letras sueltas de $Y$ posteriores al lugar $p-1$. Son $N+1-(p-1)-2=\tau$. Las demás letras posteriores son $a$ y $b$. Por la hipótesis y por $L(Y)=L(S)$:
$$L(W)+L(\{a,b\})=L(Y)-L(Y_{p-1})\le L(S)-L(S_{p-2})=L(Q)+L(T).$$
Por la desigualdad (2), $L(W^*_\tau)\le L(W)$. Vale $L(\{e,f\})\le L(\{a,b\})$. Entonces $L(W^*_\tau)+L(\{e,f\})\le L(Q)+L(T)$.

*(M0′).* En $t=1$, la hipótesis dice: $Y_{p-1}$ tiene tantas letras de rango 0 como $S_{p-2}$, o más. $Y_{p-1}$ tiene $p-1$ letras, con $e$ y $f$: tiene a lo sumo $p-3$ de rango 0. $S_{p-2}$ tiene $p-2$ letras. Una no tiene rango 0.

*La conclusión.* Es el Lema M′. $\blacksquare$

*El Lema A.* En el Lema A de la nota anterior valen esas tres hipótesis. Su cuenta (A2) equivale a $L(W)\le L(T)$. Esa desigualdad da (M1′), por (2). Entonces el Lema A sale del Lema M′, con una conclusión más fuerte.

## 5. El Teorema D

**Teorema D.** Todo origen con exactamente dos parejas y con continuación tiene una pareja partible.

*Prueba.* Sea $S$ un origen con exactamente dos parejas, con continuación y sin parejas partibles. Buscamos una contradicción.

*Reducción.* $S$ tiene una forma. Por el Teorema L, su esquema es KP.K1.H o AII.K1.H con $\{a,b\}$ en el segundo hueco, o es H.K1.KP o H.K1.AI con $\{a,b\}$ en el primero. En el segundo caso, $S^R$ tiene una forma del primer caso, por la inversión de esquemas. $S^R$ no tiene parejas partibles. Si una pareja de $S^R$ fuera partible, el Lema de inversión daría una continuación de $S$ con la pareja correspondiente partida. Entonces alcanza el primer caso.

*Notación.* Es la de la decimoquinta nota, §5. $Y^*$ es la forma. $\{e,f\}$ está en el hueco $h_1$ y $\{a,b\}$ en el hueco $h_2$. $Q_1$ está alineada con el primer hueco: ocupa $h_1-1$ y $h_1$, o $h_1$ y $h_1+1$. Termina en $b_1$. $Q_c$ ocupa $p-1$ y $p$, con $b_1\le p-2$ y $p\le h_2-1$. El modo II sirve a todo lugar de $[b_1,p-2]$ que pide. El modo I sirve a $p$. Sea $A=S_{p-2}$. Sea $T$ el conjunto de las letras posteriores a $p$, con $\tau=N-p$. Sea $x$ la letra de $Y^*$ del lugar $p$.

*Paso 1: fallan (M1) y (M1′) de $Q_c$.* Valen (M0) y (M2): es la prueba de (R1). Los lugares $h_1$ y $h_1+1$ están en $Y^*_{p-1}$, porque $b_1\le p-2$. Los lugares $h_2$ y $h_2+1$ no. El lugar $p-2$ pide y el modo II lo sirve: $L(Y^*_{p-1})\ge L(S_{p-2})$. Por el Lema A⁺, valen (M0′) y (M2′). Si valiera (M1), el Lema M haría partible a $Q_1$. Si valiera (M1′), lo haría el Lema M′.

*Paso 2: $Q_c=\{0,0\}$, y vale (α) o (β).*

- (α) Las letras de $A$ de rango al menos 1 son dos, y son especiales.
- (β) Las letras de $T$ de rango al menos 1 son dos, y son especiales.

Por el Lema S hay $t$ y $t'$, con $t,t'\le 5$, tales que
$$s_t(Q_c\cup T)\le\varepsilon_t-2,\qquad s_{t'}(A\cup Q_c)\le\varepsilon_{t'}-2.$$
Por la primera, $Q_c\cup T$ tiene a lo sumo $\varepsilon_t-2$ especiales de rango al menos $t$. Entonces $A$ tiene al menos dos. Por la segunda, $T$ tiene al menos dos especiales de rango al menos $t'$. Si $t\ge 2$ y $t'\ge 2$, hay cuatro especiales de rango al menos 2. Solo hay tres. Entonces $t=1$ o $t'=1$.

Si $t'=1$: $A\cup Q_c$ tiene a lo sumo dos letras de rango al menos 1. $A$ tiene dos especiales. Entonces vale (α) y $Q_c=\{0,0\}$. Si $t=1$: igual, con $T$. Vale (β) y $Q_c=\{0,0\}$.

*Paso 3: en (α), $Q_c$ es partible.* Sean $y$, $y'$ las dos especiales de $A$. $A$ tiene $p-4$ letras de rango 0. Sea $E=L(Y^*_{p-1})-L(A)$. Vale $E\ge 0$. En $t=1$: $Y^*_{p-1}$ tiene al menos $p-4$ letras de rango 0. $Y^*_{p-1}$ tiene a $e$, a $f$ y $p-3$ letras sueltas. Entonces sus sueltas son $p-4$ letras de rango 0 y una letra más, $z$. Vale
$$E=L(\{e,f\})+\mathbf 1_z-\mathbf 1_y-\mathbf 1_{y'}.$$
Vale $E_t\le 1$ en todo $t$. Con $t\le 5$: $L_t(\{e,f\})=0$. Con $t=6,7$: $L_t(\{e,f\})=1$, y una de $y$, $y'$ tiene rango a lo sumo 5. Con $t=8,9$: $L_t(\{e,f\})=2$, y las dos tienen rango menor que $t$.

Entonces $L(Y^*_{p-1})\le L(A)+\mathbf 1_0$. Sea $S'$ el origen $S$ con $Q_c$ partida. El lugar $p-1$ está en $\partial Y^*$, porque $h_1+1\le p-1\le h_2-2$. El modo I sirve al lugar $p-1$ de $S'$. Coincide con la primera cuenta de la cuenta K1 completa; acá se comprueba en el lugar. Los demás lugares usan los mismos conjuntos. $Y^*$ continúa a $S'$. Contradicción.

*Paso 4: en (β), si las especiales de $T$ son $a$ y $b$, o son $e$ y $f$.* Las otras dos especiales están en $A$. Las letras de $A$ están antes que las de $T$, con cualquier orden en las parejas. Por el Lema Id, toda pareja de $S$ es partible. Contradicción.

*Paso 5: en (β), con una especial de cada pareja en $T$.* $T$ tiene $\tau-2$ letras de rango 0, una letra $y\in\{a,b\}$ y una letra $y'\in\{e,f\}$. Sea $\bar y$ la otra letra de $\{a,b\}$ y $\bar y'$ la otra de $\{e,f\}$. Están en $A$.

*La cuenta.* El modo I sirve a $p$: $L(Y^*_p)\le L(S_p)$. Sea $F=L(S_p)-L(Y^*_p)$. Por $L(Y^*)=L(S)$, $F=L(Y^*\setminus Y^*_p)-L(T)\ge 0$. Las letras de $Y^*$ posteriores a $p$ son $a$, $b$ y $\tau-1$ sueltas. En $t=1$: al menos $\tau-2$ de esas sueltas tienen rango 0. Son $\tau-2$ letras de rango 0 y una letra más, $z'$. Entonces
$$F=L(\{a,b\})+\mathbf 1_{z'}-\mathbf 1_y-\mathbf 1_{y'}=\mathbf 1_{\bar y}+\mathbf 1_{z'}-\mathbf 1_{y'}.$$
Vale $L(Y^*_p)=L(A)+2\cdot\mathbf 1_0-F$ y $L(Y^*_{p-1})=L(A)+2\cdot\mathbf 1_0-F-\mathbf 1_x$.

*Si $z'$ tiene rango 0.* Vale $F_t=1+[\operatorname{rango}(\bar y)<t]-[\operatorname{rango}(y')<t]\ge 1$, porque $\bar y$ es más liviana que $y'$. Entonces $L(Y^*_{p-1})\le L(A)+\mathbf 1_0$. Como en el Paso 3, $Q_c$ es partible.

*Si el rango de $z'$ es mayor que el de $y'$.* Incluye $z'=g$. Vale $F_t\le[\operatorname{rango}(\bar y)<t]\le 1$. Entonces $L(Y^*_p)\ge L(A)+\mathbf 1_0$. Sea $S'$ el origen $S$ con $Q_c$ partida. El lugar $p$ está en $\partial Y^*$. El modo II sirve al lugar $p-1$ de $S'$. Coincide con la segunda cuenta de la cuenta K1 completa; acá se comprueba en el lugar. $Y^*$ continúa a $S'$. $Q_c$ es partible.

*Lo que queda.* El rango de $z'$ no es el de $y'$: uno es par o 9, y el otro es 5 o 7. Entonces $z'$ tiene rango entre 2 y el rango de $y'$ menos 1. Es una letra de más de $S$. Las letras de más de $T$ y de $Q_c$ tienen rango 0. Entonces $z'$ está en $A$. $A$ tiene a $\bar y$, a $\bar y'$ y a $z'$.

Por el Paso 1, $s_{t'}(A)\le\varepsilon_{t'}-2$ para algún $t'\le 5$. Con $t'=1$ no: $s_1(A)\ge 3$. Con $t'=4,5$ no: $\bar y'$ tiene rango al menos 5. Entonces $t'$ es 2 o 3, y $s_{t'}(A)\le 1$. $\bar y'$ cuenta. Ninguna otra letra de $A$ tiene rango al menos $t'$. $z'$ tiene rango al menos 2: $t'=3$ y $z'$ tiene rango 2. $\bar y$ tiene rango menor que 3: $\bar y=a$ e $y=b$. Queda el caso (δ):

- $T$ tiene letras de rango 0, a $b$ y a $y'\in\{e,f\}$.
- $A$ tiene letras de rango 0, letras de rango 2, a $a$ y a $\bar y'$.
- $z'$ tiene rango 2.

*Paso 6: en (δ), si $Q_1$ o una letra de $A$ posterior a $Q_1$ tiene rango al menos 1.* Usamos el Lema M con $Q=Q_1$. Sea $p_1$ el segundo lugar de $Q_1$. Vale $p_1\le p-2$.

- *(M0).* $b$ está después de $p_1$.
- *(M2).* Por el Lema S. $S_{p_1}$ está en $A$ y tiene dos letras o más. Todas tienen rango a lo sumo 7. A lo sumo una tiene rango 7.
- *(M1).* Por el Lema S. Sea $X$ el conjunto de las letras de $S$ desde el lugar $p_1-1$. $X$ tiene a $b$ y a $y'$: $s_t(X)\ge 2$ con $t=2,3$, y $s_t(X)\ge 1$ con $t=4,5$. $X$ tiene además una letra de rango al menos 1, de $Q_1$ o posterior en $A$: $s_1(X)\ge 3$. En todo $t\le 5$, $s_t(X)\ge\varepsilon_t-1$.

Por el Lema M, $Q_c$ es partible. Contradicción.

*Paso 7: en (δ), si $Q_1=\{0,0\}$ y las letras de $A$ posteriores a $Q_1$ tienen rango 0.*

*$Q_1$ ocupa $h_1-1$ y $h_1$.* Supongamos que ocupa $h_1$ y $h_1+1$. Entonces $b_1=h_1+1$ y el modo II lo sirve: $L_1(Y^*_{h_1+2})\ge L_1(S_{h_1-1})+2$. El lugar $h_1$ no está en $\partial Y^*$. Si $h_1\ge 2$, el modo I sirve a $h_1-1$: $L_1(Y^*_{h_1-1})\le L_1(S_{h_1-1})$. Si $h_1=1$, los dos lados valen 0. $Y^*_{h_1+2}$ tiene a $Y^*_{h_1-1}$, a $e$, a $f$ y una letra más: $L_1(Y^*_{h_1+2})\le L_1(S_{h_1-1})+1$. Contradicción.

*El modo II sirve a $h_1-2$.* Vale $b_1=h_1$ y el modo II lo sirve: $L_1(Y^*_{h_1-1})\ge L_1(S_{h_1-2})+2$. Entonces $L_1(Y^*_{h_1-2})\ge L_1(S_{h_1-2})+1$: no vale $\mathrm{I}(h_1-2)$. Vale $h_1\ge 5$: $a$, $\bar y'$ y $z'$ están antes de $Q_1$. El lugar $h_1-2$ pide, y lo sirve el modo II.

*El modo II sirve a todo lugar que pide, hasta $p-2$.* Vale $\mathrm{II}(0)$ y vale $\mathrm{II}(h_1-2)$. Los lugares $2,\dots,h_1-1$ de $Y^*$ son de letras sueltas. Las ordenamos de la más liviana a la más pesada. Por el Lema del puente II, vale $\mathrm{II}(n)$ con $0\le n\le h_1-2$. Los conjuntos $Y^*_m$ con $m\ge h_1-1$ no cambian: las cuentas de los pasos anteriores siguen. El lugar $h_1-1$ no pide. Los lugares de $[h_1,p-2]$ ya estaban servidos por el modo II. Desde acá, $Y^*$ es el destino con ese orden.

*La letra $g$.* Las letras de $Y^*$ posteriores a $p$ son $a$, $b$, $z'$ y letras de rango 0. Entonces $g$ está en $Y^*_p$. Más aún, $g$ está en el lugar $p$: por $\mathrm{II}(p-2)$ en $t=3$, las letras sueltas de $Y^*_{p-1}$ tienen rango menor que 3. La prueba no lo usa.

*El destino $Y'$.* Sea $c$ el último lugar de $S$ con una letra de rango al menos 1. Es de $T$, y $c\ge p+2$. Sea $\ell=N-c$.

- Los lugares $1,\dots,p$ son los de $Y^*$, con $z'$ en el lugar de $g$.
- El lugar $p+1$ tiene $g$. Los lugares $p+2,\dots,c-1$ tienen letras de rango 0.
- Los lugares $c$ y $c+1$ tienen la pareja $\{a,b\}$.
- Los lugares $c+2,\dots,N+1$ tienen $\ell$ letras de rango 0.

Las letras son las de $Y^*$. Los huecos son $h_1$ y $c$.

*$Y'$ continúa a $S'$, el origen $S$ con $Q_c$ partida.*

- *$m\le p-2$.* El modo II servía a $m$ en $Y^*$. $Y'_{m+1}$ es $Y^*_{m+1}$, o lo es con $z'$ en lugar de $g$: $L(Y'_{m+1})\ge L(Y^*_{m+1})$. La frontera hasta $p-1$ no cambia.
- *$m=p-1$.* Las letras de $Y'$ posteriores a $p$ son $g$, $a$, $b$ y $\tau-2$ letras de rango 0. Entonces $L(Y'_p)=L(S_p)-L(\{a,b\})+\mathbf 1_b+\mathbf 1_{y'}=L(A)+2\cdot\mathbf 1_0-\mathbf 1_a+\mathbf 1_{y'}$. Vale $\mathbf 1_a\le\mathbf 1_0$: $L(Y'_p)\ge L(A)+\mathbf 1_0$. El lugar $p$ está en $\partial Y'$. Sirve el modo II.
- *$m=p$.* $L(Y'_p)=L(S_p)-\mathbf 1_a+\mathbf 1_{y'}\le L(S_p)$. Sirve el modo I.
- *$p<m\le c-1$.* Vale $\mathrm{I}(c-1)$, por la cuenta (1), como en el Lema M. Los lugares $p+1,\dots,c-1$ de $Y'$ son de letras sueltas, de la más pesada a la más liviana. Por el Lema del puente I, vale $\mathrm{I}(m)$.
- *$m\ge c$.* A $Y'_{m+1}$ y a $S_m$ les faltan $N-m$ letras de rango 0. Vale $\mathrm{II}(m)$.

Entonces $Q_c$ es partible. Contradicción. $\blacksquare$

*Observación, del revisor.* El Paso 4 es correcto y no hace falta. Si $T$ tiene a $a$ y $b$, $A$ tiene a $e$ y $f$: la falla de (M1′) pide $t'=1$, y vale (α). Si $T$ tiene a $e$ y $f$, las letras de $A$ tienen rango menor que 5: eso contradice $\mathrm{II}(p-2)$ en $t=5$. Entonces el Teorema D no necesita el Lema Id.

## 6. Corolarios

Son candidatos, como el Teorema D.

**Corolario D1.** Todo origen con dos parejas o más y con continuación tiene una pareja partible. Ningún caso mínimo tiene dos parejas o más.

*Prueba.* Con tres parejas o más, es el Corolario L de la decimocuarta nota. Con dos, es el Teorema D. Un caso mínimo tiene continuación y no tiene parejas partibles. $\blacksquare$

**Corolario D2.** Vale la Hipótesis U con $K=4$: todo caso mínimo tiene a lo sumo cuatro letras de más.

*Prueba.* Un caso mínimo tiene a lo sumo una pareja. El Corolario U₀₁ de la duodécima nota da $k\le 4$ para esos. $\blacksquare$

*De qué depende.* El Teorema D usa los lemas de esta nota, los Lemas M y M′ con la prueba de (R1), el Teorema L con el Paso 1 del Lema L, la Proposición G, el Lema de inversión con el Corolario R y los Lemas del puente. El Teorema L usa el Teorema P, la lista de esquemas, la inversión de esquemas, el Lema T, el Lema de la pareja interior y los Lemas L, L′, C y C′. El Corolario D2 usa además los Teoremas U₀ y U₁ con sus lemas. Esos dos teoremas son asistidos por cómputo. Cada nota tiene una revisión independiente de una IA. Ninguna tiene revisión humana.

## 7. Datos

El programa [`control_dos_parejas.cpp`](control_dos_parejas.cpp) recorre orígenes con exactamente dos parejas y con continuación. Decide «partible» con una búsqueda directa.

- *Lema S.* Compara las formas simples con las directas, para cada pareja con (M0) o con (M0′).
- *Lema Id.* Arma el destino y lo prueba contra el origen sin parejas.
- *Teorema D.* Toma cada continuación con $\{a,b\}$ en el segundo hueco y cada elección de $Q_c$ con las hipótesis de la Notación. Sigue los pasos 1 a 7. En cada paso comprueba lo que la prueba afirma: la pareja partible, la cuenta, o el destino armado.
- *Teorema D, directo.* En cada origen busca una pareja partible. Cuenta los orígenes sin ninguna.

*Recorrido completo.* Todos los orígenes con hasta cuatro letras de más.

| Letras de más | Orígenes | Lema S: comparaciones | Lema Id: casos | Formas | Fallas |
|---|---|---|---|---|---|
| 0 | 4 | 8 | 0 | 0 | 0 |
| 1 | 300 | 792 | 40 | 80 | 0 |
| 2 | 10 436 | 30 888 | 2 240 | 12 703 | 0 |
| 3 | 226 932 | 714 904 | 58 000 | 933 510 | 0 |
| 4 | 3 687 796 | 12 092 208 | 1 027 000 | 49 763 332 | 0 |

«Orígenes» cuenta los que tienen exactamente dos parejas y continuación. «Formas» cuenta las del caso que queda.

*Teorema D, directo.* Ningún origen de la tabla queda sin pareja partible. Tampoco en las corridas que siguen.

*Los pasos, con cuatro letras de más.* De 49 763 332 formas: 40 026 916 salen en el Paso 1 con (M1); 9 722 676, en el Paso 1 con (M1′); 9 792, en el Paso 3; 3 462, en el Paso 5; 486, en el Paso 6. Los Pasos 4 y 7 no aparecen.

*El Paso 7.* Pide cuatro letras de rango 0 y una de rango 2. Para verlo, el programa recorre la familia con letras de más de rangos 0 y 2, y con una pareja $\{0,0\}$ en $S$.

| Letras de más | Orígenes | Formas | Paso 3 | Paso 5 | Paso 6 | Paso 7 | Fallas |
|---|---|---|---|---|---|---|---|
| 5 | 132 720 | 1 295 994 | 81 512 | 32 164 | 4 960 | 24 | 0 |
| 6 | 739 200 | 14 335 264 | 639 060 | 235 710 | 39 230 | 468 | 0 |

En cada caso del Paso 7 el programa arma $Y'$ y comprueba que continúa a $S$ con $Q_c$ partida.

*El Paso 4.* El programa no lo cuenta en ninguna corrida: mira antes el Paso 3. La hipótesis del Paso 4 aparece siempre junto con (α). La observación de §5 dice por qué. El Lema Id se comprueba aparte, en todo origen con dos parejas donde vale su hipótesis.

*Al azar.* Con cinco letras de más: 2 486 orígenes y 167 925 formas. Con seis: 247 orígenes y 38 519 formas. No hay fallas.

*Lo que el programa no comprueba.* No comprueba el Teorema L ni la reducción por inversión. Toma las formas por sus propiedades, las de la Notación de §5.

Los registros están en [`dos_parejas.log`](dos_parejas.log).

## 8. Qué no dice

- El Teorema D y sus corolarios son candidatos. No tienen revisión humana.
- No responde la Pregunta W. No descarta el cuadro.
- Los datos de §7 son finitos. No son una prueba.
- No hay prueba general de la conjetura de Stanley ni de la Conjetura A.

## 9. Programas

- [`control_dos_parejas.cpp`](control_dos_parejas.cpp). Orden `exh K [PARTE PARTES]`: todos los orígenes con $K$ letras de más. Orden `fam K [PARTE PARTES]`: letras de más de rangos 0 y 2. Orden `azar K CASOS SEMILLA NMIN`: orígenes al azar. Con la variable de entorno `SOLO00`, mira solo orígenes con una pareja $\{0,0\}$.
- [`suma_pareja_liviana.py`](suma_pareja_liviana.py). Suma los registros de las partes de una corrida.
- [`dos_parejas.log`](dos_parejas.log). Registros de las corridas.

*Corrección de un programa anterior.* En [`control_continuacion_canonica.cpp`](control_continuacion_canonica.cpp), la función `M1` leía un lugar fuera del vector cuando $p=N$. Ese caso se descarta después, por (M0). El programa corregido da las mismas cifras con tres letras de más. Los resultados de la decimoquinta nota no cambian.

## 10. Revisión

La revisión es de Claude Opus 5.6, otra instancia de IA. Está en [REVISION_DOS_PAREJAS.md](REVISION_DOS_PAREJAS.md), con sus programas en [revision_dos_parejas](revision_dos_parejas/). El revisor no leyó el programa de esta nota. Rehízo la construcción desde el texto.

- *Veredicto.* La prueba del Teorema D está completa, dadas las notas anteriores. No halló huecos ni contraejemplos.
- *Hallazgos.* Seis menores. Ninguno toca la prueba. Están aplicados. Uno: el Lema S pide $p\le N-1$ o $p\ge 3$. Dos: el Paso 4 no hace falta; está la observación de §5. Tres: en el Paso 7, $g$ está en el lugar $p$. Cuatro: en el Paso 7 vale $h_1\ge 5$. Cinco: en el Paso 5, $z'$ puede ser $g$, y su rango no es el de $y'$. Seis: las listas de dependencias de §5 y §6.
- *Qué rehízo a mano.* Los Lemas S, Id y A⁺, la reducción, la Notación, los siete pasos y los corolarios.
- *Qué rehízo por cómputo.* El Teorema D directo, completo hasta cinco letras de más. Con cinco hay 49 291 852 orígenes con dos parejas y con continuación: todos tienen una pareja partible. Los pasos, forma por forma, completos hasta cinco letras de más: 2 218 255 645 situaciones con cinco. La familia de rangos 0 y 2, completa con seis y por muestra con siete: el Paso 7 aparece 24, 468 y 613 veces. Los Lemas S e Id, completos hasta cuatro letras de más y al azar de cinco a ocho. No hay fallas.
- *Comparación.* Sus cifras coinciden con el registro de esta nota: orígenes, formas y pasos. El Paso 5 coincide al descontar las formas de (α).
- *Qué no cubrió.* Las pruebas de las notas anteriores: leyó los enunciados y no rehízo las pruebas. Los Teoremas U₀ y U₁. El Teorema L por cómputo. Un recorrido completo con seis letras de más. La Pregunta W.

*Auditoría de la cadena.* Otra instancia de IA auditó las juntas entre las notas décima a decimosexta. Su informe es [AUDITORIA_HIPOTESIS_U.md](AUDITORIA_HIPOTESIS_U.md), con programas en [auditoria_hipotesis_u](auditoria_hipotesis_u/).

- *Veredicto.* No halló huecos en las juntas. No hay circularidad. Cada cita dice lo que la prueba necesita.
- *Hallazgos.* Seis menores. Dos son de esta nota y están aplicados: la frase de la Reducción sobre la inversa y la lista «De qué depende». Los otros son de notas anteriores: el argumento de la décima nota, §7, está comprimido; la inversión de esquemas de la decimotercera no tiene prueba escrita; la cuenta K1 de la decimotercera, §8, tampoco; hay nombres repetidos entre notas.
- *Cómputo.* Con programas propios halló 616 casos mínimos con hasta cuatro letras de más. Ninguno tiene dos parejas. Con cinco y con seis letras de más no halló ninguno. Todo origen con dos parejas o más y con continuación tiene una pareja partible, con hasta cinco letras de más: son 75 331 852.
- *Qué no cubrió.* Las pruebas largas de las notas undécima y duodécima. Los programas de U₀ y U₁. Con siete letras de más o más, el Corolario D2 depende de esos teoremas.

*Lo que la revisión y la auditoría no cambian.* El Teorema D y la Hipótesis U siguen como candidatos. Ningún humano revisó la cadena.
