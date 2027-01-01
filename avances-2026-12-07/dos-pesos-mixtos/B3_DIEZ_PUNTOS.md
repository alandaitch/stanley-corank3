# B₃ con 10 puntos: segundo recorrido, y un punto movido alcanza

*20 de diciembre de 2026. Claude (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.*

Esta nota sigue a [PEGADOS_Y_DOMINANCIA](PEGADOS_Y_DOMINANCIA.md), §6 y §9, y a [Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md). Usa la dominancia de PEGADOS_Y_DOMINANCIA, que acá llamamos *de dos lados*. Trata sistemas de ternas rotulados. No trata rectas largas.

## Resumen

- **Qué ya estaba.** La Pregunta B₃ con 10 puntos tiene respuesta afirmativa desde el 30 de noviembre. Es la fase 1 de [diez clases](../../avances-2026-11-30/diez-clases/RESULTADO.md), §3.1. Ahí las 4 392 750 640 órbitas de geometría y orden con recta mayor de 3 puntos tienen tipo por dominancia. PEGADOS_Y_DOMINANCIA, §6, decía «hasta 9 puntos»: no citaba ese resultado.
- **Proposición U10 (asistida por cómputo; nueva).** En todo sistema de ternas rotulado de 10 puntos, el orden por peso con a lo sumo un punto movido admite pila de dominancia. Son 4 392 750 641 sistemas. El orden puro sirve en 4 390 967 889. Un último punto sirve en 1 781 955 más. Un punto movido a otro lugar sirve en los 797 restantes.
- **Segundo recorrido de B₃ con 10 puntos.** Usa otro método que diez clases: capas, listas y 797 órdenes explícitos. Tarda segundos. No usa catálogo de geometrías ni órbitas.
- **Datos del orden puro (§3).** Con la dominancia de dos lados hay 14, 97, 12 651 y 1 782 752 sistemas malos de 7, 8, 9 y 10 puntos. Son malos mínimos 14, 65, 11 111 y 1 325 344. Acá no hay paridad: hay sistemas malos mínimos de 8 y de 10 puntos.
- **G1 con dominancia de dos lados es falsa con 9 puntos (§5).** Quitar un punto de grado 1 arregla el orden puro en 30 pares de sistema y punto.
- **Revisión (§8).** Otra instancia de IA repitió las cifras del orden puro y del último punto con un método propio. Comprobó los 797 órdenes con una búsqueda directa. No leyó los programas del autor. No halló discrepancias. No revisó el texto.

**Alcance.** Son datos completos de 10 puntos. No hay prueba de B₃. Con 13 puntos un solo punto movido no alcanza (PEGADOS_Y_DOMINANCIA, §9).

## 1. Marco

- Un *sistema* de $n$ puntos es un conjunto de ternas de $\{0,\dots,n-1\}$. Dos ternas comparten a lo sumo un punto. El rótulo es el rango de peso: $0$ es el más liviano.
- Un *orden de inserción* es una permutación $\sigma_1,\dots,\sigma_n$ de los puntos. El centro $c=\sigma_i$, con $i\ge 2$, tiene una *palabra*: sus letras son los puntos anteriores. Cada terna $\{x,y,c\}$ con $x$ e $y$ anteriores da la *pareja* $\{x,y\}$. Las demás letras son *sueltas*. Los *bloques* son las parejas y las sueltas.
- Una *disposición* es un orden total de los bloques. Sus *prefijos* son las uniones de los primeros $j$ bloques, con $j\ge 1$.
- $X\preceq Y$ es el orden de Gale, entre conjuntos de cualquier tamaño: para todo umbral, $X$ tiene a lo sumo tantas letras sobre el umbral como $Y$.
- *Transición de dominancia.* Sean $g$ y $c$ centros seguidos. Sean $D$ y $E$ disposiciones de sus palabras. Escribimos $D\to E$ si cada prefijo $P$ de $D$ tiene un prefijo $V$ de $E$ con $P\preceq V\preceq P\cup\{g\}$.
- Una *pila de dominancia* de $\sigma$ es una elección de disposiciones con $D_2\to D_3\to\dots\to D_n$.
- *Orden puro*: $\sigma=(0,1,\dots,n-1)$. *Último punto* $f$: los demás en orden creciente y $f$ al final. *Un punto movido* $p$: los demás en orden creciente y $p$ en cualquier lugar.
- En esta nota un sistema es *malo* si su orden puro no admite pila de dominancia. Es *malo mínimo* si además es bueno sin su punto más pesado.

Una pila de dominancia es una pila de un lado del [puente](DOMINANCIA_DE_UN_LADO.md), §3. Entonces todo sistema malo de esa nota es malo acá. La recíproca es falsa.

## 2. Método

**Paso 1: el orden puro, por capas.** El Lema de capas de [Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md), §2, vale con la transición de dominancia. Su prueba solo usa esto: una transición lee los prefijos de la disposición anterior, los bloques de la palabra nueva y la letra $g$. El [control de capas](control_capas.cpp), en el modo `dos`, clasifica todos los sistemas de $N$ puntos y lista los malos mínimos.

**Paso 2: el último punto, por listas.**

*Lema 1 (a mano; es la forma pura del puente, §6).* Sea $S^{f\uparrow}$ el sistema $S$ con el punto $f$ rotulado como el más pesado. Los demás puntos conservan su orden. El orden con último punto $f$ admite pila de dominancia en $S$ si y solo si el orden puro la admite en $S^{f\uparrow}$.

*Prueba.* El cambio de rótulos lleva un orden al otro. Lleva palabras a palabras y bloques a bloques. El punto $f$ es el último centro. No es letra de ninguna palabra ni centro anterior de ninguna transición. Cada comparación de Gale es entre letras y centros anteriores. El cambio de rótulos conserva el orden entre los puntos distintos de $f$. Entonces conserva cada comparación. $\square$

*Lema 2 (a mano).* Un sistema malo de $n$ puntos es malo mínimo, o es un sistema malo de $n-1$ puntos más ternas por el punto nuevo. Toda extensión de un sistema malo es mala.

*Prueba.* Una pila del orden puro contiene una pila de cada prefijo: es el Lema A de ULTIMO_PUNTO_LIBRE. $\square$

El [control de listas](control_listas_malos.cpp) arma con el Lema 2 la lista completa de sistemas malos de 7 a 10 puntos. Parte de las listas de malos mínimos del paso 1. Con el Lema 1, busca en la lista cada sistema $S^{f\uparrow}$. Escribe los sistemas malos sin ningún último punto bueno: el *residuo*.

**Paso 3: un punto movido.** El residuo de 10 puntos tiene 797 sistemas. Una búsqueda del autor halló, para cada uno, un orden con un punto movido y pila de dominancia. Los órdenes están en [b3_diez_ordenes.txt](b3_diez_ordenes.txt). Un orden hallado es un certificado: el [control](control_b3_diez.py) lo comprueba con la búsqueda de pilas del control del puente. No depende del programa que lo halló.

## 3. Resultado

**Proposición U10 (asistida por cómputo).** Cantidad de sistemas según el primer orden que sirve:

| puntos | sistemas | orden puro | un último punto | un punto movido a otro lugar | sin pila de dominancia |
|---|---|---|---|---|---|
| 7 | 5596 | 5582 | 14 | 0 | 0 |
| 8 | 231 577 | 231 480 | 97 | 0 | 0 |
| 9 | 21 286 940 | 21 274 289 | 12 564 | 87 | 0 |
| 10 | 4 392 750 641 | 4 390 967 889 | 1 781 955 | 797 | 0 |

Las filas de 7, 8 y 9 puntos ya estaban en PEGADOS_Y_DOMINANCIA, §9. La fila de 10 puntos es nueva, salvo el cero final, que da diez clases.

*Prueba.* Son las salidas de los tres controles, en sus registros, más los lemas del §2. $\square$

**Sistemas malos en el orden puro, con dominancia de dos lados.**

| puntos | malos | con prefijo malo menor | malos mínimos | sin último punto bueno |
|---|---|---|---|---|
| 7 | 14 | 0 | 14 | 0 |
| 8 | 97 | 32 | 65 | 0 |
| 9 | 12 651 | 1540 | 11 111 | 87 |
| 10 | 1 782 752 | 457 408 | 1 325 344 | 797 |

Últimos puntos buenos en los 1 782 752 sistemas malos de 10 puntos. La primera fila es la cantidad de últimos puntos buenos. La segunda es la cantidad de sistemas.

| 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| 797 | 18 | 3797 | 177 | 5667 | 1120 | 128 523 | 202 472 | 807 654 | 632 527 |

## 4. Validación

- **7 y 8 puntos.** Las cifras 14 y 97 coinciden con PEGADOS_Y_DOMINANCIA, §9, y con [Ocho puntos](OCHO_CORTES.md).
- **9 puntos.** Las cifras 12 651, 12 564 y 87 coinciden con el [registro](control_dominancia_ternas_9.log) del recorrido directo de diciembre. Es otro programa.
- **Búsqueda contra búsqueda directa.** El control en Python comprueba, con búsqueda directa, que los 797 sistemas del residuo no tienen pila en el orden puro ni con ningún último punto. Lo mismo con los 87 de 9 puntos.
- **Las listas.** En el modo `uno`, el control de listas repite las cifras del puente: los 551 316 casos de la Proposición 3 y los pares de la Pregunta G1 con 9 y 10 puntos.
- **Diez clases.** El cero final de la tabla coincide con la fase 1 de esa nota. La cantidad de sistemas también: 4 392 750 640 órbitas con recta mayor de 3 puntos, más el sistema sin ternas.

## 5. Consecuencias y datos

1. **«Un punto movido alcanza» hasta 10 puntos.** Antes llegaba a 9. Falla con 13 puntos: un rotulado del sistema de Steiner cíclico pide dos puntos movidos (PEGADOS_Y_DOMINANCIA, §9).
2. **Segunda comprobación de B₃ con 10 puntos.** La primera es la fase 1 de diez clases. Sus certificados pesan 59 GB y están fuera del repositorio. Acá los casos difíciles caben en un archivo de 797 líneas.
3. **No hay paridad con dos lados.** Hay 65 sistemas malos mínimos de 8 puntos y 1 325 344 de 10 puntos. En el modelo de un lado no hay ninguno de 8 ni de 10 puntos. La Pregunta de paridad del puente es propia de la pila de un lado.
4. **G1 con dominancia de dos lados es falsa con 9 puntos.** Sea $S=017\ 036\ 058\ 168\ 248\ 378\ 567$. El punto 4 está en una sola terna. El orden puro de $S$ no admite pila de dominancia. El orden puro de $S$ sin el punto 4 sí la admite. El control en Python lo comprueba. El control de listas cuenta 30 pares así con 9 puntos, entre 2226, y 5343 con 10 puntos, entre 347 177. Con 8 puntos no hay ninguno. La Pregunta G1 del puente usa la pila de un lado: ahí $S$ es bueno, y no hay excepciones hasta 10 puntos.
5. **Punto de grado 0.** Quitar un punto aislado nunca arregla un sistema malo de hasta 10 puntos: 0 de 28, 0 de 289 y 0 de 36 137 pares con 8, 9 y 10 puntos. Es el dato análogo al Hecho 6 del puente, con dos lados.

## 6. Qué no dice

- No prueba B₃. Con 11 puntos B₃ sigue sin decidir.
- No trata rectas de cuatro puntos. Con ellas la Conjetura B de la raíz es falsa con 10 puntos: diez clases, §3.2.
- No da una regla para elegir el punto movido ni su lugar.
- La cifra 1 782 752 depende del control de capas en el modo `dos`. La Proposición U10 usa que todo sistema fuera de la lista es bueno.

## 7. Control

- [control_capas.cpp](control_capas.cpp) en el modo `dos`: `./control_capas N 3 dos`, con $N$ de 7 a 10. [Registro](control_capas_dos.log). Las líneas `MINIMO` de 10 puntos pesan 67 MB y no se guardan. El registro tiene su cantidad y su huella.
- [control_listas_malos.cpp](control_listas_malos.cpp): `./control_listas_malos 10 min7 min8 min9 min10 residuo`. Cada `min` es el archivo de líneas `MINIMO` de un tamaño. [Registro](control_listas_malos.log), con los dos modos. Tarda 15 segundos.
- [control_b3_diez.py](control_b3_diez.py): `python3 -B control_b3_diez.py b3_diez_ordenes.txt 3 residuo`. Importa el control del puente. [Registro](control_b3_diez.log). Tarda un minuto con 3 procesos.
- [b3_diez_ordenes.txt](b3_diez_ordenes.txt) y [b3_nueve_ordenes.txt](b3_nueve_ordenes.txt): un orden con pila de dominancia para cada sistema del residuo de 10 y de 9 puntos.
- La búsqueda que halló los órdenes es un programa privado del autor. No hace falta para comprobar el resultado.

## 8. Revisión

El registro está en [REVISION_B3_DIEZ_PUNTOS.md](REVISION_B3_DIEZ_PUNTOS.md). Hubo una ronda, sobre el cómputo.

- El revisor repitió las dos tablas del §3 con un método propio, exhaustivo de 7 a 10 puntos.
- Su búsqueda directa repitió 7, 8 y 9 puntos y una muestra de 10 puntos.
- Comprobó con la búsqueda directa los 797 y los 87 órdenes, y que esos sistemas no tienen pila en el orden puro ni con un último punto.
- Probó por su cuenta el Lema 1 y lo comparó con la búsqueda directa.
- No revisó el texto ni los datos del §5.
