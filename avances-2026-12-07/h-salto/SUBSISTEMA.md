# Insertar un subsistema ponderado. Iteración por capas

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** Sea S un sistema de Steiner de pares con bloques de longitud $q+1$. Tomá una cadena de subconjuntos
$$S_0\subsetneq S_1\subsetneq\cdots\subsetneq S_d=S$$
cerrados por rectas. Esto significa que toda recta que contiene dos de sus puntos está incluida por completo. Dentro de $S_0$ se puede tomar una restricción T y descartar los demás puntos de $S_0$. Admitimos pesos arbitrarios en T si allí se cumple la Conjetura A literal. También sirve cualquier T no vacío de rango a lo sumo dos con pesos arbitrarios. En cada diferencia $S_i\setminus S_{i-1}$ se permite un peso común positivo independiente de los demás. Para la expansión del matroide de rango tres resultante vale Stanley.

En particular, se admiten todos los pesos en un plano de Fano contenido en un sistema triple de Steiner, con un peso común arbitrario fuera del plano. En los espacios binarios se puede prolongar la cadena por subespacios de dimensión creciente. Se toma siempre el matroide de rango tres de los puntos y las rectas. Otros núcleos admisibles son los de [hasta cinco puntos fuera de una recta](../RESULTADO.md) y los de [posición general exterior y peso exterior constante](../iguales/RESULTADO.md). Más abajo debilitamos el requisito sobre T.

## 1. Una cara para seguir pegando

Para una lista ordenada de pesos positivos $c_1,\ldots,c_m$ de masa M, la escalera tiene columnas de altura
$$f(j)=M-C_i\quad(C_{i-1}\le j<C_i),\qquad C_i=\sum_{h=1}^i c_h.$$
Se incluye el último tramo de altura cero. Para $m\ge2$ es un ideal puro de grado $M-2$ con la serie del dual de rango original dos con esas clases paralelas. Lo llamamos escalera de puntos cuando las entradas son los pesos individuales de todos los puntos de una simplificación, en cierto orden.

Pedimos que un ideal puro de Stanley de T tenga proyección sobre $z,y$ contenida en una escalera de puntos J, con z como índice. Esto vale siempre que haya una pila de la Conjetura A literal. En el orden de borrado, el piso de espesor $c_i$ tiene masa restante $M-C_i$, por lo que su extensión en y es a lo sumo esa cantidad. Se completa la lista con la recta final en cualquier orden. Si el rango es menor que tres se toma el ideal tridimensional vacío. Para una restricción unipuntual J es vacía también.

## 2. Pegado de dos ideales

Sea N la unión disjunta de T y Q, de masas A y W respectivamente. Suponemos que Q tiene rango tres, que ninguna recta de dos puntos de T encuentra Q y que, desde cualquier punto de T, los rayos sobre Q tienen el mismo multiconjunto de masas. Sea E la escalera de esas masas en cierto orden, con x como índice. Sean $G_T,G_Q$ ideales puros con las series de Stanley de las dos restricciones, con la convención anterior en rango bajo. Pedimos
$$\operatorname{pr}_{zy}G_T\subseteq J,\qquad \operatorname{pr}_{xy}G_Q\subseteq E.$$
Escribí f y g para las alturas de E y J. Construimos el conjunto
$$
(G_Q+A e_z)\ \cup\ (G_T+W e_x)\
\cup\ \{(x,y,z):0\le x<W,\ 0\le z<A,\ 0\le y<f(x)+g(z)\}.
\tag{1}
$$

**Cierre.** La región central es decreciente en las tres coordenadas. Al cruzar hacia ella desde $G_Q$ se usa la cota $y<f(x)$. Desde $G_T$ se usa $y<g(z)$. Las proyecciones garantizan también $x<W$ en la primera pieza y $z<A$ en la segunda.

**Pureza.** Las dos piezas trasladadas ya tienen grado final $A+W-3$. En la región central, un maximal debe estar arriba de su columna y en los dos extremos derechos de sus tramos constantes. En esos extremos $x+f(x)=W-1$ y $z+g(z)=A-1$, incluso para un tramo final de altura cero. Por tanto $x+z+f(x)+g(z)-1=A+W-3$. Esto prueba la pureza.

**Serie.** Usamos u como variable y $[m]=1+\cdots+u^{m-1}$. Sean $a_i$ las entradas de J, $P_i$ su suma inicial hasta i inclusive, $U_i=A-P_i$. Por cada z del tramo i la columna central se descompone en el rectángulo de lados $W,U_i$ y la escalera E desplazada en y por $U_i$. La serie total de (1) es
$$
u^A H_Q+u^W H_T+
\sum_i u^{P_{i-1}}[a_i]\left([W][U_i]+u^{U_i}H_E\right).\tag{2}
$$
Aquí $[0]=0$ y $H_T=0$ si T no genera rango tres.

Para comparar, borrá las clases de T en ese orden. En la contracción de la clase i, se pueden ordenar primero los rayos sobre Q y después los rayos sobre los puntos restantes de T. No se mezclan por hipótesis. La escalera se parte en el mismo rectángulo y la misma copia trasladada de E, más la escalera de los rayos internos desplazada en x por W. Para los rayos internos se toma serie cero si no generan rango dos. Al sumar sus aportes mediante borrado y contracción sobre T se obtiene exactamente $u^W H_T$. Esta identidad también se deduce clasificando los conjuntos generadores de T por su primera clase presente, mediante la [fórmula de generación](ASINTOTICO.md). El término sin clase presente en N es $u^A H_Q$. Así (2) da la serie pedida.

**Iteración.** Si además $\operatorname{pr}_{zy}G_Q$ cabe en una escalera de puntos de Q, la proyección sobre $z,y$ de (1) cabe en la escalera de puntos de T seguida por la de Q. Para $z<A$ la altura admitida es $W+g(z)$ y para $z\ge A$ se usa la hipótesis adicional. En el siguiente paso T puede ser el conjunto ya construido, aunque sólo conozcamos este ideal y su cara.

## 3. Cada capa de Steiner proporciona las dos caras

En un paso sea B el subconjunto cerrado anterior completo, incluyendo los puntos descartados. Sea $Q=S_i\setminus B$. Cada punto de B ve Q en clases de tamaño q, y ninguna recta por dos puntos de B llega a Q. Para $q=1$ todo el diseño es uniforme y se puede borrar en cualquier orden hasta dejar dos puntos. Supongamos $q\ge2$.

Si B contiene por lo menos dos puntos, contiene una recta de $q+1$ puntos. Desde cualquier punto exterior, las rectas a los puntos de esa recta son distintas y cada una contiene al menos $q-1$ puntos exteriores adicionales. Así $|Q|\ge1+(q+1)(q-1)=q^2>q+1$. Si B sólo tiene un punto y $S_i$ es de rango tres, se tiene $|Q|\ge q(q+1)>q+1$. En ambos casos Q tiene rango tres. Si al principio aparece un conjunto de rango menor, se lo incorpora al núcleo inicial de rango a lo sumo dos, con sus pesos prescritos.

Trabajamos primero con peso uno en Q. Todas sus rectas tienen tamaño q o $q+1$. Por el mismo [argumento de la recta completa](STEINER.md#2-pesos-en-una-recta-completa), D′ con una cadena extrema proporciona un ideal $G_Q$ cuya proyección sobre $x,y$ cabe en la escalera E de clases q. Al elegir los ejes se pone el índice de los pisos en x. En efecto, con $k=|Q|-K$ para K máximo, la primera cadena asegura un extremo de tamaño al menos $q-1$ en todos los pisos. Para $q=2$ basta positividad. El siguiente múltiplo de q desde el piso s tiene exceso a lo sumo $q-1$ y es un corte propio porque $s\le k\le |Q|-q$.

La proyección en $z,y$ cabe automáticamente en la escalera de puntos de Q porque $y+z\le |Q|-3$ y las clases son unitarias. Se dilata por el peso de la capa. Las dos inclusiones se conservan al sustituir las celdas por bloques. El apartado 2 completa la inducción. $\square$

La hipótesis sobre el núcleo puede reemplazarse por la sola condición del apartado 1. Por ejemplo, basta un ideal de Stanley cuando todos sus pesos son uno o dos. En ese caso $z+y\le A-3$ garantiza la inclusión para cualquier orden, pues $P_i-z\le2$ en el tramo i. El mismo argumento funciona tras dilatar esos dos pesos por un factor entero común.

## 4. Control y perfiles variables

La [revisión de otra instancia](REVISION_SUBSISTEMA.md) obtiene la serie por soporte generador. También permite variar el perfil de los rayos al cambiar de punto de T. En esa generalización, para el tramo i de z se usa la altura $f_i(x)+U_i$ y se compara con el tramo siguiente. Si Q tiene rango dos se toma $G_Q$ vacío. Si todos sus puntos están en una sola clase vista desde un centro, su escalera tiene altura idénticamente cero. La prueba por soportes sigue siendo válida porque ese centro solo, junto con Q, tampoco genera. La comprobación de pureza en altura cero se aplica igual.

El [control por enumeración](control_subsistema.py) reconstruye el núcleo con búsqueda de pilas y usa [el verificador de incidencias](control_arco.py) para comparar la serie y controlar todos los divisores y sucesores. Ensaya cadenas en los sistemas triples binarios, restricciones del plano afín de orden tres dentro del espacio afín de dimensión tres y recortes binarios con perfiles distintos. Los **57 pegados** pasan, con **745.713 monomios**. Incluyen 21 con perfiles distintos y seis con capa de rango dos. En los perfiles variables se ensayó la condición local entre tramos, sin cambios de orden en x. Los ejemplos no agotan los parámetros.

El comando se ejecuta desde `$R` con un proceso y un tope interno de 65 segundos.

```sh
python3 ~/skills-compartidos/compartido/cola.py --gb 1 --nombre stanley-subcapas -- python3 avances-2026-12-07/h-salto/control_subsistema.py
```
