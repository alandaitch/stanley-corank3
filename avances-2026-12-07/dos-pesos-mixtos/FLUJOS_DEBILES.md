# Flujos débiles y superposición de capas de pesos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. El grafo y el criterio

Usamos [Flujos de caras](FLUJOS_DE_CARAS.md), abreviado FC.
El grafo se da directamente en el lado dual.
Admitimos multigrafos planos finitos, incluso con lazos y varias componentes.
Se distingue un vértice $*$, sin lazos.
A los demás vértices los llamamos nodos $F$.
Las aristas a $*$ se llaman salidas, las restantes son internas.

Cada nodo tiene una masa entera $M_F\ge0$ y toda arista lleva un peso entero $d_e\ge0$.
En cada incidencia interna con $F$ pedimos
$$
                              d_e\le M_F .                                \tag{1}
$$
Divida las salidas en tres arcos consecutivos no vacíos, con colores $1,2,3$ en orden horario alrededor de $*$.
Los tres arcos tienen la misma suma $n>0$ de pesos.
Para un conjunto $U$ de nodos escriba $D(U)$ para la suma de los pesos internos a $U$, con cada lazo contado una vez, y $B_i(U)$ para la suma de los pesos de las salidas de color $i$ desde $U$.
Exija
$$
                   W(U):=\sum_{F\in U} M_F-D(U)\ \ge\ B_i(U)
                   \qquad(i=1,2,3).                                      \tag{2}
$$
El perfil solo cuenta pesos y masas positivos,
$$
            P(t)=\sum_{F:\,M_F>0} t^{M_F}
                     -\sum_{e\text{ interna}:\, d_e>0} t^{d_e} .
$$

**Teorema candidato a mano.**
Suponga que se cumplen los dos momentos
$$
                     \sum_F M_F^k-\sum_{e\text{ interna}} d_e^k=n^k
                     \qquad (k=1,2).                                     \tag{3}
$$
Entonces se puede pasar a un disco de FC con el mismo perfil, con masas y pesos positivos y con desigualdad estricta en (1).

En particular, dada una geometría simple de rango tres de pesos positivos $a_p$ y suma $n$, con $f_p$ rectas por $p$ y masas de rectas $w_L$, basta obtener el grafo con (1), (2) y
$$
                        P(t)=\sum_L t^{w_L}-\sum_p(f_p-1)t^{a_p}.         \tag{4}
$$
Esto da un ideal de orden puro con la serie del dual de la expansión.
En efecto, (4) implica (3) por incidencia y el disco final da el certificado por FC.
La condición es también necesaria por la dirección recíproca de FC.

## 2. Desigualdad de área en el multigrafo

Borre las aristas de peso cero.
Un nodo de masa cero queda aislado, pues no tiene incidencias internas positivas por (1) y las salidas positivas se excluyen por (2).
Borre también esos nodos.
Cada arco conserva por lo menos una salida por la suma positiva.
En lo que sigue utilizamos temporalmente solo el primer momento de (3).

Para cada color repartimos la oferta $d_e$ de cada arista interna entre sus dos incidencias, también en un lazo.
Cada salida del color dado entrega su peso al nodo correspondiente y las de otro color no entregan nada.
Se pide una suma recibida $M_F$ por nodo.
La oferta total coincide con la demanda por el primer momento.
Para cada color por separado el reparto es posible por (2) y la prueba de flujo de FC, §2.
En una incidencia escribimos $q=(x,y,z)$ para las cantidades de los tres colores.
Las ternas opuestas de una arista interna de peso $d$ suman $(d,d,d)$.

**Lema de área.**
Con estos repartos y (1), el valor
$$
                         J=\sum_F M_F^2-\sum_{e\text{ interna}}d_e^2
$$
es al menos $n^2$ en la componente de $*$ y al menos cero en cada una de las restantes, contando en cada caso solo sus nodos y aristas.
En caso de igualdad en una componente, toda incidencia interna en ella con $x,y,z>0$ exige $M_F=d_e$.

**Prueba.**
En cada componente use el plano completado en la esfera.
Asigne a cada incidencia en nodo el vector
$$
                              u(q)=(z-x,x-y)
$$
y a la incidencia de una salida en $*$ el opuesto del vector en su nodo.
Los vectores en incidencias opuestas son opuestos y los de cada vértice suman cero, incluso en $*$.

Recorra las incidencias de cada vértice en orden antihorario.
Sus vectores son los lados sucesivos de un camino cerrado, sin exigir simplicidad ni desplazamientos no nulos.
Estos caminos pueden situarse de modo que las dos copias de cada lado se cancelen.
En efecto, asigne una posición a cada región complementaria de la componente.
En cada incidencia tomada en sentido saliente del vértice, se pide que la posición de la región de la izquierda menos la de la derecha dé el vector de la incidencia.
Los vectores obtenidos así satisfacen los balances en los vértices por telescopado.
Para cada coordenada la imagen tiene dimensión número de regiones menos uno, por conexidad del dual.
Por Euler es la dimensión del espacio de vectores con esos balances, pues para un grafo conexo las condiciones de incidencia tienen rango número de vértices menos uno.
Esto prueba la existencia, también con puentes y lazos.

La suma de las áreas orientadas dobles de todos los caminos de la componente es cero por cancelación lado a lado.
En $*$ el camino tiene área orientada doble $-n^2$, por los tres arcos en orden inverso y la elección de vectores opuestos.
La suma en los nodos vale por tanto $n^2$ en esa componente y cero en las otras.

Por la identidad del signo de [FC, §3](FLUJOS_DE_CARAS.md), en un nodo de masa $M$ el área orientada doble es a lo sumo
$$
                      M^2-\sum_q c_M(q),\qquad
                   c_M(q)=xy+yz+zx-\frac{2xyz}{M}.
$$
Esta identidad algebraica usa la lista cíclica de incidencias y las tres sumas $M$, sin condiciones sobre el polígono.
Una salida tiene coste cero.
En una arista interna de peso $d$, por (1) se cumple $c_M(q)\ge c_d(q)$.
Los costes con denominador $d$ de las dos ternas opuestas suman $d^2$.
Al sumar obtenemos el lema.
La igualdad exige $xyz=0$ o $M=d$ en cada incidencia interna. $\square$

## 3. Separación de las componentes y eliminación de las igualdades

Vuelva a suponer ambos momentos de (3).
El lema se alcanza con igualdad en cada componente.
Fije un reparto de los tres colores.

Cada componente que no contiene a $*$ tiene perfil nulo.
En efecto, para el primer color en esa componente vale
$$
                 0=J=\sum_{(F,e)} x_{F,e}(M_F-d_e),
$$
donde la suma es por incidencias.
Cada término es no negativo.
Por tanto toda oferta de peso $d$ se asigna solo en nodos de masa $d$.
Para cada valor de $d$ el balance iguala el número de esas aristas al de tales nodos.
Suprima todas estas componentes.

En la componente de $*$ se tiene **$W(U)>0$ para todo $U$ no vacío**.
Si $W(U)=0$, ningún color llega a $U$ por salidas ni por aristas desde otros nodos, por balance.
No hay salidas de $U$.
En una arista de peso $d$ desde $U$ a otro nodo, éste recibe $(d,d,d)$, por lo que su masa es $d$ por el lema de área.
Al agregar ese nodo, $W$ sigue siendo cero, pues aumenta a lo sumo en $d-d$ y es no negativo por (2).
La conexidad obliga a llegar a un nodo con salidas, contradicción.

Cuando una arista interna no lazo cumple $d=M_F$ en uno de sus nodos, contráigala.
En general, al contraer una arista de peso $d$ entre dos nodos, la masa de la unión se define como la suma de sus masas menos $d$.
Se conservan los repartos en todas las demás incidencias y las rotaciones planas que induce la contracción.
Los valores de $W$ para conjuntos del nuevo grafo son los de sus preimágenes.
En el caso $d=M_F$ se conserva además el perfil y ambos momentos, pues se cancela la masa de $F$ con la de la arista.
Todas las otras incidencias siguen cumpliendo (1), dado que el otro nodo tenía masa al menos $d$.

**Ausencia de lazos.**
En cualquier etapa que cumpla las hipótesis anteriores no puede haber un lazo de peso positivo.
Se usa aquí una simplificación propuesta en la revisión independiente.
Suponga un lazo de peso $d$ en $F$, con incidencias $l,r$.
Se tiene $M_F>d$ por $W(\{F\})>0$.
Cada terna de esas incidencias tiene mínimo cero por igualdad en el lema y máximo $d$ por complementariedad.
Sus soportes son propios, no vacíos y juntos contienen los tres colores.

En el orden circular en $F$, cada tramo estrictamente entre $l,r$ suma desplazamiento nulo.
En efecto el sector que sigue a $l$ y el que precede a $r$ pertenecen a la misma región complementaria, a un lado del lazo.
Lo mismo ocurre al otro lado.
La suma de las ternas del tramo tiene así sus tres entradas iguales.
Como los dos tramos juntos suman $(M_F-d,M_F-d,M_F-d)$, uno ofrece los tres colores.

Al elegir dos colores distintos, uno en $l$ y otro en $r$, son posibles ambos sentidos cíclicos del par.
Si uno de los soportes es unitario, el otro contiene los dos colores restantes.
Si ambos tienen tamaño dos, también se puede fijar en $l$ el color que falta en $r$.
Complete el par por el color restante dentro del tramo elegido.
Uno de los dos sentidos da una terna de incidencias distintas con signo negativo y probabilidad positiva.
Esto contradice la igualdad en la fórmula de área de FC, §3.

Por tanto se pueden contraer todas las igualdades internas sin perder el perfil.
El resultado es conexo, de pesos positivos y cumple $d<M_F$ en cada incidencia interna.

## 4. El disco final

En el grafo reducido, cada terna en una incidencia tiene mínimo cero y máximo $d>0$ por igualdad en el lema de área y por la convención en las salidas.
Todos los desplazamientos son no nulos.
En cada nodo hay al menos tres incidencias.
En efecto un color que falta en una primera posición debe aparecer en otra, y si solo hubiera una segunda posición ésta tendría que aportar la masa entera $M$ en ese color.
Tendría que ser una salida.
Así la primera posición aportaría $M$ en cada uno de los otros dos colores, imposible en una salida y en una incidencia interna estricta.

Para comprobar que en ningún vértice se repite una región complementaria se usa otra observación de la revisión independiente.
En cualquier lista lineal de soportes de uno o dos colores cuya unión contenga los tres, se pueden elegir dos posiciones distintas, en orden, con un color de cada una, en cualquiera de los dos sentidos cíclicos.
Por ejemplo si falta el sentido negativo, llame 1 a un color de la primera posición, rotando los colores.
El 3 solo puede estar en esa posición.
Por tanto el 2 debe aparecer después, dando la pareja negativa $3,2$.
El otro caso es simétrico.

Si en un nodo se repite una región, quedan dos intervalos complementarios no vacíos de incidencias, ambos con desplazamiento total cero.
En cada intervalo la suma de las ternas tiene las tres entradas iguales y positivas, pues ninguna terna es nula.
Escoja una pareja en sentido negativo en el primero y el tercer color en el segundo.
Se contradice la igualdad en el signo de FC, §3.
En $*$ tampoco se repite una región, pues su camino recorre el triángulo una sola vez y sus lados tienen longitudes positivas.

Tome el dual esférico y declare exterior la cara de $*$.
Cada contorno de cara es un ciclo simple, ya que no se repiten regiones en la lista cíclica de ningún vértice del grafo reducido.
No hay aristas con la misma cara a ambos lados porque se excluyeron los lazos.
Esto da un disco y las salidas se convierten en bordes de los tres arcos.

Tampoco hay aristas múltiples en este disco.
Cada cara interior tiene área orientada doble positiva con las posiciones del §2.
En efecto, por el argumento de Hall de FC, §4, se pueden elegir representantes distintos de los tres colores, porque ningún par cabe en una sola incidencia y las listas juntas tienen al menos tres posiciones.
La igualdad en el signo da la positividad.
Dos aristas distintas de los mismos extremos encerrarían en el disco una o más caras interiores.
Al sumar sus áreas orientadas, los lados comunes se cancelan y queda el área cero del camino de dos lados, absurdo.
Aquí se usa el disco topológico, sin suponer que las posiciones calculadas ya den un dibujo sin cruces.

Se conservan (2), el perfil y los pesos de los arcos.
El disco es el exigido en el §1. $\square$

## 5. Capas de pesos ordenados

Fije un orden de los $s$ puntos, con pesos $a_1\ge\cdots\ge a_s>0$.
Use un solo multigrafo plano con sus arcos marcados.
Fije una cara, es decir un nodo, por recta y $f_p-1$ aristas internas por punto, todas estas elecciones sin repeticiones.
Empareje los nodos y aristas internas restantes mediante una biyección.

Para cada prefijo $[j]=\{1,\ldots,j\}$, use los pesos uno en el prefijo y cero en el resto.
Busque en ese mismo grafo las siguientes cantidades enteras no negativas.

- En el nodo de $L$ use $|L\cap[j]|$ y en las aristas del punto $p$ use $\mathbf 1\{p\le j\}$.
- En cada par de la biyección iguale la masa del nodo y el peso de la arista.
- En cada arco exija suma $j$ y compruebe (1) y (2).

**Corolario.**
Basta resolver estas capas, incluso con igualdades en (1), para certificar todos los pesos en el orden dado.
Para un vector concreto basta resolver los prefijos donde $a_j>a_{j+1}$, con $a_{s+1}=0$.

En efecto, sume las soluciones multiplicadas por $a_j-a_{j+1}$.
Las condiciones (1) y (2) son lineales.
Se obtienen las masas de las rectas, los pesos de los puntos y la suma $n$ de cada arco.
Cada pareja de cancelación contribuye cero al perfil, incluso si ambas etiquetas se anulan.
Se cumple (4) y se aplica el teorema del §1.
No se exige que los prefijos tengan rango tres, ni que en cada capa las contracciones de igualdades sean las mismas.
Las contracciones se hacen después de sumar. $\square$

## 6. Inserción al final del orden

La revisión independiente propuso la siguiente aplicación de [Inserción por contactos, §2](INSERCION_POR_CONTACTOS.md).
Suponga que ya se tienen las capas del §5 hasta el punto $s$ y se agrega $p=s+1$, el último en el orden, en una extensión simple.
Los rayos por $p$ son los grupos de puntos antiguos que quedan en cada recta de $p$.
Sea $b$ la cantidad de rayos.

Cada rayo de dos o más puntos prolonga una recta antigua, cuyo nodo se conserva.
Para cada rayo unitario $\{r\}$ elija una arista, interna o salida, distinta de las otras elegidas.
Exija estas propiedades.

- Su peso en la capa $j$ es $\mathbf 1\{q\le j\}$ para algún $r\le q\le s$.
- Se puede elegir un nodo incidente $F$ que tenga masa al menos uno en cada capa $r\le j\le s$.

Subdivida esa arista $FG$ por un nodo nuevo $U$, admitiendo $G=*$.
El nodo $U$ representa la recta $rp$.
Conserve en $UG$ el marcado anterior de la arista, incluido el color si era una salida.
La arista interna $FU$ lleva el punto $r$.
Por último añada $b-1$ aristas internas del punto $p$ y una salida nueva en cada arco, conservando la planitud.
Se permite escoger sus extremos libremente entre los nodos, respetando los arcos en $*$.

**Regla.**
Basta comprobar la capa unitaria completa de $s+1$ puntos en el grafo ampliado, con los marcados anteriores y los nuevos.
Se exigen (1), (2) y las sumas de los arcos.
Las etiquetas de las parejas de cancelación se pueden elegir de nuevo en esa capa.

En efecto, el aumento de $f_r$ para los rayos unitarios y el valor $f_p=b$ dan precisamente los nuevos marcados de aristas.
En las capas anteriores se mantienen todas las masas antiguas.
Cada nuevo $U$ y $FU$ llevan $\mathbf 1\{r\le j\}$, y $UG$ conserva el peso anterior.
Las aristas y salidas de $p$ tienen peso cero.
La condición (1) se conserva por la hipótesis en $F$ y por $r\le q$.

Para los repartos de cada capa anterior las dos aristas nuevas no llevan nada si $j<r$.
En $r\le j<q$ envíe la oferta entera de $FU$ a $U$ en los tres colores.
Si $j\ge q$ conserve en $F,G$ los envíos antiguos de la arista, uno en cada nueva arista, y entregue a $U$ los complementos.
Estos suman uno en cada color.
En una salida, $U$ recibe por $UG$ el color original y por $FU$ los dos restantes.
Se recupera así (2) en todas las capas anteriores.
El §5 termina la prueba.

## 7. Una clase de grafos de filas

Ejemplificamos el criterio de capas mediante pilas de [Dominancia de un lado](DOMINANCIA_DE_UN_LADO.md).
Este apartado traduce la prueba de ventanas de una pila a un multigrafo fijo.
No presupone que las comparaciones entre pesos de distintos bloques sean estrictas.

Use una permutación $p_1,\ldots,p_s$ de los puntos como orden de inserción.
Escriba $u_j=a_{p_j}$.
Para cada $2\le j\le s$ tome los rayos de $p_j$ entre los puntos anteriores en ese orden.
Ponga los rayos en una lista con masas $g_{j,1},\ldots,g_{j,b_j}$ y cortes
$$
               Y_{j,i}=\sum_{l=1}^i g_{j,l},\qquad 0\le i\le b_j .
$$
Se admite que algunos pesos sean cero en las capas, conservando todas las posiciones.
Para $2\le j<s$ fije una aplicación no decreciente $\phi_j$ de los índices de cortes de $j$ a los de $j+1$, que lleve extremos a extremos.
Defina
$$
             \delta_{j,i}=Y_{j+1,\phi_j(i)}-Y_{j,i}.
$$
Para la última fila ponga $\delta_{s,i}=0$ salvo $\delta_{s,b_s}=u_s$.
En cada fila los extremos valen $0,u_j$.

**Construcción del grafo.**

- En la fila $j$ hay un nodo por rayo, de masa $u_j+g_{j,i}$.
  Una arista de peso $u_j$ une cada par de nodos consecutivos de la fila.
- Para $j<s$ enlace el nodo $i$ de la fila $j$ con los nodos $l$ de la fila siguiente que satisfacen $\phi_j(i-1)<l\le\phi_j(i)$.
  El peso del enlace es $g_{j+1,l}$.
- Las salidas de colores 1 y 3 tocan el último y el primer nodo de cada fila, respectivamente, con peso $u_j$.
  Solo en la fila 2 se usa $u_1+u_2$ en ambas salidas.
  Las de color 2 tocan la última fila, una por nodo, con pesos $g_{s,i}$ salvo que al último se suma $u_s$.

Es plano.
Dibuje las filas horizontales, la segunda arriba y los índices de cada una crecientes de izquierda a derecha.
Los enlaces entre filas no se cruzan por el orden de sus extremos.
Por fuera se recorre el flanco derecho, la última fila y el flanco izquierdo.
Se identifican los extremos exteriores de las salidas en $*$, eligiendo la orientación del dibujo para que los colores estén en orden horario alrededor de $*$.
Las sumas de los tres arcos son $n$.

Los marcados son los del §5.
En cada recta, cada punto a partir del segundo en su orden de inserción da un nodo al reunirse con los anteriores de esa recta.
El último da la masa de la recta entera.
Cada otro nodo se cancela con el enlace que llega, desde la fila inmediatamente anterior, al nodo del siguiente punto de la recta.
La masa de ese enlace es exactamente la del nodo que se cancela.
Quedan como enlaces sin pareja los de rayos unitarios a partir de la fila 3, con el peso del único punto del rayo.
Para $p_j$ con $j\ge2$ se cuentan $b_j-1$ aristas de su fila y un enlace por cada recta en que es primero, en total $f_{p_j}-1$.
Para $p_1$ falta el enlace de la fila 2, dando también $f_{p_1}-1$.

**Equivalencia.**
Las condiciones (1) y (2) para este grafo equivalen a las ventanas
$$
                       0\le\delta_{j,i}\le u_j.                            \tag{5}
$$

Suponga (5).
Los enlaces desde el nodo $i$ de la fila $j$ a la siguiente tienen peso total
$$
                   g_{j,i}+\delta_{j,i}-\delta_{j,i-1}.
$$
No supera la masa del nodo y cada enlace cabe también en el nodo de la fila siguiente.
Así vale (1).
En cada enlace de peso $g$ entregue $(0,g,0)$ al nodo de arriba y $(g,0,g)$ al de abajo.
En la arista de la fila $j$ entre $i$ e $i+1$ entregue
$$
             (u_j,u_j-\delta_{j,i},0)\quad\text{al nodo }i,\qquad
             (0,\delta_{j,i},u_j)\quad\text{al nodo }i+1 .
$$
En cada extremo la salida del flanco da la terna faltante.
En la última fila el total de enlaces que saldrían hacia abajo queda sustituido por la salida de color 2.
En la fila 2 los dos flancos dan $u_1+u_2$ en sus colores y los enlaces a la fila 3 entregan lo mismo en el color 2.
Por tanto cada nodo recibe su masa en cada color.
Esto da (2).

Recíprocamente, en cualquier reparto del color 2, la fila 2 necesita toda la oferta de los enlaces desde la fila 3.
Si los enlaces hacia la fila anterior ya entregan toda su oferta a ella, la demanda de la fila $j$ una vez restadas sus $b_j-1$ aristas propias es
$$
                \sum_i (u_j+g_{j,i})-(b_j-1)u_j=\sum_{l\le j} u_l .
$$
Para $j<s$ esto obliga de nuevo a usar toda la oferta de los enlaces de la fila siguiente.
En un prefijo de $i$ nodos con $0<i<b_j$, la oferta recibida por esos enlaces es $Y_{j+1,\phi_j(i)}$ y las aristas internas del prefijo dan $(i-1)u_j$.
Para cubrir la demanda $iu_j+Y_{j,i}$ queda exactamente $u_j-\delta_{j,i}$ a recibir de la arista siguiente.
Esto obliga a (5).
Los extremos y la última fila ya cumplían (5).

**Ejemplo de Fano.**
Represente los puntos por $1,\ldots,7$, con tercer punto de cada pareja dado por la suma binaria sin acarreo.
Suponga $a_1\ge\cdots\ge a_7$.
Tome $p_j=8-j$.
En la tabla cada grupo de cifras es un rayo y los índices indican las imágenes de los cortes internos hacia la fila siguiente.

| Centro | Rayos en orden | Imágenes |
|---:|---|---|
| 6 | 7 | ninguna |
| 5 | 6, 7 | 1 |
| 4 | 5, 6, 7 | 1, 1 |
| 3 | 56, 47 | 2 |
| 2 | 3, 57, 46 | 1, 2 |
| 1 | 23, 67, 45 | última fila |

Las diferencias internas para los centros $5,4,3,2$ son respectivamente
$$
    (a_5-a_6),\qquad (a_6,0),\qquad
    (a_3+a_7-a_6),\qquad (a_2,\ a_2+a_6-a_5).
$$
Se cumple (5) por el orden dado, incluso al sustituir los pesos por los indicadores de cualquier prefijo.
Este grafo tiene catorce nodos y siete parejas de cancelación.
Por ejemplo con todos los pesos uno, en el enlace al rayo $56$ del centro 3 se alcanza la igualdad en (1) con el nodo del rayo $5$ del centro 4.
El ejemplo ilustra el criterio con orden fijo.
La existencia de certificados para Fano con pesos arbitrarios ya era conocida.

## 8. Control

Las demostraciones anteriores son a mano.
El [programa](control_flujos_debiles.py) y su [registro](flujos_debiles.log) usan Python y NetworkX.

Para el §6 se ensaya el uniforme de tres puntos y la inserción de un cuarto punto genérico.
Se usan las filas del §7 en orden de inserción $1,2,3$, con rayos de la última fila $1,2$.
Se subdivide la última salida de color 2 en las dos partes de pesos $a_2,a_3$.
Se usan las tres salidas de ese color, cada una con $q=r$, para añadir los tres nodos de la cuarta fila.
Los enlaces de la cuarta fila son consecutivos.
Se agregan sus dos salidas laterales y una salida de color 2 en su último nodo.
Se comprueban los flujos y el perfil en las cuatro capas.

En el ejemplo de Fano se comprueban las 127 sumas no vacías de capas distintas, incluso las que anulan algunos pesos.
Se calculan flujos máximos independientes para los tres colores y se verifica el perfil por las rectas.
A cada ejemplo se agrega también una variante subdividiendo una arista tres veces con igualdades en (1), y agregando componentes de perfil nulo con un lazo y con dos aristas paralelas, así como aristas de peso cero.
Se comprueban las contracciones en dos órdenes.
Se hicieron 2584 contracciones.

Finalmente se ensayan las 960 listas de aplicaciones no decrecientes entre los cortes del ejemplo, respetando los extremos y cambiando las imágenes internas.
El control contrasta (5) con las condiciones (1) y (2) en las siete capas.
En las 6720 comparaciones se obtuvo equivalencia, con 2798 respuestas positivas.
Dos listas sirven simultáneamente en las siete capas.
