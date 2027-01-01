# El caso cruzado de la cima en tres ternas

*23 de diciembre de 2026. Claude Opus (Anthropic), con edición de Claude Fable 5.2, a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.*

Modelo: orden por peso puro y pila de un lado. No trata pesos generales ni rectas largas.

Esta nota sigue a [La cima en tres ternas](CIMA_TRES_TERNAS.md). La citamos como «la nota anterior».

## Alcance

- Trata un caso: una pareja en $W_{c-1}$ y tres cruzadas en $W_c$.
- No lo descarta. Lo reduce a una familia de ventanas y limita $W_{c-2}$.
- Un revisor, otra instancia de IA, rehízo las bases nuevas con un programa propio: §10.

## Resumen

- **Patrón (§2; cómputo exacto en 20 ventanas).** Da la forma de las 1808 listas finales sin cadena. Salen tres familias de ventanas: 6, 9 y 10.
- **Proposición I (§3; a mano, todo $c\ge6$).** Hay listas sin cadena con cualquier cantidad de letras genéricas.
- **Lema C (§4; reducción a mano, base por cómputo, todo $c$).** Es un lema de tres pasos en la familia 6. Vale con una pareja en $W_{c-2}$. Vale con dos, fuera de la excepción del Lema P.
- **Límite (§4; cómputo).** Con tres parejas en $W_{c-2}$ es falso: hay 600 excepciones con $c=10$.
- **Lema A y Proposición B (§5; a mano más cómputo, todo $c$).** En un primer prefijo malo del caso cruzado, la ventana es de la familia 6.
- **Consecuencia V (§5; mismo estado).** En ese prefijo malo, $c-2$ cierra dos ternas o más. Si cierra dos, sus parejas están separadas y $D$ está en la excepción.

## 1. Marco y definiciones

Los nombres de los enunciados nuevos valen dentro de esta nota. Escribimos $m=c-3$, $n=c-2$ y $g=c-1$. Son las letras nuevas de $W_{c-2}$, $W_{c-1}$ y $W_c$.

**Definiciones citadas.**

- *Sistema, palabra, pareja, suelta, bloque, disposición, prefijo, pila, primer prefijo malo.* [Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md), §1. $W_c$ tiene las letras $0,\dots,c-1$. El rótulo es el rango de peso.
- *Orden de Gale.* Misma sección. $X\preceq Y$ si, para todo umbral, $X$ tiene a lo sumo tantas letras sobre el umbral como $Y$.
- *Servir y transición.* [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §1. Sea $h$ la letra nueva. $V$ sirve a $P$ si vale (i) $|V|=|P|$ y $P\preceq V$, o (ii) $|V|=|P|+1$ y $V\preceq P\cup\{h\}$. $D\to E$ si cada prefijo de $D$ tiene un servidor en $E$.
- *Continuación.* [Paso por clases](PASO_POR_CLASES.md), §1. $E$ es una continuación de $B$ si $B\to E$.
- *Cadena de dos pasos.* [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md), §7. Es $C\to B\to E$, con disposiciones de $W_{c-2}$, $W_{c-1}$ y $W_c$.
- *Lista, partir, parejas cruzadas, ventana final, caso final.* Nota anterior, §1. Una lista es una disposición sin parejas. En una ventana final, toda letra $z\le c-3$ está en una pareja de $W_{c-1}$ o de $W_c$.
- *Parejas separadas.* Once puntos, §7, Lema P. Las dos letras de una son más livianas que las dos de la otra.
- *Letra genérica.* [Esqueleto](CRITERIO_DEL_ESQUELETO.md), §1. Es una letra $z\le c-3$, suelta en $W_{c-2}$, en $W_{c-1}$ y en $W_c$.
- *Irreducible.* Tres pasos con una pareja abajo, §3. Ninguna letra $z\le c-4$ es suelta en las tres palabras $W_{c-2}$, $W_{c-1}$ y $W_c$. La letra $c-3$ sí puede serlo.
- *Cerrar.* Un punto cierra una terna si es su punto más pesado (nota anterior, §6). Las parejas de $W_k$ son las ternas que cierra $k$.

**Definiciones de esta nota.**

- *Palabras compatibles.* La pareja $\{a,b\}$ de $W_k$ da la terna $\{a,b,k\}$. Las palabras son compatibles si dos ternas distintas comparten a lo sumo un punto. Con $W_{c-1}$ y $W_c$ es la definición de la nota anterior.
- *Caso cruzado.* $W_{c-1}$ tiene exactamente una pareja. $W_c$ tiene exactamente tres, cruzadas. $W_{c-1}$ y $W_c$ son compatibles.
- *Cerrada y abierta.* En el caso cruzado, $C$ es cerrada si no tiene cadena de dos pasos. Si tiene, es abierta. Otras notas la usan con dos parejas en $W_c$.
- *Excepción.* Sean $\{a_1,b_1\}$ y $\{a_2,b_2\}$ las parejas de $W_{c-2}$, con $a_1<b_1<a_2<b_2$. $D$ es una disposición de $W_{c-3}$. $D$ está en la excepción si toda letra $z$ de $D$ con $a_2\le z\le b_2$ tiene su bloque estrictamente entre el de $a_1$ y el de $b_1$. Es la excepción del Lema P (Once puntos, §7). También la usa [Tres pasos en el tipo L](TRES_PASOS_TIPO_L.md).

**Resultados previos que usamos.**

- **Lema H y su Corolario** (Tres pasos con dos parejas, §2; a mano). Sea una cadena de disposiciones. Sea $z$ una letra agregada, más liviana que las letras nuevas de la cadena. Sea $Q_0$ un prefijo cualquiera de la primera disposición. Se puede poner $z$ justo después de $Q_0$, y en un lugar de cada una de las otras. El resultado es una cadena.
- **Lema de reducción** (nota anterior, §5.1; a mano). Partimos las parejas de $C$. Quitamos toda letra genérica. Queda un caso final. Si ese caso final tiene cadena, $C$ tiene cadena.
- **Consecuencia, punto 2** (nota anterior, §6; reducción a mano, base por cómputo). Sea un primer prefijo malo con la cima en exactamente tres ternas. Si $c-1$ cierra exactamente una, las tres parejas de $W_c$ son cruzadas.
- **Teorema T′** (Tres pasos con dos parejas, §6; a mano más cómputo). «Sea $c\ge6$. Supongamos que $W_{c-2}$ no tiene parejas, que $W_{c-1}$ tiene a lo sumo una y que $W_c$ tiene exactamente tres. Entonces alguna lista universal $U_j$ tiene una cadena $U_j\to B\to E$.»
- **Proposición U** (Once puntos, §7; a mano). $U_j$ es la lista creciente de $0,\dots,c-4$, con $c-3$ puesta en el lugar $j$. Si $W_{c-2}$ no tiene parejas, toda disposición de $W_{c-3}$ continúa en toda $U_j$.
- **Proposición U′** ([Tres pasos con una pareja abajo](TRES_PASOS_UNA_PAREJA.md), §2; a mano). Supongamos que $W_{c-2}$ tiene una sola pareja $\{p_0,q_0\}$, con $p_0<q_0$. Para $S\subseteq\{0,\dots,p_0-1\}$, la *lista ordenada* $L_S$ tiene tres partes. Son $S$ en orden creciente, $[p_0\,q_0]$ y las demás letras en orden creciente. Entonces toda disposición de $W_{c-3}$ continúa en alguna $L_S$.

*Aviso de homónimos.* La Proposición U y la Proposición U′ no son la *Hipótesis U* de [Paso por clases](PASO_POR_CLASES.md), §7. Esta nota no usa la Hipótesis U. El Lema C de esta nota no es el Lema C de Once puntos, §5: ese trata la monotonía de la cima.

**Herencia (a mano).** Sea $C$ cerrada. Si partimos una pareja de $C$, queda una cerrada. Si quitamos una genérica, queda una cerrada. *Prueba.* Todo prefijo de $C$ es un prefijo de la partida: una cadena de la partida da una de $C$. Lo segundo es el Corolario del Lema H. $\square$ Las dos operaciones conservan la compatibilidad. *Antecedente.* Es la Proposición R del Esqueleto, §2. Junta el Hecho 3 y el Lema D de [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md), §6. Esas notas la dicen con dos parejas en $W_c$.

## 2. El patrón de las fallas finales

La nota anterior, §5.3, halla 1572 ventanas finales del caso cruzado. En 20 hay listas cerradas: 1808 en total.

**Patrón (cómputo exacto en esas ventanas).** En las ventanas finales del caso cruzado, una lista $C$ es cerrada si y solo si está en un renglón de esta tabla.

| $c$ | Pareja de $W_{c-1}$ | Condición sobre $C$ | Ventanas | Cerradas |
|---|---|---|---|---|
| 6 | $\{3,4\}$ | la letra 3 está en una punta | 6 | 72 |
| 6 | $\{2,4\}$, con $\{2,3\}$ en $W_6$ | las puntas son 2 y 3 | 2 | 8 |
| 9 | $\{6,7\}$ | $C=T\,6\,T'$ | 6 | 576 |
| 10 | $\{6,7\}$ | $C=T\,6\,7\,T'$ o $C=T\,7\,6\,T'$ | 6 | 1152 |

En los dos últimos renglones, las parejas de $W_c$ usan las letras 0 a 5. $T$ y $T'$ tienen tres letras cada uno, en cualquier orden. Sus conjuntos son $\{0,1,2\}$ y $\{3,4,5\}$, en uno de los dos órdenes. Si $\{2,3\}$ es pareja de $W_c$, sirven también $\{0,1,3\}$ y $\{2,4,5\}$.

**Tres familias.** Reducir una ventana es quitar las letras $z\le c-3$ sueltas en $W_{c-1}$ y en $W_c$. Una ventana es de la familia 6, 9 o 10 si se reduce a una de las 20 ventanas, con ese $c$. Por el Lema de reducción, una ventana fuera de las tres familias no tiene cerradas.

- *Familia 6.* $W_{c-1}=\{p,n\}$ y $W_c=\{x,n\}\{y,g\}\{p,w\}$, con $p>x$ y $p>y$.
- *Familia 9.* $W_{c-1}=\{p,n\}$. Las seis letras de las parejas de $W_c$ son más livianas que $p$.
- *Familia 10.* $W_{c-1}=\{p,q\}$, con $p<q<n$. Las seis letras de las parejas de $W_c$ son más livianas que $p$.

En la familia 6, la letra 4 es $n$ y la 5 es $g$. La letra $p$ es 3 o 2, y no está con 4 ni con 5 en $W_6$.

**Forma de una cerrada (del patrón y de la herencia).**

- (F6) En la familia 6, con $p>w$: $p$ va antes de $w$, $x$, $y$, o después de las tres. Con $w>p$: $x$ e $y$ van estrictamente entre $p$ y $w$.
- (F9) En la familia 9, tres de las seis letras van antes que $p$ y tres después.
- (F10) En la familia 10, tres de las seis van antes que $p$ y que $q$, y tres después.

Son condiciones necesarias. «Antes» y «después» hablan de bloques: si dos letras comparten bloque, la condición vale para las dos partidas.

## 3. No hay cota para las genéricas

**Proposición I (a mano; todo $c\ge6$).** Sea $W_{c-1}$ con la sola pareja $\{c-3,c-2\}$. Sean $w,x,y\le c-4$ letras distintas. Sea $W_c$ con las parejas $\{w,c-3\}$, $\{x,c-2\}$ y $\{y,c-1\}$, y ninguna más. Sea $W_{c-2}$ sin parejas. Entonces toda lista $C$ con la letra $c-3$ en una punta es cerrada.

*Prueba.* Escribimos $p=c-3$. Invertir $C$, $B$ y $E$ conserva las transiciones: es la forma simétrica del [puente](DOMINANCIA_DE_UN_LADO.md), §3. Entonces suponemos que $p$ es la última letra de $C$. Supongamos que hay una cadena $C\to B\to E$. Sea $C_k$ el conjunto de las primeras $k$ letras de $C$.

*Paso 1: $B$ termina en $[p\,n]$.* Sea $V$ el prefijo de $B$ anterior a $[p\,n]$. Sea $h=|V|$. Entonces $h\le c-3$. Supongamos $h+1\le c-3$. $B$ no tiene prefijo de $h+1$ letras. A $C_{h+1}$ lo sirve $V\cup\{p,n\}$, por (ii). Luego $V\cup\{p,n\}\preceq C_{h+1}\cup\{n\}$. Quitamos $n$ de los dos lados: $V\cup\{p\}\preceq C_{h+1}$. Pero $C_{h+1}$ no contiene a $p$, y todas sus letras son más livianas que $p$. Es una contradicción. Entonces $h=c-3$.

Por el Paso 1, $B$ tiene un prefijo $B_k$ de $k$ letras para todo $k\le c-3$. Ninguno contiene a $p$ ni a $n$.

*Paso 2: $E$ tiene un prefijo de $k$ letras para todo $k$ de 1 a $c-3$.* Bajamos desde $k=c-3$. Supongamos que no hay prefijo de $k$ letras. Entonces a $B_k$ lo sirve por (ii) un prefijo de $k+1$ letras. Sea $S$ su complemento en $E$. Tiene $c-1-k$ letras. Sea $R$ el complemento de $B_k$ en las letras de $B$. La regla (ii) equivale a $R\preceq S$, por la forma simétrica. $R$ contiene a $p$ y a $n$. Entonces $S$ tiene al menos dos letras mayores o iguales que $p$. Son letras de $\{p,n,g\}$.

- *$k=c-3$.* $S$ tiene dos letras, las dos de $\{p,n,g\}$. Es una unión de bloques de $E$. Pero $p$, $n$ y $g$ están en parejas distintas, con $w$, $x$ e $y$. Es una contradicción.
- *$k<c-3$.* $E$ tiene prefijos de $k+1,k+2,\dots,c-3$ letras. Entonces los bloques de $S$ anteriores a los tres últimos lugares son sueltos. En los tres últimos lugares cabe a lo sumo una pareja. $S$ tiene a lo sumo una pareja de $W_c$. Entonces $S$ tiene a lo sumo una letra de $\{p,n,g\}$. Es una contradicción.

*Paso 3.* Por el Paso 2, los bloques de $E$ en los lugares 1 a $c-3$ son sueltos. En los tres lugares que quedan cabe a lo sumo una pareja. $W_c$ tiene tres. Es una contradicción. $\square$

**Ejemplo con $c=7$.** $W_5$ no tiene parejas. $W_6$ tiene la pareja $\{4,5\}$. $W_7$ tiene las parejas $\{0,4\}$, $\{1,5\}$ y $\{2,6\}$. La letra 3 es genérica. Sea $C=0\,1\,2\,3\,4$.

- $B$ termina en $[4\,5]$. Antes van 0, 1, 2 y 3 en algún orden. Son 24 disposiciones, y las 24 continúan a $C$.
- $E$ sirve al prefijo de $B$ de 4 letras. Por (ii), un complemento de dos letras tendría dos de 4, 5 y 6. No hay un bloque ni dos sueltas así.
- Entonces $E$ tiene un prefijo de 4 letras. Los otros tres salen del Paso 2. $E$ empieza con cuatro sueltas. Pero $W_7$ tiene una sola letra suelta. $C$ es cerrada.

*Lectura.* Hay $c-6$ genéricas: las letras $z\le c-4$ distintas de $w$, $x$ e $y$. Entonces una cerrada admite cualquier cantidad de genéricas. Un lema de dos pasos no descarta el caso cruzado.

## 4. Tres pasos en la familia 6

### 4.1. Una pareja y dos parejas en $W_{c-2}$

**Lema C (reducción a mano, base por cómputo; todo $c$).** Sea una ventana de la familia 6, con $W_{c-2}$, $W_{c-1}$ y $W_c$ compatibles. Sea $D$ una disposición de cualquier palabra $W_{c-3}$. Entonces $D$ tiene una cadena $D\to C\to B\to E$ en estos tres casos:

1. $W_{c-2}$ tiene exactamente una pareja;
2. $W_{c-2}$ tiene exactamente dos, y no están separadas;
3. $W_{c-2}$ tiene exactamente dos, están separadas, y $D$ no está en la excepción.

*Prueba.*

*Partir.* Sea $D^*$ una partida de $D$. Todo prefijo de $D$ es un prefijo de $D^*$. Entonces una cadena desde $D^*$ da una desde $D$. En el caso 3 elegimos la partida. Hay una letra $z_0$ de $D$ con $a_2\le z_0\le b_2$ fuera del tramo entre $a_1$ y $b_1$. Si $z_0$ comparte bloque con $a_1$ o con $b_1$, la ponemos del lado de afuera. Entonces $D^*$ tampoco está en la excepción.

*Quitar letras.* Sea $K$ el conjunto de las letras de las parejas de $W_{c-2}$, más $p$, $w$, $x$ e $y$. En el caso 3 agregamos el testigo $z_0$. Sea $z\le c-4$ una letra fuera de $K$. Es suelta en $D^*$ y en $W_{c-2}$. Es suelta en $W_{c-1}$ y en $W_c$, porque ahí toda letra en una pareja es $p$, $w$, $x$, $y$, $n$ o $g$. Quitamos todas esas letras de $D^*$ y de las tres palabras. No quitamos $m$, $n$ ni $g$. Bajamos los rótulos sin cambiar el orden. Se conservan la familia, la compatibilidad, las parejas y su separación. En el caso 3, el testigo deja a la lista fuera de la excepción.

*Volver a ponerlas.* Supongamos que lo que queda tiene cadena de tres pasos. Cada letra quitada es más liviana que $m$, $n$ y $g$. El Corolario del Lema H las pone de a una, cada una en su lugar de $D^*$. Queda una cadena $D^*\to C\to B\to E$ en las palabras de partida.

*Cota.* En lo que queda, toda letra de $0$ a $c-4$ está en $K$. Son $c-3$ letras.

- Caso 1: $c-3\le2+4$, o sea $c\le9$.
- Caso 2: $c-3\le4+4$, o sea $c\le11$.
- Caso 3: $c-3\le4+4+1$, o sea $c\le12$.
- Siempre $c\ge6$, porque $W_c$ tiene tres parejas.

*Base.* El control, parte 6, recorre todas esas ternas de palabras y todas las listas $D$ sobre $0,\dots,c-4$. En el caso 3 saltea las $D$ en la excepción. Todas tienen cadena. $\square$

| $c$ | Parejas de $W_{c-2}$ | Ternas de palabras | Pares $(D,W_{c-2})$ | Casos |
|---|---|---|---|---|
| 6 | 1 | 8 | 30 | 48 |
| 7 | 1 | 88 | 240 | 2112 |
| 8 | 1 | 200 | 1800 | 24 000 |
| 9 | 1 | 120 | 10 800 | 86 400 |
| 8 | 2 | 360 | 4676 | 40 488 |
| 9 | 2 | 2217 | 70 680 | 1 498 824 |
| 10 | 2 | 4457 | 997 104 | 21 116 376 |
| 11 | 2 | 3608 | 9 362 112 | 136 638 336 |
| 12 | 2 | 1008 | 23 412 960 | 341 671 680 |

Una terna de palabras es $(W_{c-2},W_{c-1},W_c)$. Un caso es una $D$ con una terna de palabras.

*Cómo decide el control.* Una continuación $C$ sin la forma (F6) es abierta. Con eso decide casi todos los casos. En el resto busca la cadena completa. Con una pareja, y con dos hasta $c=9$, repite todo sin usar (F6).

*Dato del revisor.* Rehízo la base completa sin (F6), hasta $c=12$. Todos los casos tienen cadena. Entonces la base del Lema C no necesita la del §2.

*Antecedente.* Los casos 2 y 3 tienen la forma del Teorema M de Tres pasos en el tipo L, §4. Ahí $W_c$ tiene dos parejas.

### 4.2. Tres parejas en $W_{c-2}$: es falso

**Dato completo hasta $c=10$ (cómputo).** El control, parte 7, recorre la familia 6. Mira toda $W_{c-3}$ y toda $W_{c-2}$ con alguna pareja, con las cuatro palabras compatibles. Mira toda $D$, con y sin parejas, también en la excepción. Una *excepción de tres pasos* es una $D$ con alguna continuación en $W_{c-2}$ y sin cadena hasta $W_c$.

- Con una o dos parejas en $W_{c-2}$ no hay ninguna.
- Con tres parejas hay 600, todas con $c=10$. Con $c\le9$ no hay casos.

*Forma de las 600.* $W_9$ tiene la pareja $\{7,8\}$. $W_{10}$ tiene $\{4,8\}$ y además $\{5,7\}\{6,9\}$ o $\{6,7\}\{5,9\}$. $W_8$ tiene $\{5,6\}$ y dos parejas de las letras 0 a 3. Acá $p=c-3$: es la ventana de la Proposición I.

**Ejemplo.** Sean $W_7=\{0,4\}$, $W_8=\{0,1\}\{2,3\}\{5,6\}$, $W_9=\{7,8\}$ y $W_{10}=\{4,8\}\{5,7\}\{6,9\}$. Son compatibles: sus ocho ternas son `047 018 238 568 789 48a 57a 69a`, con $a=10$. Dos cualesquiera comparten a lo sumo un punto. Sea $D=[0\,4]\,2\,5\,1\,6\,3$.

*Comprobación por fuerza bruta, con la definición literal (control, parte 9).* $W_8$ tiene 120 disposiciones. Solo dos son continuaciones de $D$.

- $C=[5\,6]\,4\,[0\,1]\,[2\,3]\,7$. Tiene 8064 continuaciones en $W_9$. Ninguna continúa en $W_{10}$.
- $C=[5\,6]\,4\,[0\,1]\,7\,[2\,3]$. Tiene 6720 continuaciones en $W_9$. Ninguna continúa en $W_{10}$.

Entonces $D$ es una excepción de tres pasos. El lema de tres pasos no vale en todo el caso cruzado.

*Contexto: dos datos previos con tres parejas en $W_c$.* La [revisión de Tres pasos con una pareja abajo](REVISION_TRES_PASOS_UNA_PAREJA.md) halló $D$ sin cadena: 308 unidades con $c=6$. Su ejemplo tiene dos parejas en $W_{c-1}$: no es el caso cruzado. Tres pasos con una pareja abajo, §6 (d), da listas ordenadas sin cadena. No contradicen el Lema C.

## 5. Un primer prefijo malo en el caso cruzado

### 5.1. Las familias 9 y 10

**Lema A (reducción a mano, base por cómputo; todo $c$).** Sean $W_{c-2}$, $W_{c-1}$ y $W_c$ compatibles, en el caso cruzado. Sea $C$ una disposición cerrada de $W_{c-2}$.

1. En la familia 9, $W_{c-2}$ no tiene parejas.
2. En la familia 10, $W_{c-2}$ tiene a lo sumo una. Si tiene una, es $\{p_0,q_0\}$ con $p_0<p<q<q_0$.

*Prueba.* Primero, la reducción. Supongamos que $W_{c-2}$ tiene $t\ge1$ parejas. Elegimos una. Partimos las otras. Quitamos todas las genéricas. Por la herencia queda una cerrada $C'$, con una pareja $\{a,b\}$ y sin genéricas. Sigue en la misma familia.

Partimos $[a\,b]$ en $C'$. Las únicas genéricas nuevas posibles son $a$ y $b$. Las quitamos si lo son. Queda una lista cerrada de una ventana final. Es una de las 576 o de las 1152 del §2. Entonces $C'$ sale de una de esas listas de uno de tres modos:

- unir dos letras vecinas ($a$ y $b$ no son genéricas);
- insertar una letra junto a otra y unirlas (una es genérica);
- insertar un bloque de dos letras nuevas (las dos lo son).

Son finitos casos. El control, parte 3, los recorre y se queda con las compatibles y cerradas. En la familia 9 no hay ninguna. Eso da el punto 1. En la familia 10 hay 1152, todas con $c=11$. Ahí $W_{10}=\{6,7\}$ y la pareja es $\{i,8\}$ con $i\le3$. Entonces $i<p<q<8$. Eso da la segunda parte del punto 2, porque la reducción conserva el orden de peso.

Falta la familia 10 con dos parejas o más. Partimos hasta dejar dos y quitamos las genéricas. Queda una cerrada $C''$ con dos parejas y sin genéricas. Partimos una de las dos y quitamos las genéricas nuevas. Queda una cerrada con una pareja y sin genéricas: es una de las 1152, con $c=11$. Entonces $C''$ sale de una de ellas por uno de los tres modos. Se agregan a lo sumo dos letras: $c\le13$. El control los recorre y no halla ninguna cerrada. $\square$

**Proposición B (depende del Lema A y del Teorema T′; todo $c$).** Sea $M$ un primer prefijo malo con cima $c$, en el caso cruzado. Entonces su ventana es de la familia 6, y $W_{c-2}$ tiene alguna pareja.

*Prueba.* Las palabras son compatibles, porque $M$ es un sistema de ternas. Los prefijos propios de $M$ son buenos. Entonces hay una pila que termina en una $D$ de $W_{c-3}$. Hay otra que termina en una $C$ de $W_{c-2}$. Una cadena desde esa $C$ o desde esa $D$ hasta $W_c$ da una pila de $M$. Es una contradicción. Usamos esto en cada caso.

- *$W_{c-2}$ no tiene parejas.* Vale $c\ge6$, porque $W_c$ tiene tres parejas. El Teorema T′ da una $U_j$ con cadena. La Proposición U da $D\to U_j$. Es una contradicción.
- *Hay parejas, fuera de las tres familias.* Ninguna $C$ es cerrada (§2).
- *Hay parejas, en la familia 9.* Ninguna $C$ es cerrada, por el Lema A.
- *Hay dos parejas o más, en la familia 10.* Igual.
- *Hay una pareja $\{p_0,q_0\}$, en la familia 10.* La Proposición U′ da $D\to L_S$. Supongamos que $L_S$ es cerrada. Por el Lema A vale $p_0<p<q<q_0$. Entonces $p$ y $q$ no son de $S$ ni de la pareja. Están en la parte final de $L_S$, que es creciente. Las seis letras de las parejas de $W_c$ son más livianas que $p$. Entonces van todas antes que $p$. Contradice (F10). Entonces $L_S$ es abierta. Es una contradicción. $\square$

*Antecedente y novedad.* «$W_{c-2}$ tiene alguna pareja» no es nuevo. Es la Consecuencia 10 de Tres pasos con dos parejas, §6. La nota anterior, §6, ya la aplica a este caso. Lo nuevo es que la ventana es de la familia 6.

*Control redundante.* La parte 5 recorre las listas ordenadas de las ventanas irreducibles de las familias 9 y 10. Son 10 260 y 26 316. Todas son abiertas.

### 5.2. El enunciado

**Consecuencia V (asistida por cómputo; todo $c$).** Sea $M$ un primer prefijo malo con cima $c$. Supongamos que la cima está en exactamente tres ternas y que $c-1$ cierra exactamente una. Entonces:

1. *Forma.* La terna que cierra $c-1$ es $\{p,c-2,c-1\}$. Las de la cima son $\{x,c-2,c\}$, $\{y,c-1,c\}$ y $\{p,w,c\}$. Vale $p>x$ y $p>y$.
2. *Cantidad.* El punto $c-2$ cierra dos ternas o más.
3. *El caso de dos.* Si $c-2$ cierra exactamente dos, sus parejas están separadas. Además, en toda pila del prefijo $0,\dots,c-3$, la última disposición está en la excepción.

*Prueba.* Por la Consecuencia de la nota anterior, §6, punto 2, las tres parejas de $W_c$ son cruzadas. Las palabras son compatibles, porque $M$ es un sistema de ternas. Es el caso cruzado.

- *Punto 1.* La Proposición B dice que la ventana es de la familia 6. Es la forma del §2, dicha con puntos.
- *Punto 2.* La Proposición B dice que $W_{c-2}$ tiene alguna pareja. Supongamos que tiene exactamente una. El prefijo $0,\dots,c-3$ es bueno. Su pila termina en una $D$ de $W_{c-3}$. El Lema C, caso 1, da $D\to C\to B\to E$. Hay una pila de $M$. Es una contradicción.
- *Punto 3.* Si las parejas no están separadas, el Lema C, caso 2, da la misma contradicción. Si están separadas y alguna pila termina en una $D$ fuera de la excepción, la da el caso 3. $\square$

*Lo que queda, en la familia 6.* Dos parejas separadas en $W_{c-2}$, con $D$ en la excepción. Tres parejas o más en $W_{c-2}$.

## 6. Datos

Son cómputos. No son resultados generales.

- **Cerradas con $c\le8$, palabras compatibles.** Salen de las 80 listas de $c=6$. Son 1620 con $c=7$ y 21 800 con $c=8$. Coinciden con el [registro](cima_tres_ternas.log) de la nota anterior, parte 6.
- **Las 600 excepciones en sistemas.** Usan 86 cuaternas $W_7,\dots,W_{10}$. Las completamos de todos los modos. Son 15 970 sistemas de 11 puntos. En todos se alcanza alguna excepción. En todos se alcanza también una $D$ que no lo es. Ninguno es malo. No dice nada con más puntos.
- **Contexto.** Según la lista de [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md), §3, los sistemas malos mínimos de 11 puntos tienen la cima llena. Entonces el caso cruzado no da un primer prefijo malo con $c=10$. Esa lista depende de un solo programa.

## 7. Intentos fallidos

- *«Una cerrada tiene pocas genéricas.»* Falso: Proposición I. Con $c=9$: $W_8=\{6,7\}$, $W_9=\{0,6\}\{1,7\}\{2,8\}$ y $C=0\,1\,2\,3\,4\,5\,6$. Las letras 3, 4 y 5 son genéricas.
- *«Una cerrada con palabras compatibles tiene a lo sumo una pareja en $W_{c-2}$.»* Falso con $c=8$: $C=[0\,1]\,5\,4\,[2\,3]$, $W_7=\{5,6\}$ y $W_8=\{2,7\}\{3,5\}\{4,6\}$.
- *«En la familia 6 alcanza con una lista ordenada cualquiera.»* Falso con $c=6$. Sea $W_5=\{3,4\}$ y $W_6=\{0,3\}\{1,5\}\{2,4\}$. La lista ordenada $L_\emptyset=[0\,1]\,2\,3$ es cerrada. $C=2\,3\,[0\,1]$ es abierta.
- *«La compatibilidad de cuatro palabras descarta las excepciones de tres pasos.»* Falso con $c=10$: el ejemplo del §4.2.

## 8. Qué dice y qué no dice

- No descarta el caso cruzado. No descarta la cima en tres ternas.
- No trata dos parejas o más en $W_{c-1}$.
- No prueba la cima llena, M0 ni T3-D.
- No usa la Hipótesis U ni los resultados que dependen de ella.
- No prueba la conjetura de Stanley ni la Conjetura A.

**De qué depende.**

| Resultado | Dónde se usa | Estado |
|---|---|---|
| Definición de primer prefijo malo (Diez puntos, §1) | §5 | definición |
| Lema H y su Corolario (Tres pasos con dos parejas, §2) | herencia, §4 | a mano, con revisión por IA |
| Forma simétrica (puente, §3) | §3 | a mano, con revisión por IA |
| Lema de reducción (nota anterior, §5.1) | §2, §5 | a mano, con revisión por IA |
| Consecuencia, punto 2 (nota anterior, §6) | Consecuencia V | a mano más cómputo, con revisión por IA |
| Teorema T′ (Tres pasos con dos parejas, §6) | Proposición B | a mano más cómputo, con revisión por IA |
| Proposición U (Once puntos, §7) | Proposición B | a mano, con revisión por IA |
| Proposición U′ (Tres pasos con una pareja abajo, §2) | Proposición B | a mano, con revisión por IA |
| Patrón (§2) | §4, §5 | cómputo, con revisión por IA |
| Lema A | Proposición B | reducción a mano, base por cómputo, con revisión por IA |
| Lema C | Consecuencia V | reducción a mano, base por cómputo, con revisión por IA |
| Proposición B | Consecuencia V | a mano más cómputo (Lema A, Teorema T′), con revisión por IA |
| Consecuencia V | resultado final | a mano más cómputo (Proposición B, Lema C, nota anterior), con revisión por IA |
| Proposición I | §3, §7 | a mano, con revisión por IA |
| Datos de los §§4.2 y 6 | ningún enunciado los usa | cómputo, con revisión por IA, salvo el contexto de 11 puntos |

La excepción del Lema P se usa solo como definición. Ninguna prueba usa el Lema P.

## 9. Programas

- [control_caso_cruzado.cpp](control_caso_cruzado.cpp). Da todas las cifras de esta nota, salvo las citadas de otras.
- Compilar: `c++ -O2 -std=c++17 -o control_caso_cruzado control_caso_cruzado.cpp`.
- Correr todo: `./control_caso_cruzado`. Correr los ejemplos escritos: `./control_caso_cruzado 9`.
- [caso_cruzado.log](caso_cruzado.log). Es la salida de la corrida completa.

El control verifica cada cadena hallada con la transición literal. «No hay cadena» sale de una búsqueda completa. La parte 4 comprueba la Proposición I en todas sus listas, con $c=6$ a 9.

## 10. Revisión

La revisión es de Claude Opus 5.6, otra instancia de IA. Está en [REVISION_CASO_CRUZADO_TRES_TERNAS.md](REVISION_CASO_CRUZADO_TRES_TERNAS.md). Su programa está en [revision_caso_cruzado_tres_ternas](revision_caso_cruzado_tres_ternas/).

- *Veredicto.* No halló errores graves ni contraejemplos. A su juicio, las pruebas a mano cierran.
- *Hallazgos.* Uno medio, de antecedentes sin citar, y ocho menores. Están aplicados en esta nota. El programa y el registro no cambiaron. El H9 pide además un enlace en el relevo: queda para la publicación.
- *Qué rehízo por cómputo.* Las 1572 ventanas y las 1808 listas. Las cerradas con $c\le8$, por fuerza bruta literal. La base completa del Lema C, sin (F6). Los tres modos del Lema A; con dos parejas en la familia 10 usó la herencia y buscó una muestra de 2048. Las 600 excepciones y los 15 970 sistemas. Las cifras coinciden, salvo la parte 5: ahí usó otra definición de «irreducible».
- *Qué no cubrió.* Las bases del Teorema T′ y de S₃′. La fuerza bruta literal completa con $c\ge9$. La lista de 11 puntos. No leyó enteras todas las notas de la carpeta.
- *Independencia.* Escribió su programa desde el texto. Abrió el registro y parte del control con su última corrida en marcha. No corrió el control. El autor y el revisor son modelos de la misma empresa: sus errores pueden coincidir.

La nota no descarta el caso cruzado. Ningún humano revisó este texto.
