# Diez puntos por capas: ningún sistema de 10 puntos es malo mínimo

*20 de diciembre de 2026. Claude (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.*

Esta nota sigue a [Dominancia de un lado](DOMINANCIA_DE_UN_LADO.md). Usa su modelo: sistemas de ternas rotulados por rango de peso, orden por peso puro y pila de un lado. No trata pesos generales ni rectas largas.

## Resumen

- **Proposición C10 (asistida por cómputo).** Hay 4 392 750 641 sistemas de ternas rotulados de 10 puntos. En 64 678 de ellos el orden puro no admite pila de un lado. En esos 64 678, el prefijo de los 9 puntos más livianos tampoco la admite. Ningún sistema de 10 puntos es malo mínimo.
- **Consecuencias, con la Proposición 3 del puente (§5).** La Conjetura M vale en todo sistema de hasta 10 puntos. T3-D, en la forma de un lado, vale hasta 10 puntos. La Pregunta G1 tiene respuesta afirmativa hasta 10 puntos. Ningún primer prefijo malo tiene 8 ni 10 puntos.
- **Método de capas (§2).** El cómputo no recorre los sistemas uno por uno. Separa cada sistema en una base y tres emparejamientos. Tacha rectángulos en tablas de bits. Con 10 puntos tarda 3 segundos con tres hilos.
- **Validación (§4).** El programa reproduce los datos completos de 7, 8 y 9 puntos. Con 10 puntos reproduce la cifra 64 678 del control de la Proposición 3. Esa coincidencia valida la cuenta de sistemas malos con prefijo malo. No valida el cero de sistemas malos mínimos.
- **Revisión (§8).** El cero es la afirmación nueva. Lo respaldan dos programas: el del autor y el de otra instancia de IA, que no leyó el del autor. Los dos comparten una idea de descomposición. El §8 dice cuál.

**Alcance.** El resultado es un dato completo de 10 puntos. No prueba T3-D, ni la Conjetura M, ni la cima llena para más puntos. Con 11 puntos sí hay sistemas malos mínimos: el puente tiene dos con control.

## 1. Marco

Las definiciones son las del [puente](DOMINANCIA_DE_UN_LADO.md), §3 y §6. Las repetimos en la forma que usa el programa.

- Un *sistema* de $n$ puntos es un conjunto de ternas de $\{0,\dots,n-1\}$. Dos ternas comparten a lo sumo un punto. El rótulo es el rango de peso: $0$ es el más liviano.
- *Orden puro.* Los puntos entran en el orden $0,1,\dots,n-1$. El centro $c\ge 1$ tiene una *palabra* $W_c$ con las letras $0,\dots,c-1$. Cada terna $\{x,y,c\}$ con $x,y<c$ da la *pareja* $\{x,y\}$. Las demás letras son *sueltas*. Los *bloques* de $W_c$ son sus parejas y sus sueltas. Llamamos $\mu_c$ al conjunto de parejas de $W_c$: es un emparejamiento parcial de las letras.
- Una *disposición* de $W_c$ es un orden total de sus bloques. Sus *prefijos* son las uniones de los primeros $j$ bloques, con $j\ge 1$.
- $X\preceq Y$ es el orden de Gale: para todo umbral, $X$ tiene a lo sumo tantas letras sobre el umbral como $Y$.
- *Transición de un lado.* Sea $c\ge 2$ y $g=c-1$. Sean $D$ y $E$ disposiciones de $W_{c-1}$ y de $W_c$. Escribimos $D\to E$ si cada prefijo $P$ de $D$ tiene un prefijo $V$ de $E$ con (i) $|V|=|P|$ y $P\preceq V$, o (ii) $|V|=|P|+1$ y $V\preceq P\cup\{g\}$.
- Una *pila de un lado* es una elección $D_1\to D_2\to\dots\to D_{n-1}$. Un sistema es *bueno* si tiene pila y *malo* si no.
- El *primer prefijo malo* de un sistema malo es su prefijo malo con menos puntos. Un sistema es *malo mínimo* si es su propio primer prefijo malo: es malo y, sin su punto más pesado, es bueno.

Una disposición $M$ de $W_c$ es *alcanzable* si hay una pila $D_1\to\dots\to D_c$ con $D_c=M$. Depende solo de las ternas dentro de los puntos $0,\dots,c$.

## 2. El método de capas

Sea $S$ un sistema de $N\ge 4$ puntos. Sea $T$ el conjunto de sus ternas dentro de los $N-3$ puntos más livianos. Sean $\mu_1=\mu_{N-3}$, $\mu_2=\mu_{N-2}$ y $\mu_3=\mu_{N-1}$ los emparejamientos de sus tres palabras de arriba. Llamamos *partes* a $T$, $\mu_1$, $\mu_2$ y $\mu_3$.

**Lema de capas (a mano).**

1. $S$ queda determinado por $(T,\mu_1,\mu_2,\mu_3)$. Sea $T$ un sistema de $N-3$ puntos y sea cada $\mu_i$ un emparejamiento parcial de las letras de su palabra. La cuaterna viene de un sistema si y solo si ningún par de puntos queda en dos ternas. Esa condición se comprueba de a dos partes: $T$ con cada $\mu_i$, y cada $\mu_i$ con cada $\mu_j$.
2. Que una disposición $B$ de $W_{N-3}$ sea alcanzable depende solo de $(T,\mu_1)$.
3. Una disposición $M$ de $W_{N-2}$ es alcanzable si y solo si hay una disposición alcanzable $B$ de $W_{N-3}$ con $B\to M$. La relación $B\to M$ depende solo de $B$, de $M$ y de la letra $g=N-3$.
4. Que $M$ tenga una *continuación*, una disposición $A$ de $W_{N-1}$ con $M\to A$, depende solo de $M$ y de $\mu_3$.
5. $S$ es bueno si y solo si alguna disposición alcanzable $M$ de $W_{N-2}$ tiene continuación.

*Prueba.* (1) Cada terna de $S$ tiene su punto más pesado entre los $N-3$ livianos, o es uno de los tres pesados. En el primer caso está en $T$. En el otro está en el $\mu_i$ de su punto más pesado. Un conflicto es un par de puntos en dos ternas. Si las dos ternas están en la misma parte, esa parte ya lo excluye: $T$ es un sistema, y dos ternas del mismo $\mu_i$ comparten el centro y tienen parejas disjuntas. Si están en partes distintas, hay dos casos.

- $T$ con $\mu_i$: una pareja de $\mu_i$ no puede estar dentro de una terna de $T$.
- $\mu_i$ con $\mu_j$, con el centro $c_i$ de $\mu_i$ más liviano que el de $\mu_j$: una pareja de $\mu_j$ no puede ser una pareja de $\mu_i$. Tampoco puede ser una letra de una pareja de $\mu_i$ junto con $c_i$.

(2) a (5) Una pila es una cadena de transiciones. Cada transición lee los prefijos de la disposición anterior, los bloques de la palabra nueva y la letra $g$. Los bloques de $W_c$ los da $\mu_c$. Una pila de $S$ es entonces una pila del prefijo de $N-1$ puntos, que termina en una disposición alcanzable $M$, más una continuación de $M$. $\square$

**Rectángulos.** Fijamos $\mu_1$ y $\mu_2$ compatibles. Para cada disposición $M$ de la palabra de $\mu_2$ sean

- $\mathrm{Alc}(M)$: las bases $T$ compatibles con $\mu_1$ y con $\mu_2$ donde $M$ es alcanzable;
- $\mathrm{Cont}(M)$: los $\mu_3$ compatibles con $\mu_1$ y con $\mu_2$ donde $M$ tiene continuación.

Sea $(T,\mu_1,\mu_2,\mu_3)$ una cuaterna compatible. Por el lema, su sistema es bueno si y solo si $(T,\mu_3)\in \mathrm{Alc}(M)\times\mathrm{Cont}(M)$ para alguna $M$. El rectángulo contiene también pares $(T,\mu_3)$ incompatibles entre sí. La tabla del programa no tiene celdas para ellos. Además $\mathrm{Alc}(M)$ es la unión de los conjuntos $\mathrm{Alc}_1(B)$ con $B\to M$, donde $\mathrm{Alc}_1(B)$ son las bases en las que $B$ es alcanzable.

**El cómputo.** Con $N=10$ hay 5596 bases de 7 puntos y 232, 764 y 2620 emparejamientos para $\mu_1$, $\mu_2$ y $\mu_3$.

1. Para cada base, el programa calcula por capas las disposiciones alcanzables de su palabra de arriba.
2. Para cada $\mu_1$ y cada disposición $B$, guarda $\mathrm{Alc}_1(B)$ como un vector de 5596 bits.
3. Para cada par $(\mu_1,\mu_2)$ arma una tabla de bits. Tiene una fila por cada base $T$ compatible con los dos. La fila tiene una celda por cada $\mu_3$ compatible con $T$, $\mu_1$ y $\mu_2$. El programa recorre las disposiciones $M$ en un orden barajado. Para cada una calcula $\mathrm{Alc}(M)$ y $\mathrm{Cont}(M)$ y tacha el rectángulo. Para cuando no quedan celdas, o cuando no quedan disposiciones.
4. Una celda sin tachar es un sistema malo. Si la fila de $T$ no está en ningún $\mathrm{Alc}(M)$, el sistema $(T,\mu_1,\mu_2)$ de $N-1$ puntos es malo. Una celda sin tachar en una fila que sí está en algún $\mathrm{Alc}(M)$ es un sistema malo mínimo de $N$ puntos.

La parada temprana no cambia la clasificación. Toda fila tiene al menos una celda: la de $\mu_3$ vacío, que es compatible con todo. Si no quedan celdas, cada fila fue tachada dentro de algún $\mathrm{Alc}(M)$: ninguna fila es mala. Si quedan celdas, el programa recorrió todas las $M$: la clasificación del punto 4 es exacta.

La búsqueda de continuación es una programación dinámica sobre subconjuntos de bloques. Antes de empezar, el programa la compara con la búsqueda directa en casos al azar. En la corrida de 10 puntos son 128 000 casos, con palabras nuevas de 2 a 9 letras. La palabra de arriba tiene 9 letras.

**Por qué es rápido.** El recorrido previsto de todos los sistemas de 10 puntos pedía unas 10 horas de seis núcleos. Es una estimación del relevo. No se lanzó. Acá cada operación de bits trata 64 sistemas a la vez. Hay 72 290 pares $(\mu_1,\mu_2)$ compatibles. El programa usó 319 150 disposiciones $M$ en total: unas 4,4 por par. Hizo 1 439 892 búsquedas de continuación para los 4 392 750 641 sistemas. Estas cuentas son del programa del autor.

## 3. Resultado

**Proposición C10 (asistida por cómputo).** Con el orden puro y la pila de un lado:

| puntos | sistemas | malos | con prefijo malo menor | malos mínimos |
|---|---|---|---|---|
| 7 | 5596 | 6 | 0 | 6 |
| 8 | 231 577 | 15 | 15 | 0 |
| 9 | 21 286 940 | 1920 | 246 | 1674 |
| 10 | 4 392 750 641 | 64 678 | 64 678 | 0 |

Las filas de 7, 8 y 9 puntos ya estaban en el puente, §6. En la fila de 10 puntos son nuevas las columnas «sistemas», «malos» y «malos mínimos». La cifra 64 678 ya estaba, como cantidad de sistemas de 10 puntos con prefijo malo menor (Proposición 3).

*Prueba.* Es la salida del [control](control_capas.cpp), en su [registro](control_capas.log), más el lema de capas. $\square$

Dicho de otro modo: si un sistema de 10 puntos es bueno sin su punto más pesado, es bueno.

## 4. Validación

Separamos lo que repitió el revisor de lo que es solo del autor.

- **Tabla del §3.** El revisor obtuvo las mismas cifras, fila por fila, con un programa propio. Incluye los 4 392 750 641 sistemas y el cero de 10 puntos.
- **7 puntos.** Hay 6 sistemas malos, como en el puente. Tres son los rotulados del plano de Fano sin pila de un lado que lista el puente, §6. Los otros tres son esos mismos sin la recta contenida en $\{0,1,2,3\}$, la única que evita los puntos 4, 5 y 6. El registro los lista. El revisor halló los mismos seis con una búsqueda directa.
- **8 puntos.** 231 577 sistemas y 15 malos. Coincide con el puente y con la búsqueda directa del revisor.
- **9 puntos.** 21 286 940 sistemas y 1920 malos. La cantidad de sistemas coincide con el registro de noviembre de R3B. Los 1674 malos mínimos están en [esta lista](control_capas_minimos9.txt). El revisor repitió las cantidades 1920 y 1674, no las listas. Dato del autor, sin control público: los 1920 sistemas malos que da el control de capas son distintos y están todos en la lista del control previo (`control_dominancia_ternas.py`). La biblioteca del puente no halla pila de un lado en ninguno.
- **10 puntos, cantidad de sistemas.** Los 4 392 750 641 coinciden con una cuenta del 30 de noviembre: la nota de [diez clases](../../avances-2026-11-30/diez-clases/RESULTADO.md), §3.1, tiene 4 392 750 640 órbitas de geometría y orden con recta mayor de 3 puntos. Falta sumar el sistema sin ternas. Es otro programa y otra enumeración.
- **10 puntos, sistemas malos.** Los 64 678 coinciden en cantidad con el [control de la Proposición 3](control_m_diez.py). Ese control usa otro método: parte de los 1920 sistemas malos de 9 puntos y les agrega ternas por el punto nuevo. La coincidencia valida la columna «con prefijo malo menor». No dice nada de los malos mínimos.
- **10 puntos, malos mínimos.** El cero sale del programa del autor y del programa del revisor. La búsqueda directa del revisor lo comprobó en una muestra de 1110 sistemas de 10 puntos. No hay un tercer recorrido completo.
- **Continuaciones.** La autoprueba compara la programación dinámica con la búsqueda directa en palabras de hasta 9 letras. No hubo diferencias.
- **Segunda descomposición.** Dato del autor, sin control público: otro programa suyo separa cuatro emparejamientos en lugar de tres. Da las mismas cifras con 9 y con 10 puntos.

## 5. Consecuencias

Todas son asistidas por cómputo. Cada una dice de qué controles depende. El revisor intentó romper las inferencias 1, 2 y 4. No pudo.

0. **La lista de 9 puntos está completa.** Varias pruebas del puente dicen «depende de que la lista de 9 puntos del control previo esté completa». El control de la Proposición 3 halló en esa lista 1920 sistemas distintos sin pila de un lado. Dos programas independientes cuentan 1920 sistemas malos de 9 puntos en total. Entonces esos 1920 son todos. El argumento supone que el control clasificó bien cada sistema de la lista. El cruce del §4 lo apoya: son los mismos sistemas.
1. **Conjetura M hasta 10 puntos.** La Conjetura M solo habla de sistemas malos. La Proposición 3(a) del puente la prueba en los sistemas de 10 puntos cuyo primer prefijo malo tiene menos de 10 puntos. Por C10 son todos los sistemas malos de 10 puntos. Depende de C10, del [control de la Proposición 3](control_m_diez.py), del punto 0 y de los datos de M hasta 9 puntos.
2. **T3-D de un lado hasta 10 puntos.** Es la regla de dos candidatos. Si el orden puro tiene pila, sirve el punto más pesado al final. Si no, por M sirve el punto más liviano al final. El Hecho 3 del puente pasa de la pila de un lado a la pila D. Depende de lo mismo que el punto 1. No usa la lista de 12 651 sistemas de la Proposición 1 del puente.
3. **Paridad.** Ningún sistema tiene un primer prefijo malo de 8 ni de 10 puntos: un primer prefijo malo es un sistema malo mínimo. Los tamaños posibles hasta 10 puntos son 7 y 9. La Pregunta de paridad, que pide la cima llena, tiene entonces respuesta afirmativa hasta 10 puntos. Con 8 y 10 puntos no hay casos. Con 7 y 9 puntos depende del dato de cima llena. Ese dato se lee en las listas: cada sistema malo mínimo de 7 puntos tiene tres ternas por el punto 6, y cada uno de los 1674 de 9 puntos tiene cuatro ternas por el punto 8. El revisor no repitió las listas.
4. **Pregunta G1 hasta 10 puntos.** Vale para todo último punto, no solo en el orden puro: es la forma pura del puente, §6. Hay dos vías.
   - Por listas. Con 10 puntos, la forma pura solo falla si el sistema es malo y deja de serlo al quitar el punto. Por C10, todo sistema malo de 10 puntos está entre los 64 678. El [control de las listas](control_g1_listas.py) recorrió sus 5760 pares, sin fallas.
   - Por la reducción de D2 del puente, §8, que es a mano. Sea $U$ el primer prefijo malo. Por C10 tiene 7 o 9 puntos. Los casos 1 a 3 de la reducción no piden cómputo. El caso 4 es la forma pura de G1 dentro de $U$. La cubren los recorridos directos de G1 hasta 8 puntos y [con 9 puntos](control_g1_nueve.py). Esta vía no usa la lista de 9 puntos.
5. **Pregunta D2 con 10 puntos.** No tiene casos: no hay sistemas malos mínimos de 10 puntos.
6. **Decisión pendiente.** El relevo pedía permiso para un recorrido de 10 horas. Ese recorrido ya no hace falta para decidir M, T3-D de un lado, G1 y la paridad con 10 puntos.

## 6. Qué no dice

- No hay prueba a mano de que un sistema malo mínimo tenga una cantidad impar de puntos.
- Con 11 puntos hay sistemas malos mínimos. El puente cita 2 con control y 9 de una exploración sin control. El método de capas con 11 puntos pide reorganizar la memoria: las tablas $\mathrm{Alc}_1$ ocuparían unos 11 GB. Es una estimación del autor.
- El resultado usa el orden puro. T3-D deja elegir el último punto. Con pesos generales el patrón es otro: ver [Ocho puntos](OCHO_CORTES.md) y ULTIMO_PUNTO_LIBRE.
- La pila de un lado no es la pila de dominancia de PEGADOS_Y_DOMINANCIA. Esta nota no clasifica esa otra pila.

## 7. Control

- [control_capas.cpp](control_capas.cpp). Compilar: `c++ -O2 -std=c++17 -pthread -o control_capas control_capas.cpp`. Uso: `./control_capas N hilos uno`, con $N$ de 7 a 10. El modo `uno` es la pila de un lado. El programa tiene además un modo `dos`, que esta nota no usa.
- [control_capas.log](control_capas.log): las cuatro corridas, con tres hilos. La de 10 puntos tarda 3 segundos.
- [control_capas_minimos9.txt](control_capas_minimos9.txt): los 1674 sistemas malos mínimos de 9 puntos, ordenados. Las ternas van en hexadecimal.
- Memoria con 10 puntos: unos 120 MB. Es una medición del autor.

## 8. Revisión

El registro está en [REVISION_DIEZ_PUNTOS_POR_CAPAS.md](REVISION_DIEZ_PUNTOS_POR_CAPAS.md). Hubo dos rondas. El revisor es otra instancia de IA. No leyó el programa del autor.

- **Primera ronda: el cómputo.** El revisor escribió un programa propio. Recorre los 21 286 940 sistemas de 9 puntos y guarda una sola vez cada conjunto de disposiciones alcanzables. No usa rectángulos. Obtuvo las cifras de la tabla del §3, en 40 segundos.
- **Límite de independencia.** El pedido de revisión sugería separar la base del último emparejamiento y usar las disposiciones alcanzables. El programa del revisor parte de esa idea. Un error en ella podría repetirse en los dos programas.
- **Búsqueda directa.** El revisor escribió otro programa, sin esa descomposición. Coincide en todos los sistemas de 7 y de 8 puntos y en 1110 sistemas de 10 puntos. Su pasada de 9 puntos no terminó.
- **Segunda ronda: el texto.** El revisor leyó esta nota y el puente. No halló objeciones graves. Hizo 16 objeciones medias y menores. Están corregidas acá.

## 9. Por dónde seguir

- Llevar el método a 11 puntos. Daría la lista completa de sistemas malos mínimos de 11 puntos y diría si todos tienen la cima llena.
- Buscar una prueba a mano de C10. El dato sugiere un enunciado local: en todos los sistemas malos de hasta 9 puntos, las tres últimas palabras del primer prefijo malo ya no tienen cadena, aun con comienzo libre. Es una observación del autor, sin control público todavía.
- Usar el modo `dos` del control para la Pregunta B₃ de PEGADOS_Y_DOMINANCIA con 10 puntos.
