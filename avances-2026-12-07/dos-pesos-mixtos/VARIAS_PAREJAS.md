# Varias parejas en el origen: un caso mínimo tiene a lo sumo tres

*23 de diciembre de 2026. Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.*

Esta nota sigue a [Una pareja en el origen: la cota es 4](UNA_PAREJA.md). Usa su marco y el de la [undécima nota](FORMA_NORMAL.md). Trata un paso abstracto, con un destino de dos parejas y la letra nueva suelta. El origen tiene cualquier cantidad de parejas.

*Alcance del título.* La nota prueba a mano que un caso mínimo tiene a lo sumo tres parejas. Da la lista de esquemas con dos y con tres parejas. No prueba que no haya casos mínimos con dos o con tres parejas: eso es un dato hasta cuatro letras de más. No prueba la Hipótesis U. No responde la Pregunta W. No descarta el cuadro.

## Resumen

- **Lema de inserción (§2; a mano).** Insertar una letra suelta de más en un origen con continuación da un origen con continuación. Es el Lema H de la novena nota, dicho por clases.
- **Corolario E (§2; a mano).** Dos enunciados son equivalentes. Uno: ningún caso mínimo tiene dos parejas o más. Dos: todo origen con dos parejas o más y con continuación tiene una pareja partible.
- **Proposición G (§4; a mano).** Toda continuación se lleva a una forma de tramos: un tramo inicial, un tramo final y uno o dos tramos centrales. Cada tramo tiene un solo modo.
- **Teorema P (§5; a mano).** Una pareja de $S$ con sus dos lados en un mismo tramo es partible. Un origen con continuación y sin parejas partibles tiene a lo sumo tres parejas. Un caso mínimo tiene a lo sumo tres parejas.
- **Esquemas (§5).** Sin parejas partibles, la forma es uno de 13 esquemas con dos parejas, o uno de 5 con tres. Por inversión quedan 8 y 4.
- **Datos (§7).** Con hasta cuatro letras de más, todo origen con dos, tres o cuatro parejas y con continuación tiene una pareja partible. Con cuatro letras de más son 4 923 196 orígenes así. El revisor llegó a seis letras de más, con el mismo resultado. Es un dato: no es una prueba.
- **Lo que queda (§8).** Probar el enunciado dos del Corolario E con dos y con tres parejas. Con eso vale la Hipótesis U con $K=4$.

## 1. Marco

Las definiciones son las de la [undécima nota](FORMA_NORMAL.md), §1, y las de la [duodécima](UNA_PAREJA.md), §1. «Continuación» quiere decir continuación por clases.

*El origen.* $S$ tiene $n\ge 0$ parejas. La pareja $Q_i$ ocupa los lugares $j_i$ y $j_i+1$, con $j_{i+1}\ge j_i+2$. Entonces $\partial S=\{0,\dots,N\}\setminus\{j_1,\dots,j_n\}$. Un lugar $m$ *pide* si $m\in\partial S$ y $1\le m\le N-1$. Los lugares $j_i-1$ y $j_i+1$ están en $\partial S$.

*El destino.* Los huecos de $Y$ son $h_1<h_2$, con $h_2\ge h_1+2$. Entonces $\partial Y=\{0,\dots,N+1\}\setminus\{h_1,h_2\}$.

*Servir.* Sea $m\in\partial S$. El modo I *sirve* a $m$ si $m\in\partial Y$ y vale $\mathrm{I}(m)$. El modo II *sirve* a $m$ si $m+1\in\partial Y$ y vale $\mathrm{II}(m)$. $Y$ continúa a $S$ si algún modo sirve a cada lugar que pide. El modo I sirve al lugar 0. El modo II sirve al lugar $N$.

*Partible.* Una pareja $Q$ de $S$ es *partible* si $S$ con $Q$ partida tiene continuación, en alguno de los dos órdenes. Partir una pareja es una reducción. Entonces un caso mínimo no tiene parejas partibles.

*Lo que vale con varias parejas.* Cuatro hechos de las notas anteriores no usan la cantidad de parejas de $S$. Sus pruebas valen sin cambios.

- *Lemas del puente* ([undécima nota](FORMA_NORMAL.md), §2). Sus cuentas usan los conjuntos $S_n$ para todo $n$. No usan los bloques de $S$.
- *Lema de inversión y Corolario R* ([duodécima nota](UNA_PAREJA.md), §2).
- *Lema de la pareja interior* ([duodécima nota](UNA_PAREJA.md), §3). Vale para cada pareja $Q_i$. Su prueba cambia un solo conjunto de $Y$: $Y_{j_i}$ o $Y_{j_i+1}$. Los lugares que lo usaban quedan servidos. Da la continuación en los dos órdenes.
- *Modos forzados.* Sea $h$ un hueco. (F1) Si $h\in\partial S$, el modo II sirve a $h$. (F2) Si $h-1\in\partial S$, el modo I sirve a $h-1$. La prueba es la de la duodécima nota.

## 2. Inserción

**Lema de inserción.** Sea $Y$ una continuación de $S$. Sea $z$ una letra de más que no está en $S$. Sea $S^+$ el origen con $z$ insertada como letra suelta entre dos bloques de $S$, o en una punta. Entonces $S^+$ tiene continuación.

*Antecedente.* Es el Lema H de [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §2: la inserción por hilo. La décima nota y la undécima lo usan. Aquí va dicho por clases, con su prueba. El revisor señaló el antecedente.

*Prueba.* Sea $m_0$ la cantidad de letras de $S$ anteriores a $z$. Vale $m_0\in\partial S$. Algún modo sirve a $m_0$: si $m_0$ pide, por la continuación; si $m_0=0$, el modo I; si $m_0=N$, el modo II.

*Si el modo I sirve a $m_0$.* Sea $Y^+$ la disposición $Y$ con $z$ insertada como letra suelta después de $Y_{m_0}$. Vale $m_0\in\partial Y$: la inserción no parte una pareja. Para $m\le m_0$: $S^+_m=S_m$ e $Y^+_m=Y_m$. Para $m\ge m_0$: $S^+_{m+1}=S_m\cup\{z\}$ e $Y^+_{m+1}=Y_m\cup\{z\}$. Las fronteras se corren igual. La letra $z$ suma lo mismo a las dos cuentas $L_t$.

- Un lugar $m<m_0$ de $S$ usaba $Y_m$ o $Y_{m+1}$, con $m+1\le m_0$. No cambiaron.
- El lugar $m_0$ usa $Y_{m_0}$, por (i). No cambió.
- El lugar nuevo $m_0+1$ de $S^+$ usa $Y^+_{m_0+1}=Y_{m_0}\cup\{z\}$, por (i). Su cuenta es la de $\mathrm{I}(m_0)$.
- Un lugar $m>m_0$ de $S$ es el lugar $m+1$ de $S^+$. Usaba $Y_m$ o $Y_{m+1}$. Ahora usa $Y^+_{m+1}$ o $Y^+_{m+2}$, con la misma cuenta.

*Si no.* El modo II sirve a $m_0$, y $m_0+1\in\partial Y$. Sea $Y^+$ la disposición $Y$ con $z$ insertada después de $Y_{m_0+1}$. Para $m\le m_0+1$: $Y^+_m=Y_m$. Para $m\ge m_0+1$: $Y^+_{m+1}=Y_m\cup\{z\}$.

- Un lugar $m<m_0$ usaba $Y_m$ o $Y_{m+1}$, con $m+1\le m_0$. No cambiaron.
- El lugar $m_0$ usa $Y_{m_0+1}$, por (ii). No cambió.
- El lugar nuevo $m_0+1$ de $S^+$ usa $Y^+_{m_0+2}=Y_{m_0+1}\cup\{z\}$, por (ii). Su cuenta es la de $\mathrm{II}(m_0)$.
- Un lugar $m>m_0$ de $S$ es el lugar $m+1$ de $S^+$. Usaba $Y_m$ o $Y_{m+1}$, con $m\ge m_0+1$. Ahora usa $Y^+_{m+1}$ o $Y^+_{m+2}$, con la misma cuenta. $\blacksquare$

*Lectura.* Quitar una letra suelta de más es una reducción. El lema dice: si la reducción tiene continuación, el origen también.

**Corolario E.** Los dos enunciados son equivalentes, para cada $n_0\ge 1$.

1. Ningún caso mínimo tiene $n_0$ parejas o más.
2. Todo origen con $n_0$ parejas o más y con continuación tiene una pareja partible.

*Prueba.* (2 da 1.) Un caso mínimo tiene continuación y no tiene parejas partibles. (1 da 2.) Supongamos que 2 falla. Sea $S$ un origen con $n_0$ parejas o más, con continuación y sin parejas partibles. Quitamos letras sueltas de más, de a una, mientras el origen conserve la continuación. Llegamos a un origen $S'$ con las mismas parejas y con continuación. Ninguna letra suelta de más de $S'$ se quita con continuación. $S'$ no tiene parejas partibles. Si $Q$ fuera partible en $S'$, $S'$ con $Q$ partida tendría continuación. Insertamos las letras quitadas, en sus lugares. Por el Lema de inserción, $S$ con $Q$ partida tendría continuación: $Q$ sería partible en $S$. Entonces ninguna reducción de $S'$ tiene continuación. $S'$ es un caso mínimo con $n_0$ parejas o más: 1 falla. $\blacksquare$

## 3. Las puntas

Sea $Y$ una continuación de $S$.

*Alineada.* La pareja $Q_i$ está *alineada* con el hueco $h$ si $j_i\in\{h-1,h\}$: comparte un lugar con esa pareja de $Y$. A lo sumo una pareja de $S$ está alineada con cada hueco: dos se taparían. Ninguna pareja está alineada con los dos huecos.

*Las puntas.*

- $a_1=h_1-1$ si $h_1-1\in\partial S$. Si no, $a_1=h_1-2$: una pareja de $S$ ocupa $h_1-1$ y $h_1$.
- $b_1=h_1$ si $h_1\in\partial S$. Si no, $b_1=h_1+1$: una pareja de $S$ ocupa $h_1$ y $h_1+1$.
- $a_2$ y $b_2$ se definen igual, con $h_2$.

Los cuatro lugares están en $\partial S$. Vale $0\le a_1<b_1\le a_2<b_2\le N$. La única desigualdad con cuenta es $b_1\le a_2$. Si $b_1=h_1+1$ y $a_2=h_2-2$, las dos parejas no se tapan: $h_2-1\ge h_1+2$. En los otros casos sale de $h_2\ge h_1+2$.

**Lema de las puntas.**

- Si $a_1=h_1-1$, el modo I sirve a $a_1$. Si $a_1=h_1-2$, algún modo sirve a $a_1$.
- Si $b_1=h_1$, el modo II sirve a $b_1$. Si $b_1=h_1+1$, algún modo sirve a $b_1$.
- Si $a_2=h_2-1$, el modo I sirve a $a_2$. Si $a_2=h_2-2$, algún modo sirve a $a_2$.
- Si $b_2=h_2$, el modo II sirve a $b_2$. Si $b_2=h_2+1$, algún modo sirve a $b_2$.

*Prueba.* Los renglones con $h-1$ y con $h$ son (F2) y (F1). En los otros, el lugar pide, o es 0, o es $N$. $\blacksquare$

## 4. Forma normal general

«Vale el modo $M$ en $[x,y]$» dice: el modo $M$ sirve a todo lugar de $\partial S$ en $[x,y]$. Un *tramo* es un intervalo $[x,y]$ con puntas en $\partial S$ y con un modo.

**Proposición G.** Sea $Y$ una continuación de $S$. Existe una continuación $Y^*$ de $S$, con las parejas en los mismos lugares que $Y$, con estas propiedades.

- (G1) *Tramo inicial.* Vale un modo en $[0,a_1]$.
- (G2) *Tramo final.* Vale un modo en $[b_2,N]$.
- (G3) *Centro.* Vale uno de cuatro casos.
  - (c1) Vale I en $[b_1,a_2]$. Entonces $b_1=h_1+1$.
  - (c2) Vale II en $[b_1,a_2]$. Entonces $a_2=h_2-2$.
  - (c3) Hay $p'<p$, seguidos en $\partial S$, con $b_1\le p'$ y $p\le a_2$. Vale II en $[b_1,p']$ y vale I en $[p,a_2]$.
  - (c4) $b_1=h_1+1$ y $a_2=h_2-2$. Hay $q<q'$, seguidos en $\partial S$, con $b_1\le q$ y $q'\le a_2$. Vale I en $[b_1,q]$ y vale II en $[q',a_2]$.
- (G4) *Letras sueltas.* En un tramo $[x,y]$ de modo I, los lugares $x+1,\dots,y$ de $Y^*$ son de letras sueltas. En un tramo de modo II, lo son los lugares $x+2,\dots,y+1$.

«Seguidos en $\partial S$» dice: $p'=p-1$, o $p'=p-2$ y una pareja de $S$ ocupa $p-1$ y $p$.

*Forma.* Una *forma* de $S$ es una continuación $Y^*$ de $S$ con una elección de tramos y de modos que cumple (G1) a (G4). La proposición dice: toda continuación se lleva a una forma, sin mover las parejas de $Y$.

*Prueba.* Cada paso usa un lema del puente. Un puente reordena un trecho de letras sueltas. Un puente de $x$ a $x$ no hace nada: alcanza el modo de la punta. Conserva la continuación y los conjuntos $Y_n$ de fuera del trecho. Los trechos de los pasos son disjuntos: están antes de $h_1$, entre las dos parejas de $Y$, o después de $h_2+1$.

*Tramo inicial.* Si el modo I sirve a $a_1$: el puente I de $0$ a $a_1$ da I en $[0,a_1]$. Reordena los lugares $1,\dots,a_1$, anteriores a $h_1$. Si no: $a_1=h_1-2\ge 1$ y el modo II sirve a $a_1$. Vale $\mathrm{II}(0)$. El puente II de $0$ a $a_1$ da II en $[0,a_1]$. Reordena los lugares $2,\dots,h_1-1$.

*Tramo final.* Si el modo II sirve a $b_2$: el puente II de $b_2$ a $N$ da II en $[b_2,N]$. Reordena los lugares $b_2+2,\dots,N+1$, posteriores a $h_2+1$. Si no: $b_2=h_2+1\le N-1$ y el modo I sirve a $b_2$. Vale $\mathrm{I}(N)$, y $N\in\partial Y$. El puente I de $b_2$ a $N$ da I en $[b_2,N]$. Reordena los lugares $h_2+2,\dots,N$.

*Centro.* Sea $\mathcal I$ el conjunto de los lugares de $\partial S$ en $[b_1,a_2]$ servidos por el modo I. Sea $\mathcal{II}$ el de los servidos por el modo II. Todo lugar de $\partial S$ en $[b_1,a_2]$ pide: está en $\mathcal I\cup\mathcal{II}$. Los trechos de los puentes están entre $h_1+2$ y $h_2-1$.

- *$b_1\in\mathcal I$ y $a_2\in\mathcal I$.* El modo I no sirve a $h_1$. Entonces $b_1=h_1+1$. El puente I de $b_1$ a $a_2$ reordena los lugares $h_1+2,\dots,a_2$. Da (c1).
- *Si no, $b_1\in\mathcal{II}$ y $a_2\in\mathcal{II}$.* El modo II no sirve a $h_2-1$. Entonces $a_2=h_2-2$. El puente II de $b_1$ a $a_2$ reordena los lugares $b_1+2,\dots,h_2-1$. Da (c2).
- *Si no, $b_1\in\mathcal{II}$ y $a_2\in\mathcal I$.* Entonces $b_1\notin\mathcal I$. Sea $p$ el menor lugar de $\mathcal I$. Vale $b_1<p\le a_2$. Sea $p'$ el lugar de $\partial S$ anterior a $p$. Vale $p'\ge b_1$. Todo lugar de $\partial S$ en $[b_1,p']$ está en $\mathcal{II}$. El puente I de $p$ a $a_2$ reordena los lugares $p+1,\dots,a_2$. El puente II de $b_1$ a $p'$ reordena los lugares $b_1+2,\dots,p'+1$, con $p'+1\le p$. Los dos trechos son disjuntos. Da (c3).
- *Si no.* Vale $b_1\in\mathcal I\setminus\mathcal{II}$ y $a_2\in\mathcal{II}\setminus\mathcal I$. Entonces $b_1=h_1+1$ y $a_2=h_2-2$. Sea $q$ el mayor lugar de $\mathcal I$. Vale $b_1\le q<a_2$. Sea $q'$ el lugar de $\partial S$ posterior a $q$. Vale $q'\le a_2$. Todo lugar de $\partial S$ en $[q',a_2]$ está en $\mathcal{II}$. El puente I de $b_1$ a $q$ reordena los lugares $h_1+2,\dots,q$. El puente II de $q'$ a $a_2$ reordena los lugares $q'+2,\dots,h_2-1$. Da (c4).

Los cuatro casos cubren todo. Si falla el primero y el segundo, y no vale el tercero: $b_1\notin\mathcal{II}$ o $a_2\notin\mathcal I$. En el primer caso $b_1\in\mathcal I$, y entonces $a_2\notin\mathcal I$. En el segundo $a_2\in\mathcal{II}$, y entonces $b_1\notin\mathcal{II}$.

*(G4).* Los trechos de los puentes dan los lugares sueltos de cada tramo. En un tramo de un solo lugar no hay nada que probar. $\blacksquare$

*Los lugares de $\partial S$.* Todo lugar de $\partial S$ está en un tramo de $Y^*$. Entre $a_1$ y $b_1$ no hay lugares de $\partial S$. Entre $a_2$ y $b_2$ tampoco. En (c3) y (c4), entre los dos tramos centrales tampoco.

## 5. A lo sumo tres parejas

**Lema T.** Sea $Y^*$ una forma de $S$. Sea $Q$ una pareja de $S$ en los lugares $j$ y $j+1$. Si $j-1$ y $j+1$ están en un mismo tramo, $Q$ es partible, en los dos órdenes.

*Prueba.* Sea $[x,y]$ el tramo. Con modo I: valen $\mathrm{I}(j-1)$ e $\mathrm{I}(j+1)$. Los lugares $j$ y $j+1$ están en $[x+1,y]$: por (G4) son de letras sueltas. Vale (a) del Lema de la pareja interior. Con modo II: valen $\mathrm{II}(j-1)$ e $\mathrm{II}(j+1)$. Los lugares $j+1$ y $j+2$ están en $[x+2,y+1]$: son de letras sueltas. Vale (b). $\blacksquare$

*Juntas.* Una pareja de $S$ es una *junta* de $Y^*$ si $j-1$ y $j+1$ están en tramos distintos. Entonces $j-1$ es la punta final de un tramo y $j+1$ es la punta inicial del siguiente. Las juntas posibles son tres.

- La pareja alineada con el hueco 1: $j=h_1-1$ o $j=h_1$.
- La pareja alineada con el hueco 2: $j=h_2-1$ o $j=h_2$.
- La pareja *central* de (c3) o de (c4): ocupa $p-1$ y $p$, o $q+1$ y $q+2$.

**Teorema P.** Sea $S$ un origen con continuación y sin parejas partibles. Entonces $S$ tiene a lo sumo tres parejas. En toda forma de $S$, cada pareja de $S$ es una junta. Un caso mínimo tiene a lo sumo tres parejas.

*Prueba.* Por el Lema T, ninguna pareja tiene sus dos lados en un mismo tramo. Entonces toda pareja es una junta. Hay a lo sumo tres juntas. Un caso mínimo tiene continuación y no tiene parejas partibles. $\blacksquare$

**Corolario P.** Un origen con cuatro parejas o más y con continuación tiene una pareja partible.

*Tipos de hueco.* Sea $h$ un hueco de $Y^*$ y sea $P$ su pareja.

| Tipo | Pareja de $S$ | Corte de $S$ | Modo anterior | Modo posterior | Corte de $Y$ |
|---|---|---|---|---|---|
| H | ninguna alineada | la letra del lugar $h$ | I | II | $P$ |
| AI | en $h$ y $h+1$ | la pareja | I | I | $P$ |
| KP | en $h$ y $h+1$ | la pareja | I | II | $P$ y la letra del lugar $h+2$ |
| KP | en $h-1$ y $h$ | la pareja | I | II | la letra del lugar $h-1$ y $P$ |
| AII | en $h-1$ y $h$ | la pareja | II | II | $P$ |

El modo anterior es el del tramo que termina antes del hueco. El modo posterior es el del tramo que empieza después. Los modos forzados dan la tabla: con la pareja de $S$ en $h$, vale I antes; con la pareja en $h-1$, vale II después. El *corte de $Y$* tiene las letras de $Y$ entre los dos prefijos que usan los modos. El *corte de $S$* tiene las letras de $S$ entre los dos prefijos de $S$.

*Tipos de centro.*

| Centro | Caso | Corte de $S$ | Corte de $Y$ | Modos |
|---|---|---|---|---|
| — | (c1) o (c2) | nada | nada | un solo modo |
| V | (c3), $p'=p-1$ | la letra del lugar $p$ | nada | II, I |
| K1 | (c3), $p'=p-2$ | la pareja central | una letra suelta | II, I |
| W | (c4), $q'=q+1$ | la letra del lugar $q+1$ | dos letras sueltas | I, II |
| K3 | (c4), $q'=q+2$ | la pareja central | tres letras sueltas | I, II |

*Esquema.* El *esquema* de una forma es la terna: tipo del hueco 1, centro, tipo del hueco 2. Una continuación puede tener dos esquemas: en un tramo de un solo lugar pueden valer los dos modos, y la forma elige uno. El modo posterior del hueco 1 es el primer modo del centro. El modo anterior del hueco 2 es el último. El centro W o K3 pide AI en el hueco 1 y AII en el hueco 2.

**Lista de esquemas.** Sea $S$ con continuación, sin parejas partibles y con $n$ parejas. El esquema de toda forma de $S$ está en esta lista.

- $n=0$: H.V.H. Es la Proposición N de la undécima nota.
- $n=1$: AI.—.H, KP.V.H, AII.V.H, H.V.AI, H.V.KP, H.—.AII y H.K1.H. Son las formas 1, 5, 4, 3, 6, 2 y 7 de la duodécima nota, en ese orden.
- $n=2$, dos alineadas: AI.—.AI, AI.—.KP, AI.W.AII, KP.V.AI, KP.V.KP, KP.—.AII, AII.V.AI, AII.V.KP y AII.—.AII.
- $n=2$, una alineada y la central: KP.K1.H, AII.K1.H, H.K1.AI y H.K1.KP.
- $n=3$: KP.K1.AI, KP.K1.KP, AII.K1.AI, AII.K1.KP y AI.K3.AII.

Son 13 esquemas con dos parejas y 5 con tres.

*Prueba.* Cada pareja es una junta. El tipo de cada hueco y el centro fijan la terna. Contamos las ternas que cumplen las reglas de los modos. El modo posterior del hueco 1 es II con H, KP y AII, y es I con AI. El modo anterior del hueco 2 es I con H, AI y KP, y es II con AII.

- Con II y después I, el centro es V o K1: $3\cdot 3\cdot 2=18$ ternas.
- Con I y después I, el centro es —: AI en el hueco 1, y H, AI o KP en el hueco 2. Son 3 ternas.
- Con II y después II, el centro es —: H, KP o AII en el hueco 1, y AII en el hueco 2. Son 3 ternas.
- Con I y después II, el centro es W o K3: AI y AII. Son 2 ternas.

Son 26 ternas. La cantidad de parejas de $S$ es la de huecos con pareja, más una si el centro es K1 o K3. Eso da 1, 7, 13 y 5 ternas con cero, una, dos y tres parejas: las de la lista. $\blacksquare$

*Inversión.* El Lema de inversión cambia I por II y da vuelta el orden. La inversa de una forma de $S$ es una forma de $S^R$, con los tramos en el orden inverso. Lleva el esquema $t_1.c.t_2$ al esquema $\bar t_2.c.\bar t_1$, con $\overline{\mathrm{AI}}=\mathrm{AII}$, $\overline{\mathrm{H}}=\mathrm{H}$ y $\overline{\mathrm{KP}}=\mathrm{KP}$. Con dos parejas quedan 8 esquemas: AI.—.AI, AI.—.KP, AI.W.AII, KP.V.AI, KP.V.KP, AII.V.AI, KP.K1.H y AII.K1.H. Con tres quedan 4: KP.K1.AI, KP.K1.KP, AII.K1.AI y AI.K3.AII.

## 6. Criterio y bajada

Los lemas de la duodécima nota, §4 y §5, se extienden a estos esquemas. Los enunciamos. Sus pruebas son las mismas.

*Dato.* Un esquema parte a $S$ en segmentos y cortes, y a $Y$ en segmentos y cortes. Los cortes son los de las tablas de §5. Con modo inicial II, $Y$ tiene una letra suelta $y_0$ antes del primer segmento, y $\Psi_0=-\mathbf 1_{y_0}$. Con modo inicial I, $\Psi_0=0$. Con modo final I, $Y$ tiene una letra suelta después del último segmento. Un *dato* da los cortes y los conjuntos $T_k$, con $|T_k|=|B_k|$. Pide un signo para cada vector $\Phi_k$ y $\Psi_k$: $\ge 0$ del lado de un tramo de modo I, y $\le 0$ del lado de un tramo de modo II.

- **Criterio.** Si $S$ tiene un dato de un esquema, $S$ tiene continuación: los puentes dan el modo en cada tramo. Una forma $Y^*$ da un dato de su esquema.
- **Bajada.** Sea $S$ un caso mínimo con un dato de un esquema. Su estructura es mínima entre las estructuras con datos de ese esquema. Por el Criterio y el Lema T, las parejas de un caso mínimo son juntas: son cortes del esquema. Entonces la letra que sobra es suelta.

*Estado.* Esta nota no usa estos dos enunciados en ninguna prueba. No tienen prueba escrita aquí. Son el punto de partida del camino por cómputo de §8. El revisor no vio un obstáculo para probarlos. Señaló los tres detalles que este párrafo ahora dice: $\Psi_0$, el corte de $S$ y por qué las parejas son cortes.

## 7. Datos

El programa [`control_varias_parejas.cpp`](control_varias_parejas.cpp) recorre orígenes por rangos. Para cada origen con continuación mira todas sus continuaciones. Las agrupa por los lugares de las dos parejas de $Y$. En cada grupo comprueba la Proposición G con el Lema T: alguna continuación del grupo está en una forma de la lista, o alguna pareja de $S$ es partible en los dos órdenes. Decide «partible» con una búsqueda directa.

*Recorrido completo.* Todos los orígenes con hasta cuatro letras de más. Con cuatro letras de más son 9 543 900.

| Parejas | Con continuación | Con pareja partible | Sin pareja partible | Fallas |
|---|---|---|---|---|
| 0 | 936 176 | — | 936 176 | 0 |
| 1 | 3 553 492 | 3 249 996 | 303 496 | 0 |
| 2 | 3 687 796 | 3 687 796 | 0 | 0 |
| 3 | 1 179 000 | 1 179 000 | 0 | 0 |
| 4 | 56 400 | 56 400 | 0 | 0 |

La tabla es la de cuatro letras de más. Con cero, una, dos y tres letras de más pasa lo mismo: ninguna falla, y ningún origen con dos parejas o más sin pareja partible.

*Lectura.* La columna «Fallas» es un control débil con dos parejas o más. El programa acepta un grupo si alguna pareja es partible, y decide eso sin mirar formas. Con cuatro parejas ningún grupo tiene una forma de la lista: allí el control es solo el Corolario P. Con cero y con una pareja sí compara con la lista. El revisor hizo el control fuerte, con su programa: aplicó los puentes de la prueba a cada continuación y comprobó (G1) a (G4) y el Lema T. Lo hizo completo hasta tres letras de más, y en uno de cada nueve orígenes con cuatro. La columna «Sin pareja partible» es el dato nuevo: vale 0 con dos parejas o más. Por el Corolario E, eso dice: no hay casos mínimos con dos parejas o más y con hasta cuatro letras de más. El revisor de la undécima nota había dado ese dato, sin revisar.

*Con una pareja.* Los 303 496 orígenes sin pareja partible caen en los siete esquemas de la lista, y en ningún otro.

*Dato del revisor.* Su programa recorre todos los orígenes con cinco y con seis letras de más: 75 337 500 y 1 015 877 500. Ninguno tiene continuación, dos parejas o más y ninguna pareja partible. Recorre además todos los orígenes con cuatro parejas o más y con cinco o seis letras de más, los de cinco parejas con siete y los de seis parejas con ocho. No halla contraejemplos al Corolario P. Son cifras de un solo programa.

*Qué pareja se parte.* Con cuatro letras de más, por esquema. El esquema se toma con la elección de la prueba de la Proposición G: modo I en el tramo inicial si sirve a $a_1$, modo II en el tramo final si sirve a $b_2$, y el centro en el orden (c1), (c2), (c3), (c4). Con otra elección de modos fallan dos de estas frases: la de KP.V.AI y la de AII.V.AI. El revisor dio los testigos.

- AI.—.KP, KP.V.AI y KP.K1.H: la pareja del hueco KP es siempre partible. La otra no siempre.
- AII.K1.H: la pareja alineada es siempre partible. La central no siempre.
- AI.—.AI: la segunda pareja es siempre partible. La primera no siempre.
- KP.V.KP: alguna de las dos es partible. Ninguna lo es siempre.
- AI.W.AII y AII.V.AI: las dos son partibles.
- Con tres parejas, las dos alineadas son siempre partibles.

Los esquemas inversos dan lo mismo, con el orden cambiado.

*Al azar.* Con cinco y con seis letras de más, el programa mira orígenes al azar con dos parejas o más. No halla fallas. No halla orígenes sin pareja partible. Las cifras están en el registro.

Los registros están en [`varias_parejas.log`](varias_parejas.log). El programa [`suma_varias_parejas.py`](suma_varias_parejas.py) suma las partes de una corrida.

## 8. Lo que queda

*El enunciado que falta.* Todo origen con dos o con tres parejas y con continuación tiene una pareja partible. Con él, el Corolario E y el Corolario P dan: ningún caso mínimo tiene dos parejas o más. Con el Corolario U₀₁ de la duodécima nota, eso da la Hipótesis U con $K=4$: los casos mínimos serían 616.

*Camino a mano.* Por el Teorema P, alcanza mirar los 8 esquemas con dos parejas y los 4 con tres. En cada uno hay que partir una pareja y dar un dato de un esquema con una pareja menos. Los datos de §7 dicen qué pareja partir. Tres cuentas. El revisor las comprobó a mano y por cómputo. Usan los vectores $\Phi$ y $\Psi$ de la duodécima nota, §4.

- *Hueco KP.* Sea $Q$ la pareja de $S$ y sea $x$ la letra suelta del corte de $Y$. Si alguna letra de $Q$ tiene rango menor o igual que el de $x$, $Q$ es partible con la misma $Y$. Falta el caso con $x$ más liviana que las dos letras de $Q$.
- *Centro K1.* Sea $x$ la letra suelta del corte de $Y$. Si alguna letra de $Q$ tiene rango mayor o igual que el de $x$, $Q$ es partible con la misma $Y$.
- *Esquema AI.W.AII.* Sean $x$ y $x'$ las letras del corte W. Sean $\Phi_2$ y $\Psi_2$ los vectores de esa junta. Si $\Phi_2+L(P)\ge\mathbf 1_x+\mathbf 1_{x'}$, la primera pareja de $S$ es partible: la pareja $P$ pasa al lugar de $x$ y $x'$, y queda un dato de H.—.AII. Si $-\Psi_2+L(P')\ge\mathbf 1_x+\mathbf 1_{x'}$, la segunda es partible: $P'$ pasa a ese lugar, y queda un dato de AI.—.H. Falta el caso en que fallan las dos.

*Camino por cómputo.* Es el de la duodécima nota. Para cada esquema: las estructuras mínimas, sus palabras y la búsqueda directa. El programa [`estructuras_minimas.cpp`](estructuras_minimas.cpp) admite esquemas nuevos en su tabla. Faltan tres cosas. Uno: lemas de tope para los segmentos sin caja, junto a un hueco AI o AII. Dos: el modo inicial II. Tres: la búsqueda directa con varias parejas.

*Para la Pregunta W.* Sigue el pedido de la décima nota, §7: el cómputo de las fallas con dos parejas y hasta cuatro genéricas pide permiso de Alan. Ese cómputo responde W solo si vale U.

## 9. Qué no dice

- No prueba que un caso mínimo tenga a lo sumo una pareja. Prueba que tiene a lo sumo tres.
- No prueba la Hipótesis U. No responde la Pregunta W. No descarta el cuadro.
- Los datos de §7 llegan a cuatro letras de más en el recorrido del autor, y a seis en el del revisor. No son una prueba.
- Los dos enunciados de §6 no tienen prueba escrita en esta nota.
- No hay prueba general de la conjetura de Stanley ni de la Conjetura A.

## 10. Programas

- [`control_varias_parejas.cpp`](control_varias_parejas.cpp). Orden `exh K [PARTE PARTES]`: todos los orígenes con $K$ letras de más. Orden `azar K CASOS SEMILLA NMIN`: orígenes al azar con `NMIN` parejas o más.
- [`suma_varias_parejas.py`](suma_varias_parejas.py). Suma los registros de las partes.
- [`varias_parejas.log`](varias_parejas.log). Registros de las corridas.

## 11. Revisión

Un revisor independiente leyó §1 a §9. Fue Claude Opus 5.6. Rehízo las pruebas y escribió sus programas desde el texto. Abrió el programa y el registro del autor solo al final. Su informe está en [REVISION_VARIAS_PAREJAS.md](REVISION_VARIAS_PAREJAS.md). Sus programas y registros están en [revision_varias_parejas](revision_varias_parejas/).

- *Veredicto.* Los enunciados con prueba de §2 a §5 son correctos. No halló huecos graves ni contraejemplos.
- *Hallazgos.* Ninguno grave, dos medios y siete menores. Los dos medios son sobre los datos de §7. Uno: el esquema de una forma no es único, y dos frases de «Qué pareja se parte» fallaban sin fijar la elección. Dos: la columna «Fallas» controla poco con dos parejas o más. Los menores: el antecedente del Lema de inserción; tres detalles de §6; la cifra del Resumen; los puentes de largo cero; el orden de las formas con una pareja; la cuenta de las 26 ternas; y «el esquema de la forma». Esta versión los corrige todos.
- *Qué rehízo por cómputo.* El Lema de inserción, completo hasta cuatro letras de más: 350 120 460 inserciones con cuatro. La Proposición G con el Lema T, con los puentes de la prueba sobre cada continuación: completo hasta tres letras de más, y en uno de cada nueve orígenes con cuatro. La lista de esquemas: ninguna forma cae fuera, y los 18 esquemas aparecen. Con una pareja, los siete esquemas coinciden con las formas de la duodécima nota. El dato central, completo hasta seis letras de más. Las tres cuentas de §8.
- *Comparación.* Sus conteos por cantidad de parejas y sus siete cifras por esquema coinciden con [`varias_parejas.log`](varias_parejas.log).
- *Qué no cubrió.* La normalización completa con cuatro letras de más. El Criterio y la Bajada de §6, por cómputo. Los lemas de tope que faltan. El programa del autor: leyó solo las líneas que eligen el esquema. Las cantidades de grupos y las máscaras del registro. Los Teoremas U₀ y U₁. El enunciado que falta en §8 sigue sin prueba. Los textos agregados después de su informe: entre ellos, la cuenta de las 26 ternas y los párrafos corregidos de §6 y §7.
