# El caso A del caso cruzado

*24 de diciembre de 2026. Claude Opus 5.5 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general. Tiene [revisión independiente](REVISION_CASO_CRUZADO_CASO_A.md) por IA. Sus hallazgos están aplicados.*

Modelo: orden por peso puro y pila de un lado. No trata pesos generales ni rectas largas.

Esta nota sigue a [El caso cruzado de la cima en tres ternas](CASO_CRUZADO_TRES_TERNAS.md). La citamos como «el caso cruzado».

## Alcance

- Trata el caso A: $W_{c-2}$ tiene exactamente dos parejas, separadas. Es uno de los dos casos que deja el caso cruzado, §5.2.
- Lo descarta con $c\le12$, con asistencia de cómputo. Usa un lema a mano, candidato, y un recorrido completo.
- No lo descarta con $c\ge13$. No trata el caso B: tres parejas o más en $W_{c-2}$.
- Toda cifra sale del [registro](caso_a.log). Lo citamos como «registro, parte $k$».
- El programa del registro es [control_caso_a.cpp](control_caso_a.cpp). Es determinista.

## Resumen

Estados. «A mano» es una prueba escrita y candidata. Tiene revisión por IA, no humana. «Asistido por cómputo» junta pruebas a mano con un recorrido completo de casos finitos. «Dato» es una cuenta sin enunciado general.

| resultado | estado | control |
|---|---|---|
| Hechos (a), (b) y (c) (§1) | a mano; candidatos | — |
| Lema A3 (§2) | a mano; candidato | registro, parte 2: completo con $c\le10$; muestra con $c=11$ |
| Consecuencia A4, punto 1 (§3) | asistido por cómputo; $c\le12$; usa el Lema A3 y (F6) | registro, parte 1; la revisión lo rehízo |
| Consecuencia A4, punto 2 (§3) | asistido por cómputo; $c\le12$; deducción a mano desde el punto 1 y la Consecuencia V | — |
| Cuentas del recorrido (§4) | dato; $c\le12$ | registro, parte 1; la revisión las rehízo |
| Cuatro intentos fallidos (§5) | contraejemplos y medidas por cómputo | registro, partes 1 y 3 |
| Caso A con $c\ge13$ | abierto | — |
| Caso B con $c=10$ | descartado por un dato de un solo programa: Once puntos, §3, citado en el caso cruzado, §6; nadie rehízo la lista completa (§7) | — |
| Caso B con $c\ge11$ | abierto | — |

En pocas palabras:

- Sea $M$ un primer prefijo malo con cima $c\le12$. Supongamos que la cima está en exactamente tres ternas y que $c-1$ cierra exactamente una. Entonces $c-2$ cierra tres ternas o más. Es la Consecuencia A4, punto 2. Está asistida por cómputo y usa el Lema A3, candidato.
- El Lema A3 baja un par del caso A de $c$ a $c-1$. Quita una letra genérica que deja viva a $D$.
- Con $c\le10$, el punto 1 de la Consecuencia A4 ya es un dato publicado. Está en el caso cruzado, §4.2. Lo nuevo son $c=11$ y $c=12$. [CONTINUAR_22](CONTINUAR_22.md) anunció estos datos sin control. Esta nota da el control y el lema escrito.
- Con $c=12$ el recorrido usó 678,2 s de procesador. Con $c=13$ pediría unas 8 horas.

## 1. Marco

Los nombres de los enunciados nuevos valen dentro de esta nota. «Lema A3» y «Consecuencia A4» siguen la numeración de una exploración sin publicar. Esta nota no usa otros enunciados de esa serie. Escribimos $m=c-3$, $n=c-2$ y $g=c-1$, como el caso cruzado.

**Definiciones citadas.**

- *Sistema, palabra, pareja, suelta, bloque, disposición, prefijo, pila de un lado, primer prefijo malo.* [Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md), §1. $W_k$ tiene las letras $0,\dots,k-1$. El rótulo es el rango de peso.
- *Orden de Gale, servir y transición.* [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §1. Contamos el prefijo vacío y el total.
- *Continuación.* [Paso por clases](PASO_POR_CLASES.md), §1. $C$ es una continuación de $D$ si $D\to C$.
- *Viva y muerta.* Tres pasos con dos parejas, §7 (c). Una disposición es viva si tiene alguna continuación. Si no, es muerta.
- *Letra genérica.* [Esqueleto](CRITERIO_DEL_ESQUELETO.md), §1. Es una letra $z\le c-3$ suelta en $W_{c-2}$, $W_{c-1}$ y $W_c$.
- *Compatibles, caso cruzado, cerrada, abierta, parejas separadas.* El caso cruzado, §1. Una disposición $C$ de $W_{c-2}$ es cerrada si no tiene cadena $C\to B\to E$. Si tiene, es abierta.
- *Excepción.* El caso cruzado, §1. Es la del Lema P de [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md), §7. Sean $\{a_1,b_1\}$ y $\{a_2,b_2\}$ las parejas de $W_{c-2}$, con $a_1<b_1<a_2<b_2$. Sea $D$ una disposición de $W_{c-3}$. $D$ está en la excepción si cada letra $z$ de $D$ con $a_2\le z\le b_2$ cumple esto: su bloque está estrictamente entre el de $a_1$ y el de $b_1$.
- *Familia 6.* El caso cruzado, §2. $W_{c-1}=\{p,n\}$ y $W_c=\{x,n\}\{y,g\}\{p,w\}$, con $p>x$ y $p>y$. Las palabras $W_{c-1}$ y $W_c$ forman la *ventana*. La anotamos $q=(p,w,x,y)$.
- *(F6).* El caso cruzado, §2. Con $p>w$: $p$ va antes de $w$, $x$ e $y$, o después de las tres. Con $w>p$: $x$ e $y$ van estrictamente entre $p$ y $w$. Si dos letras comparten bloque, la condición vale para las dos partidas.
- *Cadena de tres pasos y excepción de tres pasos.* El caso cruzado, §4. Una cadena de tres pasos es $D\to C\to B\to E$, con $D$ de $W_{c-3}$. Una excepción de tres pasos es una $D$ viva sin cadena de tres pasos.

**Definiciones de esta nota.**

- *Caso A y caso B.* Son los casos que deja el caso cruzado, §5.2, en la familia 6. En el caso A, $W_{c-2}$ tiene exactamente dos parejas, separadas. En el caso B tiene tres o más. Son los nombres de [CONTINUAR_22](CONTINUAR_22.md), «Resto del caso cruzado».
- *Cuaterna del caso A con cima $c$.* Son cuatro palabras compatibles: $W_{c-3}$, $W_{c-2}$, $W_{c-1}$ y $W_c$. La ventana es de la familia 6. $W_{c-2}$ tiene exactamente dos parejas, separadas. El caso cruzado, §6, ya llama cuaterna a cuatro palabras seguidas.
- *Quitar una letra.* Sea $z$ una letra suelta de $D$. $D-z$ es $D$ sin el bloque $z$. Al quitar $z$ de una palabra, renumeramos las letras sin cambiar su orden.
- *$A_D$.* Sea $D$ una disposición de $W_{c-3}$. Sea $z\le c-4$ una letra suelta en $W_{c-3}$ y en $W_{c-2}$. La letra $z$ está en $A_D$ si $D-z$ es viva en $W_{c-2}-z$.
- *Par.* Es una cuaterna del caso A con una $D$ de su $W_{c-3}$. $D$ está en la excepción y es viva. El par es *bajable* si $A_D$ tiene una letra fuera de $\{p,w,x,y\}$. Si no, es *no bajable*.

*Aviso de homónimos.*

- El caso cruzado, §5.1, usa un «Lema A». Otras notas también. El Lema A3 no es un punto de ninguno.
- [Régimen lexicográfico](REGIMEN_LEXICOGRAFICO.md) y [Pareja liviana](PAREJA_LIVIANA.md) usan «A3» y «A4» como rótulos. No son los de esta nota.
- [Inducción](INDUCCION.md), [Franja](FRANJA.md) y Pareja liviana usan «caso A» como rótulo local. No es el caso A de esta nota.
- Diez puntos, §2, llama «cuaterna compatible» a otro objeto: un sistema con tres emparejamientos. La cuaterna del caso A no es ese objeto.
- El par de esta nota no es el de «pares $(D,W_{c-2})$». Esos pares están en el caso cruzado, §4.1, y en su registro.
- El hecho (c) no es el ítem (c) de Tres pasos con dos parejas, §7.

**Tres hechos (a mano; candidatos).**

- *(a) En la familia 6, con palabras compatibles, $p$ y $x$ son sueltas en $W_{c-2}$.* Sea $\{u,p\}$ una pareja de $W_{c-2}$. Las ternas $\{u,p,n\}$ y $\{p,n,g\}$ comparten $p$ y $n$. Contradice la compatibilidad. Con $x$, las ternas son $\{u,x,n\}$ y $\{x,n,c\}$. $\square$
- *(b) Con $c\le7$ no hay cuaternas del caso A.* $W_{c-2}$ tiene $c-2$ letras. Sus dos parejas usan cuatro. Por (a), $p$ y $x$ son otras dos. Entonces $c\ge8$. $\square$
- *(c) Si $A_D$ no es vacío, $D$ es viva.* Sea $z\in A_D$ y sea $D-z\to C'$. Leemos $D-z\to C'$ con los rótulos de partida. Sea $Q$ el prefijo de $D-z$ anterior a $z$ en $D$. Sea $Q'$ un servidor de $Q$ en $C'$. Vale $z<m$, porque $z\le c-4$: $z$ pesa menos que la letra nueva. El Lema H pone $z$ justo después de $Q$ y de $Q'$. Da $D\to C$. Como $z$ es suelta en $W_{c-2}$, $C$ es una disposición de $W_{c-2}$. $\square$

**Resultados previos que usamos.**

- **Lema H y su Corolario** (Tres pasos con dos parejas, §2; a mano, con revisión por IA). Sea una cadena $D_0\to\cdots\to D_r$. Sea $z$ una letra agregada, más liviana que las letras nuevas. Sea $Q_0$ un prefijo de $D_0$, vacío incluido. Sea $Q_{i+1}$ un servidor de $Q_i$ en $D_{i+1}$. Poner $z$ justo después de cada $Q_i$ da una cadena.
- **Consecuencia V** (El caso cruzado, §5.2; a mano más cómputo, con revisión por IA). Sea $M$ un primer prefijo malo con cima $c$. Supongamos que la cima está en exactamente tres ternas y que $c-1$ cierra exactamente una. Entonces la ventana es de la familia 6, y $c-2$ cierra dos ternas o más. Si cierra dos, sus parejas están separadas. En ese caso, toda pila del prefijo $0,\dots,c-3$ termina en la excepción.
- **(F6) es necesaria** (El caso cruzado, §2; del patrón y de la herencia, con revisión por IA). En la familia 6, una disposición de $W_{c-2}$ que viola (F6) es abierta.

## 2. El Lema A3

**Lema A3 (bajar por una letra; a mano; candidato).** Sea un par con cima $c$. Sea $z\in A_D$, con $z\notin\{p,w,x,y\}$. Quitamos $z$ de $D$ y de las cuatro palabras. Entonces:

1. Queda un par con cima $c-1$: la cuaterna sin $z$, con $D-z$.
2. Si $D-z$ tiene una cadena de tres pasos, $D$ también.

*Prueba del punto 1.*

- La letra $z$ es suelta en las cuatro palabras. En $W_{c-3}$ y en $W_{c-2}$, por la definición de $A_D$. En $W_{c-1}=\{p,n\}$, porque $z\ne p$ y $z<n$. En $W_c$, porque $z\notin\{p,w,x,y\}$ y $z<n$.
- La letra $z$ tampoco es un centro: $z\le c-4$. Entonces $z$ no está en ninguna terna de las cuatro palabras.
- Quitar $z$ no cambia esas ternas. Renumerar conserva el orden de peso. Las palabras siguen compatibles.
- $W_{c-2}-z$ conserva sus dos parejas, separadas. La ventana conserva la forma de la familia 6, con $p>x$ y $p>y$.
- $D-z$ es una disposición de $W_{c-3}-z$, porque $z$ es suelta en $W_{c-3}$.
- La letra $z$ no es $a_1$ ni $b_1$. Toda letra de $D-z$ entre $a_2$ y $b_2$ es una letra de $D$. Su bloque sigue entre los de $a_1$ y $b_1$. Entonces $D-z$ está en la excepción.
- $D-z$ es viva, porque $z\in A_D$. $\square$

*Prueba del punto 2.* Sea $D-z\to C'\to B'\to E'$ la cadena. La leemos con los rótulos de partida. En $D$, el bloque $z$ va justo después de un prefijo $Q_0$ de $D-z$. Puede ser vacío. Las letras nuevas de la cadena son $m$, $n$ y $g$. Las tres pesan más que $z$. El Corolario del Lema H pone $z$ en $C'$, $B'$ y $E'$. Usa un hilo de servidores. Da una cadena $D\to C\to B\to E$. Como $z$ es suelta en $W_{c-2}$, $W_{c-1}$ y $W_c$, son disposiciones de esas palabras. $\square$

*Antecedentes.* La prueba del Lema C (el caso cruzado, §4.1) quita letras de la misma forma. Ahí no hace falta que $D-z$ sea viva: el Lema C cubre toda $D$. En el caso A hay $D$ muertas en la excepción. Una muerta no tiene cadena. Por eso pedimos $z\in A_D$. Tres pasos con dos parejas, §7 (c), ya lo advierte: quitar una letra suelta puede dejar una muerta. [CONTINUAR_22](CONTINUAR_22.md), «Resto del caso cruzado», anuncia este lema sin enunciado.

*Control (registro, parte 2).* El control toma pares bajables. Usa la menor letra $z$ de $A_D$ fuera de $\{p,w,x,y\}$. Comprueba el punto 1. Busca una cadena de $D-z$ con el motor. La sube con un hilo de servidores. En cada paso usa un servidor por (i), si existe. Si no, usa uno por (ii). Verifica la cadena subida con la transición literal.

| $c$ | pares bajables | probados | uno de cada | subidos y verificados | procesador |
|---|---|---|---|---|---|
| 9 | 44 240 | 44 240 | 1 | 44 240 | 0,1 s |
| 10 | 7 265 868 | 7 265 868 | 1 | 7 265 868 | 28,3 s |
| 11 | 547 983 430 | 547 984 | 1000 | 547 984 | 8,2 s |

- Ningún caso falla. Valen 0 `instancia_invalida`, `sin_cadena_con_c-1`, `hilo_roto` y `fallas`.
- Con $c=9$ y $c=10$ controla todos los pares bajables. Con $c=11$ toma uno de cada 1000, en el orden del recorrido.
- El registro titula la parte 2 «Prueba por computo del Lema A3». Ahí «prueba» quiere decir ensayo. Es un control de casos finitos. No prueba el lema para todo $c$.
- La revisión rehízo este control con su transición literal, sin fallas. Lo hizo completo con $c=9$ y 10, y en una muestra con $c=11$.

Es un control del enunciado. La Consecuencia A4 no lo usa.

## 3. La Consecuencia A4

**Consecuencia A4 (asistida por cómputo; $c\le12$).**

1. Sea $c\le12$. Todo par con cima $c$ tiene una cadena de tres pasos.
2. Sea $M$ un primer prefijo malo con cima $c\le12$. Supongamos que la cima está en exactamente tres ternas y que $c-1$ cierra exactamente una. Entonces $c-2$ cierra tres ternas o más.

*Prueba del punto 1.* Por inducción en $c$. Con $c\le7$ no hay pares, por el hecho (b). Sea $8\le c\le12$, y supongamos el punto 1 con $c-1$. Sea un par con cima $c$. Hay tres casos.

- *Par bajable.* Sea $z\in A_D$ fuera de $\{p,w,x,y\}$. El Lema A3, punto 1, da un par con cima $c-1$. Por la hipótesis, $D-z$ tiene cadena de tres pasos. El Lema A3, punto 2, da una cadena de $D$.
- *Par no bajable, con una continuación $C$ que viola (F6).* Entonces $C$ es abierta. Hay una cadena $C\to B\to E$. Con $D\to C$, es una cadena de tres pasos.
- *Par no bajable, con toda continuación en la forma (F6).* El control recorre las continuaciones $C$ de $D$. Busca una con cadena $C\to B\to E$. La halla en todos los pares. Verifica cada $C\to B\to E$ con la transición literal.

El registro, parte 1, recorre todos los pares con $c$ de 8 a 12 (§4.1). Los reparte en esos tres casos. No halla excepciones de tres pasos. $\square$

*Verificación literal.* La parte 1 verifica cada $C\to B\to E$ con la transición literal. No verifica así $D\to C$. Cada $C$ sale del recorrido de continuaciones, con poda por prefijos. La revisión verificó $D\to C$ con su transición literal, sin fallas. Lo hizo en las búsquedas completas con $c\le12$. También en las continuaciones de (F6) con $c\le10$.

*Fuera de la excepción.* El Lema C, caso 3, del caso cruzado cubre toda $D$ fuera de la excepción. Con el punto 1: el caso A no tiene excepciones de tres pasos con $c\le12$.

*Antecedente del punto 1.* El caso cruzado, §4.2, da un dato completo con $c\le10$. Con una o dos parejas en $W_{c-2}$ no halla excepciones de tres pasos. Lo nuevo acá son $c=11$ y $c=12$. También es nueva la reducción por el Lema A3. [CONTINUAR_22](CONTINUAR_22.md), «Resto del caso cruzado», anunció estos datos sin control. Esta nota da el control y el lema escrito.

*Prueba del punto 2.* Supongamos que $c-2$ cierra exactamente dos ternas. Por la Consecuencia V, la ventana es de la familia 6. Las dos parejas de $W_{c-2}$ están separadas. Las palabras de $M$ son compatibles, porque $M$ es un sistema de ternas. Entonces $W_{c-3},\dots,W_c$ es una cuaterna del caso A.

El prefijo $0,\dots,c-2$ es bueno, porque $M$ es un primer prefijo malo. Sea $D_1\to\cdots\to D_{c-2}$ una pila suya. Entonces $D_1\to\cdots\to D_{c-3}$ es una pila del prefijo $0,\dots,c-3$. Sea $D=D_{c-3}$. Por la Consecuencia V, $D$ está en la excepción. Es viva, porque $D\to D_{c-2}$. Por el punto 1, $D$ tiene una cadena $D\to C\to B\to E$. Entonces $D_1\to\cdots\to D_{c-3}\to C\to B\to E$ es una pila de $M$. Es una contradicción. $\square$

*Lectura.* Sea $M$ como en el punto 2. Por el punto 2, $W_{c-2}$ tiene tres parejas o más: es el caso B. Eso pide $c\ge10$: tres parejas, más $p$ y $x$ sueltas por el hecho (a). Con $c=10$, el caso cruzado, §6, descarta todo el caso cruzado. Usa la lista de Once puntos, §3, que depende de un solo programa. La revisión de Once puntos la comparó por muestras. Nadie rehízo la lista completa (§7). Quedan el caso B con $c\ge11$ y el caso A con $c\ge13$.

*Antecedente.* La prueba del punto 2 repite la del punto 2 de la Consecuencia V. Ahí el Lema C da la cadena. Acá la da el punto 1, que pide una $D$ viva.

## 4. El recorrido

### 4.1. Qué hace el control

El registro, parte 1, hace esto para cada $c$ de 8 a 12.

1. Recorre toda $W_{c-2}$ en las letras $0,\dots,m$ con exactamente dos parejas, separadas.
2. Recorre toda ventana de la familia 6 con $p$ y $x$ sueltas en $W_{c-2}$.
3. Recorre toda $W_{c-3}$ en las letras $0,\dots,m-1$ compatible con $W_{c-2}$. Se queda con las ventanas compatibles con ella.
4. Genera solo las $D$ de la excepción. Pone los bloques en tres tramos: antes del primero de los bloques de $a_1$ y $b_1$, entre los dos, y después.
5. Calcula $A_D$. Para cada $z$ decide si $D-z$ es viva, con una programación dinámica sobre prefijos.
6. Decide si $D$ es viva. Si $A_D$ no es vacío, lo es por el hecho (c). Si no, lo decide con la misma programación dinámica.
7. Reparte cada par en los tres casos de la prueba de la Consecuencia A4. Una memoria por $W_{c-2}$ guarda las decisiones «$C$ es abierta para $q$».

*Compatibilidad.* Hay una terna $\{s,t,m\}$ por cada pareja $\{s,t\}$ de $W_{c-3}$. Las otras ternas son $\{a_i,b_i,n\}$, $\{p,n,g\}$, $\{x,n,c\}$, $\{y,g,c\}$ y $\{p,w,c\}$. Dos de ellas comparten dos puntos solo en estos casos:

- $W_{c-3}$ y $W_{c-2}$ tienen una pareja común;
- una pareja $\{s,t\}$ de $W_{c-3}$ tiene una letra emparejada con $m$ en $W_{c-2}$;
- $\{p,w\}$ es una pareja de $W_{c-3}$;
- $m$ es $p$ o $w$, y la otra letra está en una pareja de $W_{c-3}$;
- $p$ o $x$ está en una pareja de $W_{c-2}$.

El control descarta justo esos casos. Entonces recorre toda cuaterna del caso A.

El motor de cadenas es el del control publicado (§8). Busca $B$ y $E$ juntas, con poda por prefijos. El control verifica cada $C\to B\to E$ hallada con la transición literal. No verifica así $D\to C$ (§3, «Verificación literal»).

### 4.2. Cifras

Registro, parte 1. Primero, las palabras y las $D$ de la excepción. La columna $W_{c-2}$ cuenta las palabras con alguna ventana. La columna $W_{c-3}$ cuenta las palabras compatibles con alguna ventana. Cuenta cada una por cada $W_{c-2}$.

| $c$ | $W_{c-2}$ | $W_{c-3}$ | $D$ en la excepción | muertas | vivas |
|---|---|---|---|---|---|
| 8 | 14 | 157 | 696 | 376 | 320 |
| 9 | 35 | 1300 | 13 572 | 5244 | 8328 |
| 10 | 70 | 8750 | 242 184 | 65 674 | 176 510 |
| 11 | 126 | 55 076 | 4 505 568 | 848 636 | 3 656 932 |
| 12 | 210 | 332 724 | 88 013 448 | 11 454 020 | 76 559 428 |

Después, los pares y los tres casos de la prueba de la Consecuencia A4:

| $c$ | pares | bajables | no bajables | por (F6) | búsquedas completas | excepciones de tres pasos | procesador |
|---|---|---|---|---|---|---|---|
| 8 | 1632 | 0 | 1632 | 1496 | 136 | 0 | 0,0 s |
| 9 | 215 514 | 44 240 | 171 274 | 165 456 | 5818 | 0 | 0,2 s |
| 10 | 14 887 640 | 7 265 868 | 7 621 772 | 7 507 000 | 114 772 | 0 | 0,6 s |
| 11 | 760 674 642 | 547 983 430 | 212 691 212 | 211 408 988 | 1 282 224 | 0 | 16,2 s |
| 12 | 33 121 294 842 | 28 423 112 810 | 4 698 182 032 | 4 689 356 132 | 8 825 900 | 0 | 678,2 s |

En cada fila, los no bajables son los decididos por (F6) más las búsquedas completas.

Las búsquedas completas piden decisiones de dos pasos: «$C$ es abierta para $q$». La memoria responde las repetidas.

| $c$ | decisiones | abiertas | respuestas de la memoria | cadenas halladas | fallidas en la verificación |
|---|---|---|---|---|---|
| 8 | 54 | 54 | 82 | 1550 | 0 |
| 9 | 1210 | 1210 | 4608 | 166 666 | 0 |
| 10 | 11 176 | 11 168 | 103 676 | 86 238 | 0 |
| 11 | 73 115 | 73 075 | 1 210 197 | 94 216 | 0 |
| 12 | 356 837 | 356 763 | 8 473 767 | 403 657 | 0 |

*Lectura.*

- Las muertas no piden cadena. Una $D$ viva da un par por cada ventana compatible.
- Una búsqueda completa recorre continuaciones $C$ hasta hallar una abierta. Por eso hay decisiones cerradas, con $c\ge10$.
- Cada cadena hallada es una $C\to B\to E$. Son las de las decisiones abiertas más las del control de (F6). El control verifica cada una con la transición literal.
- El reparto entre decisiones y memoria depende del orden de búsqueda. La revisión halló otro reparto, con las mismas sumas y las mismas cerradas.
- El total del registro es 752 329 cadenas, sin fallas. Suma las de la tabla y las dos del `detalle` de $c=8$.

*Validación con datos publicados.*

- Con $c=8$, 9 y 10, las muertas coinciden con el [registro del caso cruzado](caso_cruzado.log). Es su parte 7, columna `sin_continuacion`, con `t=2`.
- Esa parte mira toda $W_{c-2}$ con dos parejas, separadas o no. Mira toda $D$, en la excepción o no.
- La coincidencia es la esperada. Por el Lema P, fuera de la excepción toda $D$ tiene continuación. Lo dan sus puntos 1 y 2.
- Con $c=10$ coinciden además las $D$ en la excepción, las vivas y las muertas. Once puntos, §7, da las tres cifras en el control del Lema P. Ahí la palabra con dos parejas es $W_8$, como acá.
- La revisión explica esta última coincidencia. Con $c=10$, toda $W_{c-3}$ compatible con $W_{c-2}$ tiene alguna ventana compatible.

*Control de (F6).* El segundo caso de la prueba de la Consecuencia A4 usa (F6). El control lo ensaya en una muestra. Toma uno de cada $s$ pares decididos por (F6), en el orden del recorrido. Busca la cadena de la continuación que lo decidió (registro, parte 1, `control_de_F6`):

| $c$ | uno de cada $s$ | probados | abiertos |
|---|---|---|---|
| 8 | 1 | 1496 | 1496 |
| 9 | 1 | 165 456 | 165 456 |
| 10 | 100 | 75 070 | 75 070 |
| 11 | 10 000 | 21 141 | 21 141 |
| 12 | 100 000 | 46 894 | 46 894 |

Todas las continuaciones probadas son abiertas. Con $c=8$ y $c=9$, el control prueba todas.

### 4.3. Tiempos y el caso $c=13$

Tiempo por tarea (registro, parte 1, `tiempos_de_reloj_s` y `procesador_s`):

| tarea | $c=11$ | $c=12$ |
|---|---|---|
| $A_D$ y vida | 3,0 s | 113,5 s |
| reparto en los tres casos | 0,9 s | 33,9 s |
| (F6) | 7,0 s | 375,5 s |
| búsquedas completas | 4,9 s | 151,5 s |
| de ellas, decisiones de dos pasos | 1,2 s | 25,8 s |
| control de (F6) | 0,1 s | 0,4 s |
| total, de procesador | 16,2 s | 678,2 s |

- Los tiempos por tarea son de reloj. El total es de procesador.
- El procesador creció unas 42 veces de $c=11$ a $c=12$. El registro da 42,0 con los tiempos sin redondear (`cociente_de_procesador_c12_sobre_c11`). Con la tabla redondeada da 41,9.
- Con ese factor, $c=13$ pediría unas 8 horas de procesador: $678{,}2\text{ s}\times42\approx28\,500$ s. No lo corrimos.
- De $c=10$ a $c=11$, el factor fue de unas 27 veces. El factor creció: las 8 horas pueden quedar cortas.
- (F6) usa más de la mitad del reloj con $c=12$. Las decisiones de dos pasos usan 25,8 s.
- Los tiempos de [CONTINUAR_22](CONTINUAR_22.md) son de una corrida anterior.

## 5. Intentos fallidos

### 5.1. Bajar por cualquier letra genérica

*La idea.* Quitar de un par una letra genérica, suelta también en $W_{c-3}$. La excepción se conserva, y la cadena sube como en el Lema A3.

*Falla.* $D-z$ puede quedar muerta. Hay pares no bajables con una letra $z\le c-4$ suelta en las cuatro palabras. Registro, parte 1, `no_bajables_con_letra_generica`:

| $c$ | no bajables | con una letra genérica suelta en $W_{c-3}$ |
|---|---|---|
| 8 | 1632 | 0 |
| 9 | 171 274 | 1344 |
| 10 | 7 621 772 | 165 416 |
| 11 | 212 691 212 | 5 482 916 |
| 12 | 4 698 182 032 | 83 271 742 |

*Ejemplo con $c=9$.* Sean $W_{c-2}=\{0,1\}\{2,3\}$, $W_{c-3}=\{0,4\}$, $q=(6,1,4,0)$ y $D=1\,2\,3\,[0\,4]\,5$. La letra 5 es suelta en las cuatro palabras. $D$ es viva, y $D-5$ es muerta. El par no es bajable.

*Antecedente.* Tres pasos con dos parejas, §7 (c), muestra lo mismo en un paso suelto. Acá pasa dentro del caso A.

### 5.2. Bajar siempre

*La idea.* Con $c$ grande, todo par sería bajable. El Lema A3 daría entonces una base finita.

*Falla.* Con $c\le12$ no vale. No sabemos qué pasa con $c$ grande. Con todo $c$ de 8 a 12 hay $D$ vivas con $A_D$ vacío. Ningún par suyo es bajable. Cantidad de $D$ vivas según $|A_D|$ (registro, parte 1, `vivas_por_|A_D|`):

| $c$ | $\lvert A_D\rvert=0$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| 8 | 136 | 184 | — | — | — | — |
| 9 | 1568 | 3808 | 2952 | — | — | — |
| 10 | 14 248 | 51 024 | 73 222 | 38 016 | — | — |
| 11 | 134 140 | 590 910 | 1 163 012 | 1 275 134 | 493 736 | — |
| 12 | 1 346 594 | 6 879 976 | 16 647 274 | 23 430 772 | 21 604 372 | 6 650 440 |

La fracción con $A_D$ vacío baja con $c$. No se anula con $c\le12$.

- Ejemplo con $c=9$: $W_{c-2}=\{0,1\}\{2,3\}$, $W_{c-3}=\{0,4\}$ y $D=1\,2\,3\,[0\,4]\,5$. Es la $D$ del §5.1.
- Ejemplo con $c=12$: $W_{c-2}=\{0,1\}\{2,3\}$, $W_{c-3}=\{4,5\}\{6,7\}$ y $D=[4\,5]\,0\,2\,3\,1\,[6\,7]\,8$.

### 5.3. Decidir todo con (F6)

*La idea.* Todo par no bajable tendría una continuación que viola (F6). Entonces no haría falta buscar cadenas.

*Falla.* Hay búsquedas completas con todo $c$ (tabla del §4.2). *Ejemplo con $c=8$* (registro, parte 1, `detalle`). Sean $W_{c-2}=\{0,1\}\{4,5\}$, $W_{c-3}=\{0,2\}$ y $q=(3,0,2,1)$. Entonces $W_7=\{3,6\}$ y $W_8=\{0,3\}\{1,7\}\{2,6\}$. Sea $D=1\,4\,[0\,2]\,3$. Está en la excepción.

- $D$ tiene dos continuaciones: $[0\,1]\,2\,[4\,5]\,3$ y $2\,[0\,1]\,[4\,5]\,3$.
- Las dos cumplen (F6): $p=3$ va después de $w=0$, $x=2$ e $y=1$.
- Las dos son abiertas. Para las dos, el registro da $B=0\,1\,2\,[3\,6]\,4\,5$ y $E=[0\,3]\,4\,[1\,7]\,[2\,6]\,5$.

*Lectura.* Una prueba a mano tendría que escribir cadenas $C\to B\to E$ enteras en estos pares. No hallamos una receta general.

### 5.4. El método de un paso

*La idea.* Acelerar las decisiones «$C$ es abierta para $q$». El [anclaje general](ANCLAJE_GENERAL.md), §6, decide así familias de listas.

*Por qué no se aplica tal cual.* Ese método decide listas: disposiciones de $W_{c-2}$ sin bloques de dos letras (su §1). Su Corolario de las pesadas juntas (§5) pide además una sola pareja en $W_{c-1}$. En el caso A vale lo segundo, con la pareja $\{p,n\}$. Falla lo primero: $C$ tiene las dos parejas de $W_{c-2}$.

*Una versión por definición.* Recorre las continuaciones $B$ de $C$, con poda por prefijos. Decide si cada $B$ es viva, con una programación dinámica de un paso. $C$ es abierta si alguna $B$ es viva. No usa lemas.

*Resultado (registro, parte 3).* La parte 3 toma las decisiones de la parte 1 con $c\le11$. Decide cada una con el motor y con el método de un paso. Los tiempos son de reloj.

| $c$ | decisiones | abiertas | distintas | $B$ probadas | reloj del motor | reloj de un paso |
|---|---|---|---|---|---|---|
| 8 | 54 | 54 | 0 | 308 | 0,00 s | 0,00 s |
| 9 | 1210 | 1210 | 0 | 20 506 | 0,00 s | 0,00 s |
| 10 | 11 176 | 11 168 | 0 | 747 531 | 0,04 s | 0,29 s |
| 11 | 73 115 | 73 075 | 0 | 27 949 231 | 1,17 s | 23,20 s |

- Los dos métodos coinciden en todas las decisiones.
- El método de un paso es más lento: unas 20 veces con $c=11$.
- Con $c=12$, las decisiones usan 25,8 s de reloj en la parte 1 (§4.3). Un método más rápido para ellas cambia poco el costo de $c=13$.

## 6. Qué no dice

- No descarta el caso A con $c\ge13$. El recorrido pediría unas 8 horas o más (§4.3).
- No trata el caso B. Con $c=10$ lo descarta el caso cruzado, §6, por la lista de Once puntos. Esa lista sale de un solo programa (§7). Con $c\ge11$ está abierto.
- No da una prueba a mano de un subcaso entero del caso A. Hay pruebas a mano de los hechos (a) a (c) y del Lema A3. También del punto 2 de la Consecuencia A4.
- No trata dos parejas o más en $W_{c-1}$.
- No usa la Hipótesis U.
- No prueba la cima llena, M0, T3-D, la conjetura de Stanley ni la Conjetura A.
- La revisión no auditó el programa. Rehízo sus cifras con un programa propio. No rehízo la parte 3 ni los tiempos.

## 7. Dependencias

| resultado | dónde se usa | estado |
|---|---|---|
| Definición de primer prefijo malo (Diez puntos, §1) | Consecuencia A4, punto 2 | definición |
| Lema H y su Corolario (Tres pasos con dos parejas, §2) | hecho (c), Lema A3 | a mano, con revisión por IA |
| (F6) es necesaria (el caso cruzado, §2) | Consecuencia A4, punto 1 | patrón por cómputo y herencia a mano, con revisión por IA |
| Consecuencia V (el caso cruzado, §5.2) | Consecuencia A4, punto 2 | a mano más cómputo, con revisión por IA; sus dependencias están en el caso cruzado, §8 |
| Lema C, caso 3 (el caso cruzado, §4.1) | «Fuera de la excepción» (§3) | reducción a mano, base por cómputo, con revisión por IA |
| Hechos (a), (b) y (c) | Lema A3, Consecuencia A4, control | a mano, candidatos, con revisión por IA |
| Lema A3 | Consecuencia A4, punto 1 | a mano, candidato, con revisión por IA |
| Recorrido (registro, parte 1) | Consecuencia A4, punto 1 | cómputo; la revisión lo rehízo con un programa propio |
| Otros datos de los §§4 y 5 | ningún enunciado los usa | cómputo; la revisión rehízo los §§4.2 a 5.3, no la parte 3 ni los tiempos |
| Datos del caso cruzado, §4.2, y de Once puntos, §7 | antecedente y validación (§§3 y 4.2) | cómputo publicado |
| Contexto de 11 puntos (el caso cruzado, §6; Once puntos, §3) | «Lectura» del §3, Resumen y §6: el caso B con $c=10$ | cómputo de un solo programa. La revisión de Once puntos lo comparó por muestras. Nadie rehízo la lista completa. La revisión del caso cruzado no lo cubrió |

La excepción del Lema P se usa como definición. Ninguna prueba usa el Lema P.

## 8. Programas

- [control_caso_a.cpp](control_caso_a.cpp). Da todas las cifras de esta nota, salvo las citadas de otras notas.
- Compilar: `c++ -O2 -std=c++17 -o control_caso_a control_caso_a.cpp`.
- Correr todo: `./control_caso_a`. Con un argumento entre 8 y 12, corre hasta ese $c$. Por ejemplo, `./control_caso_a 11` no hace $c=12$.
- [caso_a.log](caso_a.log). Es la salida de la corrida completa. Usó 756,5 s de procesador, en una Mac con otros cómputos en paralelo.
- Las cuentas no dependen de la corrida. Los tiempos sí.

Partes del registro:

- *Parte 1.* El recorrido, con $c$ de 8 a 12. Por cada $c$ da las cuentas y $|A_D|$. Da también el control de (F6), las cadenas, los tiempos y ejemplos. Con $c=8$ da el `detalle` del §5.3.
- *Parte 2.* El control del Lema A3.
- *Parte 3.* El método de un paso contra el motor.

Varias piezas son copia de [control_caso_cruzado.cpp](control_caso_cruzado.cpp): el orden de Gale, el motor de cadenas y la transición literal. También (F6) y el recorrido de continuaciones. Solo cambian los comentarios.
