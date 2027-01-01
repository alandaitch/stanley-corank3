# Inserción simbólica y cambio de pesos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultados

Trabajamos en tres variables.
Los datos son una masa entera $n\ge3$, una lista $S$ de $h\ge1$ sitios distintos con tres coordenadas enteras positivas de suma $n$, y una lista $G$ de $s\ge2$ masas de rayos $g_l$ enteras positivas de suma $n$.
Llame **admisibles** a estos datos.
El ideal de orden $\Gamma$ generado por los exponentes $v-\mathbf1$, $v\in S$, es puro de grado $n-3$.
Puede ser el certificado previo a la inserción de una clase paralela en una matroide de rango tres que se dualiza.
El argumento no necesita esa procedencia.

Buscamos todas las traslaciones simultáneas en el sentido de [Cilindros de inserción](CILINDROS_DE_INSERCION.md), §§1 y 2.
Una solución es un conjunto de parejas $(v,i)$ donde $v$ es sitio anterior o punto entero no negativo del borde del triángulo $|v|=n$, y $v_j>0$ para $j\ne i$.
Para todo entero $f\ge1$ los sitios $v+fe_i$ deben dar un ideal de orden de serie
$$
               t^f H_\Gamma+(1+t+\cdots+t^{f-1})R,\qquad
       (1-t)^2 R=1-\sum_l t^{n-g_l}+(s-1)t^n.                         \tag{1}
$$
Aquí $H$ cuenta los exponentes por grado.
El conjunto de parejas es el mismo para todo $f$.

**Teorema candidato a mano.** Sea $L=h+s$.

1. Cada coordenada positiva de un origen de borde es una suma de una sublista de $G$ más una combinación lineal entera de las coordenadas de $S$ con suma de valores absolutos de los coeficientes a lo sumo $2h$.
   Basta por tanto un catálogo de $2^{s+8h}$ formas lineales.
2. Multiplicar $n,S,G$ por el mismo entero positivo da una biyección de soluciones, multiplicando por él todos los orígenes y conservando los ejes.
3. Se pueden listar todas las soluciones mediante $2^{O(L\log L)}$ operaciones aritméticas, sin recorrer los enteros hasta $n$.
   Para $h,s$ fijos, en ese mismo orden de complejidad se obtiene una lista de conos poliedrales racionales cerrados con fórmulas lineales enteras de solución.
   En cada dato admisible, las fórmulas de los conos que lo contienen dan exactamente todas sus soluciones, admitiendo repeticiones entre fórmulas.

Las afirmaciones se refieren a este paso con $S$ y $G$ dados.
No se concluye que siempre haya solución.

## 2. Recuperación por cortes del árbol

Usamos [Árbol de solapes](ARBOL_DE_SOLAPES.md), §§1–4 y 8.
Una solución determina cilindros y su unión $C$.
Los vértices del árbol son los mínimos fuera de $C$, etiquetados por exponentes $b$.
Una arista $e$ entre $b,b'$ tiene etiqueta $\ell_e=b\vee b'$ por máximo coordenado.
Ponga
$$
                     m_b=n-|b|>0,\qquad d_e=n-|\ell_e|\ge0 .
$$
El perfil del árbol dice que hay $s-1$ aristas de masa cero y que la lista de masas de vértices es la unión con multiplicidades de $G$ y la lista de las masas de aristas positivas.

Recordemos la cota del §8 de esa nota.
Desde la mediana de tres vértices de mínimos respectivos cero salen a lo sumo tres brazos.
En el brazo $i$, desde un padre $b$ al hijo baja estrictamente la coordenada $i$ y crecen débilmente las demás, al menos una estrictamente.
Esto se sigue de la conexidad de subniveles y la incomparabilidad.
No hay aristas fuera de esos tres caminos, pues en ellas las tres coordenadas serían crecientes en sentido débil al alejarse de la mediana.

Para cada arista de masa $d>0$ en ese brazo las condiciones de solape dan un sitio $v$ tal que
$$
           v_i=b_i,\qquad v_j>b_j,\quad v_k>b_k,\qquad
                      \{i,j,k\}=\{1,2,3\}.
$$
En efecto, si las dos últimas coordenadas aumentan al pasar al hijo, elija uno de los dos ápices exigidos en esas direcciones.
Si solo aumenta $j$, el ápice en dirección $k$ es exigido en todos los tipos de bloques compatibles.
El ápice es interior porque $b_i>0$ y sus otras coordenadas son positivas.
Estos sitios son distintos a lo largo de un brazo por su coordenada $i$, y entre brazos porque $i$ es la única coordenada que no excede a la de la mediana.
Por tanto hay a lo sumo $h$ aristas positivas.

Además, para ese ápice $v=\ell_e+d e_k$, tras intercambiar $j,k$ si hace falta, se tiene
$$
                        d=v_k-w_k,\qquad w\in S\cup\{0\}.              \tag{2}
$$
Si $\ell_{e,k}=0$ tome $w=0$.
En el otro caso $\ell_e$ es interior, pues sus coordenadas $i,j$ son positivas.
La condición de solape proporciona un sitio del lado opuesto $x_k=\ell_{e,k}$, ya sea como segundo ápice o como punto de ese lado.

**Contactos del borde.**
Las etiquetas de arista de masa cero que tienen una coordenada nula son exactamente los orígenes de borde usados.
Cada una tiene multiplicidad uno y eje determinado por su cero.
En efecto, para $\ell_i=0$, $|\ell|=n$ y las otras dos coordenadas positivas, el §4 del Árbol de solapes identifica una arista con la condición
$$
       y=\ell-\mathbf1+e_i\in C,\qquad y+e_j\notin C\quad(j\ne i).
$$
Tiene necesariamente eje infinito $i$.
A la inversa, todo origen transversal de ese eje de grado $n-2$ cumple la condición, pues no hay cruces de cilindros en dicho grado ni transversales de grado mayor.
Por [Inserción por sicigias](INSERCION_POR_SICIGIAS.md), §4, éstos son los orígenes de borde de la extensión canónica.
Dicha extensión coincide con la de las parejas por el §3 del Árbol de solapes.
En cualquier $f>n$ se recupera cada pareja de su sitio trasladado por la única coordenada mayor o igual a $f$, de modo que también las parejas coinciden.

**Fórmula del corte.**
Para un subárbol no vacío $X$ sea $b_X$ el mínimo coordenado de sus etiquetas.
Se tiene
$$
           |b_X|=n-\sum_{b\in X}m_b+\sum_{e\text{ interna a }X}d_e.    \tag{3}
$$
En cada coordenada enraíce $X$ en un mínimo de ella.
Por la conexidad de los subniveles las etiquetas son débilmente crecientes desde esa raíz, por lo que la suma de las etiquetas de las aristas es la suma de las de los vértices menos $b_X$, coordenada a coordenada.
Esto prueba (3).

Al borrar una arista $e$ quedan dos partes $X,Y$.
Se cumple
$$
                      b_X\wedge b_Y=0,\qquad b_X+b_Y=\ell_e .          \tag{4}
$$
El mínimo es cero por el contacto global con los tres lados.
La segunda igualdad resulta de restar las dos identidades vectoriales de las partes a la de todo el árbol.
Cada parte tiene mínimo no nulo, pues al agregar vértices contiguos hasta completar el árbol la cantidad $n-|b_X|$ aumenta estrictamente en cada paso.
El aumento es la masa del vértice agregado menos la de la arista, positivo por incomparabilidad.

Si $\ell_e$ es un origen de borde, tiene dos coordenadas positivas.
Por (4) son exactamente $|b_X|,|b_Y|$ en algún orden.
Dado $n=\sum g_l$, la fórmula (3) es una suma de una sublista de $G$ más una combinación de las masas de aristas positivas, cada una con coeficiente en $\{-1,0,1\}$ contando por ocurrencia.
En efecto, cada masa positiva figura una sola vez como masa emparejada de vértice y una vez como masa de arista.
Se obtiene la primera conclusión por (2).
Para contar las combinaciones en los $3h$ valores de sitios, separe partes positivas y negativas.
Hay a lo sumo $\binom{8h}{2h}\le 2^{8h}$ listas de $6h$ enteros no negativos de suma a lo sumo $2h$.

También se puede recuperar la etiqueta de cada vértice si se conocen las de las aristas y qué coordenadas del vértice son nulas.
Cada coordenada positiva es el mínimo de las correspondientes en las aristas incidentes, pues la primera arista del camino hacia un cero realiza ese mínimo.

## 3. Un test disperso y el descenso

Para una lista de ternas no negativas $V$ escriba
$$
 {\cal N}(V)=
   \sum_{\varnothing\ne X\subseteq V}(-1)^{|X|+1}
                  \prod_{i=1}^3(1-t^{\min_{v\in X}v_i}).               \tag{5}
$$
Los subconjuntos son de posiciones.
Por inclusión y exclusión es el numerador con denominador $(1-t)^3$ de la unión de las cajas $[v)$ de exponentes estrictamente menores en cada coordenada.
La fórmula admite repeticiones y cajas vacías.

Dada una lista de parejas, forme $V'$ con los sitios trasladados para $f=n$.
El test es
$$
 {\cal N}(V')=t^n{\cal N}(S)
          +(1-t^n)\left(1-\sum_l t^{n-g_l}+(s-1)t^n\right).            \tag{6}
$$
En efecto, el teorema de Cilindros de inserción, §2, exige un solo peso $f\ge(n-2)+2$.
Su demostración usa de los datos de (1) solamente la forma de las parejas y que $R$ es polinomio de grado $n-2$.
Esto último se sigue de la suma de masas y la positividad, pues el numerador de $R$ tiene raíz doble en uno y coeficiente superior $s-1$.

En una lista de ternas de suma $m$, el coeficiente de $t^m$ en (5) es menos el número de ternas positivas distintas.
Se pueden suprimir repeticiones y ternas con ceros porque no cambian la unión.
En lo restante, la intersección de dos cajas distintas tiene suma de anchuras menor que $m$.
Aplicando esto a (6), toda solución tiene $h+s-1$ parejas distintas, pues al trasladar en $f=n$ cada eje se distingue por su coordenada al menos $n$.
Además, todo sitio anterior se usa al menos una vez por la cobertura de Cilindros de inserción.

Para la segunda conclusión sea $k$ entero positivo.
Multiplicar por $k$ todos los datos y todos los orígenes conserva (6) al sustituir $t$ por $t^k$.
Recíprocamente, en cualquier solución con datos multiplicados por $k$, todos los orígenes de borde tienen sus coordenadas divisibles por $k$ por el §2.
Tras dividir los orígenes se tiene (6), pues la sustitución es inyectiva.
Así la biyección vale para las soluciones individuales, incluso cuando el peso futuro $f$ no se limita a múltiplos de $k$.

## 4. Algoritmo de enumeración

Para no elegir los orígenes uno por uno del catálogo, se usan simultáneamente los cortes del árbol.

- Para cada $0\le a\le h$ liste los árboles sobre $s+a$ vértices numerados.
  Marque $a$ aristas de masa positiva y asigne a cada una una expresión de (2).
  Las demás tienen masa cero.
  Reparta entre los vértices por una permutación las masas de $G$ y las $a$ expresiones elegidas.
- Por cada arista de masa cero elija omitirla del listado de borde o tomar una pareja.
  Para la pareja elija eje $i$ y ordene las otras dos coordenadas.
  Use en ellas $|b_X|,|b_Y|$ de (3), dejando el cero en $i$.
  Puede tomar directamente la primera expresión y $n$ menos ella como segunda.
  Para cada sitio anterior elija un subconjunto no vacío de los tres ejes.
- Conserve solo listas de $h+s-1$ parejas, con valores de borde no negativos, que pasen (6).

No se necesita reconstruir ni validar los triángulos del árbol tentativo.
La necesidad ya probada garantiza que no se pierda ninguna solución.
En la otra dirección (6) obliga a que las $h+s-1$ ternas trasladadas sean distintas y positivas por su coeficiente de grado $2n$.
Así las parejas son legítimas y Cilindros de inserción prueba la suficiencia.

El número de vértices es a lo sumo $L$.
Incluso listando las aristas por parejas ordenadas y ensayando todas las permutaciones, hay $L^{O(L)}$ alternativas, pues cada arista tiene a lo sumo $3h(h+1)$ elecciones para (2).
El test (5) implica expandir a lo sumo $8\cdot 2^L$ términos por lista, con exponentes obtenidos por sumas y mínimos, sin vectores de tamaño $n$.
Esto prueba la cota de operaciones, dejando aparte el coste en bits de operar con los enteros.

## 5. Pesos variables

Ahora $n$, las $3h$ coordenadas y las $s$ masas son variables.
Conserve el mismo catálogo del §4, interpretando (2) y (3) como formas lineales enteras.
No hace falta imponer las desigualdades estrictas que habrían hecho válida la geometría del árbol.
Solo se exige en este paso la no negatividad de las expresiones de borde y las igualdades de sumas de los datos.

Elija en cada coordenada un orden débil de los valores de cada lista $V',S$, usando una permutación y desigualdades no estrictas.
En esa región todos los mínimos de (5) se resuelven como formas lineales, incluso en los empates.
Al restar ambos lados de (6) se obtiene una suma de términos con coeficientes enteros fijos y exponentes lineales.
Hay $O(L^3)$ formas de exponente distintas, pues cada factor de (5) aporta cero o una coordenada de alguna terna.

Para la anulación seleccione a lo sumo $3h+s+1$ diferencias entre esas formas e imponga que sean cero.
Agrupe exponentes si su diferencia pertenece al espacio vectorial racional generado por las diferencias seleccionadas.
Conserve el cono si los coeficientes de cada grupo suman cero.
Entonces en todo el cono rige (6), incluidas las especializaciones que produzcan más empates.
Recíprocamente, si (6) se cumple en un dato, elija una base entre todas las diferencias nulas allí.
El número de variables acota su tamaño, y la agrupación recupera precisamente las igualdades en el dato dado.
Por tanto se conservó algún cono que contiene el dato y tiene la fórmula de solución correspondiente.

Las permutaciones y las selecciones entre $O(L^6)$ diferencias cuestan $L^{O(L)}$ alternativas.
Para cada una basta eliminación racional y suma de coeficientes.
Todas las restricciones son igualdades y desigualdades débiles homogéneas racionales.
La admisibilidad se pide al aplicar las fórmulas, de modo que el conjunto descrito es cerrado relativamente a los datos admisibles, interpretando los conos también sobre los reales.
En particular, una misma fórmula sirve para las sumas y combinaciones no negativas de datos de su cono que resulten admisibles.

**Cadenas.**
Si los sitios iniciales y las masas de rayos son lineales enteros en los pesos de una geometría fija, se pueden componer los catálogos para cualquier lista fija de inserciones.
Se parte de fórmulas iniciales que ya dan un certificado en el dominio considerado o se las restringe a los conos donde ello se ha establecido.
En cada rama se sustituyen los orígenes más $f e_i$, con $f$ el peso del punto del paso actual.
Los sitios resultantes son positivos y distintos para todo entero $f>0$.
En efecto sus cajas máximas tienen el mismo grado y el coeficiente superior en la versión de (6) con ese $f$ obliga de nuevo a que sean $h+s-1$.
Las condiciones acumuladas son intersecciones de preimágenes lineales de conos cerrados.
El mismo argumento sirve para una unión finita de órdenes de inserción, conservando en cada uno los dominios de partida.
Para comprobar cobertura de todos los pesos enteros positivos se puede buscar una excepción racional positiva mediante los sistemas lineales que describen el complemento.
Si hay una excepción racional, al eliminar denominadores se obtiene una entera.
La decisión se limita a los certificados iniciales y a la regla de inserción indicados.

**Ejemplo de la corrección en los cortes.**
En [Cilindros de inserción, §3](CILINDROS_DE_INSERCION.md) los rayos son $4,4$ y los sitios $(1,5,2),(3,2,3),(2,1,5)$.
Una solución traslada los tres sitios y el origen $(0,7,1)$ por el primer eje.
Ni siete ni uno son sumas de sublistas de rayos.
Al multiplicar los datos por $k$, la solución tiene origen adicional $(0,7k,k)$.
La corrección por coordenadas de sitios no se puede omitir si se quieren recuperar todas las soluciones.

## 6. Control

Los argumentos son a mano.
El [programa](control_insercion_simbolica.py) y su [registro](insercion_simbolica.log) usan Python 3.10 o posterior.

Se ensayaron los datos de masa tres a cinco con $h+s\le5$, tomando las masas de rayos sin importar su orden.
Para cada pedido se cotejaron dos listas de soluciones.

- La primera usa (2), árboles numerados, la fórmula (3) y (6).
  Se fija el orden de las masas de vértices por renumeración.
  Se descartan las aristas cuya masa alcance o exceda la de un extremo.
- La segunda usa directamente todos los orígenes de borde enteros, con el mismo test (6).

Se obtuvieron las mismas listas en los 155 pedidos.
En 131 había solución.
Las 2041 soluciones se comprobaron también por generación de monomios en $f=1,3$ y por (6) al multiplicar los datos por $10^{24}+3$.

Para el ejemplo del §5 se recorrieron ambas listas con factores uno, dos y tres.
Se obtuvieron en cada ocasión ocho soluciones, cinco de ellas con algún origen de borde que requiere corrección.
Se comprobó la divisibilidad de los orígenes en todas.
El control numérico no enumera los conos del §5.

## 7. Cotas de una excepción

Estas cotas se obtuvieron junto con la revisión.
Dan reducciones finitas, sin afirmar que sean prácticas.

**Un paso.**
Fije $h,s$ y ponga $B=1+2h+s$.
Si algún dato admisible no tiene traslación simultánea, hay un dato admisible sin ella con
$$
                     n\le (6B+1)^{3h+s+1}.                            \tag{7}
$$
Aquí se permite variar todos los sitios y las masas de rayos una vez fijadas sus cantidades.
No se requiere procedencia matroidal.

En las $3h+s+1$ variables del §5 mida cada forma por la suma de valores absolutos de sus coeficientes.
Cada coordenada de borde del §4 tiene norma a lo sumo $B$.
En la expresión (3) aparecen $n$, una sublista de $G$ con signo negativo y a lo sumo $h$ diferencias de (2), con signo.
Las cancelaciones se hacen por ocurrencia, incluso para árboles tentativos.
La forma complementaria $n$ menos (3) cumple la misma cota.
La coordenada del eje elegido es cero antes del traslado y $n$ después.
En los sitios anteriores trasladados las formas tienen norma a lo sumo dos.
Así cada exponente a la izquierda de (6) tiene norma a lo sumo $3B$, y a la derecha a lo sumo cuatro.
Todas las diferencias de exponentes, las comparaciones de orden, las no negatividades y los tests de admisibilidad utilizan formas de norma a lo sumo $6B$.
Para distinguir dos sitios basta conservar los signos de sus diferencias coordenadas.
La condición $n\ge3$ en enteros ya resulta de tener un sitio positivo.

Fije todos estos signos en una excepción, mantenga las igualdades y escriba cada restricción estricta como una forma entera mayor o igual que uno, cambiando su signo si hace falta.
Se obtiene un poliedro no vacío, y al minimizar $n$ se alcanza un vértice porque cada subnivel factible es acotado.
Elija tantas restricciones activas linealmente independientes como variables.
La regla de Cramer, multiplicando la solución por el valor absoluto del determinante de la matriz, da una solución entera con los mismos signos.
El determinante para $n$ sustituye una columna por ceros y unos.
La norma euclídea de cada fila es a lo sumo $6B+1$, así que la desigualdad de Hadamard da (7).
En el nuevo dato fallan todos los catálogos porque se conservaron todos los signos.

**Cadenas en una geometría fija.**
Sea $m\ge3$ la cantidad de puntos de una geometría simple de rango tres.
Se admite una familia prefijada de órdenes que comienzan con una terna independiente.
En cada orden tome inicialmente un único sitio con las masas de esa terna en sus tres coordenadas, en cualquier permutación.
Su caja da la serie del inicio, el producto de los tres intervalos geométricos.
Después se exige una traslación simultánea en cada paso, aplicada al peso del punto que se agrega.

Si alguna elección de pesos enteros positivos no puede obtener certificado así en ninguno de los órdenes, hay otra con la misma obstrucción y masa total a lo sumo
$$
                    (W+1)^{m+1},\qquad
             W=6(m^2+1)m(m^2+2)^m.                                    \tag{8}
$$

En efecto, en cada paso $s$ no supera el número de puntos previos y el número de sitios aumenta en $s-1$.
Partiendo de uno se tiene siempre $h\le\binom m2$, de modo que $B\le m^2+1$.
En las variables de pesos, las masas parciales, los rayos y las coordenadas iniciales tienen norma a lo sumo $m$.
Si el límite actual de normas es $A$, un sitio del siguiente paso usa coordenadas de norma a lo sumo $BA+1$, por el peso que se suma.
Después de a lo sumo $m$ pasos las normas nunca exceden $m(m^2+2)^m$.
Todas las formas de prueba de todas las ramas, al componerlas en los pesos, tienen entonces norma a lo sumo $W$.

Añada como variable la masa total, con la igualdad que la define, y conserve también los signos positivos de los pesos.
La misma minimización y el mismo cálculo con $m+1$ variables prueban (8).
Esta última obstrucción, de existir, afectaría a las cadenas especificadas.
Podrían existir otros certificados para esos pesos.
