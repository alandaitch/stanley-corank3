# Tres colores cuando la clase superior tiene dos puntos

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

**Proposición.** Sean tres clases no vacías $C,B,A$ de pesos enteros positivos $\gamma\le\beta\le\alpha$ y tamaños $c,b,2$ en un matroide simple de rango tres. Las rectas contenidas en $C$ pueden ser arbitrarias. Todas las demás tienen a lo sumo tres puntos. El vector $h$ del dual de la expansión es una O-sucesión pura.

Se usan las convenciones y el lema de entrada de [Dos primeras](DOS_PRIMERAS.md). El resultado de [Cinco tipos sin cota](CINCO_TIPOS_SIN_COTA.md) (SC) ya cubre el caso en que los dos puntos de $A$ no están juntos en una terna. Aquí se permite esa terna junto con todas las demás. El cálculo se hace con pilas virtuales.

## 1. Libertad del orden en el lema de entrada

Escribimos $X=[BC]$, $L=[BB]$, $S=[CC]$. Supongamos que pedimos $s$ parejas $X$ en la primera fila de $A$ y quedan $p=b-s$ letras puras $B$ y $q=c-s$ puras $C$. Se pueden colocar primero las $s$ parejas $X$. En el resto se pueden disponer simultáneamente $\lfloor p/2\rfloor$ bloques $L$ y $\lfloor q/2\rfloor$ bloques $S$, y abrir luego los que se quiera. Si $p,q>0$, hay además este margen. Se puede pedir una frontera entre un bloque puro de $B$ y uno de $C$. Para **uno** de los dos colores, elegido de antemano, si el número de sus letras puras es impar se puede exigir que la suelta de ese color toque esa frontera.

En efecto, sea $k$ el entero de [Dos primeras](DOS_PRIMERAS.md), §1. Cuando $k\le s$ la construcción de [Cinco tipos en tres colores](CINCO_TIPOS_TRES_COLORES.md) (CT), §3, deja en la palabra superior $X^s C^q B^p$. Las orientaciones de los $X$ al abrirlos en la prueba de CT son internas y no alteran sus cortes. Se puede dejar la suelta de la potencia impar en el extremo que toca la frontera, pues esa palabra se coteja en CT con todas las fusiones puras posibles mediante la palabra abierta.

Para $k>s$ usamos la [fórmula de la revisión de Dos primeras, §5](REVISION_DOS_PRIMERAS.md). Con $l=k-s$, $d=p-l-1$ y $e=q-l$ los dos últimos números son no negativos. Tras los $s$ bloques comunes, las listas permitidas para el piso superior son
$$
 (LS)^{l/2} C^e B^{d+1}\quad(l\text{ par}),
 \qquad (LS)^{(l-1)/2} C^{1+\epsilon} L C^{e-\epsilon} B^d\quad(l\text{ impar}),
$$
donde $\epsilon=e\bmod 2$. Se cierran tantas parejas puras como se pueda. Si $l$ es par y $e=0$, la última $S$ toca la potencia final de $B$. Si $e>0$, las dos potencias finales son contiguas. En ambos casos la posible suelta pedida se coloca en la frontera. Los cortes de la lista inferior correspondientes a esas dos potencias se sirven por el final de cada pareja o por el siguiente corte de la potencia de $B$.

Si $l$ es impar y se pide una $C$ suelta, $e$ es par y la $C$ de $C^{1+\epsilon}$ toca la $L$. Si se pide una $B$ suelta, $d$ es impar. Cuando $e-\epsilon>0$ se la pone al inicio de la potencia final. Toda esa potencia se compara con desplazamiento $\beta$ y sirve el corte anterior de la potencia, a distancia cero o $\beta$ tras el desplazamiento. Cuando $e-\epsilon=0$ se toman juntas las $d+2$ letras finales de $B$ y se deja la primera suelta. La lista inferior en ese tramo pide los cortes $j\beta$ con $1\le j\le d+1$, desde el final de $C^{1+\epsilon}$ en la superior. Sirve el menor corte mayor o igual, pues los saltos son de uno o dos en unidades de $\beta$. Si no se pide suelta determinada, existe alguna frontera porque tras los bloques mixtos están todos los bloques puros.

## 2. Perfiles de las dos filas superiores

Denotamos por $T$ el color $B$ o $C$ del tercer punto de la terna con los dos de $A$, y por $U$ el otro. Ese punto no puede participar en ninguna pareja inferior de los dos centros, por unicidad del par. Restamos provisionalmente una letra de $T$ de ambos inventarios. Los dos emparejamientos inferiores reales dan números de parejas mixtas $s_0,s_1$. Si difieren en tres o más, transferimos dos de la mayor a la menor. Los dos números permanecen entre cero y el mínimo de los tamaños reducidos. Se mantienen las sumas de las capacidades de parejas puras de cada color, porque cada paridad se conserva. Repetimos hasta que difieran en $0,1$ o $2$.

Se pueden permutar las dos filas. Elegimos el orden más conveniente en cada caso. Reponemos la letra de $T$ en la primera fila como suelta y en la segunda como pareja de la nueva $A$. Los nombres se pueden cambiar. En particular, si hay $n$ letras puras de $T$ después de reponerla, las capacidades puras pedidas en esa fila son a lo sumo $\lfloor(n-1)/2\rfloor$. Para $U$ son las usuales. Basta exhibir los cupos máximos simultáneamente y permitir aperturas independientes en las dos filas. Los números totales de $BB,CC$ se reparten dentro de los cupos, sin cambiar el número de mixtas.

## 3. La transición superior

**Diferencia cero.** Usamos el mismo orden de bloques en las dos filas, con una $T$ suelta elegida abriendo una pareja pura de ese color si hace falta. En la segunda fila se inserta $A$ junto a esa $T$ y se las empareja. Vale el orden maestro.

**Diferencia dos.** Usamos primero el número mayor de parejas mixtas. En el prefijo convertimos los primeros dos $X$ en $L,S$ en ese orden. Incluso con esas dos parejas nuevas cerradas, el único corte interno antiguo $\beta+\gamma$ se sirve por $2\beta$. La diferencia $\beta-\gamma$ pertenece a $[0,\alpha]$. Cualquier apertura de las nuevas parejas conserva el testigo. Como se liberan dos letras de cada color, la segunda fila gana exactamente un cupo puro de cada color. En el resto usamos la disposición de diferencia cero. La nueva $A$ se incorpora allí, después del prefijo convertido.

**Diferencia uno.** Usamos primero el número menor de mixtas. En la primera fila, después de los $X$, hay al menos una letra pura de $U$ y al menos dos de $T$. Elegimos una frontera pura como en §1, pidiendo la suelta de $U$ si su cuenta es impar. Las dos letras en contacto formarán el nuevo $X$ en la segunda fila.

- Si el número de $U$ puras es impar, perder la suelta no cambia el cupo puro. Si es par, se pierde exactamente el cupo de la pareja tocada. La otra letra puede quedar suelta.
- Si hay $n$ letras puras de $T$ y el contacto se hace con una pareja pura, en la segunda fila abrimos esa pareja. Una mitad forma el nuevo $X$ y la otra recibe la $A$. Quedan $\lfloor n/2\rfloor-1=\lfloor(n-2)/2\rfloor$ parejas puras disponibles. Si $n$ es par, en la primera fila ya se había abierto esa pareja para disponer de la suelta.
- Si el contacto se hace con la suelta de $T$, $n$ es impar y $n\ge3$. En la segunda fila se abre otra pareja de $T$ y se coloca la nueva $A$ junto a una de sus mitades. De nuevo quedan $\lfloor(n-2)/2\rfloor$ cupos puros. La letra de $T$ que recibe la $A$ no tiene por qué ser la que quedó suelta en la primera fila.

Se conserva el orden de las letras anteriores. La $A$ se inserta fuera del nuevo $X$. Todas las parejas elegidas son disjuntas y consecutivas. El orden maestro da las ventanas con aperturas arbitrarias en las dos filas.

La primera fila de $A$ recibe la última de $B$ por §1. La primera de $B$ recibe la base de $C$ por la dilatación de D′, incluso en rango bajo. Las dos filas de $A$ pagan exactamente los perfiles inferiores requeridos y la única terna que contiene las dos $A$. La cuenta de correcciones y la pureza siguen por la pila virtual de [Dos primeras](DOS_PRIMERAS.md). $\square$

[Revisión independiente por IA](REVISION_DOS_ARRIBA.md). La segunda ronda prueba el refuerzo que deja juntas las dos sueltas impares. [Una terna con dos puntos de la clase superior](UNA_AAT.md) prueba un enunciado más amplio con otra construcción.
