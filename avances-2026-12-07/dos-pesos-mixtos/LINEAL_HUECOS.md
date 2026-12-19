# Umbral lineal para los rayos de pares y ternas

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres. Los puntos de una recta completa $T$ tienen pesos enteros positivos arbitrarios. Los $n$ exteriores tienen un mismo peso entero positivo. Cada recta distinta de $T$ contiene a lo sumo tres exteriores. Esto incluye las rectas que evitan $T$. Sea $L$ el máximo, entre los centros de $T$, de la cantidad de rayos con al menos dos exteriores.

**Teorema.** Existe una constante absoluta $C$ tal que, para $n\ge CL$, el vector $h$ del dual de la expansión es una O-sucesión pura.

La prueba es a mano y no da un valor de $C$. Retomamos [ESCALAS_HUECOS](ESCALAS_HUECOS.md), abreviada EH. Allí se separaban las clases según las escalas de $t$ o de $2t-s$. El perfil $(t,s)$ tiene $t$ rayos de tres puntos y $s-t$ rayos de dos. La columna del centro tiene $t$ doses y $s$ unos. Escribimos $x=t+s$ y llamamos coste a $y=2t+s$. Mostraremos cómo usar clases más grandes sin las dos separaciones citadas.

## 2. Elección de la clase

Si no hubiera tal constante, tendríamos una sucesión de fallos con $n/L\to\infty$. Como en EH podemos suponer $L\to\infty$, tres perfiles incomparables y que las rectas enteramente exteriores junto con los perfiles de $s\le1$ aportan menos de $n^2/8$. En efecto, para descartar un aporte mayor basta $L=o(n)$ en [CRUCE_HUECOS](CRUCE_HUECOS.md).

Usamos las escalas $S\le s<2S$, con $S$ potencia de dos y $s\ge2$. Dividimos ambas coordenadas $s,t$ en intervalos de longitud $S/1000$. En cada celda distinguimos solo cinco clases.

1. $t=0$.
2. $0<t<S/100$.
3. $t\ge S/100$ y $2t-s<-10000$.
4. $t\ge S/100$ y $|2t-s|\le10000$.
5. $t\ge S/100$ y $2t-s>10000$.

Hay una cantidad acotada de clases por escala. Las clases de coste menor que $10^8 nS$ suman en total $O(nL)=o(n^2)$, por la serie geométrica de los $S$. Elegimos una clase que supere o iguale el corte en la mayor escala donde sea posible. Como en EH, los perfiles de $2\le s<2S$ suman al menos $n^2/4$. La clase elegida tiene más de $10^7 n$ centros, porque cada uno cuesta menos de $6S$.

En la clase hay menos de $2S$ valores posibles de $t$. Una cadena de valor fijo tiene por tanto coste mayor que $10^6 n$. De ella retiramos centros hasta alcanzar por primera vez $10^6 n$. Para la clase 2 haremos esto con una pequeña reserva previa como se precisa en §3. Aun allí el coste de los retirados no supera $10^6 n+6S$.

Hacemos el resto de los retiros y las reservas de los extremos de EH, §§2 y 3. Se retiran los perfiles de $s\le1$ en la primera cadena, salvo que la elegida sea de $t=0$ y haya que reservar la otra cadena para $(1,1)$. El coste libre $F$ cumple $F\ge10^6n$. El comienzo y el final cubren los dos bordes para las reinserciones. Los centros disponibles en la clase elegida tras los retiros superan los $10^7 S$ desde cierto índice, por $S=o(n)$ y el coste que queda.

Si $S$ está acotado, sirve el arranque inmediato de EH, §3. En adelante suponemos $S\to\infty$. Para las clases 1, 3 y 4 no cambia ningún paso de EH. En las clases 2 y 5 justificamos a continuación el mismo objetivo. Dejaremos ocupadas las longitudes $1,\ldots,M_0$ además de las altas prescritas en EH, §3. No hay reserva $E$ en estas dos clases. El entero $M_0$ es impar, mayor en al menos cinco que el máximo $x$ de la clase y menor que $8S$. Basta gastar $10^4 n$ de coste libre y hasta $100S$ centros en el arranque.

## 3. Clase 2. Una reserva para el intervalo inferior

Dentro de la clase elegimos la mayor potencia de dos $T_0$ tal que al menos $25T_0$ centros tengan $T_0\le t<2T_0$. Existe. De no haber ninguna, habría $O(S)$ centros en la clase. Por la misma cuenta, los centros de valor $t\ge2T_0$ son $O(S)$.

Apartamos $25T_0$ de los indicados y, solo para la elección de la cadena y del arranque, dejamos de lado los de $t\ge2T_0$. Los centros apartados y los dejados de lado cuestan juntos $O(S^2)=o(nS)$. Sigue habiendo una cadena de valor fijo de coste mayor que $10^6 n$ entre los demás. Hacemos los retiros de §2. El valor $t_*$ de la cadena satisface $t_*<2T_0$. La longitud ocupada baja de la primera columna es $g=3t_*-2<6T_0$. Conservamos los $25T_0$ centros apartados.

Seguimos EH, §4, poniendo primero esos $25T_0$ centros y completando el orden con los de $t<2T_0$ aún disponibles. Son suficientes porque solo hacen falta $7S$ y $25T_0\le S/4$. Para $S/2\le q\le7S$, sea $\bar t$ la media de los primeros $q$ centros y $b$ el menor entero con
$$
 \binom{b+1}2\ge q\bar t+g .
$$
Por la reserva $q\bar t\ge25T_0^2$. Luego $b\ge7T_0$, porque $\binom{7T_0}2<25T_0^2$. También
$$
 \sqrt{2q\bar t}-1\le b\le\sqrt{2q\bar t}+2
$$
por $g<6T_0$ y $\sqrt{2q\bar t}\ge7T_0$. El siguiente centro aporta menos de $2T_0$, así que $b$ sube en a lo sumo uno por paso. La cota por el tercio también se conserva, pues $t<2T_0\le b/3$.

Estas son todas las estimaciones sobre $t$ usadas para esta rama de EH, §4. En particular, en la elección del mayor $q$ con $\bar x-(q+1)/2-b\ge2$ se mantienen la prueba de existencia y la cota de la separación de los intervalos. Las cargas del intervalo inferior están acotadas por $b/3$ salvo una carga adicional menor que $b$. La longitud $g$ está en $[1,b]$. El argumento de mayoración y el paso binario entre $\{g\}$ y $[1,b]$ de EH dan las columnas requeridas con el mismo coste libre acotado. Los centros de $t\ge2T_0$ volverán en el primer recorrido de EH, §8, después del arranque.

## 4. Encontrar un coste con bastantes vecinos

Usaremos una observación sobre un multiconjunto de números en $[0,6S]$. Para una posición $Y$ de ese conjunto contamos con multiplicidad y permitimos que el mismo número se repita.

**Lema.** Si hay más de $10^7 S$ términos, existe un valor $Y$ tal que para cada entero $1\le r\le S$ hay al menos $10^4r$ términos en $[Y,Y+r]$ y al menos $10^4r$ en $[Y-r,Y]$.

*Prueba.* Para cada posición que falla a la derecha tomamos un intervalo testigo $[Y,Y+r]$ con menos de $10^4r$ términos. Recorremos esas posiciones de izquierda a derecha. En la primera aún no cubierta elegimos su intervalo y seguimos después de su extremo derecho. Los intervalos elegidos son disjuntos y cubren todos los fallos a la derecha. Están en $[0,7S]$. Los términos sobre los fallos suman a lo sumo $7\cdot10^4 S$ en cantidad. Para los fallos a la izquierda hacemos el recorrido inverso. En conjunto no se pueden cubrir todas las posiciones. $\square$

## 5. Clase 5. Parejas elegidas después de conocer el ancho

Apartamos los $3S$ centros de coste menor y los $3S$ de coste mayor entre los disponibles en la clase, como en EH, §6. En el resto siguen quedando más de $10^7 S$ centros desde cierto índice, porque el coste restante es de orden al menos $nS$. Aplicamos el lema de §4 a sus costes $y$ y obtenemos $Y$.

Elegimos el primer grupo con los apartados. Cuando la suma de los $y-Y$ elegidos es positiva, tomamos un coste del extremo inferior. En otro caso tomamos uno del superior. Podemos llegar a $3S$ términos y la suma tiene valor absoluto a lo sumo $3S/1000$. Como en EH, paramos con $10\le\bar s(q)-q\le12$. Se tiene $q\ge S-12$, por lo que el coste medio del primer grupo difiere de $Y$ en menos de uno.

Con las medias de ese primer grupo usamos los intervalos de EH, §6. Escribimos
$$
 p_0=\lfloor\bar t-(q+1)/2\rfloor,\qquad
 m_0=\lfloor\bar x-(q+1)/2\rfloor+q+1 .
$$
Se mantienen la mayoración, los menos de veinte lugares libres en $[p_0+1,m_0]$ y la desigualdad $|p_0+m_0+1-Y|<2$. En vez de las dos cotas con $P$ de esa nota, sabemos
$$
 5000<p_0\le\bar s(q)/2+6 ,
$$
pues $2t-s>10000$ y $t\le s$. Los dos intervalos se construyen sin ocupar las longitudes de la primera columna, que están en $8S$ y $8S+1$.

**Si $p_0^2\le n$**, completamos todo el intervalo desde uno con unos libres. Las longitudes hasta $p_0$ cuestan a lo sumo $n$. Los huecos y la paridad cuestan $O(S)=o(n)$. El extremo $m_0$ supera en más de cinco al máximo $x$ de la clase por la variación de $x$ y por $q\ge S-12$. Es menor que $6S$. No necesitamos el segundo grupo.

**Si $p_0^2>n$**, ponemos $p=p_0-10$ y tomamos $c$ como el mayor par a lo sumo $p-4$. Tenemos $p-c$ igual a cuatro o cinco. Además $c\le\bar s(q)/2<S$ y $S=o(c^2)$. Sea $r=\lfloor c/100\rfloor$. El lema de §4 da al menos $10^4 r$ centros de cada lado de $Y$ a distancia a lo sumo $r$. Elegimos dos conjuntos disjuntos de $10c$ de cada lado, admitiendo la igualdad con $Y$. Es posible porque $10^4r\ge20c$ desde cierto índice.

En cada lado por separado, repartimos los valores de $t$ en intervalos de largo $r$. En cada intervalo formamos todas las parejas posibles entre sus centros. Se pierde a lo sumo un centro por intervalo. En cada lado se pierden por tanto $O(S/r+1)=o(c)$ centros. Hay más de $c/2$ parejas disponibles en cada lado. Elegimos $c/2$ parejas. Cuando la suma de los $y-Y$ usados es positiva, elegimos una del lado inferior. En otro caso elegimos una del superior. El valor absoluto de esa suma no supera $2r$.

El segundo grupo así obtenido tiene coste medio $Y'$ con $|Y'-Y|\le 2r/c<1$. En una misma pareja $j,k$ tenemos
$$
 |t_j-t_k|\le r,\qquad |y_j-Y|,|y_k-Y|\le r .
$$
No exigimos que los $t$ de parejas distintas difieran en tan poco.

Seguimos la elección de $m$ por (3) de EH, §6, dejando fuera una longitud de llegada si hace falta. Solo se usan $p-c\in\{4,5\}$, $|p_0+m_0+1-Y|<2$ y $|Y'-Y|<1$. Tenemos $m_0\le m\le m_0+16$. Completamos $[p+1,m]$ como allí.

Para verificar las dos tablas binarias de EH, §7, hay dos estimaciones que antes usaban la escala $P$. Las reemplazamos.

- Dentro de cada pareja,
$$
 |t_j+x_k-Y'|\le |t_j-t_k|+|y_k-Y|+|Y-Y'|\le2r+1 .
$$
Así las cargas de la segunda tabla se apartan de su media en a lo sumo $2r+2\le c/4$. La primera tabla no cambia. Sirven ambas mayoraciones.
- Para las filas del medio, $\alpha_j>0$ por $t_j\ge\bar t-S/1000>p$. El número de unos en la columna del medio de la pareja es
$$
 p+m+1-t_j-t_k-l_j-l_k\ge Y'-t_j-t_k-c-6
 \ge S-2S/1000-c-6.
$$
Aquí $l_j$ son las cargas equilibradas de la primera tabla. Para asegurar positividad aun si $c$ se acerca a $S$, reemplazamos el último $S$ que acota por abajo a los $s$ por $\bar s(q)-S/1000$. El resultado es al menos $\bar s(q)-3S/1000-c-6>0$ por $c\le\bar s(q)/2$. Esto usa solo la variación de las dos coordenadas en la clase original.

Las igualdades para complementar las dos columnas de cada pareja son exactas por la definición de las cargas. No usan otra cota sobre $t$ ni sobre $x$. Así se obtiene (P), se reponen las longitudes bajas omitidas y se ajusta la paridad por EH, §7. El extremo alcanzado supera en más de cinco al mayor $x$ de la clase porque $t>S/2$ y la variación de $y$ es a lo sumo $3S/1000$. Es menor que $8S$. El coste libre de las correcciones es $O(S)$.

## 6. Conclusión

En cada rama tenemos el arranque de EH, §3. El primer recorrido de EH, §8, usa la abundancia de centros de la clase y la cota sobre su mayor $x$. El segundo usa que el coste de los centros de $2\le s<2S$ era al menos $n^2/4$ y que $L=o(n)$. Se dispone del mismo coste libre de al menos $10^6 n$. Por tanto se aplican esos dos recorridos, el cierre de los huecos y la reinserción de las cadenas. Esto contradice la sucesión de fallos. $\square$

La prueba anterior separaba las escalas de $2t-s$ porque exigía proximidad de todos los $t$ del segundo grupo. En una sola escala de $s$ podía exigir un coste de orden $S^2$ por cada escala adicional. En §5 solo hace falta proximidad dentro de cada pareja. El punto que permite elegir parejas después de conocer $c$ es la densidad por los dos lados a todas las distancias del lema de §4.

La hipótesis de hasta tres exteriores por recta sigue presente. La constante no es efectiva en esta exposición. Cuando $L$ es proporcional a $n$, la selección de la clase de §2 ya no se deduce de la cuenta usada.

[Revisión independiente](REVISION_LINEAL_HUECOS.md).
