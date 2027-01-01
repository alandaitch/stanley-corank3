# Régimen lexicográfico: pila anidada para todo sistema de ternas

18 de diciembre de 2026. Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.

Esta nota continúa a [T3](../../avances-2026-11-29/t3/RESULTADO.md), §5.4, y a [G2_CON_PESOS](G2_CON_PESOS.md). Usa el marco de G2_CON_PESOS, §2: puntos con pesos, orden de inserción, palabras, bloques, disposiciones, cortes y pila anidada.

## 1. Resumen

No hay prueba general de la conjetura de Stanley. Esta nota prueba un caso con pesos muy particulares.

**Probado a mano (§3 a §7).**

- Teorema L. Rectas de hasta tres puntos. Pesos casi iguales con desvíos superincrecientes: el régimen lexicográfico. Orden por peso con último punto libre. Entonces el orden admite pila anidada. No hay condición sobre el sistema de ternas ni sobre la cantidad de puntos.
- Lema 4 (dos pasos). Es la parte nueva. Resuelve cada terna junto con la transición anterior.
- Ejemplo B (§7). Con una recta de cuatro puntos el enunciado es falso. Tiene siete puntos.

**Previo.** El régimen, el criterio de transición y la regla de protección son de T3, §5.4, del 29 de noviembre. El Teorema 7 de T3 prueba el mismo enunciado para órdenes sin terna dañina. T3 dice qué queda en ese régimen: las ternas dañinas. Lo nuevo de esta nota es el Lema 4, el invariante de punta y el enunciado sin esa hipótesis. El §2 y el §7 dan las citas.

**Comprobado por cómputo (§8).** El [control](control_regimen_lexicografico.py) arma la pila con las reglas de la prueba. La verifica con enteros exactos. Cubre todos los sistemas rotulados de 3 a 7 puntos, sistemas de Steiner de 7 a 15 puntos y sistemas al azar de hasta 40 puntos. Comprueba además cada lema por separado y el Ejemplo B.

**Alcance (§7).** El régimen es una familia delgada de pesos: casi iguales y, salvo el del último punto, todos distintos. La nota no dice nada de otros pesos. Con una recta de cuatro puntos el enunciado es falso: el Ejemplo B del §7 tiene siete puntos.

## 2. Marco y régimen

El rango es tres. Cada punto $x$ tiene un peso entero $a_x\ge1$. Toda recta tiene a lo sumo tres puntos. Dos rectas distintas comparten a lo sumo un punto.

Un orden de inserción es $p_0,\dots,p_{n-1}$. La palabra $W_i$ del centro $p_i$ tiene las letras $p_0,\dots,p_{i-1}$. Cada recta $\{x,y,p_i\}$ con $x,y$ anteriores da la *pareja* $[x\,y]$. Las demás letras son bloques sueltos. Sea $M_i$ el conjunto de parejas de $W_i$. Una disposición $D_i$ ordena los bloques de $W_i$. Sus cortes son las sumas parciales de las masas, con $0$ y la masa total.

Sea $g=p_{i-1}$. La transición de $D_{i-1}$ a $D_i$ es *compatible* si cada corte $c$ de $D_{i-1}$ tiene un corte de $D_i$ en $[c,\,c+a_g]$. Una pila anidada elige $D_1,\dots,D_{n-1}$ con todas las transiciones compatibles. Por el Teorema 1 de [RESULTADO](../../RESULTADO.md), una pila anidada da una O-sucesión pura para el vector $h$.

**Régimen lexicográfico.** Pedimos enteros $W\ge1$ y $\varepsilon_0,\dots,\varepsilon_{n-2}\ge0$ con:

- $a_{p_k}=W+\varepsilon_k$ para $0\le k\le n-2$;
- $\varepsilon_k>\varepsilon_0+\dots+\varepsilon_{k-1}$ para $1\le k\le n-2$;
- $W>\varepsilon_0+\dots+\varepsilon_{n-2}$.

El peso de $p_{n-1}$ es cualquiera. No entra en ninguna palabra ni en ninguna ventana. Ejemplo: $a_{p_k}=2^n+2^k$.

Los pesos de $p_0,\dots,p_{n-2}$ crecen. Es el *orden por peso con último punto libre* de G2_CON_PESOS, §2. En cada palabra $W_i$ la letra $g=p_{i-1}$ es la más pesada.

Escribimos $\varepsilon(A)$ para la suma de los desvíos de un conjunto $A$ de letras. Sean $A$ y $B$ conjuntos de letras del mismo tamaño. Escribimos $A\ge_{\rm lex}B$ si $A=B$, o si la letra más pesada de $A\triangle B$ está en $A$. Escribimos $A\le_{\rm lex}B$ si $B\ge_{\rm lex}A$. Por la segunda condición del régimen, $\varepsilon(A)\ge\varepsilon(B)$ equivale a $A\ge_{\rm lex}B$. La razón: el desvío de esa letra supera a la suma de todos los desvíos menores.

**Cita.** T3, §5.4, define este régimen. En lugar de nuestra tercera condición pide la hipótesis (CI). Sean cuatro puntos o más, con los desvíos medidos desde el peso mínimo. Entonces (CI) y nuestra segunda condición implican la tercera. Su orden $\le_{\rm lex}$ es el nuestro.

**Notación de una disposición.** Sea $V$ una disposición con $m$ letras. La leemos como una lista de letras, bloque por bloque. Un entero $k$ con $0\le k\le m$ es un *corte* de $V$ si las primeras $k$ letras son una unión de bloques. $V_{\le k}$ es el conjunto de las primeras $k$ letras. $V_{>k}$ es el conjunto de las demás. Los bloques tienen una o dos letras. Entonces, de dos enteros seguidos, al menos uno es un corte.

**Terna.** La palabra $W_i$ tiene una *terna* si $[p_{i-2}\,p_{i-1}]$ es una pareja suya. Equivale a: $\{p_{i-2},p_{i-1},p_i\}$ es una recta. Es la terna de T3, §5.4.

**Simetría.** Invertimos el orden de los bloques en las dos disposiciones de una transición. La compatibilidad no cambia. Sea $T$ la masa total vieja. Los cortes invertidos son $T-c$ y $T+a_g-c'$. La condición $c\le c'\le c+a_g$ equivale a $T-c\le T+a_g-c'\le T-c+a_g$.

## 3. Lema 1: criterio por parejas

**Lema 1.** Sea $V$ una disposición de una palabra con letras $S$, con $|S|=m$. Sea $g$ más pesada que toda letra de $S$. Sea $V'$ una disposición de una palabra con letras $S\cup\{g\}$. Suponemos el régimen para las letras de $S\cup\{g\}$. Para cada pareja $Q$ de $V'$, sean $A_Q$ y $B_Q$ los conjuntos de letras anteriores y posteriores a $Q$. La transición de $V$ a $V'$ es compatible si y solo si cada pareja $Q$ de $V'$ cumple:

- (I) si $g\notin A_Q$: $|A_Q|$ no es corte de $V$, o $A_Q\ge_{\rm lex}V_{\le|A_Q|}$;
- (D) si $g\notin B_Q$: $m-|B_Q|$ no es corte de $V$, o $B_Q\ge_{\rm lex}V_{>m-|B_Q|}$.

Solo las parejas de $V'$ imponen condiciones. Una pareja anterior al bloque de $g$ solo tiene (I). Una posterior solo tiene (D). La pareja de $g$, si existe, tiene las dos.

**Cita.** El contenido es previo. Es el Lema 3c de T3, §5.4, que sale del Lema R de las notas del 28 de noviembre. [CRITERIO_SIN_PESOS](CRITERIO_SIN_PESOS.md), Proposición 2, lo lee desde las parejas. Acá va agrupado por parejas y con prueba, para que la nota se lea sola.

*Prueba.* El corte de $V$ en la posición $k$ vale $c_k=kW+\varepsilon(V_{\le k})$. El corte de $V'$ en la posición $j$ vale $c'_j=jW+\varepsilon(V'_{\le j})$. La ventana es $a_g=W+\varepsilon_g$. Todo desvío total es menor que $W$.

Paso 1. Si $c_k\le c'_j\le c_k+a_g$, entonces $j=k$ o $j=k+1$. Si $j\le k-1$: $c'_j<(j+1)W\le kW\le c_k$. Si $j\ge k+2$: $c'_j\ge(k+2)W>(k+1)W+\varepsilon(V_{\le k})+\varepsilon_g=c_k+a_g$.

Paso 2. El corte nuevo $j=k$ sirve si y solo si $\varepsilon(V'_{\le k})\ge\varepsilon(V_{\le k})$. Si $g\in V'_{\le k}$, vale: $\varepsilon_g$ supera a $\varepsilon(S)$. Si no, equivale a $V'_{\le k}\ge_{\rm lex}V_{\le k}$.

Paso 3. El corte nuevo $j=k+1$ sirve si y solo si $\varepsilon(V'_{\le k+1})\le\varepsilon(V_{\le k})+\varepsilon_g$. Si $g\notin V'_{\le k+1}$, vale. Si no, equivale a $V'_{\le k+1}\setminus\{g\}\le_{\rm lex}V_{\le k}$. Pasamos a complementos en $S$. Dos conjuntos y sus complementos tienen la misma diferencia simétrica. Entonces la condición equivale a $V'_{>k+1}\ge_{\rm lex}V_{>k}$.

Paso 4. Sea $u$ la cantidad de letras de $V'$ antes del bloque de $g$. Sea $s$ el tamaño de ese bloque. Fijamos un corte $k$ de $V$.

- Caso $k+1\le u$. Si $k+1$ es corte de $V'$, sirve por el paso 3. Si no, hay una pareja $Q$ en los lugares $k+1$ y $k+2$. Está antes del bloque de $g$. Entonces $k$ es corte de $V'$ y $V'_{\le k}=A_Q$. Por el paso 2, $k$ queda servido si y solo si $A_Q\ge_{\rm lex}V_{\le k}$.
- Caso $k\ge u+s$. Si $k$ es corte de $V'$, sirve por el paso 2. Si no, hay una pareja $Q$ en los lugares $k$ y $k+1$. Está después del bloque de $g$. Entonces $k+1$ es corte de $V'$ y $V'_{>k+1}=B_Q$, con $|B_Q|=m-k$. Por el paso 3, $k$ queda servido si y solo si $B_Q\ge_{\rm lex}V_{>k}$.
- Caso $s=1$ y $k=u$. Los enteros $u$ y $u+1$ son cortes de $V'$ y $V'_{>u+1}$ es el complemento de $V'_{\le u}$. El paso 2 pide $V'_{\le u}\ge_{\rm lex}V_{\le u}$. El paso 3 pide lo contrario. Una de las dos vale. El corte queda servido.
- Caso $s=2$. Sea $Q$ la pareja de $g$, en los lugares $u+1$ y $u+2$. Para $k=u$ solo está el corte nuevo $u$: hace falta $A_Q\ge_{\rm lex}V_{\le u}$. Para $k=u+1$ solo está el corte nuevo $u+2$: hace falta $B_Q\ge_{\rm lex}V_{>u+1}$, con $|B_Q|=m-u-1$.

Cada pareja $Q$ con $g\notin A_Q$ aparece una vez, con $k=|A_Q|$. Cada pareja con $g\notin B_Q$ aparece una vez, con $k=m-|B_Q|$. Eso es (I) y (D). $\square$

**Lema 2 (los más livianos).** Sea $\Lambda$ un conjunto de letras. Sea $T$ el conjunto de sus $k$ letras más livianas. Todo $A\subseteq\Lambda$ con $|A|=k$ cumple $A\ge_{\rm lex}T$.

*Prueba.* Si $A\ne T$, toda letra de $A\setminus T$ pesa más que toda letra de $T$. La letra más pesada de $A\triangle T$ está en $A$. $\square$

Usamos además este hecho. Sean $A$ y $B$ del mismo tamaño y sea $C$ un conjunto de letras ajeno a los dos. Entonces $A\ge_{\rm lex}B$ equivale a $A\cup C\ge_{\rm lex}B\cup C$. La diferencia simétrica es la misma.

## 4. Lema 3: regla de protección

**Lema 3.** Sea $V$ una disposición con letras $S$. Sea $t$ la letra más pesada de $S$. Suponemos que $t$ está en el último bloque de $V$. Sea $g$ más pesada que $t$. Sea $M'$ el conjunto de parejas de una palabra con letras $S\cup\{g\}$. Suponemos que $[t\,g]$ no está en $M'$. Sea $V'$ la disposición que pone primero el bloque de $t$, último el bloque de $g$ y los demás bloques en cualquier orden. Entonces la transición de $V$ a $V'$ es compatible. La letra $g$ está en el último bloque de $V'$.

**Cita.** Es la regla del Teorema 7 de T3, §5.4, en el lenguaje de inserción e invertida por la simetría. Allá: primero el bloque $G$ de la letra nueva y último el bloque de la más pesada fuera de $G$. La prueba sin terna es la de T3.

*Prueba.* Sea $m=|S|$. Usamos el Lema 1 con cada pareja $Q$ de $V'$.

- $Q$ es el bloque de $t$. Entonces $A_Q=\emptyset$ y vale (I). Como $g\in B_Q$, no hay (D).
- $Q$ está en el medio. Como $g\in B_Q$, no hay (D). Vale $t\in A_Q$ y $|A_Q|\le m-1$. Un corte $k<m$ de $V$ deja afuera el último bloque. Entonces $t\notin V_{\le k}$. La letra más pesada de $A_Q\triangle V_{\le k}$ es $t$ y está en $A_Q$. Vale (I).
- $Q=[x\,g]$ es el bloque de $g$. Entonces $B_Q=\emptyset$ y vale (D). Además $A_Q=S\setminus\{x\}$, con $x\ne t$. Si $m-1$ es corte de $V$, el último bloque de $V$ es $t$ solo. Entonces $V_{\le m-1}=S\setminus\{t\}$. La diferencia simétrica es $\{t,x\}$ y $t\in A_Q$. Vale (I). $\square$

## 5. Lema 4: dos pasos

Son tres palabras seguidas. La tercera tiene una terna.

**Hipótesis.** Sea $L$ un conjunto de $n\ge1$ letras. Sea $r$ la más pesada. Sean $t$ y $g$ dos letras más, con $t$ más pesada que $r$ y $g$ más pesada que $t$. Vale el régimen para $L\cup\{t,g\}$.

- $V^-$ es una disposición de una palabra con letras $L$. La letra $r$ está en su último bloque.
- $M$ es el conjunto de parejas de una palabra con letras $L\cup\{t\}$. La letra $t$ es suelta en $M$.
- $M'=N\cup\{[t\,g]\}$ es el conjunto de parejas de una palabra con letras $L\cup\{t,g\}$. $N$ es un conjunto de parejas de $L$.

No pedimos nada más sobre $M$ y $N$. Pueden compartir parejas.

**Lema 4.** Bajo esas hipótesis existen una disposición $V$ de la segunda palabra y una disposición $V'$ de la tercera con las transiciones de $V^-$ a $V$ y de $V$ a $V'$ compatibles. En $V'$ el bloque $[t\,g]$ es el primero o el último.

La prueba da $V$ y $V'$ en forma explícita. Dependen de $M$ y de $N$, pero no de $V^-$.

### Caso C: $r$ tiene pareja en $M$

Sea $[r\,u]$ esa pareja. Sea $k\ge1$ la cantidad de parejas de $M$. Sean $P_2,\dots,P_k$ las otras parejas. Sean $\lambda_1,\dots,\lambda_s$ las letras de $L$ sueltas en $M$, con $s=n-2k$.

$$V=[r\,u]\;P_2\cdots P_k\;\;t\;\;\lambda_1\cdots\lambda_s.$$

Miramos los bloques de $N$ sin el bloque de $r$. Una *unidad* es una pareja de $N$, o dos letras sueltas de $N$ puestas seguidas. Elegimos $k-1$ unidades $E_1,\dots,E_{k-1}$. Sea $F$ la lista de los bloques restantes, en cualquier orden.

$$V'=[t\,g]\;E_1\cdots E_{k-1}\;F\;(\text{bloque de }r\text{ en }N).$$

*Hay $k-1$ unidades.* Sin el bloque de $r$ quedan $n-1$ o $n-2$ letras. Si quedan $j$ parejas y $\ell$ sueltas, hay $j+\lfloor\ell/2\rfloor$ unidades. Ese número es $\lfloor(n-1)/2\rfloor$ o $\lfloor(n-2)/2\rfloor$. Como $2k\le n$, vale $k-1\le\lfloor(n-2)/2\rfloor$.

*De $V^-$ a $V$.* La letra nueva es $t$. Las parejas de $V$ están antes de $t$: no tienen (D). La pareja $[r\,u]$ tiene $A=\emptyset$. La pareja $P_i$ tiene $r\in A$ y $|A|=2(i-1)\le n-2$. Un corte $k'<n$ de $V^-$ deja afuera su último bloque: $r\notin V^-_{\le k'}$. La letra $r$ es la más pesada de $L$. Vale (I).

*De $V$ a $V'$.* La letra nueva es $g$. La palabra vieja $V$ tiene $n+1$ letras. Sus cortes son $0,2,4,\dots,2k$ y todos los enteros de $2k+1$ a $n+1$.

- $Q=[t\,g]$. Vale $A_Q=\emptyset$: se cumple (I). Vale $|B_Q|=n$: el entero $n+1-n=1$ no es corte de $V$. Se cumple (D).
- $Q=E_i$, una pareja. Como $g\in A_Q$, no hay (I). Vale $|B_Q|=n-2i$. El entero $n+1-|B_Q|=2i+1$ es impar y menor que $2k$. No es corte de $V$. Se cumple (D).
- $Q$ es una pareja de $F$, o el bloque de $r$. Como $g\in A_Q$, no hay (I). Antes de $Q$ hay al menos $2k$ letras. Entonces $|B_Q|\le s$ y $V_{>n+1-|B_Q|}$ está formado por letras $\lambda$. No contiene a $r$ ni a $t$. Si $Q$ es el bloque de $r$, $B_Q=\emptyset$. Si no, $r\in B_Q$ y $t\notin B_Q$. La letra más pesada de la diferencia simétrica es $r$. Se cumple (D).

### Caso A: $r$ es suelta en $M$

Sea $K=L\setminus\{r\}$. Tomamos

$$V=r\;U\;t,\qquad V'=X\;[t\,g],$$

con $U$ una disposición de los bloques de $M$ en $K$ y $X$ una disposición de los bloques de $N$ en $L$.

*De $V^-$ a $V$.* Vale por el Lema 3, con cualquier $U$. La palabra nueva no tiene la pareja $[r\,t]$.

*De $V$ a $V'$.* La pareja $[t\,g]$ tiene $A=L=V_{\le n}$ y $B=\emptyset$. Cumple (I) y (D). Una pareja $Q$ de $X$ tiene $g\in B_Q$: solo tiene (I). Sea $k=|A_Q|$. Si $k\ge1$: $k$ es corte de $V$ si y solo si $k-1$ es corte de $U$, y $V_{\le k}=\{r\}\cup U_{\le k-1}$. Queda esta condición:

> $(\ast)$ Para cada pareja $Q$ de $X$ con $k=|A_Q|\ge1$ y $k-1$ corte de $U$: $A_Q\ge_{\rm lex}\{r\}\cup U_{\le k-1}$.

Si $K=\emptyset$, $X$ no tiene parejas. Si no, sea $h$ la letra más pesada de $K$. Decimos que $U$ *termina en $h$* si su último bloque es el bloque de $h$ en $M$. En ese caso, $h\notin U_{\le c}$ para todo corte $c<n-1$ de $U$. Toda pareja $Q$ de $X$ tiene $|A_Q|-1\le n-3$.

**A1: $r$ es suelta en $N$.** $U$ termina en $h$. $X$ pone $r$, después el bloque de $h$ en $N$ y después el resto. Si el bloque de $h$ es una pareja $Q$: $A_Q=\{r\}=\{r\}\cup U_{\le0}$. Toda otra pareja tiene $r,h\in A_Q$. La letra más pesada de la diferencia simétrica es $h$ y está en $A_Q$.

**A2: $[r\,y]\in N$ con $y=h$.** $U$ termina en $h$. $X$ pone $[r\,y]$ y después el resto. La pareja $[r\,y]$ tiene $A=\emptyset$. Toda otra pareja tiene $r,h\in A_Q$. Vale como en A1.

**A3: $[r\,y]\in N$, $y\ne h$ y $h$ es suelta en $N$.** $U$ termina en $h$. $X$ pone $[r\,y]$, después $h$ y después el resto. La pareja $[r\,y]$ tiene $A=\emptyset$. Toda otra pareja tiene $r,h\in A_Q$. Vale como en A1.

**A4: $[r\,y]\in N$ y $[h\,z]\in N$, con $y\ne h$.** $X$ pone $[r\,y]$, después $[h\,z]$ y después el resto. La pareja $[h\,z]$ tiene $A=\{r,y\}$ y $k=2$. Toda pareja posterior tiene $r,y,h,z\in A_Q$ y $k\ge4$. Hay tres opciones para $U$.

- $M$ tiene una pareja $P$ en $K$ sin $h$. $U$ empieza con $P$ y termina en $h$. Entonces $1$ no es corte de $U$: la pareja $[h\,z]$ no tiene condición. Las posteriores valen como en A1.
- No hay tal pareja, e $y$ es suelta en $M$. $U$ empieza con $y$ y termina en $h$. Para $[h\,z]$: $\{r,y\}=\{r\}\cup U_{\le1}$. Las posteriores valen como en A1.
- En otro caso, toda pareja de $M$ contiene a $h$, e $y$ no es suelta. Entonces $[y\,h]$ es la única pareja de $M$. Sea $\Lambda=K\setminus\{y,h\}$. $U$ pone $[y\,h]$ y después las letras de $\Lambda$ por peso creciente. Entonces $1$ no es corte de $U$: la pareja $[h\,z]$ no tiene condición. Para una pareja posterior, $k-1\ge3$ y $U_{\le k-1}$ es $\{y,h\}$ más las $k-3$ letras más livianas de $\Lambda$. Además $A_Q$ es $\{r,y,h\}$ más $k-3$ letras de $\Lambda$. Vale $(\ast)$ por el Lema 2.

En todos los casos $[t\,g]$ es el primer o el último bloque de $V'$. $\square$

**Ejemplo del caso C.** Letras $0<1<2<3<t<g$. $V^-=2\;0\;1\;3$, $M=\{[2\,3]\}$, $N=\{[0\,2],[1\,3]\}$. El lema da $V=[2\,3]\;t\;0\;1$ y $V'=[t\,g]\;[0\,2]\;[1\,3]$. Con $t$ última en $V$ y $[t\,g]$ última en $V'$ no hay solución: ver el §9.

## 6. Teorema L

**Teorema L.** Supongamos rectas de a lo sumo tres puntos y el régimen lexicográfico del §2. Entonces el orden $p_0,\dots,p_{n-1}$ admite pila anidada.

*Prueba.* Si $n\le2$ no hay transiciones y no hay nada que probar. Sea $n\ge3$. Usamos dos hechos. Salen de que dos rectas distintas comparten a lo sumo un punto.

- (H1) Dos palabras seguidas no tienen terna las dos. Serían las rectas $\{p_{i-2},p_{i-1},p_i\}$ y $\{p_{i-1},p_i,p_{i+1}\}$.
- (H2) Si $W_{i+2}$ tiene terna, $p_i$ es suelta en $W_{i+1}$. Una pareja $[x\,p_i]$ de $W_{i+1}$ daría la recta $\{x,p_i,p_{i+1}\}$. La única recta por $p_i$ y $p_{i+1}$ es $\{p_i,p_{i+1},p_{i+2}\}$.

*Invariante de punta.* La disposición $D_i$ tiene a su letra más pesada $p_{i-1}$ en el primer bloque o en el último.

Armamos las disposiciones por etapas. Cada etapa parte de una $D_i$ con el invariante. Por la simetría del §2 suponemos $p_{i-1}$ en el último bloque: si está en el primero, invertimos $D_i$, aplicamos el lema e invertimos lo que resulte.

Empezamos con $D_1=(p_0)$. Sea $D_i$ con el invariante, con $i\le n-2$.

- Etapa doble. Si $i+2\le n-1$ y $W_{i+2}$ tiene terna, usamos el Lema 4 con $V^-=D_i$, $r=p_{i-1}$, $t=p_i$, $g=p_{i+1}$, $M=M_{i+1}$ y $M'=M_{i+2}$. La letra $t$ es suelta en $M$ por (H2). Las demás parejas de $M_{i+2}$ no tocan a $p_i$ ni a $p_{i+1}$: forman $N$. El lema da $D_{i+1}$ y $D_{i+2}$. La disposición $D_{i+2}$ cumple el invariante. Seguimos desde $i+2$.
- Etapa simple. Si no, y $W_{i+1}$ no tiene terna, usamos el Lema 3 con $V=D_i$, $t=p_{i-1}$ y $g=p_i$. Da $D_{i+1}$ con el invariante. Seguimos desde $i+1$.
- Arranque con terna. Queda el caso en que $W_{i+1}$ tiene terna. Solo pasa con $i=1$. Razón: a $D_i$ con $i\ge2$ se llega por una etapa simple desde $i-1$, por una doble desde $i-2$ o por el arranque, con $i=2$. La simple solo se usa cuando $W_{i+1}$ no tiene terna: si la tuviera, se habría usado la doble. La doble y el arranque terminan en una palabra $W_i$ con terna, y (H1) da que $W_{i+1}$ no tiene. Con $i=1$: $D_2=([p_0\,p_1])$. Sus cortes son $0$ y $a_{p_0}+a_{p_1}$. Los cortes de $D_1$ son $0$ y $a_{p_0}$. La ventana es $a_{p_1}$. La transición es compatible y vale el invariante.

Las etapas llegan a $D_{n-1}$. Todas las transiciones son compatibles. $\square$

En una etapa doble, la disposición media $D_{i+1}$ puede no cumplir el invariante. Pasa en el caso C.

**Corolario L1 (todo punto puede ser el último).** Sean $x_1,\dots,x_n$ los puntos, con pesos $a_{x_k}=W+\varepsilon_k$ y $\varepsilon_1\ge0$. Supongamos $\varepsilon_k>\varepsilon_1+\dots+\varepsilon_{k-1}$ para $2\le k\le n$ y $W>\varepsilon_1+\dots+\varepsilon_n$. Sea $f$ un punto. El orden que pone los demás puntos por peso creciente y después $f$ admite pila anidada.

La hipótesis excluye empates: los desvíos son todos distintos.

*Prueba.* Quitamos $f=x_j$. Los otros puntos quedan en el mismo orden. Para cada $k\ne j$, la suma de los desvíos anteriores pierde el término $\varepsilon_j$ o queda igual. La suma total no sube. Entonces los otros puntos cumplen el régimen, con $f$ como último punto. Vale el Teorema L. $\square$

## 7. Lectura y alcance

**En el lenguaje de T3.** Las notas de T3 borran puntos. Su orden es el inverso del nuestro. Su primer centro es nuestro último punto. Su regla R1 es nuestro orden por peso. Con ese diccionario, el Teorema L quita del Teorema 7 de T3 la hipótesis «sin terna dañina». El Teorema 7 tiene además una hipótesis de rango, propia de su marco. El Corolario L1 es la hipótesis FC de T3, §3.1, en el régimen lexicográfico. Esta nota no revisa la traducción entre los dos marcos. La prueba está escrita entera en el marco del §2.

**Qué cubre.** Todo sistema de ternas, con cualquier cantidad de puntos. Todo orden de los pesos: el régimen se puede poner sobre cualquier rotulado. Los pesos de $p_0,\dots,p_{n-2}$ son todos distintos. El peso de $p_{n-1}$ es libre.

**Qué no cubre.**

- Pesos fuera del régimen. Los pesos del régimen son casi iguales y cada desvío supera a la suma de los menores. Es una parte delgada de los pesos casi iguales.
- Otros pesos casi iguales. T3, §5.4, midió que la regla de protección falla fuera del régimen aun sin terna. El Lema 1 cambia: las comparaciones dejan de depender solo de la letra más pesada.
- Rectas de cuatro puntos o más. Ahí el enunciado es falso: ver el Ejemplo B, abajo.
- El caso general. No lo afirmamos.

**Comparación.** El Teorema 3 de [RESULTADO](../../RESULTADO.md) cubre pesos que crecen rápido. El Teorema L cubre un extremo opuesto: pesos casi iguales con desvíos que crecen rápido.

### Una recta de cuatro puntos

El enunciado del Teorema L es falso con rectas de cuatro puntos. El antecedente es el Lema D de [ULTIMO_PUNTO_LIBRE](ULTIMO_PUNTO_LIBRE.md). Su espacio es la unión de dos rectas de cinco puntos o más por el punto más pesado. Su hipótesis de pesos vale con los pesos del Corolario L1. El ejemplo que sigue es más chico y usa una sola recta larga.

**Hecho B (bloques largos).** Admitimos rectas de cualquier largo y cualquier orden de inserción. Cada recta por el centro da un bloque con sus puntos anteriores. Los pesos de las letras son $W+\varepsilon_x$, con $\varepsilon_x\ge0$ y $W$ mayor que la suma de los desvíos. Es la tercera condición del régimen. Sea $V'$ una disposición con un bloque de tres letras o más. Sea $V$ una disposición de la palabra anterior, con la transición de $V$ a $V'$ compatible. Entonces $V$ tiene un bloque de dos letras o más.

*Prueba.* El paso 1 del Lema 1 solo usa la tercera condición. No usa el tamaño de los bloques ni el orden de los pesos. Un corte de $V$ en la posición $k$ solo admite cortes de $V'$ en las posiciones $k$ y $k+1$. Sea $m$ la cantidad de letras de $V$. El bloque ocupa los lugares $j+1,\dots,j+b$ de $V'$, con $b\ge3$ y $j+b\le m+1$. Los enteros $j+1$ y $j+2$ no son cortes de $V'$. Entonces $j+1$ no es corte de $V$. Vale $1\le j+1\le m-1$. Las letras de $V$ en los lugares $j+1$ y $j+2$ comparten bloque. $\square$

**Ejemplo B.** Siete puntos. Una recta $\ell=\{x_1,x_2,x_3,x_4\}$ y tres puntos $q_1,q_2,q_3$ fuera de ella. Las demás rectas tienen dos puntos. Los pesos cumplen las hipótesis del Corolario L1, con
$$a_{x_1}<a_{x_2}<a_{x_3}<a_{q_1}<a_{q_2}<a_{x_4}<a_{q_3}.$$
El orden por peso no admite pila anidada con ningún último punto.

*Prueba.* Sea $\sigma$ un orden de inserción cualquiera con pila anidada. Sea $c$ el último punto de $\ell$ en $\sigma$. Su palabra tiene un bloque con los otros tres puntos de $\ell$. Sea $g$ el punto anterior a $c$ en $\sigma$. Por el Hecho B, la palabra de $g$ tiene un bloque de dos letras o más. Ese bloque sale de una recta por $g$ con dos puntos anteriores a $g$. La única recta de tres puntos o más es $\ell$. Entonces $g\in\ell$: los dos últimos puntos de $\ell$ son vecinos en $\sigma$.

Sea ahora $\sigma$ el orden por peso con último punto $f$. Si $f\notin\ell$, los dos últimos puntos de $\ell$ son $x_3$ y $x_4$. Entre ellos queda $q_1$ o $q_2$. Si $f\in\ell$, el último punto de $\ell$ es $f$ y el punto anterior es $q_3$. En ningún caso son vecinos. $\square$

Con los mismos pesos, el orden $x_1,x_2,x_3,x_4,q_1,q_2,q_3$ sí admite pila anidada. El control lo comprueba por búsqueda exhaustiva. Ese orden no sigue los pesos. El Teorema 5 de RESULTADO de la raíz ya recorre cada recta larga con centros seguidos. Ese teorema es para pesos unitarios.

**Lectura.** Con pesos casi iguales, una recta larga obliga a elegir el orden según las rectas. El orden por peso con último punto libre no alcanza.

## 8. Control

`control_regimen_lexicografico.py` tiene cinco partes. Usa pesos enteros del régimen y la definición de compatibilidad por cortes. La salida está en `control_regimen_lexicografico.log`.

- Parte 1. Lema 1 contra la definición: 300 000 transiciones al azar con palabras de hasta 9 letras. Coinciden todas.
- Parte 2. Lema 3: toda palabra de hasta 5 letras con todo orden del medio, y 100 000 palabras al azar de 6 a 14 letras. Son 123 380 transiciones, sin fallas.
- Parte 3. Lema 4: todos los pares $M$, $N$ con $1\le n\le6$, con parejas comunes o sin ellas, y toda disposición $V^-$ con $r$ en el último bloque. Más 100 000 sorteos con $n=7$ y $n=8$. Son 4 691 106 transiciones, sin fallas.
- Parte 4. Teorema L: la pila que arma la prueba, verificada entera. Todos los sistemas rotulados de 3 a 7 puntos: 2, 5, 26, 271 y 5596. Sistemas de Steiner de 7, 9, 13 y 15 puntos, menos 0 a 3 puntos, con 3000 rótulos al azar cada uno. 3000 sistemas al azar de 8 a 40 puntos. Sin fallas.

- Parte 5. Hecho B: 20 000 transiciones con un bloque nuevo de tres o cuatro letras y letras viejas sueltas. Ninguna es compatible. Ejemplo B: búsqueda exhaustiva de pila con cada último punto. Ninguno sirve. El orden que empieza por la recta sí admite pila.

Los sistemas rotulados completos cubren todo último punto. El control usó todos los casos del Lema 4.

El control comprueba casos. Las pruebas del §3 al §7 son a mano.

La [revisión independiente](REVISION_REGIMEN_LEXICOGRAFICO.md) rehízo las comprobaciones con otro programa. El revisor no leyó el control.

## 9. Intentos previos de esta etapa

- **La terna con $t$ siempre última.** Primero probé resolver la terna con $t$ última en $V$ y $[t\,g]$ última en $V'$, en todos los casos. Falla. Ejemplo: $M=\{[2\,3]\}$ y $N=\{[0\,2],[1\,3]\}$ con letras $0<1<2<3$. La condición (I) con $V^-=2\,0\,1\,3$ obliga a que $V$ empiece con $[2\,3]$. Sea $V'=X\,[t\,g]$. La segunda pareja de $X$ empieza en el corte $2$ de $V$. Su prefijo es $\{0,2\}$ o $\{1,3\}$. Ninguno es $\ge_{\rm lex}\{2,3\}$. El caso C lo resuelve: pone $[t\,g]$ primero y usa que el corte $1$ cae dentro de $[2\,3]$.
- **Reglas fijas.** T3, §5.4, ya registra que su Regla A no alcanza con terna dañina. En la exploración de esta etapa probé otras reglas de un solo paso: ordenar los bloques por una clave fija. Todas fallaron en algún sistema de 9 puntos. No dejo control de esas mediciones. El Lema 4 no es una regla de un solo paso: elige $D_{i+1}$ mirando $M_{i+2}$.
