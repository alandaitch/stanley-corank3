# Espectro de grados para iniciales valuadas de formas binarias

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Espectro exacto

Conservamos el problema y los convenios de [Formas binarias](FORMAS_BINARIAS.md).
Sean $r\ge2$, $g_1>g_2>\cdots>g_r>0$ enteros, $a=g_1$.
Interesan las formas homogéneas $f_i\in K[x,z]$ de esos grados, coprimas por parejas, para las cuales
$$
 I=\left(\prod_{j\ne i}f_j:1\le i\le r\right)
$$
tiene inicial monomial pura con una valuación de $K$, pesos de las variables y, si hace falta, un desempate monomial.
La pureza significa que todos los monomios estándar máximos por divisibilidad tienen el mismo grado.

Una lista de enteros positivos es **admisible** si cada entrada cumple una de estas condiciones.

- Es la suma de un prefijo no vacío de las entradas que le siguen.
- Es mayor o igual que la suma de todas las entradas que le siguen.

La lista vacía es admisible.
En una lista no creciente permitimos que las dos primeras entradas sean iguales.
Al anteponer cero a una lista siempre entenderemos que ese cero se omite.

**Teorema candidato a mano.**
Existe una elección de formas e inicial como arriba si y solo si se puede hacer lo siguiente.

1. Repartir $g_2,\ldots,g_r$ en dos sublistas $X,Z$ conservando el orden.
2. Escribir $a=e+h$ con $e,h\ge0$ enteros de modo que $(e,X)$ y $(h,Z)$ sean admisibles.

La necesidad vale sobre cualquier cuerpo.
Para la suficiencia basta $\mathbb Q$, la valuación en 2 y pesos cero.
Se pueden prescribir $X,Z,e,h$ que cumplan la regla.
Los términos dominantes, salvo escalar, serán $x^e z^h$ para $f_1$, $x^{g_i}$ en $X$ y $z^{g_i}$ en $Z$.
Los anchos de la escalera pura, de menor a mayor exponente de $x$, serán $X$ en orden inverso, $a$ y luego $Z$.

En particular, con $r\ge5$ es imposible una inicial monomial pura si $g_1<2g_r$.
En efecto, si $e,h$ son ambos positivos y las dos sublistas no son vacías, $g_1$ alcanza la suma de sus primeros términos.
Si una sublista es vacía, la otra contiene por lo menos tres grados distintos y su primero alcanza la suma de los dos siguientes.
Si uno de $e,h$ es cero, los $r$ grados forman dos listas admisibles sin partir el primero.
Una tiene al menos tres términos distintos y da la misma contradicción.

**Consecuencia en corrango tres.**
En la configuración de [Dos puntos externos, §1](DOS_PUNTOS_EXTERNOS.md), con ambos externos de peso uno y bajo todas las demás hipótesis de esa nota, basta $r\ge5$ y $g_1<2g_r$ para excluir toda inicial monomial pura de las reducciones lineales indicadas, aun con valuaciones, pesos y desempates.
En efecto, [la reducción de su §4](DOS_PUNTOS_EXTERNOS.md) usa únicamente esta última cota y $G=\sum_i g_i>2r-1$, automática con esos grados distintos.
Produciría una inicial binaria que acabamos de excluir.
La restricción concierne al método de iniciales, y el certificado de Stanley para esa familia sigue siendo el de la misma nota.

## 2. El extremo que se hereda

Supongamos una inicial pura.
Por el lema de los prefijos de [Formas binarias, §2](FORMAS_BINARIAS.md), tras desempatar si hace falta, cada $f_i$ con $i>1$ tiene líder en una sola variable.
Defina $X,Z,e,h$ por los líderes del enunciado.
Al entrar un índice de $X$ su ancho va a la izquierda y al entrar uno de $Z$ va a la derecha.

Usamos la carta $z=1$.
El grado dominante de un polinomio no nulo es el exponente de $x$ de su mejor término.
Las prioridades usan el peso relativo de $x$ frente a $z$ y la misma regla de desempate que en las formas homogéneas.
La prioridad se conserva al multiplicar ambos lados de una comparación por el mismo factor no nulo.
Se extiende a fracciones por productos cruzados.
El grado dominante de una fracción es el del numerador menos el del denominador.
Si un sumando es estrictamente mejor que los demás, conserva su prioridad y grado dominante en la suma.
Dos términos de igual prioridad tienen el mismo exponente tras el desempate.

**Lema.**
Tome un tramo consecutivo no vacío de $X$, sin contar los índices intercalados de $Z$.
Sea $s$ su suma y $b$ el último grado.
En el ideal de productos que omiten un factor, formado solo con ese tramo, existe una forma de grado $s-b$ con líder $z^{s-b}$ salvo escalar.
Vale lo simétrico para $Z$.

**Prueba.**
Renumeramos $f_1$ y los factores de $X$, en ese orden, como $f_1,\ldots,f_m$, con grados $g_1,\ldots,g_m$.
Escriba $F_j=\prod_{i\le j} f_i$ para la lista reducida.
En la carta elegida, para $k>1$ el prefijo original que termina en $f_k$ da una forma de grado dominante cero.
Su grado homogéneo es la suma de todos los grados anteriores en el orden original.
El coeficiente de la omisión de $f_k$ en esa forma es escalar y no nulo.
En efecto, si se anulara, la forma sería múltiplo de $f_k$, de grado dominante positivo.
Normalice ese coeficiente a uno.

Divida esta forma deshomogeneizada por el producto de los factores intercalados de $Z$ en el prefijo.
Llame $Y_k$ al resultado y ponga $Y_1=1$.
Cada $Y_k$ es un cociente de polinomios ambos de grado dominante cero.
Dividiendo además por $F_k$ se obtiene
$$
                 \frac{Y_k}{F_k}=\sum_{i\le k}\frac{P_{ik}}{f_i},\qquad P_{kk}=1.       \tag{1}
$$
En las filas $i>1$ los $P_{ik}$ son polinomios de grado a lo sumo $g_i-g_k$.
En la primera fila se absorben los términos de cada forma $u$ de $Z$ sumando al coeficiente $P_{1k}$ un múltiplo polinómico de $f_1/u$.
Por ello sus denominadores pueden tomarse de grado dominante cero.

Considere la matriz triangular superior $P$ de (1) y $Q=P^{-1}$.
La diagonal de ambas es uno.
Las cotas y la condición sobre denominadores de $P$ valen para $Q$.
En efecto las cotas de grado se suman telescópicamente en productos por cadenas crecientes de índices.

Sean $D$ diagonal de entradas $f_i$ y $M$ bidiagonal superior de entradas
$$
              M_{ii}=f_i,\qquad M_{i,i+1}=-B_i,\qquad B_i=Y_{i+1}/Y_i .
$$
Trabajamos en $K(x)$.
Por multiplicación directa
$$
             (M^{-1})_{ij}=\frac{Y_j}{Y_i f_i\cdots f_j}\quad(i\le j).
$$
Defina $A=M^{-1}QD$.
Su primera fila consta de unos por (1) y $PQ=1$.
Su diagonal también consta de unos.
La relación $MA=QD$ da
$$
             A_{i+1,k}=(f_i A_{ik}-Q_{ik} f_k)/B_i \qquad(i<k).
$$
Así todas las entradas de $A$ tienen denominadores de grado dominante cero.
En particular son regulares en $x=0$.

Tome $C=A(0)$ y $U=AC^{-1}$.
La matriz $U$ es triangular superior con diagonal uno y $U(0)=1$.
Para $2\le i<k$ afirmamos que $U_{ik}$ tiene prioridad estrictamente peor que
$$
                         \frac{Y_k}{Y_i f_i\cdots f_{k-1}} .                            \tag{2}
$$
Contamos el cero como peor que cualquier término no nulo.
Si $U_{ik}\ne0$, su numerador se anula en cero y su denominador tiene grado dominante cero.
Por tanto el grado dominante de $U_{ik}f_i$ es estrictamente mayor que $g_i$.
En cambio
$$
                  U_{ik}f_i-B_i U_{i+1,k}=(QDC^{-1})_{ik}
$$
es un polinomio de grado a lo sumo $g_i$, porque $i>1$.
Luego $U_{ik} f_i$ no tiene mejor prioridad que $B_i U_{i+1,k}$.
Si $i+1=k$ la comparación es estricta, pues el segundo término tiene grado dominante cero.
La inducción descendente en $i$ prueba (2).

La misma cota estricta vale para $(U^{-1})_{ik}$.
Cada producto de la expansión de esa entrada usa una cadena de índices entre $i$ y $k$, y los comparadores (2) se multiplican telescópicamente.
Por tanto para $2\le i\le j$ en
$$
           (U^{-1} M^{-1})_{ij}
             = (M^{-1})_{ij}+\sum_{i<k\le j}(U^{-1})_{ik}(M^{-1})_{kj}
$$
el primer término es estrictamente mejor que todos los demás.
Pero $U^{-1}M^{-1}=CD^{-1}P$.
Multiplicando la entrada por $f_i\cdots f_j$ resulta un polinomio
$$
                   \sum_{i\le k\le j} C_{ik}P_{kj}
                     \prod_{\substack{i\le l\le j\\l\ne k}} f_l                         \tag{3}
$$
cuyo grado dominante es el del cociente $Y_j/Y_i$, o sea cero.
Por la cota de grado de $P_{kj}$ se puede homogeneizar (3) a grado $\sum_{l=i}^j g_l-g_j$.
Es la forma buscada.
La otra carta prueba el lema para $Z$. $\square$

## 3. Los huecos fuerzan las sumas de prefijos

Cada tramo de $X$ tiene inicial pura con los anchos en orden inverso.
En efecto, empiece con el primer ancho.
Cada nuevo factor multiplica los generadores anteriores por una forma de líder potencia de $x$.
El lema da el generador del extremo izquierdo.
Por inducción aparecen los generadores de la escalera y la serie de Hilbert de [Formas binarias, (1)](FORMAS_BINARIAS.md) obliga a la igualdad.

En una escalera con primer ancho $b$, el generador del extremo izquierdo es una potencia de $z$.
Si la suma de los anchos es $n$, en grado $n-b$ ese generador solo aporta el exponente cero de $x$.
En el otro extremo de una cadena de anchos cuyo total es $s$, si el siguiente ancho empieza en la abscisa $s$, hay un hueco de exponentes
$$
                                  s-b<u<s                                              \tag{4}
$$
en grado $n-b$.
En efecto, un generador de un ancho que termina en la abscisa $c\le s$ exige exponente de $z$ al menos $n-c$.
Por tanto en ese grado el exponente de $x$ es a lo sumo $s-b$.
Los otros generadores empiezan en abscisas al menos $s$.

Sea $v$ una entrada de $X$.
Si incumpliera la regla, habría un primer prefijo de las entradas posteriores con suma $s>v$ y último término $b$, de modo que $s-b<v<s$.
Tome el tramo que comienza en $v$ y acaba en ese $b$.
Su escalera empieza por los anchos del prefijo elegido en orden inverso, y luego viene $v$.
El lema para el prefijo solo da una forma de grado $s-b$ con líder potencia de $z$.
Al multiplicarla por el factor de grado $v$ se obtiene un elemento del ideal del tramo cuyo líder tiene exponente de $x$ igual a $v$, en el hueco (4).
Es imposible.

El mismo razonamiento sirve para $e>0$.
Si incumpliera la regla, tome el prefijo de $X$ con $s-b<e<s$ y use el prefijo **original** que acaba en ese $b$.
También este tiene inicial pura, pues el lema de los prefijos original da en cada paso el nuevo generador de extremo y los anteriores se multiplican por el factor que entra.
Sus primeros anchos son los del prefijo elegido de suma $s$, en orden inverso, y luego viene $a$.
Multiplique la forma del lema del §2 por $f_1$ y por todos los factores de $Z$ presentes en el prefijo original.
En el grado pedido se obtiene exponente $e$ de $x$, otra vez en el hueco (4).
Intercambiando variables se obtiene la afirmación sobre $(h,Z)$.
Esto prueba la necesidad.

## 4. Construcción y unión de los dos extremos

Para una lista admisible no vacía de grados $d_i$ use la construcción ordinaria de [Formas binarias, §6](FORMAS_BINARIAS.md) sin borrar ningún grado.
En la carta $z=1$ tome el último polinomio $x^{d_s}$.
Hacia atrás, para una suma de prefijo, tome uno más el producto de los polinomios de ese prefijo.
Si el grado supera la suma de todos los posteriores, tome uno más el producto de todos ellos por una potencia de $x$ que complete el grado.
Los polinomios son mónicos con coeficientes enteros y cada anterior tiene resto constante positivo módulo cualquier posterior.
Por tanto son coprimos por parejas.

En cada prefijo acabado en $d_j$ el ideal contiene $z^{\sum_{i<j}d_i}$.
Para comprobarlo se usa el telescopaje de [Formas binarias, §5](FORMAS_BINARIAS.md).
También funciona si los dos primeros grados coinciden.
En efecto, al escribir $f_i=\lambda_i+R_i f_j$ para $i<j$, la diferencia entre $\prod_{i<j}f_i$ y $\prod_{i<j}\lambda_i$ es
$$
                \sum_{i<j}\left(\prod_{l<i}\lambda_l\right)
                         R_i f_j\prod_{i<l<j}f_l .
$$
En el término $i$ inserte la identidad del prefijo terminado en $i$ que expresa 1 tras deshomogeneizar.
El coeficiente de una omisión $l\le i$ tiene grado a lo sumo $(d_l-d_i)+(d_i-d_j)=d_l-d_j$.
Al despejar el producto no nulo de constantes y dividir por él se obtiene la identidad para $j$, que se homogeneiza al grado pedido.

Aplique esta construcción a $(e,X)$.
Sustituya $z$ por $2z$ en todas esas formas para que los líderes sean potencias puras de $x$ con la valuación en 2.
Se conservan los extremos puros construidos, salvo escalares.
Aplique la construcción intercambiando variables a $(h,Z)$ y sustituya $x$ por $2x$.
Entre listas hay coprimalidad porque los líderes de dos formas de listas distintas son coprimos.
Llame $A,B$ a los factores de grados $e,h$ respectivamente, usando el factor 1 cuando se omitió un cero.
Ponga $f_1=AB$ y deje los demás factores de ambas listas en sus posiciones originales.

En cada prefijo original que acaba en un índice de $X$, tome la forma de extremo de la primera lista construida hasta ese índice.
Multiplíquela por $B$ y por todos los factores de $Z$ ya presentes.
La omisión de $A$, si existe, se convierte en un múltiplo de la omisión de $f_1$.
Cada omisión de un factor de $X$ se convierte en un múltiplo de la correspondiente omisión original.
Si $e=0$, multiplicar por $B$ incorpora todo $f_1$.
Se obtiene el extremo de líder potencia de $z$ con el grado correcto.
Lo mismo vale en el otro lado.
Desde el primer ancho $a$ se reconstruyen así ambos extremos, y de nuevo la serie de Hilbert garantiza la pureza. $\square$

## 5. La partición de un grado es necesaria

Considere los siete grados
$$
                         (24,13,12,11,7,4,3).
$$
Sirven $e=13$, $X=(13,12)$, $h=11$, $Z=(11,7,4,3)$.
El teorema produce una escalera de anchos $(12,13,24,11,7,4,3)$.

Si el primer líder fuera potencia de una sola variable, habría que repartir los siete grados enteros en dos listas admisibles.
Tras quitar el $24$, entre $13,12,11,7$ ningún trío satisface la regla, luego deben quedar dos de esos cuatro en cada parte.
La parte con dos de $13,12,11$ no admite $4$ ni $3$ porque $11+3>13$.
La otra queda de la forma $(c,7,4,3)$ tras omitir el $24$.
Esto fuerza $c=11$, único valor posible que alcanza un prefijo sin excederlo, pues el total es $14$.
Resultan las dos sublistas $X,Z$ anteriores.
Ambas suman $25$ y en ninguna es $24$ un prefijo.
No hay reparto sin partir.

Siete es la menor cantidad de grados para esta separación.
Si $r\le6$, $e,h>0$ y una parte tiene a lo sumo una entrada, se puede anteponer $a$ entero a esa parte.
En otro caso ambas tienen dos o tres.
Elija la de menor primera entrada $u$.
Su suma es a lo sumo $2u$ por la regla de admisibilidad y los grados estrictamente decrecientes.
Pero $a=e+h$ alcanza la suma de las dos primeras entradas, al menos $2u$.
Se puede anteponer $a$ a la parte elegida.

## 6. Control

Ejecute con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_reduccion_valuada.py
~~~

El [programa](control_reduccion_valuada.py) produjo el [registro](reduccion_valuada.log).
En cada grado relevante hasta $G-1$ elimina los múltiplos homogéneos con operaciones enteras y extrae los pivotes según la regla de valuación.
Los pivotes que no son prolongaciones de los del grado anterior dan los generadores minimales.
Cuando las esquinas están todas en grado $G-2$ verifica la admisibilidad de cada parte y la herencia de los extremos en cada tramo de cada dirección.

Para $2\le r\le5$ y grados distintos entre uno y siete se construyeron las 1.566 opciones admisibles, contando por separado las elecciones de $X,Z,e,h$.
En todas se comprobaron coprimalidad, líder de $f_1$, pureza y anchos.
Para la lista de siete grados del §5 aparecieron las dos orientaciones indicadas y ninguna otra.
Hubo además 1.920 ensayos con formas densas coprimas generadas aparte, valuación $3\nu_2$, peso relativo de $x$ igual a $-2,0,2$ y ambos desempates.
Los 200 casos puros pasaron las mismas comprobaciones de necesidad.
Estos datos no intervienen en la prueba.
