# Pesos libres fuera de un diseño transversal

Fijemos un punto $p$ en una matroide simple de rango tres.
Las rectas por $p$ particionan los demás puntos en rayos.
Sean $A,B$ las dos mayores cardinalidades y $e$ la cantidad de rectas exteriores a $p$.
Supondremos $e=AB$, el mínimo permitido por las parejas entre esos dos rayos.
Con sólo dos rayos ya existe una [construcción directa](RECTAS_QUE_EVITAN_EL_CENTRO.md).
En adelante hay al menos tres.

**La incidencia forzada.** Cada exterior contiene un punto de cada uno de esos dos rayos.
En efecto, sus $AB$ parejas ya determinaron todas las exteriores.
Cada punto de un tercer rayo pertenece, por tanto, exactamente a $A$ y a $B$ exteriores.
Así $A=B=r$. Lo mismo vale para cualquier rayo de cardinalidad $r$.
Llamemos completos a los $t$ rayos de ese tamaño, con $t\ge2$.
Cada exterior contiene exactamente un punto de cada rayo completo.
Los rayos completos inducen un diseño transversal $TD(t,r)$ sobre los $r^2$ bloques exteriores.
Cuando $r=1$, todos los exteriores son colineales y sirve el producto con $p$.

**Teorema.** Supongamos que cada exterior contiene hasta dos puntos de los rayos incompletos.
Numeremos los puntos dentro de cada rayo incompleto en cualquier orden.
El peso de $p$ es libre, y los rayos completos llevan cualquier peso común $b$.
En todos los rayos incompletos, el punto de posición $j$ tiene peso común $w_j$.
El último punto de **cada** rayo incompleto puede tener cualquier peso propio.
Todos estos pesos son enteros positivos. El vector $h$ del dual es una O-sucesión pura.

En particular, cualquier peso central funciona cuando todos los demás puntos tienen un peso común.
Ninguna longitud de rayo ni de exterior queda acotada por una constante.

**Semilla.** Sea $a$ el peso de $p$ y $P=tb$.
Aplicamos las [columnas del diseño transversal](COLUMNAS_TRANSVERSALES.md) a los $t$ rayos completos.
La cota $t-1\le r$ resulta de contar los bloques que intersectan uno fijo.
Las columnas producen marcas en franjas de ancho $r$ y alturas $ir$, para $1\le i<t$.
Cada franja usa la fila $i$ de la matriz simétrica de aquel lema.
Todas sus diagonales son positivas por los incrementos explícitos y la inducción allí descrita.
En la franja izquierda, $i=t-1$, situamos primero una parte de tamaño $t-1$.
Entonces toda marca $(x,y)$ satisface $x+1\ge t-1$ y $y+1\le(t-1)r$.

La construcción por marcas y dilatación proporciona cajas puras de anchuras
$$ X=b(x+1),\qquad Y=b(y+1),\qquad Z=a+b(tr-2-x-y). $$
En efecto, al escalar por $b$ cada marca pasa al extremo superior derecho de su cuadrado.
La altura adicional independiente $a$ proviene de la contracción por $p$.
Esta descomposición se justificó en [la construcción transversal ponderada](RECTA_LIBRE_TRANSVERSAL.md).
La masa total inicial vale $N=a+trb$.
Cada caja admite un múltiplo de $P$ en $[Y,N-Z]=[Y,Y+X]$.
En efecto, $Y,X$ son múltiplos de $b$ y $X\ge(t-1)b$.
Además $Y\le(t-1)rb\le rP$, y el múltiplo elegido alcanza hasta $rP$.
Por tanto, la proyección $YZ$ cabe en la escalera con $r$ partes $P$ y una final $a$.
Ésta es la contracción del primer punto incompleto, pues sus $r$ exteriores tienen $t$ fondos.
Si no hay puntos incompletos, la propia semilla entrega el resultado.

**Inserciones.** Procesemos primero los puntos iniciales de cada rayo incompleto.
Procesemos después todos los segundos puntos, continuando por profundidad creciente.
En cada profundidad intermedia dejemos al final un rayo que continúe a la profundidad siguiente.
Siempre existe por definición de profundidad intermedia.

Sea $q$ de profundidad $j$ el próximo punto.
Su rayo aporta a la contracción el grupo de $p$ y los $j-1$ anteriores propios.
Los otros $r$ grupos contienen cada uno un punto de cada rayo completo.
Además, cada punto incompleto previo de otro rayo aparece en exactamente uno de esos grupos.
Dos de esos previos nunca comparten un grupo, por la hipótesis sobre exteriores que contienen $q$.
Por tanto, el multiconjunto consta de $r$ partes iniciales y una distinguida final.
La distinguida pesa $a+\sum_{h<j}w_h$.
Las otras partes pesan $P$ o $P+u$, una parte aumentada por cada peso previo ajeno $u$.

En dos pasos de igual profundidad, los dos rayos propios excluyen exactamente los mismos pesos anteriores.
Así se añade solamente el peso del último punto incorporado a una parte antes igual a $P$.
Al cambiar de profundidad, el último punto anterior tiene precisamente el peso común $w_j$.
Ahora el multiconjunto de pesos ajenos permanece idéntico.
Solamente aumenta la parte distinguida, precisamente en $w_j$.
Las masas coincidentes de distintas clases se asignan a los bloques reales por cualquier biyección.
Por inducción, cada fila posterior se ordena aumentando una sola parte de la fila previa.
Cada corte interno se conserva o aumenta exactamente en el espesor insertado.
En consecuencia, la proyección queda contenida en cada nueva escalera.
El [pegado por contracción y eliminación](../raiz/MARCAS.md) conserva pureza y calcula el polinomio. $\square$

**Control.** El [constructor](capas_transversales.py) usa las ecuaciones de los bloques sobre cuerpos primos.
Revisa las parejas, las contracciones reales, las ventanas y todo el polinomio final.
Ensayó 185 matroides, incluyendo 147 con al menos dos rayos incompletos multipunto.
Los 540 pesos terminales fueron independientes. Se confrontaron 881.883.664 monomios mediante sus coeficientes.
[Registro](capas_transversales.log)

## Rayos individuales con triples entre los puntos añadidos

Supongamos ahora que todos los rayos incompletos sean individuales y haya hasta $r+1$.
Demos a todos un peso común $c$, independiente de $a$ y $b$.
Podemos permitir tres puntos incompletos por exterior.
La misma conclusión de pureza sigue valiendo.

**Prueba.** La semilla y la primera escalera son idénticas.
Supongamos ya insertados $U$ puntos incompletos, con $U\le r$.
Para cada candidato $q$ contemos las exteriores con exactamente dos de esos puntos.
Denotemos esa cantidad por $z(q)$.
Mientras $q$ espera, este conteo nunca disminuye.
En efecto, una tercera inserción sobre esa exterior daría cuatro incompletos al incluir $q$.
Elijamos siempre un candidato de conteo mínimo.
Los valores elegidos forman una sucesión no decreciente.

Las $r$ partes exteriores tienen masas $P+c\ell$ con cargas $\ell=0,1,2$.
Hay $z=z(q)$ cargas dos. Sus multiplicidades quedan determinadas por $z$ y $U$.
Ordenemos las cargas como $(2,0)^z$, después $U-2z$ unos y después $r-U$ ceros.
La parte de peso $a$ sigue última.
La suma de las primeras $j$ cargas es
$$ L_j(U,z)=\min(j,U)+\mathbf 1_{j\ \mathrm{impar},\ j<2z}. $$
Al pasar de una fila a la siguiente, $U$ aumenta uno y $z$ nunca disminuye.
Cada $L_j$ aumenta entonces cero o uno.
Los dos términos sólo podrían aumentar juntos con $j>U$ y $j<2z'\le U+1$.
Esos requisitos son incompatibles.
Todos los cortes quedan en sus ventanas de ancho $c$.
La inserción sucesiva concluye la prueba. $\square$

El [segundo control](singletones_transversales.py) reconstruyó 104 espacios, 94 con triples reales entre incompletos.
Contrastó 66.009.559 monomios a través de sus polinomios. [Registro](singletones_transversales.log)

La [auditoría independiente](../local/rev_capas_td.py) utilizó una búsqueda propia de matrices simétricas.
Generó 140 espacios genuinos y contrastó la contención, la pureza y el volumen.
Verificó 58.114 ventanas y 7.752.766 monomios. [Registro](../local/rev_capas_td.log)
