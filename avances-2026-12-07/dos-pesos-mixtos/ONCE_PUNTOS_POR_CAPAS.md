# Once puntos por capas: la Conjetura M es falsa

*20 de diciembre de 2026. Claude (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.*

Esta nota sigue a [Dominancia de un lado](DOMINANCIA_DE_UN_LADO.md) y a [Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md). Usa su modelo: sistemas de ternas rotulados por rango de peso, orden por peso puro y pila de un lado. No trata pesos generales ni rectas largas.

## Resumen

- **Contraejemplo (§2; comprobado con tres programas).** La Conjetura M del puente es falsa con 11 puntos. El sistema $S_1$ del §2 es malo mínimo. La conjetura predice pila con todo último punto $f<10$. El orden con último punto 9 no admite pila de un lado.
- **Clasificación de 11 puntos (§3; asistida por cómputo, un solo programa).** Hay 2 100 400 533 176 sistemas de ternas rotulados de 11 puntos. En 30 375 915 el orden puro no admite pila de un lado. De ellos, 21 687 827 son malos mínimos.
- **Qué sigue en pie, según esa lista (§5).** T3-D, en la forma de un lado, vale hasta 11 puntos. La regla de dos candidatos (M0) también. Todo sistema malo mínimo de 11 puntos tiene la cima llena y grado mínimo 2 o más. La Pregunta G1 tiene respuesta afirmativa hasta 11 puntos.
- **Dónde falla M (§5).** Falla en 59 762 de 288 902 222 casos. En todos, el sistema con $f$ subido es otra vez malo mínimo. Según la lista, el punto $f$ está entonces en una terna con cada otro punto.
- **Criticidad (§5; dato).** Quitar un punto del primer prefijo malo deja siempre un sistema bueno. Vale hasta 11 puntos. Según las listas, vale con 12 puntos en todo sistema malo que no sea malo mínimo (Lema R a mano, más búsquedas en las listas).
- **Doce puntos (§5; reducción).** Si no hay sistemas malos mínimos de 12 puntos, la Conjetura M original y T3-D de un lado valen con 12 puntos. No se sabe si los hay. Una muestra de 2303 filas buenas de 11 puntos, con todas sus cimas maximales, no dio ninguno. Las filas no son al azar: salen de perturbar sistemas malos mínimos conocidos.
- **Monotonía de la cima (§5; Lema C, a mano).** Quitar ternas por el punto más pesado de un sistema bueno deja un sistema bueno. Entonces las cimas malas de una fila forman una familia cerrada hacia arriba.
- **Cimas malas (§5; dato).** Dos sistemas malos mínimos de 11 puntos con el mismo prefijo de 10 puntos comparten siempre una terna por la cima.
- **Dos intentos fallidos (§7).** La cima llena no sale de un lema de un paso. Tampoco de un lema de dos pasos, ni siquiera con dos parejas en la palabra de arriba: falla desde 8 puntos. Con $c=7$, 8 y 9, las fallas de dos pasos con dos parejas son una familia exacta $F$. Con $c=10$ hay 144 fallas fuera de $F$. Entonces la conjetura «las fallas son $F$ para todo $c$», de la versión anterior de esta nota, es falsa. Un lema de tres pasos con dos parejas no tiene fallas hasta $c=10$. El revisor repitió $c=7$ y 8, y las dos ternas de palabras nuevas de $c=10$. Los recorridos completos de $c=9$ y $c=10$ son de programas del autor.
- **Dos parejas no separadas (§7; Lema P, a mano).** Si la palabra de arriba tiene exactamente dos parejas y no están separadas por peso, toda disposición anterior continúa. Entonces la cima de un primer prefijo malo está en tres ternas o más, o en dos ternas de parejas separadas.
- **Palabra del medio con a lo sumo una pareja (§7; Lemas S y S′, a mano).** Si la palabra de arriba tiene exactamente dos parejas y la anterior tiene a lo sumo una, toda disposición de dos palabras antes llega en dos pasos. Entonces, en un primer prefijo malo con la cima en exactamente dos ternas, el punto anterior a la cima cierra al menos dos ternas.
- **Listas universales (§7; Proposición U, a mano).** Si $W_{c-2}$ no tiene parejas, toda disposición de $W_{c-3}$ continúa en $c-2$ listas fijas. Entonces el lema de tres pasos pide solo una cadena desde alguna de esas listas. Hasta $c=10$ la hay en las 42 ternas de palabras con fallas de dos pasos.
- **Ventanas (§6; lema a mano, datos asistidos por cómputo).** Ningún sistema de 12 puntos con todas sus ternas por los tres puntos más pesados es malo. Son 51 821 429 420 sistemas. Esa cuenta sale de un solo programa y nadie la repitió. Con 11 puntos, las tres palabras de arriba no deciden si un sistema es malo.
- **Revisión (§10).** Otra instancia de IA comprobó el contraejemplo con una búsqueda directa propia. Comparó la lista con esa búsqueda en 47 608 sistemas elegidos para romperla y en 208 816 con la cima llena al azar. No halló discrepancias. Revisó a mano el Lema V, el Lema R y el Lema C. Repitió con programas propios las cuentas de los puntos 9, 10 y 11 del §5, la muestra de 12 puntos y la tabla de dos pasos hasta $c=8$. Revisó a mano el Lema P y lo comprobó con una búsqueda exhaustiva propia hasta $c=8$. Confirmó con un programa propio las fallas nuevas de $c=10$. Revisó a mano el Lema S y buscó su cadena con un programa propio hasta $c=8$. Revisó a mano el Lema S′ y programó su construcción desde el texto hasta $c=7$. Revisó la Proposición U y la comprobó hasta $c=9$. No recontó la lista completa.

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
3. **Lista contra búsqueda directa, por muestra.** El revisor comparó la lista con su búsqueda directa en 47 608 sistemas de 11 puntos elegidos cerca de la frontera. Coinciden todos. Después la comparó en 208 816 sistemas con base al azar y cima llena. También coinciden. El §10 da el detalle.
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

**Lema C (monotonía de la cima, a mano).** Sea $S$ un sistema de $n$ puntos. Sea $S'$ el sistema $S$ sin algunas de las ternas por su punto más pesado. Si $S$ es bueno, $S'$ es bueno.

*Prueba.* Las palabras $W_1,\dots,W_{n-2}$ son las mismas en $S$ y en $S'$: no dependen de las ternas por el punto $n-1$. Tomamos una pila de $S$ y su última disposición $E$. Cada terna quitada es una pareja de $E$. Sea $E'$ la disposición $E$ con cada una de esas parejas partida en dos bloques de una letra, seguidos, en cualquier orden. $E'$ es una disposición de la palabra de arriba de $S'$. Todo prefijo de $E$ es prefijo de $E'$. La transición hacia la última palabra pide, para cada prefijo viejo, algún prefijo nuevo que lo sirva. Solo pide que exista: tener más prefijos nuevos no rompe nada. El que servía en $E$ sigue en $E'$. No hay transición posterior. Entonces las disposiciones anteriores, con $E'$, forman una pila de $S'$. $\square$

*Consecuencias.* Usamos las palabras fila y cima del punto 9, con cualquier cantidad de puntos.

1. Las cimas malas de una fila forman una familia cerrada hacia arriba: si una cima es mala, toda cima que la contiene es mala.
2. Sea $R$ una fila buena. Hay una cima mala sobre $R$ si y solo si hay una cima mala *maximal* con dos parejas o más. Maximal quiere decir: ningún par libre de $R$ tiene sus dos letras sueltas en la cima. El «solo si» usa el punto 1 y el Hecho 8 del puente, consecuencia 1: sobre una fila buena, una cima de a lo sumo una pareja nunca es mala. La hipótesis de peso del Hecho 8 vale sola en el orden puro: el centro anterior es la letra más pesada.
3. El Lema C no da la cima llena. La cima llena dice otra cosa: una cima con una letra suelta nunca es mala.
4. El lema no vale para las ternas que no pasan por el punto más pesado. El sistema $S_4$ = `013 235 026 047 157 367 058 168 278 348` es malo mínimo, de 9 puntos. Con la terna `456` agregada es bueno. Entonces quitar la terna `456` de un sistema bueno da un sistema malo.

El [control del Lema C](control_lema_c.py) comprueba el ejemplo de la consecuencia 4. Comprueba además el enunciado del lema en 300 sistemas buenos al azar de 8 a 10 puntos: son 3388 sistemas menores, todos buenos. Su [registro](control_lema_c.log) no tiene fallas.

**Búsqueda de sistemas malos mínimos de 12 puntos (muestra, asistida por cómputo).** El [control de 12 puntos](control_doce_muestra.cpp) usa una búsqueda general de pilas. No usa el método de capas ni las listas. Tiene dos modos.

- *Modo D.* Lee [2400 filas](doce_filas_once.txt) de 11 puntos, cercanas a sistemas malos mínimos. Salen de dos muestras de la lista: sistemas de falla de M y otros sistemas malos mínimos de 11 puntos. A cada uno se le quita una terna por la cima, o una terna baja, o se le cambia una terna, o se le cambian dos rótulos. Son buenas 2303 filas. El control arma sus 129 868 cimas maximales de dos parejas o más: 708, 29 432, 85 995 y 13 733 con 2, 3, 4 y 5 parejas. Ninguna es mala. Por la consecuencia 2, ninguna de esas 2303 filas es el prefijo de un sistema malo mínimo de 12 puntos.
- *Modo A.* Lee [1799 sistemas malos](doce_malos_once.txt) de 11 puntos, tomados de las listas: 1199, 400 y 200 con primer prefijo malo de 11, 9 y 7 puntos. A cada uno le agrega el punto 11 con ternas al azar, de 2 a 5. Quedan 1799 sistemas malos de 12 puntos, no mínimos. Son 18 189 pares de sistema y punto $f<k$. En todos, el orden con último punto $f$ admite pila y quitar $f$ deja un sistema bueno. Es una comprobación directa, en una muestra, del punto 10 y de la reducción de arriba.

El [registro](control_doce_muestra.log) tiene las dos corridas. Es una muestra: no decide si hay sistemas malos mínimos de 12 puntos.

*Exploración sin control público.* El mismo modo D, sobre 245 265 filas armadas igual, dio 235 067 filas buenas y 13 071 596 cimas maximales. Ninguna es mala. El mismo modo A, sobre 14 407 sistemas malos de 12 puntos, dio 144 477 pares sin fallas. Esas dos corridas no tienen registro público.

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

## 7. Dos intentos fallidos y el caso de dos parejas

*Enunciado intentado.* «Si la palabra $W_c$ tiene una letra suelta, toda disposición de $W_{c-1}$ tiene continuación.» Daría la cima llena así. Sea $S$ un sistema con el prefijo de $n-1$ puntos bueno y una letra suelta en la palabra de arriba. Ese prefijo tiene una pila. La última disposición de esa pila tendría continuación. Entonces $S$ sería bueno.

*Obstrucción.* Es falso desde $c=5$. La palabra $W_4$ sin parejas, con la disposición $0,1,3,2$, no tiene continuación en la palabra $W_5$ de parejas $\{1,2\}$ y $\{3,4\}$ y letra suelta $0$. El prefijo $\{0\}$ pide el bloque $0$ primero. El prefijo $\{0,1\}$ pide después la pareja $\{1,2\}$. El prefijo $\{0,1,3\}$ no tiene entonces prefijo nuevo: $\{0,1,2\}$ no lo domina y no hay prefijo de cuatro letras. 

*Recorrido.* El [control](control_sucesor_suelta.cpp) recorre todos los casos hasta $c=7$. Un caso es una terna: un emparejamiento de la palabra vieja $W_{c-1}$, un emparejamiento compatible de la palabra nueva $W_c$ y una disposición cualquiera de la vieja, alcanzable o no. *Compatible* es la condición del Lema de capas: una pareja nueva no es una pareja vieja, ni es $\{x,c-1\}$ con $x$ en una pareja vieja. Su [registro](control_sucesor_suelta.log) da los casos sin continuación:

| $c$ | letras sueltas de $W_c$ | casos | sin continuación |
|---|---|---|---|
| 5 | 1 | 588 | 32 |
| 6 | 2 | 13 140 | 420 |
| 7 | 1 | 216 720 | 54 024 |
| 7 | 3 | 267 300 | 5244 |

Con $c=3$ y $c=4$ no hay casos sin continuación con letras sueltas. Con cuatro letras sueltas o más no hay ninguno hasta $c=7$. Eso no es un dato nuevo: con $c\le 7$, cuatro letras sueltas o más dejan a lo sumo una pareja. Ese caso es el Hecho 8 del [puente](DOMINANCIA_DE_UN_LADO.md), §6, probado a mano para todo $c$. Hay casos sin continuación con cada letra suelta, también con la más pesada.

*Lectura.* La cima llena no sale de un argumento de un paso. La disposición $0,1,3,2$ del ejemplo es alcanzable cuando las palabras $W_1,\dots,W_4$ no tienen parejas (Lema V, paso 1). La cima llena debe usar que, entre las disposiciones alcanzables, alguna sirve.

*Segundo enunciado intentado (dos pasos).* «Sea $C$ una disposición de $W_{c-2}$ con alguna continuación en $W_{c-1}$. Si $W_c$ tiene dos parejas, hay disposiciones $B$ de $W_{c-1}$ y $E$ de $W_c$ con transiciones de $C$ a $B$ y de $B$ a $E$.» Es el primer caso abierto. Con a lo sumo una pareja alcanza un paso: es el Hecho 8 del puente. Con dos parejas un paso no alcanza siempre: es el ejemplo que sigue al Hecho 8. El Lema P de abajo dice cuándo alcanza. El enunciado daría: si la cima está en dos ternas y la fila es buena, el sistema es bueno.

*Antecedentes.* [Dos sueltas](DOS_SUELTAS.md), de Codex, 19 de diciembre, trata otros lemas de dos pasos. Con la palabra del medio sin parejas da un contraejemplo de 18 puntos, con ocho parejas arriba. Con dos palabras seguidas sin parejas prueba que toda disposición anterior llega a toda disposición posterior. El recorrido de acá es otro: fija dos parejas arriba, deja libres las otras dos palabras y es completo hasta $c=9$. Con dos parejas arriba es completo hasta $c=10$.

*Obstrucción.* Es falso desde $c=7$, o sea desde 8 puntos. El [control de dos pasos](control_dos_pasos.cpp) recorre todos los casos hasta $c=9$. Un caso es: tres emparejamientos compatibles de $W_{c-2}$, $W_{c-1}$ y $W_c$, y una disposición $C$ de $W_{c-2}$, alcanzable o no, con alguna continuación en $W_{c-1}$ con el emparejamiento del caso. *Compatibles*: las ternas de las tres palabras comparten de a dos a lo sumo un punto. Un caso *falla* si no hay ninguna cadena de $C$ a $B$ y de $B$ a $E$. Su [registro](control_dos_pasos.log) da:

| $c$ | parejas de $W_c$ | letras sueltas de $W_c$ | casos | fallas |
|---|---|---|---|---|
| 6 | 2 | 2 | 18 356 | 0 |
| 7 | 2 | 3 | 862 056 | 16 |
| 7 | 3 | 1 | 512 708 | 6604 |
| 8 | 2 | 4 | 44 368 670 | 144 |
| 8 | 3 | 2 | 55 183 730 | 110 104 |
| 9 | 2 | 5 | 2 509 694 024 | 1152 |
| 9 | 3 | 3 | 5 441 975 972 | 1 879 440 |
| 9 | 4 | 1 | 2 547 351 290 | 55 859 800 |

El enunciado habla de dos parejas: son las filas con dos parejas. Con dos parejas no hay fallas con $c=4$, 5 y 6. Con una pareja o ninguna no hay fallas, como dice el Hecho 8. Las filas con tres y cuatro parejas son un dato aparte: palabras $W_c$ con más parejas y alguna letra suelta. La tabla omite las palabras $W_c$ sin letras sueltas. Ahí hay fallas desde $c=6$: 270 de 3584 casos con $c=6$ y 620 706 de 8 161 932 con $c=8$. Tiene que haberlas, porque hay sistemas malos con la cima llena. Con $c=10$ y dos parejas hay 9744 fallas: es el recorrido del control fino, más abajo. Ese control mira solo las palabras de arriba con dos parejas separadas, y por eso cuenta menos casos.

*El ejemplo de $c=7$, a mano.* $W_5$ no tiene parejas. $W_6$ tiene las parejas $\{0,4\}$ y $\{1,5\}$. $W_7$ tiene las parejas $\{0,1\}$ y $\{2,3\}$. Son las ternas `046 156 017 237`. Sea $C=0,1,2,3,4$.

- *La disposición $B$ queda forzada.* El centro anterior es 5. El prefijo $\{0\}$ pide un primer bloque de una letra, o un prefijo de dos letras dominado por $\{0,5\}$: solo $\{0,4\}$. El prefijo $\{0,1\}$ pide un prefijo de dos letras: ninguno de tres letras está dominado por $\{0,1,5\}$. El prefijo $\{0,1,2\}$ pide un prefijo de tres letras: ninguno de cuatro está dominado por $\{0,1,2,5\}$. Entonces $B$ empieza con la pareja $\{0,4\}$ y sigue con 2 o con 3. El prefijo $\{0,1,2,3\}$ pide un prefijo de cuatro letras: el de cinco sería $\{0,1,4,5\}$ más una letra, y no está dominado por $\{0,1,2,3,5\}$. Queda $B=[0\,4],s,s',[1\,5]$, con $\{s,s'\}=\{2,3\}$.
- *Ninguna $E$ sirve.* El centro anterior es 6. Los prefijos de $B$ son $\{0,4\}$, $\{0,4,s\}$, $\{0,2,3,4\}$ y el total. Las letras sueltas de $W_7$ son 4, 5 y 6. El prefijo $\{0,4\}$ pide dos letras sueltas al principio, o que las tres primeras letras sean $\{0,1\}$ y una suelta. El prefijo $\{0,2,3,4\}$ pide que las cuatro primeras letras sean $\{2,3\}$ y dos sueltas, o que las cinco primeras sean $\{0,1,2,3\}$ y una suelta. Con dos sueltas al principio queda $E=x,y,[2\,3],\dots$ Ahí el prefijo $\{0,4,s\}$ no tiene servidor: no hay prefijo nuevo de tres letras, y $\{2,3,x,y\}$ no está dominado por $\{0,4,s,6\}$. Con $\{0,1\}$ y una suelta al principio, el bloque siguiente tiene que ser $\{2,3\}$. Ahí el prefijo $\{0,4,s\}$ pide un prefijo de tres letras que lo domine, y $\{0,1,x\}$ no lo domina; o uno de cuatro letras, y no hay.

Las 16 fallas de $c=7$ con dos parejas son de esa forma. $W_5$ no tiene parejas y $W_7$ tiene las parejas $\{0,1\}$ y $\{2,3\}$. $W_6$ tiene las parejas $\{0,4\},\{1,5\}$ o $\{0,5\},\{1,4\}$. $C$ pone primero las letras 0 y 1, después 2 y 3, después 4; o al revés: 4, después 2 y 3, después 0 y 1. Son 8 disposiciones por cada $W_6$.

*Lectura.* El sistema `046 156 017 237` es bueno. Su prefijo de 7 puntos tiene dos ternas, y no hay sistemas malos mínimos de 8 puntos. Su pila elige otra disposición de $W_5$, tres palabras antes del final. El [control del Lema C](control_lema_c.py), parte 3, lista sus pilas. Según su registro, aparecen 112 de las 120 disposiciones de $W_5$ y faltan justo las 8 del recorrido. El revisor confirmó que fallan esas 8; no repitió la cuenta de las 112. Entonces una prueba de la cima llena, aun con dos parejas, tiene que poder cambiar la disposición de $W_{c-2}$ o alguna anterior. No sabemos si alcanza con cambiar una cantidad fija de palabras.

**Lema P (dos parejas, un paso; a mano).** Vale en el orden puro, con la pila de un lado. Sea $g=c-1$ la letra más pesada de $W_c$. Supongamos que $W_c$ tiene exactamente dos parejas. Las llamamos *separadas* si las dos letras de una son más livianas que las dos letras de la otra. Sea $B$ una disposición de $W_{c-1}$.

1. Si las parejas no están separadas, $B$ tiene continuación en $W_c$.
2. Si están separadas, sean $\{u,v\}$ la liviana y $\{x,y\}$ la pesada, con $x<y$. $B$ tiene continuación, salvo quizás en un caso: toda letra $z$ de $B$ con $x\le z\le y$ tiene su bloque estrictamente entre el bloque de $u$ y el de $v$.

*Prueba.* *Partir* $B$ es escribir sus letras en una lista, bloque por bloque. El orden dentro de cada bloque es cualquiera. Todo prefijo de $B$ es el conjunto de las primeras $k$ letras de la lista, para algún $k$. Armamos $E$ desde la lista. Quitamos las letras de las dos parejas. Ponemos cada pareja, como bloque, en el lugar que dejó alguna de esas letras. La letra $g$ no está en la lista. Si $g$ es suelta, la ponemos en otro de esos lugares. Los lugares que sobran quedan vacíos. Las demás letras quedan en su lugar, como bloques de una letra. Sea $P$ el conjunto de las primeras $k$ letras de la lista. Sea $V$ el conjunto de las letras de $E$ puestas en los primeros $k$ lugares. $V$ es un prefijo de $E$. Hay que ver que $V$ sirve a $P$. Escribimos $P+z$ por $P\cup\{z\}$ y $P-s$ por $P\setminus\{s\}$. Si $V=P$, sirve por (i). Usamos además cinco reglas. Salen de la definición de $\preceq$: agregar las mismas letras a los dos lados no cambia la comparación.

- (R1) $V=P+z$. Sirve por (ii), porque $z\le g$.
- (R2) $V=P-s+z$ con $s<z$. Sirve por (i).
- (R3) $V=P-s+z+w$ con $\min(z,w)<s$. Sirve por (ii), porque $\{z,w\}\preceq\{s,g\}$.
- (R4) $V=P-s-t+z+g$ con $\min(s,t)<z$. Sirve por (i), porque $\{s,t\}\preceq\{z,g\}$.
- (R5) $V=P-s-t+z+w+g$ con $\{z,w\}\preceq\{s,t\}$. Sirve por (ii).

Nombramos las letras de las parejas por su orden en la lista. Los *tramos* son los cortes $k$ entre dos de esas letras seguidas, y los cortes posteriores a todas. Antes de la primera, $V=P$. Miramos todos los cortes de la lista, no solo los prefijos de $B$: es más de lo que hace falta.

*Caso G: una pareja es $\{x,g\}$.* Sea $\{u,v\}$ la otra, con $u$ antes que $v$.

| Caso | Orden y condición | Lugar de cada bloque | $V$ en cada tramo |
|---|---|---|---|
| G1 | $x,u,v$ | $[x\,g]$ en el de $x$; $[u\,v]$ en el de $v$ | $P+g$ (R1); $P-u+g$ (R2); $P+g$ (R1) |
| G2 | $u,v,x$ | $[u\,v]$ en el de $u$; $[x\,g]$ en el de $x$ | $P+v$ (R1); $P$; $P+g$ (R1) |
| G3 | $u,x,v$ con $x<v$ | $[u\,v]$ en el de $u$; $[x\,g]$ en el de $v$ | $P+v$ (R1); $P-x+v$ (R2); $P+g$ (R1) |
| G4 | $u,x,v$ con $x<u$ | $[x\,g]$ en el de $u$; $[u\,v]$ en el de $v$ | $P-u+x+g$ (R3); $P-u+g$ (R2); $P+g$ (R1) |

Queda el orden $u,x,v$ con $x$ más pesada que $u$ y que $v$. Ahí las parejas están separadas y $x$ está entre $u$ y $v$.

*Caso L: $g$ es suelta.* Sea $u$ la primera de las cuatro letras en la lista y $v$ su compañera. Sean $u'$ y $v'$ las letras de la otra pareja, con $u'$ antes que $v'$.

| Caso | Orden y condición | Lugar de cada bloque | $V$ en cada tramo |
|---|---|---|---|
| L1 | $u,v,u',v'$ | $[u\,v]$ en el de $u$; $[u'\,v']$ en el de $u'$; $g$ en el de $v'$ | $P+v$ (R1); $P$; $P+v'$ (R1); $P+g$ (R1) |
| L2 | $u,u',v,v'$ | $[u\,v]$ en el de $u$; $[u'\,v']$ en el de $v'$; $g$ en el de $v$ si $u'<v$, en el de $u'$ si $v<u'$ | $P+v$ (R1); $P-u'+v$ (R2) o $P-u'+v+g$ (R3); $P-u'+g$ (R2); $P+g$ (R1) |
| L3 | $u,u',v',v$ con $\min(u',v')<u$ | $[u'\,v']$ en el de $u$; $[u\,v]$ en el de $v$; $g$ en el de $v'$ si $u<v'$, en el de $u'$ si $v'<u$ | $P-u+u'+v'$ (R3); $P-u+v'$ (R2) o $P-u+v'+g$ (R3); $P-u+g$ (R2); $P+g$ (R1) |
| L4 | $u,u',v',v$ con $\min(u',v')<v$ | $[u\,v]$ en el de $u$; $[u'\,v']$ en el de $v$; $g$ en el de $v'$ si $u'<v$, en el de $u'$ si $v<u'$ | $P+v$ (R1); $P-u'+v$ (R2) o $P-u'+v+g$ (R3); $P-u'-v'+v+g$ (R4); $P+g$ (R1) |

En el segundo tramo de L2, L3 y L4 hay dos opciones: la primera es con $g$ puesta después y la segunda con $g$ puesta antes. Queda el orden $u,u',v',v$ con $u'$ y $v'$ más pesadas que $u$ y que $v$. Ahí las parejas están separadas, y la pesada está entre las dos letras de la liviana.

*Casos con una tercera letra.* Estamos en un caso que queda. Sean $\{u,v\}$ la pareja liviana, con $u$ antes que $v$, y $\{x,y\}$ la pesada, con $x<y$. Sea $z$ una letra de $B$ fuera de las parejas, con $x<z<y$. Supongamos que $z$ está después de $v$ en la lista. En el caso L, sean $h_1$ y $h_2$ las letras $x$ e $y$ en su orden de la lista.

| Caso | Orden | Lugar de cada bloque | $V$ en cada tramo |
|---|---|---|---|
| G5 | $u,x,v,z$ | $[u\,v]$ en el de $u$; $z$ en el de $x$; $[x\,g]$ en el de $z$ | $P+v$ (R1); $P-x+v+z$ (R3); $P-x+z$ (R2); $P+g$ (R1) |
| L5 | $u,h_1,h_2,v,z$ | $[u\,v]$ en el de $u$; $z$ en el de $h_1$; $g$ en el de $h_2$; $[x\,y]$ en el de $z$ | $P+v$ (R1); $P-h_1+v+z$ (R3); $P-x-y+v+z+g$ (R5); $P-x-y+z+g$ (R4); $P+g$ (R1) |

Las reglas se aplican porque $v<x<z<y$. Si $z$ está antes de $u$, invertimos $B$, armamos $E$ con la tabla y la invertimos. Invertir las dos disposiciones no cambia la condición de transición (puente, §3).

*Cierre.* Con parejas no separadas no queda ningún caso, con cualquier forma de partir $B$. Vale el punto 1. Con parejas separadas, supongamos que alguna letra $z$ de $B$ con $x\le z\le y$ no tiene su bloque estrictamente entre los de $u$ y $v$. Partimos $B$ con $z$ fuera del tramo entre $u$ y $v$. Si $z$ comparte bloque con una de ellas, elegimos el orden dentro de ese bloque. Si $z$ es $x$ o $y$, la lista no está en ningún caso que queda. Si $z$ es otra letra, la lista está en un caso de las primeras tablas, o en G5 o L5, o en su inversión. Vale el punto 2. $\square$

*Consecuencias.* Usamos el Hecho 8 del puente para las cimas de a lo sumo una pareja.

1. Sea un prefijo del orden puro con la cima en exactamente dos ternas, de parejas no separadas. Si el prefijo anterior admite pila, el prefijo admite pila. Las transiciones anteriores no cambian.
2. La cima de un primer prefijo malo está en tres ternas o más, o en exactamente dos ternas de parejas separadas. Antes se sabía «dos ternas o más».
3. En el segundo caso, sea $\{x,y\}$ la pareja pesada. Toda pila del prefijo anterior termina en una disposición así: toda letra $z$ con $x\le z\le y$, salvo $g$, tiene su bloque estrictamente entre los de la pareja liviana.
4. La prueba del lema usa solo que $g$ es la letra más pesada de la palabra. Eso vale también en el orden por peso con último punto $f$: ahí la palabra de $f$ tiene todas las demás letras y su centro anterior es la más pesada. Entonces: si $f$ está en exactamente dos ternas, de parejas no separadas, el orden con último punto $f$ admite pila si y solo si el orden puro de los demás puntos la admite. Es la consecuencia 4 del Hecho 8, con dos ternas.

El ejemplo de dos parejas del puente cumple el punto 2: las ternas `014` y `234` dan las parejas separadas $\{0,1\}$ y $\{2,3\}$, y en $B=0\;2\;1$ la letra 2 está entre 0 y 1. La familia $F$ de abajo también: sus parejas son $\{0,1\}$ y una pareja del medio, y todas las letras del medio quedan entre 0 y 1.

El [control del Lema P](control_dos_parejas.py) arma la $E$ de la prueba y comprueba la transición con las funciones del control del puente. Recorre toda disposición $B$ con todo emparejamiento de abajo, toda forma de partirla y todo par de parejas compatible, hasta $c=8$. Con parejas no separadas son 3 570 000 casos con $c=8$. Ninguna construcción falla. Con parejas separadas y $c=8$ son 1 785 000 casos: la prueba construye en 1 542 816. Los otros 242 184 son la excepción del punto 2. Ahí una búsqueda exhaustiva halla continuación en 176 510 y ninguna en 65 674. Entonces la excepción no es exacta. Con $B$ sin parejas es casi exacta: es exacta hasta $c=6$; con $c=7$ tiene 4920 casos y 28 con continuación; con $c=8$ tiene 61 296 y 1108. La última parte del control comprueba la consecuencia 4 en todos los sistemas de 5 a 7 puntos y en una muestra de 8 y 9 puntos. El [registro](control_dos_parejas.log) tiene la corrida.

*Forma de las fallas (dato, asistido por cómputo).* Con dos parejas en $W_c$ y $c=7$, 8 y 9, las fallas de dos pasos son exactamente la familia $F$:

- $W_{c-2}$ no tiene parejas;
- $W_{c-1}$ tiene las parejas $\{0,c-3\},\{1,c-2\}$ o las parejas $\{0,c-2\},\{1,c-3\}$, y ninguna más;
- $W_c$ tiene la pareja $\{0,1\}$ y otra pareja de letras entre 2 y $c-4$;
- $C$ pone primero las letras 0 y 1, después las letras $2,\dots,c-4$ en cualquier orden y después $c-3$; o esos tres tramos al revés.

Son $8\binom{c-5}{2}(c-5)!$ casos: 16, 144 y 1152. El archivo [dos_pasos_fallas.txt](dos_pasos_fallas.txt) tiene las 1312 fallas, como las escribe el control de dos pasos.

*Con $c=10$ la familia $F$ no alcanza (dato, asistido por cómputo).* Por el Lema P, una falla de dos pasos con dos parejas tiene las parejas separadas. El [control fino](control_dos_pasos_fino.cpp) recorre solo esas palabras de arriba. No guarda las continuaciones. Usa el punto 2 del Lema P como atajo: fuera de la excepción no busca. Con $c=7$, 8 y 9 da las mismas listas de fallas que el otro control, con el atajo y sin él. Con $c=10$ recorre 67 807 810 ternas de palabras y 53 906 072 090 casos. Halla 9744 fallas: las 9600 de la familia $F$ y otras 144. Las 144 están en dos ternas de palabras:

- $W_8$ no tiene parejas;
- $W_9$ tiene las parejas $\{1,4\},\{5,6\}$ (112 fallas) o $\{0,4\},\{5,6\}$ (32 fallas), y ninguna más;
- $W_{10}$ tiene las parejas $\{0,1\}$ y $\{2,3\}$, y ninguna más.

En las 144, la letra 7 está en una punta de $C$. Dos ejemplos: $C=1\;2\;5\;6\;3\;4\;0\;7$ con $\{1,4\},\{5,6\}$, y $C=0\;2\;5\;6\;3\;4\;1\;7$ con $\{0,4\},\{5,6\}$. Con una letra menos en cada palabra, las mismas parejas no dan fallas: está en el recorrido de $c=9$. El archivo [dos_pasos_fallas_c10.txt](dos_pasos_fallas_c10.txt) tiene las 9744 fallas. El [registro](control_dos_pasos_fino.log) tiene las corridas. La de $c=10$ usa el atajo y tardó 17 minutos con 6 hilos.

Las 144 fallas nuevas tienen tres comprobaciones. El control fino las halla. El control de tres pasos, parte 3, comprueba cada una con las funciones del control del puente: $C$ es viva y ninguna continuación $B$ de $C$ tiene continuación. Son 1304 continuaciones $B$ en total. El revisor las contó con un programa propio: 112 y 32, entre 35 160 y 34 704 disposiciones vivas. Las 9600 fallas de $F$ con $c=10$ y la ausencia de otras salen solo del control fino.

Entonces la conjetura de la versión anterior de esta nota es falsa. Decía: para todo $c\ge 7$, las fallas de dos pasos con dos parejas son la familia $F$. Vale con $c=7$, 8 y 9. Falla con $c=10$.

*Tres pasos (dato, asistido por cómputo).* Sea $C_0$ una disposición de $W_{c-3}$. Llamamos *viva* a una disposición de $W_{c-2}$ con alguna continuación en $W_{c-1}$. $C_0$ *falla en tres pasos* si tiene continuaciones vivas y todas son fallas de dos pasos. Solo puede pasar en las ternas de palabras con fallas de dos pasos. El [control de tres pasos](control_tres_pasos.py) recorre ahí todo emparejamiento compatible de $W_{c-3}$ y toda disposición $C_0$ con alguna continuación viva. Son 72, 1512 y 25 056 casos con $c=7$, 8 y 9. Ninguno falla. Un [segundo control](control_tres_pasos_fino.cpp), en C++, repite esas cifras. Con $c=10$ hay 22 ternas de palabras con fallas de dos pasos. El segundo control las recorre todas: 455 904 casos, y ninguno falla. Antes recalcula sus fallas de dos pasos: coinciden con el archivo, terna por terna. En las dos ternas de palabras nuevas son 27 072 casos en cada una; el revisor lo repitió con un programa propio. También repitió dos de las otras 20: 480 fallas de dos pasos y 20 088 casos en cada una. En las otras 20, que son de la familia $F$, vale además la reducción de abajo, porque sus fallas de dos pasos son las de $F$. Entonces, hasta $c=10$ y con dos parejas en $W_c$: toda disposición de $W_{c-3}$ con una continuación viva llega en tres pasos a una disposición de $W_c$. Los registros de los [dos](control_tres_pasos.log) [controles](control_tres_pasos_fino.log) tienen las corridas.

*Reducción (a mano).* Sea $c\ge 7$. Miramos tres palabras $W_{c-2}$, $W_{c-1}$ y $W_c$ de la familia $F$. Supongamos que sus fallas de dos pasos son las de $F$. Entonces, con esas palabras, toda disposición $C_0$ de $W_{c-3}$ con una continuación viva tiene una cadena $C_0\to C\to B\to E$. En particular: si todas las fallas de dos pasos con dos parejas en $W_c$ son las de la familia $F$, vale el lema de tres pasos con dos parejas para ese $c$. Es el caso de $c=7$, 8 y 9.

*Prueba.* Con palabras sin fallas de dos pasos, sirve cualquier continuación viva de $C_0$. Eso da el «en particular». Con palabras de la familia $F$, $W_{c-2}$ no tiene parejas y $W_{c-1}$ tiene las parejas $\{e,c-3\}$ y $\{e',c-2\}$, con $\{e,e'\}=\{0,1\}$. Sea $C'$ la disposición $C_0$ partida, con la letra $c-3$ justo después de $e$. Si $e$ está en una pareja de $C_0$, la escribimos con $e$ al final. Vemos tres cosas.

- *$C_0\to C'$ es una transición.* Acá el centro anterior es $c-3$. Sea $P$ un prefijo de $C_0$. Si $P$ no contiene a $e$, $P$ es prefijo de $C'$ y sirve por (i). Si la contiene, $P+(c-3)$ es prefijo de $C'$ y sirve por (ii).
- *$C'$ es viva.* Sea $B'$ la disposición $C'$ con el bloque $[e\;c-3]$ en lugar de esas dos letras seguidas, y el bloque $[e'\;c-2]$ en el lugar de $e'$. Acá el centro anterior es $c-2$. Sea $P$ el conjunto de las primeras $k$ letras de $C'$, y $T$ el de las primeras $k-1$. Supongamos que el corte no cae entre $e$ y $c-3$. Sin $e'$ en $P$, sirve $P$. Con $e'$ en $P$, sirve $P+(c-2)$, por (ii). Supongamos que cae entre las dos: $e$ es la última letra de $P$. Sin $e'$ en $P$, sirve $P+(c-3)$ por (ii), porque $c-3<c-2$. Con $e'$ en $P$, sirve $T+(c-2)=P-e+(c-2)$ por (i), porque $e<c-2$. En los cuatro casos el conjunto es un prefijo de $B'$.
- *$C'$ no es de la familia $F$.* En $F$, la letra $c-3$ está en una punta y las letras 0 y 1 en la otra, con al menos dos letras entre ellas. En $C'$, la letra $c-3$ está junto a $e$.

Entonces $C'$ es una continuación viva de $C_0$ que no falla en dos pasos. $\square$

*Pregunta de los tres pasos (sin fallas hasta $c=10$, según programas del autor; sin prueba).* ¿Vale el lema de tres pasos con dos parejas para todo $c\ge 7$? Con $c\le 6$ no hay fallas de dos pasos con dos parejas: es la tabla. Con a lo sumo una pareja vale el Hecho 8. Una respuesta afirmativa daría: si el punto más pesado está en a lo sumo dos ternas y la fila es buena, el sistema es bueno. En efecto, tomamos una pila de la fila. Con $c\ge 7$, su disposición de $W_{c-3}$ tiene una continuación viva, y el lema de tres pasos da las tres últimas disposiciones. Con $c\le 6$, su disposición de $W_{c-2}$ es viva y no falla en dos pasos. Entonces la cima de un primer prefijo malo estaría en tres ternas o más. Por el Lema P, solo falta el caso de las parejas separadas. Hasta 11 puntos la lista dice más: la cima es llena.

*Lectura.* La versión anterior de esta nota proponía probar que las fallas de dos pasos son la familia $F$. Ese camino está cerrado: con $c=10$ aparece otra familia, y nada dice que sea la última. Las fallas nuevas no tienen la forma de $F$: sus letras más pesadas están sueltas. La letra 7 está suelta en $W_8$, $W_9$ y $W_{10}$, y la letra 8 en $W_9$ y $W_{10}$. Todas las fallas conocidas con dos parejas en $W_c$ comparten dos rasgos: $W_{c-2}$ no tiene parejas, y $W_c$ tiene la pareja $\{0,1\}$ y otra pareja más pesada. No sabemos si valen para todo $c$. Un tercer rasgo está probado: $W_{c-1}$ tiene al menos dos parejas. Son los Lemas S y S′ de abajo. Una prueba del lema de tres pasos pide un argumento que no clasifique las fallas.

**Lema S (dos parejas, palabra del medio sin parejas; a mano).** Vale en el orden puro, con la pila de un lado. Sea $c\ge4$. Supongamos que $W_{c-1}$ no tiene parejas y que $W_c$ tiene exactamente dos parejas. Entonces toda disposición $C$ de $W_{c-2}$ tiene una cadena $C\to B\to E$.

*Prueba.* Partimos $C$ en una lista de letras, como en el Lema P. La letra nueva de $W_{c-1}$ es $c-2$. Es el centro anterior de la transición de $C$ a $B$. $B$ no tiene parejas: es una lista de letras, y todo corte de la lista es un prefijo.

- *Sin mover.* Sea $B$ la lista de $C$ y después la letra $c-2$. Todo prefijo de $C$ es un prefijo de $B$: sirve por (i). Si las parejas de $W_c$ no están separadas, $B$ tiene continuación por el punto 1 del Lema P. Si están separadas, sean $\{u,v\}$ la liviana y $\{x,y\}$ la pesada, con $x<y$. Entonces $x\le c-2$, y $x$ es una letra de $B$. Las letras $u$ y $v$ son más livianas que $x$: están en la lista de $C$. Si $x=c-2$, $x$ queda después de $u$ y de $v$. Si $x$ está en la lista y no está entre $u$ y $v$, tampoco lo está en $B$. En los dos casos $B$ tiene continuación por el punto 2 del Lema P, con $z=x$.
- *Moviendo una letra.* Queda el caso con $x$ entre $u$ y $v$ en la lista. Sea $w$ la primera de $u$ y $v$ en la lista. Armamos $B$ así: $w$ sale de su lugar, la letra $c-2$ ocupa ese lugar y $w$ va justo después de $x$. Sea $P$ el conjunto de las primeras $k$ letras de la lista de $C$. Si $P$ no contiene a $w$, las primeras $k$ letras de $B$ son $P$. Si contiene a $w$ y no a $x$, son $P-w+(c-2)$: sirve por (i), porque $w<c-2$. Si contiene a $x$, contiene también a $w$, porque $w$ va antes de $x$. Entonces las primeras $k+1$ letras de $B$ son $P+(c-2)$: sirve por (ii). En $B$, la letra $x$ está antes de $u$ y de $v$. Entonces $B$ tiene continuación por el punto 2 del Lema P. $\square$

*Consecuencia 5.* Un punto *cierra* una terna si es su punto más pesado. Entonces $W_{c-1}$ no tiene parejas si y solo si el punto anterior a la cima no cierra ternas. Supongamos que la cima está en exactamente dos ternas, que el punto anterior a la cima no cierra ternas y que el prefijo sin esos dos puntos tiene una pila. Entonces el prefijo con la cima tiene una pila. En efecto, esa pila termina en una disposición $C$ de $W_{c-2}$, y el Lema S agrega $B$ y $E$. Entonces, en un primer prefijo malo con la cima en exactamente dos ternas, el punto anterior a la cima cierra alguna terna.

**Lema S′ (dos parejas, palabra del medio con una pareja; a mano).** Vale en el orden puro, con la pila de un lado. Supongamos que $W_{c-1}$ tiene exactamente una pareja y que $W_c$ tiene exactamente dos parejas. Entonces toda disposición $C$ de $W_{c-2}$ tiene una cadena $C\to B\to E$.

*Prueba.* Sea $\{a,b\}$ la pareja de $W_{c-1}$, con $a<b$. Sea $n=c-2$ la letra nueva de $W_{c-1}$. Es el centro anterior de la transición de $C$ a $B$. Partimos $C$ en una lista de letras $L$. Un *corte* $P$ es el conjunto de las primeras $k$ letras de $L$. Todo prefijo de $C$ es un corte. Mostramos que todo corte tiene un prefijo $V$ de $B$ que lo sirve. Usamos las reglas (R1) a (R4) del Lema P, con $n$ en el lugar de $g$.

Si las parejas de $W_c$ no están separadas, sirve cualquier $B$ con $C\to B$, por el punto 1 del Lema P. Abajo hay una: $B_0$ o $B_1$. Si están separadas, sean $\{u,v\}$ la liviana y $\{x,y\}$ la pesada, con $x<y$. Una letra $z$ de $B$ es *libre* si $x\le z\le y$ y su bloque no está estrictamente entre el bloque de $u$ y el de $v$. Por el punto 2 del Lema P, alcanza con una $B$ con una letra libre. La prueba no pide que $u$ y $v$ estén fuera de $\{a,b\}$: el bloque de $u$ o de $v$ puede ser el bloque de la pareja.

*Caso II: $b=n$.* Sea $B_0$ la lista $L$ con $a$ cambiada por el bloque $\{a,n\}$. Un corte sin $a$ tiene $V=P$. Un corte con $a$ tiene $V=P+n$ (R1). Si $B_0$ tiene una letra libre, listo. Si no, elegimos $z=x$ si $a\ne x$, y $z=y$ si $a=x$. Las ternas $\{a,n,c-1\}$ y $\{x,y,c\}$ comparten a lo sumo un punto. Entonces $x\ne n$: si no, sería $y=c-1$, y compartirían $n$ y $c-1$. Y si $a=x$, entonces $y\le c-3$. En los dos casos $z$ es una letra de $L$ distinta de $a$. Su bloque en $B_0$ está estrictamente entre el de $u$ y el de $v$. Sea $w_1$ la letra de $\{u,v\}$ con el bloque antes del de $z$, y $w_2$ la otra.

- *$z$ antes de $a$ en $L$.* Entonces $w_1$ es una letra suelta antes de $z$. Sacamos $z$ y la ponemos justo antes de $w_1$. Un corte con $w_1$ y sin $z$ no contiene a $a$: ahora tiene $V=P+z$ (R1). Los demás cortes quedan como en $B_0$.
- *$z$ después de $a$ en $L$.* Entonces $w_2$ es una letra suelta después de $z$. Sacamos $z$ y la ponemos justo después de $w_2$. Un corte con $z$ y sin $w_2$ contiene a $a$: ahora tiene $V=P-z+n$ (R2). Los demás cortes quedan como en $B_0$.

En los dos casos $z$ queda antes o después de los bloques de $u$ y $v$: es libre.

*Caso I: $b\ne n$.* Entonces $a$ y $b$ están en $L$. Sea $p$ la primera de las dos en $L$, y $q$ la otra. Usamos tres disposiciones.

- $B_1$: $q$ sale de su lugar y va al bloque de $p$; $n$ va al final. Un corte sin $p$ tiene $V=P$. Con $p$ y sin $q$, $V=P+q$ (R1). Con $q$, $V=P$.
- $B_1'$: igual, pero $n$ va al lugar viejo de $q$. Los cortes con $q$ tienen $V=P+n$ (R1).
- $B_2$: $p$ sale de su lugar y va al bloque de $q$; $n$ va al lugar viejo de $p$. Un corte sin $p$ tiene $V=P$. Con $p$ y sin $q$, $V=P-p+n$ (R2). Con $q$, $V=P+n$ (R1).

Si $B_1$ tiene una letra libre, listo. Eso pasa si $y\ge n$: entonces $x\le n\le y$, y $n$ está al final. Si no, $y\le c-3$, y $x$ e $y$ están en $L$. Elegimos $z=x$ si $x\notin\{a,b\}$, y $z=y$ si no. Entonces $z\notin\{a,b\}$, porque $\{a,b\}\ne\{x,y\}$: las ternas $\{a,b,c-1\}$ y $\{x,y,c\}$ comparten a lo sumo un punto. El bloque de $z$ en $B_1$ está estrictamente entre el de $u$ y el de $v$. Sea $w_1$ la letra de $\{u,v\}$ con el bloque antes del de $z$ en $B_1$, y $w_2$ la otra.

- *$z$ antes de $p$ en $L$.* Entonces $w_1$ es una letra suelta antes de $z$. En $B_1$ sacamos $z$ y la ponemos justo antes de $w_1$. Un corte con $w_1$ y sin $z$ no contiene a $p$: ahora tiene $V=P+z$ (R1). Los demás cortes quedan como en $B_1$.
- *$z$ después de $q$ en $L$.* Entonces $w_2$ es una letra suelta después de $z$. En $B_1'$ sacamos $z$ y la ponemos justo después de $w_2$. Un corte con $z$ y sin $w_2$ contiene a $q$: ahora tiene $V=P-z+n$ (R2). Los demás cortes quedan como en $B_1'$.
- *$z$ entre $p$ y $q$ en $L$.* En $B_1$ el bloque de $p$ y $q$ está antes de $z$. Entonces $w_2$ es una letra suelta después de $z$, distinta de $q$. Si $w_1$ es $p$ o $q$, sirve $B_2$: ahí el bloque de $p$ y $q$ está después de $z$, y $w_2$ también. Si no, $w_1$ es una letra suelta antes de $z$. En $B_2$ sacamos $z$ y la ponemos justo antes de $w_1$. Los cortes sin $w_1$ y los cortes con $z$ quedan como en $B_2$. Sea $P$ un corte con $w_1$ y sin $z$. No contiene a $q$. Si no contiene a $p$, $V=P+z$ (R1). Si contiene a $p$, el prefijo de $B$ con una letra más que $P$ es $V_1=P-p+z+n$. Si $z<p$, $V_1$ sirve por (R3). Si $p<z$, sirve el prefijo anterior a $V_1$. Si $P$ termina en $p$, ese prefijo es $P-p+z$ (R2). Si $P$ termina en otra letra $\ell$, es $P-p-\ell+z+n$ (R4, porque $\min(p,\ell)\le p<z$).

En los tres casos $z$ queda antes o después de los bloques de $u$ y $v$: es libre. $\square$

*Consecuencia 6.* Juntamos el Lema S y el Lema S′: si $W_c$ tiene exactamente dos parejas y $W_{c-1}$ tiene a lo sumo una, toda disposición de $W_{c-2}$ llega a $W_c$ en dos pasos. Entonces, en un primer prefijo malo con la cima en exactamente dos ternas, el punto anterior a la cima cierra al menos dos ternas. El argumento es el de la consecuencia 5: el prefijo sin sus dos últimos puntos tiene una pila, esa pila termina en una disposición $C$ de $W_{c-2}$, y los lemas agregan $B$ y $E$. Coincide con los datos: todas las fallas de dos pasos conocidas con dos parejas en $W_c$ tienen dos parejas en $W_{c-1}$. Con tres parejas en $W_c$ no es así: ver «El límite de la hipótesis», abajo.

El [control del Lema S′](control_lema_s_una_pareja.py) arma la $B$ de la prueba en todos los casos hasta $c=8$: 531 720 casos con $c=7$ y 17 238 960 con $c=8$. Comprueba la transición de $C$ a $B$, la letra libre y, con una búsqueda, que $B$ tiene continuación. Ninguno falla. El [registro](control_lema_s_una_pareja.log) tiene la corrida.

*Lugar entre los resultados previos.* [Dos sueltas](DOS_SUELTAS.md) muestra que una palabra sin parejas no alcanza en general: su ejemplo tiene 18 puntos y ocho parejas arriba. Con dos parejas arriba sí alcanza: es el Lema S. Con tres o cuatro parejas arriba el revisor no halló fallas hasta $c=8$, con una búsqueda propia. Es un dato sin control público y sin prueba. Con más parejas arriba no lo miramos. La consecuencia de esa nota dice: en todo primer prefijo malo con al menos cuatro puntos, al menos uno de los dos centros anteriores a la cima cierra alguna terna. Con la cima en exactamente dos ternas, la consecuencia 5 dice cuál.

*El límite de la hipótesis (datos, asistidos por cómputo).* Con dos parejas arriba, los Lemas S y S′ cubren $W_{c-1}$ con a lo sumo una pareja. Con dos parejas en $W_{c-1}$ hay fallas: son las de la tabla de arriba. Con tres parejas arriba, una pareja en $W_{c-1}$ ya rompe la cadena: hay 92 disposiciones sin cadena con $c=6$ y 1620 con $c=7$. Las contó el revisor, y el control del autor da las mismas cifras. Ejemplo con $c=6$: $W_4$ sin parejas, $W_5$ con $\{3,4\}$, $W_6$ con $\{0,3\},\{1,4\},\{2,5\}$ y $C=0\,1\,2\,3$.

El [control del Lema S](control_lema_s.py) arma la $B$ de la prueba para todo emparejamiento de $W_{c-2}$, toda disposición $C$, toda forma de partirla y todo par de parejas de $W_c$, hasta $c=8$. Comprueba la transición de $C$ a $B$, el lugar de $x$ y, con una búsqueda, que $B$ tiene continuación. Con $c=8$ son 1 350 000 casos, 132 000 con una letra movida. Ninguno falla. Su parte 2 busca la cadena de forma exhaustiva con una pareja en $W_{c-1}$, con $c=6$ y 7: no hay fallas con dos parejas arriba, y hay 92 y 1620 con tres. El [registro](control_lema_s.log) tiene la corrida.

**Proposición U (listas universales; a mano).** Vale en el orden puro, con la pila de un lado. Supongamos que $W_{c-2}$ no tiene parejas. Para $0\le j\le c-3$, sea $U_j$ la lista de las letras $0,\ldots,c-4$ en orden creciente, con la letra $c-3$ puesta en el lugar $j$. Entonces toda disposición $C_0$ de $W_{c-3}$ cumple $C_0\to U_j$, con cualquier emparejamiento de $W_{c-3}$.

*Prueba.* $U_j$ es una disposición de $W_{c-2}$, porque $W_{c-2}$ no tiene parejas. El centro anterior es $c-3$. Sea $P$ un prefijo de $C_0$ con $k$ letras. Sus letras están entre $0$ y $c-4$. Las ordenamos: $p_1<\cdots<p_k$. Entonces $p_i\ge i-1$. Sea $V$ el conjunto de las primeras $k+1$ letras de $U_j$. Es un prefijo de $U_j$, y es $\{0,\ldots,k\}$ o $\{0,\ldots,k-1\}\cup\{c-3\}$. En los dos casos la letra número $i$ de $V$ es $i-1\le p_i$, para $i\le k$, y la última es a lo sumo $c-3$. Entonces $V\preceq P+(c-3)$: $V$ sirve a $P$ por (ii). $\square$

*Consecuencia 7 (tres pasos).* Sea una terna de palabras $W_{c-2}$, $W_{c-1}$, $W_c$, con $W_{c-2}$ sin parejas. Si alguna lista $U_j$ tiene una cadena $U_j\to B\to E$, toda disposición de $W_{c-3}$ llega a una disposición de $W_c$ en tres pasos. La condición habla solo de $W_{c-1}$ y $W_c$, y de $c-2$ listas. No depende de $W_{c-3}$ ni de la disposición inicial.

*Datos (asistidos por cómputo).* Hasta $c=10$, toda falla de dos pasos con dos parejas arriba tiene $W_{c-2}$ sin parejas. Las fallas están en 42 ternas de palabras: 2, 6, 12 y 22 para $c=7$, 8, 9 y 10. En las 42, toda lista $U_j$ con $j<c-3$ tiene cadena. La lista creciente $U_{c-3}$ no la tiene en las 40 ternas de la familia $F$: es una de sus fallas. Sí la tiene en las dos ternas nuevas de $c=10$. El [control](control_listas_universales.py) busca las cadenas de forma exhaustiva, y comprueba la proposición por búsqueda hasta $c=8$. El [registro](control_listas_universales.log) tiene la corrida.

*Lectura.* Hasta $c=10$, el lema de tres pasos con dos parejas sale ahora de dos cosas: el recorrido completo de dos pasos, que da las 42 ternas de palabras, y 42 cadenas. En una terna de palabras sin fallas de dos pasos sirve cualquier continuación viva. En las 42 sirve una lista universal. Coincide con los dos controles de tres pasos, que recorren todos los casos. Las reducciones anteriores clasificaban las fallas; esta no.

*Pregunta U (sin prueba).* Sea una terna de palabras con $W_{c-2}$ sin parejas, exactamente dos parejas en $W_c$ y alguna falla de dos pasos. ¿Tiene cadena alguna lista universal? En las 42 ternas de palabras conocidas la tiene $U_0$: la letra $c-3$ y después las demás en orden creciente. Un sí daría el lema de tres pasos en esas ternas de palabras para todo $c$. Faltaría además probar que toda falla de dos pasos tiene $W_{c-2}$ sin parejas: hoy es solo un dato hasta $c=10$.

*La restricción hace falta (dato del revisor).* Sin pedir una falla de dos pasos la respuesta es no. Con $c=8$ hay 360 ternas de palabras donde ninguna lista universal tiene cadena. Ejemplo: $W_7$ con $\{0,3\},\{1,4\},\{2,5\}$ y $W_8$ con $\{4,5\},\{6,7\}$. Esas ternas no tienen fallas de dos pasos: ahí sirve cualquier continuación viva. Tampoco sirve siempre $U_0$ fuera de las 42: con $c=7$ hay 60 ternas de palabras sin cadena desde $U_0$. Las cuentas son de un programa propio del revisor; el autor comprobó el ejemplo.

## 8. Qué no dice

- No prueba T3-D, M0, la criticidad ni la cima llena. Tampoco el caso de dos ternas por la cima: falta el de las parejas separadas con dos parejas o más en la palabra anterior (§7).
- No dice nada de la dominancia de dos lados con 11 puntos. La Pregunta B₃ con 11 puntos sigue sin decidir.
- No clasifica los sistemas de 12 puntos. Solo las ventanas. No dice si hay sistemas malos mínimos de 12 puntos: la búsqueda del §5 es una muestra.
- No trata pesos generales. Con pesos generales el patrón de M ya se rompía con 14 puntos. Ahí ningún último punto sirve (puente, Proposición 0 y §8; el ejemplo es el de DOS_NUCLEOS, §4).

## 9. Control

- [control_capas_cuatro.cpp](control_capas_cuatro.cpp): `./control_capas_cuatro N hilos [ventanas] [salida]`, con $N$ de 8 a 11. [Registro](control_capas_cuatro.log). Con $N=11$ escribe la lista de sistemas malos mínimos en un archivo binario de 434 MB. No se guarda en el repositorio. El registro tiene su huella.
- [control_listas_once.cpp](control_listas_once.cpp): `./control_listas_once 11 min7 - min9 - salida`. Lee las listas de malos mínimos de 7 y de 9 puntos y el archivo binario. [Registro](control_listas_once.log). Tarda 5 minutos y usa 2,3 GB.
- [control_filas_once.cpp](control_filas_once.cpp): `./control_filas_once salida min7 min9`. Lee el archivo binario y las listas de 7 y de 9 puntos. Da los puntos 9, 10 y 11 del §5. [Registro](control_filas_once.log). Tarda 2 minutos.
- [control_ventanas.cpp](control_ventanas.cpp): `./control_ventanas c parte partes`. [Registro](control_ventanas.log).
- [control_sucesor_suelta.cpp](control_sucesor_suelta.cpp): `./control_sucesor_suelta c hilos`. Es el recorrido del §7. [Registro](control_sucesor_suelta.log). Tarda segundos.
- [control_doce_muestra.cpp](control_doce_muestra.cpp): `./control_doce_muestra A doce_malos_once.txt 1 1` y `./control_doce_muestra D doce_filas_once.txt`. Es la muestra de 12 puntos del §5. [Registro](control_doce_muestra.log). Tarda 2 minutos.
- [control_lema_c.py](control_lema_c.py): `python3 -B control_lema_c.py 300`. Importa el control del puente. [Registro](control_lema_c.log). Tarda medio minuto.
- [control_dos_parejas.py](control_dos_parejas.py): `python3 -B control_dos_parejas.py 7`. Arma las disposiciones de la prueba del Lema P del §7, busca de forma exhaustiva donde la prueba no construye y comprueba la consecuencia 4 en sistemas chicos. Importa el control del puente. [Registro](control_dos_parejas.log). Tarda 2 minutos.
- [control_lema_s.py](control_lema_s.py): `python3 -B control_lema_s.py 8`. Arma la disposición $B$ de la prueba del Lema S del §7 y busca su continuación. Importa el control del puente y el del Lema P. [Registro](control_lema_s.log). Tarda medio minuto. Con $c=9$ pide varios GB de memoria: no lo corras así.
- [control_lema_s_una_pareja.py](control_lema_s_una_pareja.py): `python3 -B control_lema_s_una_pareja.py 8`. Arma la disposición $B$ de la prueba del Lema S′ del §7 y busca su continuación. Importa el control del puente y el del Lema P. [Registro](control_lema_s_una_pareja.log). Tarda 5 segundos hasta $c=7$ y 4 minutos con $c=8$.
- [control_listas_universales.py](control_listas_universales.py): `python3 -B control_listas_universales.py dos_pasos_fallas.txt,dos_pasos_fallas_c10.txt 8`. Comprueba la Proposición U por búsqueda hasta $c=8$ y busca las listas universales con cadena en las 42 ternas de palabras con fallas. [Registro](control_listas_universales.log). Tarda 15 segundos.
- [control_tres_pasos.py](control_tres_pasos.py): `python3 -B control_tres_pasos.py dos_pasos_fallas.txt,dos_pasos_fallas_c10.txt 10 9 3`. Comprueba la familia $F$, las 144 fallas de fuera de $F$ con $c=10$ y el lema de tres pasos del §7 hasta $c=9$. Importa el control del puente. [Registro](control_tres_pasos.log). Tarda 3 minutos con 3 procesos. Con $c=10$ los tres pasos son lentos en Python: los hace el control siguiente.
- [control_tres_pasos_fino.cpp](control_tres_pasos_fino.cpp): `./control_tres_pasos_fino g hilos [archivo_de_fallas]`, con $g=c-1$. Recalcula las fallas de dos pasos y comprueba el lema de tres pasos. Con `9 3 dos_pasos_fallas_c10.txt` recorre las 22 ternas de palabras de $c=10$. [Registro](control_tres_pasos_fino.log). Tarda 9 segundos con $g=8$ y 8 minutos con $g=9$.
- [control_dos_pasos_fino.cpp](control_dos_pasos_fino.cpp): `./control_dos_pasos_fino g hilos [sin_atajo]`, con $g=c-1$. Recorre solo las palabras de arriba con dos parejas separadas. [Registro](control_dos_pasos_fino.log). Tarda 3 segundos con $g=8$ y 17 minutos con $g=9$ y 6 hilos.
- [control_dos_pasos.cpp](control_dos_pasos.cpp): `./control_dos_pasos g hilos`, con $g=c-1$. Con los argumentos `g hilos 1 0 2` recorre solo las palabras de arriba con dos parejas separadas. Es el segundo recorrido del §7. [Registro](control_dos_pasos.log). Tarda segundos hasta $g=7$ y 2 minutos con $g=8$ y 6 hilos.
- [control_once_ejemplos.py](control_once_ejemplos.py): `python3 -B control_once_ejemplos.py 3 once_muestra_minimos.txt`. Importa el control del puente. [Registro](control_once_ejemplos.log). Tarda 5 minutos con 3 procesos.
- [once_muestra_minimos.txt](once_muestra_minimos.txt): 44 sistemas malos mínimos de 11 puntos, uno de cada 500 000 de la lista.

## 10. Revisión

El registro está en [REVISION_ONCE_PUNTOS_POR_CAPAS.md](REVISION_ONCE_PUNTOS_POR_CAPAS.md). El revisor es otra instancia de IA. No leyó los programas del autor. Hubo ocho rondas y una consulta sobre $c=10$.

- *Primera ronda, el cómputo.* Confirmó el contraejemplo $S_1$ y el sistema $S_3$ con una búsqueda directa propia. Repitió la cuenta 8 688 088 y su desglose. Recorrió la lista de malos mínimos. Comparó la lista con su búsqueda en 47 608 sistemas. No halló discrepancias.
- *Segunda ronda, el texto.* Revisó a mano el Lema V y la equivalencia del §5. Repitió las ventanas de 5 a 9 puntos. Comparó la lista con su búsqueda en 208 816 sistemas más, con la cima llena al azar; la comparación terminó durante la cuarta ronda. Probó la criticidad en 4698 pares. No halló discrepancias. Hizo 6 objeciones medias y 10 menores al texto, ninguna grave. Están corregidas.
- *Tercera ronda, lo agregado después.* Revisó a mano el Lema R, su lectura y el párrafo de 12 puntos. No halló errores. Repitió con un programa propio, sobre la lista, todas las cifras de los puntos 9, 10 y 11 del §5. Coinciden. Repitió las filas $c=5$ y $c=6$ del §7. Probó la criticidad con 12 puntos en 2200 pares con su búsqueda directa. Hizo 3 objeciones medias y 6 menores, ninguna grave. Están corregidas.
- *Cuarta ronda, el Lema C, la muestra de 12 puntos y los dos pasos.* Revisó a mano el Lema C y sus consecuencias, y el ejemplo de $c=7$ del §7. No halló errores. Buscó contraejemplos del Lema C en 15 864 sistemas. Decidió con su búsqueda directa las 2400 filas y las 129 868 cimas maximales del modo D: coinciden todas las cifras y ninguna cima es mala. Probó el modo A en 3034 pares propios. Repitió con un programa propio la tabla de dos pasos con $c=6$, 7 y 8, y las 16 fallas de $c=7$. No repitió $c=9$. Hizo 2 objeciones medias y 6 menores, ninguna grave. Están corregidas.
- *Quinta ronda, el Lema P, la familia $F$ y la reducción.* Revisó a mano las cuatro reglas y las ocho filas del Lema P, tramo por tramo, el cierre y las consecuencias. No halló errores. Con una búsqueda exhaustiva propia, sin las construcciones, comprobó los puntos 1 y 2 hasta $c=8$: repitió las cifras 3 570 000, 1 785 000 y 65 674. Repitió la familia $F$ y los tres pasos con $c=7$ y 8. Revisó a mano la reducción. No programó las construcciones de las tablas. No repitió $c=9$. Hizo 1 objeción media y 5 menores, ninguna grave. Están corregidas. Después revisó a mano la consecuencia 4 y los casos G5 y L5, agregados tras su informe. Los comprobó con su búsqueda: 18 101 casos de la consecuencia 4, y todo caso sin continuación dentro de la excepción del punto 2, hasta $c=8$.
- *Consulta posterior, las fallas de $c=10$.* Con un programa propio confirmó los dos ejemplos del §7. Contó las fallas de las dos ternas de palabras nuevas: 112 y 32. Comprobó ahí el lema de tres pasos: 27 072 casos por terna, sin fallas. Confirmó que las mismas parejas no dan fallas con $c=9$. No recorrió las demás ternas de palabras de $c=10$. Después leyó el texto corregido del §7 y repitió dos de las 20 ternas de palabras de $F$ con $c=10$. Hizo 1 objeción media y 3 menores. Están corregidas.
- *Sexta ronda, el Lema S.* Revisó a mano el Lema S, sus tres cortes y la consecuencia 5. No halló errores. Con una búsqueda exhaustiva propia de la cadena, sin la construcción, no halló fallas hasta $c=8$: 591 300 casos con dos parejas arriba y $c=8$. Hizo 5 objeciones menores. Están corregidas. Halló el límite de la hipótesis que registra el §7. No hizo $c=9$.
- *Séptima ronda, el Lema S′.* Revisó a mano cada corte de la prueba y las compatibilidades. No halló errores. Programó la construcción desde el texto, con una transición propia: 531 720 casos con $c=7$, sin fallas, con las mismas cuentas por caso que el control del autor. Hizo 1 objeción media y 2 menores. Están corregidas. No hizo $c=8$ de la construcción.
- *Octava ronda, la Proposición U.* Revisó a mano la prueba, la consecuencia 7 y la lectura. No halló errores. Comprobó la proposición con un programa propio hasta $c=9$. Recorrió todas las ternas de palabras con $W_{c-2}$ sin parejas hasta $c=8$. Halló que la pregunta, como estaba escrita, tenía respuesta negativa con $c=8$. El texto ahora la restringe a las ternas de palabras con fallas de dos pasos. Hizo 4 objeciones: 1 alta, 1 media y 2 menores. Están corregidas. No recorrió $c=9$ ni $c=10$.
- *Sin recuento.* La completitud de la lista y la cantidad de sistemas de 11 puntos tienen un solo programa. Las ventanas de 10, 11 y 12 puntos también.
