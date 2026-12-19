# Insertar un punto de peso libre por dos ejes

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Problema

Sea $N$ simple de rango tres con pesos enteros positivos. Apartamos un punto $f$ de peso $w$. Sean $Q=N\setminus f$ y $D$ la masa de $Q$. Usamos $H_Q$ para la serie del vector $h$ del dual de la expansión de $Q$, con valor cero si $Q$ tiene rango inferior a tres. Suponemos conocido un ideal de orden $G\subset\mathbb N^3$ de serie $H_Q$ puro de grado $D-3$, o el vacío en el último caso. Escribimos $x,y,z$ para las tres coordenadas de exponentes y $t$ para la variable de serie. Ponemos $[a]=1+\cdots+t^{a-1}$ para $a>0$ y $[0]=0$.

Los rayos de $f$ son las rectas por $f$ sin ese punto. Ordenemos sus masas como $d_1,\ldots,d_m$ y usemos $s_i=d_1+\cdots+d_i$, con $s_0=0$. Por la [identidad de inserción y la escalera de rango dos](../../RESULTADO.md), la serie buscada es
$$
 H_N=t^w H_Q+[w]\sum_{i=1}^m t^{s_{i-1}}[d_i][D-s_i]. \tag{1}
$$
El primer término cuenta por soportes que evitan $f$ y el segundo por los que lo usan. No hay restricciones en las longitudes de las rectas ni en los pesos. La dificultad es conseguir a la vez el cierre por divisores y la pureza.

En el método por un eje se pide que la proyección de $G$ quepa en la escalera de los $d_i$. Aquí dividiremos cada altura de la escalera en dos partes variables. Los [caminos de muescas](../../avances-2026-11-29/inflado/RESULTADO.md) estudian el aumento de peso de un punto presente en una pila fina. La [inserción tropical](../../avances-2026-11-29/general/RESULTADO.md) usa una partición monótona, la imagen de todo el ideal y la cara de una recta tropical. Nuestro criterio de inserción de un punto nuevo usa dos pruebas de pertenencia por rayo sobre un ideal arbitrario. Se construye el resultado directamente para cualquier $w$, sin repetir la operación de una unidad.

## 2. Criterio de los rectángulos

**Teorema.** Supongamos que existen dos sucesiones de enteros no negativos $r_i,q_i$, ambas no crecientes, con
$$
 r_i+q_i=D-s_i .
$$
Para cada $i$ pedimos
$$
 (r_i,s_{i-1},q_i)\notin G,\qquad
 (r_i-1,s_i-1,q_i-1)\in G\quad\text{si }r_iq_i>0. \tag{2}
$$
Entonces el vector $h$ del dual de la expansión de $N$ es una O-sucesión pura para **todo peso** $w$ de $f$, con el mismo orden de rayos y los mismos $r_i,q_i$.

En el caso $q_i=0$ para todo $i$ se recupera la proyección a un eje. La segunda prueba de (2) deja de hacer falta. Para $i=m$ siempre se pide $(0,s_{m-1},0)\notin G$. Cuando las dos partes son positivas, el punto de la segunda prueba tiene grado $D-3$ y es forzosamente maximal.

### Construcción

Extendemos $r_i,q_i$ a funciones $r(y),q(y)$ constantes en $s_{i-1}\le y<s_i$ y cero en $y\ge D$. Fijado $y$, escribimos $r=r(y)$ y $q=q(y)$. Sea $G_y$ la sección en $(x,z)$. Por (2) satisface
$$
 [0,r)\times[0,q)\subseteq G_y
 \subseteq\{x<r\}\cup\{z<q\}. \tag{3}
$$
En efecto, para lo primero basta la pertenencia en la última altura de la banda. Para lo segundo se usa la ausencia en la primera. La equivalencia entre (2) y (3) es inmediata por los extremos. Se admiten rectángulos vacíos.

Tomemos la parte de $G$ con $x<r(y)$. La trasladamos en $w$ por el eje $z$ y añadimos todos los puntos con $x<r(y)$ y $0\le z<w$. Llamamos $A$ al resultado. Simétricamente tomamos la parte de $G$ con $z<q(y)$, la trasladamos en $w$ por el eje $x$ y añadimos todos los puntos con $z<q(y)$ y $0\le x<w$. Sea $B$ este resultado. Usamos el ideal $A\cup B$.

### Cierre y serie

Las dos partes originales son ideales de orden porque $r,q$ no crecen con $y$. Las losas añadidas rellenan todo lo que se necesita por debajo de cada traslado, incluso si algunas columnas originales eran vacías. Así $A$ y $B$ son ideales de orden.

En la sección $y$, las dos partes originales cubren $G_y$ y su intersección es exactamente el rectángulo de (3). Tras los traslados y las losas, la intersección sigue siendo ese mismo rectángulo. En efecto $A_y$ contiene $[0,r)\times[0,q+w)$ y $B_y$ contiene $[0,r+w)\times[0,q)$. Las cotas $x<r$ y $z<q$ en la respectiva parte no han cambiado. Por inclusión y exclusión, la serie en $x,z$ de la unión en esta sección es
$$
 \begin{aligned}
 t^w\big(H_{G_y}+[r][q]\big)+[w]([r]+[q])-[r][q]
  &= t^w H_{G_y}+[w]\big([r]+[q]-(1-t)[r][q]\big)\\
  &= t^w H_{G_y}+[w][r+q].
 \end{aligned}
$$
Al multiplicar por $t^y$ y sumar resulta (1).

### Pureza

Todo punto de $A$ o de $B$ tiene grado a lo sumo $D+w-3$. Para las partes trasladadas esto se deduce del grado anterior. Para una losa en la banda $i$ la suma de las tres anchuras es a lo sumo $r_i+q_i+s_i+w=D+w$.

Sea $(x,y,z)\in A$ en la banda $i$. Si $z<q_i+w$, está dominado por
$$
 (r_i-1,s_i-1,q_i+w-1)\in A.
$$
Es el vértice del rectángulo extendido en la última sección de esa banda. Tiene grado $D+w-3$. Funciona también para $q_i=0$.

Si $z\ge q_i+w$, el punto proviene de $(x,y,z-w)\in G$. Tomamos un maximal $(a,b,c)$ de $G$ que lo domina. Como $c\ge q_i\ge q(b)$, la segunda inclusión de (3) obliga a $a<r(b)$. Por tanto $(a,b,c+w)\in A$ domina el punto original y tiene grado $D+w-3$. El mismo argumento intercambiando $x,z$ y $r,q$ se aplica a $B$. Esto prueba la pureza y el teorema. $\square$

## 3. Decidir el criterio en una lista de maximales

**Lista compacta del resultado.** La prueba de pureza da la lista compacta siguiente. Cada maximal $(x,y,z)$ de $G$ da $(x,y,z+w)$ si $x<r(y)$ y $(x+w,y,z)$ si $z<q(y)$. Si se cumplen ambas desigualdades, ese maximal es justamente el vértice del rectángulo en la última sección de su banda. En cada banda no final con una parte cero se añade el vértice de su losa. Se obtienen exactamente $L+m-1$ maximales distintos si había $L$ antiguos. Cada banda no final aporta un maximal adicional, por doble traslado o por losa. Las dos partes se intersecan solo en grados a lo sumo $D-3$. Véase la [revisión, ronda 2](REVISION_INSERCION_DOS_EJES.md).

Si $G$ tiene $L$ maximales, para cada valor $s$ de suma acumulada de masas basta considerar a lo sumo $L+2$ pares $(r,q)$. En los ejes se admiten los extremos de $r+q=D-s$. Fuera de los ejes se toman $(x+1,z+1)$ para cada maximal $(x,y,z)$ con $y=s-1$. Se filtra luego la primera condición de (2).

Para un orden de rayos fijo formamos un nivel por cada $s_i$ y se conservan los pares que pueden alcanzarse desde un par del nivel anterior mayor o igual en ambas coordenadas. En el primer nivel solo se comprueba (2). Si el último nivel es no vacío, el retroceso da las dos sucesiones. Para un orden libre tomamos un nivel por subconjunto de rayos ya usados. Al añadir uno probamos la ausencia con la suma anterior y la pertenencia con la nueva. La información del último par basta para continuar. Se pueden probar también las seis permutaciones de ejes.

La tabla para orden libre usa $O(2^m m(L+2)^2)$ comparaciones de coordenadas, generando candidatos de nuevo por cada paso si es preciso. Los enteros se manejan con un número de bits lineal en el de la masa total escrita en binario. No hace falta construir las secciones una por una. Esta decisión es para un $G$ dado.

## 4. Dos ejemplos a mano

En $Q$ tomamos dos ternas disjuntas, sin más rectas de tres o más puntos, y todos los pesos uno. Al agregar $f$ prolongamos ambas ternas a rectas de cuatro puntos. Los puntos restantes de $Q$ son libres. En cada uno de los ejemplos, el vector de $Q$ se obtiene del simplex de grado $D-3$ quitando dos puntos del último grado, uno por cada terna, por la [fórmula de las rectas](../../continuacion-ponderada/geometry/SEMILINEAL.md). Cualquier elección de los dos huecos da un ideal puro, porque todo punto del grado anterior tiene tres extensiones inmediatas distintas.

**El certificado de partida importa.** Con seis puntos de $Q$ y huecos $(1,1,1),(2,1,0)$ queda la serie de coeficientes $(1,3,6,8)$. Los dos rayos miden tres. Para el último se pide la ausencia del cubo de una variable, pero los tres cubos siguen presentes. Ninguna permutación de ejes permite usar el teorema para ese $G$.

**Los dos ejes pueden ser necesarios para el mismo $G$.** Con siete puntos de $Q$ quitamos los monomios de exponentes $(2,0,2),(0,3,1)$. La serie del ideal tiene coeficientes $(1,3,6,10,13)$. En toda proyección a dos coordenadas hay al menos cuatro monomios de grado cuatro. En efecto, de los cinco que podría haber, una sola de las dos ausencias como máximo tiene coordenada omitida cero. La serie de la contracción por $f$ tiene en ese grado solo tres monomios, como se ve en $[3][4]+t^3[3][1]$. Ninguna de las tres proyecciones cabe en una pared con esa serie.

Con el orden $3,3,1$ de los rayos tomamos
$$
 (r_i,q_i)=(2,2),(0,1),(0,0).
$$
Los primeros dos puntos cuya ausencia se pide son los dos huecos y el tercero es $(0,6,0)$, de grado excesivo. La única pertenencia pedida es $(1,2,1)\in G$. Esto prueba la inserción por dos ejes con todo peso entero positivo de $f$.

En este ejemplo tampoco hay pila real con $f$ último, cualquiera sea el orden de los otros puntos. En la palabra final cada bloque de masa tres que empieza tras una masa $a$ impide un corte previo de valor $a+1$, porque la ventana tiene ancho uno. Los dos valores prohibidos son distintos y están entre uno y cinco. La palabra penúltima tiene seis letras y a lo sumo una pareja. Omite a lo sumo un valor entero entre cero y seis. Esto hace imposible la transición. El argumento se refiere a ese último punto, no excluye otros órdenes ni otras construcciones.
