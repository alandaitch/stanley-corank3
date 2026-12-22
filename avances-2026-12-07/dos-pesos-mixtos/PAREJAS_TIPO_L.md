# Tipo L: una disposición cerrada tiene a lo sumo dos parejas

*22 de diciembre de 2026. Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.*

Esta nota sigue a [El criterio del esqueleto](CRITERIO_DEL_ESQUELETO.md) y a [El tipo T](TIPO_T.md). Usa su modelo: orden por peso puro y pila de un lado. No trata pesos generales ni rectas largas.

*Alcance del título.* Ventanas de tipo L con (K1) y (K2). Las palabras son abstractas. La nota no decide si el tipo L tiene fallas de dos pasos con dos parejas abajo. La Pregunta W sigue abierta.

## Resumen

- **Formas (§1).** Una pareja de $C$ puede cumplir la forma (a) o la forma (b). Forma (a): la pareja tiene una letra más pesada que $r'$ y está en una punta. Forma (b): sus dos letras son más livianas que $p$, y la pareja está entre $r$ y $r'$.
- **Teorema L1 (§2; a mano más cómputo).** En una $C$ cerrada, toda pareja cumple (a) o (b).
- **Teorema L2 (§3; a mano más cómputo).** En una $C$ cerrada, dos parejas cumplen las dos la forma (a), en lados opuestos.
- **Teorema L3 (§4; a mano, sobre L2).** Una $C$ cerrada tiene a lo sumo dos parejas.
- **Consecuencia 21 (§4).** Si $W_{c-2}$ tiene tres parejas o más, toda disposición tiene cadena. Lo mismo si tiene una pareja sin los pesos de (a) ni de (b).
- **Consecuencia 22 (§4).** El cuadro del [relevo](CONTINUAR_22.md) queda más chico: $W_{c-2}$ tiene exactamente dos parejas, cada una con un punto más pesado que $r'$.
- **Datos (§5).** En los casos finales con dos parejas, hasta $c=14$, ninguna cerrada tiene continuación. Con una o dos letras genéricas, hasta $c=13$, tampoco. Con $c=11$, toda $D$ con una continuación cerrada tiene otra continuación con cadena.
- **Alcance con $c\le 13$ (§5; asistido por cómputo).** Con $c\le 13$, ninguna falla de dos pasos de tipo L tiene dos parejas o más en $W_{c-2}$. Entonces el cuadro pide $c\ge 14$.
- **Lo que queda (§7).** Probar que una cerrada con dos parejas no tiene continuación. O probar el lema de tres pasos del §5.

## 1. Marco

Las definiciones son las de [El criterio del esqueleto](CRITERIO_DEL_ESQUELETO.md), §1 y §2: ventana, viva, cadena, cerrada, falla de dos pasos, letra genérica, letra especial, «entre», (K1) y (K2). Las palabras son abstractas.

*La ventana de esta nota.* Es de tipo L, con (K1) y (K2).

- $W_c$ tiene exactamente dos parejas, $\{u,v\}$ y $\{x,y\}$, con $u<v<x<y$.
- $W_{c-1}$ tiene exactamente dos parejas, $\{p,h\}$ y $\{r,r'\}$, con $p<h<r<r'$. La letra $n=c-2$ es suelta en $W_{c-1}$.
- (K2) da $y<h$. Entonces $y<h<r<r'\le c-3$.
- Las letras especiales son $u$, $v$, $x$, $y$, $p$, $h$, $r$ y $r'$. Son siete u ocho: $p$ puede ser una letra de la cima.
- $W_{c-2}$ es cualquier palabra. En los programas, $r'$ se llama $s$.

*Régimen.* $C$ está en el régimen si $r$ y $r'$ están entre $p$ y $h$. El Teorema del esqueleto dice: una $C$ cerrada está en el régimen.

*Separar y lado.* Sea $Q$ una pareja de $C$. $Q$ *separa* si hay letras de $\{p,h,r,r'\}$ fuera de $Q$ a los dos lados de $Q$. Sea $Q$ una pareja que no separa. $Q$ es *izquierda* si esas letras son posteriores a $Q$. Es *derecha* si son anteriores. El *lado de afuera* de $Q$ es el lado sin esas letras.

*Forma (a).* Sea $Q=\{a,b\}$ con $a<b$. $Q$ cumple (a) si valen tres cosas.

- (a1) $b>r'$. Además $a<r$ o $a>r'$.
- (a2) $Q$ no separa.
- (a3) Del lado de afuera de $Q$ no hay letras especiales. Excepción: si $a>r'$, puede haber una sola.

*Forma (b).* $Q=\{a,b\}$ cumple (b) si $a<b<p$ y $Q$ está entre $r$ y $r'$.

*Pesos.* $Q$ tiene *los pesos de (a)* si cumple (a1). Tiene *los pesos de (b)* si $b<p$. Con (a1), $Q$ contiene a lo sumo una letra de $\{p,h,r,r'\}$: puede ser $p$ o $h$. Entonces quedan tres o cuatro fuera de $Q$, y el lado está bien definido.

*Condición (c).* Sea $C$ en el régimen, con $r$ y $r'$ en bloques distintos. Sea $\rho$ la letra de $\{r,r'\}$ más lejana a $p$. $C$ cumple (c) si ningún bloque entre $p$ y $\rho$ tiene una letra especial distinta de $r$ y de $r'$. Si cada bloque tiene a lo sumo una letra especial, (c) dice: entre las letras especiales, $p$, $r$ y $r'$ van seguidas. En una $C$ con dos parejas de los pesos de (a), $r$ y $r'$ son sueltas.

*Reducción que conserva parejas.* Marcamos algunas parejas de $C$. Partimos toda otra pareja de $C$, cada una en un orden a elección. Después quitamos toda letra genérica. Es la reducción de $C$ que conserva las parejas marcadas. La Proposición R dice: si $C$ es cerrada, la reducción es cerrada en la ventana reducida. La ventana reducida es de tipo L, con (K1) y (K2).

*Caso final con $k$ parejas.* $W_{c-2}$ tiene $k$ parejas y ninguna letra genérica. O sea: toda letra de 0 a $c-3$ es especial o está en una pareja de $W_{c-2}$. Una reducción que conserva $k$ parejas es un caso final con $k$ parejas. Sus letras son las especiales y las de las parejas marcadas. Entonces $9\le c\le 12$ con una pareja, y $9\le c\le 14$ con dos.

**Lema de lectura (a mano).** Sea $C'$ una reducción de $C$ que conserva $Q$. Cada una de estas propiedades vale en $C$ si y solo si vale en $C'$: (a1), los pesos de (b), «$Q$ separa», el lado de $Q$, (a3) y «$Q$ está entre $r$ y $r'$». Si $C$ no tiene letras especiales en parejas fuera de las marcadas, lo mismo vale para (c).

*Prueba.* Las operaciones no cambian el orden de peso. Eso da (a1) y los pesos de (b). Las letras especiales nunca se quitan. El orden de los bloques que quedan no cambia. Una pareja partida deja sus dos letras vecinas, en el lugar de la pareja. Entonces cada letra especial fuera de $Q$ queda del mismo lado de $Q$. Eso da «separa», el lado y (a3). Si $r$ y $r'$ comparten un bloque de $C$, $Q$ no está entre ellas, ni antes ni después de partir. Si no lo comparten, sus bloques no cambian de orden con $Q$. Para (c): sin letras especiales en parejas partidas, las operaciones solo quitan letras no especiales. Los bloques con letras especiales quedan en el mismo orden. $\square$

## 2. Una pareja

**Teorema L1 (a mano más cómputo).** Sea una ventana de tipo L con (K1) y (K2). Sea $C$ una disposición cerrada de $W_{c-2}$. Entonces toda pareja de $C$ cumple la forma (a) o la forma (b).

*Prueba.* Sea $Q$ una pareja de $C$. Sea $C'$ la reducción de $C$ que conserva solo $Q$. $C'$ es cerrada, por la Proposición R. Su ventana es un caso final con una pareja, con $9\le c\le 12$. La Parte 1 del control recorre todo caso final con una pareja y toda disposición suya del régimen, de los dos lados. Toda cerrada cumple (a) o (b). Fuera del régimen no hay cerradas, por el Teorema del esqueleto. Entonces $Q$ cumple (a) o (b) en $C'$. Por el Lema de lectura, las cumple en $C$. $\square$

**Las cifras de la Parte 1.** Los dos lados del régimen.

| $c$ | ventanas | disposiciones del régimen | cumplen (a) o (b) | cerradas | fallas de dos pasos |
|---|---|---|---|---|---|
| 9 | 84 | 8160 | 96 | 24 | 0 |
| 10 | 364 | 288 960 | 11 760 | 2888 | 0 |
| 11 | 504 | 3 386 880 | 197 760 | 40 648 | 144 |
| 12 | 225 | 13 608 000 | 994 560 | 171 000 | 0 |

- *Qué cuenta.* Una ventana es una terna de palabras $(W_{c-2},W_{c-1},W_c)$. La tabla cuenta toda ventana final: toda cima, toda $W_{c-1}$ de tipo L y toda pareja $Q$. Cuenta también las ventanas sin cerradas y las de régimen vacío.
- Las 24 cerradas de $c=9$ cumplen (b). Con $c=10$ hay 432 de (b) y 2456 de (a).
- Las 144 fallas de $c=11$ cumplen (a). Son 72 por lado. Todas tienen la pareja $\{0,8\}$: la letra más liviana y la más pesada, las dos no especiales. Ahí $p$ es $u$ o $v$.
- La condición es necesaria, no suficiente: la mayoría de las disposiciones con la forma tiene cadena.

*Lecturas del Teorema L1.* Sea $Q=\{a,b\}$, $a<b$, una pareja de $W_{c-2}$. En cada caso que sigue, toda disposición de $W_{c-2}$ tiene cadena.

- $Q$ contiene a $r$ o a $r'$.
- $p\le b\le r'$. Por ejemplo: $Q=\{p,h\}$, o $Q$ con sus dos letras entre $p$ y $r'$.
- $b>r'$ y $r\le a\le r'$.

La razón: $Q$ no tiene los pesos de (a) ni los de (b). Vale con cualquier otra pareja en $W_{c-2}$.

## 3. Dos parejas

**Teorema L2 (a mano más cómputo).** Sea una ventana de tipo L con (K1) y (K2). Sea $C$ una disposición cerrada. Sean $Q_1$ y $Q_2$ dos parejas de $C$. Entonces las dos cumplen la forma (a), y tienen lados opuestos: una es izquierda y la otra es derecha.

*Prueba.* Sea $C'$ la reducción de $C$ que conserva $Q_1$ y $Q_2$. $C'$ es cerrada. Su ventana es un caso final con dos parejas, con $9\le c\le 14$. Por el Teorema L1, cada pareja de $C'$ cumple (a) o (b). La Parte 2 del control recorre todo caso final con dos parejas, con $9\le c\le 14$. Evalúa toda disposición del régimen cuyas dos parejas cumplen (a) o (b), de los dos lados. En toda cerrada, las dos parejas cumplen (a) y tienen lados opuestos. El Lema de lectura pasa la forma y el lado de $C'$ a $C$. $\square$

*Sobre el filtro.* La Parte 2 calcula la forma de cada pareja en la reducción que conserva solo esa pareja. Es la misma forma que en $C'$, por el Lema de lectura. La Parte 2 bis repite el recorrido sin filtro, con $c\le 12$: evalúa toda disposición del régimen. Halla las mismas cerradas.

**Complemento (c) (a mano más cómputo).** Sea $C$ cerrada con exactamente dos parejas. Entonces $C$ cumple (c).

*Prueba.* La reducción que conserva las dos parejas no parte ninguna pareja. Es un caso final cerrado. La Parte 2 pide (c) en toda cerrada. El Lema de lectura la pasa a $C$. $\square$

**Las cifras de la Parte 2.** Los dos lados del régimen.

| $c$ | ventanas | disposiciones del régimen | pasan el filtro | cerradas | con continuación |
|---|---|---|---|---|---|
| 9 | 420 | 5280 | 0 | 0 | 0 |
| 10 | 4410 | 417 000 | 312 | 0 | 0 |
| 11 | 16 632 | 12 579 840 | 28 256 | 576 | 0 |
| 12 | 28 980 | 188 697 600 | 813 120 | 10 528 | 0 |
| 13 | 23 760 | 1 437 004 800 | 9 660 480 | 70 720 | 0 |
| 14 | 7425 | 4 490 640 000 | 42 271 680 | 172 704 | 0 |

- Ninguna cerrada con dos parejas de un caso final tiene continuación. No hay fallas de dos pasos.
- La Parte 2 bis evalúa las 201 699 720 disposiciones del régimen con $c\le 12$. Da las mismas 576 y 10 528 cerradas.

*La forma de una cerrada con dos parejas.* Juntamos L2 y (c). Sea $p$ anterior a $h$. Entre las letras especiales, el orden es: a lo sumo una letra de la cima, $Q_1$, letras de la cima, $p$, $r$ y $r'$ en algún orden, letras de la cima, $h$, letras de la cima, $Q_2$, a lo sumo una letra de la cima. La letra $p$ puede estar en $Q_1$. La letra $h$ puede estar en $Q_2$. Del lado de afuera de cada pareja hay a lo sumo una letra especial, y solo si la pareja tiene sus dos letras más pesadas que $r'$. Dato del revisor: en sus corridas, esa letra pesa menos que $p$. Las letras genéricas van en cualquier lugar. Con $h$ anterior a $p$ vale el orden invertido.

## 4. A lo sumo dos parejas

**Teorema L3 (a mano, sobre el Teorema L2).** Sea una ventana de tipo L con (K1) y (K2). Una disposición cerrada de $W_{c-2}$ tiene a lo sumo dos parejas.

*Prueba.* Sea $C$ cerrada con tres parejas $Q_1$, $Q_2$ y $Q_3$. Por el Teorema L2, ninguna separa. Cada una es izquierda o derecha. El lado de una pareja se lee en $C$: no depende de la otra pareja. Por el Teorema L2, $Q_1$ y $Q_2$ tienen lados opuestos. Lo mismo $Q_1$ y $Q_3$, y lo mismo $Q_2$ y $Q_3$. Hay solo dos lados. Es una contradicción. $\square$

*Comprobación.* La Parte 3 del control recorre casos finales con tres parejas. Con $c=11$, 12 y 13 evalúa las disposiciones que pasan el filtro: todas tienen cadena. Con $c=11$ y 12 evalúa además toda disposición del régimen de un lado: todas tienen cadena. El otro lado sale por la inversión. El revisor evaluó los dos lados con $c=9$ a 12: ninguna cerrada. La prueba no usa esta parte.

**Consecuencia 21.** Sea una ventana de tipo L con (K1) y (K2). En cada caso que sigue, toda disposición de $W_{c-2}$ tiene cadena.

1. $W_{c-2}$ tiene tres parejas o más.
2. $W_{c-2}$ tiene una pareja sin los pesos de (a) ni los de (b).
3. $W_{c-2}$ tiene dos parejas, y una de ellas no tiene los pesos de (a).
4. $W_{c-2}$ tiene dos parejas y $r'\ge c-4$.

*Prueba.* Las parejas de $C$ son las de $W_{c-2}$. El punto 1 es el Teorema L3. El punto 2 es el Teorema L1. El punto 3 es el Teorema L2. En el punto 4, dos parejas con los pesos de (a) piden dos letras distintas más pesadas que $r'$. Las letras de $W_{c-2}$ llegan hasta $c-3$. Con $r'\ge c-4$ hay a lo sumo una. $\square$

**Consecuencia 22 (el cuadro).** Sea un sistema de ternas. Sea $C$ una falla de dos pasos con exactamente dos parejas en $W_c$ y con dos parejas o más en $W_{c-2}$. Entonces:

1. la ventana es de tipo L;
2. $W_{c-2}$ tiene exactamente dos parejas, $\{a_1,b_1\}$ y $\{a_2,b_2\}$;
3. $b_1$ y $b_2$ son más pesadas que $r'$, y $r'\le c-5$;
4. $C$ tiene la forma del §3.

*Prueba.* Un sistema de ternas cumple (H). Entonces la ventana cumple (K1) y (K2): ver [El criterio del esqueleto](CRITERIO_DEL_ESQUELETO.md), §1. La Consecuencia 19 de [El tipo T](TIPO_T.md) da el tipo L o el tipo F. La Consecuencia 20 descarta el tipo F: ahí $W_{c-2}$ no tiene parejas. $C$ es cerrada. Los puntos 2, 3 y 4 son los Teoremas L3 y L2, el complemento (c) y la Consecuencia 21. $\square$

*Lectura en ternas.* Una pareja $\{a,b\}$ de $W_{c-2}$ es la terna $\{a,b,c-2\}$. En el cuadro, el punto $c-2$ está en exactamente dos ternas con puntos menores. Cada una tiene un punto más pesado que $r'$. Los puntos $r$ y $r'$ son los de la terna $\{r,r',c-1\}$.

*Con $c\le 13$.* El §5 muestra que el cuadro pide $c\ge 14$.

*Qué no dice.* No dice que el cuadro sea imposible. Falta probar que una $C$ con esa forma no tiene continuación, o hallarle a la pila otra salida.

## 5. Datos

Esta sección no prueba nada. Son cuentas de los controles.

**Fallas con una pareja.** Los dos lados del régimen. La Parte 4 evalúa las disposiciones que cumplen (a) o (b).

| ventanas | $c$ | evaluadas | cerradas | fallas de dos pasos |
|---|---|---|---|---|
| finales | 9, 10 y 12 | 1 006 416 | 173 912 | 0 |
| finales | 11 | 197 760 | 40 648 | 144 |
| con una letra genérica | 10 | 5376 | 288 | 0 |
| con una letra genérica | 11 | 846 720 | 132 336 | 80 |
| con dos letras genéricas | 11 | 193 536 | 2880 | 0 |
| con una letra genérica | 12 | 17 798 400 | 2 528 640 | 5448 |

- Con $c=11$ son $144+80=224$ fallas. Una ventana de $c=11$ con una pareja tiene a lo sumo dos letras genéricas. Coincide con el dato del [relevo](CONTINUAR_22.md): 224 fallas con una pareja.
- Las ventanas de $c=12$ con dos o tres letras genéricas no están recorridas.

**Dos parejas y letras genéricas.** La Parte 4 recorre ventanas con dos parejas y con una o dos letras genéricas. Evalúa las disposiciones con las condiciones necesarias del Teorema L2.

| $c$ | letras genéricas | evaluadas | cerradas | con continuación |
|---|---|---|---|---|
| 12 | 1 | 537 600 | 25 088 | 0 |
| 13 | 1 | 17 487 360 | 587 328 | 0 |
| 13 | 2 | 26 611 200 | 705 056 | 0 |

Ninguna cerrada tiene continuación.

**Alcance con $c\le 13$ (asistido por cómputo).** Sea una ventana de tipo L con (K1) y (K2), con $c\le 13$. Ninguna falla de dos pasos tiene dos parejas o más en $W_{c-2}$.

*Prueba.* Sea $C$ una falla con dos parejas o más. Por el Teorema L3 tiene exactamente dos. Por el Teorema L2, las dos tienen los pesos de (a), no separan y tienen lados opuestos. Las letras no genéricas son nueve o más: siete especiales, $b_1$ y $b_2$. $W_{c-2}$ tiene $c-2$ letras. Entonces $c\ge 11$, y hay a lo sumo $c-11$ letras genéricas: ninguna con $c=11$, a lo sumo una con $c=12$ y a lo sumo dos con $c=13$. La Parte 2 recorre los casos sin letras genéricas. La tabla de arriba recorre los demás. Ninguna cerrada evaluada tiene continuación. $\square$

- Lo aportó el revisor. Sus cuentas coinciden con estas, por dos caminos.
- En el cuadro de la Consecuencia 22, entonces, $c\ge 14$.
- Con $c\ge 14$ no hay prueba: las ventanas con más letras genéricas no están recorridas. El revisor recorrió $c=14$ con una letra genérica: 4 914 304 cerradas, ninguna con continuación. Ver su [informe](REVISION_PAREJAS_TIPO_L.md), §4.

**Tres pasos.** Sea una ventana de tipo L con (K1) y (K2), con dos parejas en $W_{c-2}$. Sea $W_{c-3}$ cualquier palabra abstracta. Sea $D$ una disposición de $W_{c-3}$ con $D\to C$ y $C$ cerrada.

- *Dato.* Con $c=11$, $D$ tiene otra continuación $C'$ que no es cerrada. Entonces $D\to C'\to B\to E$: $D$ llega a $W_c$ en tres pasos.
- *Cuentas.* El [programa](control_tres_pasos_l.cpp) recorre las 80 ventanas con dos parejas de los pesos de (a). En 48 hay cerradas: 576 en total. Recorre toda palabra $W_{c-3}$ y toda $D$ con $D\to C$: 118 284 264 pares $(C,D)$. Ninguna excepción.
- *Muestra con $c=12$.* 4 ventanas de 1250: las de número 7 módulo 400, en el orden del programa. Es la orden `./control_tres_pasos_l 12 m 400 7`. Son 272 cerradas y 413 111 268 pares. Ninguna excepción. El recorrido entero pide horas con este programa. No se hizo. El revisor corrió otra muestra con un programa propio: 10 ventanas, 488 cerradas y 815 925 960 pares, sin excepciones.
- *Para qué sirve.* En el cuadro, la pila termina en $D$, $C$, $B$. Si $D$ tiene siempre otra salida, la pila sigue hasta $W_c$. El cuadro caería. Falta una prueba para todo $c$.

## 6. Lo que no anduvo

- *Bajar la continuación por una pareja.* Enunciado: «si $C$ tiene una pareja $Q$ y una partida de $Q$ tiene continuación, $C$ tiene cadena». Es falso. Ejemplo con $c=11$: $W_{11}$ tiene $\{1,2\},\{3,4\}$, $W_{10}$ tiene $\{1,5\},\{6,7\}$ y $W_9$ tiene $\{0,8\}$. $C=1\;3\;6\;7\;4\;5\;2\;[0\,8]$ es una falla de dos pasos. Sus dos partidas también lo son: tienen continuación.
- *Unir letras vecinas.* Enunciado: «unir dos letras vecinas de una falla da una disposición con cadena». Es falso: el mismo ejemplo, leído al revés.
- *Salir del régimen en un paso.* Enunciado de un paso, sin la cima: «sean $p<h<r<r'$ letras del destino; si $D$ tiene continuación, tiene una con $r$ o $r'$ fuera del tramo entre $p$ y $h$». Es falso. Ejemplo: $D=0\;2\;3\;4\;1$, destino con las parejas $\{2,3\}$ y $\{4,5\}$, $(p,h,r,r')=(0,1,2,4)$. La única continuación es $0\;[2\,3]\;[4\,5]\;1$. El ejemplo no viene de una ventana con (K2): ahí $h>y\ge 3$. No contradice el dato de tres pasos del §5.
- *Una restricción para las letras genéricas.* En una cerrada con dos parejas, una letra genérica aparece en casi cualquier lugar y con casi cualquier peso. No hay una forma simple.
- *Una obstrucción local.* Dato del revisor, con $c=11$, 12 y 13: en una cerrada final con dos parejas, alguna $B$ sirve todos los prefijos de $C$ menos uno. Con $c=11$ alcanza quitar cualquier prefijo. Con $c=12$ y 13 no siempre alcanza quitar el último: no alcanza en 768 y en 10 368 cerradas. Ejemplo con $c=12$: $W_{12}$ tiene $\{0,1\},\{2,3\}$, $W_{11}$ tiene $\{1,4\},\{5,6\}$, $W_{10}$ tiene $\{1,7\},\{8,9\}$ y $C=[1\,7]\;5\;6\;2\;3\;4\;[8\,9]\;0$. Ninguna $B$ sirve todos los prefijos salvo el de 9 letras. Para cada tamaño de 2 a 7 hay una $B$ que falla solo ahí. La falta de continuación no se ve en un prefijo fijo.

## 7. Lo que queda

- **Pregunta W en el tipo L.** Queda en esto: ¿una $C$ de tipo L, cerrada y con dos parejas, tiene continuación? Los casos finales dicen que no, hasta $c=14$. Con $c\le 13$ la respuesta es no en toda ventana: ver el §5. Con $c\ge 14$ y letras genéricas no hay prueba.
- **Lema de tres pasos.** Probar el dato del §5 para todo $c$. Alcanza un enunciado de un solo paso: si $D\to C$ y $C$ tiene la forma del §3, hay $C'$ con $D\to C'$ fuera de esa forma. Una $C'$ fuera de la forma tiene cadena, por el Teorema del esqueleto, el Teorema L2 y el Complemento (c). *Agregado el 22 de diciembre de 2026, después de la revisión:* el enunciado de un paso es falso con $c=14$. Vale si las parejas de $W_{c-2}$ no están separadas, o si $D$ está fuera de la excepción. Ver [Tres pasos en el tipo L](TRES_PASOS_TIPO_L.md), §4 y §5.
- **Hipótesis U.** Sigue sin prueba. Ver el [relevo](CONTINUAR_22.md).
- No hay prueba general. Esta nota no trata la cima llena, M0 ni T3-D.

## 8. Controles

- [control_tipo_l.cpp](control_tipo_l.cpp): `c++ -O2 -std=c++17 -o control_tipo_l control_tipo_l.cpp`. Uso: `./control_tipo_l c parejas [t] [d] [x k] [s]`. Usa la definición literal de servir y la búsqueda de [control_tipo_t.cpp](control_tipo_t.cpp).
  - *Con una pareja.* Evalúa toda disposición del régimen de cada caso final. Pide (a) o (b) en toda cerrada.
  - *Con dos parejas o más.* Evalúa las disposiciones que pasan el filtro. Pide en toda cerrada: forma (a), lados opuestos y (c).
  - *La letra `t`.* Quita el filtro: evalúa toda disposición del régimen. Pide además que toda cerrada pase el filtro.
  - *La letra `d`.* Recorre los dos lados del régimen. Sin ella recorre el lado con $p$ anterior a $h$.
  - *`x k`.* Recorre las ventanas con exactamente $k$ letras genéricas. Evalúa solo las disposiciones con las condiciones necesarias de los Teoremas L1 y L2. Cuenta cerradas y fallas. Es un dato.
  - *La letra `s`.* Apaga la memoria de ramas muertas de la búsqueda.
- [control_tipo_l.py](control_tipo_l.py): `python3 -B control_tipo_l.py c parejas [t]`. Cruce en Python, con la búsqueda de [control_dos_parejas_medio.py](control_dos_parejas_medio.py). Construye cada reducción de verdad.
- [control_tres_pasos_l.cpp](control_tres_pasos_l.cpp): `./control_tres_pasos_l c [m mod res] [p]`. Es el dato de tres pasos del §5. La letra `p` cuenta solo las ventanas con las parejas de $W_{c-2}$ separadas por peso. El registro no la usa.
- [control_tipo_l.log](control_tipo_l.log): el registro. Junta 37 corridas. Cada una termina con `TODO BIEN` o con `SIN EXCEPCIONES`. Corre en unos 20 minutos, en un procesador.

| Parte | Qué recorre | Resultado |
|---|---|---|
| 1 | Casos finales con una pareja, $c=9$ a 12, todo el régimen, dos lados | Toda cerrada cumple (a) o (b) |
| 2 | Casos finales con dos parejas, $c=9$ a 14, con filtro, dos lados | Toda cerrada: (a), lados opuestos y (c) |
| 2 bis | Lo mismo sin filtro, $c=9$ a 12 | Las mismas cerradas |
| 3 | Casos finales con tres parejas: con filtro, $c=11$ a 13; sin filtro y un lado, $c=11$ y 12 | Ninguna cerrada |
| 4 | Ventanas con una o dos letras genéricas | Las cuentas del §5 |
| 5 | Cruce en Python: una pareja con $c=9$ y 10; dos con $c=9$, 10 y 11 | Las mismas cifras |
| 6 | Tres pasos: $c=11$ entero y una muestra de $c=12$ | Ninguna excepción |
| 7 | Cuatro corridas de las Partes 1 y 2, sin la memoria de la búsqueda | Las mismas cifras |

*Qué no cubre el control.* La Parte 1 no evalúa disposiciones fuera del régimen: usa el Teorema del esqueleto. La Parte 2 sin filtro llega a $c=12$. Con $c=13$ y 14 el control evalúa solo las disposiciones que pasan el filtro: ahí la prueba usa el Teorema L1.

## 9. Revisión

Revisó otra instancia de IA, Claude Fable 5.2 (Anthropic), en una sesión separada. Ningún humano revisó la nota ni la revisión. El informe es [REVISION_PAREJAS_TIPO_L.md](REVISION_PAREJAS_TIPO_L.md). Sus programas y registros están en [revision_parejas_tipo_l](revision_parejas_tipo_l/).

**Independencia.** El revisor no leyó los controles ni su registro. Escribió sus programas desde el texto de las notas. No leyó ni usó ningún programa publicado, ni los núcleos de los revisores anteriores. Un límite: el autor y el revisor son instancias del mismo modelo. Sus errores pueden coincidir.

**Veredicto.** No halló errores de matemática en los enunciados probados. Dio por probados nueve enunciados: el Lema de lectura, los Teoremas L1, L2 y L3, las lecturas del Teorema L1, el Complemento (c), la forma del §3 y las Consecuencias 21 y 22. L1, L2, (c) y la Consecuencia 22 dependen de citas que no volvió a probar. Halló una frase falsa en el §6, de gravedad media, y siete detalles menores.

**Qué revisó a mano.** Las definiciones del §1 y la cota de $c$. El Lema de lectura, con cuatro bordes. La cadena de cada prueba. La negación de los pesos en las lecturas. Las citas, una por una. Seis cuentas de ventanas.

**Qué corrió.** Usó unos 58 minutos de procesador.

- Repitió las Partes 1, 2 y 2 bis. Las cifras coinciden.
- Evaluó los casos finales con tres parejas: todo el régimen con $c=9$ a 12, y con filtro con $c=13$. Ninguna cerrada.
- Repitió las dos tablas del §5. La de dos parejas, por dos caminos.
- Contó las 224 fallas de $c=11$ sin la reducción: 6804 ventanas y 40 642 560 disposiciones.
- Repitió el dato de tres pasos con $c=11$: 118 284 264 pares, ninguna excepción. Con $c=12$ corrió otra muestra.
- Recorrió sin la reducción toda disposición con $c=9$ y 10, y todo el régimen con $c=11$. Ninguna violación de L1, L2, L3 ni (c).
- Buscó cerradas fuera del régimen. No halló ninguna.
- Cruzó su núcleo con una fuerza bruta literal en 248 903 pruebas, con $c=4$ a 10.

**Qué intentó romper.**

- *(a3) sin la excepción.* Es falsa: hay cerradas con una letra especial afuera.
- *Versiones más fuertes de (c).* Probó cuatro. Todas son falsas. El informe da los ejemplos.
- *El enunciado de un solo paso del §7.* Vale con $c=11$ entero: 368 482 824 pares. Vale en una muestra de $c=12$.
- *Dos parejas y letras genéricas con $c=14$.* Con una letra genérica el recorrido es entero: 4 914 304 cerradas, ninguna con continuación. Con dos y con tres letras genéricas corrió partes: ninguna con continuación.
- *Casos de borde.* $p$ o $h$ dentro de la pareja. Parejas con dos letras especiales. Parejas iguales a una de $W_c$ o de $W_{c-1}$.

**Hallazgos y correcciones.**

1. *Media.* El §6 decía: «la mejor $B$ sirve todos los prefijos menos el último». Es falso con $c=12$ y 13. Ahora dice «menos uno» y da el ejemplo del revisor. El autor repitió el ejemplo con una fuerza bruta propia.
2. *Menor.* La nota decía menos de lo que sus datos muestran. El §5 tiene ahora el enunciado «Alcance con $c\le 13$». Lo aportó el revisor.
3. *Menor.* El §5 no decía qué ventanas forman la muestra de $c=12$. Ahora lo dice.
4. *Menor.* El §4 decía «toda disposición del régimen» y el §8 decía «un lado». El §4 ahora dice «de un lado».
5. *Menor.* La condición (c) suponía un orden entre las letras especiales, y $r$ y $r'$ en bloques distintos. El §1 ahora lo dice.
6. *Menor.* El §7 citaba los Teoremas L1 y L2. Ahora cita el Teorema del esqueleto, el Teorema L2 y el Complemento (c).
7. *Menor.* La prueba de la Consecuencia 22 no decía que un sistema de ternas cumple (H). Ahora lo dice, antes de usar (K1) y (K2).
8. *Menor.* La lista ordenada del §3 omitía la letra especial de afuera. Ahora la nombra.

**Qué no revisó.** Los controles del autor y su registro: las 37 corridas, la Parte 5 y la Parte 7. Las pruebas de los resultados citados. La Parte 2 sin filtro con $c=13$ y 14, salvo dos muestras. Las ventanas con una pareja y dos o tres letras genéricas, con $c=12$.

**Después de la revisión.** El autor agregó la letra `p` a [control_tres_pasos_l.cpp](control_tres_pasos_l.cpp). Sin esa letra el programa da las mismas salidas: el autor repitió las dos corridas del registro.
