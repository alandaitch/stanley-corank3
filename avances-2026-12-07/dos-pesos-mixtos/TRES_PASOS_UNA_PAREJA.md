# Tres pasos con una pareja abajo: la lista ordenada

*22 de diciembre de 2026. Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.*

Esta nota sigue a [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md) y a [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md). Usa su modelo: orden por peso puro y pila de un lado. No trata pesos generales ni rectas largas.

## Resumen

- **Proposición U′ (§2; a mano).** Supongamos que $W_{c-2}$ tiene una sola pareja, $\{p,q\}$, con $p<q$. Entonces toda disposición de $W_{c-3}$ continúa en una *lista ordenada*. La lista depende solo de un conjunto $S$ de letras más livianas que $p$. Hay $2^p$ listas.
- **Proposición Q (§3; a mano).** Quitar una letra genérica de una lista ordenada da una lista ordenada. Sea una familia de casos cerrada por quitar letras genéricas. Entonces «toda lista ordenada tiene cadena» vale en toda la familia si vale en sus casos irreducibles. Con a lo sumo dos parejas en $W_{c-1}$ y en $W_c$, esos casos tienen $c\le 13$.
- **Teorema T″ (§4; a mano más cómputo).** Supongamos que $W_{c-2}$ tiene una sola pareja $\{p,q\}$, que $W_{c-1}$ y $W_c$ tienen a lo sumo dos, y que $\{p,q\}$ no es una pareja de $W_c$. Entonces toda lista ordenada tiene una cadena hasta $W_c$. La base son 1 490 134 casos irreducibles y 12 209 246 listas.
- **Consecuencia 14 (§5).** Con esas palabras, toda disposición de $W_{c-3}$ llega a $W_c$ en tres pasos.
- **Consecuencia 15 (§5).** Sea un primer prefijo malo con la cima en exactamente dos ternas. Entonces $W_{c-2}$ tiene dos parejas o más. Dicho con puntos: el punto $c-2$ cierra dos ternas o más. Usa la Consecuencia 13 de [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md). Sin esa nota queda la forma débil: $W_{c-1}$ tiene tres parejas o más, o tiene exactamente dos y $W_{c-2}$ tiene dos o más.
- **Límites (§6; datos).** Si $\{p,q\}$ es una pareja de $W_c$, hay listas ordenadas sin cadena. Con $S$ en el orden de la disposición, y no en orden creciente, hay listas sin cadena. Con dos parejas en $W_{c-2}$ hay disposiciones sin continuación. Con tres parejas en $W_{c-1}$ o en $W_c$ hay listas ordenadas sin cadena (dato del revisor).
- **Revisión (§8).** Otra instancia de IA revisó las pruebas y repitió la base con programas propios. No halló errores. Ninguna cifra difiere. Hizo 10 objeciones: 2 medias y 8 menores. Están aplicadas.

**Alcance.** No prueba que la cima de un primer prefijo malo esté en tres ternas o más. Falta el caso de dos parejas o más en $W_{c-2}$. Tampoco prueba la cima llena ni T3-D.

## 1. Marco

Las definiciones son las de [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §1: palabra, disposición, prefijo, orden de Gale, servir y transición. Las palabras son *abstractas*: no pedimos que vengan de un sistema de ternas. Repetimos lo que más se usa.

- *Palabra.* $W_m$ tiene las letras $0,\dots,m-1$ y un emparejamiento parcial. El rótulo es el rango de peso.
- *Servir.* Sea $g$ la letra nueva. Un prefijo nuevo $V$ sirve a un prefijo viejo $P$ si (i) $|V|=|P|$ y $P\preceq V$, o (ii) $|V|=|P|+1$ y $V\preceq P\cup\{g\}$.
- *Transición.* $D\to E$ si cada prefijo de $D$ tiene un servidor en $E$. El prefijo vacío y el total siempre tienen servidor.
- *La pareja de abajo.* $W_{c-2}$ tiene exactamente una pareja, $\{p,q\}$, con $p<q\le c-3$. La letra $c-3$ es la letra nueva de $W_{c-2}$. Puede ser $q$ o no.
- *Lista ordenada.* Sea $S$ un subconjunto de $\{0,\dots,p-1\}$. La lista $L_S$ tiene tres partes: las letras de $S$ en orden creciente, el bloque $[p\,q]$, y las demás letras de $W_{c-2}$ en orden creciente. Es una disposición de $W_{c-2}$.
- *Caso.* Es un número $c\ge 4$, una pareja $\{p,q\}$ y dos palabras $W_{c-1}$ y $W_c$. Una lista $L_S$ *tiene cadena* si hay disposiciones $B$ de $W_{c-1}$ y $E$ de $W_c$ con $L_S\to B\to E$.
- *Caso excluido.* $\{p,q\}$ es una pareja de $W_c$. En un sistema de ternas no pasa: las ternas $\{p,q,c-2\}$ y $\{p,q,c\}$ compartirían dos puntos.
- *Falla de dos pasos.* Es la definición de [Dos pasos con la pareja pesada alta](DOS_PASOS_PAREJA_ALTA.md), §1. Ahí $W_c$ tiene exactamente dos parejas. Una disposición $C$ de $W_{c-2}$ es una falla de dos pasos si tiene continuación en $W_{c-1}$ y ninguna continuación suya sigue en $W_c$. La hipótesis (H) es de esa misma nota: vale en todo sistema de ternas. Esta definición se usa solo en el §5 y en el §7.

*Ejemplo.* Con $c=11$, $p=1$ y $q=8$ hay dos listas: $L_\emptyset=[1\,8]\;0\;2\;3\;4\;5\;6\;7$ y $L_{\{0\}}=0\;[1\,8]\;2\;3\;4\;5\;6\;7$.

*Nombres.* Los nombres de los enunciados valen dentro de esta nota. La numeración de las consecuencias sigue la de las notas anteriores.

Usamos tres hechos del orden de Gale. (G1) es (O1) de [Dos pasos con la pareja pesada alta](DOS_PASOS_PAREJA_ALTA.md), §1. (G2) es (O2) de esa nota, dicho con una biyección.

- *(G1)* Sea $z$ una letra fuera de $X$ y de $Y$. Entonces $X\preceq Y$ equivale a $X\cup\{z\}\preceq Y\cup\{z\}$.
- *(G2)* Supongamos que hay una biyección $\varphi$ de $X$ en $Y$ con $a\le\varphi(a)$ para toda letra $a$. Entonces $X\preceq Y$. La razón: toda letra de $X$ sobre un umbral va a una letra de $Y$ sobre ese umbral.
- *(G3)* Sea $R$ un conjunto de letras y sea $R_m$ el conjunto de sus $m$ letras más livianas. Entonces $R_m\preceq Y$ para todo subconjunto $Y$ de $R$ con $m$ letras. La razón: la $i$-ésima letra de $R_m$ no pesa más que la $i$-ésima de $Y$. Es (G2).

## 2. La Proposición U′: toda disposición continúa en una lista ordenada

Sea $D$ una disposición de $W_{c-3}$. La palabra $W_{c-3}$ tiene cualquier emparejamiento. La letra $p$ es una letra de $W_{c-3}$, porque $p\le c-4$. Sea $b^*$ el primer bloque de $D$ con una letra mayor o igual que $p$. Sea $S(D)$ el conjunto de las letras de los bloques anteriores a $b^*$. Todas son menores que $p$.

**Proposición U′ (lista ordenada; a mano).** Supongamos que $W_{c-2}$ tiene una sola pareja, $\{p,q\}$. Sea $D$ una disposición de $W_{c-3}$ y sea $S=S(D)$. Entonces $D\to L_S$.

*Prueba.* La letra nueva es $c-3$. Sea $k=|S|$. Sea $R$ el conjunto de las letras de $W_{c-2}$ fuera de $S\cup\{p,q\}$. Sea $S_j$ el conjunto de las $j$ letras más livianas de $S$, y $R_m$ el de las $m$ más livianas de $R$. Los prefijos de $L_S$ son los $S_j$, con $j\le k$, y los $S\cup\{p,q\}\cup R_m$.

Sea $P$ un prefijo de $D$, ni vacío ni total. Es una unión de bloques iniciales. Entonces $P\subseteq S$, o $P$ contiene a $S$ y a $b^*$.

- *$P\subsetneq S$.* Sea $j=|P|<k$. Tomamos $V=S_{j+1}$. Sea $s$ la letra de $S_{j+1}$ que no está en $S_j$. Por (G3), $S_j\preceq P$: la $i$-ésima letra de $S_j$ va a la $i$-ésima de $P$. A esa biyección le agregamos $s\mapsto c-3$. Vale $s<c-3$, y $c-3$ no está en $P$. Por (G2), $S_{j+1}\preceq P\cup\{c-3\}$. Es la regla (ii).
- *$P=S$.* Tomamos $V=S$. Es la regla (i).
- *$P$ contiene a $S$ y a $b^*$.* Sea $P'=P\setminus S$ y sea $m=|P'|-1\ge 0$. Tomamos $V=S\cup\{p,q\}\cup R_m$. Tiene $|P|+1$ letras. Hay que ver $V\preceq P\cup\{c-3\}$. Por (G1) alcanza con $A\preceq X$, donde $A=\{p,q\}\cup R_m$ y $X=P'\cup\{c-3\}$.

Armamos la biyección de (G2). Mandamos $p$ y $q$ a dos letras de $X$ que no pesan menos. Las otras $m$ letras de $X$ tienen que estar en $R$: entonces (G3) manda $R_m$ a ellas.

Primero elegimos $h$. El bloque $b^*$ tiene una letra mayor o igual que $p$, y está en $P'$. Si $p\notin P'$, sea $h$ una letra de $P'$ mayor que $p$. Si además $q\notin P'$, es $h\ne q$.

| Caso | $\varphi(p)$ | $\varphi(q)$ | Letras de $X$ que quedan |
|---|---|---|---|
| $p\in P'$, y $q\in P'$ o $q=c-3$ | $p$ | $q$ | $X\setminus\{p,q\}$ |
| $p\in P'$, $q\notin P'$, $q\ne c-3$ | $p$ | $c-3$ | $P'\setminus\{p\}$ |
| $p\notin P'$, $q\in P'$ | $c-3$ | $q$ | $P'\setminus\{q\}$ |
| $p\notin P'$, $q=c-3$ | $h$ | $q$ | $P'\setminus\{h\}$ |
| $p\notin P'$, $q\notin P'$, $q\ne c-3$ | $h$ | $c-3$ | $P'\setminus\{h\}$ |

En cada fila las imágenes no pesan menos: $p<h$, y toda letra es menor o igual que $c-3$. Las letras que quedan son $m$, y no son de $S$, ni $p$, ni $q$. Son letras de $W_{c-2}$. Entonces están en $R$. En la primera fila, si $q\ne c-3$, entre ellas está $c-3$, que es de $R$. Si $q=c-3$, no está.

Falta ver que $V$ es un prefijo de $L_S$: hace falta $m\le|R|$. Vale porque $|V|=|P|+1\le c-2$. $\square$

*Lectura.*

- La lista depende solo del conjunto $S(D)$. Las listas son $2^p$, una por cada subconjunto de $\{0,\dots,p-1\}$. Con $p=0$ hay una sola: $[0\,q]$ y después las demás letras en orden creciente.
- El orden de $S$ dentro de $D$ no importa. La regla (ii) deja poner $S$ en orden creciente. El §6 muestra que eso hace falta.
- La Proposición U de [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7, es el caso sin parejas en $W_{c-2}$. Ahí toda disposición continúa en $c-2$ listas fijas.
- Con dos parejas en $W_{c-2}$ no hay nada parecido: hay disposiciones sin continuación (§6).

## 3. La reducción a casos irreducibles

Sea un caso $(c,p,q,W_{c-1},W_c)$.

- Una letra $z$ es *genérica* si $z\le c-4$, $z$ no es $p$ ni $q$, y $z$ está suelta en $W_{c-1}$ y en $W_c$.
- *Quitar* $z$: se borra de las tres palabras y las letras mayores bajan un rótulo. Queda un caso con $c-1$. Las parejas se conservan, con los rótulos nuevos. $W_{c-2}$ sigue con una sola pareja.
- Un caso es *irreducible* si no tiene letras genéricas. O sea: toda letra de $0$ a $c-4$ distinta de $p$ y de $q$ está en una pareja de $W_{c-1}$ o de $W_c$.

**Proposición Q (quitar una letra genérica; a mano).** Sea un caso con una letra genérica $z$. Supongamos que en el caso sin $z$ toda lista ordenada tiene cadena. Entonces en el caso toda lista ordenada tiene cadena.

*Prueba.* Sea $L_S$ una lista del caso. Quitamos $z$. Las letras de $S$ distintas de $z$ siguen en orden creciente y siguen más livianas que $p$. Las letras del final siguen en orden creciente. Queda una lista ordenada $L'$ del caso sin $z$. Por hipótesis hay una cadena $L'\to B'\to E'$.

Subimos un rótulo las letras mayores o iguales que $z$. Las transiciones se conservan: el cambio de rótulos respeta el orden. Sea $Q_0$ el prefijo de $L'$ formado por los bloques anteriores al lugar de $z$ en $L_S$. Poner $z$ justo después de $Q_0$ da $L_S$. La letra $z$ pesa menos que $c-2$ y que $c-1$, las letras nuevas de las dos transiciones. El corolario del Lema H de [Tres pasos](TRES_PASOS_DOS_PAREJAS.md), §2, da una cadena $L_S\to B\to E$. Ahí $B$ y $E$ son $B'$ y $E'$ con el bloque $z$ agregado. Son disposiciones de $W_{c-1}$ y de $W_c$, porque $z$ está suelta en las dos. $\square$

**Cota.** Sea un caso irreducible, con a lo sumo dos parejas en $W_{c-1}$ y dos en $W_c$. Las letras de $0$ a $c-4$ son $c-3$. Salvo $p$ y $q$, están todas en esas parejas. Las parejas tienen a lo sumo 8 letras. Entonces $c-5\le 8$, o sea $c\le 13$. Si $q=c-3$, la cuenta da $c-4\le 8$, o sea $c\le 12$.

*Observación del revisor (sin revisar).* Supongamos que $c-3$ no es $q$ y que está suelta en $W_{c-1}$ y en $W_c$. El revisor argumenta que también se puede quitar: es la última letra de $L_S$, y el Lema H admite el prefijo total. Entonces la cota baja a $c\le 12$ para todo $q$, y la columna $c=13$ de la tabla del §4 sale de la columna $c=12$. Su programa cuenta 745 067 casos de ese tipo, la mitad de la base. Esta nota no usa la observación: su base queda como está.

**Método.** Sea $\mathcal K$ una familia de casos cerrada por quitar letras genéricas, con parejas acotadas. Si toda lista ordenada tiene cadena en los casos irreducibles de $\mathcal K$, toda lista ordenada tiene cadena en todos los casos de $\mathcal K$. Sale de la Proposición Q, por inducción en $c$.

## 4. El Teorema T″

**Teorema T″ (tres pasos con una pareja abajo; a mano más cómputo).** Sea $c\ge 4$. Supongamos que:

1. $W_{c-2}$ tiene exactamente una pareja, $\{p,q\}$;
2. $W_{c-1}$ tiene a lo sumo dos parejas y $W_c$ tiene a lo sumo dos;
3. $\{p,q\}$ no es una pareja de $W_c$.

Entonces toda lista ordenada $L_S$ tiene cadena: hay disposiciones $B$ de $W_{c-1}$ y $E$ de $W_c$ con $L_S\to B\to E$.

No pide compatibilidad entre las palabras, salvo el punto 3. No pide parejas separadas.

*Prueba.* La familia es cerrada por quitar letras genéricas. Quitar una no cambia la cantidad de parejas. Tampoco cambia el punto 3: la letra quitada no está en ninguna pareja. Por la cota, un caso irreducible tiene $c\le 13$. Por el método del §3 alcanza con los casos irreducibles. El [control](control_tres_pasos_una_pareja.cpp) los recorre todos. Para cada lista ordenada busca una cadena y la revisa con la definición literal. Son 1 490 134 casos y 12 209 246 listas. Todas tienen cadena. $\square$

| $c$ | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Casos irreducibles | 32 | 596 | 6540 | 40 896 | 148 815 | 326 205 | 436 590 | 349 020 | 153 090 | 28 350 | 0 |
| Listas ordenadas | 32 | 784 | 11 708 | 101 748 | 523 593 | 1 646 001 | 3 191 670 | 3 717 900 | 2 377 620 | 638 190 | 0 |

El [registro](control_tres_pasos_una_pareja.log) da las cuentas por valor de $p$.

*Tres comprobaciones redundantes.*

- El mismo programa, con la letra `t`, no usa la reducción. Recorre todos los casos con los puntos 1, 2 y 3. Hasta $c=10$ son 9 995 298 casos y 79 406 604 listas. Con $c=11$ son 24 555 024 casos y 342 406 168 listas. Todas tienen cadena. El revisor repitió las dos cuentas con su programa.
- El [segundo control](control_tres_pasos_una_pareja.py) está en Python y usa otra búsqueda. Repite la base hasta $c=9$ y la cuenta directa hasta $c=7$. Las cifras coinciden con las del primero.
- El segundo control comprueba la Proposición U′ con la definición literal: toda disposición de toda palabra $W_{c-3}$, con toda pareja $\{p,q\}$, hasta $c=9$. Son 77 490 ternas con $c=9$.

*Sobre el punto 3.* Sin él el teorema es falso con $c=7$ (§6). En un sistema de ternas vale siempre.

## 5. Consecuencias

**Consecuencia 14 (tres pasos con una pareja abajo).** Con las hipótesis del Teorema T″, toda disposición $D$ de $W_{c-3}$ tiene una cadena $D\to L_S\to B\to E$, con $S=S(D)$. Vale con cualquier emparejamiento de $W_{c-3}$.

*Prueba.* La Proposición U′ da $D\to L_S$. El Teorema T″ da el resto. $\square$

Usamos las palabras de [Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md), §1: sistema, pila, prefijo bueno y primer prefijo malo.

**Consecuencia 15 (cima en dos ternas).** Sea $M$ un primer prefijo malo con cima $c$. Supongamos que la cima está en exactamente dos ternas de $M$.

1. *Forma débil.* $W_{c-1}$ tiene tres parejas o más, o tiene exactamente dos y $W_{c-2}$ tiene dos o más.
2. *Forma fuerte.* $W_{c-1}$ tiene exactamente dos parejas y $W_{c-2}$ tiene dos o más.

Dicho con puntos, la forma fuerte: el punto $c-2$ cierra dos ternas o más.

*De qué depende.* La forma débil usa la Consecuencia 9 de [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md) y el Teorema T″. La forma fuerte usa además la Consecuencia 13 de [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md). Esa nota tiene su revisión aparte.

*Prueba.* La Consecuencia 9 da dos casos: $W_{c-1}$ tiene tres parejas o más, o tiene exactamente dos y $W_{c-2}$ tiene al menos una. La Consecuencia 13 descarta el primer caso: de ahí sale la forma fuerte. Estamos en el segundo caso. Supongamos que $W_{c-2}$ tiene exactamente una pareja, $\{p,q\}$. Entonces $\{p,q,c-2\}$ es una terna. La pareja $\{p,q\}$ no es una pareja de $W_c$: si lo fuera, $\{p,q,c\}$ sería otra terna, con dos puntos en común. Valen las hipótesis del Teorema T″.

El prefijo de los puntos $0,\dots,c-3$ es un prefijo propio de $M$. Es bueno. Su pila termina en una disposición $D$ de $W_{c-3}$. La Consecuencia 14 da $D\to L_S\to B\to E$. Eso es una pila de $M$. Contradice que $M$ es malo. $\square$

**Cuadro de un primer prefijo malo con la cima en dos ternas.** Juntamos las consecuencias 9, 11, 12, 13 y 15. La segunda línea y la tercera dependen de la Consecuencia 13.

- Las dos parejas de $W_c$ están separadas. Sus cuatro puntos son menores o iguales que $c-4$.
- $W_{c-1}$ tiene exactamente dos parejas. Cada una tiene un punto mayor que los cuatro de la cima.
- $W_{c-2}$ tiene dos parejas o más.
- Toda pila del prefijo anterior termina en $C$, $B$, con $C$ una falla de dos pasos.

Hasta 11 puntos no hay ninguno, según la lista de [Once puntos](ONCE_PUNTOS_POR_CAPAS.md).

**Pregunta W.** Sea un sistema de ternas y sea $W_c$ con exactamente dos parejas. ¿Toda falla de dos pasos tiene a lo sumo una pareja en $W_{c-2}$?

- *Qué daría.* Una respuesta afirmativa cierra el cuadro: la cima de un primer prefijo malo estaría en tres ternas o más. La razón: la Consecuencia 15 pide dos parejas en $W_{c-2}$, y la pila termina en una falla de dos pasos.
- *Qué se sabe.* El control inverso de la nota anterior busca las fallas de dos pasos hasta $c=11$. Usa palabras abstractas, con exactamente dos parejas en $W_c$ y con (H). Desde $c=10$ arma las disposiciones con la Consecuencia 12. En todas las fallas, $W_{c-2}$ tiene a lo sumo una pareja. Con $c\le 10$ no tiene ninguna, o tiene la pareja liviana de $W_c$. Con $c=11$ aparecen las primeras con otra pareja: son 224. La búsqueda directa del revisor, sin lemas y sin (H), da las mismas fallas hasta $c=10$.
- *Hace falta «exactamente dos parejas en $W_c$» (dato del revisor).* Con tres parejas en $W_c$ la respuesta es no. Hay 776 fallas en sistemas de ternas con dos parejas en $W_6$, con $c=8$. Con $c=9$ son 36 424. Ejemplo: $W_6=\{0,2\},\{1,3\}$, $W_7=\{0,1\},\{2,4\},\{3,5\}$, $W_8=\{0,4\},\{1,5\},\{2,3\}$ y $C=[0\,2]\;4\;5\;[1\,3]$. Esas fallas no tocan el cuadro: ahí la cima está en dos ternas.
- *Qué no se sabe.* No hay prueba. El dato de $c=11$ ya rompió un enunciado parecido. No extrapolamos.

## 6. Límites

**(a) El punto 3 hace falta.** Con $c=7$ hay dos casos excluidos con una lista sin cadena. Uno es $W_5=\{0,1\}$, $W_6=\{0,4\},\{1,5\}$ y $W_7=\{0,1\},\{2,3\}$. La lista es $[0\,1]\;2\;3\;4$. El otro tiene $W_6=\{0,5\},\{1,4\}$. Son las ternas de palabras de la familia $F$ de [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7, con la pareja liviana de $W_c$ también en $W_{c-2}$. No vienen de un sistema de ternas. En los dos casos, toda disposición de $W_4$ llega igual en tres pasos, por otra continuación. Con $c=8$, 9, 10 y 11 hay 6, 12, 20 y 30 listas sin cadena. Esas cifras cuentan todos los casos excluidos, sin reducción. Hasta $c=10$, todas tienen $p=0$, $q=1$ y $S=\emptyset$ (dato del revisor).

Entre los casos excluidos *irreducibles* solo fallan esos dos de $c=7$. Son 24 988 casos y 113 278 listas, con $c$ de 4 a 11. Lo dan el control y el programa del revisor. Por la Proposición Q, todo caso excluido con una lista sin cadena da uno de esos dos al quitar sus letras genéricas. La razón: los casos excluidos forman una familia cerrada, y la Proposición Q no usa el punto 3.

**(b) Ordenar $S$ hace falta.** Sea la lista con $S$ en el orden de $D$, y no en orden creciente. También es una continuación de $D$. Con $c=8$ hay listas así sin cadena. El segundo control recorre los casos irreducibles de $c=8$, con $S$ en todos los órdenes: de 1 074 837 listas, 892 no tienen cadena. Todas tienen $p=4$ y $|S|=4$. Ninguna de las 892 tiene continuación en $W_7$: el obstáculo es de un paso. Ejemplo: $W_6=\{4,5\}$, $W_7=\{0,1\},\{2,3\}$ y $W_8$ sin parejas. La lista $0\;2\;3\;1\;[4\,5]$ no tiene continuación en $W_7$. La lista ordenada $0\;1\;2\;3\;[4\,5]$ sí: sigue en $[0\,1]\;[2\,3]\;4\;5\;6$.

**(c) Con dos parejas en $W_{c-2}$ no hay Proposición U′.** Acá «dos parejas» es «exactamente dos». Hay disposiciones de $W_{c-3}$ sin continuación. Ejemplo con $c=6$: $W_4=\{0,1\},\{2,3\}$ y $D=0\;2\;1$. Con $c=6$ son 2 de 36 pares de palabra y disposición. Con $c=7$ son 34 de 990. Con $c=8$ son 428 de 20 250.

Entonces un lema de tres pasos con dos parejas en $W_{c-2}$ tiene que pedir que $D$ tenga continuación. Eso no alcanza (dato del revisor). Desde $c=8$ hay disposiciones $D$ con continuación y sin cadena de tres pasos. Ejemplo con $c=8$: $W_5$ sin parejas, $D=0\;1\;2\;3\;4$, $W_6=\{0,4\},\{1,5\}$ y $W_7=\{0,1\},\{2,3\}$. $D$ sigue en $[0\,4]\;2\;3\;[1\,5]$ y en $[0\,4]\;3\;2\;[1\,5]$. Ninguna de las dos sigue en $W_7$. Es la familia $F$ con un punto menos: $D$ es una falla de dos pasos de la ventana anterior. Entonces el lema tiene que pedir una cadena $D\to C\to B$. Con esa hipótesis el revisor no halló fallas hasta $c=9$.

Esos enunciados no pasan por la reducción: quitar una letra no conserva «tiene continuación». El antecedente es [Tres pasos](TRES_PASOS_DOS_PAREJAS.md), §7 (c).

**(d) Con tres parejas el teorema es falso (dato del revisor).** El autor no lo buscó. El revisor sí, con un programa.

- *Tres parejas en $W_{c-1}$.* Con $c=7$ fallan 8468 de 45 240 listas. En sistemas de ternas fallan 925 de 3900. Ninguna de esas listas tiene continuación en $W_{c-1}$. Ejemplo en un sistema: $W_5=\{0,1\}$, $W_6=\{0,3\},\{1,4\},\{2,5\}$ y la lista $[0\,1]\;2\;3\;4$.
- *Tres parejas en $W_c$.* Con $c=6$ fallan 105 de 3432 listas. En sistemas de ternas fallan 12 de 330. Ejemplo en un sistema: $W_4=\{0,1\}$, $W_5=\{0,2\},\{3,4\}$, $W_6=\{0,3\},\{1,5\},\{2,4\}$ y la lista $[0\,1]\;2\;3$.
- El Teorema T también es falso con tres parejas en $W_{c-1}$: ver [Tres pasos](TRES_PASOS_DOS_PAREJAS.md), §7.

## 7. Controles

- [control_tres_pasos_una_pareja.cpp](control_tres_pasos_una_pareja.cpp): `c++ -O2 -std=c++17 -o control_tres_pasos_una_pareja control_tres_pasos_una_pareja.cpp`. Uso: `./control_tres_pasos_una_pareja c [t] [mod res]`. Sin la letra `t` recorre los casos irreducibles. Con `t` recorre todos los casos. `mod res` reparte las palabras $W_{c-1}$ entre procesos. Cuenta aparte los casos excluidos. La base tarda medio minuto. La cuenta directa hasta $c=10$ tarda dos minutos y medio. Con $c=11$ va en dos procesos, `11 t 2 0` y `11 t 2 1`: trece minutos de procesador en total. [Registro](control_tres_pasos_una_pareja.log).
- [control_tres_pasos_una_pareja.py](control_tres_pasos_una_pareja.py): `python3 -B control_tres_pasos_una_pareja.py`. Importa [control_dos_parejas_medio.py](control_dos_parejas_medio.py) y usa su búsqueda. Pide Python 3.10 o posterior. Tarda un minuto y medio. [Registro](control_tres_pasos_una_pareja_py.log).
  - *Parte 1.* Proposición U′ con la definición literal, hasta $c=9$.
  - *Parte 2.* Proposición Q: quitar una letra de una lista ordenada da la lista ordenada del caso menor.
  - *Parte 3.* Base del Teorema T″ hasta $c=9$ y cuenta directa hasta $c=7$. Compara las cifras con las del programa en C++.
  - *Parte 4.* Los límites (a), (b) y (c).
  - *Parte 5.* Las tres ternas de palabras de $c=11$ de la nota anterior: cada lista ordenada y su cadena.

*Las tres ternas de palabras de $c=11$.* La nota anterior halla 224 fallas de dos pasos con una pareja en $W_9$ distinta de la pareja liviana de $W_{11}$. Ahí $W_{11}=\{1,2\},\{3,4\}$. El Teorema T″ las cubre. Las cadenas del registro:

- $W_9=\{0,8\}$, $W_{10}=\{1,5\},\{6,7\}$: $[0\,8]\;1\;2\;3\;4\;5\;6\;7\to[1\,5]\;0\;2\;3\;4\;8\;[6\,7]\;9\to[1\,2]\;0\;5\;[3\,4]\;6\;7\;8\;9\;10$.
- $W_9=\{0,8\}$, $W_{10}=\{2,5\},\{6,7\}$: $[0\,8]\;1\;2\;3\;4\;5\;6\;7\to[2\,5]\;0\;1\;3\;4\;8\;[6\,7]\;9\to[1\,2]\;0\;5\;[3\,4]\;6\;7\;8\;9\;10$.
- $W_9=\{1,8\}$, $W_{10}=\{1,5\},\{6,7\}$, $S=\emptyset$: $[1\,8]\;0\;2\;3\;4\;5\;6\;7\to[1\,5]\;0\;2\;3\;4\;8\;[6\,7]\;9\to[1\,2]\;0\;5\;[3\,4]\;6\;7\;8\;9\;10$.
- Las mismas palabras, $S=\{0\}$: $0\;[1\,8]\;2\;3\;4\;5\;6\;7\to 0\;[1\,5]\;2\;3\;4\;8\;[6\,7]\;9\to 0\;[1\,2]\;5\;[3\,4]\;6\;7\;8\;9\;10$.

## 8. Revisión

Revisó otra instancia de IA, Claude Fable 5.2 (Anthropic), en una sesión separada. Ningún humano revisó la nota ni la revisión. El informe es [REVISION_TRES_PASOS_UNA_PAREJA.md](REVISION_TRES_PASOS_UNA_PAREJA.md). Sus programas y registros están en [revision_tres_pasos_una_pareja](revision_tres_pasos_una_pareja/).

**Independencia.** El revisor no leyó los controles ni sus registros. Escribió sus programas desde el texto de la nota: un núcleo en C++ con la definición literal, y otros en Python. Límite: el autor y el revisor son instancias del mismo modelo. Sus errores pueden coincidir.

**Qué revisó a mano.** Los hechos (G1) a (G3), la Proposición U′ con sus cinco filas, la Proposición Q, la cota, el método, la lógica del Teorema T″ y las Consecuencias 14 y 15. No halló errores en los enunciados ni en las pruebas.

**Qué repitió por cómputo.**

- La base: 1 490 134 casos irreducibles y 12 209 246 listas, todas con cadena. La tabla coincide columna por columna.
- La cuenta directa hasta $c=10$: 9 995 298 casos y 79 406 604 listas. La siguió con $c=11$: 24 555 024 casos y 342 406 168 listas.
- La Proposición U′ con la definición literal hasta $c=11$, fila por fila. La Proposición Q caso por caso hasta $c=8$.
- Las cifras de los límites (a), (b) y (c). Ninguna cifra difiere.

**Objeciones.** Hizo 10: dos de gravedad media y ocho menores. Ninguna cambia un enunciado del cuerpo. Están aplicadas.

1. *Media.* La Consecuencia 15 depende de la Consecuencia 13 de la nota hermana, y el Resumen no lo decía. Ahora tiene una forma débil, sin esa nota, y una forma fuerte.
2. *Media.* La Pregunta W no definía «falla de dos pasos». Ahora el §1 da la definición y la pregunta pide exactamente dos parejas en $W_c$. Con tres parejas la respuesta es no.
3. *Menor.* Dos frases sobre las fallas omitían condiciones: (H), las dos parejas de $W_c$, el uso de la Consecuencia 12 y «distinta de la pareja liviana».
4. *Menor.* En el límite (c), pedir que $D$ tenga continuación no alcanza. Ahora pide una cadena $D\to C\to B$ y cita el antecedente.
5. *Menor.* La línea de la Proposición Q en el Resumen omitía la familia cerrada y la cota de parejas.
6. *Menor.* Las cifras 6, 12 y 20 no decían qué casos cuentan.
7. *Menor.* Las 892 listas del límite (b) no tienen continuación. La nota decía menos.
8. *Menor.* El caso $P\subsetneq S$ citaba (G2) sin dar la biyección.
9. *Menor.* La cota baja a $c\le 12$ con un argumento del revisor. Quedó como observación sin revisar.
10. *Menor.* (G1) y (G2) repiten (O1) y (O2). Ahora lo dice.

**Datos del revisor que la nota usa.** Están marcados como datos del revisor: las fallas con tres parejas en $W_c$ (§5), el ejemplo del límite (c) y el límite (d). Nadie los repitió, salvo lo que dice el punto siguiente.

**Cambios posteriores a la revisión.** El revisor no los leyó.

- La cuenta directa con $c=11$ entró al §4 y al §7. El control y el programa del revisor dan las mismas dos cifras.
- El límite (a) suma la cifra de $c=11$: 30 listas sin cadena. Es del control.
- El límite (a) suma el dato de los casos excluidos irreducibles. El control y el programa del revisor dan las mismas cuentas por $c$. La lectura con la Proposición Q es del revisor.
- El límite (b): el autor comprobó aparte que las 892 listas no tienen continuación en $W_7$. Usó las funciones del segundo control.

**Datos del revisor que la nota no usa.** Son de sus programas. Nadie los repitió.

- Tres pasos por búsqueda directa, con una pareja en $W_{c-2}$: sin fallas hasta $c=9$, incluso en casos excluidos.
- Con $S$ en cualquier orden y $c\le 7$, toda lista tiene cadena. Las 892 fallas de $c=8$ aparecen también con palabras compatibles: son 472.
- De los 1 490 134 casos irreducibles, 1 231 622 tienen las tres palabras compatibles.

**Qué no revisó.** Los controles del autor y sus registros. El censo de fallas con $c=11$, salvo las tres ternas de palabras. Las pruebas de la nota hermana y de las Consecuencias 9, 11 y 12. La cuenta directa con $c\ge 12$.
