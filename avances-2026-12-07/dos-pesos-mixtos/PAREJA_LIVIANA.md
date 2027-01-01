# La pareja liviana: un caso mínimo tiene a lo sumo dos parejas

*23 de diciembre de 2026. Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.*

Esta nota sigue a [Varias parejas en el origen: un caso mínimo tiene a lo sumo tres](VARIAS_PAREJAS.md). Usa su marco, sus tramos y su lista de esquemas. Trata un paso abstracto, con un destino de dos parejas y la letra nueva suelta. El origen tiene cualquier cantidad de parejas.

*Alcance del título.* La nota prueba a mano que un origen con continuación y sin parejas partibles tiene a lo sumo dos parejas. Con dos parejas deja dos esquemas, salvo inversión. No prueba que no haya casos mínimos con dos parejas: eso es un dato hasta cuatro letras de más. No prueba la Hipótesis U. No responde la Pregunta W. No descarta el cuadro.

## Resumen

- **Lema L (§2; a mano).** Sea $\{a,b\}$ la pareja del segundo hueco del destino. Sea $x$ un lugar entre las dos parejas del destino, servido por el modo I. Entonces toda pareja del origen posterior a $x$ es partible.
- **Lema L′ (§3; a mano).** Es el inverso. Sea $\{a,b\}$ la pareja del primer hueco. Sea $x$ un lugar entre las dos parejas, servido por el modo II. Entonces toda pareja del origen anterior a $x$ es partible.
- **Lemas C y C′ (§4; a mano).** Si entre las dos parejas del destino vale un solo modo, las dos parejas se cambian de lugar: la pesada primero con el modo I, la liviana primero con el modo II.
- **Teorema L (§5; a mano).** Sea $S$ un origen con continuación y sin parejas partibles. Entonces $S$ tiene a lo sumo dos parejas. Si tiene dos, cada forma de $S$ tiene el esquema KP.K1.H o AII.K1.H con $\{a,b\}$ en el segundo hueco, o el esquema H.K1.KP o H.K1.AI con $\{a,b\}$ en el primer hueco.
- **Corolario L (§5).** Un origen con tres parejas o más y con continuación tiene una pareja partible. Un caso mínimo tiene a lo sumo dos parejas.
- **Datos (§6).** Un programa comprueba los cuatro lemas con hasta cuatro letras de más. Comprueba los pasos de la prueba del teorema con una elección de modos por continuación. El revisor los comprobó con todas las elecciones, con hasta tres letras de más.
- **Lo que queda (§7).** Dos esquemas con dos parejas, salvo inversión. Si en ellos hay siempre una pareja partible, vale la Hipótesis U con $K=4$.

## 1. Marco

Las definiciones son las de la [decimotercera nota](VARIAS_PAREJAS.md), §1 y §3 a §5. Repetimos lo que usamos.

*Cuentas.* $L_t(X)$ es la cantidad de letras de $X$ de rango menor que $t$, con $t=1,\dots,9$. $\mathrm{I}(m)$ dice $L_t(Y_m)\le L_t(S_m)$ para todo $t$. $\mathrm{II}(m)$ dice $L_t(Y_{m+1})\ge L_t(S_m)$ para todo $t$. La letra nueva $g$ tiene rango 9: no cuenta en ningún $L_t$. $S$ e $Y$ tienen las mismas letras, salvo $g$. Entonces $L_t(S)=L_t(Y)$.

*Rangos.* Las letras $a$, $b$, $e$ y $f$ tienen rangos 1, 3, 5 y 7. Las letras de más tienen rangos 0, 2, 4, 6 y 8. En $Y$, las letras sueltas son las letras de más y $g$. Las letras de rango 0 son letras de más: en $Y$ son sueltas.

*La pareja liviana.* Es $\{a,b\}$. Para una letra $\beta$ de rango al menos 1 vale, para todo $t$:

$$[\operatorname{rango}(\beta)<t]\ \le\ [1<t]+[3<t].\tag{1}$$

En efecto, $[\operatorname{rango}(\beta)<t]\le[1<t]$.

*Lo que usamos de las notas anteriores.*

- *Lemas del puente I y II* ([undécima nota](FORMA_NORMAL.md), §2). Valen para cualquier origen.
- *Lema de la pareja interior* ([duodécima nota](UNA_PAREJA.md), §3), casos (a) y (b). Vale para cada pareja del origen.
- *Lema de inversión y Corolario R* ([duodécima nota](UNA_PAREJA.md), §2). La inversión no cambia los rangos.
- *Proposición G, Teorema P y lista de esquemas* ([decimotercera nota](VARIAS_PAREJAS.md), §4 y §5).

*Un hecho simple.* Sea $S^\circ$ el origen $S$ con una o más parejas partidas. Entonces $\partial S\subseteq\partial S^\circ$, y los conjuntos $S_m$ con $m\in\partial S$ no cambian. Toda continuación de $S^\circ$ es una continuación de $S$.

## 2. El Lema L

**Lema L.** Sea $Y$ una continuación de $S$. Supongamos dos cosas.

- (L1) La pareja del segundo hueco de $Y$ es $\{a,b\}$.
- (L2) Hay un lugar $x\in\partial S$, con $h_1+1\le x\le h_2-1$, tal que vale $\mathrm{I}(x)$.

Entonces toda pareja de $S$ en lugares $j$ y $j+1$, con $j\ge x+1$, es partible.

*Nota.* Los lugares de $h_1+1$ a $h_2-1$ están en $\partial Y$. Entonces (L2) dice: el modo I sirve a $x$.

*Prueba.*

*Paso 1: $S$ tiene una letra de rango al menos 1 después de $x$.* Sea $z_S$ la cantidad de letras de rango 0 de $S$ posteriores al lugar $x$. Sea $z_Y$ la de $Y$. Entonces $z_S=L_1(S)-L_1(S_x)$ y $z_Y=L_1(Y)-L_1(Y_x)$. Vale $L_1(S)=L_1(Y)$. Por $\mathrm{I}(x)$, $L_1(Y_x)\le L_1(S_x)$. Entonces $z_Y\ge z_S$. Las letras de $Y$ posteriores a $x$ son $N+1-x$. Entre ellas están $a$ y $b$, porque $h_2\ge x+1$. No son de rango 0. Entonces $z_Y\le N-1-x$, y $z_S\le N-1-x$. $S$ tiene $N-x$ letras después de $x$: alguna tiene rango al menos 1.

*Definiciones.* Sea $D$ el último bloque de $S$ que tiene una letra de rango al menos 1. $D$ está después de $x$, porque $x\in\partial S$. Sea $\ell$ la cantidad de letras de $S$ posteriores a $D$. Todas tienen rango 0. Entonces $z_Y\ge z_S\ge\ell$. Sea $c=N-\ell$: es el último lugar de $D$.

Sea $S^\circ$ este origen. Si $D$ es una letra suelta, $S^\circ=S$. Si $D$ es una pareja, $S^\circ$ es $S$ con $D$ partida, con una letra de rango al menos 1 en el segundo lugar. Sea $\beta$ la letra del lugar $c$ de $S^\circ$. Su rango es al menos 1. Los lugares $c-1$ y $c$ están en $\partial S^\circ$. Vale $x\le c-1$.

*Paso 2: el destino $Y^\circ$.* Las letras de $Y$ posteriores a $x$ son $a$, $b$ y $N-1-x$ letras sueltas: la primera pareja está antes, porque $x\ge h_1+1$. Entre las sueltas hay al menos $\ell$ de rango 0. Sea $Y^\circ$ esta disposición.

- Los lugares $1,\dots,x$ son los de $Y$.
- Los lugares $x+1,\dots,c-1$ tienen las letras sueltas posteriores a $x$, salvo $\ell$ letras de rango 0. Van de la más pesada a la más liviana. Son $N-1-x-\ell=c-1-x$ letras.
- Los lugares $c$ y $c+1$ tienen la pareja $\{a,b\}$.
- Los lugares $c+2,\dots,N+1$ tienen $\ell$ letras de rango 0.

$Y^\circ$ es un destino. Sus huecos son $h_1$ y $c$, con $c\ge x+1\ge h_1+2$.

*Paso 3: $Y^\circ$ continúa a $S^\circ$.*

- *Vale $\mathrm{I}(x)$.* $Y^\circ_x=Y_x$.
- *Vale $\mathrm{I}(c-1)$.* $Y^\circ_{c-1}$ tiene todas las letras de $Y$, salvo $a$, $b$ y $\ell$ letras de rango 0. $S^\circ_{c-1}$ tiene todas las letras de $S$, salvo $\beta$ y $\ell$ letras de rango 0. Con $L_t(S)=L_t(Y)$:
$$L_t(S^\circ_{c-1})-L_t(Y^\circ_{c-1})=[1<t]+[3<t]-[\operatorname{rango}(\beta)<t]\ \ge 0,$$
por (1).
- *Vale $\mathrm{I}(m)$ para $x\le m\le c-1$.* Si $x<c-1$, es el Lema del puente I para $S^\circ$ e $Y^\circ$, con $p_0=x$ y $p=c-1$. Los lugares $x+1,\dots,c-1$ de $Y^\circ$ son de letras sueltas. Ya están de la más pesada a la más liviana.
- *Vale $\mathrm{II}(m)$ para $c\le m\le N$.* $Y^\circ_{m+1}$ tiene todas las letras de $Y$, salvo las $N-m$ últimas: son de rango 0. $S^\circ_m$ tiene todas las letras de $S$, salvo las $N-m$ últimas: son de rango 0. Entonces $L_t(Y^\circ_{m+1})=L_t(S^\circ_m)$.

Sea $m\in\partial S^\circ$ con $1\le m\le N-1$.

- Si $m<x$: $m\in\partial S$, y $m$ usaba $Y_m$ o $Y_{m+1}$, con $m+1\le x$. Esos conjuntos no cambiaron. La frontera de $Y^\circ$ hasta $x$ es la de $Y$.
- Si $x\le m\le c-1$: vale $\mathrm{I}(m)$, y $m\in\partial Y^\circ$. Lo sirve el modo I.
- Si $m\ge c$: vale $\mathrm{II}(m)$, y $m+1\in\partial Y^\circ$ porque $m+1\ge c+1$. Lo sirve el modo II.

Entonces $Y^\circ$ continúa a $S^\circ$. Por el hecho simple de §1, continúa a $S$.

*Paso 4: las parejas.* Sea $Q$ una pareja de $S$ en los lugares $j$ y $j+1$, con $j\ge x+1$.

- *$Q=D$.* $S^\circ$ es $S$ con $Q$ partida, y tiene la continuación $Y^\circ$. $Q$ es partible.
- *$Q$ anterior a $D$.* $Q$ es una pareja de $S^\circ$. Vale $x\le j-1$ y $j+1\le c-1$. Valen $\mathrm{I}(j-1)$ e $\mathrm{I}(j+1)$ para $S^\circ$ e $Y^\circ$. Los lugares $j$ y $j+1$ de $Y^\circ$ están entre $x+1$ y $c-1$: son de letras sueltas. Por el Lema de la pareja interior, caso (a), $S^\circ$ con $Q$ partida tiene continuación, en los dos órdenes. Esa continuación sirve a $S$ con $Q$ partida, por el hecho simple.
- *$Q$ posterior a $D$.* Vale $j\ge c+1$. Valen $\mathrm{II}(j-1)$ e $\mathrm{II}(j+1)$. Los lugares $j+1$ y $j+2$ de $Y^\circ$ son posteriores a $c+1$: son de letras sueltas. Por el Lema de la pareja interior, caso (b), $S^\circ$ con $Q$ partida tiene continuación. Sirve a $S$ con $Q$ partida. $\blacksquare$

*Lectura.* La pareja liviana cabe justo antes de las letras de rango 0 del final de $S$. El corte de $S$ es $\beta$, y la cuenta (1) alcanza. La construcción no mira qué hay entre $x$ y el final.

*Por qué no vale con $\{e,f\}$.* La cuenta (1) con $e$ y $f$ pide $\operatorname{rango}(\beta)\ge 5$. No hay un final de $S$ que lo asegure.

*Testigo.* Lo dio el revisor. Va por rangos, con dos letras de más. $S=1,2,5,\{7,8\},3$. $Y=\{1,3\},2,8,\{5,7\},9$. Vale $h_1=1$ y $h_2=5$: la pareja del segundo hueco es $\{e,f\}$. $Y$ continúa a $S$. Con $x=2$ vale $\mathrm{I}(2)$. La pareja $\{7,8\}$ ocupa los lugares 4 y 5. No es partible: ninguno de los 120 destinos continúa a $S$ con esa pareja partida, en ningún orden. El programa [`testigo_pareja_liviana.py`](testigo_pareja_liviana.py) lo comprueba.

## 3. El Lema L′

**Lema L′.** Sea $Y$ una continuación de $S$. Supongamos dos cosas.

- (L1′) La pareja del primer hueco de $Y$ es $\{a,b\}$.
- (L2′) Hay un lugar $x\in\partial S$, con $h_1\le x\le h_2-2$, tal que vale $\mathrm{II}(x)$.

Entonces toda pareja de $S$ en lugares $j$ y $j+1$, con $j+1\le x$, es partible.

*Nota.* Con $h_1\le x\le h_2-2$, el lugar $x+1$ está en $\partial Y$. Entonces (L2′) dice: el modo II sirve a $x$.

*Prueba.* Por el Lema de inversión, $Y^R$ continúa a $S^R$. La pareja de $Y$ de los lugares $h$ y $h+1$ pasa a los lugares $N+1-h$ y $N+2-h$ de $Y^R$. Los huecos de $Y^R$ son $N+1-h_2<N+1-h_1$. La pareja del segundo es $\{a,b\}$: vale (L1). Sea $x'=N-x$. Vale $x'\in\partial S^R$. $\mathrm{I}(x')$ en el par invertido equivale a $\mathrm{II}(x)$. La condición $(N+1-h_2)+1\le x'\le(N+1-h_1)-1$ equivale a $h_1\le x\le h_2-2$. Vale (L2). Por el Lema L, toda pareja de $S^R$ en lugares $j'$ y $j'+1$ con $j'\ge x'+1$ es partible. La pareja de $S$ de los lugares $j$ y $j+1$ es la de $S^R$ de los lugares $N-j$ y $N-j+1$. La condición $N-j\ge x'+1$ equivale a $j+1\le x$. Partir una pareja conmuta con la inversión. Por el Corolario R, la pareja es partible en $S$. $\blacksquare$

*El destino, sin inversión.* Sea $D'$ el primer bloque de $S$ con una letra de rango al menos 1. Sea $\ell$ la cantidad de letras de los bloques anteriores a $D'$. Todas tienen rango 0. Si $D'$ es una pareja, se parte con una letra de rango al menos 1 en el primer lugar. El destino tiene $\ell$ letras de rango 0, después $\{a,b\}$, después las demás letras de $Y_{x+1}$ de la más liviana a la más pesada, y después lo que sigue en $Y$.

## 4. Cambio de parejas

Sea $Y$ un destino. Sea $Y^\times$ el destino con las dos parejas cambiadas de lugar. Vale $\partial Y^\times=\partial Y$. Para $m\le h_1-1$ y para $m\ge h_2+1$, $Y^\times_m=Y_m$. Para $h_1+1\le m\le h_2-1$, $Y^\times_m$ cambia la primera pareja por la segunda.

**Lema C.** Sea $Y$ una continuación de $S$, con $\{a,b\}$ en el primer hueco. Supongamos que el modo I sirve a todo lugar de $[h_1,h_2-2]$ que pide. Entonces $Y^\times$ continúa a $S$. Todo lugar servido por el modo I en $Y$ sigue servido por el modo I en $Y^\times$.

*Prueba.* Para $h_1+1\le m\le h_2-1$: $L_t(Y^\times_m)=L_t(Y_m)-[1<t]-[3<t]+[5<t]+[7<t]\le L_t(Y_m)$. Sea $m$ un lugar que pide. Si el modo I servía a $m$: $m\in\partial Y^\times$ y $L_t(Y^\times_m)\le L_t(Y_m)\le L_t(S_m)$. Si no, el modo II servía a $m$, y $m$ no está en $[h_1,h_2-2]$. Entonces $m+1\le h_1$ o $m+1\ge h_2$. Como $m+1\in\partial Y$: $m+1\le h_1-1$ o $m+1\ge h_2+1$. Entonces $Y^\times_{m+1}=Y_{m+1}$. $\blacksquare$

**Lema C′.** Sea $Y$ una continuación de $S$, con $\{a,b\}$ en el segundo hueco. Supongamos que el modo II sirve a todo lugar de $[h_1+1,h_2-1]$ que pide. Entonces $Y^\times$ continúa a $S$. Todo lugar servido por el modo II en $Y$ sigue servido por el modo II en $Y^\times$.

*Prueba.* Para $h_1+1\le m\le h_2-1$: $L_t(Y^\times_m)\ge L_t(Y_m)$. Sea $m$ un lugar que pide. Si el modo II servía a $m$: $m+1\in\partial Y^\times$ y $L_t(Y^\times_{m+1})\ge L_t(Y_{m+1})\ge L_t(S_m)$. Si no, el modo I servía a $m$, y $m$ no está en $[h_1+1,h_2-1]$. Como $m\in\partial Y$: $m\le h_1-1$ o $m\ge h_2+1$. Entonces $Y^\times_m=Y_m$. $\blacksquare$

## 5. El Teorema L

**Teorema L.** Sea $S$ un origen con continuación y sin parejas partibles.

1. $S$ tiene a lo sumo dos parejas.
2. Si $S$ tiene dos parejas, cada forma de $S$ cumple una de estas dos cosas.
   - $\{a,b\}$ está en el segundo hueco, y el esquema es KP.K1.H o AII.K1.H.
   - $\{a,b\}$ está en el primer hueco, y el esquema es H.K1.KP o H.K1.AI.

*Prueba.* Por la Proposición G, $S$ tiene una forma. Supongamos que $S$ tiene dos parejas o más. Sea $Y^*$ una forma de $S$, con esquema $t_1.c.t_2$. Por el Teorema P, cada pareja de $S$ es una junta. El esquema está en la lista de la decimotercera nota, §5. Usamos sus tablas de tipos.

*Caso A: $\{a,b\}$ está en el segundo hueco.*

*(A1) $t_2$ no es AI ni KP.* Si lo fuera, el modo anterior al hueco 2 sería I: el modo I serviría a $a_2$. Entonces $a_2\in\partial Y^*$, y $a_2\ne h_1$. Como $a_2\ge b_1\ge h_1$: $h_1+1\le a_2\le h_2-1$. La pareja alineada con el hueco 2 ocupa $j$ y $j+1$, con $j=a_2+1$. Por el Lema L con $x=a_2$, es partible. Contradicción.

*(A2) $t_1$ no es AI.* Si lo fuera, $b_1=h_1+1$ y el modo posterior al hueco 1 sería I: el modo I serviría a $b_1$. Vale $h_1+1\le b_1\le a_2\le h_2-1$. Por el Lema L con $x=b_1$, toda pareja con $j\ge h_1+2$ es partible. $S$ tiene una pareja distinta de la alineada con el hueco 1. Es una junta: es central, o está alineada con el hueco 2. Una pareja central tiene $j\ge b_1+1$. Una alineada con el hueco 2 tiene $j=a_2+1\ge b_1+1$. Es partible. Contradicción.

*(A3) Los esquemas que quedan.* Vale $t_1\in\{\mathrm H,\mathrm{KP},\mathrm{AII}\}$ y $t_2\in\{\mathrm H,\mathrm{AII}\}$. De los 13 esquemas con dos parejas quedan KP.—.AII, AII.—.AII, KP.K1.H y AII.K1.H. De los 5 con tres parejas no queda ninguno: cuatro tienen $t_2$ igual a AI o a KP, y el quinto tiene $t_1$ igual a AI.

*(A4) No es KP.—.AII ni AII.—.AII.* En esos esquemas vale el modo II en $[b_1,a_2]$, y $a_2=h_2-2$: una pareja de $S$ ocupa $h_2-1$ y $h_2$. Los lugares de $\partial S$ en $[h_1+1,h_2-1]$ están en $[b_1,a_2]$. A todos los sirve el modo II. Por el Lema C′, $Y^\times$ continúa a $S$, con $\{a,b\}$ en el primer hueco. El modo II sirve a $b_1$ en $Y^\times$. Vale $h_1\le b_1\le h_2-2$. La pareja alineada con el hueco 1 ocupa $j$ y $j+1$, con $j+1=b_1$. Por el Lema L′ con $x=b_1$, es partible. Contradicción.

Entonces el esquema es KP.K1.H o AII.K1.H. $S$ tiene dos parejas.

*Caso B: $\{a,b\}$ está en el primer hueco.* La inversa de $Y^*$ es una forma de $S^R$, con esquema $\bar t_2.c.\bar t_1$ y con $\{a,b\}$ en el segundo hueco. Por el Corolario R, $S^R$ tiene continuación y no tiene parejas partibles. Tiene las mismas parejas. Por el caso A, $\bar t_2.c.\bar t_1$ es KP.K1.H o AII.K1.H. Entonces $t_1.c.t_2$ es H.K1.KP o H.K1.AI.

En los dos casos $S$ tiene dos parejas. $\blacksquare$

**Corolario L.**

1. Todo origen con tres parejas o más y con continuación tiene una pareja partible.
2. Un caso mínimo tiene a lo sumo dos parejas.
3. Un caso mínimo con dos parejas tiene todas sus formas en la lista del Teorema L.

*Prueba.* Un caso mínimo tiene continuación y no tiene parejas partibles. $\blacksquare$

*Qué paso usa cada esquema.* La tabla sigue la prueba. «Hueco» es el de $\{a,b\}$.

| Esquema | Hueco 1 | Hueco 2 |
|---|---|---|
| AI.—.AI, AI.—.KP | C, y después L con $x=a_2$ | L con $x=a_2$ |
| AI.W.AII, AI.K3.AII | L′ con $x=a_2$ | L con $x=b_1$ |
| KP.V.AI, KP.V.KP, AII.V.AI, AII.V.KP | L′ con $x=b_1$ | L con $x=a_2$ |
| KP.—.AII, AII.—.AII | L′ con $x=b_1$ | C′, y después L′ con $x=b_1$ |
| KP.K1.AI, KP.K1.KP, AII.K1.AI, AII.K1.KP | L′ con $x=b_1$ | L con $x=a_2$ |
| KP.K1.H, AII.K1.H | L′ con $x=b_1$ | queda |
| H.K1.AI, H.K1.KP | queda | L con $x=a_2$ |

La columna del hueco 1 sale de la del hueco 2 por inversión.

## 6. Datos

El programa [`control_pareja_liviana.cpp`](control_pareja_liviana.cpp) recorre orígenes por rangos. Mira los orígenes con una pareja o más. Para cada uno mira todas sus continuaciones. Decide «partible» con una búsqueda directa: no usa los lemas.

- *Lema L.* Para cada continuación y cada $x$ con (L1) y (L2): arma $Y^\circ$ y comprueba que continúa a $S$ y a $S^\circ$. Comprueba que toda pareja posterior al menor $x$ es partible.
- *Lema L′.* Igual, con el destino de §3 y el mayor $x$.
- *Lemas C y C′.* Para cada continuación con la hipótesis: comprueba que $Y^\times$ continúa a $S$.
- *Teorema L.* Para cada continuación de un origen con dos parejas o más: busca tramos y modos con todas las parejas en juntas. Toma una sola elección: prefiere el modo I al principio y el modo II al final. Con esa forma toma el paso de la tabla de §5. Comprueba su hipótesis y que la pareja que el paso da es partible.

*Recorrido completo.* Todos los orígenes con hasta cuatro letras de más.

| Letras de más | Orígenes con parejas | Continuaciones | Casos del Lema L | Casos del Lema C | Fallas |
|---|---|---|---|---|---|
| 0 | 28 | 96 | 52 | 4 | 0 |
| 1 | 1 260 | 12 864 | 8 868 | 588 | 0 |
| 2 | 31 020 | 1 051 796 | 873 797 | 47 903 | 0 |
| 3 | 563 000 | 68 858 926 | 66 517 630 | 3 139 685 | 0 |
| 4 | 8 493 900 | 3 980 008 138 | 4 358 255 398 | 184 022 556 | 0 |

Un caso del Lema L es una continuación con un lugar $x$. Los casos del Lema L′ son tantos como los del Lema L. Los del Lema C′ son tantos como los del Lema C. Es la inversión. Ningún destino armado falla. Ninguna pareja que un lema da por partible deja de serlo.

*Formas.* El programa cuenta una forma por continuación. Con cuatro letras de más, las formas con dos parejas o más y con todas las parejas en juntas son 722 107 744. Aparecen los 18 esquemas de la lista, con $\{a,b\}$ en cada hueco. Ninguna forma queda sin paso. Cada paso tiene su hipótesis, y la pareja que da es partible. Las formas que quedan son 35 744 206 de KP.K1.H y 10 561 321 de AII.K1.H, con $\{a,b\}$ en el segundo hueco. Sus inversas dan las mismas cifras.

*Todas las elecciones.* Una continuación puede tener varias formas. El revisor miró todas las elecciones de tramos y de modos. Su recorrido es completo hasta tres letras de más: 24 179 632 formas con tres. Con cuatro miró uno de cada once orígenes. No halló fallas. Sus cifras están en [REVISION_PAREJA_LIVIANA.md](REVISION_PAREJA_LIVIANA.md).

*Con una pareja.* Los orígenes con continuación y sin pareja partible son 64, 1 692, 26 040 y 303 496, con una, dos, tres y cuatro letras de más. Son las cifras de la decimotercera nota. Con dos parejas o más no hay ninguno.

*Al azar.* Con cinco letras de más: 19 996 orígenes con una pareja o más, y 19 746 con dos o más. Con seis: 4 000 orígenes. Son unas 185 millones de continuaciones. No hay fallas.

Los registros están en [`pareja_liviana.log`](pareja_liviana.log).

*Relación con la decimotercera nota.* Su §7 daba, como dato, qué pareja se parte en cada esquema. El Teorema L prueba una parte de ese dato. No prueba todo: en KP.V.AI el dato dice que la pareja del hueco KP es siempre partible. El teorema da esa pareja solo con $\{a,b\}$ en el primer hueco.

## 7. Lo que queda

*El enunciado que falta.* Todo origen con exactamente dos parejas y con continuación tiene una pareja partible. Con él, el Corolario L da: ningún caso mínimo tiene dos parejas o más. Con el Corolario U₀₁ de la duodécima nota, eso da la Hipótesis U con $K=4$: los casos mínimos serían 616.

*Lo que falta probar.* Por el Teorema L y la inversión, alcanza un caso. $S$ tiene dos parejas: una alineada con el primer hueco y una central. El esquema es KP.K1.H o AII.K1.H. La pareja $\{e,f\}$ está en el primer hueco. La pareja $\{a,b\}$ está en el segundo, sin pareja de $S$ alineada. Hay que probar que alguna pareja de $S$ es partible.

*Qué dicen los datos.* En esas formas, la pareja alineada con el primer hueco es partible en todos los orígenes mirados. La central no siempre. Son datos de la decimotercera nota, §7, con hasta cuatro letras de más.

*Dos cuentas de la decimotercera nota, §8.* Sirven en ese caso. Con el hueco KP: si alguna letra de la pareja tiene rango menor o igual que el de la suelta del corte, la pareja es partible. Con el centro K1: si alguna letra de la pareja central tiene rango mayor o igual que el de la suelta del corte, la pareja es partible. En KP.K1.H falta el caso en que fallan las dos. En AII.K1.H falta el caso en que falla la del centro: el hueco AII no tiene letra suelta en su corte.

*Para la Pregunta W.* No cambia: sigue el pedido de la décima nota, §7.

## 8. Qué no dice

- No prueba que un caso mínimo tenga a lo sumo una pareja. Prueba que tiene a lo sumo dos.
- No prueba la Hipótesis U. No responde la Pregunta W. No descarta el cuadro.
- El Lema L no vale con la pareja $\{e,f\}$ en lugar de $\{a,b\}$. Hay un testigo en §2.
- Los datos de §6 llegan a cuatro letras de más. No son una prueba.
- No hay prueba general de la conjetura de Stanley ni de la Conjetura A.

## 9. Programas

- [`control_pareja_liviana.cpp`](control_pareja_liviana.cpp). Orden `exh K [PARTE PARTES]`: todos los orígenes con $K$ letras de más. Orden `azar K CASOS SEMILLA NMIN`: orígenes al azar con `NMIN` parejas o más.
- [`suma_pareja_liviana.py`](suma_pareja_liviana.py). Suma los registros de las partes de una corrida.
- [`pareja_liviana.log`](pareja_liviana.log). Registros de las corridas.
- [`testigo_pareja_liviana.py`](testigo_pareja_liviana.py). Comprueba el testigo de §2 con las definiciones literales.

## 10. Revisión

[Revisión independiente](REVISION_PAREJA_LIVIANA.md) de Claude Opus 5.6, con programas propios en [revision_pareja_liviana](revision_pareja_liviana/). El revisor rehízo las pruebas desde el texto. No usó el programa ni el registro del autor. Al final leyó las líneas que eligen el esquema y comparó las cifras.

- *Veredicto.* Las pruebas de §2 a §5 son correctas. No halló huecos ni contraejemplos. Dio un hallazgo medio y seis menores. Ninguno toca una prueba.
- *A mano.* Rehízo los cuatro lemas, los pasos (A1) a (A4), el caso B y las 36 casillas de la tabla de §5.
- *Por cómputo, los lemas.* Recorrido completo hasta tres letras de más. Con cuatro, uno de cada once orígenes. Al azar con cinco y con seis. No halló fallas.
- *Por cómputo, los pasos del teorema.* Miró todas las elecciones de tramos y de modos. El recorrido es completo hasta tres letras de más. No halló fallas.
- *Control del control.* Con $\{e,f\}$ en lugar de $\{a,b\}$, su programa halla 96 304 fallas del Lema L con tres letras de más.
- *Comparación.* Sus cifras coinciden con el registro del autor hasta tres letras de más.
- *Qué no cubrió.* El recorrido completo con cuatro letras de más: esas cifras son de un solo programa. Las pruebas de las notas anteriores. El enunciado que falta.

*Hallazgos aplicados.* Son siete.

1. §6 y el Resumen dicen que el programa toma una elección de modos por continuación.
2. §7 separa el esquema KP.K1.H del esquema AII.K1.H.
3. §2 tiene un testigo con $\{e,f\}$.
4. §3 define $\ell$ por bloques.
5. El Resumen dice «si en ellos hay siempre una pareja partible».
6. §7 no usa el Corolario E.
7. §6 da las cifras del registro para las corridas al azar.

*Cambios que el revisor no vio.* El archivo cambió durante la revisión: el autor completó §6 y un renglón de §9. Las secciones §1 a §5 no cambiaron. Después de la revisión, el autor aplicó los siete hallazgos, escribió esta sección y agregó `testigo_pareja_liviana.py`.

Ningún humano revisó este texto.
