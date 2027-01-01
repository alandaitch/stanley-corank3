# Cruces repetidos con un unitario por rayo mixto

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado y libertad de distribución

Sea $N$ de rango tres sin lazos. Los pesos de los puntos de su simplificación son las multiplicidades de sus clases paralelas. Fije un punto $p$. Sus rectas, quitando a $p$, se llaman rayos y las demás rectas, transversales.

**Teorema candidato a mano.** Suponga que cada transversal tiene masa a lo sumo seis. Cada rayo estará formado solo por triples o por un unitario y al menos dos triples. Si hay $G\ge86$ rayos con un unitario, entonces el vector $h$ del complejo de independencia de $N^*$ es una O-sucesión pura.

Aquí un triple es un punto de peso tres. Usaremos [Cruzar las parejas](CRUZAR_LAS_PAREJAS.md), CP, [Compensar](COMPENSAR_LAS_ESQUINAS.md), CE, [Esquinas](ESQUINAS_PARA_MASAS_PARES.md), EP, y [Tiras de cuatro filas](TIRAS_DE_CUATRO_FILAS.md), TC. Un rayo con un unitario es mixto. Los rayos de solo triples se anteponen al final como en CP. Primero se hace el tablero con los $G$ unitarios y se añaden los triples de los mixtos.

Como en CP, §2, a cada uno de estos triples le corresponde una lista de partes residuales de tamaños uno, dos y tres, con cantidades $a,b,c$ y
$$
      a+2b+3c=n,\qquad n=G-1,\qquad d=b+3c,\qquad \sum d\le Gn/2 .
$$
La última suma es sobre todos los triples en rayos mixtos, pues cada pareja de unitarios solo se puede usar una vez. Una parte de tamaño $v$ pide $[3][v]$ en el histograma, con $[j]=1+\cdots+t^{j-1}$. La inserción lleva además un tres por cada triple ya insertado en otro rayo.

**Podemos permutar libremente las listas** entre los triples de los mixtos. La longitud total residual de cada inserción sigue siendo $n$ y el número de treses adicionales no cambia. El histograma total no depende de la distribución, por [Contacto y rectángulos](CONTACTO_Y_TRES_CAIDAS.md), §2. No se exige que las nuevas listas sean realizables por una geometría. En particular, los treses residuales siguen sumando a lo sumo $M$ en la notación de TC y CE. Esto incluye también los treses residuales de los rayos de solo triples que se dejaron aparte.

## 2. Distribución de las listas

Empareje los rayos como en CP, con posiciones $R,D$, primera y segunda de una pareja. Si la última queda sola es $R$. Cada posición tiene tantas plazas para listas como triples tiene su rayo. Se usa la notación de CP para $X,Y,Z$, respectivamente las cantidades de rayos anteriores y posteriores y el ancho residual horizontal tras escoger el corte. En toda posición $D$ excepto si es terminal se usa el cruce con $Z=X-1$. En las demás $Z=X$. En cada rayo $P$ es la cantidad de triples de rayos anteriores y el ancho de cada tira horizontal es $Z+3P$.

Llamaremos ligera a una lista con $d<n/2$, por lo que $a>3c$. Use este reparto inicial.

1. Solo se envían listas ligeras a los cruces y a la penúltima posición. Hay sitio para las demás porque son a lo sumo $G$. En efecto si $G$ es par se pueden usar todas las posiciones $R$ menos la penúltima y también la posición final $D$. Si es impar se pueden usar todas las $R$.
2. En toda pareja con cruce en la que la altura $Y$ de $D$ cumpla $Y\equiv1\bmod3$, envíe a $R$ solo listas con $d\le n-6$. La restricción es compatible con la primera. Las listas con $d>n-6$ son a lo sumo $Gn/(2(n-5))\le G/2+3$ y se pueden colocar primero. Entre las posiciones permitidas por la regla anterior se excluyen ahora a lo sumo $\lceil G/6\rceil$ porque las alturas de los cruces cambian de dos en dos. Aun quedan al menos $2(\lfloor G/2\rfloor-\lceil G/6\rceil)\ge G/2+3$ plazas.

En los cruces consumimos una parte de tamaño uno por lista. Se hará una excepción en las parejas de la segunda regla si alguna de las listas de la pareja tiene una parte de tamaño dos.

* Si $D$ tiene una lista así, elíjala. De lo contrario intercambie una lista de $R$ con un dos por una de $D$ y elija la recibida en $D$. En esta situación la lista que pasa a $R$ es ligera. La elegida en $D$ cumple $d\le n-6$.
* Coloque la elegida en el **último** paso de $D$ y, en vez de consumir un uno, use en ese paso la otra modalidad de CP, (2). Se consume un dos y se agrega un uno. Así se usa la suelta de la pareja para una columna de cuatro por la identidad $[3][2]+1=[4]+[3]$.

Las demás listas de $D$ siguen siendo ligeras y cada una permite retirar un uno. No se cambia ninguna lista en una pareja de la segunda regla sin doses. En dicha pareja todas las de $R$ tienen $a\ge6$ y todas las de $D$ tienen $a>n/2$.

## 3. Posiciones sin cruce

En la posición final todo va a $H$. Cuando la penúltima posición es $R$, cada lista es ligera y aporta un uno a $V$ de altura uno. Se resuelve por rectángulos ordinarios. Para el resto de las posiciones $R$ se tiene $Z$ par e $Y$ par positivo o impar al menos tres. Se procede como en CE, §§2–3, y CP, §4, con las excepciones de reparto de [Masa impar](COMPENSACION_CON_MASA_IMPAR.md), §2, para $Y$ impar. Se anteponen las inserciones ordinarias y se efectúan los intercambios de CE con el mixto anterior en la primera inserción cuando hace falta. En la primera posición todo va a $V$. En cada posición $R$ se compensan todas las excepciones que queden por
$$
             [3]^2+6[2]=[2][4]+[2]^2+4[2]+1 .                       \tag{1}
$$
Ninguna esquina de EP es necesaria.

Las compensaciones posteriores a la primera inserción de ese rayo pagan sus seis dominós con sus propios treses residuales porque el paso ve tiras del mismo rayo tanto arriba como a su derecha. Los contactos de las compensaciones repetidas son los de CE. Para una compensación en la primera inserción valen las economías de CP, §4.

* Si $Z\ge20$, el mixto anterior tiene ancho residual horizontal al menos 18. Se ahorran seis pagos en $H$ como allí. Con $Z=18$ no hay excepción. En la posición final también se aplica esta economía si es necesaria la compensación enteramente horizontal.
* Si $Z<18$, la primera $V$ de $R$ quedará inmediatamente a la izquierda del cruce siguiente, porque es la situada más a la derecha de las tiras de su rayo. Se ahorra en ella como en CP. La verificación del contacto con el cruce está en el §5.

Si $R$ precede a un cruce de altura congruente con uno módulo tres y la pareja carece de doses, se hace una modificación. En la primera inserción en $R$, cuando haya treses en $V$, ponga un uno primero, luego los treses y después los demás unos. Se puede reservar ese uno antes del reparto y aún queda margen para reservar otro en $H$ si se necesita un desplazamiento de los treses. En efecto con al menos dos unos restantes el reparto entre dos capacidades siempre es posible por EP, §4. Todas las listas de esa posición se resuelven de modo ordinario. La columna izquierda de la primera $V$ tiene edades al menos dos y la posición modificada de los treses solo cambia las exigencias de protección en el borde derecho de la tira. Si se efectúa un intercambio con el mixto anterior puede aumentar el número de unos, lo que no altera el argumento. En el paso siguiente, el propio cruce de esa pareja no pedirá intercambios a esta $V$.

## 4. El cruce repetido

Sea $t$ el número de triples en $D$, con $t\ge2$. El mismo movimiento de CP, §3, se hace $t$ veces con abscisa de corte fija $Z+3P$. Desde la primera columna de las tiras $V$ hacia la derecha, todas las celdas de filas menores que $Y$ se trasladan a la derecha. A la izquierda del corte se sube tres filas por paso. Sobre la primera columna de la última $V$ se dispone al final de una sola columna de longitud $3t+1$ desde fila $Y$, que incluye el espacio de la suelta de TC. Los primeros $3t$ lugares de la columna inmediata izquierda contienen los bordes derechos de las $H$, en orden inverso al de las inserciones y desde la base. Más arriba está el borde derecho de la primera $V$ de $R$.

Las partes después de los consumos del §2 caben por reparto ordinario. Para una lista ligera, si hay treses quedan al menos tres unos después de quitar uno. Sin treses solo hay unos y doses que caben por paridad en las capacidades $Z,Y$, con $Z$ par. Si $Y=1$, $n$ es par y en una lista ligera con $c=0$ se tiene $a\ge2$, de modo que tras el consumo aún queda el uno para $V$. Para la última lista modificada con la columna de cuatro hay un uno al menos y $3c\le n-6$, así que tampoco es excepcional. En la primera inserción se dispone de una parte corta en $H$ si $Z>0$ y se necesita desplazar los comienzos. Cuando falten treses residuales, toda la parte residual de $H$ consta de partes cortas. Cuando los haya se puede apartar un uno y quedan al menos dos. Con $Z=0$ las posibles marcas de las $V$ anteriores están en clase dos módulo tres y no hay que desplazar. Como en CE, al repetir en una misma posición todas las nuevas $V$ ven a su derecha la primera columna de otra $V$ ordinaria, con edades al menos dos.

Complete la columna de longitud $3t+1$ así.

* Para $Y\not\equiv1\bmod3$, use $t$ bloques de tres de marca superior y la suelta arriba del todo.
* Para $Y\equiv1\bmod3$ y algún dos en la pareja, ponga una columna de cuatro desde abajo y después $t-1$ bloques de tres de marca superior.
* Si $Y\equiv1\bmod3$ y no hay doses en la pareja, use $t$ bloques de tres y la suelta arriba. En este caso se hará además el cambio siguiente en $H$.

### Tres unos horizontales

En el último caso, en todas las $H$ salvo la última se reservan tres unos al final. En el cuadrado de tres por tres correspondiente ponga tres filas iguales $210$ de izquierda a derecha. Se obtiene el mismo histograma de tres partes uno. Cuando $Z\ge4$ se tienen más de $n/2-1$ unos antes de separar esos tres, o al menos esa cantidad, y se puede apartar uno para desplazar los comienzos si hace falta. Quedan más de dos para el resto del reparto.

Cuando $Z=0,2$ se usan tres unos en la $V$ de cada inserción a partir de la segunda. Se pueden apartar sin dificultad porque $Y=n-1-Z\ge82$. Se cambian por un tres adicional de la $H$ inmediatamente anterior. Así se dispone del cuadrado para las tres filas $210$ y se coloca un tres al principio de esa $V$. Quedan al menos dos unos para el reparto inicial. Hay treses adicionales porque $P\ge2$. En estos dos anchos no se necesita desplazar los comienzos para la primera $H$, pues las marcas de las anteriores $V$ están en clase $Z+2\not\equiv0\bmod3$.

La primera columna del cuadrado tiene edades dos y protege al rectángulo ordinario de su izquierda. Su fila superior necesita una celda sin marca sobre el primer dígito. En la primera inserción está en la primera columna de la primera $V$ de $R$, y en las demás en una posición de edad dos del cuadrado anterior. Las últimas columnas de los cuadrados están marcadas, pero la siguiente $H$ solo pide celdas sin marca a partir de una distancia tres del extremo, contando el propio extremo como distancia uno. La última $H$ es ordinaria, por lo que el próximo rayo encuentra su base sin marcas.

## 5. Comprobar los contactos y concluir

El borde superior de la última $V$ recibe encima la columna del §4, que comienza con edad dos o tres. Las únicas marcas de esa columna que podrían acortar una edad están inmediatamente a la derecha de una edad dos de una $H$ de la posición $D$ o de la primera $V$ de $R$. En ambos bordes todas las edades son a lo sumo dos.

* Si $Y\equiv2\bmod3$, las marcas están en clase uno salvo la suelta final. Las $H$ ordinarias solo pueden necesitar protección en clase cero. La primera $V$ de $R$ es de altura múltiplo de tres y no es excepcional. Las edades dos de su columna derecha solo aparecen en los comienzos de treses, en clase cero.
* Si $Y\equiv0\bmod3$, las marcas están en clase dos salvo la suelta final. La primera $V$ de $R$ tiene sus treses desde abajo en caso ordinario y también en caso compensado, porque el fragmento de altura uno va arriba del todo por CE, §2.
* Si $Y\equiv1\bmod3$ y se usa una columna de cuatro, las marcas están en clase uno. La primera $V$ de $R$ tiene sus treses en clase cero en caso ordinario y en clase dos en el caso compensado, tras el fragmento de altura dos.
* En el caso de tres unos horizontales las marcas están en clase cero salvo la suelta final. Todas las $H$ que podrían pedir protección allí tienen su borde derecho marcado, pues la última $H$ solo necesita la fila cero y $Y>0$. La primera $V$ de $R$ tiene sus treses en clase uno por la modificación del §3.

En todos los casos la última celda de la columna solo encuentra a su izquierda el extremo superior derecho de la primera $V$ de $R$, con edad cero. Se verifican así los contactos anunciados. Si una $V$ de puros unos de $D$ se modificara al pasar al rayo siguiente por el intercambio de CE, conservaría la protección y pasaría a tener un tres abajo. En el caso de los tres unos horizontales no es necesario pedir cambios especiales a esas tiras.

El tablero residual y los cobros se hacen como en CP, §6. Solo se usa una suelta por pareja, sin repetición aunque haya muchos cruces. Las compensaciones (1) se pagan por el §3 y no se usa ninguna esquina de EP. Solo la primera $V$ de cada posición $D$ de cruce puede pedir reservas a la pareja residual, y el cambio de tres unos por un tres adicional del §4 se hizo siempre en inserciones posteriores. La primera columna sigue sin marcas en filas múltiplos de tres, pues la primera posición es mixta y las bases de las últimas $H$ no tienen marcas. Puede anteponerse el resto de los rayos como en CP. Las identidades y el criterio de Contacto y rectángulos completan la prueba. $\square$

## 6. Control auxiliar

El [programa](control_cruces_repetidos.py) se reproduce con Python 3 y aserciones activas. Desde la carpeta de la nota se comprueba su [registro](cruces_repetidos.log).

~~~sh
python3 -B control_cruces_repetidos.py | diff - cruces_repetidos.log
~~~

Se verifican las cuentas de plazas y de listas ligeras hasta $G=300$. Se ensayan además 100 configuraciones locales de las tiras de una posición $D$ con su columna superior y la tira vertical contigua de $R$. Se toman $t=2,3,7,36$ y se incluyen $Z=0,2$ con intercambio entre tiras y $Y=1$ con marcas en la columna superior. Los datos de cada ensayo son anchos y alturas de las tiras, no se requiere que provengan de una geometría completa. Se contrastan el histograma y las edades en 360 532 celdas. No se usa el programa en la prueba.
