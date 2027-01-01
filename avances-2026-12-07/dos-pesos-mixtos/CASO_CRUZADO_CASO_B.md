# El caso B del caso cruzado

*24 de diciembre de 2026. Claude Opus 5.5 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general. Tiene [revisión independiente](REVISION_CASO_CRUZADO_CASO_B.md) por IA. Sus hallazgos están aplicados.*

Modelo: orden por peso puro y pila de un lado. No trata pesos generales ni rectas largas.

Esta nota sigue a [El caso A del caso cruzado](CASO_CRUZADO_CASO_A.md). La citamos como «el caso A». Citamos [El caso cruzado de la cima en tres ternas](CASO_CRUZADO_TRES_TERNAS.md) como «el caso cruzado». Citamos la [revisión independiente](REVISION_CASO_CRUZADO_CASO_B.md) de esta nota como «la revisión».

## Alcance

- Trata el caso B: $W_{c-2}$ tiene tres parejas o más. Es el caso que deja el caso A, §3.
- Lo descarta con $c\le11$, con asistencia de cómputo. Junto con el caso A, da la Consecuencia C11.
- No lo descarta con $c\ge12$. Con $c=12$ muestra un límite del método.
- Toda cifra sale del [registro](caso_b.log), salvo las citadas de otras notas y de la revisión. Citamos el registro como «registro, parte $k$».
- El programa del registro es [control_caso_b.cpp](control_caso_b.cpp). Es determinista.
- *Antecedente.* [CONTINUAR_22](CONTINUAR_22.md) anunció estos resultados como exploración, sin control público. Están en sus secciones «Resto del caso cruzado» y «Caso B del caso cruzado». Anunció:
  - los dos lemas del §4 y el límite del §5;
  - la vía con $c=10$ y el recorrido con $c=11$;
  - la conclusión de la Consecuencia C11;
  - 3480 $D'$ atrapadas en el 30 % recorrido con $c=12$ y cuatro parejas.
- *Lo nuevo.* Esta nota da pruebas candidatas, con control por cómputo y revisión por IA. No rehace la cifra 3480. Escribe a mano las pruebas de los lemas. El registro da el control por cómputo. La revisión controló cada prueba y rehízo las cuentas con un programa propio.

## Resumen

Estados. «A mano» es una prueba escrita y candidata. Tiene revisión por IA, no humana. «Asistido por cómputo» junta pruebas a mano con un recorrido completo de casos finitos. Lleva su alcance exacto. «Dato» es una cuenta sin enunciado general.

| resultado | estado | control |
|---|---|---|
| Lema de la pila (§2) | a mano; candidato | — |
| Lema de generación (§3) | a mano; candidato | registro, parte 1: validación completa en las clases $(9,2)$ y $(10,3)$; muestra en $(11,3)$. La revisión tomó otra muestra |
| Lema BE (§4) | a mano; candidato | registro, parte 2: completo con $c=11$. La revisión lo rehízo |
| Lema BA, Observación del hilo y Consecuencia BA′ (§4) | a mano; candidatos | BA y BA′: en los casos recorridos no hay dónde medirlos. La Observación del hilo puede tener casos con $c=11$: no se midieron. La clase $(12,3)$ no se corrió |
| Observación de la familia sin genéricas (§5) | a mano | registro, parte 2 |
| Recorrido del caso B con $c=10$ y $c=11$ (§6) | asistido por cómputo; completo | registro, parte 2. La revisión lo rehízo con un programa propio |
| Consecuencia C11 (§7) | asistida por cómputo; candidata; $c\le11$ | usa el registro, parte 2, y el caso A |
| $D'$ atascadas con $c=12$ y cuatro parejas (§8) | dato | registro, parte 4. La revisión decidió sin motor las 24 cerradas del par |
| $p=m$ en toda excepción medida (§6) | dato | registro, partes 2 y 4 |
| Cuatro intentos fallidos (§9) | contraejemplos por cómputo, con $c=10$ | registro, parte 3. La revisión los rehízo |
| Caso B con $c\ge12$ | abierto | — |

En pocas palabras:

- Sea $M$ un primer prefijo malo con cima $c\le11$. Supongamos que la cima está en exactamente tres ternas. Entonces $c-1$ no cierra exactamente una. Es la Consecuencia C11. Está asistida por cómputo y es candidata. Usa dos lemas a mano, candidatos: el de la pila y el de generación.
- Con $c=10$ da otra vía. No usa la lista de [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md).
- [CONTINUAR_22](CONTINUAR_22.md) anunció la C11 y esa vía como exploración, sin control público. Esta nota da pruebas candidatas, con control por cómputo y revisión por IA.
- El Lema BE baja una excepción de tres pasos por una letra genérica. Con $c=10$ no hay genéricas. Ahí el lema no baja nada.
- Con $c=12$ y cuatro parejas hay $D'$ atascadas. El Lema de la pila no alcanza ahí.

## 1. Marco

Los nombres de los enunciados nuevos valen dentro de esta nota. Escribimos $m=c-3$, $n=c-2$ y $g=c-1$, como el caso cruzado.

**Definiciones citadas.**

- *Sistema, palabra, pareja, suelta, bloque, disposición, prefijo, pila de un lado, primer prefijo malo.* [Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md), §1. $W_k$ tiene las letras $0,\dots,k-1$. Una pila de un sistema con cima $c$ es $D_1\to\cdots\to D_c$. Cada $D_k$ es una disposición de $W_k$.
- *Orden de Gale, servir y transición.* [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §1. Contamos el prefijo vacío y el total.
- *Continuación.* [Paso por clases](PASO_POR_CLASES.md), §1. Si $D\to C$, $C$ es una continuación de $D$.
- *Viva y muerta.* Tres pasos con dos parejas, §7 (c). Una disposición es viva si tiene alguna continuación. Si no, es muerta.
- *Letra genérica.* [Esqueleto](CRITERIO_DEL_ESQUELETO.md), §1. Es una letra $z\le c-3$ suelta en $W_{c-2}$, $W_{c-1}$ y $W_c$.
- *Compatibles, cerrada y abierta.* El caso cruzado, §1. Una disposición $C$ de $W_{c-2}$ es cerrada si no tiene cadena $C\to B\to E$. Si tiene, es abierta.
- *Familia 6 y ventana.* El caso cruzado, §2. $W_{c-1}=\{p,n\}$ y $W_c=\{x,n\}\{y,g\}\{p,w\}$, con $p>x$ y $p>y$. Anotamos la ventana $q=(p,w,x,y)$, como el caso A.
- *Cadena de tres pasos y excepción de tres pasos.* El caso cruzado, §4. Una cadena de tres pasos es $D\to C\to B\to E$, con $D$ de $W_{c-3}$. Una excepción de tres pasos es una $D$ viva sin cadena de tres pasos.
- *Caso B, quitar una letra y $A_D$.* El caso A, §1. En el caso B, la ventana es de la familia 6. $W_{c-2}$ tiene tres parejas o más. Al quitar una letra, renumeramos sin cambiar el orden.

**Definiciones de esta nota.**

- *Predecesor.* Si $D\to C$, llamamos a $D$ un predecesor de $C$.
- *Excepción.* En esta nota abrevia «excepción de tres pasos». No usamos la excepción del Lema P.
- *Cuaterna del caso B, con cima $c$ y $t$ parejas.* Son $W_{c-3}$, $W_{c-2}$, $W_{c-1}$ y $W_c$, compatibles dos a dos. La ventana es de la familia 6. $W_{c-2}$ tiene $t\ge3$ parejas. Una *cuaterna con $W_{c-4}$* agrega una palabra $W_{c-4}$ compatible con las otras cuatro.
- *Par $(W_{c-2},q)$.* Una palabra $W_{c-2}$ con una ventana $q$ de la familia 6, compatibles.
- *Clase $(c,t)$.* Las disposiciones cerradas de todo par $(W_{c-2},q)$ con cima $c$ y $t$ parejas en $W_{c-2}$.
- *Genérica de $D$.* Sea $D$ una disposición de $W_{c-3}$. Es una letra genérica $z\le c-4$, suelta en $W_{c-3}$, con $D-z$ viva. Son las letras de $A_D$ fuera de la ventana.
- *Reducible.* Una excepción es reducible si tiene una genérica de $D$. Si no, es irreducible.
- *$D'$ atascada.* Sea $D'$ una disposición de $W_{c-4}$. Es atascada si cumple dos cosas. Tiene una cadena $D'\to D\to C$, con $D$ de $W_{c-3}$ y $C$ de $W_{c-2}$. Ninguna continuación suya tiene cadena de tres pasos.
- *Genérica de $D'$.* Es una letra genérica $z\le c-5$, suelta en $W_{c-4}$ y en $W_{c-3}$.
- *Familia sin genéricas.* $c$ es par, y $W_{c-2}$ tiene $(c-4)/2$ parejas.

**Aviso de homónimos.**

- *Atrapada.* CONTINUAR_22, «Caso B del caso cruzado», llama *atrapada* a la $D'$ atascada. [Tres pasos en el tipo L](TRES_PASOS_TIPO_L.md), §3, usa *atrapada* con otro sentido. Ahí es una $D^*$ sin continuación con salida. Por eso esta nota dice «atascada».
- *Nombres de los lemas.* La exploración que anunció CONTINUAR_22 usó otros nombres. El Lema BE era «Lema B3». El Lema BA era «Lema B4». El Lema de generación era «Lema G». CONTINUAR_22 no usa esos nombres. Dos ya estaban en uso. [Cono](CONO.md) tiene un «Lema B3» sobre bloques genéricos. Muchas notas tienen un «Lema G».
- *Predecesor.* En [Testigos entre los predecesores por peso](DOS_PREDECESORES.md), un *predecesor* es un punto anterior por peso. Otras notas siguen ese uso. Acá un predecesor es una disposición.
- *Irreducible.* [Tres pasos con una pareja abajo](TRES_PASOS_UNA_PAREJA.md), §3, llama *irreducible* a un caso sin letras genéricas. Tres pasos con dos parejas, §3, y el caso cruzado, §1, siguen ese uso. Acá «irreducible» califica una excepción: no tiene genérica de $D$. Una excepción irreducible puede estar en un caso con letras genéricas (§5). La familia sin genéricas da casos irreducibles en el otro sentido.
- *Caso B.* En [Inducción](INDUCCION.md), [Franja](FRANJA.md), [Pareja liviana](PAREJA_LIVIANA.md) y otras notas, «caso B» es un rótulo local. Acá es el caso B del caso A, §1.
- *C11.* El nombre recuerda a la Proposición C10 de Diez puntos. Son enunciados distintos. Ahí 10 cuenta puntos. Acá 11 es la cota de la cima.
- El par $(W_{c-2},q)$ no es el par del caso A, §1.
- La cuaterna del caso B no es la cuaterna compatible de Diez puntos, §2. Sigue la cuaterna del caso A, §1.

**Resultados previos que usamos.**

- **Hecho (a)** (el caso A, §1; a mano, con revisión por IA). En la familia 6, con palabras compatibles, $p$ y $x$ son sueltas en $W_{c-2}$.
- **Corolario del Lema H** (Tres pasos con dos parejas, §2; a mano, con revisión por IA). Sea una cadena $D_0\to\cdots\to D_r$. Sea $z$ una letra agregada, más liviana que las letras nuevas. Sea $Q_0$ un prefijo de $D_0$. Sea $Q_{i+1}$ un servidor de $Q_i$ en $D_{i+1}$. Poner $z$ justo después de cada $Q_i$ da una cadena.
- **Lema H′** (misma sección; a mano, con revisión por IA). Sea $D^+\to E^+$ una transición. Sea $z$ suelta en las dos. Sean $Q$ y $Q'$ sus prefijos anteriores a $z$. Si $Q'$ sirve a $Q$, quitar $z$ da una transición.
- **Herencia** (el caso cruzado, §1; a mano, con revisión por IA). Sea $C$ cerrada. Partir una pareja de $C$ deja una cerrada. Quitar una genérica deja una cerrada.
- **Consecuencia V, punto 1** (el caso cruzado, §5.2; a mano más cómputo, con revisión por IA). Sea $M$ un primer prefijo malo con cima $c$. Supongamos que la cima está en exactamente tres ternas y que $c-1$ cierra exactamente una. Entonces la ventana es de la familia 6.
- **Consecuencia A4, punto 2** (el caso A, §3; asistida por cómputo, con revisión por IA). Con las hipótesis anteriores y $c\le12$, el punto $c-2$ cierra tres ternas o más.

## 2. El Lema de la pila

**Lema de la pila (a mano; candidato).** Sea $M$ un primer prefijo malo con cima $c\ge5$. Sea $D_1\to\cdots\to D_{c-2}$ una pila del prefijo $0,\dots,c-2$. Entonces $D'=D_{c-4}$ es atascada en las palabras de $M$. Además, $D_{c-3}$ es una excepción.

*Prueba.* El prefijo $0,\dots,c-2$ es bueno, porque $M$ es un primer prefijo malo. Entonces la pila existe. $D'\to D_{c-3}\to D_{c-2}$ es una cadena de dos pasos. Supongamos que una continuación $\tilde D$ de $D'$ tiene una cadena $\tilde D\to C\to B\to E$. Entonces $D_1\to\cdots\to D_{c-4}\to\tilde D\to C\to B\to E$ es una pila de $M$. Contradice que $M$ es malo. Entonces $D'$ es atascada.

$D_{c-3}$ es una continuación de $D'$. Entonces no tiene cadena de tres pasos. Es viva, porque $D_{c-3}\to D_{c-2}$. Entonces es una excepción. $\square$

*Antecedente.* La prueba del punto 2 de la Consecuencia A4 usa la misma pila. Ahí se detiene en $D_{c-3}$. Acá bajamos un paso más.

**Observación (a mano).** Sea $D'$ atascada, con la cadena $D'\to D\to C$. Entonces $D$ es una excepción. *Prueba.* $D$ es viva, porque $D\to C$. Es continuación de $D'$: no tiene cadena de tres pasos. $\square$

El control usa la observación. Busca las $D'$ atascadas entre los predecesores de las excepciones.

## 3. El Lema de generación

**Lema de generación (a mano; candidato).** Sea $(W_{c-2},q)$ un par con cima $c\ge9$ y $t$ parejas en $W_{c-2}$. Sea $C$ cerrada. Entonces vale el punto 1 o el 2.

1. $W_{c-2}$ tiene una letra genérica $z$. $C-z$ es cerrada, con cima $c-1$ y $t$ parejas.
2. $W_{c-2}$ tiene una pareja $\{z,z'\}$ sin letras de la ventana. $C$ sin el bloque $[z\,z']$ es cerrada, con cima $c-2$ y $t-1$ parejas.

*Prueba.* Las letras de $W_{c-2}$ son $0,\dots,c-3$. La ventana usa cuatro. Fuera de ella quedan $c-6\ge3$ letras. Por el hecho (a), $p$ y $x$ son sueltas en $W_{c-2}$. Entonces solo $w$ e $y$ pueden tener pareja. Esas parejas tocan a lo sumo dos letras de afuera. Entonces hay una letra $z$ de afuera que no está con $w$ ni con $y$.

- Si $z$ es suelta en $W_{c-2}$, es genérica. Es suelta en $W_{c-1}$ y en $W_c$, porque no está en la ventana. La herencia da el punto 1.
- Si no, $z$ tiene una pareja $z'$, también de afuera. Partimos $[z\,z']$. Queda una cerrada, por la herencia. Ahora $z$ y $z'$ son genéricas. Las quitamos. Queda una cerrada, por la herencia. Es el punto 2. $\square$

*Uso en el control* (registro, parte 1).

- Con $c\le8$, el control decide toda $C$ de todo par con el motor.
- Con $c\ge9$, toda cerrada sale de una de abajo, por el lema. Sale de la clase $(c-1,t)$ al insertar una letra suelta. O sale de la clase $(c-2,t-1)$ al insertar un bloque de dos letras nuevas.
- El control prueba toda inserción, en todo lugar y con todo rótulo.
- Descarta las candidatas que violan la herencia. Toda genérica y todo bloque de afuera deben dejar una cerrada.
- Decide con el motor las que quedan.
- No usa (F6).

*Clases vacías.* Por el hecho (a), un par con $t$ parejas pide $2t+2\le c-2$. Si no, la clase es vacía.

| clase | modo | pares con cerradas | cerradas | candidatas | decisiones |
|---|---|---|---|---|---|
| $(7,1)$ | directa | 74 | 308 | — | 2880 |
| $(8,2)$ | directa | 6 | 24 | — | 8640 |
| $(9,2)$ | generación | 114 | 996 | 32 712 | 21 468 |
| $(10,3)$ | generación | 18 | 144 | 3144 | 216 |
| $(11,3)$ | generación | 432 | 8712 | 205 248 | 11 256 |
| $(12,4)$ | generación | 90 | 2160 | 33 480 | 2160 |

En el modo directo, «decisiones» cuenta toda $C$ de todo par. En la generación, «candidatas» cuenta las inserciones distintas. «Decisiones» cuenta las que pasan la herencia. La clase $(12,4)$ está en la parte 4.

*Validación.* El control decide toda $C$ de los pares, sin el lema. Busca cada cerrada directa en la lista generada.

| clase | pares revisados | disposiciones decididas | cerradas directas | faltan en la lista |
|---|---|---|---|---|
| $(9,2)$ | 4200, todos | 504 000 | 996 | 0 |
| $(10,3)$ | 8400, todos | 1 008 000 | 144 | 0 |
| $(11,3)$ | 2117, uno de cada 50 | 1 524 240 | 80 | 0 |
| $(12,4)$ | uno (§8) | 720 | 24 | 0 |

- Con $(9,2)$ y $(10,3)$ las dos listas son iguales. Tienen la misma cantidad, y no falta ninguna.
- Con $(12,4)$ el par del §8 da 24 cerradas directas. La clase tiene las mismas 24 en ese par.
- Con $c=10$ la lista no depende del lema. Con $c=11$ sí. La muestra de $(11,3)$ es un control parcial.
- La revisión, §3, rehízo las clases de $(7,1)$ a $(12,4)$. Coincide cada cuenta.
- La revisión tomó otra muestra de $(11,3)$, de uno en 50. Revisó 2117 pares y halló 300 cerradas directas. No falta ni sobra ninguna.

## 4. Los Lemas BE y BA

*Antecedente.* CONTINUAR_22, «Caso B del caso cruzado», anunció estos dos lemas como exploración, sin control público. Esta nota escribe sus pruebas. La revisión, §1, las controló línea por línea.

**Lema BE (bajar una excepción; a mano; candidato).** Sea $D$ una excepción en una cuaterna del caso B. Tiene cima $c$ y $t$ parejas. Sea $z$ una genérica de $D$. Quitamos $z$ de $D$ y de las cuatro palabras. Entonces $D-z$ es una excepción en una cuaterna del caso B. Tiene cima $c-1$ y $t$ parejas.

*Prueba de la cuaterna.*

- $z$ es suelta en las cuatro palabras. En $W_{c-3}$ y en $W_{c-2}$, por la definición. En $W_{c-1}$ y en $W_c$, porque es genérica.
- $z$ no es un centro, porque $z\le c-4$. Entonces $z$ no está en ninguna terna de las cuatro palabras.
- Quitar $z$ no cambia las otras ternas. Renumerar conserva el orden de peso. Las palabras siguen compatibles.
- $W_{c-2}-z$ conserva sus $t$ parejas. La ventana conserva la forma de la familia 6.
- $D-z$ es una disposición de $W_{c-3}-z$. Es viva, por la definición.

*Prueba de la excepción.* Supongamos que $D-z$ tiene una cadena $D-z\to C'\to B'\to E'$. La leemos con los rótulos de partida. En $D$, el bloque $z$ va justo después de un prefijo $Q_0$ de $D-z$. Las letras nuevas de la cadena son $m$, $n$ y $g$. Las tres pesan más que $z$. El Corolario del Lema H pone $z$ en $C'$, $B'$ y $E'$. Da una cadena de tres pasos desde $D$. Son disposiciones de las palabras, porque $z$ es suelta en ellas. Contradice que $D$ es excepción. $\square$

*Antecedente.* Es el Lema A3 del caso A, §2, con $t\ge3$. El Lema A3 pide dos parejas separadas. Pide también $D$ en la excepción del Lema P. Esta prueba no usa ninguna de las dos cosas.

*Control* (registro, parte 2, $c=11$, línea `control_Lema_BE`). Hay 9288 excepciones reducibles. Con $c=11$ y $t=3$, cada una tiene una sola genérica. El control la quita. Decide $D-z$ con el motor, con cima 10. Las 9288 son excepciones. Ninguna da otro estado. La revisión rehízo este control con un programa propio, con el mismo resultado.

**Lema BA (bajar una $D'$ atascada; a mano; candidato).** Sea $D'$ atascada en el caso B, con cima $c$ y $t$ parejas. Sea $z$ una genérica de $D'$. Quitamos $z$ de $D'$ y de las cinco palabras. Supongamos que $D'-z$ tiene una cadena $D'-z\to D_1\to C_1$. Entonces $D'-z$ es atascada, con cima $c-1$ y $t$ parejas.

*Prueba.* $z$ es suelta en las cinco palabras. No es un centro, porque $z\le c-5$. Como en el Lema BE, queda una cuaterna con $W_{c-4}$ del caso B. Tiene cima $c-1$ y $t$ parejas. La cadena de dos pasos está en la hipótesis.

Supongamos que una continuación $\tilde D$ de $D'-z$ tiene una cadena $\tilde D\to\tilde C\to\tilde B\to\tilde E$. En $D'$, el bloque $z$ va justo después de un prefijo $Q_0$ de $D'-z$. Las letras nuevas son $m-1$, $m$, $n$ y $g$. Las cuatro pesan más que $z$. El Corolario del Lema H pone $z$ en las cuatro disposiciones. Da una cadena $D'\to\tilde D^+\to\tilde C^+\to\tilde B^+\to\tilde E^+$. Son disposiciones de las palabras, porque $z$ es suelta en ellas. Entonces $\tilde D^+$ es una continuación de $D'$ con cadena de tres pasos. Contradice que $D'$ es atascada. $\square$

**Observación del hilo (a mano).** Sea $z$ una genérica de $D'$. Sea $D'\to D\to C$ una cadena. Sean $Q_0$, $Q_1$ y $Q_2$ los prefijos anteriores a $z$ en $D'$, $D$ y $C$. Supongamos que $Q_1$ sirve a $Q_0$ y que $Q_2$ sirve a $Q_1$. Entonces $D'-z\to D-z\to C-z$.

*Prueba.* $z$ es suelta en $D'$, en $D$ y en $C$. El Lema H′ vale en cada transición. $\square$ Si además $D'$ es atascada, el Lema BA se aplica a $D'$ y $z$.

**Consecuencia BA′ (a mano; candidata).** Supongamos que el caso B con cima $c-1$ y $t$ parejas no tiene $D'$ atascadas. Sea $D'$ atascada con cima $c$ y $t$ parejas. Sea $z$ una genérica de $D'$. Entonces $D'-z$ no tiene cadena de dos pasos. En particular, $z$ no cumple la hipótesis del hilo en ninguna cadena $D'\to D\to C$.

*Prueba.* Es el Lema BA, al revés. $\square$

*Uso con $c=12$ (asistido por cómputo).* Con cima 11, el caso B tiene $t=3$ y ninguna $D'$ atascada (§6). Entonces la hipótesis vale con $c=12$ y $t=3$. La clase $(12,3)$ no se corrió.

*Medición.*

- En los casos recorridos no hay dónde medir el Lema BA.
- Con $c\le11$ no hay $D'$ atascadas (§6). Con $c=12$ y cuatro parejas no hay genéricas (§5).
- La clase $(12,3)$ no se corrió. Ahí $W_{10}$ tiene dos letras sueltas más, que pueden ser genéricas.
- La Consecuencia BA′ predice algo medible en $(12,3)$: $D'-z$ sin cadena de dos pasos.
- Con $c\ge13$ tampoco hay datos.
- La revisión, §3, probó la Observación del hilo en 493 cadenas chicas al azar. No halló fallas.

## 5. La familia sin genéricas

**Observación (a mano).** En la familia sin genéricas, $W_{c-2}$ no tiene letras genéricas. Entonces ninguna excepción es reducible, y ninguna $D'$ tiene genéricas. Los Lemas BE y BA no se aplican.

*Prueba.* $W_{c-2}$ tiene $c-2$ letras. Sus parejas usan $c-4$. Quedan dos sueltas. Por el hecho (a), son $p$ y $x$. Las dos están en la ventana. $\square$

*Antecedente.* CONTINUAR_22, «Caso B del caso cruzado», anunció este límite como exploración, sin prueba escrita.

- Con $c=10$, todo el caso B es de esta familia: tres parejas es el máximo. Las 600 excepciones son irreducibles (registro, parte 2).
- Con $c=12$ y cuatro parejas pasa lo mismo. En el par del §8, las 136 excepciones son irreducibles.
- Con $c$ impar y $(c-5)/2$ parejas queda una letra suelta más, $z_0$.

Con $c$ impar, una excepción es irreducible en estos casos:

- $z_0$ es $w$ o $y$: está en la ventana.
- $z_0$ tiene pareja en $W_{c-3}$.
- $D-z_0$ es muerta.
- $z_0=m$: no es letra de $D$.

*Dato con $c=11$* (registro, parte 2). El registro marca $z_0$ con una letra. G dice que es genérica de $D$. V, P, X y M siguen los cuatro casos, en orden. Hay 9288 con G, 7728 con V, 7296 con P y 1384 con X. Ninguna tiene M. Las irreducibles son 16 408.

*Lectura.* Los Lemas BE y BA no dan una base finita. Pasa lo mismo con el Lema A3 en el caso A, §5.2. Bajar la familia sin genéricas pide otro lema. El §9 mide cuatro candidatos. Los cuatro fallan.

## 6. El recorrido con $c=10$ y $c=11$

### 6.1. Qué hace el control

El registro, parte 2, hace esto con $c=10$ y con $c=11$. En los dos, $t=3$: con $c\le11$ no caben cuatro parejas.

1. Toma cada par $(W_{c-2},q)$ de la clase $(c,3)$, con sus cerradas (§3).
2. Recorre toda $W_{c-3}$ compatible con $W_{c-2}$, $W_{c-1}$ y $W_c$.
3. Busca en $W_{c-3}$ los predecesores de las cerradas. Toda excepción es uno: es viva, y sus continuaciones son cerradas.
4. Decide cada predecesor. Una continuación fuera de la lista de cerradas es abierta.
5. Clasifica cada excepción, como en el §5. Con $c=11$ controla el Lema BE.
6. Recorre toda $W_{c-4}$ compatible con las otras cuatro palabras. Busca los predecesores $D'$ de las excepciones.
7. Para cada $D'$ busca una continuación $\tilde D$ con una continuación abierta $\tilde C$. Si no la halla, $D'$ es atascada.

*Enumeradores.*

- Los predecesores salen de la definición de transición, prefijo a prefijo.
- Las continuaciones salen de un recorrido con poda. Es el del [control del caso cruzado](control_caso_cruzado.cpp), con la letra nueva como parámetro.
- El motor de cadenas es copia de ese control.

*Verificación literal.*

- Toda cadena $C\to B\to E$ hallada por el motor se verifica con la transición literal.
- Cada $D\to C$ de una excepción se verifica con la transición literal.
- Cada testigo $D'\to\tilde D\to\tilde C$ de una $D'$ no atascada se verifica igual.
- Una de cada mil continuaciones tomadas por abiertas se decide con el motor. Ninguna falla.
- La revisión, §3, verificó más. Decidió con su motor cada continuación tomada por abierta. Verificó su cadena con la transición literal.

*Qué pide del motor.*

- Una cadena hallada se verifica. Entonces el motor nunca toma por abierta una cerrada.
- Con el Lema de generación, la lista de cerradas contiene toda cerrada. Va por inducción en la clase.
- El motor podría tomar por cerrada una abierta. La lista tendría entonces de más.
- Una lista con cerradas de más solo agrega excepciones y $D'$ atascadas. No quita ninguna.
- Entonces «ninguna $D'$ atascada» no depende de las respuestas «cerrada» del motor.
- En el registro, las $D'$ atascadas del §8 sí dependen de ellas.
- La revisión quitó esa dependencia en el par del §8. Decidió sin motor sus 24 cerradas.

### 6.2. Cifras

Registro, parte 2:

| | $c=10$ | $c=11$ |
|---|---|---|
| pares $(W_{c-2},q)$ con cerradas | 18 | 432 |
| cerradas | 144 | 8712 |
| predecesores revisados | 190 448 | 48 214 644 |
| excepciones | 600 | 25 696 |
| cuaternas con excepción | 86 | 1586 |
| excepciones reducibles | 0 | 9288 |
| excepciones con $p=m$ | 600 | 25 696 |
| cuaternas con excepción y con $W_{c-4}$ | 1128 | 64 631 |
| $D'$ revisadas | 115 502 | 19 300 696 |
| $D'$ atascadas | 0 | 0 |
| $D\to C$ verificadas | 1560 | 126 752 |
| testigos $D'\to\tilde D\to\tilde C$ verificados | 115 502 | 19 300 696 |
| procesador | 0,3 s | 108,1 s |

*Lectura.*

- Una $D'$ revisada es un predecesor de alguna excepción, en una cuaterna con $W_{c-4}$.
- Las $D'$ revisadas son las atascadas más los testigos.
- En todo el registro, el control decidió 49 151 continuaciones de la muestra. Todas son abiertas.
- El motor halló 3 149 315 cadenas en todo el registro. Ninguna falló la verificación.

*Validación con datos publicados.* Con $c=10$ hay 600 excepciones, en 86 cuaternas. Son las del caso cruzado, §4.2 y §6.

*Antecedente.* Con $c=11$, CONTINUAR_22, «Caso B del caso cruzado», anunció 25 696 excepciones. Anunció también que ninguna $D'$ queda atrapada. Era exploración, sin control público.

*Revisión.* La revisión, §3, rehízo los dos recorridos con un programa propio. Coincide cada cuenta. Con $c=10$ recorrió además toda $D$ y toda $D'$. Ese control no usa el enumerador de predecesores.

**Dato.** Toda excepción medida tiene $p=m$. Son las 600 con $c=10$, las 25 696 con $c=11$ y las 136 del §8. No tiene prueba.

## 7. La Consecuencia C11

**Consecuencia C11 (asistida por cómputo; candidata).** Sea $M$ un primer prefijo malo con cima $c\le11$. Supongamos que la cima está en exactamente tres ternas. Entonces $c-1$ no cierra exactamente una terna.

*Prueba.* Supongamos que $c-1$ cierra exactamente una.

- Por la Consecuencia V, punto 1, la ventana es de la familia 6.
- Por la Consecuencia A4, punto 2, $c-2$ cierra tres ternas o más. Entonces $W_{c-2}$ tiene $t\ge3$ parejas.
- Por el hecho (a), $p$ y $x$ son sueltas en $W_{c-2}$. Entonces $2t+2\le c-2$. Con $c\le11$ queda $t=3$ y $c$ es 10 u 11.
- Las palabras de $M$ son compatibles, porque $M$ es un sistema de ternas. Entonces $W_{c-4},\dots,W_c$ es una cuaterna con $W_{c-4}$, del caso B, con tres parejas.
- Por el Lema de la pila, hay una $D'$ atascada en esas palabras.
- El recorrido del §6 mira toda cuaterna así, con $c=10$ y con $c=11$. No halla ninguna $D'$ atascada. Es una contradicción. $\square$

*Alcance del cómputo.*

- Recorre toda $W_{c-2}$ con tres parejas y toda ventana compatible de la familia 6. Lo hace por las clases del §3.
- Recorre toda $W_{c-3}$ y toda $W_{c-4}$ compatibles.
- Con $c=10$ la lista de cerradas tiene validación completa. Con $c=11$ usa el Lema de generación.
- No usa las respuestas «cerrada» del motor (§6.1). No usa (F6).

*Antecedentes.*

- Con $c=10$, el caso cruzado, §6, ya descarta el caso cruzado. Usa la lista de Once puntos, §3. Esa lista sale de un solo programa.
- La Consecuencia C11 da otra vía con $c=10$. Su recorrido sale de dos programas: el del registro y el de la revisión.
- CONTINUAR_22 anunció esta conclusión como exploración, sin control público. La vía con $c=10$ está en «Resto del caso cruzado». El caso $c=11$ está en «Caso B del caso cruzado».
- Esta nota da pruebas candidatas, con control por cómputo y revisión por IA.

*Lectura.* Con el caso A quedan dos casos abiertos. Son el caso B con $c\ge12$ y el caso A con $c\ge13$.

## 8. Con $c=12$ y cuatro parejas

*Antecedente.* CONTINUAR_22, «Caso B del caso cruzado», trata este caso como exploración. Da 3480 $D'$ atrapadas en el 30 % recorrido. No tiene control público. El registro no rehace esa cifra. Recorre un solo par a cuatro pasos.

**Dato (asistido por cómputo).** En el caso B con $c=12$ y cuatro parejas hay $D'$ atascadas. Ejemplo (registro, parte 4):

- $W_8$ sin parejas y $D'=5\,4\,1\,3\,0\,2\,6\,7$.
- $W_9=\{0,7\}\{2,5\}\{3,8\}$.
- $W_{10}=\{0,5\}\{1,2\}\{3,4\}\{6,8\}$.
- $W_{11}=\{9,10\}$ y $W_{12}=\{7,10\}\{8,11\}\{6,9\}$. Acá $p=9$, $w=6$, $x=7$ e $y=8$.

*Verificación por fuerza bruta.* Para este ejemplo, la parte 4 no usa las listas del recorrido.

- Revisa la compatibilidad de las cinco palabras y la ventana.
- Recorre toda disposición de $W_9$ con la transición literal. Halla dos continuaciones de $D'$.
- Una es muerta: no continúa en ninguna disposición de $W_{10}$.
- La otra es $D=[2\,5]\,4\,[0\,7]\,6\,1\,[3\,8]$. Tiene cuatro continuaciones en $W_{10}$.
- El motor dice que las cuatro son cerradas.

Las cuatro continuaciones son estas:

- $C=[6\,8]\,7\,[1\,2]\,[0\,5]\,[3\,4]\,9$;
- $C=[6\,8]\,7\,[1\,2]\,[0\,5]\,9\,[3\,4]$;
- $C=[6\,8]\,7\,[0\,5]\,[1\,2]\,[3\,4]\,9$;
- $C=[6\,8]\,7\,[0\,5]\,[1\,2]\,9\,[3\,4]$.

Entonces $D'\to D\to C$ es una cadena de dos pasos. Ninguna continuación de $D'$ tiene cadena de tres pasos. La parte 4 confirma otro ejemplo igual: $W_9=\{0,8\}\{1,5\}\{2,7\}$ y $D'=1\,2\,3\,5\,4\,6\,0\,7$. Ese tiene 19 continuaciones, y una sola es viva.

*Decisión sin motor.* El registro decide esas $C$ con el motor. La revisión, §3, las decidió sin motor. Para cada $C$ recorrió las 3 628 800 disposiciones $B$ de $W_{11}$. Usó la transición literal y un programa dinámico literal. Ninguna $B$ con $C\to B$ tiene continuación en $W_{12}$. Así decidió las 24 cerradas del par de abajo. Incluyen las ocho $C$ de los dos ejemplos.

*Un par completo* (registro, parte 4). Es el par del ejemplo: $W_{10}=\{0,5\}\{1,2\}\{3,4\}\{6,8\}$ y $q=(9,6,7,8)$.

- El control decide sus 720 disposiciones con el motor. Hay 24 cerradas.
- La clase $(12,4)$ tiene 2160 cerradas, en 90 pares. En este par tiene las mismas 24.
- Hay 136 excepciones, en 32 cuaternas. Todas son irreducibles y tienen $p=m$.
- Hay 2560 cuaternas con excepción y con $W_8$. El control revisa 1 025 254 $D'$. Hay 274 atascadas.
- La revisión rehízo el par a cuatro pasos con un programa propio. Coincide cada cuenta.
- Las 24 cerradas tienen la decisión sin motor de arriba. Las otras 696 $C$ del par tienen cadena verificada.
- Entonces las 274 atascadas del par no dependen de respuestas «cerrada» de un motor.
- Los otros 89 pares de la clase no se recorren a cuatro pasos. Sus cerradas salen de un motor.

*Lectura.*

- Con $c=12$, el Lema de la pila no descarta el caso B por sí solo. Una $D'$ atascada no da un primer prefijo malo. Haría falta mirar $W_{c-5}$ y antes.
- Con cima 11, el caso B no tiene $D'$ atascadas (§6).
- El caso A tampoco las tiene, con $c\le12$. Toda $D$ viva tiene ahí una cadena de tres pasos. Lo dan la Consecuencia A4, punto 1, y el Lema C, caso 3. El Lema C es del caso cruzado, §4.1.
- Entonces una atascada con cima 12 no baja a una atascada de esos dos casos.
- En el ejemplo, $\{w,y\}=\{6,8\}$ es pareja de $W_{10}$. Las 600 excepciones con $c=10$ tienen la misma forma. Ahí $\{w,y\}=\{5,6\}$ es pareja de $W_8$ (el caso cruzado, §4.2).

## 9. Intentos fallidos

Los cuatro intentos buscan bajar la familia sin genéricas. Se miden con $c=10$, sobre las 600 excepciones (registro, parte 3). La revisión rehízo los cuatro. Coincide cada cuenta.

*Antecedente.* CONTINUAR_22, «Resto del caso cruzado», cuenta intentos parecidos a los 1 y 2. Ahí quitar una letra o un bloque de $D$ no conserva la continuación. Es exploración, sin control público.

### 9.1. Quitar una letra de una pareja

*La idea.* Sea $\{z,z'\}$ una pareja de $W_{c-2}$ sin letras de la ventana. Sea $z$ suelta en $W_{c-3}$. Quitamos $z$. Afirmación: si $D-z$ tiene cadena de tres pasos con cima $c-1$, $D$ también.

*Falla.* Hay 1528 pares de excepción y letra. En los 1528, $D-z$ tiene cadena, y $D$ no.

*Contraejemplo.* Sean $W_7=\{0,2\}$, $W_8=\{0,1\}\{2,3\}\{5,6\}$ y $q=(7,5,4,6)$. Entonces $W_9=\{7,8\}$ y $W_{10}=\{4,8\}\{6,9\}\{5,7\}$. Sea $D=[0\,2]\,4\,5\,1\,6\,3$, una excepción. Sea $z=1$. Entonces $D-z=[0\,1]\,3\,4\,5\,2$ tiene cadena con cima 9.

### 9.2. Quitar una pareja entera

*La idea.* Sea $\{z,z'\}$ una pareja de $W_{c-2}$ sin letras de la ventana. Sean $z$ y $z'$ sueltas en $W_{c-3}$. Afirmación: si $D-z-z'$ tiene cadena de tres pasos con cima $c-2$, $D$ también.

*Falla.* Hay 380 pares de excepción y pareja. En los 380, $D-z-z'$ tiene cadena. Otras 220 excepciones no tienen una pareja así.

*Contraejemplo.* Sean $W_7=\{0,4\}$, $W_8=\{0,1\}\{2,3\}\{5,6\}$ y $q=(7,5,4,6)$. Sea $D=2\,5\,1\,6\,3\,[0\,4]$, una excepción. Sea $\{z,z'\}=\{2,3\}$. Queda $D-z-z'=3\,1\,4\,[0\,2]$, con $W_6=\{0,1\}\{3,4\}$. Tiene cadena con cima 8.

### 9.3. Un reemplazo común

*La idea.* Sea $D$ una excepción. Buscamos una $\tilde D$ con cadena de tres pasos que reemplace a $D$. Todo predecesor de $D$, en toda $W_{c-4}$ compatible, sería predecesor de $\tilde D$. Si toda excepción tuviera un reemplazo común, no habría $D'$ atascadas.

*Falla.* Con $c=10$, 40 de las 600 excepciones no tienen reemplazo común. Las otras 560 sí. En 528 de ellas, los reemplazos más cercanos difieren de $D$ en dos lugares. En las otras 32 difieren en tres. El reemplazo más cercano puede no ser único.

*Contraejemplo.* Sean $W_7=\{0,5\}\{1,4\}$, $W_8=\{0,3\}\{1,2\}\{5,6\}$ y $q=(7,6,4,5)$. Sea $D=[1\,4]\,3\,6\,2\,[0\,5]$. En alguna $W_6$ compatible no hay reemplazo común.

*Ejemplo con reemplazo.* Sean $W_7=\{0,2\}$, $W_8=\{0,1\}\{2,3\}\{5,6\}$ y $q=(7,6,4,5)$. Sea $D=[0\,2]\,4\,5\,1\,6\,3$. Tiene tres reemplazos más cercanos, que difieren de $D$ en dos lugares. Uno es $[0\,2]\,4\,3\,1\,6\,5$. Los otros son $[0\,2]\,4\,5\,1\,3\,6$ y $[0\,2]\,5\,4\,1\,6\,3$. La revisión verificó los tres con la transición literal.

### 9.4. Un reemplazo por cada $W_{c-4}$

*La idea.* Lo mismo, con una $\tilde D$ para cada $W_{c-4}$.

*Falla.* Hay 8970 pares de excepción y $W_6$ con predecesores. En 96 no hay reemplazo común. El contraejemplo del §9.3 da uno.

*Lectura.* Por los intentos 1 y 2, una excepción no baja a otra por parejas. Los intentos 3 y 4 miran los cuatro pasos de $c=10$. No salen de un solo reemplazo. Cada $D'$ halla su propia continuación con cadena. Con $c=12$ eso ya falla (§8).

## 10. Qué no dice

- No hay prueba general. No hay prueba a mano del caso B.
- No descarta el caso B con $c\ge12$. Con $c=12$ hay $D'$ atascadas, y el Lema de la pila no alcanza.
- La clase $(12,3)$ no se corrió. De la clase $(12,4)$ recorre un solo par a cuatro pasos.
- El registro decide con el motor las $C$ del §8. La revisión decidió sin motor las 24 cerradas del par. Fuera de ese par, las cerradas con $c=12$ salen de un motor.
- La revisión no auditó el programa. Rehízo sus cuentas con un programa propio.
- Los Lemas BE y BA no bajan la familia sin genéricas. No dan una base finita.
- «$p=m$» es un dato. No tiene prueba.
- No trata dos parejas o más en $W_{c-1}$.
- No usa (F6), la Hipótesis U ni la lista de Once puntos.
- No prueba la cima llena, M0, T3-D, la conjetura de Stanley ni la Conjetura A.

## 11. Dependencias

| resultado | dónde se usa | estado |
|---|---|---|
| Primer prefijo malo y pila (Diez puntos, §1) | Lema de la pila | definición |
| Corolario del Lema H y Lema H′ (Tres pasos con dos parejas, §2) | herencia, Lemas BE y BA, Observación del hilo | a mano, con revisión por IA |
| Herencia (el caso cruzado, §1) | Lema de generación | a mano, con revisión por IA |
| Hecho (a) (el caso A, §1) | Lema de generación, §5, Consecuencia C11 | a mano, candidato, con revisión por IA |
| Consecuencia V, punto 1 (el caso cruzado, §5.2) | Consecuencia C11 | a mano más cómputo, con revisión por IA |
| Consecuencia A4, punto 2 (el caso A, §3) | Consecuencia C11 | asistida por cómputo, $c\le12$, con revisión por IA |
| Consecuencia A4, punto 1, y Lema C, caso 3 | «Lectura» del §8 | asistidos por cómputo, con revisión por IA |
| Lema de la pila (§2) | Consecuencia C11 | a mano; candidato; con revisión por IA |
| Lema de generación (§3) | recorrido con $c=11$; Consecuencia C11 | a mano; candidato; con revisión por IA |
| Recorrido (registro, partes 1 y 2) | Consecuencia C11 | cómputo; la revisión lo rehízo con un programa propio |
| Motor de cadenas | registro | copia del control del caso cruzado; sus «cerrada» no entran en la C11 |
| Lemas BE y BA, Observación del hilo, Consecuencia BA′ | ningún otro enunciado | a mano; candidatos; con revisión por IA |
| Decisión sin motor de la revisión, §3 | «Un par completo» (§8) | cómputo de la revisión |
| Datos de los §§5, 8 y 9 | ningún enunciado los usa | cómputo; la revisión los rehízo |

**Dependencias abiertas.**

- Un control completo de la clase $(11,3)$ sin el Lema de generación. La revisión tomó otra muestra, no la clase entera.
- La clase $(12,4)$ a cuatro pasos, fuera del par del §8. Sus cerradas salen de un motor.
- Una revisión humana. Esta nota y el caso A tienen revisión por IA, no humana.

## 12. Programas

- [control_caso_b.cpp](control_caso_b.cpp). Da las cifras de esta nota. No da las citadas de otras notas ni de la revisión.
- Compilar: `c++ -O2 -std=c++17 -o control_caso_b control_caso_b.cpp`.
- Correr todo: `./control_caso_b`. Con el argumento 10 no hace $c=11$.
- [caso_b.log](caso_b.log). Es la salida de la corrida completa. Usó 204,8 s de procesador, en una Mac con otros cómputos en paralelo.
- Las cuentas no dependen de la corrida. Los tiempos sí.
- Dos corridas anteriores dieron las mismas cuentas. Sus programas diferían en comentarios y en la parte 3. Ahí mostraban un solo reemplazo más cercano en cada ejemplo.

Partes del registro:

- *Parte 1.* Las clases de cerradas y su validación (§3).
- *Parte 2.* El recorrido con $c=10$ y $c=11$ y el control del Lema BE (§§4 a 6).
- *Parte 3.* Los cuatro intentos fallidos (§9).
- *Parte 4.* Los ejemplos por fuerza bruta, la clase $(12,4)$ y el par completo (§§3 y 8).
- *Resumen de controles.* La muestra de abiertas y las cadenas verificadas.

Notación del registro: U, V y W0 son $W_{c-4}$, $W_{c-3}$ y $W_{c-2}$. W1 y W2 son $W_{c-1}$ y $W_c$. Un par es $(W0,q)$. Una cuaterna es $(V,W0,q)$.

Tres piezas son copia de [control_caso_cruzado.cpp](control_caso_cruzado.cpp). Son el orden de Gale, el motor de cadenas y la transición literal. Solo cambian los comentarios.
