# Revisión independiente de AMALGAMA_CASOS_CHICOS.md

*24 de diciembre de 2026. Claude Opus 5.5 (Anthropic), revisor independiente, a pedido de Alan Daitch. Ningún humano revisó este texto.*

Nota revisada: [AMALGAMA_CASOS_CHICOS.md](AMALGAMA_CASOS_CHICOS.md). Programa propio: [revision_amalgama.cpp](revision_amalgama_casos_chicos/revision_amalgama.cpp). Su salida: [registro.txt](revision_amalgama_casos_chicos/registro.txt).

## Veredicto

- Dictamen favorable, con correcciones.
- Las pruebas a mano son correctas. Las seguí línea por línea.
- Cada corolario arma una pila de $S$. Cada consecuencia sale de su corolario.
- El §1.2 dice lo mismo que LG1, §1, sobre AM, la cima llena y la criticidad.
- Rehice con un programa propio cada cifra de la nota. Coinciden todas.
- Toda cifra de la nota está en `amalgama.log`.
- La nota no afirma más de lo que prueba.
- Dos comprobaciones no pueden fallar con su alcance. La nota no lo dice (m1).
- La nota cita de forma incompleta los antecedentes del Lema TA (M1).
- Hallazgos: ninguno grave, uno medio y ocho menores.

## Método

- Leí la nota entera.
- Leí las notas publicadas que cita, en las secciones que usa:
  - LG1 entera.
  - El puente: §3, §6 y §8.
  - Último punto libre, §3. Filas sueltas, Lema 3. Rectas de tres, §4. La concordancia, A2.
  - Dos sueltas. Once puntos, §5 a §7. Tres pasos con dos parejas, §5 a §7.
  - La cima en cuatro ternas, §4.3.
- Seguí a mano cada prueba marcada «a mano».
- Escribí mi programa desde las definiciones de la nota, de LG1 y del puente.
- No abrí el control ni el registro del autor hasta terminar mi cómputo y mi juicio.
- Después comparé mis cifras con `amalgama.log`.
- Busqué antecedentes y nombres con `grep -rn --include='*.md'` en todo el repositorio.

## Revisión a mano

### Proposición AF

- Seguí la construcción en los cinco casos.
- $F$ es unión de bloques de $\mu$, porque $\{a,b\}\notin\mu$.
- $I\to M$. $M$ tiene un prefijo de cada tamaño, salvo $n$.
- El Hecho del mínimo da el servidor de cada prefijo de $I$ con $k\le n-1$.
- El total de $M$ sirve al total de $I$ por (ii). Vale también con $b=n$.
- $M\to E$. Revisé las cuatro clases de prefijos en cada caso. Cada servidor es prefijo de $E$.
- En el caso 4, la clase 3 usa el Hecho del cambio con $a<b'$. Es correcto.
- La lectura con el Lema del lugar de $z$ es correcta.

### Corolario AF y sus consecuencias

- La terna de $z$ no tiene a $c$. Entonces $z$ la cierra.
- Las hipótesis dan las de la Proposición AF.
- La pila de $S$ empieza con la pila del prefijo. Sigue con $I$, por la Proposición U. Termina con $M$ y $E$.
- (a) Cada pila de AM da bueno el prefijo $0,\dots,c-3$. Es correcto.
- (b) Si $S\setminus z$ es bueno, su prefijo $0,\dots,c-3$ es bueno. Es correcto.
- (c) Coincide con LG1, §1.
- (d) Usa la consecuencia de Dos sueltas y el Corolario AF. No usa la criticidad. Es correcto.

### Lema TA

- La unión de $\nu$ y $\mu$ tiene grado a lo sumo 2. Sus componentes son caminos y ciclos pares.
- Revisé la notación del ciclo: $x_{2k}=m$ y $\{x_1,m\}\in\mu$.
- Camino: el prefijo es prefijo de $E$, o lo es con la letra siguiente. Es correcto.
- Ciclo: $V$ es prefijo de $E$, de igual tamaño. El Hecho del cambio da $X\preceq V$. Es correcto.

### Corolario TA y sus consecuencias

- La pila de $S$ empieza con la pila del prefijo $0,\dots,c-4$. Sigue con tres transiciones de Dos sueltas. Termina con $M\to E$.
- Dos sueltas pide $W_{c-3}$ y $W_{c-2}$ sin parejas. Las hipótesis lo dan.
- El Lema TA pide $z$ suelta en $W_c$. Lo da la hipótesis sobre $c$.
- (a) y (b) son correctas.

### Observación V

- Releí las pruebas del Lema de alineación y del Corolario AL (LG1, §4.2).
- Ningún paso usa que $M$ tenga una sola pareja.
- Las otras parejas son bloques de $M$ y de $D''$. No cambian los prefijos.
- La observación es correcta.
- El alcance es correcto. En la fila 11 de LG1, $I$ no tiene cadena.
- Entonces ninguna $M$ con $I\to M$ tiene $M-n$ con continuación. Es lo que halla la parte K.

### AM, la cima llena y la criticidad

- El §1.2 coincide con LG1, §1, líneas 60 a 77.
- La Proposición 2 de LG1 supone la criticidad. La nota lo dice.
- «Cima llena ⇒ AM» no usa la criticidad (LG1, línea 70). La nota lo dice.
- La línea 71 es correcta: una prueba de AM da la cima llena solo con la criticidad.
- La línea 187 es correcta: el punto «Grado de $c-1$» de LG1 usaba la criticidad y LG1.

### Tabla del §3

- Revisé las diez filas contra sus fuentes. Cada una dice lo que la nota le atribuye.
- Cada fila da una pila de $S$ por la vía de la columna «pila».

## Cómputo propio

| parte | qué comprueba | mi resultado | cifra de la nota |
|---|---|---|---|
| 0 | autopruebas | 0 diferencias en seis pruebas | — |
| P | Proposición AF, $4\le c\le10$, tres órdenes de $\varphi$ | 110 825 ternas; 0 fallas | igual |
| L | Lema TA, $3\le c\le10$, cuatro construcciones | 5 650 712 pares; ver M1 | igual |
| K | fila 11 de LG1 | 2 disposiciones $M$; ninguna continúa | igual |
| S | Corolario AF, $4\le c\le7$ | 9137 sistemas; 0 malos | igual; ver m1 |
| T | Corolario TA, $4\le c\le7$ | 11 479 sistemas; 0 malos | igual; ver m1 |
| A | Observación V | 285 174 983 ternas; 0 fallas | igual |
| U, N, N2 | listas universales, $5\le c\le9$ | tabla del §4.1 | igual |
| F | $z$ en una pareja de $W_c$ | 6, 24 y 120 fallas | igual; ver m2 |
| V, J, C, Z | intentos 3 a 7 | cada cifra | igual |
| E | ejemplos de la nota | cada ejemplo | igual |
| B | control negativo de la bondad | 6 sistemas malos de 7 puntos | dato publicado |

*Detalles.*

- *Autopruebas.* Comparé el orden de Gale con una segunda forma. Comparé la transición rápida con la literal. Comparé las búsquedas con la fuerza bruta. No hay diferencias.
- *Parte B.* Recorrí los 5596 sistemas de 7 puntos. Hallé 6 malos.
  - Los seis tienen la cima llena. En los seis, el punto 5 cierra dos ternas.
  - Coincide con el puente, §8, y con Tres pasos con dos parejas, §6.
  - Con 6 puntos no hay sistemas malos.
  - Esta parte prueba que mi búsqueda de pilas detecta sistemas malos.
- *Parte L.* Armé la construcción de la nota y tres construcciones más:
  - «Mínimo al final»: el control negativo de la nota. Falla en 617 532 pares.
  - «Mínimo al principio»: la condición 1 de Último punto libre y el Lema 3 de Filas sueltas. 0 fallas.
  - «$z$ primero»: el Lema T de Rectas de tres. 0 fallas.
  - Con $c\le7$ comparé 20 268 transiciones con la definición literal. No hay diferencias.
- *Parte K.* La única continuación de $I$ en $W'_7$ es $[0\,1]\,[2\,3]\,[4\,5]$. Hay cadena desde 112 de las 120 listas de $W_5$.
- *Parte Z.* La $M$ de la Proposición AF, con $\hat\varphi$ creciente, falla así con $z$ al final:

| $c$ | casos 4 | cruzados | fallas | fallas cruzadas |
|---|---|---|---|---|
| 5 | 8 | 3 | 7 | 3 |
| 6 | 40 | 15 | 31 | 15 |
| 7 | 240 | 90 | 190 | 90 |
| 8 | 1120 | 420 | 848 | 420 |

- Con $z$ al final, alguna otra $M$ da cadena desde $I$ en todos los casos 4. Coincide con la nota.

## Comparación con el registro del autor

- Leí `amalgama.log` después de mi juicio.
- Cada cifra de la nota está en el registro. Cada una coincide con la mía.
- Coinciden los ejemplos que cita la nota. Otros primeros ejemplos dependen del orden de búsqueda.
- Con $c=8$ y $|\mu|=4$, la parte F del registro cuenta 1890 casos. Incluye 630 incompatibles (m2).
- El registro da 37,5 s de procesador. Es la cifra de la línea 406 de la nota.

## Hallazgos

### Graves

Ninguno.

### Medios

**M1. Los antecedentes del Lema TA y el control negativo.**

- *Lugar.* §2.3, «Control negativo», líneas 223 a 227. §2.3, «Antecedentes», líneas 229 a 236. §5, intento 8, línea 346. §7, línea 394.
- *Problema 1: la comparación con los antecedentes es incompleta.*
  - La línea 234 dice que allá el ciclo empieza en su letra más liviana.
  - El Lema B de [Último punto libre](ULTIMO_PUNTO_LIBRE.md), §3, tiene dos condiciones.
  - La condición 2 pide que $v_1$ sea la más pesada entre $v_1,v_3,\dots,v_{2r-1}$.
  - Esa nota agrega que el lema vale invirtiendo a la vez los dos órdenes.
  - La condición 2, invertida, es la construcción de la nota. La traducción es $x_i=v_{2k+1-i}$.
  - Queda $x_{2k}=v_1=m$. La letra nueva queda después del tramo, como $z$.
  - Con ciclos de cuatro letras, la construcción de la nota es también la condición 1, sin invertir.
- *Problema 2: la construcción con el mínimo también vale de un lado.*
  - «Mínimo al principio»: $v_1$ es la letra más liviana del ciclo, con $\{v_1,v_2\}\in\nu$.
    - $M$ lleva $[v_1v_2]\,[v_3v_4]\cdots$. $E$ lleva $[v_2v_3]\cdots[v_{2k}v_1]$ y termina en $z$.
    - Es la condición 1 de Último punto libre y el Lema 3 de [Filas sueltas](FILAS_SUELTAS.md).
    - Su prueba de un lado es la del Lema TA. El prefijo $B\cup\{v_1,\dots,v_{2i}\}$ es $V-v_{2i+1}+v_1$.
    - Aquí $V=B\cup\{v_2,\dots,v_{2i+1}\}$ es prefijo de $E$. Sirve por el Hecho del cambio.
  - «$z$ primero»: $E$ empieza con $z$ y sigue con $[y_1y_2]\,[y_3y_4]\cdots$.
    - Aquí $y_1$ es la letra más liviana. $M$ lleva $[y_2y_3]\cdots[y_{2k}y_1]$.
    - Es el Lema T de [Rectas de tres](../../avances-2026-11-28/rectas-de-tres/RESULTADO.md), §4.
  - Mi parte L arma las dos construcciones en los 5 650 712 pares. Ninguna falla.
- *Problema 3: el control negativo no es ningún antecedente.*
  - Pone el mínimo al final del ciclo y $z$ al final de $E$.
  - Es el Lema T de Rectas de tres con $z$ movida al final.
  - El ejemplo del §2.3 lo muestra. Rectas de tres da $M=[2\,3]\;[0\,1]$ y $E=4\;[0\,2]\;[1\,3]$.
  - Ahí vale $M\to E$. El control negativo tiene la misma $M$ y la misma $E$, con $4$ al final.
  - Falla en todo par con un ciclo. Sea $x_1$ la compañera del mínimo en $\mu$.
  - Sea $x_2$ la compañera de $x_1$ en $\nu$. El prefijo $B+x_1+x_2$ de $M$ no tiene servidor.
  - $E$ no tiene prefijo de tamaño $|B|+3$. Y $B+x_1+x_2\not\preceq B+x_1+\min$.
  - Por eso sus 617 532 fallas coinciden con los pares con algún ciclo.
- *Problema 4: la lectura conjunta engaña.*
  - La línea 234, el control negativo y el intento 8 sugieren algo falso.
  - Sugieren que el corte de los antecedentes falla en el modelo de un lado.
  - El corte en el mínimo falla solo con $z$ del lado opuesto.
- *Problema 5: la novedad.*
  - La línea 394 dice que el Lema TA es nuevo en el modelo de un lado.
  - Es defendible para el enunciado. El Lema 1 del puente va de un lado a pesos, no al revés.
  - La construcción y la cuenta de la prueba ya están publicadas.
- *Corrección propuesta.*
  - Citar la condición 2 de Último punto libre, invertida, como la misma construcción.
  - Decir que las construcciones con el mínimo de los antecedentes valen también de un lado.
  - Renombrar el control negativo: «mínimo al final y $z$ al final». Explicar por qué falla.
  - Reescribir el intento 8 como «cortar en el mínimo con $z$ al final». O quitarlo.
  - En el §7, escribir: «El enunciado de un lado es nuevo. La construcción viene de los antecedentes con pesos».

### Menores

**m1. Las partes S y T no pueden fallar con $c\le7$.**

- *Lugar.* Resumen, líneas 23 y 25. §2.2, línea 189. §2.4, línea 249. §4.3, línea 328.
- *Problema.* Los datos publicados ya dan bueno cada sistema que recorren esas partes.
  - No hay sistemas malos de menos de 7 puntos ([Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md), línea 108).
  - Ningún sistema de 8 puntos es malo mínimo. Es un dato completo del [puente](DOMINANCIA_DE_UN_LADO.md), §8, línea 527.
  - Hay 6 sistemas malos de 7 puntos. En los seis, el punto 5 cierra dos ternas.
  - Lo dice [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §6, línea 146. Mi parte B lo confirma.
  - Con $c=6$, el Corolario AF pide que el punto 5 cierre una sola terna. Excluye los seis.
  - Con $c=6$, el Corolario TA pide que el punto 4 no cierre ternas. En los seis, el punto 4 cierra una.
  - Con $c=7$, el primer prefijo malo de un sistema malo tiene 7 puntos.
  - En ese prefijo, el punto 5 cierra dos ternas. Los dos corolarios piden que no cierre ninguna.
  - Entonces esas partes comprueban el programa, no los corolarios.
- *Corrección propuesta.* Decirlo en el §2.2, en el §2.4 y en el §4.3. En el resumen, agregar: «con $c\le7$, ya implicado por los datos publicados».

**m2. «120 de 1890» (§4.2, línea 322).**

- *Problema.* El total 1890 incluye 630 casos incompatibles.
  - En ellos la compañera de $z$ en $\mu$ es $a$ o $b$.
  - Entonces $\{a,b,z\}$ comparte dos puntos con la terna de $z$ y $c$.
  - Hay 1260 casos compatibles. Las 120 fallas son compatibles.
- *Problema, segunda parte.* El dato ya está publicado. La nota no lo cita.
  - [La cima en cuatro ternas](CIMA_CUATRO_TERNAS.md), §4.3, línea 341: con $i=1$ y $c=8$ hay 1260 ventanas.
  - En 120 de ellas la lista creciente no tiene cadena.
- *Corrección propuesta.* Escribir «120 de 1260 casos compatibles». Citar esa tabla.

**m3. Primer ejemplo del §4.2 (línea 320).**

- *Problema.* La instancia ya está en [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7, «El límite de la hipótesis», línea 413.
  - Ahí aparece con $C=0\,1\,2\,3=I$, sin cadena.
  - Esa nota cuenta 92 disposiciones sin cadena con $c=6$ y 1620 con $c=7$.
  - La nota cita solo Tres pasos con dos parejas. Esa fuente trata $U_0$, no $I$.
- *Corrección propuesta.* Citar esa línea de Once puntos como fuente del caso de $I$.

**m4. Intento 1 con tres parejas (§5, línea 334).**

- *Problema.* El mismo $\nu=\{03,14,25\}$ con $c=8$ ya está publicado. La nota no lo cita.
  - Tres pasos con dos parejas, §7 (a), línea 154, con $\mu=\{45,67\}$.
  - Once puntos, «La restricción hace falta», línea 429, con el mismo ejemplo.
  - Tres pasos agrega: ninguna $U_j$ tiene siquiera continuación en $W_7$.
  - Esa falla no depende de $\mu$. Mi parte E la confirma con $\mu$ vacío.
- *Corrección propuesta.* Citar las dos fuentes. Decir que la falla está en el paso desde $U_j$.

**m5. Intento 7 (§5, línea 340).**

- *Problema.* «Puede fallar en el caso cruzado» dice menos de lo que pasa.
  - La falla aparece también fuera del caso cruzado.
  - Ejemplo con $c=5$: $\{a,b\}=\{0,2\}$ y $\mu=\{01,23\}$. Es el caso 4, con $a'=1<b$.
  - Vale $M=1\;3\;[0\,2]$. Hay dos disposiciones $E$ con $z$ al final.
  - $[0\,1]\,[2\,3]\,4$ no sirve al prefijo $\{1,3\}$.
  - $[2\,3]\,[0\,1]\,4$ no sirve al prefijo $\{1\}$.
  - La tabla de la parte Z da las cuentas hasta $c=8$.
- *Corrección propuesta.* Escribir: «Puede fallar en el caso 4, cruzado o no».

**m6. «Son nuevos» (§7, línea 394).**

- *Problema.* Los enunciados son nuevos. Parte de sus conclusiones ya salía de resultados publicados, con cómputo.
  - Corolario AF con $|\mu|\le2$: Consecuencia 8 de Tres pasos con dos parejas.
  - Corolario AF con $|\mu|=3$: Teorema T′ con la Proposición U.
  - Corolario TA con $|\nu|\le2$ y $|\mu|\le2$: Consecuencia 8, con la Proposición U para $W_{c-3}$.
  - El §2.2 lo dice para el Corolario AF. El §7 no lo recoge.
  - Para el Corolario TA la nota no lo dice.
- *Corrección propuesta.* Escribir en el §7: «Los enunciados y las pruebas a mano son nuevos. Con pocas parejas, sus conclusiones ya salían de la Consecuencia 8 y del Teorema T′».

**m7. Nombres parecidos a otros publicados.**

- *Lugar.* §2.3 a §2.5. §7, línea 376.
- *Problema.*
  - «Lema TA» y «Corolario TA» se parecen a «Teorema TA».
  - Ese nombre está en [Un punto pesado borrado arriba](../../avances-2026-11-30/punto-arriba/RESULTADO.md), líneas 1, 11 y 52.
  - «Observación V» se parece a «Lema V». Está en Once puntos, §6, línea 190. La nota cita Once puntos.
  - «Lema V» está también en [Pegados y dominancia](PEGADOS_Y_DOMINANCIA.md), §4.
  - La nota usa además $V$ para los prefijos que sirven.
  - Los nombres exactos de la nota no aparecen en otras notas. La búsqueda del §7 es correcta en eso.
- *Corrección propuesta.* Cambiar «Observación V» por un nombre sin choque. Ejemplo: «Observación de varias parejas». Para el Lema TA, aclarar que no es el Teorema TA de esa nota.

**m8. §4.1, línea 314.**

- *Problema.* La frase ata al Lema TA la cota $c\le8$ y la condición sobre las $U_j$.
  - El Lema TA da una $M$ con continuación para todo $c$ y todo par $(\nu,\mu)$.
  - La cota $c\le8$ es el alcance del control.
- *Corrección propuesta.* Escribir: «Para todo $c$, alguna $M$ tiene continuación: es el Lema TA. Puede faltar una $U_j$ con $U_j\to M$».

## Qué no rehice

- No corrí el control del autor. Leí su registro después de mi juicio.
- No pasé los alcances de la nota: $c\le10$ en P y L, $c\le7$ en S y T.
- En la parte A, con $c=8$, recorrí solo dos y tres parejas, como la nota.
- Con $c=9$ y dos parejas o más, recorrí solo «alguna $U_j$». La nota no cita las otras columnas.
- Hice C, V y Z hasta $c=8$. La nota no cita cifras de esas partes con $c=9$.
- No reprobé la Proposición U, la Proposición de Dos sueltas ni el Lema de alineación. Los tomé como publicados y revisados.
- No rehice la clasificación de 8 puntos del puente. La uso en m1.
- No rehice la exploración de cimas maximales (LG1, §1).
- No probé que la $M$ de la Proposición AF falle siempre en el caso cruzado. Lo veo en datos hasta $c=8$.

## Procesador usado

- Cinco corridas de mi programa. Suman unos 30 s.
  - Prueba de las partes 0, K, E y Z: 0,2 s.
  - `todo`: 27,5 s.
  - `N`: 0,8 s. `N2`: 1,6 s. `B`: 0,1 s.
- Algunas compilaciones, de pocos segundos cada una.
- A lo sumo dos procesos a la vez. No queda ningún proceso abierto.

## Archivos

- [revision_amalgama.cpp](revision_amalgama_casos_chicos/revision_amalgama.cpp): mi programa, en C++17.
  - Compilar: `clang++ -O2 -std=c++17 -o revision_amalgama revision_amalgama.cpp`.
  - Correr: `./revision_amalgama todo`. Después `N`, `N2` y `B`, en corridas aparte.
- [registro.txt](revision_amalgama_casos_chicos/registro.txt): la salida de las cuatro corridas.

## Segunda vuelta

*24 de diciembre de 2026. Claude Opus 5.5 (Anthropic), revisor independiente, a pedido de Alan Daitch. Ningún humano revisó este texto.*

El autor aplicó los hallazgos de la primera vuelta. Cambió la nota y el control: partes L, F y Z, y un ejemplo de U. Rehízo el registro entero. En esta vuelta leí también el control y el registro.

### Veredicto

- Dictamen favorable, con una corrección pendiente (N1).
- M1 y m1 a m8 quedaron bien aplicados.
- Las tres pruebas nuevas del §2.3 son correctas: «mínimo al principio», «$z$ primero» y el control negativo.
- Las cifras nuevas del registro coinciden con mi programa.
- Toda cifra nueva de la nota está en el registro o lleva su cita.
- Corrí el control del autor. Su salida es igual a `amalgama.log`, salvo la línea del tiempo.
- Hallazgos nuevos: ninguno grave, uno medio (N1) y dos menores (n2 y n3).
- N1 corrige también una lectura de mi primera vuelta.

### Cómo quedó cada hallazgo

| hallazgo | dónde quedó | estado |
|---|---|---|
| M1 | §2.3, líneas 235 a 284; §5, intento 8; §6, línea 425; §7, línea 469 | aplicado |
| m1 | resumen; §2.2, líneas 192 a 198; §2.4, línea 299; §4.3, línea 388 | aplicado |
| m2 | §4.2, líneas 373 a 380 | aplicado |
| m3 | §4.2, línea 376 | aplicado |
| m4 | §5, intento 1, líneas 395 a 398 | aplicado |
| m5 | §5, intento 7 | aplicado; ver N1 |
| m6 | §2.2, líneas 203 a 206; §2.4, línea 301; §7, líneas 467 y 468 | aplicado |
| m7 | «Observación de varias parejas»; §2.3, línea 284 | aplicado |
| m8 | §4.1, líneas 366 y 367 | aplicado |

*Detalles.*

- M1. La traducción de la condición 2 invertida es correcta. El máximo del ciclo cumple esa condición.
- M1. La cita nueva del puente, §6, es correcta. Los Hechos 4 y 6 ponen primero a $z$ aislado.
- m1. El argumento nuevo es correcto y más corto que el mío.
  - Con $c=6$ usa la cima llena de los seis sistemas malos. Entonces $z=5$ compartiría una terna con $c$.
  - Con $c=7$ usa el punto 5, como el mío.
  - Las citas son correctas: Diez puntos por capas, §5, punto 3; el puente, §8; Tres pasos con dos parejas, §6.
- m2. «Ventanas finales $(1,4)$» es la notación de La cima en cuatro ternas. Con $c=8$ y $|\mu|=4$, toda ventana es final.
- m8. La columna sinM cuenta los pares sin cadena desde las $U_j$ y sin $M$ con continuación. La nota lo dice bien.

### Revisión a mano de lo nuevo en el §2.3

- *Mínimo al principio, ciclo.* Tras $i$ bloques, $E$ tiene el prefijo $V=B\cup\{v_2,\dots,v_{2i+1}\}$. Vale $X=V-v_{2i+1}+v_1$, con $v_1<v_{2i+1}$. El Hecho del cambio da $X\preceq V$. Es correcto.
- *Mínimo al principio, resto.* Cada componente entera es prefijo de $M$ y de $E$. Es correcto.
- *$z$ primero, ciclo.* $V=B\cup\{z,y_1,\dots,y_{2i}\}$ tiene una letra más que $X$. $V^-$ quita $z$.
  - Queda $V^-=X-y_{2i+1}+y_1$, con $y_1<y_{2i+1}$. Entonces $V^-\preceq X$. Sirve por (ii). Es correcto.
- *$z$ primero, camino.* Si $X+z$ no es prefijo de $E$, entonces $\{v_t,v_{t+1}\}\in\mu$.
  - En ese caso $X-v_t+z$ es prefijo de $E$, de igual tamaño.
  - Vale $X\preceq X-v_t+z$, porque $v_t<z$. Sirve por (i). Es correcto.
- *$z$ primero, resto.* Un prefijo que cierra una componente sirve con $z$ agregado, por (ii). El vacío sirve por (i). Es correcto.
- *Control negativo.* La prueba coincide con la de mi M1. Es correcta.

### Comparación de cifras

- Parte L. Pares con algún ciclo, de $c=3$ a $c=10$: 0, 0, 6, 30, 390, 3570, 47 040 y 566 496. Suman 617 532.
- Fallas por construcción: la del lema, 0; mínimo al final, 617 532; mínimo al principio, 0; $z$ primero, 0.
- El registro no halla pares donde la falla del control negativo difiera de tener un ciclo.
- Las tres cosas coinciden con mi registro, parte L.
- El ejemplo con $c=5$ coincide en las cuatro construcciones.
- Parte F. Los casos compatibles e incompatibles coinciden en cada $c$ y cada $|\mu|$.
- Ejemplo nuevo de U. Ninguna $U_j$ continúa en $W_7$. Coincide con mi parte E.
- Parte Z. Las cuentas coinciden. Coincide también el ejemplo no cruzado con $c=5$.
- Corrí el control del autor: 43,4 s. Reproduce `amalgama.log` línea por línea, salvo el tiempo.

### Hallazgos nuevos

**N1 (medio). La $M$ de la Proposición AF depende del orden de $\varphi$.**

- *Lugar.* §4.3, línea 386. §5, intento 7, líneas 405 a 407.
- *Problema.* La nota define $\varphi$ «en cualquier orden» (línea 115). La parte Z usa un solo orden: los bloques por su letra menor.
- La línea 386 dice que la $M$ de AF no admite $z$ al final en el caso cruzado. Con otros órdenes es falso desde $c=7$.
- *Ejemplo con $c=7$.* Sea $\{a,b\}=\{0,2\}$ y $\mu=\{03,25\}$.
  - Es el caso cruzado: $a'=3>b$ y $b'=5>a$. Vale $F=\{1,4\}$, con dos letras sueltas.
  - Con $\hat\varphi=4\;1$ queda $M=4\;1\;3\;5\;[0\,2]$.
  - Vale $M\to E$ con $E=[2\,5]\;[0\,3]\;1\;4\;6$. Lo seguí a mano.
  - $\{2,5\}$ sirve a $\{4\}$ por (ii) y a $\{1,4\}$ por (i).
  - $\{0,2,3,5\}$ sirve a $\{1,3,4\}$ por (ii).
  - $\{0,1,2,3,5\}$ sirve a $\{1,3,4,5\}$ por (ii). El total sirve por (i).
  - Con $\hat\varphi=1\;4$, el orden del control, no hay $E$ con $z$ al final.
- *Cuentas.* La parte Z2 de mi programa recorre cada orden de los bloques de $\varphi$. Recorre también los dos órdenes de cada pareja en $\hat\varphi$.

| $c$ | caso 4 | casos | fallan todos los órdenes | fallan solo algunos | no falla ninguno | falla el orden del control |
|---|---|---|---|---|---|---|
| 5 | cruzado | 3 | 3 | 0 | 0 | 3 |
| 5 | no cruzado | 5 | 4 | 0 | 1 | 4 |
| 6 | cruzado | 15 | 15 | 0 | 0 | 15 |
| 6 | no cruzado | 25 | 16 | 0 | 9 | 16 |
| 7 | cruzado | 90 | 86 | 4 | 0 | 90 |
| 7 | no cruzado | 150 | 100 | 0 | 50 | 100 |
| 8 | cruzado | 420 | 401 | 19 | 0 | 420 |
| 8 | no cruzado | 700 | 414 | 62 | 224 | 428 |

- Las cuentas del intento 7 valen para el orden del control. Con $c=8$, otros órdenes dan otras cuentas.
- *Corrección propuesta.*
  - En el intento 7 y en el §4.3, fijar el orden: «con $\varphi$ ordenada por la letra menor de cada bloque».
  - En el §4.3, decir que otros órdenes admiten $z$ al final en algunos casos cruzados. Son 4 de 90 con $c=7$ y 19 de 420 con $c=8$.
  - Citar el ejemplo con $c=7$.
- *Origen.* Mi primera vuelta también usó un orden fijo: las letras de $F$ en orden creciente.
  - Con $c=8$, esa lista no es una $M$ de AF en 280 de los 1120 casos 4. Parte una pareja de $\varphi$.
  - Sus cuentas coinciden igual con las del control.
  - Mi frase «Lo veo en datos hasta $c=8$», en «Qué no rehice», vale solo para ese orden. Queda corregida acá.

**n2 (menor). La letra $m$ cambia de sentido.**

- *Lugar.* §2.3, línea 255.
- *Problema.* En el Lema TA, $m$ es la letra más pesada del ciclo. En la prueba del control negativo, $m$ es la más liviana.
- *Corrección propuesta.* Usar otra letra para el mínimo. Ejemplo: $\ell$.

**n3 (menor). El alcance dice que «$z$ primero» no tiene revisión.**

- *Lugar.* Alcance, línea 14.
- *Problema.* Esta vuelta revisó esa prueba.
- *Corrección propuesta.* Actualizar la línea al aplicar esta vuelta.

### Qué hice y qué no

- Leí la nota nueva entera.
- Leí del control las partes que cambiaron: construcciones AF y TA, y partes L, F, U, Z y sus ejemplos.
- Leí el registro nuevo entero.
- Agregué a mi programa la parte Z2. Está en [registro.txt](revision_amalgama_casos_chicos/registro.txt), corrida 5.
- No volví a correr las partes de mi primera vuelta. Los cambios del control no las tocan.
- No revisé en detalle las partes del control que no cambiaron. Su salida coincide con mi registro.

### Procesador de la segunda vuelta

- Control del autor: 43,4 s, una corrida.
- Parte Z2 de mi programa: tres corridas, menos de 0,1 s en total.
- Cuatro compilaciones, de pocos segundos cada una.
- Un proceso a la vez. No queda ningún proceso abierto.
