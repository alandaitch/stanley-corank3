# Pegado por dos proyecciones sobre una intersección arbitraria

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado y antecedentes

Sean $X,S,Y$ conjuntos disjuntos de puntos de un matroide simple $N$ de rango tres con pesos enteros positivos arbitrarios. Su unión es todo el espacio. Sean $a,p,b$ sus masas respectivas. Suponemos $a,b>0$. Las dos piezas son $A=X\cup S$ y $B=Y\cup S$. Permitimos una intersección $S$ vacía, colineal o de rango tres, incluso con rectas largas. Usamos $D=a+b+p$.

**Teorema de pegado.** Supongamos que toda recta que toca a $X$ y a $Y$ evita $S$ y contiene un único punto de $X$. Así, fuera de las piezas se permiten sistemas de ternas con un punto de $X$ y dos de $Y$, e incluso rectas más largas con un punto de $X$. Si las dos piezas tienen las caras compatibles del §2 y los emparejamientos o particiones sobre $Y$ satisfacen las ventanas de ese apartado, el vector $h$ del dual de la expansión es una O-sucesión pura.

Cuando no hay rectas de tres o más puntos entre $X,Y$ basta la compatibilidad de las caras. El resultado se puede iterar en un árbol binario. El §4 da una regla de transmisión de las caras a través del árbol y una aplicación a dos extensiones de un mismo núcleo. El §5 da el corolario siguiente.

**Corolario asistido por cómputo.** Sean $Q_1,\ldots,Q_m$ bolsas de cuatro a siete puntos cada una. Una bolsa de siete puntos debe contener a lo sumo seis ternas (queda excluido el plano de Fano). Las consecutivas tienen dos puntos en común y las no consecutivas son disjuntas. Todas las rectas tienen a lo sumo tres puntos y cada terna está contenida en alguna bolsa. En la unión vale la conclusión de Stanley con pesos arbitrarios. No se acota $m$.

Los lemas U, V y R de [Dos núcleos](DOS_NUCLEOS.md) y [Pegados y dominancia](PEGADOS_Y_DOMINANCIA.md) concatenan órdenes con intersección vacía, un punto o una recta de tres puntos bajo hipótesis sobre las pilas. Aquí se trabaja con ideales que pueden usar ejes distintos. La fórmula de altura en ausencia de rectas cruzadas tiene como antecedente la [rejilla de dos rectas](../../continuacion-ponderada/raiz/REJILLA_DOS_RECTAS.md). La colocación de piezas internas en los bordes también aparece en [Colores](COLORES.md) y [Cuatro colores con geometrías internas](CUATRO_COLORES_INTERNAS.md).

## 2. Datos locales y construcción

Para un conjunto $T$ escribimos $d_T$ para su masa y $H_T$ para la serie por grado del vector $h$ del dual de la expansión de su restricción cuando tiene rango tres. En rango menor tomamos $H_T=0$. Un certificado $G_T$ es un ideal de orden finito en coordenadas $(x,y,z)$, de serie $H_T$, con todos los maximales de grado $d_T-3$. En rango menor es vacío.

Una palabra es una lista de masas positivas, con cortes en sus sumas parciales incluidos los extremos. Escribimos $E_W(t)$ para el primer corte de la palabra $W$ estrictamente mayor que $t$ cuando $0\le t<d_W$. La escalera de $W$ es la región entera de altura $d_W-E_W(t)$. Su serie es $J(W)$.

**Condición de cara.** Dado $S\subset T$, un certificado $G_S$ y una palabra $W$ de masa $u=d_T-d_S$, decimos que $G_T$ tiene la cara $(x,S,W)$ respecto del eje de altura $y$ si cumple las dos condiciones siguientes.

- La parte con $x\ge u$ es exactamente $G_S+u e_x$.
- En la parte con $x<u$ se cumple $y<d_T-E_W(x)$.

Se define análogamente la cara $(z,S,W)$. Si $S$ tiene rango menor que tres la primera condición equivale a que no haya puntos con coordenada $x\ge u$. Esta definición permite verificar una cara por una sola proyección y por la igualdad de la pieza final indicada.

Tomamos un orden $x_1,\ldots,x_k$ de los puntos de $X$, con pesos $w_1,\ldots,w_k$ y palabra $U=(w_1,\ldots,w_k)$. Para cada $x_i$, agrupamos los puntos de $Y$ que están en una misma recta por $x_i$, incluyendo sueltas. Sea $V_i$ la palabra de las masas de esos grupos, en algún orden. Pedimos lo siguiente.

1. Tenemos certificados $G_A,G_B,G_S$ con las caras $(x,S,U)$ en $G_A$ y $(z,S,V_k)$ en $G_B$, referidas al **mismo** $G_S$ en los mismos ejes.
2. Para cada $1\le i<k$ y cada corte $l$ de $V_{i+1}$, hay un corte de $V_i$ en $[l,l+w_{i+1}]$.

Si no hay rectas cruzadas de tres o más puntos, todas las $V_i$ pueden ser una misma lista $V$ de los pesos individuales de $Y$. En general, una condición suficiente para la segunda exigencia es que cada parte de $V_i$ pese a lo sumo $w_{i+1}$. Otra, para ternas, es que las $V_i$ procedan de una misma lista por cierres de parejas adyacentes y toda letra de esa lista pese a lo sumo $w_{i+1}$ en cada comparación. En un corte que se pierde se usa el final de la pareja.

En el rectángulo $0\le x<a$, $0\le z<b$ usamos la altura
$$
 h(x,z)=p+a-E_U(x)+b-E_{V_i}(z),
 \qquad \sum_{j<i}w_j\le x<\sum_{j\le i}w_j .
$$
Añadimos $G_A+b e_z$ y $G_B+a e_x$ por unión ordinaria de conjuntos.

Las alturas son no crecientes en $z$. En el paso a la franja $i+1$ la pérdida $w_{i+1}$ cubre todo aumento de la contribución de $V_{i+1}$, pues $E_{V_i}(z)\le E_{V_{i+1}}(z)+w_{i+1}$ por la condición 2. Para $z=b-1$ la altura es $p+a-E_U(x)$ y para $x=a-1$ es $p+b-E_{V_k}(z)$. Las caras de las piezas encajan exactamente bajo esas cotas.

En la zona $x\ge a,\ z\ge b$ las dos piezas coinciden, con valor $G_S+a e_x+b e_z$. Esto asegura también el cierre bajo divisores que pasan de esa zona a cualquiera de las dos piezas. La unión es un ideal de orden. Un maximal contenido en una pieza desplazada era maximal de esa pieza y tiene grado $D-3$. En la región central solo pueden ser maximales los extremos de celdas positivas, con coordenadas $x=E_U(x)-1$, $z=E_{V_i}(z)-1$, $y=h(x,z)-1$. Tienen el mismo grado. Así obtenemos la pureza.

## 3. Serie de la unión

Escribimos $[d]=1+t+\cdots+t^{d-1}$ para $d>0$ y $[0]=0$. La serie de las dos piezas desplazadas juntas es
$$
 t^b H_A+t^a H_B-t^{a+b}H_S .
$$
Por la [cuenta por soportes](SERIE.md) esto cuenta exactamente los soportes de rango tres que no tocan simultáneamente a $X,Y$. En efecto, las copias omitidas fuera de una pieza dan el desplazamiento por su masa y los soportes contados dos veces se hallan por entero en $S$.

En la zona central descomponemos cada altura en tres partes sucesivas, primero $p$, después $a-E_U(x)$ y finalmente $b-E_{V_i}(z)$. La suma de las series es
$$
 [a][p][b]+ t^p [b] J(U)
 +\sum_{i=1}^k t^{p+a-w_i}[w_i]J(V_i). \tag{1}
$$
Para el tercer término usamos que el inicio de la franja $i$ en $x$, más la altura de las dos primeras partes, vale $p+a-w_i$.

La primera contribución cuenta los soportes que tocan los tres conjuntos. Todos generan por la hipótesis de rectas. La segunda exige no tocar $S$, tocar al menos dos puntos distintos de $X$ y tocar $Y$. También generan todos, pues ninguna recta que toca a $Y$ contiene dos puntos de $X$. En la tercera se toca solo $x_i$ por el lado de $X$, no se toca $S$ y se deben tocar por lo menos dos grupos de $V_i$. Esta condición es necesaria y suficiente por definición de los grupos.

Para precisar la cuenta, al exigir una selección no vacía de copias entre $u$ elementos paralelos o agrupados se obtiene el factor $t^{-u}-1$ antes de la normalización. Exigir al menos dos grupos distintos de una palabra $W$ de masa $d$ da
$$
 J(W)=\frac{t^d}{(1-t)^2}
 \left(t^{-d}-1-\sum_{v\in W}(t^{-v}-1)\right),
$$
como se ve sumando las franjas de su escalera. Con el factor $t^D/(1-t)^3$ para rango tres, las tres condiciones dan exactamente (1). Esto prueba el teorema. $\square$

## 4. Transmisión en un árbol binario

La unión del §2 tiene una cara $(x,B,U)$ y una cara $(z,A,V)$ cuando todas las $V_i$ son la misma palabra $V$. En la primera, la parte con $x\ge a$ es la copia de $G_B$. Para $x<a$ las alturas centrales están acotadas por $D-E_U(x)$ y la copia desplazada de $G_A$ cumple una cota más fuerte. La otra dirección es simétrica. La cara $(x,B,U)$ sigue siendo válida aunque las $V_i$ sean diferentes.

**Composición de caras.** Si $G_T$ tiene la cara $(x,R,U)$ con parte final $G_R$ y $G_R$ tiene la cara $(x,S,V)$ con parte final $G_S$, entonces $G_T$ tiene la cara $(x,S,UV)$ con parte final $G_S$. En el segundo tramo la abscisa se reduce en $d_T-d_R$ y la altura disponible es exactamente $d_R-E_V$. En el primer tramo nada cambia.

Esto permite construir en un árbol binario ideal por ideal. En cada nodo se usan las caras requeridas para el pegado y se conservan las transmitidas por la regla anterior. En el caso sin rectas cruzadas de tres o más puntos, si el hijo izquierdo conservaba una cara por $z$ y el derecho una por $x$, la unión conserva ambas, precediendo sus palabras por $V$ y $U$ respectivamente. La condición de que las dos copias del certificado de la intersección sean idénticas es esencial en este argumento. Para intersecciones de rango a lo sumo dos es automática.

**Dos extensiones independientes de un núcleo.** Supongamos que se construyeron $G_A$ y $G_B$ sobre un mismo $G_S$ por inserciones, en el primer caso con los espesores de las filas en $x$ y en el segundo en $z$. Si fuera de las piezas no hay rectas de tres o más puntos, se pueden pegar directamente. Cada rama presenta la cara necesaria con la lista de los pesos agregados en orden inverso de inserción. Dentro de cada losa la altura nunca supera la masa anterior y después de todas las losas queda el núcleo trasladado. La regla admite pilas virtuales, siempre que su serie y pureza estén probadas. Cuando el núcleo no es vacío no se supone que se lo pueda permutar libremente en los dos certificados.

## 5. Cadenas con intersecciones de dos puntos

Para una bolsa de $n$ puntos con solo ternas, $4\le n\le7$ y a lo sumo seis ternas, sean $L,R$ dos pares disjuntos. Mostraremos que dispone de las dos caras necesarias, una por $z$ para $L$ y otra por $x$ para $R$, con palabras de pesos individuales de los respectivos complementos. Las partes finales de ambas caras son vacías.

Basta hallar, en uno de los dos sentidos, una pila de palabras reales que empiece por los dos puntos del primer par y termine en un punto del segundo par, con su compañero en el último bloque de la última palabra. El [Teorema 1 de la pila](../../RESULTADO.md) da un certificado, con los espesores en orden inverso de inserción. El eje de los espesores da la cara del par inicial por §4. En la proyección sobre los otros dos ejes basta mirar la última palabra, por el anidamiento de las escaleras. Abrimos todos sus bloques, colocando el compañero en el último lugar, y añadimos el centro final. La lista termina así con las dos letras del par final. La escalera vieja cabe en la parte anterior a esas letras con la altura permitida, pues cada corte propio de la palabra vieja está antes de esas dos letras, o justo en su frontera. No quedan puntos de la escalera después del último corte propio. Esto da la segunda cara. Si el sentido obtenido intercambia los pares, se intercambian $x,z$ sin tocar $y$.

El [control finito de las dos caras](verificar_dos_caras.py) rotula los puntos por pesos no decrecientes y prueba todos los sistemas de ternas y pares de pares disjuntos del intervalo indicado. Se numeran los puntos de $0$ a $n-1$ y para cada elección no ordenada de dos pares disjuntos se prueba primero como par inicial el que contiene el menor de los cuatro índices. En cada paso enumera los centros restantes y las permutaciones de bloques. Para cada prefijo viejo $I$ de la fila del centro $g$ busca un prefijo nuevo $J$ que satisfaga, en cada cola de rótulos $T$,
$$
 |I\cap T|\le |J\cap T|\le |(I\cup\{g\})\cap T|.
$$
Esto garantiza la ventana para cualquier elección de pesos ordenados, escribiéndolos como suma de incrementos no negativos en las colas. Las dos primeras filas no imponen restricciones sobre la tercera. Una rama completa únicamente se acepta con la condición de último bloque indicada. Las listas de ternas se construyen agregando en orden todos los triples posibles que no repitan pares, con un máximo de seis ternas por bolsa.

| Puntos | Sistemas rotulados | Elecciones de dos pares en total |
|---|---:|---:|
| 4 | 5 | 15 |
| 5 | 26 | 390 |
| 6 | 271 | 12 195 |
| 7 | 5 566 | 584 430 |

En una cadena de bolsas las intersecciones izquierda y derecha de cada bolsa intermedia son disjuntas. En los extremos se completa con un par auxiliar disjunto y para una única bolsa se toman dos pares cualesquiera disjuntos. Orientamos las dos caras de cada certificado como se indicó. Al juntar dos tramos consecutivos se pegan por su par común, usando la cara $x$ del tramo izquierdo y la cara $z$ del derecho. No hay rectas de tres puntos que atraviesen el corte usando puntos exclusivos de ambos tramos. La regla del §4 conserva las caras de los extremos exteriores. Inducción en cualquier árbol binario de concatenaciones concluye el corolario. $\square$

No se requiere que los puntos de una intersección sean de pesos iguales ni que esa pareja sea una recta completa. Esta cuenta finita no establece las mismas dos caras para el plano de Fano. En 80 casos de siete puntos se necesitó probar el segundo sentido de la pila.

**Extensión.** Se incluye también el [plano de Fano](CARAS_FANO.md), lo que cubre todas las bolsas de cuatro a siete puntos con solo ternas. [Revisión del pegado](REVISION_DOS_CARAS_ARBOL.md) y [revisión de Fano](REVISION_CARAS_FANO.md).
