# Once puntos por capas: la Conjetura M es falsa

*20 de diciembre de 2026. Claude (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.*

Esta nota sigue a [Dominancia de un lado](DOMINANCIA_DE_UN_LADO.md) y a [Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md). Usa su modelo: sistemas de ternas rotulados por rango de peso, orden por peso puro y pila de un lado. No trata pesos generales ni rectas largas.

## Resumen

- **Contraejemplo (§2; comprobado con tres programas).** La Conjetura M del puente es falsa con 11 puntos. El sistema $S_1$ del §2 es malo mínimo. La conjetura predice pila con todo último punto $f<10$. El orden con último punto 9 no admite pila de un lado.
- **Clasificación de 11 puntos (§3; asistida por cómputo, un solo programa).** Hay 2 100 400 533 176 sistemas de ternas rotulados de 11 puntos. En 30 375 915 el orden puro no admite pila de un lado. De ellos, 21 687 827 son malos mínimos.
- **Qué sigue en pie, según esa lista (§5).** T3-D, en la forma de un lado, vale hasta 11 puntos. La regla de dos candidatos (M0) también. Todo sistema malo mínimo de 11 puntos tiene la cima llena y grado mínimo 2 o más. La Pregunta G1 tiene respuesta afirmativa hasta 11 puntos.
- **Dónde falla M (§5).** Falla en 59 762 de 288 902 222 casos. En todos, el sistema con $f$ subido es otra vez malo mínimo. Según la lista, el punto $f$ está entonces en una terna con cada otro punto.
- **Criticidad (§5; dato).** Quitar un punto del primer prefijo malo deja siempre un sistema bueno. Vale hasta 11 puntos. Según las listas, vale con 12 puntos en todo sistema malo que no sea malo mínimo (Lema R a mano, más búsquedas en las listas).
- **Doce puntos (§5; reducción).** Si no hay sistemas malos mínimos de 12 puntos, la Conjetura M original y T3-D de un lado valen con 12 puntos. No se sabe si los hay.
- **Cimas malas (§5; dato).** Dos sistemas malos mínimos de 11 puntos con el mismo prefijo de 10 puntos comparten siempre una terna por la cima.
- **Ventanas (§6; lema a mano, datos asistidos por cómputo).** Ningún sistema de 12 puntos con todas sus ternas por los tres puntos más pesados es malo. Son 51 821 429 420 sistemas. Esa cuenta sale de un solo programa y nadie la repitió. Con 11 puntos, las tres palabras de arriba no deciden si un sistema es malo.
- **Revisión (§10).** Otra instancia de IA comprobó el contraejemplo con una búsqueda directa propia. Comparó la lista con esa búsqueda en 47 608 sistemas elegidos para romperla y en 197 589 con la cima llena al azar. No halló discrepancias. Revisó a mano el Lema V y el Lema R. Repitió con un programa propio las cuentas de los puntos 9, 10 y 11 del §5. No recontó la lista completa.

**Alcance.** El contraejemplo no depende de la lista. Las demás afirmaciones de 11 puntos dependen de un solo programa de clasificación, con las validaciones del §4. No hay prueba de T3-D, de M0 ni de la cima llena.

## 1. Marco

Las definiciones son las de [Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md), §1: sistema, orden puro, palabra $W_c$, parejas $\mu_c$, bloques, disposición, prefijos, orden de Gale, transición de un lado, pila de un lado, sistema bueno y malo, primer prefijo malo, sistema malo mínimo. Agregamos cuatro, del puente.

- *Orden con último punto $f$.* Los demás puntos entran en orden creciente de rótulo y $f$ entra al final.
- *$S^{f\uparrow}$.* Es el sistema $S$ con el punto $f$ rotulado como el más pesado. Los demás puntos conservan su orden. El orden con último punto $f$ admite pila de un lado en $S$ si y solo si $S^{f\uparrow}$ es bueno (puente, §8, observación sobre el rango del último punto).
- *Punto lleno.* Un punto es lleno si está en una terna con cada uno de los demás puntos. La *cima* es el punto más pesado. *Cima llena*: la cima es un punto lleno.
- *Conjetura M (puente, §8).* Sea $S$ malo, de $n$ puntos, con primer prefijo malo de $k$ puntos. El orden con último punto $f$ admite pila de un lado si y solo si $f<\min(k,n-1)$. La mitad «solo si» está probada. *M0* es el caso $f=0$ de la otra mitad.

Las ternas se escriben con dígitos hexadecimales: `05a` es $\{0,5,10\}$.

## 2. El contraejemplo

Sea $S_1$ el sistema de 11 puntos con estas 11 ternas:

`018 348 129 369 479 589 09a 13a 28a 45a 67a`

**Hecho 1 (comprobado por cómputo en un caso).**

1. $S_1$ es malo: su orden puro no admite pila de un lado.
2. $S_1$ sin el punto 10 es bueno. Entonces $S_1$ es malo mínimo: $k=n=11$.
3. El orden con último punto $f$ admite pila de un lado para $f=0,\dots,8$.
4. El orden con último punto 9 no admite pila de un lado.

La Conjetura M predice pila para todo $f<10$. El punto 4 la contradice.

*Por qué falla.* El orden con último punto 9 es el orden puro de $S_1^{9\uparrow}$. Ese sistema sale de $S_1$ al cambiar los rótulos 9 y 10. También es malo mínimo. Los puntos 9 y 10 de $S_1$ son llenos: cada uno está en cinco ternas.

*Un segundo ejemplo.* Sea $S_2$ = `367 457 068 178 248 358 019 279 469 07a 16a 25a 34a 89a`. Es malo mínimo. El único último punto $f<10$ sin pila es $f=7$. El punto 7 es lleno, y $S_2^{7\uparrow}$ es malo mínimo.

*Comprobación.* Tres programas dan lo mismo para $S_1$.

- El [control de ejemplos](control_once_ejemplos.py) usa la búsqueda de pilas del control del puente. No usa el método de capas ni sus listas. Comprueba también $S_2$. Su [registro](control_once_ejemplos.log) lo muestra.
- La búsqueda directa del revisor (§10). No usa $S^{f\uparrow}$: pone el punto $f$ al final sin cambiar rótulos.
- Las listas del §3.

*Antecedente.* La Conjetura M tenía datos completos hasta 10 puntos y dos muestras de 10 a 12 puntos (puente, §8). Las muestras tuvieron 2 y 9 sistemas con primer prefijo malo de 11 puntos. Las fallas son 59 762 de 21 687 827: una cada 363. La muestra era chica para verlas.

## 3. La clasificación de 11 puntos

**Método.** Es el método de capas de [Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md), §2, con una capa más. Un sistema de $N$ puntos se separa en una base $T$ de $N-4$ puntos y los emparejamientos $\mu_0,\mu_1,\mu_2,\mu_3$ de sus cuatro palabras de arriba.

- El Lema de capas vale igual. La compatibilidad se comprueba de a dos partes. Que una disposición de la palabra de $\mu_1$ sea alcanzable depende de $(T,\mu_0,\mu_1)$. Se calcula en dos pasos: primero las disposiciones alcanzables de la palabra de $\mu_0$ en cada base, después una unión sobre las transiciones.
- Para cada par $(\mu_1,\mu_2)$ compatible hay una tabla de bits. Sus filas son los pares $(T,\mu_0)$ compatibles: cada fila es un sistema de $N-1$ puntos. Sus celdas son los $\mu_3$ compatibles: cada celda es un sistema de $N$ puntos.
- El programa tacha rectángulos como antes. Usa primero hasta 32 disposiciones de la palabra de $\mu_2$ para todas las filas a la vez. Después termina cada fila viva por separado, con todas las disposiciones.
- Una fila sin ninguna disposición alcanzable es un sistema malo de $N-1$ puntos. Una celda sin tachar en otra fila es un sistema malo mínimo de $N$ puntos.

Con tres emparejamientos, 11 puntos piden unos 11 GB. Con cuatro piden 3,5 GB. La corrida tarda de 33 a 36 minutos con 6 hilos.

**Resultado (asistido por cómputo).** Con el orden puro y la pila de un lado:

| puntos | sistemas | malos | con prefijo malo menor | malos mínimos |
|---|---|---|---|---|
| 7 | 5596 | 6 | 0 | 6 |
| 8 | 231 577 | 15 | 15 | 0 |
| 9 | 21 286 940 | 1920 | 246 | 1674 |
| 10 | 4 392 750 641 | 64 678 | 64 678 | 0 |
| 11 | 2 100 400 533 176 | 30 375 915 | 8 688 088 | 21 687 827 |

Las cuatro primeras filas son de [Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md). La quinta es nueva.

Primer prefijo malo de los 30 375 915 sistemas malos de 11 puntos:

| puntos del primer prefijo malo | 7 | 9 | 11 |
|---|---|---|---|
| sistemas | 3 084 420 | 5 603 668 | 21 687 827 |

Los 21 687 827 sistemas malos mínimos de 11 puntos:

- Todos tienen la cima llena: cinco ternas por el punto 10.
- Ninguno tiene un punto en menos de dos ternas. El grado mínimo es 2 en 9 292 189, 3 en 11 997 168 y 4 en 398 470.
- Tienen de 10 a 17 ternas. La cuenta por cantidad de ternas es del revisor: 12 921, 289 798, 2 130 156, 6 385 143, 8 059 906, 4 029 120, 721 099 y 59 684.

**Las listas.** El [control de listas](control_listas_once.cpp) arma la lista completa de sistemas malos de 7 a 11 puntos. Usa el Lema 2 de [B₃ con 10 puntos](B3_DIEZ_PUNTOS.md), §2, que vale igual con la pila de un lado: un sistema malo es malo mínimo, o es un sistema malo con un punto menos más ternas por el punto nuevo. Después decide cada pregunta por búsqueda en la lista. Un sistema de hasta 11 puntos es bueno si y solo si no está en ella.

## 4. Validación

Lo que respalda la fila de 11 puntos, de más fuerte a más débil.

1. **La cuenta 8 688 088 y su desglose.** El revisor las repitió con un programa propio. Parte de las listas de 7 y de 9 puntos y extiende. No depende del método de capas con 11 puntos. Supone que no hay sistemas malos mínimos de 8 ni de 10 puntos: es la Proposición C10, con su revisión.
2. **La misma corrida repite los 10 puntos.** El programa de cuatro emparejamientos, con $N=11$, cuenta 4 392 750 641 filas, 64 678 filas malas y ninguna fila mala mínima. Son las cifras de la Proposición C10. Con $N=9$ y $N=10$ repite las filas de 9 y de 10 puntos de la tabla.
3. **Lista contra búsqueda directa, por muestra.** El revisor comparó la lista con su búsqueda directa en 47 608 sistemas de 11 puntos elegidos cerca de la frontera. Coinciden todos. Después la comparó en 197 589 sistemas con base al azar y cima llena. También coinciden. El §10 da el detalle.
4. **Lista contra el control del puente, por muestra.** El control de ejemplos toma 44 sistemas malos mínimos de la lista. Los 44 son malos, con prefijo de 10 puntos bueno, cima llena y grado mínimo 2 o más.
5. **Cruce con las ventanas (§6).** Los sistemas malos mínimos de la lista con todas sus ternas por los puntos 8, 9 y 10 son 33 802. Son los mismos 33 802 sistemas que da el control de ventanas, que es otro programa del autor.
6. **Recorrido de la lista.** El revisor leyó los 21 687 827 registros de la lista de malos mínimos. Son sistemas de ternas válidos y distintos, con la cima llena. Repitió la cuenta por grado mínimo. Eso valida las propiedades de la lista, no su completitud.
7. **Segunda corrida.** El autor repitió la corrida de 11 puntos con el programa publicado. Las cifras son las mismas. Los 21 687 827 registros, una vez ordenados, son los mismos: el [registro](control_capas_cuatro.log) da su huella. Esto descarta una falla de la máquina o de los hilos. No descarta un error del programa.

Lo que falta.

- Nadie recontó los 21 687 827 sistemas malos mínimos con otro programa. Un recuento con el método de bloques del revisor de [Diez puntos por capas](REVISION_DIEZ_PUNTOS_POR_CAPAS.md) pediría unas horas de seis núcleos. No se lanzó.
- Nadie recontó los 2 100 400 533 176 sistemas de 11 puntos.
- El cómputo con tres emparejamientos no entra en memoria con 11 puntos. La segunda descomposición de la nota de 10 puntos no se pudo repetir.

## 5. Consecuencias y datos

Todo este párrafo depende de la lista del §3, salvo el Hecho 1. Los datos salen del [registro](control_listas_once.log) del control de listas.

1. **T3-D de un lado hasta 11 puntos.** Todo sistema malo de 11 puntos tiene 7 últimos puntos buenos o más. Tienen 7, 9 y 10 últimos puntos buenos 3 084 420, 5 663 430 y 21 628 065 sistemas.
2. **M0 hasta 11 puntos.** El último punto 0 sirve en los 30 375 915 sistemas malos. La regla de dos candidatos del puente, §8, sigue en pie: el más pesado al final; si no hay pila, el más liviano al final.
3. **Fallas de M.** La conjetura tiene 288 902 222 casos con 11 puntos: los pares de un sistema malo y un punto $f<\min(k,10)$. Falla en 59 762. Todos tienen $k=11$. En 59 756 falla $f=9$. En 6 falla $f=7$. Ningún sistema tiene dos fallas. Con $k=7$ y $k=9$ no hay fallas.
4. **Las fallas son sistemas malos mínimos repetidos.** En las 59 762 fallas, $S^{f\uparrow}$ es malo mínimo. Las 59 756 con $f=9$ forman 29 878 pares de sistemas: cada uno es el otro con los rótulos 9 y 10 cambiados.
5. **Puntos llenos.** En las 59 762 fallas el punto $f$ es lleno. Los sistemas malos mínimos de 11 puntos tienen 29 841 305 pares de sistema y punto lleno distinto de la cima. El orden con ese último punto falla solo en los 59 762. Con 9 puntos hay 3078 pares así y ninguna falla.
6. **Criticidad.** Sea $S$ malo, de 8 a 11 puntos, y sea $z$ un punto de su primer prefijo malo, distinto del más pesado de $S$. Entonces $S$ sin $z$ es bueno. Son 216 878 270 pares con $S$ malo mínimo de 11 puntos y 72 023 952 pares con los demás sistemas malos de 11 puntos. Con 8, 9 y 10 puntos son 105, 15 114 y 551 316 pares. No hay excepciones.
7. **Cima llena y paridad.** Todo primer prefijo malo de hasta 11 puntos tiene 7, 9 u 11 puntos y la cima llena.
8. **D2 y G1.** Ningún sistema malo mínimo de hasta 11 puntos tiene un punto en menos de dos ternas (Pregunta D2 del puente). La forma pura de la Pregunta G1 (puente, §6) dice: quitar un punto de grado 1, distinto del más pesado, no arregla un sistema malo. El control la cuenta directo en los 30 375 915 sistemas malos de 11 puntos. Son 1 323 960 pares de sistema y punto, sin excepción. La cuenta no usa la reducción del puente. Eso responde la Pregunta G1 con 11 puntos, según la lista. Con grado 0 son 95 464 pares, sin excepción. Con grado 2 quitar el punto arregla en 16 311 050 de 21 584 518 pares.
9. **Cimas malas de una misma fila.** Llamamos *fila* a un sistema de 10 puntos y *cima* al emparejamiento de la palabra de arriba. Una cima es *mala* sobre una fila si juntas forman un sistema malo mínimo de 11 puntos. Hay 8 812 009 filas con alguna cima mala. Una fila tiene hasta 50 cimas malas. Dos cimas malas de una misma fila comparten siempre una pareja: son 44 231 868 pares de cimas y ninguno es disjunto. Más aún, en cada fila hay una pareja común a todas sus cimas malas. Hay 4 596 824 filas con dos cimas malas o más. Tienen una, dos o tres parejas comunes 1 354 669, 1 594 691 y 1 647 464 filas. En 4 369 087 de ellas, una pareja común tiene la letra 9.
10. **Criticidad con 12 puntos.** Sea $S$ un sistema malo de 12 puntos que no es malo mínimo. Sea $z$ un punto de su primer prefijo malo $U$. Entonces $S$ sin $z$ es bueno, según las listas. Sale del Lema R, de más abajo, y de tres búsquedas del [control de filas](control_filas_once.cpp). Por el lema, $S$ sin $z$ solo puede ser malo si es un sistema malo mínimo $V$ de 11 puntos. Sea $k$ la cantidad de puntos de $U$. Los $k-1$ puntos más livianos de $V$ forman $U$ sin $z$. Las parejas de $z$ en $U$ no son pares de ninguna terna de $V$. El control busca las ternas $(V,U,z)$ así en las listas.
    - *$k=11$.* $V$ es la fila $U$ sin $z$ con una cima mala. El control recorre los 238 566 097 pares $(U,z)$ y cada cima mala sobre esa fila. La fila $U$ sin $z$ tiene alguna cima mala siempre con $z=10$, con $z=9$ en 4 309 176 sistemas, con $z=7$ en 6 y nunca con otro $z$. Ninguna de esas cimas es compatible con $U$: todas usan una pareja de $z$ en $U$. Con $z=10$ eso es el dato del punto 9.
    - *$k=9$.* Hay 32 787 sistemas $V$ cuyo prefijo de 8 puntos es algún $U$ sin $z$. Dan 104 618 ternas $(V,U,z)$. Ninguna es compatible.
    - *$k=7$.* Hay 34 279 sistemas $V$ cuyo prefijo de 6 puntos es algún $U$ sin $z$. Dan 40 923 ternas $(V,U,z)$. Ninguna es compatible.
11. **La terna de los dos puntos más pesados.** En un sistema malo mínimo de 11 puntos, los puntos 9 y 10 están en una terna, porque la cima es llena. Su tercer punto es liviano. Es 0, 1, 2, 3 o 4 en 11 507 272, 6 279 101, 2 720 044, 978 571 y 202 833 sistemas. Es 8 en 6 sistemas: los de la falla con $f=7$. Nunca es 5, 6 ni 7.

**Lema R (a mano).** Sea $n\ge 2$. Supongamos la criticidad para todo sistema malo de menos de $n$ puntos: quitar un punto del primer prefijo malo deja un sistema bueno. Sea $S$ un sistema malo de $n$ puntos, con primer prefijo malo $U$ de $k<n$ puntos. Sea $z$ un punto de $U$. Si $S$ sin $z$ es malo, entonces es malo mínimo.

*Prueba.* Quitar un punto pide rerrotular los puntos que quedan. El rerrotulado conserva el orden, y ser bueno o malo solo depende del orden. Lo omitimos. Sea $W$ el primer prefijo malo de $S$ sin $z$, con $k'$ puntos. Supongamos $k'<n-1$. $W$ tiene los $k'$ puntos más livianos de $S$ distintos de $z$. Hay tres casos.

- *$z$ no está entre los $k'+1$ puntos más livianos de $S$.* Entonces $W$ es el prefijo de $S$ con $k'$ puntos, y $z$ es el punto $k'+1$ o uno posterior. Como $z$ está en $U$, vale $k'<k$. Entonces $W$ es bueno.
- *$z$ está entre ellos y $k'+1\ge k$.* Sea $S''$ el prefijo de $S$ con $k'+1$ puntos. Tiene menos de $n$ puntos y contiene a $U$. Es malo, y su primer prefijo malo es $U$. Vale $W=S''\setminus z$. Por la criticidad de $S''$, $W$ es bueno.
- *$z$ está entre ellos y $k'+1<k$.* Entonces $W$ es un prefijo de $U\setminus z$. El sistema $U$ es malo, tiene menos de $n$ puntos y es su propio primer prefijo malo. Por la criticidad de $U$, $U\setminus z$ es bueno. Un prefijo de un sistema bueno es bueno.

En los tres casos $W$ es bueno. Es una contradicción. Entonces $k'=n-1$ y $S$ sin $z$ es malo mínimo. $\square$

*Uso.* Por el punto 6, la criticidad vale para todo sistema malo de hasta 11 puntos, según las listas. El punto 6 excluye el caso en que $z$ es el punto más pesado del sistema. Ese caso lo cubre la definición: el sistema es entonces su propio primer prefijo malo, y sin $z$ es bueno. Con 7 puntos la criticidad es inmediata: no hay sistemas malos de menos de 7 puntos. El lema se aplica entonces con $n=12$. Es el punto 10.

*Lectura.* El lema parte la criticidad en dos enunciados sobre sistemas malos mínimos. El primero: quitar un punto de un sistema malo mínimo deja un sistema bueno. El segundo: no hay dos sistemas malos mínimos $V$ y $U$, y un punto $z$ de $U$, con $U\setminus z$ igual a un prefijo de $V$ y las parejas de $z$ en $U$ libres en $V$. Si los dos valen para todos los tamaños, la criticidad vale siempre, por inducción. Vale también la vuelta. Sean $V$, $U$ y $z$ como en el segundo enunciado. Sea $S$ el sistema $V$ con el punto $z$ insertado y las ternas de $U$ por $z$. Entonces $S$ es malo, su primer prefijo malo es $U$ y $S$ sin $z$ es $V$, que es malo. Por eso las búsquedas del punto 10 deciden exactamente la criticidad de los sistemas no mínimos de 12 puntos.

**Doce puntos y la paridad.** Sea $S$ un sistema malo de 12 puntos, no mínimo, con primer prefijo malo de $k$ puntos. Sea $f<k$. El prefijo de 11 puntos de $S^{f\uparrow}$ es $S$ sin $f$. Es bueno por el punto 10. Entonces el orden con último punto $f$ falla solo si $S^{f\uparrow}$ es malo mínimo de 12 puntos. Si no hay sistemas malos mínimos de 12 puntos, valen con 12 puntos la Conjetura M original, M0 y T3-D de un lado. Todo esto depende de las listas. No se sabe si hay sistemas malos mínimos de 12 puntos. Un sistema de 12 puntos no puede tener la cima llena: la cima tendría que emparejar 11 puntos. Si la cima llena valiera con 12 puntos, no habría sistemas malos mínimos de 12 puntos. Pero la cima llena no está probada, ni medida con 12 puntos.

*Exploración sin control público.* Una búsqueda general del autor probó 14 407 sistemas malos de 12 puntos. Son sistemas malos de 11 puntos, con primer prefijo malo de 7, 9 u 11 puntos, más ternas al azar por el punto nuevo. En los 144 477 pares de sistema y punto $f<k$, el orden con último punto $f$ admite pila y quitar $f$ deja un sistema bueno. No apareció ningún sistema malo mínimo de 12 puntos. Es una muestra chica.

**Enunciados que reemplazan a M.** Son conjeturas con datos completos hasta 11 puntos, según la lista. No tienen prueba.

- *Criticidad.* Sea $S$ un sistema malo y $z$ un punto de su primer prefijo malo. Entonces $S$ sin $z$ es bueno.
- *M corregida.* Sea $S$ malo, con primer prefijo malo de $k$ puntos, y sea $f<\min(k,n-1)$. El orden con último punto $f$ no admite pila de un lado si y solo si $S^{f\uparrow}$ es malo mínimo.
- *M0.* Si el orden puro no admite pila de un lado, el orden con último punto 0 la admite.

La criticidad y la M corregida dicen lo mismo. Sea $f<\min(k,n-1)$. El prefijo de $n-1$ puntos de $S^{f\uparrow}$ es $S$ sin $f$. Entonces $S^{f\uparrow}$ es malo si y solo si $S$ sin $f$ es malo o $S^{f\uparrow}$ es malo mínimo, y las dos cosas se excluyen. Queda el caso en que $z$ es el punto más pesado de $S$: entonces $k=n$ y $S$ sin $z$ es bueno por definición. Los datos del punto 6 cubren entonces todos los casos de 8 a 11 puntos. Con 7 puntos la criticidad es inmediata: no hay sistemas malos de menos de 7 puntos.

Con la cima llena, la M corregida dice algo más: en toda falla, $f$ es un punto lleno.

## 6. Ventanas

Una *ventana* con cima $c$ es un sistema de $c+1$ puntos con todas sus ternas por alguno de sus tres puntos más pesados. Lo dan tres emparejamientos: los de sus tres palabras de arriba.

**Lema V (a mano).** Sea $S$ una ventana de $n\ge 5$ puntos.

1. Toda disposición $B$ de la palabra $W_{n-3}$ es alcanzable.
2. $S$ es bueno si y solo si hay disposiciones $B$, $M$ y $A$ de sus tres palabras de arriba con $B\to M\to A$.

*Prueba.* (1) Las palabras $W_c$ con $c\le n-4$ no tienen parejas: una pareja de $W_c$ es una terna con punto más pesado $c$. Como $n\ge 5$, vale $n-4\ge 1$ y la palabra $W_{n-4}$ existe.

*Paso 1: toda disposición de $W_c$ es alcanzable, si $c\le n-4$.* Por inducción en $c$. $W_1$ tiene una sola letra. Sea $c\ge 2$ y $E$ una disposición de $W_c$: un orden de las letras $0,\dots,c-1$. Sea $g=c-1$. Sea $D$ el orden $E$ sin la letra $g$. Es una disposición de $W_{c-1}$, alcanzable por inducción. Vale $D\to E$. Sea $P$ el prefijo de $D$ con $j$ letras. Si $g$ no está entre las primeras $j$ letras de $E$, $P$ es un prefijo de $E$: vale (i) con $V=P$. Si está, $P\cup\{g\}$ es el prefijo de $E$ con $j+1$ letras: vale (ii) con $V=P\cup\{g\}$.

*Paso 2: toda disposición $B$ de $W_{n-3}$ es alcanzable.* Sea $g=n-4$: es la letra más pesada de $W_{n-3}$. Sean $U_1\subset U_2\subset\dots$ los prefijos de $B$, y $U_0=\emptyset$. Escribimos las letras de $B$ en el orden de sus bloques, con las dos letras de cada pareja seguidas. Sea $D$ ese orden sin la letra $g$. Es una disposición de $W_{n-4}$, alcanzable por el paso 1. Vale $D\to B$. Sea $P$ un prefijo de $D$. Hay dos casos.

- $P=U_i\setminus\{g\}$ con $i\ge 1$. Si $g\notin U_i$, vale (i) con $V=U_i=P$. Si $g\in U_i$, vale (ii) con $V=U_i=P\cup\{g\}$.
- $P=(U_i\setminus\{g\})\cup\{x\}$, donde el bloque siguiente de $B$ es una pareja $\{x,y\}$ sin la letra $g$. Si $g\notin U_i$, sea $V=U_{i+1}=P\cup\{y\}$. Como $y\le g$, vale $V\preceq P\cup\{g\}$: es (ii). Si $g\in U_i$, sea $V=U_i$. Es $P$ con la letra $x$ cambiada por $g$. Como $x\le g$, vale $P\preceq V$ y $|V|=|P|$: es (i).

Una pareja $\{x,g\}$ de $B$ aporta a $D$ solo la letra $x$: sus prefijos caen en el primer caso. Un bloque suelto $\{g\}$ no aporta letras a $D$: ahí $U_i\setminus\{g\}=U_{i-1}\setminus\{g\}$, y también es el primer caso.

(2) Por el Lema de capas, $S$ es bueno si y solo si alguna disposición alcanzable $M$ de $W_{n-2}$ tiene continuación. $M$ es alcanzable si y solo si hay una $B$ alcanzable con $B\to M$. Por (1), toda $B$ es alcanzable. $\square$

**Datos (asistidos por cómputo).** El [control de ventanas](control_ventanas.cpp) recorre todas las ventanas con cima $c$ y decide el punto 2 del lema. Su [registro](control_ventanas.log) da:

| cima $c$ | puntos | ventanas | malas |
|---|---|---|---|
| 4 | 5 | 26 | 0 |
| 5 | 6 | 236 | 0 |
| 6 | 7 | 3140 | 3 |
| 7 | 8 | 55 982 | 0 |
| 8 | 9 | 1 303 460 | 182 |
| 9 | 10 | 37 331 576 | 0 |
| 10 | 11 | 1 286 088 536 | 33 802 |
| 11 | 12 | 51 821 429 420 | 0 |

- En toda ventana mala la palabra de arriba no tiene letras sueltas.
- La fila de 12 puntos es el primer dato completo de 12 puntos en este modelo, para una familia de sistemas. Es compatible con la paridad: ningún primer prefijo malo conocido tiene una cantidad par de puntos.
- El revisor repitió las filas de 5 a 9 puntos con un programa propio (§10). Las filas de 10, 11 y 12 puntos salen de un solo programa.
- La fila de 11 puntos coincide con la clasificación del §3 (§4, punto 5). Las de 7 y de 9 puntos también. Las 3 y las 182 ventanas malas son las ventanas de arriba de los 6 y de los 1674 sistemas malos mínimos. Lo comprobó el revisor.

**Las tres palabras de arriba no deciden.** Sea $S_3$ = `017 678 129 379 469 589 09a 18a 27a 36a 45a`. Es malo mínimo. Sin la terna `017` queda una ventana, y es buena. El control de ejemplos lo comprueba. Hay 45 048 sistemas malos mínimos de 11 puntos así, entre 21 687 827: la ventana formada por sus ternas de arriba es buena. Con 7 y con 9 puntos no hay ninguno: los 6 y los 1674 sistemas malos mínimos tienen mala la ventana de arriba. El relevo del 20 citaba ese dato como idea de prueba. Con 11 puntos es falso.

## 7. Un intento fallido

*Enunciado intentado.* «Si la palabra $W_c$ tiene una letra suelta, toda disposición de $W_{c-1}$ tiene continuación.» Daría la cima llena así. Sea $S$ un sistema con el prefijo de $n-1$ puntos bueno y una letra suelta en la palabra de arriba. Ese prefijo tiene una pila. La última disposición de esa pila tendría continuación. Entonces $S$ sería bueno.

*Obstrucción.* Es falso desde $c=5$. La palabra $W_4$ sin parejas, con la disposición $0,1,3,2$, no tiene continuación en la palabra $W_5$ de parejas $\{1,2\}$ y $\{3,4\}$ y letra suelta $0$. El prefijo $\{0\}$ pide el bloque $0$ primero. El prefijo $\{0,1\}$ pide después la pareja $\{1,2\}$. El prefijo $\{0,1,3\}$ no tiene entonces prefijo nuevo: $\{0,1,2\}$ no lo domina y no hay prefijo de cuatro letras. 

*Recorrido.* El [control](control_sucesor_suelta.cpp) recorre todos los casos hasta $c=7$. Un caso es una terna: un emparejamiento de la palabra vieja $W_{c-1}$, un emparejamiento compatible de la palabra nueva $W_c$ y una disposición cualquiera de la vieja, alcanzable o no. *Compatible* es la condición del Lema de capas: una pareja nueva no es una pareja vieja, ni es $\{x,c-1\}$ con $x$ en una pareja vieja. Su [registro](control_sucesor_suelta.log) da los casos sin continuación:

| $c$ | letras sueltas de $W_c$ | casos | sin continuación |
|---|---|---|---|
| 5 | 1 | 588 | 32 |
| 6 | 2 | 13 140 | 420 |
| 7 | 1 | 216 720 | 54 024 |
| 7 | 3 | 267 300 | 5244 |

Con $c=3$ y $c=4$ no hay casos sin continuación con letras sueltas. Con cuatro letras sueltas o más no hay ninguno hasta $c=7$. Hay casos sin continuación con cada letra suelta, también con la más pesada.

*Lectura.* La cima llena no sale de un argumento de un paso. La disposición $0,1,3,2$ del ejemplo es alcanzable cuando las palabras $W_1,\dots,W_4$ no tienen parejas (Lema V, paso 1). La cima llena debe usar que, entre las disposiciones alcanzables, alguna sirve.

## 8. Qué no dice

- No prueba T3-D, M0, la criticidad ni la cima llena.
- No dice nada de la dominancia de dos lados con 11 puntos. La Pregunta B₃ con 11 puntos sigue sin decidir.
- No clasifica los sistemas de 12 puntos. Solo las ventanas. No dice si hay sistemas malos mínimos de 12 puntos.
- No trata pesos generales. Con pesos generales el patrón de M ya se rompía con 14 puntos. Ahí ningún último punto sirve (puente, Proposición 0 y §8; el ejemplo es el de DOS_NUCLEOS, §4).

## 9. Control

- [control_capas_cuatro.cpp](control_capas_cuatro.cpp): `./control_capas_cuatro N hilos [ventanas] [salida]`, con $N$ de 8 a 11. [Registro](control_capas_cuatro.log). Con $N=11$ escribe la lista de sistemas malos mínimos en un archivo binario de 434 MB. No se guarda en el repositorio. El registro tiene su huella.
- [control_listas_once.cpp](control_listas_once.cpp): `./control_listas_once 11 min7 - min9 - salida`. Lee las listas de malos mínimos de 7 y de 9 puntos y el archivo binario. [Registro](control_listas_once.log). Tarda 5 minutos y usa 2,3 GB.
- [control_filas_once.cpp](control_filas_once.cpp): `./control_filas_once salida min7 min9`. Lee el archivo binario y las listas de 7 y de 9 puntos. Da los puntos 9, 10 y 11 del §5. [Registro](control_filas_once.log). Tarda 2 minutos.
- [control_ventanas.cpp](control_ventanas.cpp): `./control_ventanas c parte partes`. [Registro](control_ventanas.log).
- [control_sucesor_suelta.cpp](control_sucesor_suelta.cpp): `./control_sucesor_suelta c hilos`. Es el recorrido del §7. [Registro](control_sucesor_suelta.log). Tarda segundos.
- [control_once_ejemplos.py](control_once_ejemplos.py): `python3 -B control_once_ejemplos.py 3 once_muestra_minimos.txt`. Importa el control del puente. [Registro](control_once_ejemplos.log). Tarda 5 minutos con 3 procesos.
- [once_muestra_minimos.txt](once_muestra_minimos.txt): 44 sistemas malos mínimos de 11 puntos, uno de cada 500 000 de la lista.

## 10. Revisión

El registro está en [REVISION_ONCE_PUNTOS_POR_CAPAS.md](REVISION_ONCE_PUNTOS_POR_CAPAS.md). El revisor es otra instancia de IA. No leyó los programas del autor. Hubo dos rondas.

- *Primera ronda, el cómputo.* Confirmó el contraejemplo $S_1$ y el sistema $S_3$ con una búsqueda directa propia. Repitió la cuenta 8 688 088 y su desglose. Recorrió la lista de malos mínimos. Comparó la lista con su búsqueda en 47 608 sistemas. No halló discrepancias.
- *Segunda ronda, el texto.* Revisó a mano el Lema V y la equivalencia del §5. Repitió las ventanas de 5 a 9 puntos. Comparó la lista con su búsqueda en 197 589 sistemas más, con la cima llena al azar. Probó la criticidad en 4698 pares. No halló discrepancias. Hizo 6 objeciones medias y 10 menores al texto, ninguna grave. Están corregidas.
- *Tercera ronda, lo agregado después.* Revisó a mano el Lema R, su lectura y el párrafo de 12 puntos. No halló errores. Repitió con un programa propio, sobre la lista, todas las cifras de los puntos 9, 10 y 11 del §5. Coinciden. Repitió las filas $c=5$ y $c=6$ del §7. Probó la criticidad con 12 puntos en 2200 pares con su búsqueda directa. Hizo 3 objeciones medias y 6 menores, ninguna grave. Están corregidas.
- *Sin recuento.* La completitud de la lista y la cantidad de sistemas de 11 puntos tienen un solo programa. Las ventanas de 10, 11 y 12 puntos también.
