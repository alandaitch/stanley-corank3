# La cima de un primer prefijo malo en exactamente cuatro ternas

24 de diciembre de 2026. Claude Opus 5.5, a pedido de Alan Daitch.

Ningún humano revisó este texto. No hay prueba general. Tiene revisión independiente por IA: [REVISION_CIMA_CUATRO_TERNAS.md](REVISION_CIMA_CUATRO_TERNAS.md). Sus hallazgos se aplicaron. Una segunda vuelta comprobó los cambios. Sus tres hallazgos nuevos también se aplicaron.

## Alcance

- El modelo es el de [La cima en tres ternas](CIMA_TRES_TERNAS.md). Usa el orden por peso puro y la pila de un lado.
- La pregunta: un primer prefijo malo tiene la cima en exactamente cuatro ternas. ¿Qué ventanas finales sobreviven? ¿Hay una reducción a un caso tratado?
- La nota usa el método de dos pasos de esa nota. Mira las ventanas finales $(i,4)$, con $i$ de 1 a 4.
- No usa un tercer paso.
- Toda cifra sale del registro [cima_cuatro_ternas.log](cima_cuatro_ternas.log). Cito sus secciones como «registro, §k».

## Resumen

| resultado | estado | control |
|---|---|---|
| Reglas forzadas (§1) | a mano | — |
| Lema M: monotonía de la cima en forma de cadena (§3.1) | a mano; es el Lema C de Once puntos | — |
| Proposición I⁺: fallas de $(1,4)$ con todo $c\ge8$ (§3.2) | a mano, candidata | registro, §6 |
| Proposición J⁺: fallas de $(2,4)$ con todo $c\ge8$ (§3.2) | a mano, candidata | registro, §7 y §14 |
| Lema de anclaje (§3.3) | a mano, candidato | registro, §8 |
| Corolario A: una lista por partición (§3.4) | a mano, candidato | registro, §9 |
| Lema de anclaje doble (§3.5) | a mano, candidato | registro, §10 |
| Corolario B: una lista por partición, anclaje doble (§3.6) | a mano, candidato | registro, §11 |
| Ventanas finales con falla y con lista cerrada (§4.2) | asistido por cómputo, alcance exacto | registro, §4, §9, §11 y §14 |
| Independencia del orden en las familias ancladas (§3.4) | visto en datos, $c\le10$ | registro, §9 y §11 |
| Sistemas malos mínimos de 9 puntos (§4.1) | visto en datos | registro, §3 |
| Listas universales (§4.3) | asistido por cómputo, alcance exacto | registro, §12 |
| Cuatro intentos fallidos (§5) | contraejemplos por cómputo | registro, §4, §5, §9, §13 y §14 |

En pocas palabras:

- No hallé una reducción.
- Sea $i$ la cantidad de parejas de $W_{c-1}$. El método de dos pasos no excluye $i=1$, 2, 3 ni 4. No estudié $i\ge5$.
- Con la sola pareja $\{c-3,c-2\}$ en $W_{c-1}$, el problema de dos pasos baja a uno.

## 1. Marco

Uso las definiciones de [La cima en tres ternas](CIMA_TRES_TERNAS.md), §1 y §2. Las repito en breve.

- Las letras son $0,\dots,c-1$, de menor a mayor peso. Escribo $n=c-2$ y $g=c-1$.
- La terna $\{x,y,c\}$ da la pareja $\{x,y\}$ de $W_c$. Las demás letras de $W_c$ son sueltas.
- Una *disposición* es un orden de bloques. Un bloque es una pareja o una letra suelta.
- Una *lista* es una disposición sin parejas. Un *prefijo* es la unión de los primeros bloques.
- *Orden de Gale.* Sean $X$ e $Y$ del mismo tamaño, ordenados de menor a mayor. Comparamos letra a letra. $X\preceq Y$ si cada letra de $X$ no pesa más que la de $Y$.
- *Servir.* Sea $P$ un prefijo del origen y $V$ uno del destino. Regla (i): $|V|=|P|$ y $P\preceq V$. Regla (ii): $|V|=|P|+1$ y $V\preceq P\cup\{g'\}$. La letra $g'$ es la letra nueva del paso.
- *Transición* $D\to E$: todo prefijo de $D$ tiene un prefijo de $E$ que lo sirve.
- *Cadena* $C\to B\to E$: $C$ es de $W_{c-2}$, $B$ de $W_{c-1}$ y $E$ de $W_c$. La letra nueva de $C\to B$ es $n$. La de $B\to E$ es $g$.
- Una lista es *cerrada* si no tiene cadena. Es una *falla* si es cerrada y tiene continuación en $W_{c-1}$.
- *Ventana $(i,j)$:* $W_{c-1}$ tiene $i$ parejas y $W_c$ tiene $j$. Es *final* si toda letra $\le c-3$ está en una pareja de $W_{c-1}$ o de $W_c$.
- *Compatibles:* dos ternas comparten a lo sumo un punto. Todas las ventanas contadas son compatibles.
- *Tipo de separación.* Dos parejas de $W_c$ están *separadas* si una queda entera debajo de la otra. El tipo es la lista de grados del grafo de separación, de mayor a menor. El tipo 0000 no tiene parejas separadas.
- *Forma simétrica.* Invertir el orden de las disposiciones conserva las transiciones. Intercambia las reglas (i) y (ii). Ver [el puente](DOMINANCIA_DE_UN_LADO.md), §3.

Notación. $C_k$ es el conjunto de las primeras $k$ letras de la lista $C$. Escribo $m=c-2$: es el tamaño de $C$. $T{\uparrow}$ y $T{\downarrow}$ son el tramo $T$ en orden creciente y decreciente. $T_{\min j}$ son las $j$ letras menores de $T$. $T_{\max j}$ son las $j$ mayores.

Dos hechos del orden de Gale.

- (G1) Sea $A$ disjunto de $S$ y de $S'$. Entonces $A\cup S\preceq A\cup S'$ si y solo si $S\preceq S'$.
- (G2) Si $X\preceq Y$ y $Y\preceq X$, entonces $X=Y$.

**Reglas forzadas (a mano).** Sea $D\to E$ una transición, con origen $D$ y destino $E$. Sea $[a\,b]$ un bloque pareja del destino, después del prefijo $V$. Sea $P$ un prefijo del origen.

1. Si $|P|=|V|$, entonces $P\preceq V$: $P$ usa la regla (i) con $V$.
2. Si $|P|=|V|+1$, entonces $V\cup\{a,b\}\preceq P\cup\{g'\}$: $P$ usa la regla (ii) con $V\cup\{a,b\}$.
3. Si además $P$ es todo el origen, la regla (ii) del punto 2 vale sola.

*Prueba.* Los prefijos del destino tienen tamaños distintos. Después de $V$, el tamaño salta a $|V|+2$. El destino no tiene prefijo de tamaño $|V|+1$.

- Con $|P|=|V|$, la regla (ii) pide tamaño $|V|+1$. No hay. Queda la regla (i), con el único prefijo de tamaño $|V|$.
- Con $|P|=|V|+1$, la regla (i) pide tamaño $|V|+1$. No hay. Queda la regla (ii), con el único prefijo de tamaño $|V|+2$.
- Si $P$ es todo el origen, $P\cup\{g'\}$ es todo el destino. $V\cup\{a,b\}$ también lo es: tiene $|P|+1$ letras. $\square$

La regla figura en el [relevo 22](CONTINUAR_22.md), en «Ideas y datos sin revisar».

*Lema de reducción* ([La cima en tres ternas](CIMA_TRES_TERNAS.md), §5.1). Partimos las parejas de $C$ y quitamos las letras genéricas. Si el caso final tiene cadena, $C$ tiene cadena. Con cuatro parejas en $W_c$, un caso final cumple $8\le c\le 2i+10$. El lema pasa «cerrada» al caso final. No pasa «tiene continuación»: ver (N3).

*Primer prefijo malo.* Todo $C$ alcanzable es cerrado. Ver [La cima en tres ternas](CIMA_TRES_TERNAS.md), §6. Algún $C$ alcanzable es una falla. Ver [Dos parejas en el medio](TRES_TERNAS_DOS_EN_EL_MEDIO.md), §1, «Por qué contamos fallas».

## 2. Condiciones conocidas

Con la cima en exactamente cuatro ternas, un primer prefijo malo cumple esto:

- (N1) $W_{c-1}$ tiene alguna pareja. Es la Consecuencia de [La cima en tres ternas](CIMA_TRES_TERNAS.md), §6.
- (N2) $W_{c-1}$ tiene dos parejas o más, o $W_{c-2}$ tiene alguna. Es un dato de la [revisión de Tres pasos con dos parejas](REVISION_TRES_PASOS_DOS_PAREJAS.md), §6.2.
- (N3) El caso final de cada $C$ alcanzable es cerrado. Sale del Lema de reducción.
- (N4) Si $W_{c-2}$ no tiene parejas, toda lista universal $U_j$ es cerrada. Sale de la Proposición U de [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7.

*Lo que (N3) no da.* Algún $C$ alcanzable es una falla (§1). El Lema de reducción no pasa esa propiedad al caso final. Una falla puede bajar a una lista sin continuación. Ejemplo de la revisión, confirmado por fuerza bruta literal (registro, §14):

- $c=9$, $W_8=\{1,2\}\{3,4\}$ y $W_9=\{1,3\}\{2,4\}\{5,6\}\{7,8\}$. La letra 0 es genérica.
- $C=1\,0\,3\,4\,2\,5\,6$ es una falla. Tiene 16 continuaciones. Ninguna sigue en $W_9$.
- Su caso final es $c=8$, $W_7=\{0,1\}\{2,3\}$ y $W_8=\{0,2\}\{1,3\}\{4,5\}\{6,7\}$, con $C=0\,2\,3\,1\,4\,5$.
- Esa lista no tiene continuación.

Entonces (N3) excluye justo las ventanas finales donde toda lista tiene cadena. No hace falta una falla. Queda abierto si el caso final de algún $C$ alcanzable es una falla.

*Una pareja en $W_{c-1}$.* Con $i=1$, toda lista tiene continuación. Es el Hecho 8 del [puente](DOMINANCIA_DE_UN_LADO.md). Entonces cerrada y falla coinciden.

## 3. Lemas

### 3.1 Monotonía de la cima (antecedente)

[Once puntos](ONCE_PUNTOS_POR_CAPAS.md) prueba a mano el Lema C (monotonía de la cima). Su prueba parte parejas de la última disposición. Lo uso en forma de cadena.

**Lema M (forma de cadena del Lema C de Once puntos; a mano).** Sea $Q\subseteq Q'$: dos palabras $W_c$, dadas por sus parejas. Si una lista es cerrada con $Q$, es cerrada con $Q'$. Si es falla con $Q$, es falla con $Q'$.

*Prueba.* Sea $C\to B\to E'$, con $E'$ de $Q'$. Partimos en $E'$ las parejas de $Q'\setminus Q$. Cada una da dos bloques seguidos. Queda $E$, de $Q$. Todo prefijo de $E'$ es prefijo de $E$. Entonces $B\to E$. La continuación en $W_{c-1}$ no depende de $W_c$. $\square$

No es nuevo. Es la prueba del Lema C, leída en una ventana.

### 3.2 Fallas de $(1,4)$ y de $(2,4)$ con todo $c$

**Proposición I⁺ (a mano, candidata; todo $c\ge8$).** Sea $W_{c-1}$ con la sola pareja $\{c-3,c-2\}$. Sean $w,x,y,u,v\le c-4$ cinco letras distintas. Sea $W_c$ con las parejas $\{w,c-3\}$, $\{x,c-2\}$, $\{y,c-1\}$ y $\{u,v\}$. Sea $W_{c-2}$ sin parejas. Entonces toda lista con $c-3$ en una punta es una falla.

*Prueba.* Sin $\{u,v\}$, la lista es cerrada: es la Proposición I de [El caso cruzado](CASO_CRUZADO_TRES_TERNAS.md). El Lema M agrega $\{u,v\}$. Falta una continuación. Sea $C=T\,p$, con $p=c-3$ al final. Sea $B=T\,[p\,n]$, con $T$ en el orden de $C$. Cada $C_k$ con $k<m$ es prefijo de $B$. Se sirve a sí mismo por (i). $C$ entero lo sirve $B$ entero por (ii): los dos lados son $C\cup\{n\}$. Entonces $C\to B$. Con $p$ al principio se usa la forma simétrica. La terna $\{u,v,c\}$ comparte solo $c$ con las demás. $\square$

*Control (registro, §6).* Con $c=8$ hay 60 ventanas y 14 400 listas con $c-3$ en una punta. Con $c=9$ hay 360 ventanas y 518 400 listas. Ninguna lista tiene cadena.

**Proposición J⁺ (a mano, candidata; todo $c\ge8$).** Tomamos las palabras de la Proposición J de [Dos parejas en el medio](TRES_TERNAS_DOS_EN_EL_MEDIO.md). Agregamos a $W_c$ una pareja $\{u,v\}$, con $u<v<c-6$. Entonces las fallas de la Proposición J siguen siendo fallas.

*Prueba.* Es el Lema M. La terna $\{u,v,c\}$ comparte solo $c$ con las de $W_c$. No comparte puntos con las de $W_{c-1}$. $\square$

*Control (registro, §7 y §14).* Con $c=8$ y $\{u,v\}=\{0,1\}$ hay dos palabras $W_7$. En cada una, las listas de la hipótesis son 360. Las 360 son fallas. No hay otras listas cerradas. Una de ellas pasa la fuerza bruta literal.

*Consecuencia (a mano, candidata).* Para todo $c\ge8$ hay fallas con una pareja en $W_{c-1}$ y cuatro en $W_c$. Hay fallas también con dos parejas en $W_{c-1}$.

### 3.3 Lema de anclaje

**Lema de anclaje (a mano, candidato; todo $c$).** Sea $p=c-3$. Supongamos que $\{p,n\}$ es una pareja de $W_{c-1}$. $W_{c-1}$ puede tener otras parejas. Sea $C$ una lista, con $p$ en el lugar $r$. Sea $C\to B$. Entonces el bloque $[p\,n]$ de $B$ ocupa los lugares $r$ y $r+1$. Las letras de $B$ anteriores a él son las de $C_{r-1}$.

*Prueba.* Sea $V$ el prefijo de $B$ anterior a $[p\,n]$. Sea $h=|V|$.

*Paso 1: $r\le h+1$.* Si $h+1=m$, vale. Si no, $C_{h+1}$ es un prefijo propio. La regla forzada (ii) da $V\cup\{p,n\}\preceq C_{h+1}\cup\{n\}$. Por (G1), $V\cup\{p\}\preceq C_{h+1}$. Entonces la letra mayor de $C_{h+1}$ pesa al menos $p$. En $C$, solo $p$ pesa tanto. Entonces $p\in C_{h+1}$.

*Paso 2: $r\ge h+1$.* Invertimos $C$ y $B$. En la inversa de $B$, el bloque $[p\,n]$ sigue a $m-1-h$ letras. Por el paso 1, $p$ está entre las primeras $m-h$ letras de $C$ invertida. Son las letras de $C$ en los lugares $h+1,\dots,m$.

*Paso 3: $V=C_{r-1}$.* Ahora $h=r-1$. Si $h=0$, vale. Si $h+1=m$, $V$ tiene todas las letras menos $p$ y $n$: vale. Si no, la regla forzada (i) da $C_h\preceq V$. La regla forzada (ii) da $V\cup\{p,n\}\preceq C_h\cup\{p,n\}$. Por (G1), $V\preceq C_h$. Por (G2), $V=C_h$. $\square$

*Antecedente.* El Paso 1 de la Proposición I es el caso $r=m$. Allí $p$ es la última letra.

*Control (registro, §8).* Fuerza bruta literal de toda transición $C\to B$, sin el motor.

| $c$ | palabras $W_{c-1}$ | pares $C\to B$ | violaciones |
|---|---|---|---|
| 6 | $\{3,4\}$ | 96 | 0 |
| 7 | $\{4,5\}$ | 1520 | 0 |
| 7 | $\{4,5\}$ y otra pareja: 6 palabras | 1396 | 0 |
| 8 | $\{5,6\}$ | 35 776 | 0 |
| 8 | $\{5,6\}$ y otra pareja: 10 palabras | 37 720 | 0 |
| 9 | $\{6,7\}$ | 1 165 408 | 0 |

### 3.4 Una lista por partición

**Corolario A (a mano, candidato; todo $c$).** Supongamos que $W_{c-1}$ tiene la sola pareja $\{p,n\}$, con $p=c-3$. Sea $T\sqcup T'$ una partición de $\{0,\dots,c-4\}$. Sea $C^\circ=T{\uparrow}\;p\;T'{\downarrow}$. Llamo $T\,p\,T'$ a toda lista con las letras de $T$ antes de $p$.

1. Toda continuación de una lista $T\,p\,T'$ es $X\,[p\,n]\,Y$. $X$ es un orden de $T$. $Y$ es un orden de $T'$.
2. Toda disposición $X\,[p\,n]\,Y$ así es continuación de $C^\circ$.
3. $C^\circ$ es cerrada si y solo si ninguna $X\,[p\,n]\,Y$ tiene continuación en $W_c$.
4. $C^\circ$ es cerrada si y solo si toda lista $T\,p\,T'$ es cerrada.

*Prueba.* (1) es el Lema de anclaje. No hay otras parejas: $X$ e $Y$ son letras sueltas.

(2) Sea $B=X\,[p\,n]\,Y$. Recorremos los prefijos de $C^\circ$.

- $T_{\min j}$, con $j\le|T|$. Lo sirve $X_j$ por (i). Vale porque $X_j\subseteq T$.
- $T\cup\{p\}$. Lo sirve $T\cup\{p,n\}$ por (ii). Los dos lados son iguales.
- $T\cup\{p\}\cup T'_{\max j}$, con $j\ge1$. Lo sirve $T\cup\{p,n\}\cup Y_j$ por (ii). Por (G1) basta $Y_j\preceq T'_{\max j}$. Vale porque $Y_j\subseteq T'$.

(3) Por (1) y (2), las continuaciones de $C^\circ$ son justo las $X\,[p\,n]\,Y$.

(4) Si $C^\circ$ es cerrada, ninguna $X\,[p\,n]\,Y$ continúa, por (3). Por (1), toda lista $T\,p\,T'$ es cerrada. La vuelta vale: $C^\circ$ es una de esas listas. $\square$

*Lectura.* Con esa sola pareja en $W_{c-1}$, el problema de dos pasos baja a uno. Para cada partición, hay que ver si alguna $X\,[p\,n]\,Y$ continúa en $W_c$.

*Antecedente.* El «Patrón» de [El caso cruzado](CASO_CRUZADO_TRES_TERNAS.md), §2, ya muestra esta forma en datos. Allí $W_c$ tiene tres parejas. Con $c=9$ y $W_8=\{6,7\}$, las cerradas son $T\,6\,T'$. Las letras de $T$ y de $T'$ van en cualquier orden. El Lema de anclaje y el Corolario A son nuevos como pruebas.

*Independencia del orden (visto en datos).* Con $c\le10$, en cada partición las listas $T\,p\,T'$ son todas cerradas o ninguna. Entonces las cerradas suman $\sum|T|!\,|T'|!$ sobre las particiones con $C^\circ$ cerrada. Sin el dato, esa suma es solo una cota inferior.

*Control (registro, §9).* Recorre las ventanas finales con $W_{c-1}=\{c-3,c-2\}$. Hace tres comprobaciones, con $c\le10$:

- (a) La parte (3). Compara el motor con la búsqueda directa de las $X\,[p\,n]\,Y$ que continúan.
- (b) La independencia del orden. Compara la suma con las cerradas del motor.
- (c) La pregunta del §5.2. Cuenta las particiones en contra.

No hay discrepancias en (a) ni en (b). Con $c=11$ el control solo suma.

*Fallas y particiones.* Con esta familia, si una ventana tiene una partición cerrada, tiene falla. Sale del Corolario A, parte (4), y del Hecho 8 (§2). La vuelta no tiene prueba. Sale del dato de independencia del orden, visto con $c\le10$.

| $c$ | ventanas | con partición cerrada | particiones cerradas | listas cerradas | tamaños de $T$ |
|---|---|---|---|---|---|
| 8 | 60 | 60 | 564 | 21 168 = motor | 0 a 5 |
| 9 | 270 | 174 | 588 | 28 224 = motor | 2 y 4 |
| 10 | 315 | 126 | 456 | 65 664 = motor | 3 y 4 |
| 11 | 105 | 78 | 888 | 617 472 o más (sin motor) | 3, 4 y 5 |

### 3.5 Lema de anclaje doble

**Lema de anclaje doble (a mano, candidato; todo $c$).** Sean $p=c-4$ y $q=c-3$. Supongamos que $\{p,q\}$ es una pareja de $W_{c-1}$. Sea $C$ una lista. Sean $r_1<r_2$ los lugares de $p$ y $q$ en $C$. Sea $x$ la letra de $\{p,q\}$ en el lugar $r_1$. Sea $C\to B$. Sea $V$ el prefijo de $B$ anterior a $[p\,q]$.

- Si $n\notin V$: el bloque $[p\,q]$ ocupa los lugares $r_1$ y $r_1+1$. Además $V=C_{r_1-1}$.
- Si $n\in V$: el bloque $[p\,q]$ ocupa los lugares $r_2$ y $r_2+1$. Además $V=(C_{r_2-1}\setminus\{x\})\cup\{n\}$.

*Prueba.* Sea $h=|V|$. Las letras de $V$ distintas de $n$ pesan menos que $p$.

*Paso 1: cotas superiores.* Supongamos $h+1<m$. La regla forzada (ii) da $V\cup\{p,q\}\preceq C_{h+1}\cup\{n\}$. Comparamos letra por letra, desde arriba.

- Si $n\notin V$: la segunda letra desde arriba es $p$ a la izquierda. A la derecha es la mayor de $C_{h+1}$. Entonces $C_{h+1}$ contiene a $p$ o a $q$: $r_1\le h+1$.
- Si $n\in V$: a la izquierda, debajo de $n$ están $q$ y $p$. A la derecha, debajo de $n$ están las dos mayores de $C_{h+1}$. Entonces $C_{h+1}$ contiene a $p$ y a $q$: $r_2\le h+1$.

Si $h+1=m$, las dos cotas valen solas.

*Paso 2: cotas inferiores.* Invertimos $C$ y $B$. En la inversa de $B$, el bloque $[p\,q]$ sigue al complemento $V'$ de $V\cup\{p,q\}$. Vale $|V'|=m-1-h$. Además, $n\in V'$ si y solo si $n\notin V$. El paso 1 sobre la inversa da esto:

- Si $n\notin V$: $p$ y $q$ están entre las primeras $m-h$ letras de $C$ invertida. Entonces $r_1\ge h+1$.
- Si $n\in V$: $p$ o $q$ está entre esas letras. Entonces $r_2\ge h+1$.

*Paso 3: el conjunto $V$.*

- Si $n\notin V$: $h=r_1-1$. Si $h=0$, vale. Si $h+1=m$, $V$ tendría a $n$; entonces $h+1<m$. La regla (i) da $C_h\preceq V$. La regla (ii) da $V\cup\{p,q\}\preceq C_h\cup\{x,n\}$. Las dos letras mayores son $p,q$ y $x,n$. Las demás dan $V\preceq C_h$. Por (G2), $V=C_h$.
- Si $n\in V$: $h=r_2-1$. Sea $V_0=V\setminus\{n\}$. La regla (i) da $C_h\preceq V_0\cup\{n\}$. Quitamos la letra mayor de cada lado: $x$ y $n$. Queda $C_h\setminus\{x\}\preceq V_0$. Si $h+1<m$, la regla (ii) da $V_0\cup\{p,q,n\}\preceq(C_h\setminus\{x\})\cup\{p,q,n\}$. Por (G1), $V_0\preceq C_h\setminus\{x\}$. Por (G2), son iguales. Si $h+1=m$, la igualdad sale de contar letras. $\square$

*Control (registro, §10).* Fuerza bruta literal con $W_{c-1}=\{c-4,c-3\}$ sola. Con $c$ de 6 a 9 hay 192, 3040, 71 552 y 2 330 816 pares $C\to B$. No hay violaciones. Cada forma tiene la mitad de los pares. El control invierte cada par. Siempre da una transición de la otra forma.

### 3.6 Una lista por partición, con anclaje doble

**Corolario B (a mano, candidato; todo $c$).** Supongamos que $W_{c-1}$ tiene la sola pareja $\{p,q\}$, con $p=c-4$ y $q=c-3$. Sea $T\sqcup T'$ una partición de $\{0,\dots,c-5\}$. Sea $C^{\circ\circ}=T{\uparrow}\;x\;y\;T'{\downarrow}$, con $\{x,y\}=\{p,q\}$ en cualquier orden. Llamo $T\,x\,y\,T'$ a toda lista con $p$ y $q$ vecinas, precedidas por $T$.

1. Toda continuación de una lista $T\,x\,y\,T'$ es $X\,[p\,q]\,Y$. $X$ es un orden de $T$ o de $T\cup\{n\}$. $Y$ tiene las demás letras.
2. Toda disposición $X\,[p\,q]\,Y$ así es continuación de $C^{\circ\circ}$.
3. $C^{\circ\circ}$ es cerrada si y solo si toda lista $T\,x\,y\,T'$ es cerrada. Vale con los dos órdenes de $\{x,y\}$.

*Prueba.* (1) es el Lema de anclaje doble con $r_2=r_1+1$.

(2) Sea $B=X\,[p\,q]\,Y$. Primero, $X$ es un orden de $T$.

- $T_{\min j}$: lo sirve $X_j$ por (i).
- $T\cup\{x\}$: lo sirve $T\cup\{p,q\}$ por (ii). Vale porque $p\le x$ y $q\le n$.
- $T\cup\{p,q\}$: se sirve a sí mismo por (i).
- $T\cup\{p,q\}\cup T'_{\max j}$, con $j\ge1$: lo sirve $T\cup\{p,q\}\cup Y_{j+1}$ por (ii). Por (G1) basta $Y_{j+1}\preceq T'_{\max j}\cup\{n\}$. La derecha son las $j+1$ letras mayores de $T'\cup\{n\}$.

Ahora, $X$ es un orden de $T\cup\{n\}$.

- $T_{\min j}$, con $j\le|T|$: lo sirve $X_j$ por (i). $T_{\min j}$ son también las $j$ menores de $T\cup\{n\}$.
- $T\cup\{x\}$: lo sirve $T\cup\{n\}$ por (i). Vale porque $x\le n$.
- $T\cup\{p,q\}$: lo sirve $T\cup\{n,p,q\}$ por (ii). Los dos lados son iguales.
- $T\cup\{p,q\}\cup T'_{\max j}$, con $j\ge1$: lo sirve $T\cup\{n,p,q\}\cup Y_j$ por (ii). Basta $Y_j\preceq T'_{\max j}$.

(3) Es la prueba del Corolario A. Las dos $C^{\circ\circ}$ tienen las mismas continuaciones. $\square$

*Antecedente.* El «Patrón» de [El caso cruzado](CASO_CRUZADO_TRES_TERNAS.md), §2, muestra también esta forma. Allí $W_c$ tiene tres parejas. Con $c=10$ y $W_9=\{6,7\}$, las cerradas son $T\,6\,7\,T'$ o $T\,7\,6\,T'$.

*Límite.* El Corolario B no dice nada de las listas con $p$ y $q$ separadas.

*Control (registro, §11).* Con $c=10$ hay 585 ventanas finales con $W_9=\{6,7\}$. Tienen 42 ventanas con alguna $C^{\circ\circ}$ cerrada. La suma predice 9216 listas cerradas con 6 y 7 vecinas. El motor cuenta 9216, en las mismas ventanas.

*El límite en los datos (registro, §11 y §14).* De esas 585 ventanas, 44 tienen falla. Dos no tienen ninguna $C^{\circ\circ}$ cerrada: $W_{10}=\{0,1\}\{2,6\}\{3,7\}\{4,5\}$ y $\{0,1\}\{2,7\}\{3,6\}\{4,5\}$. Cada una tiene 64 listas cerradas. En ninguna están 6 y 7 vecinas. Ejemplo: $C=0\,4\,6\,2\,3\,7\,1\,5$. Es falla en las dos ventanas. La fuerza bruta literal lo confirma en cada una.

## 4. Datos

### 4.1 Sistemas malos mínimos de 9 puntos (visto en datos)

Uso la tabla de [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §3. Hasta 11 puntos, la cima en cuatro ternas aparece solo con 9 puntos. El control lee la lista de 9 puntos, [control_capas_minimos9.txt](control_capas_minimos9.txt). Registro, §3:

| dato | cantidad |
|---|---|
| sistemas | 1674 |
| parejas de $W_8$ y de $W_7$: $(4,3)$ | 1674 |
| tipo de $W_8$: 0000 / 1100 / 2110 | 1174 / 322 / 178 |
| parejas de $W_6$: 1 / 2 | 1476 / 198 |

Lectura. En los datos, $c-1$ cierra tres ternas. $W_{c-2}$ tiene siempre alguna pareja.

### 4.2 Ventanas finales con falla y con lista cerrada (asistido por cómputo)

*Controles del motor.* El motor es copia literal del de [control_medio_doble.cpp](control_medio_doble.cpp). El registro, §1, repite cuentas de [La cima en tres ternas](CIMA_TRES_TERNAS.md). El registro, §2, compara el motor con la definición literal. No hay discrepancias.

Cuentas completas (registro, §4):

| $i$ | $c$ | ventanas | con falla | fallas | con lista cerrada | listas cerradas |
|---|---|---|---|---|---|---|
| 1 | 8 | 1260 | 144 | 35 056 | 144 | 35 056 |
| 2 | 8 | 3150 | 1619 | 252 560 | 2023 | 399 320 |
| 3 | 8 | 840 | 394 | 103 956 | 840 | 329 172 |
| 1 | 9 | 8820 | 174 | 28 224 | 174 | 28 224 |
| 4 | 9 | 6300 | 970 | 525 144 | 6300 | 23 647 464 |

Con $i=4$ hace falta $c\ge9$: $W_7$ tiene solo siete letras.

*Qué deja (N3).* (N3) no excluye una ventana final con alguna lista cerrada (§2). Con $i=1$, cerradas y fallas coinciden: es el Hecho 8. Con $i\ge2$ hay cerradas sin continuación. Con $i=3$ y $c=8$, (N3) no excluye ninguna ventana. Con $i=4$ y $c=9$, tampoco. Las tablas que siguen cuentan solo ventanas con falla.

*Una pareja en $W_{c-1}$: dónde está (registro, §4).* Ventanas con falla sobre ventanas, por la pareja de $W_{c-1}$.

| $c$ | pareja de $W_{c-1}$ |
|---|---|
| 8 | $\{3,5\}$: 6/60; $\{3,6\}$: 10/60; $\{4,5\}$: 32/60; $\{4,6\}$: 36/60; $\{5,6\}$: 60/60 |
| 9 | $\{6,7\}$: 174/270 |

Con $c=8$ y 9, la pareja contiene siempre a $c-3$ o a $c-2$. Es un dato, sin prueba.

*Una pareja en $W_{c-1}$: el resto del rango final.* El rango final de $(1,4)$ es $c$ de 8 a 12. Hay fallas en cada $c$.

- $c=10$: 126 de 315 ventanas con $W_9=\{7,8\}$ (registro, §9). También 44 de 585 con $W_9=\{6,7\}$ (registro, §11).
- $c=11$: 78 de 105 ventanas con $W_{10}=\{8,9\}$ (registro, §9).
- $c=10$, 11 y 12: una falla por fuerza bruta literal en cada uno (registro, §14).

El registro, §9, cuenta ventanas con una partición cerrada. Toda ventana así tiene falla (§3.4, «Fallas y particiones»). Que sean todas las ventanas con falla sale del dato de independencia del orden.

*Tipos de separación con una pareja en $W_{c-1}$ (registro, §4).* Ventanas con falla sobre ventanas.

| tipo | $c=8$ | $c=9$ |
|---|---|---|
| 0000 | 86/288 | 72/2016 |
| 1100 | 26/216 | 24/1512 |
| 2110 | 16/288 | 36/2016 |
| 2211 | 0/48 | 12/336 |
| 2220 | 0/48 | 0/336 |
| 2222 | 0/48 | 12/336 |
| 3111 | 14/144 | 18/1008 |
| 3221 | 0/96 | 0/672 |
| 3322 | 2/72 | 0/504 |
| 3333 | 0/12 | 0/84 |

Con dos parejas en $W_{c-1}$ y $c=8$, los diez tipos tienen fallas. Con tres parejas y $c=8$, solo 0000, 1100, 2110, 2220 y 3111. Con cuatro parejas y $c=9$, solo 0000, 1100, 2110 y 3111.

### 4.3 Listas universales (asistido por cómputo)

Sea $W_{c-2}$ sin parejas. Sea $U_j$ la lista $0,\dots,c-4$ en orden creciente, con $c-3$ intercalada. Hay $j$ letras antes de $c-3$, con $0\le j\le c-3$. $U_{c-3}$ es la lista creciente. Por (N4), toda $U_j$ es cerrada en la ventana original.

*Qué pide (N4) al caso final.* La reducción quita las letras genéricas. Hay dos casos.

- Si $c-3$ está en una pareja de la ventana original, la reducción la conserva. Cada $U_j$ baja a una lista universal del caso final. Aparecen todas. Entonces ninguna lista universal del caso final tiene cadena.
- Si $c-3$ es genérica, la reducción la quita. Toda $U_j$ baja a la misma lista: la creciente del caso final. Entonces esa lista no tiene cadena.

El registro, §12, cuenta tres clases de ventanas finales. En las dos primeras, ninguna $U_j$ tiene cadena. En la primera, alguna $U_j$ es falla. En la segunda, ninguna $U_j$ tiene continuación. La tercera clase tiene la lista creciente sin cadena. Contiene a las otras dos.

| $i$ | $c$ | ventanas | primera clase | segunda clase | tercera clase |
|---|---|---|---|---|---|
| 1 | 8 | 1260 | 0 | 0 | 120 |
| 1 | 9 | 8820 | 0 | 0 | 0 |
| 2 | 8 | 3150 | 108 | 0 | 707 |
| 2 | 9 | 59 850 | 158 | 0 | 3212 |
| 2 | 10 | 351 540 | 76 | 0 | 6249 |
| 3 | 8 | 840 | 219 | 32 | 600 |
| 3 | 9 | 79 800 | 1753 | 5784 | 36 766 |
| 3 | 10 | 1 326 360 | 7136 | 140 532 | 553 528 |
| 4 | 9 | 6300 | 0 | 2280 | 4680 |

*Lectura.* (N4) excluye toda ventana fuera de la tercera clase. No excluye las de las dos primeras. (N4) excluye las demás de la tercera clase solo si $c-3$ está en una pareja. Las dos primeras clases dan una cota inferior de las ventanas no excluidas. La tercera clase las da todas.

- *Una pareja.* Con $c=9$, (N4) excluye toda ventana final. Con $c=8$, (N4) las excluye si $c-3$ está en una pareja. Si $c-3$ es genérica, quedan 120 ventanas. La tabla no cubre $c$ de 10 a 12. La exclusión de una pareja sale de (N2), un dato de otro revisor.
- *Dos parejas.* Con $c=10$, las 76 ventanas de la primera clase son del tipo 3111. Tienen 10 palabras $W_9$. Ejemplo: $W_9=\{0,3\}\{1,4\}$ y $W_{10}=\{0,1\}\{2,5\}\{3,6\}\{4,7\}$.
- *Tres parejas.* Con $c=8$, las 32 ventanas de la segunda clase tienen cuatro palabras $W_7$. Son ocho ventanas por palabra. Son las palabras de la [revisión de Tres pasos con dos parejas](REVISION_TRES_PASOS_DOS_PAREJAS.md), §6.3.
- *Cuatro parejas.* Con $c=9$, la letra $g$ queda suelta. Sea $\{x,8\}$ una pareja de $W_9$. Su terna comparte $x$ y 8 con una terna de $W_8$. Entonces no es compatible.

### 4.4 Lectura para un primer prefijo malo

1. **Una pareja en $W_{c-1}$.** (N3) no la excluye. Hay casos finales con falla en todo $c$ de 8 a 12. (N4) no alcanza: con $c=8$ y $c-3$ genérica quedan 120 ventanas (§4.3). (N2) la excluye con $W_{c-2}$ sin parejas. Es un dato de otro revisor. Queda el caso con parejas en $W_{c-2}$. Ahí el Lema de reducción parte esas parejas y pierde información.
2. **Dos parejas en $W_{c-1}$.** Hay fallas con todo $c\ge8$. Con $c=8$, 9 y 10 hay ventanas que (N4) no excluye en ningún caso.
3. **Tres parejas en $W_{c-1}$.** Hay fallas con $c=8$. Es el único caso de los datos de 9 puntos. Con $c=8$, 9 y 10 hay ventanas que (N4) no excluye en ningún caso.
4. **Cuatro parejas en $W_{c-1}$.** Hay fallas con $c=9$. Con $c=9$ hay ventanas que (N4) no excluye en ningún caso. En ellas ninguna $U_j$ tiene continuación.

En los puntos 2 a 4, las fallas son listas cerradas. Entonces (N3) no excluye esos casos.

*Sobre una reducción.* Busqué dos. «Cuatro ternas a tres» es falsa (§5.1). «$c-1$ cierra dos ternas o más» no sale del método de dos pasos. Lo impide el punto 1. (N2) la da solo con $W_{c-2}$ sin parejas. Hace falta usar las parejas de $W_{c-2}$ o un tercer paso.

## 5. Intentos fallidos

### 5.1 «Cuatro a tres»

*Enunciado puesto a prueba.* Toda falla de una ventana $(i,4)$ es falla de una ventana $(i,3)$ menor. La menor quita una pareja de $W_c$.

*Es falso (registro, §5).*

| $i$ | $c$ | fallas | fallas sin pareja que quitar | ventanas |
|---|---|---|---|---|
| 1 | 8 | 35 056 | 18 256 | 128 |
| 2 | 8 | 252 560 | 219 390 | 1606 |
| 3 | 8 | 103 956 | 102 378 | 375 |

*Contraejemplo (registro, §14, fuerza bruta literal).* $c=8$, $W_7=\{3,5\}$, $W_8=\{0,5\}\{1,6\}\{2,7\}\{3,4\}$ y $C=0\,1\,2\,3\,4\,5$. La lista tiene 156 continuaciones. Ninguna sigue en $W_8$. Quitamos cada vez una pareja de $W_8$. Siguen 106, 104, 108 y 120 continuaciones.

### 5.2 La mejor continuación

*Enunciado puesto a prueba.* En el Corolario A, sea $B^*=T{\downarrow}\,[p\,n]\,T'{\uparrow}$. Es continuación de toda lista $T\,p\,T'$. ¿Sigue $B^*$ en $W_c$ si alguna $X\,[p\,n]\,Y$ sigue?

*Es falso (registro, §9, comprobación (c)).* Hay 228, 3420 y 10 080 particiones en contra, con $c=8$, 9 y 10. Si fuera cierto, daría la independencia del orden. Esa independencia queda como dato.

### 5.3 Un criterio por tipo de separación

*Idea.* Excluir $(1,4)$ por el tipo de separación de $W_c$. El Lema S₃′ lo hace con tres parejas. Ver [La cima en tres ternas](CIMA_TRES_TERNAS.md), §5.

*Es falso (registro, §4).* Los tipos 0000, 1100, 2110 y 3111 tienen fallas con $c=8$ y con $c=9$. Entonces ningún criterio por tipo excluye todo $(1,4)$. Los tipos 2220, 3221 y 3333 no tienen fallas con $c=8$ ni con $c=9$. Un criterio parcial queda abierto. Los otros tipos cambian con $c$. Los tipos 2211 y 2222 tienen fallas solo con $c=9$. El tipo 3322 las tiene solo con $c=8$.

### 5.4 La letra genérica arriba

*Enunciado puesto a prueba.* Agregar una letra genérica conserva las fallas de una ventana. Es la vuelta del Lema de reducción.

*Es falso (registro, §13).* Tomamos las ventanas con falla de $c=8$. Agregamos una letra genérica en un hueco de peso.

| $i$ | ventanas con falla, $c=8$ | genérica abajo: conservan alguna falla | genérica en $c-3$: conservan alguna falla |
|---|---|---|---|
| 1 | 144 | 144 | 0 |
| 3 | 394 | 394 | 278 |

- Abajo, la letra nueva pesa menos que todas. Las 144 y las 394 ventanas conservan alguna falla. Es un dato, sin prueba.
- En $c-3$, la letra nueva queda justo debajo de $n$. Con una pareja en $W_{c-1}$ se pierden todas.

*Por listas (registro, §13).* Insertamos la letra nueva en cada lugar de cada falla vieja. Hay siete lugares.

| $i$ | fallas, $c=8$ | abajo: falla en algún lugar | abajo: falla en los siete | en $c-3$: falla en algún lugar | en $c-3$: falla en los siete |
|---|---|---|---|---|---|
| 1 | 35 056 | 35 056 | 34 832 | 0 | 0 |
| 3 | 103 956 | 103 956 | 50 384 | 16 140 | 0 |

- Abajo, toda falla vieja sigue falla en algún lugar. No siempre en todos.
- El revisor dio antes las cifras de la genérica de abajo. El control las repite.

*Coherencia con §4.2.* Allí, con $i=1$ y $c=9$, toda ventana final con falla tiene la pareja $\{c-3,c-2\}$. Las ventanas con la genérica en $c-3$ no son finales. Ninguna pareja contiene a $c-3$. Con una pareja en $W_{c-1}$, ninguna conserva fallas. Los dos datos son coherentes. No son el mismo dato.

## 6. Qué no dice esta nota

- No prueba ninguna reducción del caso de cuatro ternas.
- No prueba (N2). Es un dato de otro revisor.
- No decide si el caso final de algún $C$ alcanzable es una falla (§2).
- No prueba la independencia del orden del §3.4.
- No describe las particiones cerradas de las familias ancladas para todo $c$.
- No cubre las listas con $c-4$ y $c-3$ separadas en el anclaje doble.
- No cuenta todas las ventanas $(1,4)$ con $c\ge10$. Solo las familias ancladas y un ejemplo por $c$.
- No cuenta las listas universales con una pareja y $c\ge10$.
- No cuenta las fallas de $(2,4)$ ni de $(3,4)$ con $c\ge9$. Solo las listas universales.
- No mira ventanas con cinco parejas o más en $W_{c-1}$. La revisión halló una falla final con cinco parejas y $c=11$. El registro, §14, la confirma.
- No usa un tercer paso.

## 7. Dependencias

- Proposición I⁺: Proposición I de [El caso cruzado](CASO_CRUZADO_TRES_TERNAS.md). Lema C de [Once puntos](ONCE_PUNTOS_POR_CAPAS.md).
- Proposición J⁺: Proposición J de [Dos parejas en el medio](TRES_TERNAS_DOS_EN_EL_MEDIO.md). Lema C de Once puntos.
- Lemas de anclaje y Corolarios A y B: definiciones, reglas forzadas y forma simétrica.
- §1, primer prefijo malo: [La cima en tres ternas](CIMA_TRES_TERNAS.md), §6. También [Dos parejas en el medio](TRES_TERNAS_DOS_EN_EL_MEDIO.md), §1.
- §2, (N1) y (N3): La cima en tres ternas.
- §2, (N2): la [revisión de Tres pasos con dos parejas](REVISION_TRES_PASOS_DOS_PAREJAS.md), §6.2.
- §2, (N4): la Proposición U de Once puntos.
- §2, §3.4 y §4.2, una pareja: el Hecho 8 del [puente](DOMINANCIA_DE_UN_LADO.md).
- §3.4 y §3.6, antecedente: el Patrón de [El caso cruzado](CASO_CRUZADO_TRES_TERNAS.md), §2.
- §4.1: la tabla de Once puntos y [Diez puntos](DIEZ_PUNTOS_POR_CAPAS.md).

## 8. Programas

- [control_cima_cuatro_ternas.cpp](control_cima_cuatro_ternas.cpp): el control. Es un solo programa, determinista.
- [cima_cuatro_ternas.log](cima_cuatro_ternas.log): su salida completa.

Compilar: `clang++ -O2 -std=c++17 -o control_cima_cuatro_ternas control_cima_cuatro_ternas.cpp`.

Correr en esta carpeta: `./control_cima_cuatro_ternas > cima_cuatro_ternas.log`. Lee [control_capas_minimos9.txt](control_capas_minimos9.txt).

- El programa no tiene argumentos. Usa dos hilos. Con `NHILOS=1` usa uno. La salida no cambia.
- El motor (`Motor`, `M2` y el orden de Gale) es copia literal de [control_medio_doble.cpp](control_medio_doble.cpp). Las demás funciones son nuevas.
- Tarda pocos minutos. El tiempo de procesador sale por la salida de error.

| sección del registro | contenido |
|---|---|
| §1 | autopruebas contra cuentas de la decimoctava nota |
| §2 | motor contra la definición literal, $c=8$ |
| §3 | sistemas malos mínimos de 9 puntos |
| §4 | ventanas finales $(i,4)$ |
| §5 | «cuatro a tres» |
| §6 | Proposición I⁺ |
| §7 | Proposición J⁺ |
| §8 | Lema de anclaje, fuerza bruta literal |
| §9 | Corolario A: comprobaciones (a), (b) y (c) |
| §10 | Lema de anclaje doble, fuerza bruta literal, e inversión de cada par |
| §11 | Corolario B y su límite |
| §12 | listas universales y lista creciente |
| §13 | letras genéricas agregadas, por ventanas y por listas |
| §14 | fuerza bruta literal de listas, con los ejemplos de la revisión |
