# Pegado por tres vértices independientes

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

El pegado de núcleo de rango tres ya aparece en [CUBO](../../continuacion-ponderada/raiz/CUBO.md). La condición con igualdad de un solo lado de cada arista está en [PAREDES_PONDERADAS](../../continuacion-ponderada/raiz/PAREDES_PONDERADAS.md). Damos el criterio con su extensión al núcleo de rango dos.

## Datos y condiciones

Sea N de rango tres y sean `p₁,p₂,p₃` tres puntos independientes de pesos positivos `a₁,a₂,a₃`. Sea Q el núcleo que queda al borrarlos, de masa W, con pesos positivos arbitrarios. Supongamos que Q es de rango tres, o que es de rango dos y cada `Q∪{p_i}` tiene rango tres. Escribí `d_(ij)` para la masa de Q sobre la recta `p_i p_j`. Entonces `W−d_(ij)>0`, pues `Q∪{p_i,p_j}` genera rango tres. Usamos estas piezas:

* G en tres ejes. Si Q tiene rango tres, es un ideal puro de grado `W−3` con el vector h del dual de Q. Si Q tiene rango dos, G está vacío.
* Bᵢ en los otros dos ejes, con el vector h del dual de `(Q∪{p_i})/p_i`. Basta un ideal puro de grado `W−2`.
* Eᵢⱼ en el eje restante, el intervalo de exponentes `0,…,W−d_(ij)−1`. La pieza de dimensión cero es un punto.

Pedimos que la proyección de G sobre los otros dos ejes esté contenida en Bᵢ. Para cada pareja ij, las proyecciones unidimensionales de Bᵢ y Bⱼ sobre el eje restante deben estar contenidas en Eᵢⱼ. Cuando `d_(ij)>0`, al menos una debe alcanzar el extremo de Eᵢⱼ. Si Bᵢ tiene maximales de grado menor que `W−2`, se puede usar igualmente siempre que cada maximal de ese tipo pertenezca a la proyección de G. En una escalera de clases de masa total W, la longitud de cada proyección unidimensional es W menos el peso de su clase extrema correspondiente. Así las dos clases extremas para la pareja ij deben pesar al menos `d_(ij)` y, si este es positivo, una debe pesar exactamente `d_(ij)`.

**Lema.** Bajo estas condiciones, vale Stanley para todo vector positivo `a₁,a₂,a₃`.

## Identidad y pegado

En la suma que calcula Tutte, clasificá cada conjunto generador por los vértices especiales de los que usa alguna copia. Si ese conjunto es S, la parte ordinaria debe generar `Q_S=(Q∪S)/S`. Contar las selecciones no vacías de copias de `p_i∈S` aporta `x^(a_i)−1`. Con `x=1/y`, la normalización del polinomio h del dual da

$$H_N(y)=\sum_S y^{\sum_{i\notin S}a_i}\prod_{i\in S}[a_i]_y\,H_{Q_S}(y),$$

donde se omite cualquier S para el cual `Q∪S` no genere rango tres. En particular, si Q tiene rango dos se omite `S=∅`. Los puntos ordinarios sobre `p_i p_j` se vuelven lazos en `Q_(ij)`. Los lazos de la contracción son colazos de su dual y no alteran el polinomio h. Los demás forman una clase de rango uno de masa `W−d_(ij)`, cuyo dual tiene polinomio `[W−d_(ij)]_y`. Al contraer los tres vértices, el rango es cero y su polinomio h vale uno.

Para un exponente u, sea S el conjunto de coordenadas que satisfacen `u_i<a_i`. En esas coordenadas admití los `a_i` valores del intervalo `0,…,a_i−1`. En las otras restá `a_i` y exigí pertenencia a la pieza asignada a S. Así se obtienen regiones disjuntas con la serie anterior. Bajar una coordenada dentro de una región conserva divisibilidad. Al cruzar un umbral se borra esa coordenada de la pieza anterior. Las inclusiones de proyecciones cubren todos los cruces hacia caras y aristas. Las aristas cruzan hacia el punto de dimensión cero.

Para examinar los maximales, cada coordenada baja puede subir hasta `a_i−1` y el resto debe ser maximal en su pieza. Con `S=∅` o `|S|=1` los candidatos tienen grado `W+Σa_i−3`. Un maximal defectuoso de Bᵢ cubierto por la proyección de G puede subir la coordenada i, por lo que tampoco queda como maximal. Para `S={i,j}`, el candidato terminal tiene grado `W+Σa_i−3−d_(ij)`. Si `d_(ij)=0` ya tiene grado correcto. Si es positivo, la condición de igualdad en alguna de las dos proyecciones permite cruzar a esa cara aumentando una de las dos coordenadas bajas. En efecto, el punto terminal de la arista está en la cara de eje de Bᵢ o Bⱼ, por clausura dentro de esa pieza. Por último, la esquina de las tres coordenadas bajas cruza a una arista, pues todos los intervalos tienen longitud positiva. Esto prueba la pureza. ∎

Con núcleo de rango tres y solo uno o dos vértices se usa el mismo criterio. Se limita la suma a los subconjuntos de los vértices elegidos y el resto de las coordenadas carece de umbral. Se conservan exactamente los cruces y las comprobaciones de maximalidad entre esas piezas. Es el caso de una o dos paredes del [cubo original](../../continuacion-ponderada/raiz/CUBO.md).

## Aplicación cuando Q es una recta

Supongamos que Q es una recta L de al menos dos puntos y que N agrega tres exteriores no colineales. G está vacío. En cada `Q_(i)` la contracción deja una clase paralela por cada punto de L: una recta por el exterior `p_i` corta L en a lo sumo un punto. Por tanto Bᵢ puede ser la escalera con las masas de los puntos de L en cualquier orden.

Si `p_i p_j` corta L en un punto de Q, poné su clase en el extremo de Bᵢ que limita el eje restante para la pareja ij. Los puntos prescritos para sus dos extremos, cuando ambos existen, son distintos. Una coincidencia implicaría que `p_i p_j` y `p_i p_k` contienen el mismo exterior y el mismo punto de L, en contradicción con la independencia de los vértices. Si solo se prescribe un extremo, elegí cualquier otra clase para el opuesto. Así ambas proyecciones alcanzan exactamente su arista cuando `d_(ij)>0`. El núcleo de rango dos y los tres vértices admiten, por tanto, pesos positivos arbitrarios en todos sus puntos. ∎

Con uno o dos exteriores usamos solo sus coordenadas como umbrales y omitimos las piezas correspondientes al tercer vértice. La prueba por subconjuntos S y la misma comparación de aristas siguen valiendo. En particular, la recta con uno o dos exteriores admite la misma conclusión para todo peso.
