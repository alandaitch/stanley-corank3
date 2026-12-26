# Dos parejas en el medio: la reducción a núcleos

*22 de diciembre de 2026. Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.*

Esta nota sigue a [Dos pasos con la pareja pesada alta](DOS_PASOS_PAREJA_ALTA.md) y a [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md). Usa su modelo: orden por peso puro y pila de un lado. No trata pesos generales ni rectas largas.

## Resumen

- **Dos operaciones (§2; a mano).** Partir una pareja de una disposición muerta da una disposición muerta. Quitar una letra suelta en $W_{c-1}$ y en $W_c$ de una disposición muerta da una disposición muerta. La segunda sale del Lema H.
- **Núcleos (§3; a mano).** Un *núcleo* es un caso sin letras para quitar. Con parejas acotadas, los núcleos son finitos. Un enunciado «toda disposición de la familia es viva» vale si vale en los núcleos de la familia.
- **Proposición L (§4; a mano más cómputo).** Una disposición rodeada con una pareja liviana es viva. La base son 13 casos.
- **Proposición M (§4; a mano más cómputo).** Sea $y\le c-2$. Si $W_{c-1}$ tiene tres parejas o más, toda disposición es viva. La base son 19 335 núcleos, con a lo sumo 10 letras.
- **Proposición N (§4; a mano más cómputo).** Da la forma de una disposición muerta con dos parejas con letra pesada. Toda letra suelta de $u$ a $y$ va entre las dos parejas. Ahí $x$ e $y$ van juntas, con $u$ de un lado y $v$ del otro. La base son 91 núcleos, con 220 disposiciones muertas, y 427 casos: esos núcleos y 336 casos con una letra más.
- **Teorema B (§5; a mano, sobre L, M y N).** En una falla de dos pasos con (H), $W_{c-1}$ tiene a lo sumo dos parejas. Cada una tiene una letra más pesada que $y$. Con dos parejas, toda continuación tiene la forma de la Proposición N.
- **Consecuencia 13 (§5).** Sea un primer prefijo malo con la cima en exactamente dos ternas. El punto anterior a la cima cierra exactamente dos ternas. Cada una tiene un punto más pesado que los otros cuatro puntos de las ternas de la cima. El punto anterior a ese cierra alguna terna.
- **Lema D (§6; a mano).** Quitar una letra genérica de una falla de dos pasos da una falla de dos pasos o una disposición sin continuación.
- **Un enunciado falso (§6; dato).** «En un sistema de ternas, ninguna falla de dos pasos tiene una pareja en $W_{c-2}$» vale hasta $c=10$. Es falso con $c=11$: hay 224 fallas con una pareja en $W_{c-2}$ distinta de $\{u,v\}$, todas en sistemas de ternas. Esa pareja contiene siempre la letra nueva $c-3$. Con palabras abstractas el enunciado falla desde $c=7$: hay fallas con la pareja $\{u,v\}$ en $W_{c-2}$.
- **Tres pasos en esas ventanas (§6; dato).** En las tres ternas de palabras de esas 224 fallas, toda disposición de la palabra anterior llega en tres pasos. La [nota siguiente](TRES_PASOS_UNA_PAREJA.md) lo prueba para toda ventana con una sola pareja en $W_{c-2}$.
- **Límites (§7).** Con dos parejas con letra pesada hay disposiciones muertas. Sin «rodeada», la Proposición L es falsa: los ejemplos no tienen letras pesadas. Con $y=c-1$, la Proposición M es falsa. Insertar una letra no conserva «muerta». El método no alcanza a los enunciados de dos pasos.
- **Revisión (§9).** Otra instancia de IA revisó las pruebas y repitió las bases con programas propios. No halló errores en los enunciados del cuerpo ni en las pruebas. Hizo 14 objeciones: 3 medias y 11 menores. Las tres medias tocaban dos frases del Resumen y un nombre del §6. Están aplicadas.

**Alcance.** No prueba que la cima de un primer prefijo malo esté en tres ternas o más. El lema de dos pasos no alcanza para eso: es el dato de $c=11$. Falta un lema de tres pasos con dos parejas o más en $W_{c-2}$. Tampoco prueba la cima llena ni T3-D.

## 1. Marco

Las definiciones son las de [Dos pasos con la pareja pesada alta](DOS_PASOS_PAREJA_ALTA.md), §1: ventana, cima, parejas separadas, hipótesis (H), intervalo $I$, letra pesada, pareja liviana, viva, muerta y falla de dos pasos. Las palabras son *abstractas*, salvo aviso. Repetimos las que más se usan.

- *Ventana.* $C$ es una disposición de $W_{c-2}$, $B$ una de $W_{c-1}$ y $E$ una de $W_c$. La letra nueva de $C\to B$ es $n=c-2$. La de $B\to E$ es $g=c-1$.
- *Cima.* $W_c$ tiene exactamente dos parejas, separadas: $\{u,v\}$ y $\{x,y\}$, con $u<v<x<y$.
- *Viva y muerta.* $B$ es *viva* si tiene continuación en $W_c$. Si no, es *muerta*.
- *Letra pesada.* Es una letra de $B$ mayor que $y$. Una *pareja con letra pesada* es una pareja de $W_{c-1}$ con alguna.
- *Pareja liviana.* Es una pareja de $W_{c-1}$ con sus dos letras menores que $x$.
- *Intervalo.* $I$ es el conjunto de las letras $z$ de $B$ con $x\le z\le y$.
- *Rodeada.* $B$ está rodeada si un bloque con una letra pesada está antes de todo bloque con una letra de $I$, y otro está después de todos. Las dos letras pesadas son los *testigos*.
- *Falla de dos pasos.* Es una $C$ con continuación en $W_{c-1}$ y sin continuación viva.

Una disposición rodeada tiene dos letras pesadas. Entonces $y\le c-4$.

*Letras con cualquier rótulo.* Las letras de una palabra son números distintos. Servir y transición usan solo su orden. Quitar una letra de todas las palabras de una ventana da una ventana con una letra menos. Los rótulos se bajan después, sin cambiar el orden.

*Nombres.* Los nombres de los enunciados valen dentro de esta nota. Otras notas de la carpeta usan las mismas letras para otros enunciados.

- «Núcleo» (§3) es el «caso irreducible» de [Tres pasos](TRES_PASOS_DOS_PAREJAS.md), §3. [Dos núcleos](DOS_NUCLEOS.md) usa «núcleo» con otro sentido y tiene otra «Proposición N».
- «Genérica» (§6) tiene acá otra definición que en Tres pasos, §3: pide además que la letra sea suelta en $W_{c-2}$.
- $M$ nombra un primer prefijo malo. La Proposición M es otra cosa. $H_1$ y $H_2$ son los testigos; (H) es la hipótesis; el Lema H es de Tres pasos.

Citamos cuatro resultados.

- *Lema H* (Tres pasos, §2). Sea $D\to E$ una transición con letra nueva $g$. Sea $z$ una letra agregada, más liviana que $g$. Sea $Q$ un prefijo de $D$ y $Q'$ un servidor suyo. Poner $z$ justo después de $Q$ en $D$ y justo después de $Q'$ en $E$ da una transición.
- *Lema H′* (Tres pasos, §2). Es la recíproca: si $z$ es suelta en $D^+$ y en $E^+$, y el prefijo anterior a $z$ en $E^+$ sirve al prefijo anterior a $z$ en $D^+$, quitar $z$ da una transición.
- *Lema E, punto (E1)* (Pareja alta, §3). Con parejas separadas y (H), toda letra de $I$ es suelta en una $B$ muerta.
- *Consecuencia 12* (Pareja alta, §5). Sea $C$ una falla de dos pasos, con (H). Las parejas de $W_c$ están separadas, $y\le c-4$, y toda continuación de $C$ es muerta y está rodeada.

## 2. Dos operaciones que conservan «muerta»

En esta sección $W_c$ es cualquier palabra. No pedimos dos parejas.

**Hecho 1 (partir).** Sea $B$ una disposición de $W_{c-1}$ y sea $[p\,q]$ un bloque de $B$. Sea $B'$ la disposición $B$ con ese bloque cambiado por los bloques $p$ y $q$, vecinos, en cualquier orden. $B'$ es una disposición de la palabra $W_{c-1}$ sin la pareja $\{p,q\}$. Si $B$ es muerta, $B'$ es muerta.

*Prueba.* Todo prefijo de $B$ es un prefijo de $B'$. Si $B'\to E$, cada prefijo de $B$ tiene un servidor en $E$. Entonces $B\to E$. $\square$

**Hecho 2 (quitar).** Sea $B$ una disposición de $W_{c-1}$. Sea $z$ una letra de $B$, suelta en $W_{c-1}$ y en $W_c$. Sea $B^-$ la disposición $B$ sin el bloque $z$. Es una disposición de $W_{c-1}$ sin $z$. Si $B$ es muerta, $B^-$ es muerta: no tiene continuación en $W_c$ sin $z$.

*Prueba.* Supongamos $B^-\to E^-$, con $E^-$ una disposición de $W_c$ sin $z$. La letra nueva es $g$, y $z<g$. Sea $Q$ el prefijo de $B^-$ formado por los bloques anteriores a $z$ en $B$. Sea $Q'$ un servidor de $Q$ en $E^-$. El Lema H da $B\to E$, con $E$ igual a $E^-$ más el bloque $z$ justo después de $Q'$. $E$ es una disposición de $W_c$, porque $z$ es suelta en $W_c$. Entonces $B$ es viva. $\square$

*Lectura.* «Viva» sube. Insertar una letra suelta en cualquier lugar de una disposición viva da una viva. Unir dos letras sueltas vecinas de una viva da una viva. «Muerta» baja: se conserva al partir y al quitar.

*Lo que no vale.* Insertar una letra no conserva «muerta». Quitar una letra no conserva «viva». El §7 da un ejemplo. El antecedente es [Tres pasos](TRES_PASOS_DOS_PAREJAS.md), §7 (c): da otro ejemplo y dos cuentas, 4 y 116.

*El Hecho 2 pide «suelta en $W_c$» (ejemplo del revisor).* Sea $W_3$ sin parejas, $W_4=\{0,1\},\{2,3\}$ y $B=0\;2\;1$. $B$ es muerta. La letra 0 es suelta en $W_3$ y no en $W_4$. Quitamos el 0 de las dos palabras. Queda $B^-=2\;1$, con la pareja $\{2,3\}$ arriba. $B^-$ es viva: sigue en $[2\,3]\;1$.

## 3. Núcleos

Sea un *caso*: una palabra $W_{c-1}$ y una palabra $W_c$.

- Una letra de $W_{c-1}$ es *quitable* si es suelta en $W_{c-1}$ y en $W_c$.
- Un caso es un *núcleo* si no tiene letras quitables. O sea: toda letra de $W_{c-1}$ está en una pareja de $W_{c-1}$ o de $W_c$.
- *Cota.* Sea un núcleo con $t$ parejas en $W_{c-1}$ y $k$ en $W_c$. Entonces $W_{c-1}$ tiene a lo sumo $2t+2k$ letras.

**Método.** Sea una propiedad de una disposición $B$ y su caso. Supongamos que partir parejas y quitar letras llevan toda $B$ muerta con la propiedad a una $B$ muerta con la propiedad, en un caso de una lista finita. Si toda $B$ con la propiedad en los casos de la lista es viva, toda $B$ con la propiedad es viva.

Es el método del §3 de [Tres pasos](TRES_PASOS_DOS_PAREJAS.md), usado en un solo paso. Lo nuevo es el Hecho 1: partir parejas acota la cantidad de parejas. Por eso sirve con cualquier cantidad de parejas en $W_{c-1}$.

## 4. Las Proposiciones L, M y N

En esta sección $W_c$ tiene exactamente dos parejas, separadas. No pedimos (H).

**Proposición L (pareja liviana; a mano más cómputo).** Sea $B$ una disposición rodeada de $W_{c-1}$. Si $B$ tiene una pareja liviana, $B$ es viva.

*Prueba.* Supongamos que $B$ es muerta. Sean $H_1$ y $H_2$ los testigos y $[a\,b]$ una pareja liviana.

- *Partir.* Partimos toda otra pareja de $B$. Por el Hecho 1, el resultado es una disposición muerta. Los bloques de antes conservan su orden: $H_1$ sigue antes de toda letra de $I$, y $H_2$ después.
- *Quitar.* Ahora toda letra fuera de $[a\,b]$ es suelta. Quitamos toda letra distinta de $a$, $b$, $u$, $v$, $x$, $y$, $H_1$ y $H_2$. Esas letras no están en la cima: son sueltas en $W_c$. Por el Hecho 2, el resultado es una disposición muerta.
- *Qué queda.* Quedan de 6 a 8 letras. $W_{c-1}$ tiene una sola pareja, y es liviana. Las letras pesadas son $H_1$ y $H_2$, sueltas. Las demás letras sueltas son de la cima. El intervalo tiene solo a $x$ y a $y$. $H_1$ está antes de las dos y $H_2$ después: la disposición está rodeada.

El [control](control_dos_parejas_medio.py), parte 2, recorre todos esos casos: 13 casos y 5780 disposiciones rodeadas. Todas son vivas. Contradicción. $\square$

Esos 13 casos no son núcleos: $H_1$ y $H_2$ son quitables. La prueba las guarda para conservar «rodeada». El método del §3 lo admite: pide una lista finita de casos. El registro los llama «núcleos».

**Proposición M (tres parejas; a mano más cómputo).** Supongamos $y\le c-2$: las cuatro letras de la cima son letras de $W_{c-1}$. Si $W_{c-1}$ tiene tres parejas o más, toda disposición de $W_{c-1}$ es viva.

*Prueba.* Supongamos que $B$ es muerta. Elegimos tres parejas de $B$.

- *Partir.* Partimos toda otra pareja. El resultado es una disposición muerta.
- *Quitar.* Quitamos toda letra suelta que no es de la cima. El resultado es una disposición muerta.
- *Qué queda.* $W_{c-1}$ tiene exactamente tres parejas. Toda otra letra es de la cima. Son de 6 a 10 letras. Las cuatro letras de la cima siguen en $B$.

El control, parte 3, recorre todos esos casos: 19 335 núcleos y 22 126 950 disposiciones. Todas son vivas. Contradicción. $\square$

Las tres parejas son cualesquiera. Pueden tener letras de la cima.

**Proposición N (forma de una disposición muerta; a mano más cómputo).** Sea $B$ una disposición muerta de $W_{c-1}$. Supongamos que $B$ tiene exactamente dos parejas y que cada una tiene una letra pesada. Entonces:

1. *Las parejas van en las puntas.* Toda letra suelta $z$ con $u\le z\le y$ está entre los dos bloques pareja.
2. *$x$ e $y$ van juntas.* Las dos son sueltas. Entre ellas solo hay letras sueltas que no son de la cima.
3. *$u$ y $v$ van separadas.* Una de las dos está antes de $x$ y de $y$. La otra está después de las dos.
4. *Las otras letras de las parejas.* Ninguna pareja tiene una letra $w$ con $x\le w\le y$. La pareja del lado de $u$ no tiene ninguna letra $w$ con $u<w<v$.

En el punto 3, $u$ y $v$ pueden estar sueltas o en una pareja. En el punto 4, la *pareja del lado de $u$* es el primer bloque pareja si $u$ está antes de $x$. Si no, es el último.

*Prueba.* Usa el Hecho 2 y dos bases.

- *Puntos 2, 3 y 4.* Quitamos de $B$ toda letra suelta que no es de la cima. Esas letras son sueltas en $W_c$. Por el Hecho 2, el resultado $B^\circ$ es una disposición muerta. Es un núcleo: dos parejas con letra pesada, y toda letra suelta es de la cima. Tiene de 6 a 8 letras. El control, parte 4 (i), recorre esos núcleos: 91 núcleos y 30 768 disposiciones. Las muertas son 220. Son exactamente las que cumplen tres cosas. Las parejas son el primer bloque y el último. $x$ e $y$ son sueltas y vecinas. Valen los puntos 3 y 4. Los bloques de $B^\circ$ guardan en $B$ su orden. Entonces $B$ cumple los puntos 2, 3 y 4.
- *Punto 1.* Sea $z$ una letra suelta con $u\le z\le y$. Si $z$ es de la cima, es un bloque de $B^\circ$ distinto del primero y del último: está entre las parejas. Si no, quitamos toda letra suelta que no es de la cima, salvo $z$. El resultado es una disposición muerta, con a lo sumo 9 letras. El control, parte 4 (ii), recorre esos casos: 427 casos. Son los 91 núcleos y 336 casos con una letra más. Tienen 828 432 disposiciones con una letra suelta de $u$ a $y$ fuera de las puntas. Todas son vivas. Entonces $z$ está entre las parejas. $\square$

*En los núcleos vale la recíproca.* Ahí una disposición es muerta si y solo si tiene la forma. Con más letras no: insertar una letra suelta puede dar una disposición viva con la misma forma (§7).

| Letras de $W_{c-1}$ | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|
| Casos de L | 1 | 6 | 6 | | |
| Disposiciones rodeadas | 20 | 720 | 5040 | | |
| Núcleos de M | 225 | 2100 | 6300 | 7560 | 3150 |
| Disposiciones | 1350 | 50 400 | 756 000 | 5 443 200 | 15 876 000 |
| Casos de N (ii) | 12 | 80 | 191 | 144 | |
| Disposiciones | 240 | 8640 | 128 352 | 691 200 | |

*Sobre las hipótesis.* La Proposición L pide «rodeada»: sin ella es falsa (§7). La Proposición M pide $y\le c-2$: con $y=c-1$ es falsa (§7). La Proposición N pide dos letras pesadas en parejas distintas. Ninguna pide (H).

*Dos datos del revisor sobre las hipótesis.* Son de sus programas y de argumentos suyos. Nadie los revisó. Esta nota no los usa.

- «Rodeada» pide más de lo necesario en la Proposición L. Alcanza con $y\le c-3$, o sea con una letra pesada. La prueba es la misma, con un solo testigo: 13 casos y 5064 disposiciones, todas vivas.
- La hipótesis de la Proposición N sale sola con $y\le c-2$. Si $W_{c-1}$ tiene exactamente dos parejas y $B$ es muerta, cada pareja tiene una letra pesada.

*Comprobación directa.* La parte 5 del control no usa la reducción. Recorre toda palabra $W_{c-1}$ de hasta 8 letras, con letras quitables y con otras parejas. Con 8 letras comprueba la Proposición M en 3 704 400 disposiciones, la L en 131 664 y el punto 1 de la N en 469 056. La cuenta de la L mira las palabras con a lo sumo dos parejas. Con tres parejas o más hay otras 26 676 disposiciones rodeadas con pareja liviana (dato del revisor): están entre las de la M. Todas son vivas. Las otras 51 504 disposiciones con dos parejas con letra pesada tienen 3392 muertas. Todas tienen la forma.

## 5. El Teorema B

**Teorema B (a lo sumo dos parejas en el medio; a mano, sobre L, M y N).** Supongamos que $W_c$ tiene exactamente dos parejas y que vale (H). Sea $C$ una falla de dos pasos. Entonces:

1. $W_{c-1}$ tiene a lo sumo dos parejas;
2. cada una tiene una letra más pesada que $y$;
3. si $W_{c-1}$ tiene dos parejas, toda continuación de $C$ tiene la forma de la Proposición N.

Acá $y$ es la más pesada de las cuatro letras de las parejas de $W_c$, como en el Teorema A.

*Prueba.* Por la Consecuencia 12, las parejas de $W_c$ están separadas e $y\le c-4$. Sea $B$ una continuación de $C$. Es muerta y está rodeada.

- Por (E1), ninguna pareja de $B$ tiene una letra de $I$. Entonces cada pareja de $B$ es liviana o tiene una letra pesada.
- Por la Proposición L, $B$ no tiene parejas livianas. Entonces toda pareja de $B$ tiene una letra pesada.
- Por la Proposición M, $B$ tiene a lo sumo dos parejas.
- Si tiene dos, la Proposición N da la forma.

Las parejas de $B$ son las de $W_{c-1}$. $\square$

*Forma de una continuación.* Con dos parejas, toda continuación de una falla es $A_0\;P_1\;Z\;P_2\;A_1$. $P_1$ y $P_2$ son los bloques pareja. $A_0$ y $A_1$ tienen solo letras más livianas que $u$ o más pesadas que $y$. El tramo $Z$ tiene a $x$ y a $y$, juntas en el sentido del punto 2. Una de $u$ y $v$ está antes de las dos y la otra después. Cada una está en $Z$ o en una pareja.

*Con palabras compatibles.* La Consecuencia 6 de [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7, dice: con a lo sumo una pareja en $W_{c-1}$ no hay fallas de dos pasos. Junta dos lemas. El Lema S trata $W_{c-1}$ sin parejas: su prueba no usa compatibilidad. El Lema S′ trata una pareja: su prueba usa palabras compatibles. Entonces, en un sistema de ternas, una falla de dos pasos tiene exactamente dos parejas en $W_{c-1}$.

*Con palabras abstractas y (H).* El revisor argumenta que la prueba del Lema S′ vale con (H) en lugar de la compatibilidad (informe, §4.4). Nadie revisó ese argumento. Con él, toda falla de dos pasos con (H) tiene exactamente dos parejas en $W_{c-1}$. Sin él es un dato: vale en todas las fallas halladas hasta $c=11$ (§6).

*Coincide con los datos.* La parte 7 del control lee las fallas publicadas de [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), con $c=7$ a 10. Calcula todas sus continuaciones y comprueba los tres puntos. Son 16, 144, 1152 y 9744 fallas, con 48, 1296, 40 320 y 1 589 144 continuaciones. Ninguna contradice el teorema.

Usamos las palabras de [Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md), §1: pila, sistema bueno, primer prefijo malo. La numeración sigue la de las notas anteriores.

**Consecuencia 13 (cima en dos ternas).** Sea $M$ un primer prefijo malo con cima $c$. Supongamos que la cima está en exactamente dos ternas, $\{u,v,c\}$ y $\{x,y,c\}$, con $y$ el más pesado de los cuatro puntos. Entonces:

1. $W_{c-1}$ tiene exactamente dos parejas;
2. cada una tiene un punto mayor que $y$;
3. $W_{c-2}$ tiene al menos una pareja.

Dicho con puntos: el punto $c-1$ cierra exactamente dos ternas. Cada una tiene un punto entre $y+1$ y $c-2$. El punto $c-2$ cierra alguna terna.

*Prueba.* El prefijo anterior es bueno. Su pila termina en $C$, $B$. Si $C$ tuviera una continuación viva $B'$, cambiar $B$ por $B'$ y agregar $E$ daría una pila de $M$. Entonces $C$ es una falla de dos pasos. Las palabras de un sistema cumplen (H). El Teorema B da: a lo sumo dos parejas en $W_{c-1}$, cada una con un punto mayor que $y$. La Consecuencia 9 dice: $W_{c-1}$ tiene tres parejas o más, o tiene dos y $W_{c-2}$ tiene alguna. Queda el segundo caso. $\square$

**Qué queda para «la cima en tres ternas o más».** Juntamos las consecuencias 9, 11, 12 y 13. Sea un primer prefijo malo con la cima en exactamente dos ternas. Entonces:

- las parejas de $W_c$ están separadas, y sus cuatro puntos son menores o iguales que $c-4$;
- $W_{c-1}$ tiene exactamente dos parejas, cada una con un punto mayor que $y$;
- $W_{c-2}$ tiene al menos una pareja;
- toda pila del prefijo anterior termina en $C$, $B$, con $C$ una falla de dos pasos.

El caso de tres parejas o más en $W_{c-1}$ queda cerrado. El caso que queda existe en dos pasos: con $c=11$ hay fallas de dos pasos con una pareja en $W_{c-2}$ (§6). Para cerrarlo hace falta un lema de tres pasos con parejas en $W_{c-2}$. La [nota siguiente](TRES_PASOS_UNA_PAREJA.md) lo prueba con una sola pareja. Queda el caso de dos parejas o más en $W_{c-2}$.

## 6. El Lema D, las fallas reducidas y el dato de $c=11$

Esta sección trata enunciados de dos pasos. $W_c$ tiene exactamente dos parejas.

- Una letra $z$ es *genérica* si $z\le c-3$ y es suelta en $W_{c-2}$, en $W_{c-1}$ y en $W_c$.
- $C$ es *cerrada* si ninguna continuación suya es viva. Una falla de dos pasos es una $C$ cerrada con alguna continuación.

**Hecho 3 (partir en $C$).** Sea $C'$ la disposición $C$ con una pareja partida. Toda continuación de $C'$ es una continuación de $C$. Si $C$ es cerrada, $C'$ es cerrada.

*Prueba.* Todo prefijo de $C$ es un prefijo de $C'$. $\square$

**Lema D (quitar en una falla; a mano).** Sea $C$ cerrada y sea $z$ una letra genérica. Sea $C^-$ la disposición $C$ sin $z$, en la ventana sin $z$. Entonces $C^-$ es cerrada. O sea: $C^-$ es una falla de dos pasos con $c-1$, o no tiene continuación.

*Prueba.* Supongamos una cadena $C^-\to B^-\to E^-$ en la ventana sin $z$. La letra $z$ pesa menos que $n$ y que $g$. Sea $Q_0$ el prefijo de $C^-$ formado por los bloques anteriores a $z$ en $C$. El corolario del Lema H da una cadena $C\to B\to E$. Ahí $B$ y $E$ son $B^-$ y $E^-$ con el bloque $z$ agregado. Son disposiciones de $W_{c-1}$ y de $W_c$, porque $z$ es suelta en las dos. Entonces $C$ tiene una continuación viva. $\square$

- Una letra genérica $z$ de una falla $C$ es *borrable* si $C^-$ tiene alguna continuación. Entonces $C^-$ es una falla de dos pasos con $c-1$, con las mismas parejas.
- Una falla es *reducida* si no tiene letras borrables.

*Criterio.* Decimos que $z$ está *en un hilo* de $C\to B$ si es suelta en las dos y el prefijo anterior a $z$ en $B$ sirve al prefijo anterior a $z$ en $C$. Una letra genérica es borrable si y solo si está en un hilo de alguna continuación de $C$. Una dirección es el Lema H′. La otra es el Lema H.

*Consecuencia.* Toda falla de dos pasos sale de una falla reducida: se le insertan letras genéricas, una por vez, y cada paso da una falla. La recíproca no vale: insertar una letra en una falla puede dar una disposición con continuación viva.

*Un ejemplo de letra no borrable.* Con $c=10$: $W_8$ sin parejas, $W_9$ con $\{0,4\},\{5,6\}$, $W_{10}$ con $\{0,1\},\{2,3\}$ y $C=0\;2\;5\;6\;3\;4\;1\;7$. Las continuaciones de $C$ son cuatro: $[0\,4]$, después 7 y 8 en algún orden, después 2 y 3 en algún orden, después $1\;[5\,6]$. La única letra genérica es 7. Está última en $C$ y segunda o tercera en $B$: no está en un hilo. $C$ sin 7 no tiene continuación.

**Datos (asistidos por cómputo).** El [control inverso](control_fallas_inverso.cpp) busca todas las fallas de dos pasos con palabras abstractas y (H). Usa la Consecuencia 12: arma primero las disposiciones muertas y rodeadas. Con la opción `d` busca de forma directa, sin lemas. Los dos modos dan las mismas fallas hasta $c=9$.

- *Suma de control.* El programa calcula una cifra de 64 bits por falla. Mezcla las parejas de $W_{c-2}$ y de $W_{c-1}$, la cima y los bloques de $C$. La suma de control es la suma de esas cifras, módulo $2^{64}$. Por eso no depende del orden. La función está en el control: `anota` y `mezcla`.
- *Antecedentes.* [Pareja alta](DOS_PASOS_PAREJA_ALTA.md), §6, ya da las 24 fallas de $c=7$: 16 de sistemas y 8 con $\{0,1\}$ en $W_5$. Su revisión da 216 y 1728 con $c=8$ y 9.
- *La familia $F$ y su variante.* La familia $F$ de [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7, tiene $W_{c-2}$ sin parejas. Son 16, 144, 1152, 9600 y 86 400 fallas con $c=7$ a 11. Llamamos *variante* a las fallas con la sola pareja $\{0,1\}$ en $W_{c-2}$ y el bloque $[0\,1]$ en $C$, en las mismas palabras $W_{c-1}$ y $W_c$. Son 8, 72, 576, 4800 y 43 200. Ninguna está en un sistema de ternas.

| $c$ | Fallas | En sistemas de ternas | Suma de control | Con pareja en $W_{c-2}$ distinta de $\{u,v\}$ | Reducidas |
|---|---|---|---|---|---|
| 7 | 24 | 16 | `9375009d84fd00f9` | 0 | 24 |
| 8 | 216 | 144 | `360d65e2c915954e` | 0 | 0 |
| 9 | 1728 | 1152 | `7152b831196527c9` | 0 | 0 |
| 10 | 14 544 | 9744 | `561e3a651219ce02` | 0 | 144 |
| 11 | 135 192 | 91 992 | `7a29796d143dc2fe` | 224 | 832 |

*Lectura.*

- En toda falla hallada, $W_{c-1}$ tiene exactamente dos parejas. Hasta $c=10$ el registro recorre todas las palabras $W_{c-1}$. Con $c=11$ lo hace solo el anexo del registro, con una versión anterior del programa (§8). El Teorema B da «a lo sumo dos». Los Lemas S y S′ descartan cero y una: ver el §5.
- Con $c=8$ y 9, toda falla tiene todas sus letras genéricas borrables: sale de las 24 fallas de $c=7$.
- Con $c=10$ aparecen 144 fallas reducidas nuevas. Tienen una letra genérica, no borrable. Son las fallas fuera de la familia $F$ y de su variante. Las 144 están en sistemas de ternas.
- Con $c=11$, 86 400 fallas son de la familia $F$ y 43 200 de su variante. Sus cuatro letras genéricas son borrables. Las otras 5592 están en 18 ternas de palabras: la tabla de abajo.
- De esas 5592, 144 no tienen letras genéricas. Las otras 5448 tienen alguna letra genérica no borrable. 4760 tienen además una letra borrable. Las reducidas son 832: las 224 del punto siguiente y 608 sin parejas en $W_{c-2}$.
- El Lema D se comprobó en cada borrado: ninguna $C^-$ tiene una continuación viva. Con $c=11$ son 523 160 borrados.
- El dato de $c=11$ refuta los dos rasgos que Once puntos, §7, veía en todas las fallas conocidas. El primero: $W_{c-2}$ sin parejas. El segundo: $W_c$ con la pareja $\{0,1\}$. Hay 64 fallas con la cima $\{0,2\},\{3,4\}$ y 592 con la cima $\{1,2\},\{3,4\}$. Todas están en sistemas de ternas.

*Las 18 ternas de palabras de $c=11$.* Salen del registro. El revisor las halló por otro camino, con las mismas cuentas.

| $W_9$ | $W_{10}$ | $W_{11}$ | Fallas | Reducidas |
|---|---|---|---|---|
| sin parejas | $\{0,4\},\{5,6\}$ | $\{0,1\},\{2,3\}$ | 224 | 0 |
| sin parejas | $\{0,4\},\{5,7\}$ | $\{0,1\},\{2,3\}$ | 96 | 0 |
| sin parejas | $\{0,4\},\{6,7\}$ | $\{0,1\},\{2,3\}$ | 160 | 0 |
| sin parejas | $\{0,5\},\{6,7\}$ | $\{0,1\},\{2,3\}$ | 144 | 48 |
| sin parejas | $\{0,5\},\{6,7\}$ | $\{0,1\},\{2,4\}$ | 144 | 48 |
| sin parejas | $\{0,5\},\{6,7\}$ | $\{0,1\},\{3,4\}$ | 176 | 48 |
| sin parejas | $\{0,5\},\{6,7\}$ | $\{0,2\},\{3,4\}$ | 64 | 0 |
| sin parejas | $\{1,4\},\{5,6\}$ | $\{0,1\},\{2,3\}$ | 992 | 0 |
| sin parejas | $\{1,4\},\{5,7\}$ | $\{0,1\},\{2,3\}$ | 456 | 0 |
| sin parejas | $\{1,4\},\{6,7\}$ | $\{0,1\},\{2,3\}$ | 560 | 0 |
| sin parejas | $\{1,5\},\{6,7\}$ | $\{0,1\},\{2,3\}$ | 624 | 128 |
| sin parejas | $\{1,5\},\{6,7\}$ | $\{0,1\},\{2,4\}$ | 624 | 128 |
| sin parejas | $\{1,5\},\{6,7\}$ | $\{0,1\},\{3,4\}$ | 736 | 128 |
| sin parejas | $\{1,5\},\{6,7\}$ | $\{1,2\},\{3,4\}$ | 144 | 80 |
| sin parejas | $\{2,5\},\{6,7\}$ | $\{1,2\},\{3,4\}$ | 224 | 0 |
| $\{0,8\}$ | $\{1,5\},\{6,7\}$ | $\{1,2\},\{3,4\}$ | 32 | 32 |
| $\{0,8\}$ | $\{2,5\},\{6,7\}$ | $\{1,2\},\{3,4\}$ | 112 | 112 |
| $\{1,8\}$ | $\{1,5\},\{6,7\}$ | $\{1,2\},\{3,4\}$ | 80 | 80 |
| | | Total | 5592 | 832 |

Dato del revisor: en las 18, toda disposición de toda palabra $W_8$ tiene una cadena de tres pasos. Son 385 560 disposiciones por terna de palabras. En las 15 primeras lo da también el Teorema T de [Tres pasos](TRES_PASOS_DOS_PAREJAS.md).

**El dato de $c=11$: una pareja en $W_{c-2}$.** Hasta $c=10$, toda falla tiene $W_{c-2}$ sin parejas, o con la sola pareja $\{u,v\}$. En un sistema de ternas $\{u,v\}$ no es pareja de $W_{c-2}$. Eso sugería un enunciado: «en un sistema de ternas, ninguna falla de dos pasos tiene una pareja en $W_{c-2}$». Con la Consecuencia 13 daría «la cima en tres ternas o más». El enunciado es falso con $c=11$.

- Hay 224 fallas con una pareja en $W_{c-2}$ distinta de $\{u,v\}$. Todas están en sistemas de ternas. Todas tienen la cima $\{1,2\},\{3,4\}$.
- Son tres ternas de palabras. $W_9=\{0,8\}$ y $W_{10}=\{1,5\},\{6,7\}$: 32 fallas. $W_9=\{0,8\}$ y $W_{10}=\{2,5\},\{6,7\}$: 112. $W_9=\{1,8\}$ y $W_{10}=\{1,5\},\{6,7\}$: 80.
- Un ejemplo: $C=[0\,8]\;1\;3\;5\;6\;7\;2\;4$, con $W_{10}=\{2,5\},\{6,7\}$. Sus continuaciones son cuatro: $[6\,7]$ y 0 en algún orden, después $1\;3\;4$, después 8 y 9 en algún orden, después $[2\,5]$. Las cuatro son muertas y tienen la forma de la Proposición N.
- La pareja de $W_{c-2}$ contiene la letra nueva de esa palabra, $c-3=8$. Su otra letra es 0 o 1.
- Las fallas de las dos primeras ternas no tienen letras genéricas. Las de la tercera tienen una, el 0, y no es borrable.

*Comprobaciones.* El control inverso dio las 224 en dos corridas: con todas las palabras $W_{10}$, y solo con las de dos parejas. El [control de la pareja de abajo](control_pareja_abajo.py) no usa el control inverso. Busca con la búsqueda del control de esta nota y da 32, 112 y 80.

**Tres pasos en esas tres ternas de palabras (dato).** El mismo control recorre toda palabra abstracta $W_8$ y toda disposición $D$ suya: 385 560 disposiciones por terna de palabras. Toda $D$ tiene una cadena $D\to C'\to B\to E$. Entonces esas ventanas no dan un primer prefijo malo. El lema de tres pasos sigue sin fallas conocidas.

*Lectura.* El lema de dos pasos no decide el caso que queda. El de tres pasos tenía prueba solo con $W_{c-2}$ sin parejas: es el Teorema T. La [nota siguiente](TRES_PASOS_UNA_PAREJA.md) lo prueba con una sola pareja en $W_{c-2}$: es su Teorema T″. Cubre estas tres ternas de palabras.

## 7. Límites

**(a) Dos parejas con letra pesada.** La Proposición M es falsa con dos parejas. Los núcleos con dos parejas con letra pesada tienen 220 disposiciones muertas: son las de la Proposición N. Hay de todo tipo de pareja: con $u$ o $v$, con otra letra liviana, y con dos letras pesadas. Ejemplos con la cima $\{0,1\},\{2,3\}$: $[0\,4]\;2\;3\;[1\,5]$, $[1\,4]\;2\;3\;0\;[5\,6]$ y $[4\,5]\;0\;2\;3\;1\;[6\,7]$. La primera es una continuación de $C=0\;1\;2\;3\;4$, de la familia $F$, con $c=7$. La segunda es el núcleo de una continuación de una falla nueva de $c=10$: sale de $C=1\;2\;5\;6\;3\;4\;0\;7$ al quitar las letras 7 y 8. Con esa cima no hay otra letra liviana. Un ejemplo del revisor la tiene: $[0\,5]\;1\;3\;4\;[2\,6]$ con la cima $\{1,2\},\{3,4\}$. Otro: $[0\,5]\;3\;4\;2\;[1\,6]$ con la cima $\{0,2\},\{3,4\}$. Ahí la letra 1 está entre $u$ y $v$. Las dos son muertas: lo comprobó también el autor.

**(b) La Proposición L pide «rodeada».** Hay disposiciones muertas con una pareja liviana. Ejemplo: cima $\{2,3\},\{4,5\}$ y $B=2\;[0\,1]\;4\;3$. Hasta 7 letras son 2266. La unidad es el par de disposición muerta y cima, con una sola pareja en $W_{c-1}$, y liviana. El registro las llama «disposiciones muertas». Ninguna está rodeada. Más aún (dato del revisor): ninguna tiene letras pesadas, porque todas tienen $y\ge c-2$. Entonces este límite muestra que hace falta una letra pesada. No muestra que haga falta «rodeada»: ver el §4.

**(c) La Proposición M pide $y\le c-2$.** Con $y=c-1$ la letra nueva está en la pareja pesada de $W_c$. Los núcleos de 9 letras con tres parejas tienen entonces 252 disposiciones muertas. En todas, las tres parejas son livianas. Ejemplo, con $c=10$: cima $\{0,7\},\{8,9\}$ y $B=0\;8\;[1\,2]\;[3\,4]\;[5\,6]\;7$. Vale (H): 8 es suelta en $W_9$.

**(d) Insertar no conserva «muerta».** $B=[0\,4]\;2\;3\;[1\,5]$ es muerta con la cima $\{0,1\},\{2,3\}$. Hay 35 formas de insertarle una letra suelta: 7 rangos de peso y 5 lugares. En 19 el resultado es una disposición viva. Ejemplo: una letra más liviana que todas, puesta al principio. Da $0\;[1\,5]\;3\;4\;[2\,6]$ con la cima $\{1,2\},\{3,4\}$. Sigue en $E=5\;[1\,2]\;6\;7\;[3\,4]\;0$. Al revés: quitar el 0 de esa disposición viva da una muerta.

**(e) El método no alcanza a los enunciados de dos pasos.** El Lema D quita letras genéricas de una $C$ cerrada. Una falla pide además una continuación. Quitar una letra puede dejar a $C$ sin continuación: es una letra no borrable. Las 144 fallas reducidas de $c=10$ tienen una. Por eso un enunciado sobre fallas de dos pasos no se reduce a casos finitos con este método. El dato de $c=11$ muestra que hay fallas reducidas nuevas con $c$ mayor.

**(f) No se parte una pareja del medio en dos pasos.** El Hecho 1 parte parejas de $W_{c-1}$ en un enunciado de un paso. En dos pasos no sirve: partir una pareja de $B$ conserva $C\to B$ y «muerta», pero $C$ gana otras continuaciones.

## 8. Controles

- [control_dos_parejas_medio.py](control_dos_parejas_medio.py): `python3 -B control_dos_parejas_medio.py`. Usa solo la biblioteca estándar. No importa otros controles. Pide Python 3.10 o posterior. Tarda unos 25 minutos. [Registro](control_dos_parejas_medio.log).
  - *Parte 0.* Compara la búsqueda de continuaciones con la fuerza bruta de la definición literal, hasta 5 letras en $B$.
  - *Parte 1.* Hechos 1 y 2. Recorre toda $B$ muerta de hasta 6 letras, con toda palabra $W_c$ de dos parejas. Parte cada pareja en los dos órdenes y quita cada letra quitable. El resultado tiene que ser una disposición muerta.
  - *Parte 2.* Base de la Proposición L. *Parte 3.* Base de la Proposición M. *Parte 4.* Las dos bases de la Proposición N. Cada continuación hallada se revisa con la definición literal.
  - *Parte 5.* Las tres proposiciones sin reducción, hasta 8 letras en $B$.
  - *Parte 6.* Los límites (a), (b), (c) y (d).
  - *Parte 7.* El Teorema B en las fallas publicadas. Lee `dos_pasos_fallas.txt` y `dos_pasos_fallas_c10.txt`.
- [control_fallas_inverso.cpp](control_fallas_inverso.cpp): `c++ -O2 -std=c++17 -o control_fallas_inverso control_fallas_inverso.cpp`. Uso: `./control_fallas_inverso c [d] [r] [mod res] [tmin] [tmax]`. La letra `d` pide el modo directo. La letra `r` comprueba el Lema D en cada letra genérica de cada falla. `mod res` reparte las palabras $W_{c-1}$ entre procesos. `tmin tmax` limita la cantidad de parejas de $W_{c-1}$.
  - [Registro](control_fallas_inverso.log): junta las corridas `7 r`, `7 d`, `8 r`, `8 d`, `9 r`, `9 d`, `10 r` y los cuatro repartos de $c=11$, `11 r 4 res 2 2`. Con $c\le 10$ tarda cinco minutos. Los repartos de $c=11$ tardan 42, 3, 148 y 8 minutos.
  - Esos cuatro repartos miran solo las palabras $W_{c-1}$ con dos parejas. El Teorema B descarta tres o más. Los Lemas S y S′ descartan cero y una: el S′, con la salvedad del §5.
  - *Anexo del registro.* Tiene cuatro corridas de una versión anterior del programa, sin la opción `r`. Recorren todas las palabras $W_{c-1}$ con $c=11$. Dan las mismas fallas y las mismas sumas. Tardaron cuatro horas de procesador. El programa publicado hace ese recorrido con `11 4 res`. No se repitió con él.
- [control_pareja_abajo.py](control_pareja_abajo.py): `python3 -B control_pareja_abajo.py`. Importa el control de esta nota. Comprueba las tres ternas de palabras de $c=11$: cuenta las fallas, revisa sus continuaciones y busca la cadena de tres pasos desde toda disposición de toda palabra $W_8$. Tarda un minuto y medio. [Registro](control_pareja_abajo.log).

## 9. Revisión

Revisó otra instancia de IA, Claude Fable 5.2 (Anthropic), en una sesión separada. Ningún humano revisó la nota ni la revisión. El informe es [REVISION_DOS_PAREJAS_EN_EL_MEDIO.md](REVISION_DOS_PAREJAS_EN_EL_MEDIO.md). Sus programas y registros están en [revision_dos_parejas_en_el_medio](revision_dos_parejas_en_el_medio/).

**Independencia.** El revisor no leyó los controles ni sus registros. No leyó la nota siguiente. Escribió sus programas desde el texto de la nota: un motor en C++ y otros en Python. Límite: el autor y el revisor son instancias del mismo modelo. Sus errores pueden coincidir.

**Qué revisó a mano.** Los Hechos 1, 2 y 3, las reducciones de las Proposiciones L, M y N, el Teorema B, la Consecuencia 13, el Lema D y el criterio del hilo. No halló errores en los enunciados del cuerpo ni en las pruebas.

**Qué repitió por cómputo.**

- Las bases de L, M y N, cifra por cifra. Las tres proposiciones sin la reducción, hasta 8 letras.
- El Teorema B en las 11 056 fallas publicadas, con $c=7$ a 10.
- Las fallas de $c=7$, 8 y 9 por búsqueda directa: 24, 216 y 1728.
- El dato de $c=11$: las tres ternas de palabras, con 32, 112 y 80 fallas, y el dato de tres pasos.
- Las 18 ternas de palabras de $c=11$, con 5592 fallas y 832 reducidas. Las 129 600 fallas restantes, sin fallas reducidas.
- Los límites (a) a (f).

**Qué repitió solo en parte.** No repitió el recorrido completo de $c=10$ ni el de $c=11$. Subió las fallas con una letra borrable por inserción, desde la lista de $c-1$. Buscó fallas de $c=11$ en 45 pares de palabras $W_{10}$ y $W_{11}$. Queda una cosa sin repetir: que no haya otras fallas reducidas con $c=10$ y con $c=11$. De eso dependen las dos últimas filas de la tabla del §6.

**Cifras que diferían.** Tres, las tres por redacción. La nota contaba 131 664 sin decir «a lo sumo dos parejas». Contaba 2266 sin decir la unidad. Llamaba «familia $F$» a 129 600 fallas: 86 400 son de la familia $F$ y 43 200 de su variante.

**Objeciones.** Hizo 14: tres de gravedad media y once menores. Ninguna toca un teorema. Están aplicadas.

1. *Media.* El Resumen enunciaba «Un enunciado falso» sin «en un sistema de ternas» y sin «distinta de $\{u,v\}$». Así falla desde $c=7$.
2. *Media.* El Resumen enunciaba el Hecho 2 sin «suelta en $W_c$». Así es falso. El §2 da ahora el ejemplo del revisor.
3. *Media.* «Familia $F$» nombraba dos familias. El §6 define ahora la variante.
4. *Menor.* La cuenta de fallas reducidas de $c=11$ estaba incompleta. La corrida que faltaba terminó: ver los cambios posteriores.
5. *Menor.* La comprobación directa de L no decía «a lo sumo dos parejas».
6. *Menor.* El límite (b) no decía la unidad de 2266. Sus ejemplos no tienen letras pesadas.
7. *Menor.* «Es el Teorema B» no justificaba mirar solo palabras con dos parejas. Ahora el §5 y el §8 citan los Lemas S y S′, y el registro tiene el anexo.
8. *Menor.* Faltaban la definición de la suma de control y la lista de las 18 ternas de palabras. Una frase sobre letras borrables era falsa para 144 fallas.
9. *Menor.* Los 13 casos de L no son núcleos. Los 427 casos son 91 núcleos y 336 más.
10. *Menor.* Dos frases del Resumen decían más que el cuerpo: la de la Consecuencia 13 y «las puntas».
11. *Menor.* «Forma de una continuación» no cubría a $u$ o $v$ dentro de una pareja.
12. *Menor.* El límite (a) no mostraba una pareja con otra letra liviana. Dos frases nombraban mal los ejemplos.
13. *Menor.* Nombres repetidos. El tramo del medio se llama ahora $Z$. El §1 avisa de «núcleo» y de «genérica».
14. *Menor.* Faltaban tres antecedentes. El dato de $c=11$ refuta también el segundo rasgo de Once puntos.

**Datos del revisor que la nota usa.** Están marcados como datos del revisor: el ejemplo del Hecho 2, las dos observaciones sobre las hipótesis del §4, el argumento del Lema S′ con (H), el dato de tres pasos en las 18 ternas y los dos ejemplos del límite (a). Nadie revisó sus argumentos a mano.

**Cambios posteriores a la revisión.** El revisor no los leyó.

- La corrida `11 r 4 2 2 2` terminó. Da 129 600 fallas, ninguna reducida, y 518 400 borrados sin continuación viva. La celda de las reducidas de $c=11$ quedó en 832, sin marca. La cuenta del revisor da lo mismo.
- El registro del control inverso tiene ahora los cuatro repartos de $c=11$ con la opción `r`, y un anexo con las corridas de la versión anterior.
- La tabla de las 18 ternas de palabras sale del registro del autor. Coincide con la del informe, fila por fila.
- El autor comprobó aparte los ejemplos nuevos del límite (a), con las funciones del control.

**Datos del revisor que la nota no usa.** Son de sus programas. Nadie los repitió.

- Con $y=c-1$ y tres parejas o más, una disposición muerta tiene $u$, $v$ y $x$ sueltas y todas sus parejas livianas.
- Los Hechos 1 y 2 valen con toda palabra $W_c$, hasta 7 letras.
- Con tres parejas en $W_c$ el Teorema B es falso: hay fallas con tres parejas en $W_{c-1}$ desde $c=7$.
- Partir una pareja de $W_{c-1}$ en una falla da siempre una continuación viva, hasta $c=9$.

**Qué no revisó.** Los controles del autor y sus registros. El recorrido completo de $c=10$ y de $c=11$. Las sumas de control. La nota siguiente y su Teorema T″. Las pruebas de los Lemas E y P, del Teorema A y de las Consecuencias 6, 9, 11 y 12.
