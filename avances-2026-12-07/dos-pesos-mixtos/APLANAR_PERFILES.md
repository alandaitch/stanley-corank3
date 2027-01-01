# Aplanar perfiles por mayoración y cubrimiento de intervalos

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Redondear de un solo lado

El perfil de una lista real $x$ de longitud $m$ es la sucesión de sumas de prefijos,
incluidos cero y el total.
Sean $U$ y $V$ los perfiles de $x$ en orden no creciente y no decreciente, respectivamente.
Una lista $b$ está mayorada por $x$ si tienen la misma longitud y suma
y la suma de sus $j$ mayores entradas es a lo sumo $U_j$ para todo $j$.
En particular, su perfil $B$ cumple $V\le B\le U$.
Escriba $D$ para una cota de la amplitud de $x$.

El siguiente lema es el caso de avance no negativo del §1 de
[Redondeo de permutaciones](REDONDEO_DE_PERMUTACIONES.md).
Se incluye la prueba para usar la misma compresión en el paso fraccionario del §2.
La referencia permite una traslación arbitraria de la banda que contenga el cero.

**Lema candidato APLEX1.** Existe una permutación de $x$ con perfil $P$ tal que
$$
                             B\le P\le B+D .
$$
Por negación se puede obtener también un perfil entre $B-D$ y $B$.

**Prueba.** Ordene los valores activos, inicialmente las entradas de $x$.
Cada activo representa un intervalo de posiciones de la lista original ordenada.
Los intervalos están ordenados y disjuntos, con posibles espacios. Se conserva disponible
la entrada original mínima de cada intervalo como su representante real.
El valor activo está entre el mínimo y el máximo de ese intervalo.
Al comienzo los intervalos son unitarios.

Mantenga la mayoración de las entradas pendientes de $b$ por los activos.
Sea $u$ la primera entrada pendiente.
Si coincide con un activo, elimínelo y escriba su representante.
En otro caso, tome dos activos adyacentes $p>u>q$ en orden decreciente.
Sustitúyalos por $p+q-u$, fusione los dos intervalos y escriba el representante de $p$.
El representante de $q$ queda en la unión.

Para verificar la mayoración, suponga que $p$ ocupa el puesto $i$ desde el mayor.
Para $j<i$ las $j$ mayores entradas activas no cambian.
Para $j\ge i$ la nueva suma de las $j$ mayores es la antigua de las $j+1$ mayores
menos $u$. Esta domina cualquier suma de $j$ pendientes después de retirar $u$.
El mismo argumento vale al retirar una coincidencia en el puesto $i$.
Los totales se mantienen iguales en ambos procedimientos.
Los activos conservan su orden pues el nuevo valor está entre $q$ y $p$.

En todo momento la suma escrita menos la consumida de $b$ es la suma actual
de las diferencias entre los activos y sus representantes.
Estas diferencias son no negativas y su suma no supera $D$ porque los intervalos
originales aún representados están separados en la lista ordenada.
Si ya se eliminaron intervalos, al fusionar se incluye en el intervalo nuevo
el espacio que quedaba entre los dos activos. No queda allí otro representante.
Se leen todas las entradas reales exactamente una vez. $\square$

## 2. Acercarse a un extremo sin separarse demasiado de la referencia

**Lema candidato APLEX2.** Bajo las hipótesis del §1, para $c\ge0$ hay una
permutación de $x$ con perfil $F$ tal que
$$
                 \min(U,B+c)\le F\le B+2c+D .                       \tag{1}
$$
Análogamente hay una con perfil $H$ tal que
$$
                 B-2c-D\le H\le\max(V,B-c).                         \tag{2}
$$
Los máximos y mínimos de perfiles se toman en cada índice.

**Paso fraccionario.**
La lista $b$ es combinación convexa de permutaciones de $x$.
En efecto, la inducción de mayoración del §1 permite escribir $u$ y $p+q-u$
como combinación convexa de los órdenes $(p,q)$ y $(q,p)$.
Para cada permutación de la lista reducida, vuelva a desplegar el activo fusionado
en su posición y en la primera posición.
Si hubo coincidencia solo hay que reinsertar la entrada.
Esto prueba la afirmación por inducción.

Para cada permutación de la combinación, exprese sus valores por niveles.
Se empieza con el mínimo común y, por cada par consecutivo de valores distintos,
se suma su diferencia en las posiciones que alcanzan el superior.
Cada nivel es una cantidad positiva por una palabra de ceros y unos.
Multiplíquela además por el coeficiente de la permutación.
Conserve todas esas palabras por separado.

En una palabra con $k$ unos, empareje biyectivamente los ceros en los primeros $k$
lugares con los unos en los demás lugares.
Pasar un uno del lugar $s$ al cero de lugar $r$ añade al perfil la cantidad del nivel
en todos los índices $r\le j<s$.
En una palabra las parejas son disjuntas.
El conjunto de todos esos intervalos ponderados cubre cada índice $j$
con peso exactamente $U_j-B_j$ pues al ejecutar todos los cambios se llega
al orden no creciente.

Elija dentro de cada intervalo una cantidad entre cero y su peso,
de modo que la cobertura en $j$ alcance
$$
                         d_j=\min(c,U_j-B_j)
$$
y cada intervalo de cantidad positiva contenga un índice de cobertura exactamente igual a la exigida.
Para hacerlo parta de la cobertura completa.
Visite cada intervalo una vez y disminuya su cantidad hasta agotarla
o alcanzar la igualdad en un índice del intervalo.
Esa igualdad se conserva en todos los pasos posteriores.

La cobertura en cada índice $j$ es a lo sumo $2c$.
En efecto, para cada intervalo que lo cubre elija un índice de igualdad dentro de él.
Entre los elegidos a la izquierda de $j$ o en $j$, el más cercano a $j$
está en todos los intervalos de ese grupo. Su cobertura es a lo sumo $c$.
Lo mismo ocurre a la derecha.
Los grupos vacíos no aportan nada.

Al ejecutar las cantidades elegidas se obtiene una lista $y$ de perfil entre
$\min(U,B+c)$ y $B+2c$. Sigue mayorada por $x$.
En cada nivel con $k$ unos y peso $w$, las entradas de la contribución
están entre cero y $w$ y suman $kw$.
Por tanto cualquier $j$ posiciones suman a lo sumo $w\min(j,k)$ en ese nivel.
Al sumar, incluyendo la base constante, se obtiene la cota $U_j$.
Aplique APLEX1 a $y$ para obtener (1). La negación da (2). $\square$

**El factor dos.** No puede sustituirse el coeficiente de $c$ en la cota superior
de (1) por una constante menor que dos, aun dejando un sumando fijo por $D$.
Sea $k$ un entero positivo. Para $x=b$ escriba sucesivamente $2k$ copias
de cada uno de los valores $1/2,0,1,1/2$ en ese orden y tome $c=k$.
En los puestos $2k$ y $6k$ se tiene $U-B=k$.
La cota inferior fuerza todos los unos al principio y todos los ceros al final.
En los $4k$ lugares interiores quedan las copias de $1/2$.
Por tanto $F_{4k}-B_{4k}=2k$, con $D=1$ para todo $k$.

## 3. Tres listas con una referencia común

**Teorema candidato APLEX3.** Sean tres listas de longitud par $m=2q\ge2$
que mayoran a una misma lista $b$.
Supongamos que cada una tiene amplitud a lo sumo $D$.
Se pueden asignar las listas a tres puestos, y permutar dentro de cada una,
de modo que sus perfiles cumplan
$$
                   F\ge G\ge H,\qquad |G-B|\le3D .
$$
Además $F$ y $H$ satisfacen (1) y (2) para sus respectivas listas con $c=3D$.
En particular las tres distancias al perfil $B$ son a lo sumo $7D$.

**Prueba.** Si $D=0$ todas las listas coinciden. Suponga $D>0$.
Reste de las cuatro listas su media común.
Use la elección de puestos de [Ternas de listas](TERNAS_Y_LINEAS.md), TELX2.
Llamemos $U$ al perfil no creciente en el primer puesto y $V$ al no decreciente
en el último, entendiendo esos órdenes en las entradas.
Sea $P$ el perfil de la lista central con entradas no crecientes.
Así $C=P_q$ es el menor de los tres valores de la mitad en orden no creciente.
El perfil $R$ de la lista central rotada desde el punto medio satisface
$$
              V\le R\le U,\qquad |R_j|\le C\min(j,m-j)/q .
$$
Estas son las comparaciones por concavidad de TELX2.
La anchura $W=U-V$ es cóncava, vale cero en ambos extremos y cumple
$$
                       W_j\ge 2C\min(j,m-j)/q .
$$
Por tanto $|R_j|\le W_j/2$. Tenemos también $V\le B\le U$.

Si $W_q<D$, la concavidad da $W_j\le2W_q$ para todo $j$,
por comparación con el segmento desde $j$ hasta el extremo opuesto.
Tome $G=R$.

**Empalme en los dos extremos si $W_q\ge D$.**
Los índices de anchura menor que $D$ forman dos tramos
$0,\ldots,l$ y $m-r,\ldots,m$, con $l,r<q$.
Fije las primeras $l$ y últimas $r$ entradas de la lista rotada.
La suma de los valores positivos de todas esas entradas es a lo sumo $D$,
y la suma de los valores absolutos de los negativos también.
En efecto, al leer primero el extremo derecho y luego el izquierdo
se recorre una porción de la lista decreciente original, pasando por el puesto $q$.
El perfil $R$ se empalma en cero y todos sus valores allí pertenecen a $[-D/2,D/2]$.
El recorrido sube y luego baja, admitiendo tramos vacíos.

Tome por APLEX1 una permutación central de perfil $G^0$ entre $B$ y $B+D$.
Distinga todas las copias.
Imponga los dos extremos ya elegidos y mantenga en la parte intermedia todas las
entradas de la permutación de $G^0$ que no se usaron en los extremos.
Quedan huecos donde se retiraron entradas.
Llénelos con las entradas todavía disponibles.
Llamemos $Z$ al nuevo perfil.
En los extremos fijados $|Z-B|<D$ y $-2D\le Z-G^0\le D$.
En la parte intermedia lleve la cuenta de $\delta=Z-G^0$.
Solo cambia en los huecos, en no más de $D$ en valor absoluto.
Si $\delta\ge0$, escriba la menor entrada aún disponible.
Si $\delta<0$, escriba la mayor.

En cada tramo consecutivo con $\delta>0$ se empieza a lo sumo en $D$.
Mientras se agreguen valores no positivos, $\delta$ puede aumentar en total
a lo sumo $D$ por los valores negativos retirados.
Si se agrega un positivo desde $\delta>0$, ya no quedan valores no positivos.
Desde ese paso hasta el extremo final la caída neta tampoco puede superar $D$
por los valores positivos retirados. Como $\delta$ termina a lo sumo en $D$,
queda $\delta\le2D$ durante todo el tramo.
Para $\delta<0$ se empieza por lo menos en $-2D$.
Mientras se agreguen valores no negativos solo se puede perder $D$,
y una vez que se elige un negativo desde $\delta<0$
solo se puede recuperar $D$ hasta el final, donde $\delta\ge-2D$.
De aquí $-3D\le\delta\le2D$, usando en ambos argumentos que los valores
retirados de los huecos forman un subconjunto de los dos extremos fijados.
Se concluye $|Z-B|\le3D$ en todo el recorrido.

**Reparar las comparaciones.**
En una componente de índices consecutivos con $Z_j>U_j$ hay algún índice
en que la entrada $j$ supera a la siguiente.
En caso contrario $Z$ sería convexo sobre la componente con los dos índices vecinos,
y no podría exceder al perfil cóncavo $U$ entre esos dos vecinos.
Intercambie esas entradas. Solo baja $Z_j$, en a lo sumo $D$.
En ese índice $W_j\ge D$, así que no pasa debajo de $V_j$.
Tampoco sale de la banda de radio $3D$ en torno a $B$ pues $U_j\ge B_j$.
El argumento inverso repara las componentes con $Z_j<V_j$.
Los extremos fijados siguen sin violaciones.
La suma de distancias a los intervalos $[V_j,U_j]$ disminuye estrictamente
y solo hay un número finito de permutaciones.
Esto produce $G$ en la banda y entre $V$ y $U$.

En ambos casos de la prueba aplique APLEX2 a la primera y última lista con $c=3D$.
Los perfiles obtenidos dominan a $G$ por arriba y por abajo, respectivamente.
Restaure la media común. $\square$

## 4. Aplicación independiente del tamaño y el número de capas

**Teorema candidato APLEX4.**
En [Ternas de listas y cadenas de rectas](TERNAS_Y_LINEAS.md), TELX1,
conserve todas las condiciones geométricas del §1.
Para obtener una O-sucesión pura basta que el mínimo global $M$
y la amplitud global $\Delta$ de los pesos enteros positivos cumplan
$$
                              M\ge30\Delta .                        \tag{3}
$$
En particular basta una razón entre el mayor y el menor de a lo sumo $31/30$.
Se admite cualquier longitud de las rectas y cualquier cantidad de capas.
Para una única capa basta $M\ge10\Delta$.

**La referencia en las filas de los centros.**
Ponga $D=2\Delta$. Todas las masas de parejas están entre $2M$ y $2M+D$.
En la primera fila de la parte inicial $T$ use la lista baja especial de
[Cota uniforme](COTA_UNIFORME_DE_DUPLICACIONES.md), §2.
Sus §§2–3 dan todas las inserciones exteriores hasta esa fila,
pues antes de entrar en $T$ solo importan su primer punto y sus emparejamientos.
La condición (3) implica las cotas usadas allí.

Sea $b$ la lista obtenida al sustituir cada pareja en esa primera fila
por la media de las masas de parejas de su propia capa.
Cada capa consta de un número par de parejas y las inserciones se hacen en el medio.
Por tanto la lista $b$ es un palíndromo de longitud par $m$.
Toda lista exterior de cualquier centro de $T$ mayora a $b$,
pues en cada capa se usa un emparejamiento perfecto y se puede promediar
sobre las permutaciones de las parejas en sus posiciones.
La primera fila tiene perfil entre $B-3\Delta$ y $B$ por CUDX1.

**Reemplazar los órdenes de TELX1.**
Conserve la división en bloques, la primera preparatoria,
los grupos de tres centros y las colas de [TELX1](TERNAS_Y_LINEAS.md), §§5–6.
Ordene las ternas de listas por APLEX3 con referencia $b$.
Para cualquier otro uso de una lista de mayor a menor emplee (1) con $c=3D$.
Para una de menor a mayor emplee (2) con el mismo parámetro.
La primera fila de $T$ permanece como se indicó antes.

Todos los perfiles $X$ están entre $B-7D$ y $B+7D$.
Los que sustituyen un orden de mayor a menor están por encima de $B$,
los del sentido contrario por debajo, siempre con igualdad permitida.
La reflexión de una palabra invierte estas dos propiedades
y conserva la cota de distancia porque $b$ es palindrómica.
Así se conservan todas las comparaciones por orden en §6 de TELX1,
incluso al reflejar.
Dentro de una terna se usa directamente $F\ge G\ge H$.

Para dos perfiles cualesquiera se cumple
$$
 |X_j-Y_j|\le14D,\qquad
 2M-14D\le X_{j+1}-Y_j\le 2M+15D
$$
cuando los índices existen.
La primera cota no supera el peso de ningún centro.
La diferencia de la segunda comparación está entre $M+\Delta$ y $3M$,
por (3). Cada pareja pesa estrictamente más que cada centro.
Esto da las cotas que se usan en TELX1, §3.

**Las dos comparaciones que usaban el orden de las masas.**
Las listas que sustituyen el orden no creciente conservan la primera masa máxima.
Las que sustituyen el no decreciente conservan la última masa máxima.
Se ve aplicando (1) o (2) al índice $1$ o $m-1$ pues en esos índices
la distancia del extremo a $B$ no supera $D$.
Sea $h_m$ la última masa de $H$.
Como $H_j\le G_j$, tenemos $H_{j+1}-G_j\le h_m$.
Es la cota superior para la tercera fila ordinaria de TELX1.

En el regreso de una tercera fila que continúa una esquina, se pide
$K_{j+1}-H_j\ge h_m$ para la primera fila $K$ del grupo siguiente.
Si ambos cortes coinciden con los de los órdenes monótonos, se aplica
la concavidad de TELX1, §5. La máxima de $K$ alcanza a $h_m$
por el orden inicial de los grupos.
Si alguno de los cortes cambió, su distancia a $B$ en el sentido favorable
es por lo menos $3D$ por (1) o (2). El otro corte también se aparta de $B$
en el sentido favorable o coincide con él. Por tanto
$$
                K_{j+1}-H_j\ge b_{j+1}+3D\ge h_m.
$$
Las comparaciones de las secciones, sus series y la pureza se siguen ahora
de TELX1, §§3–6.

**Una capa.** En este caso $b$ es constante.
En la prueba de APLEX3 se puede llevar $R$ a la banda $[B-D,B+D]$
directamente. Tras centrar, tome un máximo local superior a $D$
que comienza con un paso positivo y al que sigue un paso no positivo.
Intercambie esos pasos. Solo baja ese máximo, queda positivo y no se cruza $V$.
Use el paso opuesto en un mínimo inferior a $-D$.
La suma de distancias a la banda disminuye y el proceso es finito.
Si un máximo se repite consecutivamente se usa su primera posición.
Para el perfil superior en orden decreciente haga lo mismo con máximos
superiores a $2D$, y por simetría para el inferior.
Cada valor modificado queda al menos a distancia $D$ de la media acumulada
en la dirección favorable. Las comparaciones con el perfil central subsisten.
La primera preparatoria de CUDX1 tiene error a lo sumo $2\Delta$ sin capas interiores.
Todas las distancias a $B$ son así a lo sumo $2D$.
Las dos cotas anteriores usan ahora $4D$ y $5D$ en lugar de $14D$ y $15D$,
y la comparación del regreso requiere solo un margen de $D$.
Basta $M\ge5D=10\Delta$. $\square$

## 5. Controles

El [programa](aplanar_perfiles.py) usa las rutinas de TELX1 para la geometría
y la comparación de los numeradores, y el orden por capas de CUDX1 para llegar al primer centro.
En APLEX2 agrupa las palabras de cada nivel por las frecuencias de sus unos
dentro de cada grupo de posiciones promediadas.
En ese nivel traslada la masa de las posiciones posteriores a las primeras $k$
para llenar la capacidad disponible en ellas.
La cota por nivel del §2 vale sin desplegar las permutaciones.

Se comprobaron los cuatro ejemplos del factor dos para $k=1,4,7,12$
y 300 ternas de listas. En las ternas se usaron 257 huecos y 11 intercambios de reparación.
En 27 geometrías con una a tres capas y en la frontera de (3) o de la cota de una capa
se controlaron 40 308 inclusiones y 40 983 maximales, con 124 continuaciones de esquina
y 12 reflexiones. Nueve de esas geometrías ponderadas no cumplen la cota de TELX1.
Los ensayos del [registro](aplanar_perfiles.log) no intervienen en las demostraciones.
