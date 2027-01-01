# Cualquier número de excepciones sin tres colineales en un diseño de Steiner

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** Sea N un matroide simple de rango tres con todas sus rectas del mismo tamaño. Elegí un conjunto A de puntos sin tres colineales. Asigná pesos enteros positivos arbitrarios a los puntos de A y un mismo peso entero positivo w a todos los demás. Entonces vale Stanley para el dual de la expansión. También se puede borrar cualquier subconjunto de A antes de poner los pesos, siempre que se conserve el rango tres.

En un plano proyectivo, A puede ser un arco completo, incluso un hiperóvalo. La cantidad de pesos distintos no está acotada por una constante. El argumento da además otra prueba del caso independiente de [tres excepciones](STEINER.md). La pila del núcleo puede ser virtual.

## 1. Repetir una misma pared

Sea Q la restricción a los puntos que no están en A, con los pesos del fondo. Supongamos inicialmente que Q tiene rango tres. Para cada $p\in A$ miramos las clases de $(Q\cup\{p\})/p$, con p simple en esta notación. Supongamos que las listas de masas son idénticas como multiconjuntos, y que cada recta que une dos puntos de A tiene la misma masa de Q, digamos d positiva.

Supongamos también que un ideal puro G de Q con la serie correcta tiene una cara contenida en la escalera E de una de esas listas en cierto orden. Entonces podemos agregar los puntos elegidos de A en cualquier orden por [W1](../../avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md).

En efecto, para $r=|A|\ge2$ la lista tiene al menos $r-1$ clases de masa d. Las rectas por p y cada otro marcado son distintas porque no hay tres colineales. Reservá $r-1$ lugares de masa d en el orden de E. En el primer pegado se usa E. En cada pegado posterior, los puntos ya insertados quedan en lugares distintos de esa reserva. Cada uno le suma su peso a d. Las clases se pueden ordenar así porque son exactamente las de la contracción real en el nuevo punto. Al cambiar de punto se pueden permutar las clases de masa d para mantener la posición asignada a cada peso previo.

Entre una escalera y la siguiente aumenta una sola parte en el peso del último punto insertado. Para cada corte previo, el corte correspondiente queda igual o crece en esa misma cantidad. Los dos lados del rectángulo anterior caben en el nuevo. La cara del ideal recién pegado es la escalera agregada. Esto prueba la inducción, incluso cuando se desea usar sólo algunos puntos de A. Para $r=1$ basta el primer paso.

## 2. La primera pared en un diseño

Sea $q+1$ el tamaño común de las rectas. El caso $q=1$ es uniforme. Supongamos $q\ge2$. Escribimos $n=tq+1$ para la cantidad de puntos, t para el número de rectas por punto y $b=nt/(q+1)$ para el total de rectas. Se cumple $t\ge q+1$. Si A es vacío basta [D′](../../continuacion-2026-11-27/informe.md) y la dilatación. Si no, $r\le t+1$ porque las secantes por un punto de A son distintas.

El complemento Q tiene $W=tq+1-r\ge t(q-1)$ puntos. Trabajamos con peso uno hasta dilatar. En cada contracción del apartado 1 hay $r-1$ clases de tamaño $q-1$ y $t-r+1$ de tamaño q. Por tanto $d=q-1$ cuando hay dos o más marcados. Basta producir la primera cara.

Si Q tiene rango tres, sean K el tamaño de una recta máxima $L_0$ de Q y $k=W-K$. Usamos la pila de [D′ y RY, Lema 16](../../avances-2026-11-29/rayos/RESULTADO.md) con la primera cadena al extremo. Escribimos
$$R_i=\sum_{F\ne L_0}(|F|-1-i)^+$$
sobre las otras rectas de Q. El extremo de cada piso $s\le k$ tiene tamaño al menos $1+\#\{i\ge1:\min(k,R_i)\ge s\}$.

**Caso $r\le t$.** Hay una tangente por cualquier marcado. Esa recta da K al menos q. Para $q\ge3$,
$$R_{q-2}\ge 2b-rt-2.$$
En efecto, una recta original con h marcados, $h=0,1,2$, aporta $2-h$ antes de quitar $L_0$. El total de incidencias marcadas es rt y $L_0$ aporta a lo sumo dos. Además
$$
2b-rt-2-(W-q)
=(t-r)(t-1)+\frac{(q-1)t(t-q-1)}{q+1}+\frac{2t}{q+1}+q-3\ge q-1.
$$
Así $R_{q-2}\ge k$ y el extremo mide al menos $q-1$ en cada piso. Para $q=2$ ya lo da la positividad. El siguiente corte mayor o igual a s en cualquier orden de las clases dista a lo sumo $q-1$. Existe porque el último corte es al menos $W-q\ge k$.

**Caso $r=t+1$.** Todas las clases miden $q-1$. Toda recta original conserva al menos $q-1$ puntos. Para $q\ge4$ cada secundaria aporta al menos uno en $R_{q-3}$, de modo que $R_{q-3}\ge W-1\ge k$ por la cota de rango para la cantidad de rectas de Q. El extremo mide al menos $q-2$. Para $q=2,3$ basta la positividad. Los cortes, múltiplos de $q-1$, llegan hasta $W-q+1\ge k$ y el exceso del siguiente corte es a lo sumo $q-2$.

En ambos casos un corte l con $s\le l\le s+\mu_s$, donde $\mu_s$ es el tamaño del extremo de la composición del piso, garantiza que la cara cabe en E. La columna de esa cara en la coordenada $s-1$ tiene altura $W-s-\mu_s\le W-l$. Al [dilatar por w](ASINTOTICO.md) se conserva la inclusión y se multiplican todas las clases por w. Se aplica el apartado 1 con las nuevas masas.

## 3. Borde de rango dos

Si Q no tiene rango tres, $t(q-1)\le W\le q+1$ y $t\ge q+1$ obligan a $q=2,t=3,W=3,r=4$. Q es una recta y el primer punto agregado es un coloop en la simplificación. Con el primer peso a basta el producto de la escalera de Q por un intervalo de longitud a. Su serie es $[a]_yH_Q$ porque todo generador usa alguna copia del nuevo punto. La cara es la escalera de las tres clases de peso w. La inducción del apartado 1 agrega el resto. La hipótesis de rango tres garantiza que al menos un marcado se agrega en este caso. $\square$
