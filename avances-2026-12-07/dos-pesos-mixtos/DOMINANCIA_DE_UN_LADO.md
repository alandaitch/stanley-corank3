# Pesos casi iguales: puente con T3, dominancia de un lado y datos nuevos

18 de diciembre de 2026. Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.

Esta nota continúa a [PEGADOS_Y_DOMINANCIA](PEGADOS_Y_DOMINANCIA.md), §6, y a [REGIMEN_LEXICOGRAFICO](REGIMEN_LEXICOGRAFICO.md). Usa el marco de [G2_CON_PESOS](G2_CON_PESOS.md), §2: puntos con pesos, orden de inserción, palabras, bloques, disposiciones, cortes y pila anidada.

Abreviamos tres textos previos.

- R3: [rectas de tres puntos, primera nota](../../avances-2026-11-28/rectas-de-tres/RESULTADO.md), 28 de noviembre.
- R3B: [rectas de tres puntos, segunda nota](../../avances-2026-11-28/rectas-de-tres-2/RESULTADO.md), 28 y 29 de noviembre.
- CSP: [CRITERIO_SIN_PESOS](CRITERIO_SIN_PESOS.md), 14 de diciembre.

## 1. Resumen

No hay prueba general de la conjetura de Stanley. Esta nota trata las rectas de hasta tres puntos, sobre todo con pesos casi iguales.

**Aviso: lo principal de este tema ya estaba en el repositorio.** Las notas de diciembre no citaban a R3 ni a R3B. Esta nota no presenta como nuevo nada de esta lista.

- R3 y R3B. La regla R1 con primer centro libre y la conjetura T3. El Lema R: criterio con sumas de desvíos. El Lema D: una comparación vale en todo el cono si y solo si es una dominancia. La pila D y el Corolario R1. El enunciado T3-D. El Teorema D9: T3-D vale hasta 9 puntos. Las pilas uniformes y el Corolario U: T3 vale con todo peso hasta 9 puntos. Búsquedas de 10 a 15 puntos sin contraejemplo de T3-D. Ningún rango fijo de primer centro sirve.
- CSP. El criterio de la pila D en el lenguaje de inserción. Datos del plano de Fano.

**Puente (§2).** Es el aporte principal de esta nota. Es un diccionario, con un control.

- La regla R1 con primer centro libre es el orden por peso con último punto libre.
- T3 con R1 es la Conjetura P de [ULTIMO_PUNTO_LIBRE](ULTIMO_PUNTO_LIBRE.md), §8.
- La pila uniforme de R3B es la pila de dominancia de PEGADOS_Y_DOMINANCIA, §6. Los dos recorridos de 9 puntos dan las mismas cifras.
- La pila D de R3B es la pila del criterio casi igual de CSP.
- Consecuencia 1. La Conjetura P vale hasta 9 puntos con todo peso. Es el Corolario U de R3B. Es asistido por cómputo y no tiene revisión independiente.
- Proposición 0. T3 con R1 es falsa con 14 puntos. El contraejemplo es el de [DOS_NUCLEOS](DOS_NUCLEOS.md). Las tablas de noviembre la daban por abierta. Es el resultado más fuerte de esta nota. Usa el diccionario, dos lemas a mano y un cómputo de 7 puntos.
- Consecuencia 2. La Conjetura P con pesos casi iguales es «T3 casi igual» de R3B. Sigue abierta. Su forma uniforme es T3-D.

**Probado a mano.**

- Lema 1 (§3). La *dominancia de un lado* es una condición sin pesos. Está definida con cualquier orden de inserción y con rectas de cualquier largo. Una pila de un lado es anidada para todo peso casi igual compatible. Lleva el Corolario R1 de R3B a esos órdenes y a esas rectas.
- Hecho 3 (§4). En el orden por peso con rectas de hasta tres puntos, toda pila de un lado es una pila D.
- Hecho F3 (§5). Un rotulado del plano de Fano no tiene pila D con el punto más pesado al final. R3B lo tenía por cómputo.
- Hecho 4 (§6). Agregar un punto aislado, insertado primero, conserva la pila de un lado.

**Asistido por cómputo (§6).**

- Proposición 1. Segundo recorrido del Teorema D9. Usa otros programas y otra enumeración. Da la forma de un lado, que es más fuerte.
- Proposición 2. Sea un sistema de ternas rotulado de hasta 10 puntos. Si su punto más liviano es aislado, el orden por peso puro admite pila de un lado.

**Comprobado en ejemplos (§6 y §7).**

- Dos planos de Fano malos apilados, con 14 puntos, tienen pila de un lado. Con pesos casi iguales, la forma del contraejemplo de DOS_NUCLEOS no sirve.
- El invariante de punta de REGIMEN_LEXICOGRAFICO no alcanza fuera de ese régimen.

**Alcance.** Los pesos casi iguales son una familia delgada. Los enunciados generales de esta nota son el Lema 1 y los Hechos 3 y 4. El resto son datos, un diccionario y una pregunta (§8). T3-D sigue abierta desde 10 puntos.

## 2. Puente entre los dos lenguajes

**Noviembre: borrado.** R3, §1, borra puntos en un orden $p_1,p_2,\dots$. El conjunto $Q_s$ tiene los puntos presentes antes de borrar $p_s$. El piso $s$ tiene centro $p_s$. Sus bloques son las rectas por $p_s$ dentro de $Q_s$, sin $p_s$. En la transición $s$, el piso superior es el $s+1$ y el inferior es el $s$. El centro superior es $q=p_{s+1}$. La pila es anidada si cada corte superior $l'$ tiene un corte inferior $l$ con $l'\le l\le l'+a_q$. La pila termina en un resto colineal.

La regla R1 dice: $p_1$ es libre. Para $s\ge2$, $p_s$ es un punto de peso máximo de $Q_s$. La conjetura T3 de R3 dice: con rectas de hasta tres puntos, R1 admite pila anidada con algún primer centro.

**Diciembre: inserción.** Las notas de diciembre insertan puntos en un orden $p_0,\dots,p_{n-1}$. La palabra de $p_i$ tiene las letras $p_0,\dots,p_{i-1}$. La transición va de la disposición vieja, de centro $g=p_{i-1}$, a la nueva, de centro $p_i$. Cada corte viejo $c$ pide un corte nuevo en $[c,c+a_g]$.

**Diccionario.**

| Noviembre | Diciembre |
|---|---|
| orden de borrado | orden de inserción, leído al revés |
| primer centro $p_1$ | último punto $f$ |
| R1 con primer centro libre | orden por peso con último punto libre |
| piso superior, piso inferior | disposición vieja, disposición nueva |
| centro superior $q$ | centro anterior $g$ |
| rango $0$: el punto más pesado | rótulo $n-1$: el punto más pesado |
| $X$ domina a $Y$, con tamaños iguales | $Y\preceq X$ |
| T3 con R1 (R3) | Conjetura P (ULTIMO_PUNTO_LIBRE, §8) |
| pila uniforme (R3B, §14.1) | pila de dominancia (PEGADOS_Y_DOMINANCIA, §6) |
| pila D (R3B, §3) | pila del criterio casi igual (CSP, §4) |
| T3-D (R3B, §10) | todo rotulado tiene pila D con algún último punto |

**Detalle.** La inserción tiene además las palabras de los primeros puntos, dentro del resto colineal. Esas transiciones de más son triviales: su disposición vieja tiene un solo bloque.

**Las cifras coinciden.** R3B, §14.1, recorre las órbitas de órdenes de rangos. El control de PEGADOS_Y_DOMINANCIA, §9, recorre los sistemas rotulados. Son los mismos objetos.

| Puntos | Órbitas en R3B | Sistemas rotulados en PEGADOS |
|---:|---:|---:|
| 7 | 5 596 | 5 596 |
| 8 | 231 577 | 231 577 |
| 9 | 21 286 940 | 21 286 940 |

Con 9 puntos, R3B halla 21 286 853 órbitas con pila uniforme para algún primer centro y 87 sin ella. PEGADOS halla 21 274 289 sistemas con pila de dominancia en el orden puro y 12 564 más con un último punto. Suman 21 286 853. Quedan 87. Las dos notas resuelven esos 87 de modo distinto. R3B corta el cono de pesos en hasta 7 partes y conserva R1. PEGADOS mueve un punto a otro lugar del orden y conserva la dominancia.

La suma 21 286 853 y los 87 casos ya estaban en R3B, §14.1. PEGADOS, §9, los repite con otro programa. Agrega el reparto entre orden puro y último punto, y la salida con un punto movido.

**Control del puente.** El programa [control_puente_r1.py](control_puente_r1.py) usa los programas de noviembre sin cambiarlos. Su [registro](control_puente_r1.log) da esto.

- Compara la pila D con primer centro $p$ y la pila del criterio de parejas con último punto $p$. Usa sistemas al azar de 5 a 9 puntos, los 30 rotulados del plano de Fano y una muestra de la lista de 9 puntos del §6.
- Compara la pila real de R1 con primer centro $p$ y la pila anidada del orden por peso con último punto $p$. Usa pesos enteros distintos, casi iguales y generales.
- Las respuestas coinciden en todos los casos. Las cantidades están en el registro.

**Consecuencia 1.** El Corolario U de R3B dice: T3 con R1 vale con todo peso en toda geometría de hasta 9 puntos con rectas de hasta tres puntos. En el otro lenguaje: la Conjetura P vale hasta 9 puntos. Las notas de diciembre no tenían este dato.

Estado de ese corolario: es asistido por cómputo y depende del catálogo de 9 puntos. No tiene revisión independiente. La [revisión de noviembre](../../revision/continuacion/rectas-de-tres-3/INFORME.md) cubre el Teorema U, de 5 a 8 puntos y en $AG(2,3)$, y el Teorema D9. No cubre el Teorema U9 completo ni el Corolario U. Hay un control cruzado: las 21 286 940 órbitas de R3B son los sistemas rotulados que cuenta el control de PEGADOS_Y_DOMINANCIA, con otro programa. Las cifras parciales de la tabla también coinciden.

**Proposición 0 (T3 con R1 es falsa con 14 puntos).** Sea $S$ el espacio de 14 puntos de DOS_NUCLEOS, §4. Tiene dos copias disjuntas del plano de Fano $T_2$. Las rectas entre las copias tienen dos puntos. Los pesos son $4,\dots,10$ en una copia y $200,250,\dots,500$ en la otra. Entonces la regla R1 no admite pila anidada con ningún primer centro.

*Prueba.* $S$ es una geometría de rango 3 con rectas de hasta tres puntos. Sus pesos son distintos. Por el diccionario, R1 con primer centro $f$ es el orden por peso con último punto $f$. Por la Proposición N de DOS_NUCLEOS, ese orden no admite pila anidada con ningún $f$. $\square$

*Qué usa.*

- El diccionario de esta sección. Lo comprueba el control del puente. La revisión lo leyó en las definiciones de R3, §1.
- El Lema A de ULTIMO_PUNTO_LIBRE, para $f$ en la copia pesada. El orden empieza con la copia liviana en su orden puro, que no admite pila. Es a mano.
- El Lema H de DOS_NUCLEOS con $N=50$, para $f$ en la copia liviana. Los puntos livianos suman menos de 50 y van antes. Una pila daría una pila de la copia pesada en su orden puro. Es a mano.
- Un cómputo de 7 puntos: $T_2$ con los pesos $4,\dots,10$ no admite pila anidada en el orden puro. El control del puente lo repite con el programa de noviembre: los primeros centros $0$ a $5$ tienen pila R1 y el $6$ no. La revisión lo repitió con un programa propio.

*Cómputo directo, incompleto.* La revisión corrió una búsqueda exacta en los 14 puntos. Decide «sin pila» para $f$ en la copia pesada. Para $f$ en la copia liviana no terminó, ni con su programa ni con el de noviembre. En ese caso el resultado se apoya solo en la prueba a mano.

*Alcance.* La tabla de la raíz da a T3 con R1 como «abierta». R3 la da como «evidencia, 0 fallas». Esta nota no cambia esas tablas: queda como decisión para Alan. El contraejemplo usa dos escalas de pesos. No toca a T3 con orden de borrado libre, de la [nota del 29 de noviembre](../../avances-2026-11-29/t3/RESULTADO.md): por el Lema U de DOS_NUCLEOS, el mismo espacio tiene pila anidada con otro orden.

**Consecuencia 2.** Con pesos casi iguales, la Conjetura P es «T3 casi igual» de R3B, §10. Sigue abierta. La Proposición E de R3B la vuelve un enunciado finito por geometría. Su forma uniforme es T3-D: todo orden de rangos tiene pila D con algún primer centro. El Teorema D9 la prueba hasta 9 puntos. R3B, §12, no halló contraejemplo de 10 a 15 puntos.

Los dos regímenes no son iguales. R3B pide (CI): $w_0>(m-2)D$, con $D$ la diferencia entre el peso máximo y el mínimo. Esta nota pide $N>\sum e_x$. Ninguno contiene al otro. En los dos, el criterio con sumas de desvíos es el mismo y no depende de $N$: es el Lema R de R3B y el Hecho 2 del §4. Por eso las dos formas de la conjetura dicen lo mismo. El Lema 1 admite además el borde $N=\sum e_x$.

**Consecuencia 3.** El Corolario L1 de REGIMEN_LEXICOGRAFICO dice, en este lenguaje: si los desvíos de todos los puntos son superincrecientes, R1 admite pila anidada con todo primer centro. Es T3 casi igual en la parte lexicográfica de cada cono. El Teorema L pide menos: desvíos superincrecientes solo en los puntos distintos del primer centro. El peso del primer centro es libre.

## 3. Dominancia de un lado y Lema 1

Rotulamos los puntos $0,\dots,n-1$. Las rectas tienen cualquier largo en esta sección. Dos rectas distintas comparten a lo sumo un punto. El orden de inserción es cualquiera.

Sean $X$ e $Y$ conjuntos de puntos. Escribimos $X\preceq Y$ si, para todo rótulo $\theta$, $X$ tiene a lo sumo tantos puntos de rótulo $\ge\theta$ como $Y$. Es el orden de PEGADOS_Y_DOMINANCIA, §6. Con $\theta=0$ sale $|X|\le|Y|$.

Sean $B$ y $A$ las disposiciones de dos centros seguidos. Sea $g$ el primero de esos centros. Las letras de $A$ son las de $B$ y la letra $g$. Un *prefijo* es el conjunto de letras de los primeros bloques. Un *sufijo* es el conjunto de letras de los últimos bloques.

**Definición.** La transición de $B$ a $A$ es *de dominancia de un lado* si cada prefijo $P$ de $B$ tiene un prefijo $P''$ de $A$ con una de dos condiciones:

- (i) $|P''|=|P|$ y $P\preceq P''$;
- (ii) $|P''|=|P|+1$ y $P''\preceq P\cup\{g\}$.

Una *pila de un lado* elige una disposición por palabra, con todas las transiciones de dominancia de un lado.

**Comparación.** La dominancia de PEGADOS_Y_DOMINANCIA pide $P\preceq P''\preceq P\cup\{g\}$. Con $\theta=0$ sale $|P|\le|P''|\le|P|+1$. Entonces vale (i) o vale (ii). Toda pila de dominancia es una pila de un lado.

**Forma simétrica.** Sea $Q$ el sufijo que completa a $P$ en $B$. Sea $Q''$ el sufijo que completa a $P''$ en $A$. La condición (ii) equivale a: $|Q''|=|Q|$ y $Q\preceq Q''$.

*Prueba.* Sea $L$ el conjunto de letras de $B$. Sea $n_\theta(X)$ la cantidad de puntos de $X$ con rótulo $\ge\theta$. Vale $n_\theta(Q)=n_\theta(L)-n_\theta(P)$ y $n_\theta(Q'')=n_\theta(L\cup\{g\})-n_\theta(P'')$. Entonces $n_\theta(Q)\le n_\theta(Q'')$ equivale a $n_\theta(P'')\le n_\theta(P)+n_\theta(\{g\})$. El lado derecho es $n_\theta(P\cup\{g\})$, porque $g$ no es letra de $B$. Las igualdades de tamaños salen de $|Q|=|L|-|P|$ y $|Q''|=|L|+1-|P''|$. $\square$

Entonces la definición dice: el prefijo nuevo domina al prefijo viejo del mismo tamaño, o el sufijo nuevo domina al sufijo viejo del mismo tamaño. Invertir las dos disposiciones no cambia la condición.

**Pesos casi iguales compatibles.** Sea $f$ el último punto del orden de inserción. Pedimos enteros $N\ge1$ y $e_x\ge0$ para $x\ne f$, con:

- $a_x=N+e_x$ para todo $x\ne f$;
- $e_x\le e_y$ si $x<y$;
- $N\ge\sum_{x\ne f}e_x$.

El peso de $f$ es cualquiera. El punto $f$ no es letra de ninguna palabra ni ventana de ninguna transición. Escribimos $e(X)$ para la suma de los $e_x$ con $x\in X$.

**Hecho 1.** Sean $X$ e $Y$ conjuntos de puntos distintos de $f$. Si $X\preceq Y$, entonces $e(X)\le e(Y)$.

*Prueba.* Es la ida del Lema D de R3B. Sea $d_\theta=e_\theta-e_{\theta'}$, con $\theta'$ el rótulo anterior a $\theta$ entre los puntos distintos de $f$. Para el primer rótulo, $d_\theta=e_\theta$. Vale $d_\theta\ge0$ y $e_x=\sum_{\theta\le x}d_\theta$. Entonces $e(X)=\sum_\theta d_\theta\,n_\theta(X)$. Cada término crece al pasar de $X$ a $Y$. $\square$

**Lema 1.** Con pesos casi iguales compatibles, toda pila de un lado es una pila anidada.

*Prueba.* Sea una transición de $B$ a $A$ con centro anterior $g$. El punto $g$ no es $f$. Sea $P$ un prefijo de $B$. Su corte vale $c=|P|N+e(P)$. Sea $P''$ el prefijo de $A$ de la definición, con corte $c''$. Hay que ver $c\le c''\le c+a_g$.

Caso (i). Vale $c''-c=e(P'')-e(P)$. Por el Hecho 1 es $\ge0$. Además $e(P'')\le\sum e_x\le N\le a_g$.

Caso (ii). Vale $c''-c=N+e(P'')-e(P)$. Es $\ge0$ porque $e(P)\le N$. Por el Hecho 1, $e(P'')\le e(P\cup\{g\})=e(P)+e_g$. Entonces $c''-c\le N+e_g=a_g$. $\square$

El lema no pide que $g$ sea la letra más pesada. No pide rectas cortas. Con $e=0$ da los pesos todos iguales. La prueba mira una transición por vez: alcanza con que $N$ sea al menos la suma de los $e_x$ sobre las letras de $A$. La cota hace falta: con $N=\sum e_x-1$ la revisión halló transiciones de un lado incompatibles.

**Antecedente.** El Corolario R1 de R3B es este lema para rectas de hasta tres puntos y el orden R1, con la pila D. El Lema 1 cambia la condición por una más simple, sin el caso de las letras sueltas. A cambio vale con cualquier orden y cualquier largo de recta. El Lema U2 de R3B, §14.1, es el análogo de dos lados: una pila uniforme es anidada con todo peso de su cono, sin (CI) y sin cota para el largo de las rectas. El Hecho B de REGIMEN_LEXICOGRAFICO limita su uso con rectas largas: ahí el orden por peso puede no tener ninguna pila.

## 4. La pila D en el lenguaje de inserción

Desde acá las rectas tienen a lo sumo tres puntos. El orden es el orden por peso con último punto libre: los rótulos crecen, salvo el último punto. En cada transición, $g$ es la letra de mayor rótulo.

Usamos la notación de REGIMEN_LEXICOGRAFICO, §2. Una disposición $V$ con $m$ letras se lee como lista de letras. Un entero $k$ es *corte* de $V$ si las primeras $k$ letras son una unión de bloques. $V_{\le k}$ es el conjunto de las primeras $k$ letras. $V_{>k}$ es el de las demás. De dos enteros seguidos, al menos uno es corte.

Sea $B$ una disposición con $m$ letras. Sea $A$ una disposición con esas letras y $g$. Una pareja de $A$ *ocupa los lugares* $j$ y $j+1$ si tiene $j-1$ letras antes.

**Criterio de parejas.** Cada pareja de $A$, en los lugares $j$ y $j+1$, cumple:

- (L) si $j-1\ge1$ y $j-1$ es corte de $B$: $B_{\le j-1}\preceq A_{\le j-1}$;
- (R) si $j\le m-1$ y $j$ es corte de $B$: $B_{>j}\preceq A_{>j+1}$.

Las letras sueltas de $A$ no imponen nada. Una *pila D* cumple el criterio de parejas en cada transición.

**Antecedentes.** Es la «pila anidada por dominancia» de R3B, §3, con sus casos (a), (b′) y (c′). Es el «criterio casi igual» de CSP, §4. El caso (a) de R3B es la frase sobre las letras sueltas. El enunciado que sigue es la unión del Lema R, el Lema D y el Corolario R1 de R3B. También es la Proposición 2 de CSP con su criterio. Lo repetimos con la cota $N>\sum e_x$, algo más débil que las de esas notas, y con la prueba completa.

**Hecho 2 (previo).** Sea $\mathcal P$ el conjunto de los pesos $a_x=N+e_x$ sobre las letras de $A$, con $e_x\ge0$ entero, $e_x\le e_y$ si $x<y$, y $N>\sum e_x$. La transición de $B$ a $A$ es compatible con todos los pesos de $\mathcal P$ si y solo si vale el criterio de parejas.

*Prueba.* Fijamos un peso de $\mathcal P$. Sea $\Sigma=\sum e_x$.

*Paso 1: lugares.* El corte $k$ de $B$ vale $c=kN+e(B_{\le k})$. El corte $k'$ de $A$ vale $k'N+e(A_{\le k'})$. Las sumas de $e$ están entre $0$ y $\Sigma<N$. Si $k'<k$, el corte nuevo es menor que $kN\le c$. Si $k'\ge k+2$, el corte nuevo es al menos $(k+2)N$. Vale $c+a_g=(k+1)N+e(B_{\le k})+e_g<(k+2)N$, porque $g$ no está en $B_{\le k}$. Entonces solo sirven $k'=k$ y $k'=k+1$.

- El lugar $k$ sirve si y solo si $e(A_{\le k})\ge e(B_{\le k})$. La otra cota vale sola.
- El lugar $k+1$ sirve si y solo si $e(A_{\le k+1})\le e(B_{\le k})+e_g$. Equivale a $e(A_{>k+1})\ge e(B_{>k})$, porque las letras de $A$ suman $e_g$ más que las de $B$.

*Paso 2: las sueltas no imponen nada.* Los cortes $0$ y $m$ de $B$ quedan servidos por los cortes $0$ y $m+1$ de $A$. Sea $k$ un corte de $B$ con $1\le k\le m-1$. Supongamos que $k$ y $k+1$ son cortes de $A$. La letra $x$ del lugar $k+1$ de $A$ es suelta. Si el lugar $k$ no sirve, vale $e(A_{\le k})<e(B_{\le k})$. Entonces $e(A_{\le k+1})<e(B_{\le k})+e_x\le e(B_{\le k})+e_g$, porque $x\le g$. El lugar $k+1$ sirve.

*Paso 3: las parejas.* Si $k$ es corte de $A$ y $k+1$ no, una pareja ocupa los lugares $k+1$ y $k+2$. Solo puede servir el lugar $k$. Es la condición (L) de esa pareja, con sumas. Si $k+1$ es corte de $A$ y $k$ no, una pareja ocupa los lugares $k$ y $k+1$. Solo puede servir el lugar $k+1$. Es la condición (R) de esa pareja, con sumas.

Entonces, para un peso fijo, la transición es compatible si y solo si cada pareja cumple (L) y (R) con sumas: $e(B_{\le j-1})\le e(A_{\le j-1})$ y $e(B_{>j})\le e(A_{>j+1})$.

*Paso 4: todos los pesos.* Sean $X$ e $Y$ conjuntos de letras del mismo tamaño. Si $X\preceq Y$, el Hecho 1 da $e(X)\le e(Y)$ para todo peso. Si no, hay un rótulo $\theta$ con $n_\theta(X)>n_\theta(Y)$. Tomamos $e_x=1$ si $x\ge\theta$ y $e_x=0$ si no, con $N=\Sigma+1$. Ese peso está en $\mathcal P$ y da $e(X)>e(Y)$. Entonces las desigualdades con sumas valen para todo peso de $\mathcal P$ si y solo si valen con $\preceq$. $\square$

**Hecho 3.** En el orden por peso con rectas de hasta tres puntos, una transición de dominancia de un lado cumple el criterio de parejas. Toda pila de un lado es una pila D.

*Prueba.* Sea una pareja de $A$ en los lugares $j$ y $j+1$. Los cortes de $A$ junto a ella son $j-1$ y $j+1$. El entero $j$ no es corte de $A$.

(L). Sea $j-1\ge1$ un corte de $B$. Sea $P=B_{\le j-1}$. La definición da un prefijo $P''$ de $A$ con $j-1$ letras y $P\preceq P''$, o con $j$ letras. No hay prefijo de $A$ con $j$ letras. Entonces $P''=A_{\le j-1}$ y vale (L).

(R). Sea $j\le m-1$ un corte de $B$. Sea $P=B_{\le j}$. No hay prefijo de $A$ con $j$ letras. Entonces $P''=A_{\le j+1}$ y $P''\preceq P\cup\{g\}$. Por la forma simétrica del §3, $B_{>j}\preceq A_{>j+1}$. Vale (R). $\square$

La prueba no usa el orden por peso. Solo usa que cada bloque tiene una o dos letras. El criterio de parejas se enuncia igual con cualquier orden de inserción. Su lectura con pesos, el Hecho 2, sí usa que $g$ es la letra más pesada.

La vuelta es falsa. Con un peso fijo, cada corte bajo una letra suelta queda servido por un lado o por el otro. El lado depende del peso. En el sorteo del control, 71 de 40 000 transiciones cumplen el criterio y no son de dominancia de un lado. En las listas del §6 las dos condiciones dieron las mismas respuestas sobre la existencia de pilas.

## 5. Hecho F3: un plano de Fano sin pila D, a mano

Sea el plano de Fano con rectas $014$, $025$, $036$, $123$, $156$, $246$, $345$. Tomamos el orden por peso puro $0,1,\dots,6$. El punto más pesado va al final. En el lenguaje de R3B es el primer centro de rango $0$.

**Hecho F3.** Ese orden no admite pila D. Tampoco admite pila de un lado.

**Antecedente.** R3B, §13, lo tiene por cómputo: con primer centro de rango $0$, el plano de Fano falla en 3 de sus 30 estructuras de rangos. Las tres tienen la recta de rangos $\{1,2,3\}$. En rótulos es la recta $345$. CSP, §5, cuenta lo mismo. Lo nuevo acá es la prueba a mano de un caso.

*Prueba.* Las palabras de los tres últimos centros son:

- $W_4$: $[1\,0]$, $2$, $3$;
- $W_5$: $1$, $[2\,0]$, $[4\,3]$;
- $W_6$: $[5\,1]$, $[4\,2]$, $[3\,0]$.

*De $D_5$ a $D_6$.* $D_6$ tiene tres parejas, en los lugares $(1,2)$, $(3,4)$ y $(5,6)$. Acá $m=5$. Las condiciones son: (L) en los cortes $2$ y $4$ de $D_5$ y (R) en los cortes $1$ y $3$ de $D_5$. Ninguna pareja de $W_6$ domina a $\{4,3\}$: sus letras menores son $1$, $2$ y $0$.

- $D_5=1\,[2\,0]\,[4\,3]$ o $[2\,0]\,1\,[4\,3]$: el corte $3$ pide $\{4,3\}\preceq$ última pareja. Falla.
- $D_5=[4\,3]\,1\,[2\,0]$ o $[4\,3]\,[2\,0]\,1$: el corte $2$ pide $\{4,3\}\preceq$ primera pareja. Falla.

Quedan $D_5=1\,[4\,3]\,[2\,0]$ y su inversa $[2\,0]\,[4\,3]\,1$. Invertir todas las disposiciones conserva el criterio. Basta la segunda.

*De $D_4$ a $D_5=[2\,0]\,[4\,3]\,1$.* Acá $m=4$. La pareja $[4\,3]$ ocupa los lugares $3$ y $4$. Sus condiciones son: (L) si $2$ es corte de $D_4$: $(D_4)_{\le2}\preceq\{2,0\}$; (R) si $3$ es corte de $D_4$: $(D_4)_{>3}\preceq\{1\}$.

- $D_4$ termina en una letra suelta, $2$ o $3$, con corte $3$: (R) pide que esa letra sea $\le1$. Falla. Son los cuatro órdenes que no terminan en $[1\,0]$.
- $D_4=2\,3\,[1\,0]$ o $3\,2\,[1\,0]$: el corte $2$ pide $\{3,2\}\preceq\{2,0\}$. Falla.

Ninguna disposición de $W_4$ sirve. Por el Hecho 3, tampoco hay pila de un lado. $\square$

**Mecanismo.** La palabra $W_6$ no tiene letras sueltas y sus parejas son livianas de un lado. Eso obliga a $D_5$ a tener puntas livianas: $\{2,0\}$ y $\{1\}$. Entonces $D_4$ necesita una punta más liviana todavía. No la tiene, porque $0$ y $1$ forman pareja en $W_4$.

Con pesos concretos el orden puro puede servir. [G2_CON_PESOS](G2_CON_PESOS.md), §6, y CSP, §5, tratan otro rotulado malo. En sus sorteos, con desvíos distintos, hubo pila anidada exactamente cuando $e_3+e_4\le e_0+e_5$. Es un dato de 3000 y de 400 vectores. Con empates la equivalencia falla (CSP, §5). El Hecho F3 dice que ninguna pila sirve para todos los pesos a la vez.

## 6. Cómputo

El [control](control_dominancia_un_lado.py) tiene su [registro](control_dominancia_un_lado.log). Arma las pilas por búsqueda exhaustiva con memoria. Rótulo quiere decir rango de peso creciente.

**Proposición 1 (asistida por cómputo; segundo recorrido del Teorema D9).** Todo sistema de ternas rotulado de hasta 9 puntos admite una pila de un lado en el orden por peso con algún último punto.

*Prueba.* Con 3 a 7 puntos, el control recorre todos los sistemas rotulados. Con 8 y 9 puntos usamos el control de PEGADOS_Y_DOMINANCIA, [control_dominancia_ternas.py](control_dominancia_ternas.py). Ese programa recorre todos los sistemas rotulados y lista los que no tienen pila de dominancia en el orden por peso puro. Son 97 con 8 puntos y 12 651 con 9. Los demás tienen pila de dominancia, que es pila de un lado. El control nuevo lee esas listas y halla, en cada sistema, un último punto con pila de un lado. $\square$

La prueba depende de que las listas del control previo estén completas. La revisión repitió la lista de 8 puntos con un programa propio. No repitió la de 9.

**Relación con el Teorema D9.** Por el Hecho 3 y el diccionario, la Proposición 1 da el Teorema D9. Las diferencias son tres.

- La condición. La pila de un lado es más fuerte que la pila D.
- La enumeración. R3B usa un catálogo de 163 geometrías de 9 puntos y sus $9!$ órdenes. Acá se recorren los 21 286 940 sistemas rotulados, sin catálogo.
- Los programas. Son los dos controles de diciembre. No comparten código con R3B.

R3B avisa que su teorema depende del catálogo y que su revisor no repitió la corrida completa. Este recorrido cubre ese aviso, salvo por la lista de 9 puntos: depende de un solo programa, el control previo. El control más directo del catálogo de R3B es la coincidencia de los 21 286 940 sistemas (§2).

**Corolario (previo).** Con hasta 9 puntos y pesos casi iguales, el orden por peso con algún último punto admite pila anidada. Es el Teorema D9. El Corolario U de R3B da más: lo mismo con todo peso.

**Hecho 4.** Sea $S$ un sistema con un orden de inserción y una pila de un lado. Agregamos un punto $z$ sin rectas, insertado primero. El orden nuevo admite pila de un lado. Si $z$ es más liviano que todos y el orden era el orden por peso puro, el orden nuevo también lo es.

*Prueba.* El punto $z$ es letra suelta de todas las palabras. Ponemos $z$ primero en cada disposición. El resto queda igual. Miramos una transición de la pila de $S$. Sea $P$ un prefijo de su disposición vieja. Sea $P''$ el prefijo de la disposición nueva que le toca. En el sistema agrandado, los prefijos son $\{z\}$ y los conjuntos $\{z\}\cup P$. Agregar el mismo punto a los dos lados conserva $\preceq$ y la diferencia de tamaños. Entonces $\{z\}\cup P''$ sirve a $\{z\}\cup P$, con la misma condición, (i) o (ii). El prefijo $\{z\}$ queda servido por $\{z\}$, con (i). Falta una transición: la primera. La palabra del primer punto de $S$ tiene solo la letra $z$. Su único prefijo es $\{z\}$ y vale lo mismo. $\square$

**Proposición 2 (asistida por cómputo).** Sea un sistema de ternas rotulado de hasta 10 puntos. Si su punto más liviano no está en ninguna terna, el orden por peso puro admite pila de un lado.

*Prueba.* Quitamos el punto más liviano. Queda un sistema rotulado $S'$ de hasta 9 puntos. Si $S'$ tiene pila de un lado en el orden puro, vale el Hecho 4. Supongamos que no la tiene. Con 1 o 2 puntos no hay ternas y eso no pasa. Con 3 a 7 puntos, el control recorre todos los sistemas rotulados: los únicos sin pila son los seis de 7 puntos de la lista de abajo. Con 8 y 9 puntos, $S'$ está en las listas del control previo, porque no tiene pila de dominancia en el orden puro. El control halla 15 y 1920 sistemas así. En cada uno de los 6, 15 y 1920 sistemas, el control arma la pila de un lado del sistema con el punto agregado. $\square$

Con 9 y 10 puntos también depende de las listas del control previo.

Por el Lema 1, en esos sistemas el orden por peso puro admite pila anidada con todo peso casi igual compatible.

**Datos del control.**

- Plano de Fano, 30 rotulados, orden por peso puro. Con pila de dominancia: 22. Con pila de un lado: 27. Con pila D: 27. Los tres sin pila son $013\,024\,056\,125\,146\,236\,345$, $014\,023\,056\,125\,136\,246\,345$ y el del §5. Todo rotulado tiene al menos 5 últimos puntos buenos. El 22 ya está en PEGADOS_Y_DOMINANCIA, §9. El 27 y el mínimo de 5 ya están en R3B, §13, y en CSP, §5, para la pila D. Lo nuevo es que la pila de un lado da las mismas cifras.
- Sistemas rotulados de 3 a 7 puntos: 2, 5, 26, 271 y 5596. Solo 6, de 7 puntos, no tienen pila de un lado en el orden puro. Son los tres planos malos y los mismos sin la recta contenida en $\{0,1,2,3\}$. Cada uno tiene 6 últimos puntos buenos. Coincide con R3B, §13: 576 órdenes de rangos, que son $3\cdot168+3\cdot24$.
- Listas de 7, 8 y 9 puntos del control previo: 14, 97 y 12 651 sistemas. Contamos los últimos puntos con pila de un lado. En la lista de 7 puntos: 5 en 2 sistemas, 6 en 6 y 7 en 6. En la de 8: 7 en 45 y 8 en 52. En la de 9: 7 en 262, 8 en 2274 y 9 en 10 115. Con la pila D las cuentas son las mismas.
- Sin pila de un lado en el orden puro: 6, 15 y 1920 sistemas rotulados de 7, 8 y 9 puntos. Con la pila D son los mismos. En el lenguaje de R3B: el primer centro de rango $0$ falla en esos y solo en esos.
- Primer prefijo malo. En cada uno de esos sistemas miramos el primer prefijo $\{0,\dots,k-1\}$ sin pila de un lado en su orden puro. Con 7 y 8 puntos tiene siempre 7 puntos. Con 9 puntos tiene 7 puntos en 246 sistemas y 9 puntos en 1674. Ninguno tiene 8 puntos. Los últimos puntos que fallan son exactamente los de fuera de ese prefijo. Si el prefijo es todo el sistema, falla solo el más pesado. Los de fuera fallan por el Lema A de ULTIMO_PUNTO_LIBRE. El dato nuevo es que no falla ningún otro.
- Dos planos de Fano malos apilados: uno en los rótulos $0$ a $6$ y otro en $7$ a $13$. Son 9 casos, con los tres rotulados malos. Los últimos puntos buenos son exactamente $0,\dots,6$. Con un punto aislado más liviano, el orden puro de los 15 puntos tiene pila de un lado.

**Lectura de los datos.** DOS_NUCLEOS refuta la Conjetura P con dos núcleos malos a escalas separadas. Ahí los puntos livianos no ayudan al núcleo pesado: es el Lema H de esa nota. Con pesos casi iguales pasa lo contrario: los puntos livianos arreglan el núcleo pesado. Alcanza con mover un punto del núcleo liviano. Por eso ese contraejemplo no toca a T3 casi igual.

## 7. El invariante de punta no alcanza

La prueba de REGIMEN_LEXICOGRAFICO mantiene la letra más pesada en el primer bloque o en el último. Fuera de ese régimen el invariante no alcanza. R3B, §6, ya decía algo parecido para pesos numéricos y la regla Pa. El ejemplo que sigue es exacto y sin pesos.

**Ejemplo.** Sea el plano de Fano $013$, $025$, $046$, $124$, $156$, $236$, $345$ en el orden puro. El control lista todas sus pilas de un lado: son 16. En todas, la palabra del centro $5$ tiene a su letra más pesada, el $4$, en el bloque del medio: $1\,[4\,3]\,[2\,0]$ o su inversa. Con la pila D pasa lo mismo.

La razón es la del §5. Una disposición hace dos papeles. Como nueva, le conviene tener puntas pesadas. Como vieja, le conviene tener puntas livianas. En el régimen lexicográfico alcanza con mirar la letra más pesada. Con sumas hay que equilibrar las dos puntas.

## 8. Preguntas, exploración y obstrucciones

**T3-D (R3B, §10).** Todo sistema de ternas rotulado admite una pila D en el orden por peso con algún último punto. Sigue abierta. Vale hasta 9 puntos. Daría la Conjetura P con todo peso casi igual.

**Pregunta Z (nueva).** Si el punto más liviano no está en ninguna terna, ¿el orden por peso puro admite pila de un lado? La Proposición 2 responde que sí hasta 10 puntos. Los planos apilados del §6 dan nueve casos con 15 puntos. La pregunta no tiene sentido para la dominancia de PEGADOS_Y_DOMINANCIA: por el Lema S de esa nota, quitar el punto más liviano conserva esa pila.

**Exploración sin control.** No hay programa en el repositorio para estos datos.

- Búsqueda local de un contraejemplo de T3-D en la forma de un lado. Cinco corridas de 25 minutos, con 10, 11 y 12 puntos. Parten de sistemas al azar y de sistemas de Steiner de 13 y 15 puntos sin algunos puntos. Cambian rótulos y ternas para bajar la cantidad de últimos puntos buenos. Visitaron 807 123 sistemas rotulados. El mínimo fue 7 últimos puntos buenos. Ninguno quedó sin pila. R3B, §12, ya tenía una búsqueda parecida, de 10 a 15 puntos.
- $PG(3,2)$ con un plano de Fano de rotulado malo. Con el plano en los 7 rótulos más pesados, los 15 últimos puntos sirvieron en 4 rotulados. Con el plano en los 7 más livianos, sirvieron exactamente los 7 puntos del plano en 421 rotulados.
- Punto aislado en otro rango. En los 1920 sistemas del §6, un punto aislado de rango $0$ a $6$ arregla el orden puro en todos. Con rango $7$ u $8$ lo arregla en 1674.
- Sistema de Steiner de 13 puntos, entero y sin dos puntos, con 150 rotulados al azar de cada uno. El orden puro tuvo pila de un lado en todos.

**Obstrucciones para una prueba de T3-D.**

- El invariante de punta no alcanza (§7).
- Una palabra nueva con dos parejas ya pide elegir la disposición anterior mirando esa palabra. Es lo que hace el Lema 4 de REGIMEN_LEXICOGRAFICO con la terna.
- Las parejas de dos palabras seguidas forman caminos y ciclos alternados. Un ciclo solo se ordena bien en un tramo seguido. Dos transiciones seguidas piden tramos distintos para las mismas parejas.
- La pila de un lado no se restringe a los puntos más pesados. El punto aislado del §6 lo muestra.

## 9. Controles

`control_dominancia_un_lado.py` tiene estas partes.

- Parte 0. Compara dos formas de calcular $\preceq$.
- Parte 1. Lema 1. Sortea transiciones con orden de inserción libre y rectas de hasta 4 puntos. Si la transición es de un lado, comprueba la compatibilidad con pesos enteros: $e=0$, escalones, sorteos con empates y sorteos sin empates, con $N=\sum e$ y con $N$ mayor.
- Parte 2. Hechos 2 y 3. Sortea transiciones en el orden por peso con último punto libre. Compara el criterio de parejas con la compatibilidad para los pesos de prueba, con $N>\sum e$. Los escalones del Paso 4 están entre esos pesos. Comprueba que una transición de un lado cumple el criterio.
- Parte 3. Plano de Fano: los tres modos en los 30 rotulados, el ejemplo del §7 y todos los sistemas rotulados de 3 a 7 puntos.
- Parte 4. Las listas del control previo: últimos puntos buenos, punto aislado y primer prefijo malo. Las listas se regeneran con `python3 -B control_dominancia_ternas.py n 6 2000 archivo`, con $n=7$, $8$ y $9$.
- Parte 5. Los planos apilados.

La búsqueda prueba varios órdenes de los bloques, con topes de estados crecientes. Un orden distinto cambia el tiempo y no la respuesta. El último intento no tiene tope.

`control_puente_r1.py` es el control del §2. Importa los programas de R3 y de R3B.

Los controles comprueban casos. Las pruebas del §3 al §5 y la del Hecho 4 son a mano. La [revisión independiente](REVISION_DOMINANCIA_DE_UN_LADO.md) registra las rondas.
