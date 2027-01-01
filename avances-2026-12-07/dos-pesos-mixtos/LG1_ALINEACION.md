# LG1: el Lema de alineación y los casos probados

*23 de diciembre de 2026; corregida el 24. Claude Opus 5.5 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general. Tiene una revisión independiente de IA, con sus hallazgos aplicados (§12).*

Modelo: orden por peso puro, ternas y pila de un lado. No trata pesos generales ni rectas largas.

## Alcance

- La nota trata el candidato LG1 de una exploración del 23 de diciembre. Esa exploración trata las cimas maximales. No está en el repositorio.
- LG1 pide una sola pareja en $W_{c-1}$ y la letra $z=c-1$ suelta en $W_c$.
- La nota no prueba LG1. Prueba a mano un lema general y varios casos.
- Las pruebas a mano son candidatas. Una revisión independiente de IA siguió las de la versión del 23.
- Las cifras salen de un solo programa, [control_lg1.cpp](control_lg1.cpp). Su registro es [lg1.log](lg1.log).
- El control recorre $c\le8$. La parte B llega a $c=7$. Con $c=9$ rehace la tabla principal, con dos parejas o más en $W_c$.
- Con $c=9$ cuenta también LG1 sin la hipótesis y la Pregunta de las dos sueltas. Esa pregunta es falsa con $c=9$ (§5.4).

## Resumen

- **Motivación (§1).** La exploración reduce la cima llena a dos clases de cimas. Con la criticidad, la cima llena equivale a una amalgama. LG1 daría un caso de la Pregunta G1.
- **Lema de alineación (§4; a mano; candidato).** Sea $M$ una disposición de $W_{c-1}$ y $h$ una letra suya. Una condición sobre $M$ sin $h$ da una continuación de $M$ en $W_c$.
- **Corolario AL (§4; a mano; candidato).** Sea $D\to M$. Si $M$ sin $n$ continúa en $W'_c$, $D$ tiene cadena.
- **Casos probados (§5; a mano; candidatos).** A lo sumo una pareja en $W_c$, para la Pregunta AL′. Las letras $a$ y $b$ vecinas en $D$. El Lema de la jugada. La reducción por letras genéricas.
- **Un contraejemplo (§5.4; a mano).** La Pregunta de las dos sueltas es falsa con $c=9$. Viene de otra instancia de IA. No toca LG1.
- **Datos (§6).** LG1 no falla en los recorridos. Sin la hipótesis, falla con $c=9$ (§3). La pregunta AL con $h=n$ falla solo con $n-1\in\{a,b\}$. Toda instancia recorrida tiene una cadena alineada, para $D$ o para $D$ invertida.
- **Lo abierto (§7).** LG1 sigue abierto con tres parejas o más en $W_c$. Falta una regla para elegir $M$ y $h$.
- **Antecedentes (§11).** El borrado por hilo es el Lema H′ publicado. La jugada «tirar» es la $B_1$ del Lema S′. El Hecho de la regla (ii) está en el relevo. El Lema del lugar de $z$ sigue la prueba de la Proposición 5 del puente. El Hecho de la vuelta, con $h$ máxima, está en esa prueba.

## 1. Motivación: cimas maximales y amalgama

Esta sección resume la exploración de cimas maximales. Es de Claude Opus 5.6, del 23 de diciembre. La exploración no tiene revisión independiente. La revisión del §12 siguió las pruebas de esta sección. El relevo [CONTINUAR_22.md](CONTINUAR_22.md) la resume en «Cimas maximales y amalgama (exploración del 23)». El punto 11 de «Por dónde continuar» propone probar LG1. Repito acá las dos proposiciones y sus pruebas. Revisé las pruebas a mano. No rehago los datos de la exploración.

*Vocabulario.* Es el de [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §5: el punto 9 y las consecuencias del Lema C.

- $S$ es un sistema de ternas con los puntos $0,\dots,c$. El punto $c$ es el más pesado.
- La *fila* es $R=S\setminus c$. La *cima* es el emparejamiento $\mu$ de $W_c$: las ternas por $c$.
- $L$ es el conjunto de letras sueltas de $W_c$. La cima es *llena* si $L$ es vacío.
- Sea $R$ buena. La cima es *mala* sobre $R$ si $S$ es malo. Entonces $S$ es malo mínimo: sus prefijos propios son prefijos de $R$.
- Un par $uv$ es *libre* en $R$ si ninguna terna de $R$ lo contiene.

**Proposición 1 (de la exploración; a mano).** Fijamos una fila buena $R$. Equivalen:

- toda cima mala sobre $R$ es llena;
- son buenas las cimas de tipo A y las de tipo B.

*Tipo A.* $L$ no es vacío. Cada dos letras de $L$ comparten una terna de $R$.

*Tipo B.* $c$ es par y $L=\{u,v\}$. El par $uv$ es libre en $R$.

*Prueba.* Las cimas de tipo A y B no son llenas. Eso da la ida. Para la vuelta, sea $\mu$ una cima no llena. Sean $u,v\in L$ con $uv$ libre en $R$. Entonces $\mu+uv$ es otra cima. La terna $\{u,v,c\}$ comparte a lo sumo un punto con las demás. Agrandamos $\mu$ así hasta una cima $\mu^*$ maximal entre las no llenas. Sea $L^*$ su conjunto de sueltas.

- Si $L^*$ no tiene pares libres, $\mu^*$ es de tipo A.
- Sea $uv$ un par libre de $L^*$. Por la maximalidad, $\mu^*+uv$ es llena. Entonces $L^*=\{u,v\}$. La paridad de $|L^*|$ es la de $c$. Entonces $\mu^*$ es de tipo B.

En los dos casos $\mu^*$ es buena, por hipótesis. El Lema C de [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §5, quita las ternas por $c$ que sobran. Entonces $\mu$ es buena. $\square$

*Antecedente.* La consecuencia 2 del Lema C usa la misma idea. Allá se define la cima *maximal*. En ella, ningún par libre de $R$ tiene sus dos letras sueltas. La Proposición 1 se queda en las cimas no llenas.

*Cima llena* es también un enunciado. Es la respuesta afirmativa a la Pregunta de paridad del [puente](DOMINANCIA_DE_UN_LADO.md), §8. Dice esto. Sea $U$ un primer prefijo malo. Su punto más pesado comparte una terna con cada otro punto de $U$.

La *criticidad* es el punto 6 de [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §5. Sea $S$ malo y $z$ un punto de su primer prefijo malo. Supongamos que $z$ no es el punto más pesado de $S$. La criticidad dice que $S\setminus z$ es bueno. Allá es un dato de cómputo. No tiene prueba.

**Proposición 2 (de la exploración; a mano).** Supongamos la criticidad. Entonces la cima llena equivale a este enunciado de amalgama:

> (AM) Sea $z$ un punto que no comparte terna con $c$. Si $S\setminus z$ y $S\setminus c$ son buenos, $S$ es bueno.

*Prueba.* Supongamos AM. Sea $U$ un primer prefijo malo, con punto más pesado $c$. $U$ es malo mínimo. Sea $z$ un punto de $U$ sin terna con $c$. $U\setminus c$ es bueno: es un prefijo propio. $U\setminus z$ es bueno, por la criticidad. AM da $U$ bueno. Es absurdo. Entonces no hay tal $z$.

Al revés, supongamos la cima llena. Sean $S$ y $z$ como en AM, y supongamos $S$ malo. $S\setminus c$ es bueno. Entonces todo prefijo propio de $S$ es bueno, y $S$ es malo mínimo. Por la cima llena, $c$ comparte una terna con $z$. Es absurdo. $\square$

La prueba de «cima llena ⇒ AM» no usa la criticidad.

**Qué daría LG1 (de la exploración; a mano).** El enunciado de LG1 está en el §3.

- *Consecuencia.* Supongamos LG1. Sea $z=c-1$ un punto de una sola terna. Supongamos que esa terna no tiene a $c$. Si $S\setminus z$ es bueno, $S$ es bueno.
- *Prueba.* Las palabras $W_k$ con $k\le c-2$ son iguales en $S$ y en $S\setminus z$. Tomamos una pila de $S\setminus z$. Sea $D$ su disposición de $W_{c-2}$ y $E'$ la última. $E'$ es de la palabra de $c$ en $S\setminus z$. Vale $D\to E'$, con letra nueva $c-2$. En $S$, la palabra $W_{c-1}$ tiene una sola pareja: la terna de $z$. En $W_c$, la letra $z$ es suelta. LG1 da $D\to M\to E$. La pila de $S\setminus z$ hasta $D$, con $M$ y $E$, es una pila de $S$. $\square$
- *G1 para el segundo punto más pesado.* Si la terna de $z=c-1$ contiene a $c$, vale la Proposición 4 del puente. Si no, vale la consecuencia. Juntas dan la forma pura de la Pregunta G1 para $z=c-1$.
- *Grado de $c-1$.* Supongamos la criticidad y LG1. Sea $S$ malo mínimo, con $c-1$ sin terna con $c$. Por la criticidad, $S\setminus(c-1)$ es bueno. Con grado 0, el Hecho 6 (c) del puente da $S$ bueno. Con grado 1, la consecuencia da $S$ bueno. Entonces $c-1$ cierra dos ternas o más.

## 2. Marco y definiciones

Uso el modelo del [puente](DOMINANCIA_DE_UN_LADO.md), §3, en el orden por peso puro. Las letras son rangos de peso.

- *Palabra.* $W_k$ es la palabra del centro $k$. Tiene las letras $0,\dots,k-1$. Sus parejas son los $\{x,y\}$ con $\{x,y,k\}$ terna.
- *Disposición.* Es un orden total de los bloques: parejas y letras sueltas. Un *prefijo* es la unión de los primeros bloques. Cuentan el vacío y el total.
- *Orden de Gale.* $X\preceq Y$ si, para todo $\theta$, $X$ tiene a lo sumo tantas letras $\ge\theta$ como $Y$. Con igual tamaño, compara letra a letra en orden creciente.
- *Transición.* Sea $A\to B$ con letra nueva $g$. Cada prefijo $P$ de $A$ tiene un prefijo $V$ de $B$ que lo *sirve*:
  - (i) $|V|=|P|$ y $P\preceq V$, o
  - (ii) $|V|=|P|+1$ y $V\preceq P\cup\{g\}$.
- *Continuación* de $A$: una disposición $B$ con $A\to B$.

*Las tres palabras.* Fijamos $c\ge4$. Sean $n=c-2$ y $z=c-1$.

- $W_{c-2}$ tiene las letras $0,\dots,n-1$ y las parejas $d$.
- $W_{c-1}$ tiene las letras $0,\dots,n$ y una sola pareja $\nu=\{a,b\}$, con $a<b\le n$.
- $W_c$ tiene las letras $0,\dots,n+1$ y las parejas $\mu$. La letra $z$ es suelta.
- $W'_c$ es la palabra de $c$ en $S\setminus z$. Tiene las letras $0,\dots,n$ y las parejas $\mu$.

*Compatibles.* Las palabras dan las ternas $\{x,y,n\}$, $\{a,b,z\}$ y $\{u,v,c\}$, con $\{x,y\}\in d$ y $\{u,v\}\in\mu$. Dos de ellas comparten a lo sumo un punto. Esas ternas forman un sistema. Entonces recorrer palabras compatibles recorre todos los casos de LG1. Consecuencias:

- $\{a,b\}\notin\mu$.
- Si $b=n$, la letra $a$ es suelta en $W_{c-2}$. Si $b<n$, $\{a,b\}\notin d$.
- Una pareja $\{u,n\}$ de $\mu$ pide $u$ suelta en $W_{c-2}$. Una pareja de $d$ no está en $\mu$.

*Instancia y cadena.* Una *instancia* son tres palabras compatibles y una disposición $D$ de $W_{c-2}$. Se pide la *hipótesis*: $D\to E'$ para alguna disposición $E'$ de $W'_c$. Una *cadena* de $D$ es un par $M$, $E$ con $D\to M\to E$. Ahí $M$ es de $W_{c-1}$ y $E$ es de $W_c$.

*Letras nuevas.* En $D\to M$ y en $D\to E'$ la letra nueva es $n$. En $M\to E$ es $z$. En cada caso es la letra más pesada del destino.

*Notación.*

- $X^-$ es $X$ sin su letra más pesada. $P+x$ es $P\cup\{x\}$ y $P-x$ es $P\setminus\{x\}$.
- $M-n$ es $M$ sin la letra $n$. Si $n$ está en la pareja, $a$ queda suelta en su lugar.
- $D-x$ es $D$ sin la letra $x$. Su palabra destino es $W'_c$ sin $x$.
- Escribimos $P\rhd V$ en dos casos: $|V|=|P|$ y $P\preceq V$; o $|V|=|P|+1$ y $V^-\preceq P$.

*Inversión* (puente, §3). Leer al revés las dos disposiciones conserva la transición. Entonces $D$ cumple la hipótesis si y solo si $D$ invertida la cumple. Y $D$ tiene cadena si y solo si $D$ invertida la tiene.

*Subcaso.* Una instancia está en el *subcaso* si $n-1\notin\{a,b\}$. Tiene dos formas: $b\le n-2$, o $b=n$ con $a\le n-2$.

## 3. LG1 y la Pregunta AL′

**LG1 (candidato de la exploración).** Sea $D$ una disposición de $W_{c-2}$, alcanzable o no. Supongamos $D\to E'$, con $E'$ una disposición de $W'_c$. Entonces hay disposiciones $M$ de $W_{c-1}$ y $E$ de $W_c$ con $D\to M\to E$.

- *Una pareja hace falta.* Con dos parejas en $W_{c-1}$ hay un contraejemplo: §8, fila 11. Es de la exploración. El relevo lo registra.
- *La hipótesis hace falta.* La exploración informó fallas sin ella. La revisión independiente las rehízo ([registro.txt](revision_lg1_alineacion/registro.txt), orden `nueve 1`). El control también (§6.1).
  - Con $c\le8$ no hay fallas. Toda $D$ compatible tiene cadena, con la hipótesis o sin ella.
  - Con $c=9$, y dos parejas o más en $\mu$, hay 9984 fallas. Son 576 con tres parejas y 9408 con cuatro.
  - Ejemplo: $d$ vacío, $\nu=\{6,7\}$, $\mu=\{01,25,36,47\}$ y $D=0\;2\;3\;4\;6\;1\;5$. $D$ no continúa en $W'_9$.
  - Hay 48 disposiciones $M$ con $D\to M$. Ninguna continúa en $W_9$. El control lo comprueba con la definición literal.

*$M$ de AL.* Es una disposición $M$ de $W_{c-1}$ con $D\to M$ tal que $M-n$ tiene continuación en $W'_c$. En el subcaso la llamamos también *$M$ de AL′*.

**Pregunta AL′.** Sea una instancia en el subcaso. ¿Tiene una $M$ de AL?

Un sí da la cadena de $D$, por el Corolario AL (§4). La misma pregunta, en toda instancia, es la *pregunta AL con $h=n$*. Fuera del subcaso tiene fallas (§6.1).

## 4. Herramientas, Lema de alineación y Corolario AL

### 4.1. Herramientas

**Hecho de la regla (ii) (a mano).** Sea $A\to B$ con letra nueva $g$, la más pesada de $B$. Entonces $V$ sirve a $P$ si y solo si $P\rhd V$.

*Prueba.* Con $|V|=|P|$ no hay nada que probar. Sea $|V|=|P|+1$. Ordenamos $V$ y $P+g$ de menor a mayor. Con igual tamaño, $\preceq$ compara letra a letra en ese orden. La última letra de $P+g$ es $g$. La última letra de $V$ no supera a $g$. Las demás letras de $V$ forman $V^-$. Entonces $V\preceq P+g$ equivale a $V^-\preceq P$. $\square$

*Estado.* No es nuevo. Está en el relevo, en «Ideas y datos sin revisar». Su nombre ahí es «La regla (ii), dicha de otro modo». Está también en el primer párrafo de [G1_PAREJAS.md](G1_PAREJAS.md).

**Lema del lugar de $z$ (de la exploración; a mano).** Sea $M$ una disposición de $W_{c-1}$ y $E_0$ una de $W'_c$. Sea $Q$ un prefijo de $E_0$. Sea $E$ la disposición $E_0$ con el bloque $z$ justo después de $Q$. Entonces $M\to E$ si y solo si cada prefijo $X$ de $M$ cumple alguna de estas:

- *temprana:* hay un prefijo $V\subseteq Q$ de $E_0$ con $X\rhd V$;
- *tardía:* hay un prefijo $V\supseteq Q$ de $E_0$ con $V\rhd X$.

*Prueba.* Los prefijos de $E$ son los $V\subseteq Q$ y los $V+z$ con $V\supseteq Q$. Ahí $V$ recorre los prefijos de $E_0$. La letra $z$ es la más pesada de $E$. Sea $U$ un prefijo de $E$. Por el hecho anterior, $U$ sirve a $X$ si y solo si $X\rhd U$. Sea $U=V+z$.

- Si $|U|=|X|$, la condición $X\preceq V+z$ equivale a $X^-\preceq V$.
- Si $|U|=|X|+1$, la condición $(V+z)^-\preceq X$ dice $V\preceq X$.

En los dos casos, $X\rhd V+z$ equivale a $V\rhd X$. $\square$

*Estado.* Es el Lema 1 de la exploración, dicho con $\rhd$. *Antecedentes:* la prueba de la Proposición 5 del puente, §6, ya separa así los prefijos. Allá son los contenidos en $Q$ y los $V+z$ con $V\supseteq Q$. Después vino el Criterio de [G1_PAREJAS.md](G1_PAREJAS.md), §2. Separa igual los cortes antes y después de la frontera de $z$. En los dos, $M$ es una construcción fija. *Lectura:* antes de $z$, $E_0$ va por encima de $M$. Después va por debajo.

**Hecho de la vuelta (a mano).** Sean $Y\rhd V$ y $h\notin Y$. Si $|V|=|Y|+1$, supongamos además $\max V\le h$. Entonces $V\rhd Y+h$.

*Prueba.* Caso $|V|=|Y|$. Vale $|Y+h|=|V|+1$. Hay que ver $(Y+h)^-\preceq V$. Si $h$ supera a toda letra de $Y$, $(Y+h)^-$ es $Y$. Si no, sale de $Y$ cambiando $\max Y$ por $h$, más liviana. En los dos casos $(Y+h)^-\preceq Y\preceq V$.

Caso $|V|=|Y|+1$. Vale $|Y+h|=|V|$. Contamos letras de rango $\ge\theta$. $V$ tiene las de $V^-$, más una si $\max V\ge\theta$. $Y+h$ tiene las de $Y$, más una si $h\ge\theta$. Como $V^-\preceq Y$ y $\max V\le h$, vale $V\preceq Y+h$. $\square$

*Estado.* Nuevo con $h$ cualquiera, según la búsqueda del §11. Con $h$ la letra más pesada, la cuenta ya está publicada. Está en la prueba de la Proposición 5 del puente, §6. Son sus casos «servía con (i)» y «servía con (ii)» del prefijo $S_j\cup\{b\}$. Ahí $h=b$.

**Lema H (publicado).** Es el Lema H de [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §2. Sea $A\to B$ con letra nueva $g$. Sea $x$ una letra agregada, más liviana que $g$. Sea $Q$ un prefijo de $A$ y $Q'$ un servidor suyo en $B$. Ponemos $x$ justo después de $Q$ en $A$ y de $Q'$ en $B$. Entonces la transición vale.

**Lema H′ (publicado; borrado por hilo).** Está en la misma nota y sección. Sea $A\to B$ con letra nueva $g$. Sea $x$ suelta en $A$ y en $B$. Sean $\alpha$ y $\beta$ los prefijos anteriores a $x$ en $A$ y en $B$. Si $\beta$ sirve a $\alpha$, vale $A-x\to B-x$.

*Otra prueba, con $\rhd$ (a mano).* Suponemos $g$ la más pesada de $B$. Los prefijos de $B$ están encajados. Vale $|\alpha|\le|\beta|\le|\alpha|+1$. Los prefijos de $A-x$ son los $P\subseteq\alpha$ y los $P-x$ con $P\supsetneq\alpha$. Sea $P$ un prefijo de $A$ y $V$ un servidor suyo en $B$.

- *$P\subsetneq\alpha$.* Vale $|V|\le|P|+1\le|\alpha|\le|\beta|$. Entonces $V\subseteq\beta$, y $V$ es prefijo de $B-x$.
- *$P=\alpha$.* Lo sirve $\beta$, prefijo de $B-x$.
- *$P\supsetneq\alpha$ y $V\supsetneq\beta$.* Entonces $x\in P$ y $x\in V$. Si $P\preceq V$, vale $P-x\preceq V-x$: $x$ resta lo mismo en cada umbral. Sea $V^-\preceq P$. Si $x\ne\max V$, quitamos $x$ de $V^-$ y de $P$. Si $x=\max V$, $(V-x)^-$ es $V^-$ sin su máximo. Su letra $i$-ésima no supera a la de $P$, ni a la de $P-x$. En los dos casos $(V-x)^-\preceq P-x$.
- *$P\supsetneq\alpha$ y $V\subseteq\beta$.* Por tamaños, $V=\beta$ y $P=\alpha+x$. Entonces $P-x=\alpha$, y lo sirve $\beta$. $\square$

*Estado.* No es nuevo. La exploración privada lo llamó «Lema H al revés» y lo creyó nuevo. Es el Lema H′. La prueba publicada es más corta y no pide que $g$ sea la más pesada.

**Criterio del hilo (publicado).** Es el «Criterio» de [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md), §6. Sea $x$ suelta en $D$ y en $\mu$. Decimos que $x$ está *en un hilo* de $D\to E'$ en este caso. El prefijo anterior a $x$ en $E'$ sirve al anterior a $x$ en $D$. Es un hilo de un paso, en el sentido del Hecho 7 del puente. El criterio dice esto. Supongamos que $D-x$ tiene continuación. Entonces $x$ está en un hilo de alguna continuación de $D$. Y vale la recíproca. Una dirección es el Lema H. La otra es el Lema H′. Allá se dice para $C\to B$ y letras genéricas. La prueba es la misma.

### 4.2. Lema de alineación

*Aviso de nombre.* Acá «alineación» dice esto: $z$ entra en $E$ donde $h$ estaba en $M$. En [Una pareja en el origen](UNA_PAREJA.md), «pareja alineada» es otra cosa. La idea «Alineación» del relevo también es otra.

**Lema de alineación (a mano; candidato).** Sea $M$ una disposición de $W_{c-1}$ y $h$ una letra suya.

- Sea $D''$ la disposición $M$ sin $h$. Si $h$ es suelta, se quita su bloque. Si está en la pareja, su compañera queda suelta en ese lugar.
- Sea $R$ el prefijo de $D''$ en el lugar de $h$. Son las letras anteriores a $h$ en $M$. Si $h$ está en la pareja, $R$ incluye a su compañera.
- Un prefijo de $D''$ es *tardío* si contiene a $R$.
- Sea $E_0$ una disposición de $W'_c$.

Supongamos dos condiciones:

- (a) sea $Y$ un prefijo de $D''$, salvo el total; algún prefijo $V$ de $E_0$ cumple $Y\rhd V$;
- (b) si $Y$ es tardío, ese $V$ cumple $|V|=|Y|$ o $\max V\le h$.

Sea $Q$ el $V$ elegido para $R$. Si $R$ es el total de $D''$, sea $Q=E_0$ entera. Sea $E$ la disposición $E_0$ con $z$ justo después de $Q$. Entonces $M\to E$.

*Prueba.* Usamos el Lema del lugar de $z$. Los prefijos de $E_0$ están encajados. Los prefijos de $M$ son de dos clases.

- *Prefijos sin $h$.* Son los prefijos $Y\subseteq R$ de $D''$. Si $h$ está en la pareja, $Y\ne R$.
  - Para $Y=R$ vale $R\rhd Q$. Si $R$ es el total, vale porque $Q^-=\{0,\dots,n-1\}$ es el más liviano.
  - Para $Y\subsetneq R$, (a) da $V$ con $Y\rhd V$. Vale $|V|\le|Y|+1\le|R|\le|Q|$. Entonces $V\subseteq Q$.
  - En los dos casos vale la condición temprana.
- *Prefijos con $h$.* Son los $Y+h$, con $Y$ tardío.
  - Si $Y$ es el total, $Y+h$ es el total de $M$. Sirve $V=E_0$ entera: es igual a $Y+h$ y contiene a $Q$.
  - Si $Y=R$, tomamos $V=Q$.
  - Si no, (a) y (b) dan $V$. Vale $|V|\ge|Y|\ge|R|+1\ge|Q|$. Entonces $V\supseteq Q$.
  - En los dos últimos casos, (b) y el Hecho de la vuelta dan $V\rhd Y+h$.
  - En los tres casos vale la condición tardía. $\square$

*Estado.* Nuevo, según la búsqueda del §11.

*Caso $h=n$.* Toda letra de $E_0$ pesa a lo sumo $n$. Entonces (b) vale siempre. Por el Hecho de la regla (ii), (a) dice $D''\to E_0$, con letra nueva $n$.

**Corolario AL (a mano; candidato).** Sea $D\to M$. Si $M-n$ tiene continuación en $W'_c$, $D$ tiene cadena.

*Prueba.* Sea $M-n\to E_0$. Tomamos $h=n$ en el lema. Vale $D''=M-n$. Por el caso $h=n$, valen (a) y (b). El lema da $M\to E$. $\square$

*Lectura.* Si $n$ es suelta y última en $M$, $R$ es el total. Entonces $E$ es $E_0$ seguida de $z$.

*Estado.* Nuevo, según la búsqueda del §11. Generaliza el paso de $z$ a $c$ de la Proposición 5 del puente. Allá $M$ es $D$ con $[a\,n]$ en el lugar de $a$, y $E_0=E'$. [G1_PAREJAS.md](G1_PAREJAS.md), §2, extiende ese paso a $W_{c-2}$ con parejas. Ahí $M-n$ es $D$ partida. Acá $M$ es cualquiera.

**Ejemplo (control, «Ejemplo del Lema de alineacion»).** Sea $c=7$, con $\nu=\{3,4\}$ y $\mu=\{03,14,25\}$. Sea $D=3\;0\;1\;2\;4$. $D$ tiene dos continuaciones en $W'_7$. Hay 46 disposiciones $M$ con $D\to M$. Ninguna cumple la condición del Corolario AL. Con $h=4$ sirve $M=[3\,4]\;0\;1\;2\;5$.

- $D''=3\;0\;1\;2\;5$ y $R=\{3\}$. Todos los prefijos no vacíos son tardíos.
- Sea $E_0=[0\,3]\;[1\,4]\;[2\,5]$. Valen $\{3\}\rhd\{0,3\}$ y $\{0,3\}\rhd\{0,3\}$.
- Valen también $\{0,1,3\}\rhd\{0,1,3,4\}$ y $\{0,1,2,3\}\rhd\{0,1,3,4\}$.
- Los $V$ de la segunda forma de $\rhd$ tienen máximo 3 y 4. Ninguno supera a $h=4$.
- Entonces $Q=\{0,3\}$ y $E=[0\,3]\;6\;[1\,4]\;[2\,5]$.

El control comprueba $D\to M$ y $M\to E$ con la definición.

## 5. Casos probados

### 5.1. Casos citados

- *A lo sumo una pareja en $W_c$.* El Hecho 8 del puente da $D\to M$ para toda $D$. Da también $M\to E$ para toda $M$. No usa la hipótesis.
- *Dos parejas en $W_c$.* Es el Lema S′ de [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7. Tampoco usa la hipótesis.
- *$b=n$ y $W_{c-2}$ sin parejas.* Sea $M$ la lista $D$ con $[a\,n]$ en el lugar de $a$. Vale $D\to M$: es el caso «pareja $\{x,g\}$» del Hecho 8. Además $M-n=D$, que continúa en $E'$. El Corolario AL da la cadena. Es el paso de la Proposición 5 del puente. Esa $M$ es también la $B_0$ de la prueba del Lema S′.

### 5.2. A lo sumo una pareja en $W_c$, para la Pregunta AL′

**Proposición 3 (a mano; candidata).** Si $W_c$ tiene a lo sumo una pareja, toda $D$ tiene una $M$ de AL. No hacen falta la hipótesis ni el subcaso.

*Prueba.* El Hecho 8 del puente vale para $W_{c-2}$ y $W_{c-1}$, con $g=n$. Su hipótesis de peso vale. Si $n\notin\nu$, las letras de $\nu$ pesan menos que $n$. Da $M$ con $D\to M$. Sea $B=M-n$. $B$ no es la disposición de un centro. Igual sirve la prueba del Hecho 8, con $W'_c$ y letra nueva $n$. Da $E''$ con $B\to E''$. La prueba usa tres cosas:

- las letras de $W'_c$ son las de $B$ más $n$;
- una pareja de $\mu$ sin $n$ tiene sus letras en bloques distintos de $B$. La única pareja posible de $B$ es $\{a,b\}$, y $\{a,b\}\notin\mu$;
- toda letra de $B$ pesa menos que $n$. Entonces no aparece el caso $y>g$. $\square$

*Control.* La parte C arma $M$ y $E''$ para toda $D$, con $c\le8$ (§6.3).

### 5.3. Las vecinas

**Observación de las vecinas (a mano; candidata).** Sea una instancia con $W_{c-2}$ sin parejas y $b<n$. Si $a$ y $b$ son vecinas en $D$, $D$ tiene cadena. Sirve $E=E'\,z$, para toda continuación $E'$ de $D$.

*Prueba.* Sea $M$ la lista $D$ con $a$ y $b$ unidas en un bloque. Al final de $M$ va $n$.

- *$D\to M$.* Un prefijo de $D$ que no corta entre $a$ y $b$ es prefijo de $M$. Sirve por (i). Sea $P$ el prefijo que corta entre ellas, y $q$ la segunda de las dos. Entonces $P+q$ es prefijo de $M$. Vale $P+q\preceq P+n$, porque $q<n$. Sirve por (ii).
- *Continuación.* $M-n$ es $D$ con $a$ y $b$ unidas. Sus prefijos son prefijos de $D$. Los sirven los mismos prefijos de $E'$. Entonces $M-n\to E'$.

El Corolario AL da la cadena. Acá $n$ es suelta y última en $M$. Entonces $E=E'\,z$. $\square$

*Estado.* Unir dos letras vecinas conserva la continuación. Lo dice [Paso por clases](PASO_POR_CLASES.md), §1. Es también el Hecho 3 de [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md), §6. El relevo lo usa en la idea «Orden». Lo nuevo es el cierre con el Corolario AL.

*Aviso.* Otro enunciado con vecinas es falso. Es este: «unir dos letras vecinas de una falla da una disposición con cadena». Está en [Las parejas del tipo L](PAREJAS_TIPO_L.md), §6. Une letras de una falla de $W_{c-2}$, no de $M$.

### 5.4. El Lema de la jugada

Sea $W_{c-2}$ sin parejas: $D$ es una lista. Sea $b<n$. Sean $p$ y $q$ las letras $a$ y $b$ en el orden de $D$. Sean $i<j$ sus lugares. Sea $S_k$ el prefijo de $D$ con $k$ letras.

- $D_\leftarrow$ es la lista $D$ con $q$ movida junto a $p$, en el bloque $[p\,q]$. Es *tirar*.
- $D_\rightarrow$ es la lista $D$ con $p$ movida junto a $q$, en el bloque $[p\,q]$. Es *empujar*.

**Lema de la jugada (a mano; candidato).**

- (a) Si $q$ es suelta en $\mu$ y $D-q$ tiene continuación, sirve $M=D_\leftarrow\,n$.
- (b) Si $p$ es suelta en $\mu$ y $D-p$ tiene continuación, sirve $M=n\,D_\rightarrow$.

«Sirve» dice dos cosas: $D\to M$, y $M-n$ tiene continuación en $W'_c$. El lema no usa la hipótesis ni el subcaso.

*Prueba de (a).*

- *$D\to M$.* Si $k<i$ o $k\ge j$, $S_k$ es prefijo de $M$. Sirve por (i). Si $i\le k<j$, $S_k+q$ es prefijo de $M$. Sirve por (ii): $S_k+q\preceq S_k+n$.
- *Continuación.* Sea $D-q\to\tilde E$. El prefijo $S_i$ de $D-q$ termina en $p$. Sea $Q'$ un servidor suyo en $\tilde E$. El Lema H pone $q$ tras $S_i$ y tras $Q'$. A la izquierda queda $D_\leftarrow$, con $p$ y $q$ en bloques separados. Unir $[p\,q]$ solo quita el prefijo $S_i$. Quitar prefijos del origen conserva la transición (§5.3, *Estado*). Sea $E''$ la disposición $\tilde E$ con $q$ tras $Q'$. Vale $D_\leftarrow\to E''$. $E''$ es de $W'_c$, porque $q$ es suelta en $\mu$. $\square$

*Prueba de (b).*

- *$D\to M$.* Si $k<i$ o $k\ge j$, $S_k+n$ es prefijo de $M$. Sirve por (ii). Si $i\le k<j$, $S_k-p$ es prefijo de $D_\rightarrow$. Entonces $S_k-p+n$ es prefijo de $M$, del tamaño de $S_k$. Sirve por (i): cambia $p$ por $n$, más pesada.
- *Continuación.* Es la de (a), con $p$ en lugar de $q$. El Lema H pone $p$ tras el prefijo $S_{j-1}-p$ de $D-p$. También la pone tras un servidor suyo. Unir $[p\,q]$ solo quita el prefijo $S_{j-1}$. $\square$

*Estado.* La $M$ de tirar es la $B_1$ de la prueba del Lema S′. Está en [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7. Allá está también $D\to B_1$. La $M$ de empujar no es la $B_2$ de esa prueba. Allá $n$ va al lugar viejo de $p$. Lo nuevo es la condición sobre $D-q$ y el cierre con el Corolario AL.

**Corolario de la jugada (a mano; candidato).** En la situación del lema, $D$ tiene cadena en dos casos. Uno: $q$ es suelta en $\mu$. Además, alguna continuación de $D$ tiene a $q$ en un hilo. Dos: lo mismo con $p$.

*Prueba.* El Criterio del hilo da la continuación de $D-q$, o de $D-p$. Siguen el lema y el Corolario AL. $\square$

**Pregunta de las dos sueltas (falsa con $c=9$).** Sea una instancia con $D$ lista y $b\le n-2$. Sean $p$ y $q$ sueltas en $\mu$. ¿$D-p$ o $D-q$ tiene continuación? Con $c\le8$ la respuesta es sí (§6.3). Con $c=9$ es no.

*Origen.* El contraejemplo viene de una exploración de otra instancia de IA. Es de Claude Opus 5.5, del 23 de diciembre. Esa exploración no está en el repositorio. La revisión independiente comprobó el contraejemplo y su prueba (§12). Doy abajo una prueba breve. La segunda vuelta de la revisión la comprobó.

**Contraejemplo (a mano).** Sea $c=9$, con $W_7$ sin parejas, $\nu=\{0,4\}$ y $\mu=\{12,35\}$. Sea $D=1\;3\;5\;0\;4\;2\;6$. Vale $b=4\le n-2$. En el orden de $D$, $p=0$ y $q=4$. Las dos son sueltas en $\mu$. La letra nueva es 7. Llamamos $u$ al bloque $[1\,2]$ y $v$ al bloque $[3\,5]$. Sea $\{y,y'\}=\{6,7\}$.

- *(a) $D$ tiene continuación.* Sirve $E'=[1\,2]\;4\;6\;7\;0\;[3\,5]$. Los prefijos $S_1$, $S_2$, $S_3$ y $S_7$ de $D$ usan (ii). Sus servidores son los prefijos de $E'$ de tamaños 2, 3, 4 y 8. Los prefijos $S_4$, $S_5$ y $S_6$ usan (i), con el prefijo del mismo tamaño.
- *(b) $D-4=1\;3\;5\;0\;2\;6$ no continúa.* Una continuación $Y$ ordena los bloques $u$, $v$, 0, 6 y 7. Sea $S_k$ ahora el prefijo de $D-4$ con $k$ letras.
  - $S_1=\{1\}$. Lo sirven 6, 7, $u$, $0\,6$ y $0\,7$. Entonces $Y$ no empieza con $v$, ni con 0 seguido de un bloque doble.
  - $S_2=\{1,3\}$. Por (i) lo sirven $v$ y $\{6,7\}$. Por (ii), $u$ más una suelta y $v+0$. Con lo de $S_1$, $Y$ empieza con $y\,y'$, con $y\,u$ o con $u\,x$. Acá $x$ es suelta.
  - $S_3=\{1,3,5\}$. Por (i) lo sirven $v+6$ y $v+7$. Por (ii), $u\cup v$, $u+0+y$ y $v+0+y$. El inicio $y\,y'$ no da ninguno. Los otros dos piden el prefijo $u+0+y$.
  - $S_4=\{0,1,3,5\}$. Por (i), $u+0+y$ no sirve: su tercera letra es 2. Por (ii) sirve solo $(u\cup v)+0$. $Y$ no lo tiene: su prefijo de tamaño 4 contiene a $y$.
- *(c) $D-0=1\;3\;5\;4\;2\;6$ no continúa.* $Y$ ordena los bloques $u$, $v$, 4, 6 y 7. Sea $S_k$ el prefijo de $D-0$ con $k$ letras.
  - $S_1=\{1\}$. Lo sirven 4, 6, 7 y $u$. Entonces $Y$ no empieza con $v$.
  - $S_2=\{1,3\}$. Por (i) lo sirven $v$ y dos sueltas. Por (ii), $u$ más una suelta. Con lo de $S_1$, $Y$ empieza con dos sueltas, con $u\,x$ o con $x\,u$.
  - $S_3=\{1,3,5\}$. Por (i) lo sirven $v$ más una suelta y $\{4,6,7\}$. Por (ii), $u\cup v$ y $u+4+y$. Con las formas de $S_2$, quedan dos: las tres sueltas primero, o el prefijo $u+4+y$.
  - $S_4=\{1,3,4,5\}$. Por (i) sirve solo $v$ más dos sueltas. Por (ii), solo $u\cup v$ más una suelta. Ninguna de las dos formas tiene esos prefijos. $\square$

*Alcance.* Acá $p$ y $q$ son vecinas en $D$. Las vecinas (§5.3) dan la cadena y una $M$ de AL′. Sirven $M=1\;3\;5\;[0\,4]\;2\;6\;7$ y $E=E'\,8$. El contraejemplo no toca LG1 ni la Pregunta AL′. El control lo comprueba con la definición literal (§6.3).

### 5.5. La reducción por genéricas

**Reducción (a mano; candidata).** Una letra $x\le n-1$ es *genérica* si es suelta en $W_{c-2}$, $W_{c-1}$ y $W_c$. Es la definición de [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md), §6. Supongamos que $D-x$ tiene continuación. Si LG1 vale para las palabras sin $x$, $D$ tiene cadena.

*Prueba.* Las palabras sin $x$ forman una instancia con $c-1$, al bajar los rótulos. LG1 da una cadena $D-x\to\tilde M\to\tilde E$. Sea $Q_0$ el conjunto de las letras anteriores a $x$ en $D$. Es un prefijo de $D-x$. Sea $Q_1$ un servidor de $Q_0$ en $\tilde M$, y $Q_2$ uno de $Q_1$ en $\tilde E$. Ponemos $x$ justo después de $Q_0$, de $Q_1$ y de $Q_2$. La letra $x$ pesa menos que $n$ y que $z$. El Lema H da $D\to M\to E$. $M$ y $E$ son de $W_{c-1}$ y de $W_c$, porque $x$ es suelta ahí. $\square$

*Estado.* Es el argumento del Lema D de [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md), §6. Es también el del Lema de reducción de [La cima en tres ternas](CIMA_TRES_TERNAS.md), §5.1. La lista $Q_0$, $Q_1$, $Q_2$ es un hilo, como en el Hecho 7 del puente. Lo nuevo es el uso con la hipótesis de LG1.

*En el subcaso (a mano).* Sea $x\le n-2$ genérica, y supongamos que $D-x$ continúa. Al quitar $x$, las letras mayores bajan un rótulo. La vieja $n-1$ pasa a ser la $n'-1$ de la instancia menor, con $n'=n-1$. Entonces la instancia menor sigue en el subcaso. Si la Pregunta AL′ vale ahí, vale para $D$. Usamos los rótulos viejos.

- Sea $\tilde M$ una respuesta para $D-x$, y $\tilde E''$ una continuación de $\tilde M-n$.
- El Lema H pone $x$ en $\tilde M$, tras un servidor $Q_1$ de $Q_0$. Da $D\to M$.
- El Lema H pone $x$ en $\tilde E''$, tras un servidor de $Q_1-n$. Da $M-n\to E''$.

*La hipótesis puede perderse* (registro, «Fila 8 del §8 y §5.5»). Sea $c=6$, con $\nu=\{0,2\}$ y $\mu=\{01,24\}$. Sea $D=0\;2\;1\;3$. $D$ tiene dos continuaciones: $[0\,1]\;3\;[2\,4]$ y $3\;[0\,1]\;[2\,4]$. La letra 3 es genérica. $D-3=0\;2\;1$ no tiene continuación.

*Con $c=7$, en el subcaso.* Sea $\nu=\{0,2\}$, $\mu=\{01,24\}$ y $D=0\;2\;4\;1\;3$. $D$ tiene 6 continuaciones. La única genérica es 3. $D-3$ no tiene continuación. Entonces elegir la genérica no alcanza.

*Lectura.* La reducción no lleva a un caso finito. La cantidad de parejas de $\mu$ no tiene tope.

## 6. Datos (asistidos por cómputo)

Todas las cifras salen de [lg1.log](lg1.log). Los recorridos son completos. Las palabras son compatibles. Las partes del control se describen en el §10.

### 6.1. LG1 y las preguntas AL y AL′ (parte A)

«Sin $M$ de AL» cuenta instancias sin $M$ con $D\to M$ y $M-n$ con continuación. En el subcaso, eso es la Pregunta AL′.

| $c$ | parejas de $\mu$ | instancias | sin cadena | sin $M$ de AL | instancias del subcaso | sin $M$ de AL′ |
|---|---|---|---|---|---|---|
| 4 | 0 | 6 | 0 | 0 | 2 | 0 |
| 4 | 1 | 12 | 0 | 0 | 4 | 0 |
| 5 | 0 | 54 | 0 | 0 | 26 | 0 |
| 5 | 1 | 216 | 0 | 0 | 106 | 0 |
| 5 | 2 | 64 | 0 | 0 | 32 | 0 |
| 6 | 0 | 516 | 0 | 0 | 300 | 0 |
| 6 | 1 | 3744 | 0 | 0 | 2196 | 0 |
| 6 | 2 | 3728 | 0 | 0 | 2196 | 0 |
| 7 | 0 | 5490 | 0 | 0 | 3576 | 0 |
| 7 | 1 | 63 360 | 0 | 0 | 41 424 | 0 |
| 7 | 2 | 138 408 | 0 | 0 | 90 672 | 0 |
| 7 | 3 | 21 510 | 0 | 60 | 14 122 | 0 |
| 8 | 0 | 64 800 | 0 | 0 | 45 480 | 0 |
| 8 | 1 | 1 091 880 | 0 | 0 | 767 760 | 0 |
| 8 | 2 | 4 226 844 | 0 | 0 | 2 975 364 | 0 |
| 8 | 3 | 2 488 284 | 0 | 1236 | 1 751 362 | 0 |
| 9 | 2 | 118 564 006 | 0 | 0 | 87 867 022 | 0 |
| 9 | 3 | 161 508 178 | 0 | 18 760 | 119 658 798 | 0 |
| 9 | 4 | 13 869 210 | 0 | 18 112 | 10 302 134 | 0 |

- *LG1.* No falla en ninguna fila. Con $c=9$ y a lo sumo una pareja vale el Hecho 8.
- *La Pregunta AL′.* No falla en ninguna fila. Con $c=9$ y a lo sumo una pareja vale la Proposición 3.
- *Fallas de AL, por pareja $\nu$.* Con $c=7$: $\{3,4\}$ en las 60. Con $c=8$: $\{4,5\}$ en las 1236. Con $c=9$: $\{4,6\}$ en 1796, $\{5,6\}$ en 35 016 y $\{6,7\}$ en 60.
- *Siempre $n-1\in\{a,b\}$.* El contador «sin_AL_con_n-1_fuera_de_nu» da 0 en todo $c$.
- *Corolario AL.* El control recorre toda $M$ de $W_{c-1}$, para cada par compatible de $\nu$ y $\mu$. Toda $M$ tal que $M-n$ continúa tiene continuación en $W_c$. Son 18, 284, 5172, 109 280 y 2 731 926 disposiciones, con $c=4$ a 8. Con $c=9$, y dos parejas o más en $\mu$, son 73 931 466.

*LG1 sin la hipótesis.* La parte A recorre también las $D$ sin continuación en $W'_c$. Busca una cadena para cada una. Con $c\le8$ y a lo sumo una pareja, no hay $D$ sin la hipótesis. Las demás filas:

| $c$ | parejas de $\mu$ | $D$ sin la hipótesis | sin cadena |
|---|---|---|---|
| 5 | 2 | 8 | 0 |
| 6 | 2 | 256 | 0 |
| 7 | 2 | 5412 | 0 |
| 7 | 3 | 14 130 | 0 |
| 8 | 2 | 98 556 | 0 |
| 8 | 3 | 887 796 | 0 |
| 9 | 2 | 1 690 394 | 0 |
| 9 | 3 | 33 257 582 | 576 |
| 9 | 4 | 24 989 190 | 9408 |

Las cuentas de $c=9$ coinciden con las de la revisión (§3): 576 y 9408 fallas. El primer ejemplo del registro es el del §3.

### 6.2. El Lema de alineación (partes A y B)

- *Caso $h=n$.* Para cada $M$, el control decide dos cosas. Una: si alguna $E_0$ cumple (a) y (b) con $h=n$. Otra: si $M-n$ tiene continuación. Recorre toda $M$, para cada par compatible de $\nu$ y $\mu$. Son 18, 288, 5280, 118 800 y 3 114 720 disposiciones $M$, con $c=4$ a 8. No hay diferencias. Con $c=9$ no se hace.
- *Parte A.* Con $c\le8$, toma cada $M$ tal que $M-n$ continúa. El lema con $h=n$ da una $E$, y el control comprueba $M\to E$. Son 18, 284, 5172, 109 280 y 2 731 926, con $c=4$ a 8. La cobertura de abajo también comprueba cada $E$ que da el lema. Esa cantidad depende del orden de búsqueda. El control no la informa. No hay violaciones, ni con $h=n$ ni en la cobertura.
- *Parte B.* Recorre toda $M$ y toda $h$, para cada par compatible de $\nu$ y $\mu$. Para cada $E_0$ con (a) y (b), prueba todo $Q$ posible. Comprueba $M\to E$.

| $c$ | pares $(M,h)$ | con alguna $E_0$ | disposiciones $E$ comprobadas | violaciones |
|---|---|---|---|---|
| 4 | 54 | 51 | 180 | 0 |
| 5 | 1152 | 942 | 6034 | 0 |
| 6 | 26 400 | 19 053 | 237 526 | 0 |
| 7 | 712 800 | 427 827 | 11 499 692 | 0 |

*Cobertura.* Con $c\le8$, toda falla de AL tiene una cadena alineada con $h\in\{a,b\}$. Con $c=9$ hay 220 instancias sin cadena alineada con $h\in\{n,a,b\}$:

- En 30 sirve otra $h$. Tomamos la menor $h$ que sirve. Es 0 en 8, 1 en 10 y 2 en 12.
- En 160, $D$ invertida tiene cadena alineada con $h\in\{n,a,b\}$.
- En las 30 restantes, $D$ invertida tiene cadena alineada con otra $h$.
- Ninguna queda sin cadena alineada.

*Ejemplos de $c=9$ (registro).* Con otra $h$: $d=\{34\}$, $\nu=\{6,7\}$, $\mu=\{05,16,27\}$ y $D=1\;0\;2\;6\;[3\,4]\;5$. Sirven todas las $h$ fuera de $\{n,a,b\}$, de 0 a 5. Con $h=0$ sirve $M=1\;2\;0\;3\;4\;[6\,7]\;5$. Con inversión: $d$ vacío, $\nu=\{5,6\}$, $\mu=\{05,17,24,36\}$ y $D=1\;4\;5\;0\;6\;2\;3$.

### 6.3. Las construcciones (partes C, D, E y H)

*Parte C: Proposición 3.* Recorre a lo sumo una pareja en $\mu$. Arma $M$ y $E''$ para toda $D$, sin pedir la hipótesis. Son 18, 270, 4260, 68 850 y 1 156 680 disposiciones $D$, con $c=4$ a 8. Las disposiciones son de la palabra correcta. $D\to M$ y $M-n\to E''$ no fallan.

*Parte D: Lema de la jugada.* Recorre $W_{c-2}$ sin parejas y $b<n$, sin pedir la hipótesis.

- Casos: 144, 3168, 79 200 y 2 224 800, con $c=5$ a 8. $D\to M$ no falla en las dos jugadas.
- Casos de (a): 72, 1392, 29 600 y 713 520. Los de (b) son los mismos números. El control arma $E''$ como en la prueba. No hay fallas.

En el subcaso con $b\le n-2$ y la hipótesis, separa cuatro clases. «Falla» quiere decir: $M-n$ no tiene continuación. Cifras con $c=8$, sobre 1 199 848 instancias:

| clase | instancias | falla tirar | falla empujar | fallan las dos |
|---|---|---|---|---|
| 0: $p$ y $q$ con pareja en $\mu$ | 416 280 | 32 003 | 32 003 | 8480 |
| 1: $p$ suelta, $q$ con pareja | 302 768 | 5434 | 966 | 82 |
| 2: $q$ suelta, $p$ con pareja | 302 768 | 966 | 5434 | 82 |
| 3: $p$ y $q$ sueltas | 178 032 | 0 | 0 | 0 |

- Con $c=7$ hay 41 816 instancias. Fallan las dos jugadas en 232, todas de la clase 0.
- Con $c=5$ y 6 no hay fallas.
- *Dos sueltas.* Mira la clase 3. Con $c=5$ a 7, $D-p$ y $D-q$ siempre continúan. Con $c=8$, $D-q$ no continúa en 192 instancias y $D-p$ en otras 192. Nunca fallan las dos. La parte H sigue con $c=9$.

*Parte H: la Pregunta de las dos sueltas.* Recorre $W_{c-2}$ sin parejas, $b\le n-2$, y $a$ y $b$ sueltas en $\mu$, con la hipótesis. Con $c\le8$ coincide con la clase 3 de la parte D.

| $c$ | instancias | $D-q$ sin continuación | $D-p$ sin continuación | las dos sin continuación |
|---|---|---|---|---|
| 5 | 12 | 0 | 0 | 0 |
| 6 | 288 | 0 | 0 | 0 |
| 7 | 6960 | 0 | 0 | 0 |
| 8 | 178 032 | 192 | 192 | 0 |
| 9 | 5 092 144 | 43 744 | 43 744 | 2872 |

- Con $c=9$, 148 de las 2872 tienen dos parejas en $\mu$. Las otras 2724 tienen tres.
- En 1788, $p$ y $q$ son vecinas. El control arma la $M$ del §5.3 con una continuación $E'$ de $D$. Comprueba $D\to M$, $M-n\to E'$ y $M\to E'\,z$. No hay fallas.
- En 1084 no son vecinas. Todas tienen cadena y $M$ de AL′.
- *El contraejemplo del §5.4* (orden «dos», con la definición literal). $D$ tiene 12 continuaciones entre las 720 disposiciones de $W'_9$. Una es la $E'$ del §5.4. $D-4$ y $D-0$ no tienen ninguna entre 120 disposiciones. La $M$ de las vecinas cumple $D\to M$, $M-7\to E'$ y $M\to E'\,8$.

*Parte E: vecinas.* Recorre las instancias con $W_{c-2}$ sin parejas, $b<n$, y $a$ y $b$ vecinas en $D$. Arma la $M$ de la prueba. La comprueba con toda continuación $E'$ de $D$.

| $c$ | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|
| casos | 6 | 92 | 1492 | 27 302 | 587 684 |
| pares $(D,E')$ | 18 | 556 | 19 060 | 801 540 | 41 273 344 |
| fallas | 0 | 0 | 0 | 0 | 0 |

*Parte E: genéricas.* Recorre las instancias con dos parejas o más en $\mu$. Quita cada genérica $x$ y busca una cadena de $D-x$. Pone $x$ por el Lema H y comprueba $D\to M\to E$.

- Pares $(D,x)$: 1040, 88 232 y 5 303 454, con $c=6$, 7 y 8. Con $c\le5$ no hay.
- La hipótesis se pierde en 16, 672 y 101 394 pares.
- En los demás, $D-x$ tiene cadena y la inserción no falla.
- *En el subcaso, con $x\le n-2$.* Hay 384, 41 376 y 2 846 770 pares con la hipótesis. $D-x$ siempre tiene $M$ de AL′. La subida no falla.

### 6.4. Quitar una letra y $z$ en una punta (partes F y G)

*Parte F.* Sea $x\le n-1$ suelta en $W_{c-2}$ y en $\mu$. ¿$D-x$ conserva la hipótesis? La parte no mira $\nu$.

| $c$ | casos con $x\le n-2$ | sin continuación | casos con $x=n-1$ | sin continuación | casos con otra suelta $y$, $x<y\le n-1$ | sin continuación |
|---|---|---|---|---|---|---|
| 4 | 4 | 0 | 4 | 0 | 2 | 0 |
| 5 | 52 | 0 | 26 | 0 | 30 | 0 |
| 6 | 912 | 0 | 308 | 4 | 444 | 0 |
| 7 | 20 424 | 16 | 5170 | 68 | 10 608 | 8 |
| 8 | 553 166 | 6036 | 113 014 | 3588 | 295 564 | 292 |

*Parte G.* ¿Hay cadena con $z$ primera en $E$? ¿Y con $z$ última? Con a lo sumo una pareja en $\mu$ no hay fallas. Las fallas son las mismas cifras en las dos puntas:

- $c=5$: 4 de 64 instancias con dos parejas;
- $c=6$: 40 de 3728, con dos parejas;
- $c=7$: 352 con dos parejas y 504 con tres;
- $c=8$: 3180 con dos parejas y 12 109 con tres.

### 6.5. Autopruebas

El control compara sus partes rápidas con la definición literal.

- *Gale.* La tabla coincide con la cuenta por umbrales. Recorre los 1 048 576 pares de subconjuntos de diez letras.
- *Emparejamientos.* Las cantidades de 0 a 9 letras son las esperadas.
- *Disposiciones.* El generador rápido coincide con uno literal. Recorre las 1115 palabras de 1 a 8 letras, con 425 062 disposiciones.
- *Transición.* La versión rápida coincide con la literal en 988 896 pares, con $c\le6$.
- *Búsquedas.* Las búsquedas por máscaras coinciden con recorridos literales en 52 968 casos, con $c\le6$.
- *Partes.* Cada parte, con $c\le7$, da los mismos contadores en modo literal. Las partes D y H empiezan en $c=5$. La parte A incluye LG1 sin la hipótesis.

El modo literal cambia las primitivas, no la lógica de cada parte. El control no tiene un segundo programa propio. La revisión usó uno independiente (§12).

## 7. Lo abierto

### 7.1. Qué falta

LG1 sigue abierto con tres parejas o más en $W_c$. Quedan aparte los casos del §5. Por el lema y la inversión, alcanza con responder esto.

**Pregunta AL.** Sea una instancia de LG1. ¿Hay una $M$ con $D\to M$, una letra $h$ y una $E_0$ con (a) y (b)? Se admite usar $D$ invertida.

Los datos del §6.2 dicen que sí en todas las instancias recorridas.

Lo probado de la Pregunta AL′, a mano:

- a lo sumo una pareja en $W_c$ (§5.2);
- $b=n$ con $W_{c-2}$ sin parejas (§5.1);
- $W_{c-2}$ sin parejas y $b\le n-2$: las vecinas y el Corolario de la jugada;
- los casos que bajan a estos por la reducción del §5.5.

Lo abierto de la Pregunta AL′, siempre con dos parejas o más en $W_c$:

1. $W_{c-2}$ sin parejas, $b\le n-2$, $p$ y $q$ sueltas en $\mu$, ninguna en un hilo. Con $c\le8$ el caso no aparece. Con $c=9$ aparece en 2872 instancias (§6.3). En 1788, $p$ y $q$ son vecinas, y vale el §5.3. En las otras 1084 no hay prueba a mano. El control halla ahí una $M$ de AL′.
2. Igual, con una sola de las dos suelta en $\mu$, y sin hilo. Ahí las dos jugadas pueden fallar juntas. Con $c=8$ pasa en 82 instancias de la clase 1 y 82 de la 2.
3. Igual, con $p$ y $q$ con pareja en $\mu$. Las dos jugadas fallan juntas en 232 instancias con $c=7$ y en 8480 con $c=8$.
4. $W_{c-2}$ con parejas. Sea $b=n$. Sea $M$ la disposición $D$ partida, con $[a\,n]$ en el lugar de $a$. Es una $M$ de AL si $D$ partida continúa. Es la condición suficiente de [G1_PAREJAS.md](G1_PAREJAS.md), §2. El ejemplo 2 del §7.2 no la cumple, y sirve otra $M$. Con $b<n$ no tengo resultados a mano.

Para LG1, el Lema S′ cubre dos parejas en $W_c$. Para la Pregunta AL′, ese caso sigue abierto a mano.

### 7.2. Dónde se traba

Cada ejemplo sale de la sección «EJEMPLOS» del registro.

**1. La $E_0$ puede no salir de las continuaciones de $D$.** Sea $c=7$, con $\nu=\{0,2\}$, $\mu=\{01,23,45\}$ y $D=0\;1\;4\;2\;3$. Está en el subcaso. La única continuación de $D$ es $E'=[0\,1]\;[4\,5]\;[2\,3]$. Hay 212 cadenas $(M,E)$. En ninguna, $E$ sin $z$ es $E'$. Ninguna $M$ con $D\to M$ cumple $M-5\to E'$. Prueba a mano de esto último:

- Sea $B=M-5$. Tiene el bloque $[0\,2]$. Supongamos $B\to E'$.
- Un prefijo de $B$ de tamaño 2 debería ser $\{0,1\}$. No puede: 0 está en el bloque. Entonces $B$ empieza con una letra $x$ y sigue con $[0\,2]$.
- El prefijo $\{0,2,x\}$ pide $\{0,1,4\}\preceq\{0,2,x\}$. Entonces $x=4$.
- El prefijo de tamaño 4 pide $\{0,2,4,y\}\preceq\{0,1,4,5\}$. Entonces $y=1$ y $B=4\;[0\,2]\;1\;3$.
- El prefijo $\{0,1\}$ de $D$ obliga a poner 5 antes del bloque $[0\,2]$ de $M$.
- Entonces el prefijo $\{0,1,4\}$ de $D$ no tiene servidor en $M$.

El control confirma que $B=4\;[0\,2]\;1\;3$ es la única. Hay 41 disposiciones $M$ de AL′. Una es $M=1\;[0\,2]\;3\;4\;5$, con la cadena $E=[0\,1]\;[2\,3]\;[4\,5]\;6$. Tirar y empujar fallan acá: $[0\,2]\;1\;4\;3$ y $1\;4\;[0\,2]\;3$ no tienen continuación.

**2. Las parejas de $W_{c-2}$.** Sea $c=6$, con $d=\{01\}$, $\nu=\{2,4\}$ y $\mu=\{12,34\}$. Sea $D=[0\,1]\;3\;2$. Está en el subcaso, con $b=n$.

- La única continuación de $D$ es $E'=[3\,4]\;0\;[1\,2]$.
- $D$ partida no tiene continuación, en ninguno de sus dos órdenes.
- Entonces fallan $M=0\;1\;3\;[2\,4]$ y $M=1\;0\;3\;[2\,4]$: valen $D\to M$, pero $M-4$ no continúa.
- Sirve $M=3\;0\;1\;[2\,4]$. Vale $D\to M$, y $M-4=3\;0\;1\;2$ continúa en $E'$.

**3. La $M$ depende de $D$ entera.** Sea $c=7$, con $\nu=\{0,1\}$ y $\mu=\{04,15,23\}$. Sea $D=2\;0\;4\;1\;3$. Tirar y empujar, con $n$ en cada lugar posible, dan 10 disposiciones $M$. Las 10 cumplen $D\to M$. Ninguna continúa en $W_7$. $D$ tiene la cadena $M=[0\,1]\;4\;2\;3\;5$ y $E=[0\,4]\;[1\,5]\;6\;[2\,3]$. Con $D=0\;2\;4\;1\;3$, dos de las 10 continúan.

**4. Una sola suelta y sin hilo.** Sea $c=8$, con $\nu=\{3,4\}$ y $\mu=\{01,25,46\}$. Sea $D=3\;0\;2\;5\;1\;4$. Vale $p=3$, suelta en $\mu$, y $q=4$, con pareja. Tirar da $[3\,4]\;0\;2\;5\;1$ y empujar da $0\;2\;5\;1\;[3\,4]$. Ninguna continúa. $D-3$ no continúa. Igual hay 180 disposiciones $M$ de AL′. Una es $0\;1\;2\;5\;6\;[3\,4]$.

**5. La regla para $h$.** Con $h=n$ fallan instancias con $n-1\in\{a,b\}$. Con $c\le8$ sirve entonces $h\in\{a,b\}$. Con $c=9$ hacen falta también otras $h$ y la inversión (§6.2). No veo una regla para elegir $h$.

*Resumen de la traba.* El Lema H mueve solo letras sueltas en $\mu$. Si $a$ o $b$ tiene pareja en $\mu$, su compañera queda pegada en $E''$. Mover la letra en $M$ pide mover el bloque entero en $E''$. No tengo una regla para elegir $M$ en ese caso.

## 8. Intentos fallidos

Cada fila es un enunciado falso o una construcción que no alcanza. El contraejemplo sale del registro.

| # | Enunciado | Contraejemplo | Cifras del control |
|---|---|---|---|
| 1 | Hay cadena con $E$ sin $z$ igual a una continuación de $D$. | §7.2, ejemplo 1: 212 cadenas, ninguna así. | — |
| 2 | Hay $M$ con $D\to M$ y $M-n\to E'$, con $E'$ continuación de $D$. | §7.2, ejemplo 1: ningún par $(M,E')$. | — |
| 3 | Hay cadena con $z$ primera en $E$. | $c=5$, $\nu=\{2,3\}$, $\mu=\{02,13\}$, $D=0\;1\;2$. | §6.4, parte G |
| 4 | Hay cadena con $z$ última en $E$. | Las mismas palabras, con $D=2\;0\;1$. | §6.4, parte G |
| 5 | Tirar o empujar, con $n$ en cualquier lugar, dan una $M$ de cadena. | §7.2, ejemplo 3. | — |
| 6 | $M$ es $0\cdots n-1$ creciente, con $a$ y $b$ juntas y $n$ en cualquier lugar. | $c=5$, $\nu=\{1,2\}$, $\mu=\{01,23\}$, $D=2\;1\;0$. Las tres $M$ fallan $D\to M$. Sirve $M=[1\,2]\;0\;3$, con $E=4\;[0\,1]\;[2\,3]$. | — |
| 7 | Con $b=n$: $D$ partida, con $[a\,n]$ en el lugar de $a$, es $M$ de AL. | §7.2, ejemplo 2. | — |
| 8 | Quitar una letra suelta en $D$ y en $\mu$ conserva la hipótesis. | §5.5: $c=6$, $D=0\;2\;1\;3$, $x=3$. | §6.4, parte F |
| 9 | Lo mismo con $x\le n-2$. | §5.5: $c=7$, $D=0\;2\;4\;1\;3$, $x=3$. | 16 y 6036, con $c=7$ y 8 |
| 10 | Solo puede fallar la más pesada de las letras sueltas. | $c=7$, $\mu=\{01,25\}$, $D=0\;2\;4\;1\;3$. Falla $x=3$ y no $x=4$. | 8 y 292, con $c=7$ y 8 |
| 11 | LG1 con dos parejas en $W_{c-1}$ (de la exploración; está en el relevo). | El sistema `046 156 017 237 457`, con $D=0\;1\;2\;3\;4$. | — |
| 12 | Si $p$ o $q$ es suelta en $\mu$, alcanza tirar o empujar. | §7.2, ejemplo 4. | 82 y 82, con $c=8$ |
| 13 | Pregunta de las dos sueltas: $D-p$ o $D-q$ continúa, con $p$ y $q$ sueltas. | §5.4: $c=9$, $\nu=\{0,4\}$, $\mu=\{12,35\}$, $D=1\;3\;5\;0\;4\;2\;6$. | 2872, con $c=9$ (§6.3) |

Notas.

- *Fila 1.* [G1_PAREJAS.md](G1_PAREJAS.md), §1, da una obstrucción del mismo tipo. Allá $E'$ es una continuación fija, $b=n$ y $W_{c-2}$ tiene una pareja. Acá $E'$ es la única continuación de $D$. Además $W_{c-2}$ no tiene parejas y la instancia está en el subcaso.
- *Fila 6.* El ejemplo tiene dos parejas en $W_c$. Ahí LG1 vale por el Lema S′. Muestra el límite de la construcción, no de LG1.
- *Fila 11.* La única continuación de $D$ en $W'_7$ es $[0\,1]\;[2\,3]\;[4\,5]$. Hay dos $M$ con $D\to M$: $[0\,4]\;2\;3\;[1\,5]$ y $[0\,4]\;3\;2\;[1\,5]$. Ninguna continúa en $W_7$. Otras listas de las mismas palabras sí tienen cadena: 112 de 120.
- *Filas 3 y 4.* Tienen dos parejas en $W_c$. Con tres parejas también hay fallas: §6.4.
- *Fila 13.* El contraejemplo es de otra instancia de IA. La revisión independiente lo comprobó. El control lo comprueba con la definición literal. Ahí $p$ y $q$ son vecinas, y el §5.3 da la cadena.
- *Antecedentes de la fila 7.* La $M$ es la de la Proposición 5 del puente. [G1_PAREJAS.md](G1_PAREJAS.md), §2, da el criterio exacto de esa construcción. Pone $z$ en una frontera de $E'$. El relevo, en «Lo que no anduvo», da $C=0\;[2\,3]\;1$. Es una disposición con continuación, sin partida que continúe.

## 9. Qué dice y qué no dice

- No prueba LG1, AM ni la cima llena.
- No prueba la criticidad ni la Pregunta G1.
- Las pruebas a mano de la versión del 23 tienen revisión independiente de IA (§12). Ningún humano las revisó.
- Las Proposiciones 1 y 2 son de otra instancia de IA. Las revisé a mano. No rehice sus datos.
- El contraejemplo del §5.4 es de otra instancia de IA. La revisión siguió su prueba original. La prueba breve del §5.4 es mía. La comprobó la segunda vuelta de la revisión.
- Los datos de $c=9$ cubren las partes A y H. La parte A pide dos parejas o más en $W_c$. Las partes C a G llegan a $c=8$. La parte B llega a $c=7$.
- Los datos salen de un solo programa. La revisión rehízo las cifras con un programa propio.
- No prueba la conjetura de Stanley ni la Conjetura A.

**De qué depende.**

| Resultado | Usa | Estado |
|---|---|---|
| Proposición 1 | Lema C (Once puntos, §5) | a mano; de la exploración |
| Proposición 2 | la criticidad, solo para «AM ⇒ cima llena» | a mano; de la exploración |
| Qué daría LG1 | LG1; Proposición 4 y Hecho 6 (c) del puente | a mano; condicional |
| Lema del lugar de $z$ | Hecho de la regla (ii) | a mano |
| Lema de alineación | Lema del lugar de $z$; Hecho de la vuelta | a mano; candidato |
| Corolario AL | Lema de alineación; Hecho de la regla (ii) | a mano; candidato |
| Proposición 3 | la prueba del Hecho 8 del puente | a mano; candidata |
| Vecinas | Corolario AL | a mano; candidata |
| Lema de la jugada | Lema H | a mano; candidato |
| Corolario de la jugada | Lema de la jugada; Criterio del hilo; Corolario AL | a mano; candidato |
| Reducción por genéricas | Lema H; LG1 o la Pregunta AL′ con $c-1$ | a mano; condicional |
| Contraejemplo de las dos sueltas | la definición de transición | a mano; de otra instancia de IA |

## 10. Programas

- [control_lg1.cpp](control_lg1.cpp). Es un solo programa. Es determinista y usa un hilo. No tiene dependencias.
- Compilar: `clang++ -O2 -std=c++17 -o control_lg1 control_lg1.cpp`.
- Correr: `./control_lg1 autoprueba`, `./control_lg1 datos`, `./control_lg1 nueve` y `./control_lg1 dos`.
- Una parte sola: `./control_lg1 parte X c`. Con un quinto argumento corre en modo literal.
- Una muestra de $c=9$: `./control_lg1 nueve k`. Recorre una de cada $k$ cimas $\mu$.
- La orden «dos» comprueba el contraejemplo del §5.4. Después corre la parte H con $c=9$. Con `./control_lg1 dos c` usa otro $c$.
- Solo los ejemplos: `./control_lg1 ejemplos`.
- [lg1.log](lg1.log) tiene las cuatro corridas, con las órdenes y los tiempos. Las hizo la versión final del control.
- Procesador, en tiempo «user»: 16,27 s la autoprueba y 39,54 s los datos. La orden «nueve» usa 172,79 s y «dos», 5,97 s.

Qué hace cada parte.

- *A.* Para cada instancia: busca una cadena, busca $M$ de AL y comprueba el Corolario AL. Las fallas de AL pasan a otras $h$ y a la inversión. Cada $E$ del lema se comprueba. Busca también una cadena para cada $D$ sin la hipótesis.
- *B.* El Lema de alineación en recorrido completo, con $c\le7$.
- *C.* La construcción de la Proposición 3.
- *D.* El Lema de la jugada y la tabla de clases.
- *E.* Las vecinas y las genéricas.
- *F.* Quitar una letra suelta.
- *G.* $z$ en una punta.
- *H.* La Pregunta de las dos sueltas. Separa las fallas por $|\mu|$ y por vecindad.
- *Ejemplos.* Cada ejemplo de esta nota, con la definición. Cada rótulo nombra la fila del §8 o la sección, salvo el del ejemplo del §4.2.

La transición literal recorre todo prefijo viejo, con el vacío y el total. Para cada uno busca un servidor por (i) o por (ii). Compara con $\preceq$ por umbrales.

## 11. Antecedentes

**Citados.**

- [Puente](DOMINANCIA_DE_UN_LADO.md):
  - §3: modelo, forma simétrica e inversión;
  - §6: Hechos 6, 7 y 8; Proposiciones 4 y 5;
  - §6: la prueba de la Proposición 5, antecedente de dos enunciados del §4.1;
  - §6: Pregunta G1 y su forma pura;
  - §8: Pregunta de paridad.
- [Once puntos](ONCE_PUNTOS_POR_CAPAS.md):
  - §5: fila, cima, Lema C y criticidad, en el punto 6;
  - §7: Lema S′, con sus $B_0$, $B_1$ y $B_2$.
- [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §2: Lema H y Lema H′.
- [Paso por clases](PASO_POR_CLASES.md), §1: unir dos letras vecinas conserva la continuación.
- [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md), §6: genéricas, Hecho 3, Lema D y Criterio del hilo.
- [La cima en tres ternas](CIMA_TRES_TERNAS.md), §5.1: el Lema de reducción.
- [G1_PAREJAS.md](G1_PAREJAS.md):
  - primer párrafo: la regla (ii);
  - §1: una obstrucción con $E'$ fija;
  - §2: el Criterio de la frontera de $z$ y una condición suficiente.
- [Las parejas del tipo L](PAREJAS_TIPO_L.md), §6: «Unir letras vecinas», otro enunciado.
- El relevo [CONTINUAR_22.md](CONTINUAR_22.md), en «Ideas y datos sin revisar»:
  - «La regla (ii), dicha de otro modo» y «Lo que no anduvo»;
  - «Orden», en «Tipo L: el problema de un paso»;
  - «Cimas maximales y amalgama (exploración del 23)».
- El relevo, además: el punto 11 de «Por dónde continuar».
- Una exploración de otra instancia de IA, del 23 de diciembre: el contraejemplo del §5.4. No está en el repositorio.
- La revisión independiente: [REVISION_LG1_ALINEACION.md](REVISION_LG1_ALINEACION.md), con su [registro.txt](revision_lg1_alineacion/registro.txt).

**Búsqueda.** Busqué con `grep -rl --include='*.md'` en todo el repositorio. Patrones: «alineaci», «de la vuelta», «jugada», «vecinas», «Pregunta AL» y «LG1». Otros patrones: «empujar», «tirar», «amalgama», «letra alineada», «V\^-», «temprana» y «tardía».

- No hallé el Lema de alineación ni el Hecho de la vuelta con $h$ cualquiera.
- Su caso de $h$ máxima está en la prueba de la Proposición 5 del puente. Ahí está también la separación del Lema del lugar de $z$. Lo halló la revisión.
- No hallé el Lema de la jugada ni la Pregunta AL′.
- «Vecinas» lleva a [Paso por clases](PASO_POR_CLASES.md), §1, y a [Las parejas del tipo L](PAREJAS_TIPO_L.md), §6.
- «Temprana» y «tardía» aparecen en otras notas, con otro sentido.
- «Alineación» en el relevo y «pareja alineada» en [UNA_PAREJA.md](UNA_PAREJA.md) son otras cosas.
- El nombre «LG1» aparece también en `avances-2026-11-30/giros/RESULTADO.md`. Allá es otro enunciado, sobre giros simples.
- «LG1» y «amalgama», con este sentido, aparecen solo en el relevo.

**Corrección.** La exploración privada que precede a esta nota presentó como nuevos dos enunciados. Uno es el Lema H′. El otro es el Criterio del hilo. Acá figuran como publicados.

## 12. Revisión

Otra instancia de IA revisó la nota: [REVISION_LG1_ALINEACION.md](REVISION_LG1_ALINEACION.md). Es Claude Opus 5.5, como revisor independiente, el 23 de diciembre.

- Siguió las pruebas a mano línea por línea. Las halló correctas.
- Rehízo las cifras con un programa propio. No abrió el control. Las cifras coinciden.
- Hallazgos: ninguno grave, uno medio y seis menores. Esta versión los aplica todos.
- M1: la Pregunta de las dos sueltas es falsa con $c=9$. Cambian el §5.4, el §6.3, el §7.1 y el §8.
- m1 a m3: el enunciado de las vecinas y dos antecedentes (§4.1 y §5.3).
- m4 y m5: cifras que dependían del orden de búsqueda (§6.2 y §7.2).
- m6: los rótulos de los ejemplos del registro. Ahora nombran la fila del §8.
- Su dato de LG1 sin la hipótesis está en el §3. El control lo rehízo (§6.1).

Ningún humano revisó la nota ni el control. La segunda vuelta de la revisión comprobó lo nuevo de esta versión: la prueba breve del §5.4 y las cifras de la parte H. La revisión no leyó el código del control.
