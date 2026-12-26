# Tres pasos con dos parejas: reducción por hilo a casos finitos

*21 de diciembre de 2026. Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.*

Esta nota sigue a [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md), §7. Usa su modelo: orden por peso puro y pila de un lado. No trata pesos generales ni rectas largas.

## Resumen

- **Lema H (§2; a mano).** Una letra suelta entra en toda una cadena de disposiciones por un hilo de prefijos servidores. Es la cuenta del Hecho 7 del [puente](DOMINANCIA_DE_UN_LADO.md), dicha para una ventana de palabras cualesquiera.
- **Reducción (§3; a mano).** Sea una familia de casos cerrada por quitar letras genéricas, con cantidad acotada de parejas. El enunciado «alguna lista universal tiene cadena» vale en toda la familia si vale en sus casos *irreducibles*. Esos casos son finitos.
- **Teorema T (§4; a mano más cómputo).** Sea $c\ge 3$. Si $W_{c-2}$ no tiene parejas y $W_{c-1}$ y $W_c$ tienen a lo sumo dos, la lista $U_0$ tiene una cadena $U_0\to B\to E$. La base son 17 712 casos irreducibles, con $c\le 11$.
- **Consecuencia 8 (§5).** Con esas palabras, toda disposición de $W_{c-3}$ llega a $W_c$ en tres pasos. Responde la Pregunta U de la nota anterior cuando $W_{c-1}$ tiene a lo sumo dos parejas.
- **Consecuencia 9 (§5).** Sea un primer prefijo malo con la cima en exactamente dos ternas. Entonces $W_{c-1}$ tiene tres parejas o más, o tiene dos y $W_{c-2}$ tiene alguna.
- **Teorema T′ (§6; a mano más cómputo).** Si $W_{c-2}$ no tiene parejas, $W_{c-1}$ tiene a lo sumo una y $W_c$ tiene exactamente tres, alguna lista universal tiene cadena. La base son 8880 casos irreducibles.
- **Límites (§7; datos).** Con tres parejas en $W_{c-1}$ el Teorema T es falso. Con dos parejas en $W_{c-1}$ el Teorema T′ es falso con $c=6$. Borrar una letra suelta sin hilo no conserva las disposiciones vivas.
- **Revisión (§10).** Otra instancia de IA revisó las pruebas a mano y repitió las dos bases con programas propios. Las cifras coinciden. Hizo 14 objeciones. Ninguna toca un teorema. Están aplicadas.

**Alcance.** No prueba el lema de tres pasos con dos parejas en general. Tampoco el caso de la cima en dos ternas, ni la cima llena, ni T3-D.

## 1. Marco

Las definiciones son las de [Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md), §1. Acá las palabras son *abstractas*: no pedimos que vengan de un sistema de ternas.

- *Palabra.* $W_m$ tiene las letras $0,\dots,m-1$ y un emparejamiento parcial de ellas. Sus *bloques* son las parejas y las letras sueltas. El rótulo es el rango de peso.
- *Disposición.* Es un orden total de los bloques. Sus *prefijos* son las uniones de los primeros $j$ bloques. Contamos también el prefijo vacío y el total.
- *Orden de Gale.* $X\preceq Y$ si, para todo umbral, $X$ tiene a lo sumo tantas letras sobre el umbral como $Y$.
- *Servir.* Sea $g$ la letra nueva. Un prefijo nuevo $V$ sirve a un prefijo viejo $P$ si (i) $|V|=|P|$ y $P\preceq V$, o (ii) $|V|=|P|+1$ y $V\preceq P\cup\{g\}$.
- *Transición.* Sean $D$ una disposición de $W_{m}$ y $E$ una de $W_{m+1}$. La letra nueva es $g=m$. Escribimos $D\to E$ si cada prefijo de $D$ tiene un servidor en $E$.
- El prefijo vacío de $E$ sirve al vacío de $D$. El total de $E$ sirve al total de $D$, por (ii). Contarlos no cambia la definición de la nota citada.
- *Lista universal.* $U_j$ es la lista de las letras $0,\dots,c-4$ en orden creciente, con la letra $c-3$ en el lugar $j$. Es una disposición de $W_{c-2}$ cuando $W_{c-2}$ no tiene parejas. En particular $U_0=(c-3)\,0\,1\cdots(c-4)$.
- *Caso.* Es un número $c\ge 3$ y un par de palabras $W_{c-1}$ y $W_c$. Suponemos siempre que $W_{c-2}$ no tiene parejas. Un caso *tiene cadena desde* $U_j$ si hay disposiciones $B$ de $W_{c-1}$ y $E$ de $W_c$ con $U_j\to B\to E$.

- *Caso compatible.* Ninguna pareja de $W_c$ es una pareja de $W_{c-1}$. Ninguna pareja de $W_c$ es $\{x,c-1\}$ con $x$ en una pareja de $W_{c-1}$. Las palabras de un sistema de ternas cumplen las dos condiciones. Los teoremas de esta nota no piden compatibilidad. Los datos del §7 la nombran.

Dos hechos se usan sin más aviso. El primero es del orden de Gale. Sea $z$ una letra fuera de $X$ y de $Y$. Entonces $X\preceq Y$ equivale a $X\cup\{z\}\preceq Y\cup\{z\}$. La razón: cada umbral suma lo mismo a los dos lados. El segundo es de tamaño: un servidor de $P$ tiene $|P|$ o $|P|+1$ letras.

## 2. El Lema H: una letra suelta entra por un hilo

**Lema H (inserción por hilo; a mano).** Sea $D\to E$ una transición, con letra nueva $g$. Sea $z$ una *letra agregada*: una letra distinta de las demás, con cualquier rango de peso menor que el de $g$. Sea $Q$ un prefijo de $D$ y sea $Q'$ un prefijo de $E$ que sirve a $Q$. Sea $D^+$ la disposición $D$ con el bloque $z$ puesto justo después de $Q$. Sea $E^+$ la disposición $E$ con el bloque $z$ puesto justo después de $Q'$. Entonces $D^+\to E^+$.

Los prefijos $Q$ y $Q'$ pueden ser vacíos o totales. Las palabras de $D$ y de $E$ son cualesquiera: pueden tener parejas.

*Prueba.* Los prefijos de $D^+$ son de dos tipos: $P$, con $P\subseteq Q$, y $P\cup\{z\}$, con $P\supseteq Q$. Acá $P$ recorre los prefijos de $D$. Los de $E^+$ son $V$, con $V\subseteq Q'$, y $V\cup\{z\}$, con $V\supseteq Q'$. Los prefijos de una disposición están encajados. Entonces el tamaño decide la inclusión.

- *$P\subsetneq Q$.* Sea $V$ un servidor de $P$ en $E$. Entonces $|V|\le|P|+1\le|Q|\le|Q'|$. Luego $V\subseteq Q'$, y $V$ es prefijo de $E^+$. Sirve a $P$ como antes.
- *$P=Q$, sin $z$.* Lo sirve $Q'$, que es prefijo de $E^+$.
- *$Q\cup\{z\}$.* Lo sirve $Q'\cup\{z\}$. Agregar $z$ a los dos lados conserva (i) y (ii).
- *$P\cup\{z\}$, con $P\supsetneq Q$.* Sea $V$ un servidor de $P$ en $E$. Entonces $|V|\ge|P|\ge|Q|+1\ge|Q'|$. Luego $V\supseteq Q'$, y $V\cup\{z\}$ es prefijo de $E^+$. Sirve a $P\cup\{z\}$ por la misma razón.

La letra nueva de la transición sigue siendo $g$, porque $z$ pesa menos. La cuenta no usa el peso de $z$. La hipótesis de peso solo deja a $g$ como la letra más pesada. $\square$

*Antecedente.* Es la primera cuenta de la prueba del Hecho 7 del [puente](DOMINANCIA_DE_UN_LADO.md), §6. Ahí $z$ es un punto aislado de un sistema. La Proposición 5 del puente ya observa que esa cuenta solo usa que $z$ es suelta. Lo nuevo acá es el uso: quitar letras para llegar a casos finitos.

**Corolario (hilo en una ventana).** Sea una cadena $D_0\to D_1\to\cdots\to D_r$. Sea $z$ una letra agregada, más liviana que las letras nuevas de las $r$ transiciones. Sea $Q_0$ un prefijo cualquiera de $D_0$. Elegimos $Q_{i+1}$ entre los servidores de $Q_i$ en $D_{i+1}$. Ponemos $z$ justo después de $Q_i$ en cada $D_i$. El resultado es una cadena $D_0^+\to\cdots\to D_r^+$.

*Prueba.* Cada $Q_i$ tiene un servidor, porque $D_i\to D_{i+1}$. El Lema H da cada transición. $\square$

**Lema H′ (borrado por hilo; a mano).** Es la recíproca. Sea $D^+\to E^+$ una transición. Sea $z$ una letra suelta en las dos. Sean $Q$ y $Q'$ los prefijos anteriores a $z$ en $D^+$ y en $E^+$. Supongamos que $Q'$ sirve a $Q$. Entonces $D\to E$, donde $D$ y $E$ son $D^+$ y $E^+$ sin $z$.

*Prueba.* Sea $P$ un prefijo de $D$.

- *$P\subsetneq Q$.* Es prefijo de $D^+$. Sea $V$ su servidor en $E^+$. Si $V$ no contiene a $z$, es prefijo de $E$. Si la contiene, $|V|\ge|Q'|+1\ge|Q|+1\ge|P|+2$. No puede ser.
- *$P=Q$.* Lo sirve $Q'$, por hipótesis.
- *$P\supsetneq Q$.* Entonces $P\cup\{z\}$ es prefijo de $D^+$. Sea $V$ su servidor en $E^+$. Si $V$ no contiene a $z$, $|V|\le|Q'|\le|Q|+1\le|P|$. Pero $|V|\ge|P|+1$. No puede ser. Entonces $V=V_0\cup\{z\}$, con $V_0$ prefijo de $E$. Quitar $z$ de los dos lados conserva (i) y (ii). Luego $V_0$ sirve a $P$. $\square$

*Lectura.* Una letra puesta por un hilo se borra y se vuelve a poner. Sin la hipótesis del hilo, el borrado falla: ver §7.

## 3. La reducción a casos irreducibles

Sea un caso $(c,W_{c-1},W_c)$.

- Una letra $z$ es *genérica* si $z\le c-4$ y $z$ está suelta en $W_{c-1}$ y en $W_c$.
- *Quitar* $z$: se borra de las dos palabras y las letras mayores bajan un rótulo. Queda un caso con $c-1$. Las parejas se conservan.
- Un caso es *irreducible* si no tiene letras genéricas. O sea: toda letra de $0$ a $c-4$ está en alguna pareja de $W_{c-1}$ o de $W_c$.

Las letras $c-3$, $c-2$ y $c-1$ nunca se quitan. La letra $c-3$ es la que se mueve en $U_j$. Las otras dos son las letras nuevas de las dos transiciones.

**Proposición R (a mano).** Sea un caso con una letra genérica $z$. Supongamos que el caso sin $z$ tiene cadena desde su lista $U_j$. Entonces el caso tiene cadena desde $U_{j'}$, con $j'=j$ si $j\le z$ y $j'=j+1$ si $j>z$. En particular: si el caso sin $z$ tiene cadena desde $U_0$, el caso tiene cadena desde $U_0$.

*Prueba.* Sea $U_j\to B'\to E'$ la cadena del caso sin $z$. Subimos un rótulo las letras mayores o iguales que $z$. La lista queda con las letras $0,\dots,c-4$ salvo $z$, en orden creciente, y con $c-3$ después de $j$ de ellas. Las palabras de $B'$ y $E'$ quedan como $W_{c-1}$ y $W_c$ sin la letra $z$. Las transiciones se conservan: el cambio de rótulos respeta el orden.

Sea $Q_0$ el prefijo de esa lista formado por las letras menores que $z$, y por $c-3$ si $j\le z$. Poner $z$ justo después de $Q_0$ da la lista $U_{j'}$ del caso. La letra $z$ pesa menos que $c-2$ y que $c-1$. El corolario del Lema H da una cadena $U_{j'}\to B\to E$. Ahí $B$ y $E$ son $B'$ y $E'$ con el bloque $z$ agregado. Son disposiciones de $W_{c-1}$ y de $W_c$, porque $z$ está suelta en las dos. $\square$

**Cota.** Sea un caso irreducible con $t$ parejas en $W_{c-1}$ y $k$ en $W_c$. Las letras $0,\dots,c-4$ son $c-3$ y están todas en parejas. Entonces $c-3\le 2t+2k$.

**Método.** Sea $\mathcal K$ una familia de casos cerrada por quitar letras genéricas, con $t$ y $k$ acotados. Los casos irreducibles de $\mathcal K$ son finitos. Si todos tienen cadena desde alguna lista universal, todos los casos de $\mathcal K$ la tienen. Si todos la tienen desde $U_0$, todos los casos de $\mathcal K$ la tienen desde $U_0$. Sale de la Proposición R, por inducción en $c$.

## 4. El Teorema T

**Teorema T (tres pasos con a lo sumo dos parejas; a mano más cómputo).** Sea $c\ge 3$. Supongamos que $W_{c-2}$ no tiene parejas. Supongamos que $W_{c-1}$ tiene a lo sumo dos parejas y que $W_c$ tiene a lo sumo dos. Entonces hay disposiciones $B$ de $W_{c-1}$ y $E$ de $W_c$ con $U_0\to B\to E$.

No pide compatibilidad entre las palabras. No pide parejas separadas.

*Prueba.* La familia es cerrada por quitar letras genéricas: quitar una no cambia la cantidad de parejas. Por la cota, un caso irreducible tiene $c-3\le 8$, o sea $c\le 11$. Por el método del §3 alcanza con los casos irreducibles. El [control](control_tres_pasos_ventana.py), parte 1, los recorre todos. Para cada uno busca una cadena desde $U_0$ y la revisa con la definición literal. Son 17 712 casos y todos tienen cadena. $\square$

| $c$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|
| casos irreducibles | 8 | 32 | 188 | 918 | 2811 | 5070 | 5220 | 2835 | 630 | 0 |

El [registro](control_tres_pasos_ventana.log) da las cuentas por cantidad de parejas.

*Qué parte es nueva.* Con a lo sumo una pareja en $W_c$, toda $B$ continúa: es el Hecho 8 del puente. Con dos parejas en $W_c$ y a lo sumo una en $W_{c-1}$, dos pasos alcanzan: son los Lemas S y S′. Esas tres pruebas usan palabras compatibles. El revisor no halló fallas sin compatibilidad en sus búsquedas (revisión, objeción 7). La prueba del Teorema T no usa esas citas. El caso nuevo es el de dos parejas en $W_{c-1}$. Ahí dos pasos no alcanzan desde toda disposición viva: es la familia $F$ de la nota anterior.

*Dos comprobaciones redundantes.* La parte 3 repite la reducción. La parte 4 no la usa. La parte 3 del control arma la cadena como dice la prueba: caso irreducible, cadena, reinserción por hilos. Revisa el resultado con la definición literal. Lo hace en todos los casos con $c\le 7$ y en 1500 casos al azar por cada $c$ de 8 a 16. La parte 4 busca la cadena de forma directa en todos los casos hasta $c=12$: son 2 750 207 casos en el registro. Con $c=12$ no hay casos irreducibles. Ninguna falla. El revisor llegó a $c=13$ con su programa: 6 201 855 casos (§10).

## 5. Consecuencias

**Consecuencia 8 (tres pasos).** Sea $c\ge 4$. Supongamos que $W_{c-2}$ no tiene parejas y que $W_{c-1}$ y $W_c$ tienen a lo sumo dos parejas cada una. Entonces toda disposición $C_0$ de $W_{c-3}$ tiene una cadena $C_0\to U_0\to B\to E$. Vale con cualquier emparejamiento de $W_{c-3}$.

*Prueba.* La Proposición U de la nota anterior da $C_0\to U_0$. El Teorema T da el resto. $\square$

*Sobre la Pregunta U.* La pregunta era: con $W_{c-2}$ sin parejas, dos parejas en $W_c$ y alguna falla de dos pasos, ¿alguna lista universal tiene cadena? Con a lo sumo dos parejas en $W_{c-1}$ la respuesta es sí, y sirve siempre $U_0$. No hace falta pedir una falla de dos pasos. Con tres parejas o más en $W_{c-1}$ sigue abierta. Ahí no se conoce ninguna falla de dos pasos hasta $c=10$.

**Consecuencia 9 (cima en dos ternas).** Sea $M$ un primer prefijo malo con cima $c$. Supongamos que la cima está en exactamente dos ternas de $M$. Entonces pasa una de dos cosas:

1. $W_{c-1}$ tiene tres parejas o más;
2. $W_{c-1}$ tiene exactamente dos parejas y $W_{c-2}$ tiene al menos una.

Dicho con puntos: el punto anterior a la cima cierra tres ternas o más, o cierra dos y el anterior a ese cierra alguna.

*Prueba.* Por la Consecuencia 6 de la nota anterior, $W_{c-1}$ tiene al menos dos parejas. Supongamos que tiene exactamente dos y que $W_{c-2}$ no tiene ninguna. $W_c$ tiene dos parejas: entonces $c\ge 4$. El prefijo de los puntos $0,\dots,c-3$ es un prefijo propio de $M$. Es bueno. Su pila termina en una disposición $C_0$ de $W_{c-3}$. La Consecuencia 8 da $C_0\to U_0\to B\to E$. Eso es una pila de $M$. Contradice que $M$ es malo. $\square$

*Lectura.* Junto con el Lema P, queda este cuadro de un primer prefijo malo con la cima en dos ternas. Las dos parejas de $W_c$ están separadas. Además vale el punto 1 o el punto 2. Hasta 11 puntos no hay ninguno, según la lista de la nota anterior: ahí la cima es llena.

## 6. Tres parejas arriba: el Teorema T′

**Teorema T′ (a mano más cómputo).** Sea $c\ge 6$. Supongamos que $W_{c-2}$ no tiene parejas, que $W_{c-1}$ tiene a lo sumo una y que $W_c$ tiene exactamente tres. Entonces alguna lista universal $U_j$ tiene una cadena $U_j\to B\to E$.

*Prueba.* Es el método del §3. Por la cota, un caso irreducible tiene $c-3\le 8$. La parte 6 del control recorre los 8880 casos irreducibles, con $c$ de 6 a 11. Todos tienen cadena desde alguna $U_j$. $\square$

| $c$ | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|
| casos irreducibles | 165 | 1020 | 2490 | 3000 | 1785 | 420 | 0 |
| irreducibles sin cadena desde $U_0$ | 8 | 0 | 0 | 0 | 0 | 0 | 0 |

*$U_0$ no alcanza.* Ejemplo con $c=6$: $W_5$ con la pareja $\{3,4\}$ y $W_6$ con $\{0,3\},\{1,4\},\{2,5\}$. No hay cadena desde $U_0=3\,0\,1\,2$. Sí la hay desde $U_1=0\,3\,1\,2$: $B=0,[3\,4],1,2$ y $E=[0\,3],[1\,4],[2\,5]$.

La fila de la tabla cuenta solo casos irreducibles. Entre todos los casos, $U_0$ falla también con $c\ge 7$. Ejemplo del revisor con $c=7$: $W_6$ con $\{4,5\}$ y $W_7$ con $\{1,4\},\{2,5\},\{3,6\}$. Es el ejemplo anterior con la letra genérica 0 agregada. No tiene cadena desde $U_0$ ni desde $U_1$. La tiene desde $U_2$ y desde $U_3$. Por la Proposición R, todo caso sin cadena desde $U_0$ se reduce a uno de los ocho casos de $c=6$. El revisor contó los casos sin cadena desde $U_0$ (revisión, §6.4).

*Parte conocida.* Con $W_{c-1}$ sin parejas el caso sale a mano. La lista creciente $U_{c-3}$ continúa en toda lista $B$ de $W_{c-1}$, por (i): cada prefijo suyo es el menor conjunto de su tamaño. Sea $E$ una disposición de $W_c$. Elegimos $B$ igual a $E$ con las parejas abiertas y sin la letra $c-1$. El último paso de la prueba de [Dos sueltas](DOS_SUELTAS.md) da $B\to E$. Lo nuevo es el caso de una pareja en $W_{c-1}$.

**Consecuencia 10 (cima en tres ternas).** Sea $M$ un primer prefijo malo con la cima en exactamente tres ternas. Entonces $W_{c-1}$ tiene dos parejas o más, o $W_{c-2}$ tiene alguna.

*Prueba.* Como la de la Consecuencia 9, con el Teorema T′ y la lista $U_j$ que da. La Proposición U vale para toda $U_j$. $\square$

*Coincide con los datos.* Los seis sistemas malos mínimos de 7 puntos tienen la cima en tres ternas. En los seis, el punto 5 cierra dos ternas.

*Cuatro parejas arriba (dato).* El mismo método pide los casos irreducibles con $c\le 13$, con una pareja en $W_{c-1}$ o ninguna. Son 109 200. Una corrida del autor, sin registro público, recorrió los de $c\le 11$: 83 685 casos. El revisor recorrió los 109 200 con su programa (revisión, §6.2). Todos tienen cadena desde alguna $U_j$. Los 25 515 casos de $c=12$ y $c=13$ tienen un solo cómputo. Por eso queda como dato y no como teorema.

## 7. Límites

Son datos asistidos por cómputo. Están en la parte 5 del control.

**(a) Tres parejas en $W_{c-1}$.** El Teorema T es falso con tres parejas en $W_{c-1}$. Con $c=8$ hay 9450 casos compatibles con tres parejas en $W_7$ y dos en $W_8$. En 360, ninguna lista universal tiene cadena. Ejemplo: $W_7$ con $\{0,3\},\{1,4\},\{2,5\}$ y $W_8$ con $\{4,5\},\{6,7\}$. La cuenta coincide con el dato del revisor de la nota anterior. En los 360, ninguna lista universal tiene siquiera una continuación $B$. Eso no da una falla de tres pasos: las disposiciones vivas de $W_6$ son otras.

**(b) Dos parejas en $W_{c-1}$ y tres en $W_c$.** El Teorema T′ es falso con dos parejas en $W_{c-1}$ y $c=6$. Hay ocho casos sin cadena desde ninguna lista universal. Tres son compatibles. Ejemplo: $W_5$ con $\{0,2\},\{3,4\}$ y $W_6$ con $\{0,3\},\{1,5\},\{2,4\}$. En los ocho, alguna lista universal tiene continuación $B$: falla la cadena entera. El control no mira $c\ge 7$. El revisor sí: ver el §10.

**(c) Borrar sin hilo.** Una disposición es *viva* si tiene alguna continuación. Acá un caso es una terna: una disposición viva $C$, una palabra nueva y una letra $z$. Las dos palabras son cualesquiera. Sea $z$ una letra suelta en la disposición vieja y en la palabra nueva. Quitar $z$ de una disposición viva puede dejar una muerta. Ejemplo: $C=0\,2\,1\,3$, palabra nueva con $\{0,1\},\{2,4\}$ y $z=3$. $C$ tiene continuación. $C$ sin $z$ no la tiene en la palabra nueva sin $z$. Con 4 letras viejas pasa en 4 de 1652 casos. Con 5 pasa en 116 de 35 936.

*Lectura de (c).* La reducción del §3 sirve para enunciados que arrancan en una lista universal. No sirve tal cual para enunciados sobre toda disposición viva. Ahí la letra genérica puede ser necesaria. Una exploración sin control público miró además dos parejas en la palabra nueva y ninguna en la vieja. Halló disposiciones vivas sin ninguna letra genérica borrable, con hasta tres letras genéricas y 7 letras viejas.

## 8. Qué no dice

- No prueba el lema de tres pasos con dos parejas. Faltan dos casos: $W_{c-1}$ con tres parejas o más, y $W_{c-2}$ con alguna pareja.
- No prueba que la cima de un primer prefijo malo esté en tres ternas o más.
- No dice nada de la cima llena, de M0, de la criticidad ni de T3-D.
- Los Teoremas T y T′ dependen de un cómputo para su base. Las pruebas a mano son el Lema H, el Lema H′ y la Proposición R.
- No trata pesos generales ni rectas de más de tres puntos.

## 9. Control

[control_tres_pasos_ventana.py](control_tres_pasos_ventana.py) usa solo la biblioteca estándar. Si está en la misma carpeta, importa el control del puente y repite con él cada revisión de transición.

- Uso: `python3 -B control_tres_pasos_ventana.py [c_directo] [semilla]`. Sin argumentos, la parte 4 llega a $c=11$ y la corrida tarda unos 10 minutos.
- El [registro](control_tres_pasos_ventana.log) es la corrida con `c_directo` 12. Tardó 45 minutos. De ellos, 35 son de la parte 4 con $c=12$.
- Parte 1: base del Teorema T. Parte 2: Lemas H y H′, con todas las transiciones de hasta 3 letras viejas y muestras hasta 7. Parte 3: la reducción completa. Parte 4: búsqueda directa. Parte 5: los límites del §7. Parte 6: base del Teorema T′.
- `python3 -B control_tres_pasos_ventana.py cuatro 8 9 10` corre el caso de cuatro parejas arriba. Es lento desde $c=11$.

La búsqueda usa máscaras de bits. Cada cadena hallada se revisa aparte con conjuntos y la definición literal, también en la parte 4. La parte 4 prueba primero pocos órdenes de los bloques de $W_{c-1}$, con tope. Si no halla cadena, hace la búsqueda completa: «no hay cadena» sale siempre de la búsqueda completa. Los casos sin cadena de la parte 5 se repiten por fuerza bruta en los ejemplos.

## 10. Revisión

Revisó otra instancia de IA, Claude Fable 5.2 (Anthropic), en una sesión separada. Ningún humano revisó la nota ni la revisión. El informe es [REVISION_TRES_PASOS_DOS_PAREJAS.md](REVISION_TRES_PASOS_DOS_PAREJAS.md). Sus programas y registros están en [revision_tres_pasos_dos_parejas](revision_tres_pasos_dos_parejas/).

**Independencia.** El revisor no leyó el control ni su registro. Escribió sus programas desde el texto de la nota: un buscador en C++ y una segunda revisión de cada cadena en Python. Límite: el autor y el revisor son instancias del mismo modelo. Sus errores pueden coincidir.

**Qué revisó a mano.** El Lema H, su corolario, el Lema H′, la Proposición R, la cota y el método. La lógica de los Teoremas T y T′. Las Consecuencias 8, 9 y 10. Los ejemplos de los §6 y §7. No halló errores en los enunciados ni en las pruebas.

**Qué repitió por cómputo.**

- Base del Teorema T: 17 712 casos irreducibles, con la misma tabla por $c$. Todos tienen cadena desde $U_0$.
- Búsqueda directa, sin reducción, hasta $c=13$: 6 201 855 casos. Todos tienen cadena desde $U_0$.
- Base del Teorema T′: 8880 casos irreducibles. Todos tienen cadena desde alguna lista. Ocho no la tienen desde $U_0$, con $c=6$.
- Lemas H y H′: todas las transiciones con 1 a 4 letras viejas, con y sin parejas. Son 692 314 inserciones por hilo y los mismos borrados. Ninguno falla.
- Límites (a), (b) y (c): las mismas cifras. En (c) usó la lectura que ahora da el texto.
- Sistemas de hasta 8 puntos: seis malos mínimos con 7 puntos. Cumplen la Consecuencia 10.

Ninguna cifra difiere.

**Objeciones.** Hizo 14: tres de gravedad media y once menores. Ninguna toca un teorema. Están aplicadas.

1. El resumen anunciaba una revisión que no existía. Este §10 la escribe.
2. La tabla del §6 dejaba leer que $U_0$ alcanza desde $c=7$. Ahora dice «irreducibles» y da un ejemplo con $c=7$.
3. El registro del control no estaba en la carpeta. Ahora está.
4. El límite (b) no decía qué enunciado falla ni con qué $c$. Ahora lo dice.
5. La parte 3 del control usa la reducción. El texto decía que no.
6. La «Parte conocida» del §6 citaba un enunciado que no da el caso. Ahora lleva la prueba corta.
7. Las pruebas citadas del Hecho 8 y de los Lemas S y S′ usan palabras compatibles. Ahora lo dice.
8. Faltaban las definiciones de «compatible» y del «caso» del §7 (c).
9. La cuenta del Lema H no usa el peso de $z$. Ahora lo dice.
10. Una frase sobre letras sueltas de $W_6$ sugería una causa falsa. Ya no está.
11. Chocaban dos nombres. Ahora $z$ es «letra agregada» y el prefijo malo es $M$.
12. El punto «Reducción» del resumen no pedía una familia cerrada.
13. La frase sobre 11 puntos depende de la lista de la nota anterior. Ahora lo dice.
14. Dos frases flojas del §1 y del Lema H′.

**Datos nuevos del revisor.** Salen de sus programas. Nadie los repitió. No son teoremas. Están en el §6 de la revisión.

- *El límite (b) es solo de $c=6$.* Sea $c\ge 7$. Si $W_{c-2}$ no tiene parejas, $W_{c-1}$ tiene exactamente dos y $W_c$ exactamente tres, alguna lista universal tiene cadena. La base son 355 275 casos, con $c\le 13$.
- *Consecuencia de ese dato.* En un primer prefijo malo con la cima en exactamente tres ternas, $W_{c-1}$ tiene tres parejas o más, o $W_{c-2}$ tiene alguna. Con 8 puntos o más sale del dato y del Teorema T′. Con 7 puntos sale de la lista de los seis malos mínimos.
- *Cuatro parejas arriba.* Los 109 200 casos irreducibles tienen cadena desde alguna lista (§6 de esta nota).
- *El límite (a) es de un solo paso.* Con tres parejas en $W_{c-1}$ y a lo sumo dos en $W_c$, un caso falla solo si ninguna lista universal continúa en $W_{c-1}$. Eso pasa en 4 de 105 palabras con $c=8$, en 30 de 420 con $c=9$ y en 126 de 1260 con $c=10$. El revisor lo comprobó con $c$ de 7 a 10.
- *$U_0$ en la familia de T′.* Entre todos los casos, $U_0$ no tiene cadena en 8, 30, 72, 140, 240 y 378 casos, con $c$ de 6 a 11.

**Qué no revisó.** El control del autor y su registro. Las pruebas de los resultados citados: leyó los enunciados y partes de las pruebas. Las listas de 9, 10 y 11 puntos. Los recorridos de dos pasos con $c=9$ y $c=10$.

**Cambios posteriores.** La nota cambió dos veces durante la revisión. El revisor releyó la última versión, con este §10 y con el párrafo de cuatro parejas arriba. No halló cambios en enunciados ni en pruebas. Pidió seis ajustes menores en este §10. Están aplicados. Después cambiaron tres cosas. Se agregó el registro del control (objeción 3). La parte 4 del control cambió su orden de búsqueda y ahora revisa cada cadena con la definición literal. El registro llega a $c=12$ y no a $c=13$: con $c=13$ la corrida pasaba de cuatro horas. Los §4 y §9 dicen las cifras y los tiempos del registro. El revisor no vio esos cambios. Los enunciados y las pruebas no cambiaron.
