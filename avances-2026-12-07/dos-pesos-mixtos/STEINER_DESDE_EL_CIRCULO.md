# Dos puntos completan el círculo en un sistema de Steiner

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. La familia

Sea $m=6h+1$, con $h$ entero positivo. En los residuos módulo $m$ tome las ternas
de puntos distintos de suma cero. Las parejas ordinarias son
$\{x,-2x\}$, una por cada $x\ne0$.
En efecto, un par determina el tercer residuo. Hay repetición exactamente en
esas parejas y sus dos órdenes no pueden darse porque $3x\ne0$.

Descomponga esas parejas en dos emparejamientos perfectos $P,Q$ de los residuos no nulos,
cuando sea posible. Agregue dos puntos $p,q$, cada uno con las ternas de su
emparejamiento, y la terna $\{p,q,0\}$.
Cada par de puntos está entonces en una única terna.
Tomemos esas ternas como rectas de la simplificación de rango tres.

Usamos pesos enteros positivos $w_x$ como multiplicidades en el dual.
Buscamos un ideal de orden puro que dé la serie de los independientes
del dual de la expansión. Escribimos $w(B)=\sum_{x\in B}w_x$.
Los pesos de $0,p,q$ serán siempre libres.

**Teorema candidato STMCX1.**
Basta la siguiente condición de cortes en los dos emparejamientos por separado.
Para $P$ use $\sigma=1$ y para $Q$ use $\sigma=-1$.
Escriba en orden los $2h$ grupos de tres pesos
$$
          (a_r,b_r,c_r)=(w_{\sigma(2r-1)}, w_{\sigma 2r}, w_{-\sigma r}),
             \qquad 1\le r\le 2h .
$$
Ponga $U_r=\sum_{j<r}(a_j+b_j+c_j)+a_r$.
Ordene las $3h$ parejas del emparejamiento. Pida que las sumas de pesos de sus
prefijos propios no vacíos toquen todos estos intervalos cerrados.
$$
 \begin{array}{lll}
 [U_r,U_r+c_r]        &&1\le r\le 2h,\\
 [U_r+b_r,U_r+b_r+c_r]&&1\le r<2h .
 \end{array}                                                        \tag{1}
$$
Puede servir una suma para dos intervalos.
Los dos órdenes no tienen que relacionarse.

**Teorema candidato STMCX2.**
Si $m=48s+1$ con $s\ge1$ y $2^d\equiv1\pmod m$ para algún $d$ impar,
existen $P,Q$ y órdenes que cumplen (1) en un cono abierto de dimensión plena.
Se da una fórmula explícita de pesos y un margen independiente en el §4.
En particular existen asignaciones con pesos mutuamente distintos. Los tamaños del sistema
incluyen $49^j+2$ para todo $j\ge1$.

Estas geometrías no tienen parejas ordinarias.
La cota de [Mosaicos de rombos](MOSAICOS_DE_ROMBOS.md), MHRX2, excluye
realizarlas directamente por los mosaicos unitarios de esa nota.
Acá usamos un mosaico solamente en el núcleo de $m$ puntos.
El paso nuevo consiste en ordenar en su borde parejas que pueden
proceder de posiciones alejadas.

## 2. Dos proyecciones del núcleo

En $T_m$ use las coordenadas $x_0,x_1,x_2$ y la partición de MHRX1, §3.
Las marcas cumplen $x_0-x_1\equiv0\pmod3$.
Los vértices interiores son los puntos enteros interiores sin marcar,
pues se usan todos los hexágonos.
Tras dilatar cada arista por el peso de su etiqueta, la suma de las coordenadas
es $N=\sum_{x\bmod m}w_x$. Por MHRX1 los vértices interiores dan un certificado.
Un sitio $v$ representa el monomio de exponentes $v_i-1$.

Para insertar sobre el eje cero pedimos que cada intervalo
$[v_1,N-v_2]$ toque los cortes de la lista de rayos.
Basta controlar los vértices que antes de dilatar tenían $x_0=1$.
En efecto, si $x_0\ge2$, de los vecinos que disminuyen $x_0$ en uno y aumentan
$x_1$ o $x_2$ en uno, exactamente uno está sin marcar.
La arista hacia él permanece porque en cada triángulo elemental la marca
está en el tercer vértice si los otros dos están sin marcar.
Los dos triángulos a ambos lados tienen marcas distintas.
El vecino sigue siendo interior.
La dilatación conserva el sentido de la arista y solo acorta el intervalo
por inclusión. Repita hasta llegar a la primera capa.

Recorra el lado desde $m e_2$ hasta $m e_1$, con distancia $t=x_1$.
El primer segmento tiene etiqueta cero por la esquina marcada.
Las demás marcas del lado están en $t=3r$ con $1\le r\le2h$.
La etiqueta de esa marca es $-r$ porque la distancia del §3 de MHRX1 es $2m-3r$.
Cada trapecio tiene base mayor de longitud dos y base menor de longitud uno.
Los dos lados oblicuos tienen etiqueta $-r$.

La etiqueta de la base menor es $2r$.
En efecto, la marca contigua es $(2,3r-1,m-3r-1)$.
Para una marca interior la fórmula de MHRX1 en la dirección cero da
$(m+x_1-x_2)/3=2r$. Para $r=2h$ la marca está en el lado $x_2=0$
y la arista es oblicua en ese trapecio. Su etiqueta es $(m+m-2)/3=4h$.
El segmento de longitud uno anterior a la base mayor pertenece al hexágono
de marca $(1,3r-2,m-3r+1)$, luego su etiqueta es $2r-1$.

Así las longitudes sucesivas del lado dilatado son $w_0$ y, por cada $r$,
$a_r$ seguido de $b_r,c_r$ en algún orden entre estos dos últimos.
El extremo de la base menor más próximo al principio se obtiene del principio
de la base mayor aumentando la coordenada cero a costa de la coordenada dos.
Por tanto allí $v_1=w_0+U_r$ y $v_0=c_r$.
El otro extremo conserva $v_0$ y aumenta $v_1$ en $b_r$.
Antes de la dilatación estos extremos tenían $x_1=3r-1,3r$.
Son exactamente los vértices interiores de la primera capa, salvo
que el extremo $3r$ del último trapecio ya es exterior.
Los intervalos pedidos son entonces los de (1) más $w_0$.

Para insertar sobre el eje uno use $[v_0,N-v_2]$.
El intercambio de coordenadas cero y uno conserva las marcas y cambia
el signo de cada etiqueta en el borde. En efecto invierte el recorrido
en torno al vértice $m e_2$ y fija la etiqueta cero.
Es irrelevante el extremo elegido para el triángulo de cada trapecio,
pues solo se emplearon las longitudes totales de las bases y las oblicuas.
Se obtiene (1) con $\sigma=-1$.

## 3. Las inserciones

Inserte $p$ sobre el eje cero con el rayo $\{0\}$ primero
y luego las parejas de $P$ en su orden.
La condición de la proyección se cumple por el §2.
Desplace los sitios antiguos en $w_p e_0$ y añada
$(w_p,t,N-t)$ por cada corte interior $t$.
Es la inserción axial de [Proyecciones en la caja](PROYECCIONES_EN_LA_CAJA.md), §5.
La losa inferior es la escalera de los rayos repetida $w_p$ veces.
La proyección da cierre por divisores y la serie resulta por borrado y contracción.
Los sitios siguen teniendo suma constante.

Inserte ahora $q$ sobre el eje uno. Use primero el rayo $\{p,0\}$
y después las parejas de $Q$.
Para los sitios antiguos desplazados, el intervalo y los cortes del §2
aumentaron en $w_p$. Para cada sitio nuevo el intervalo es
$[w_p,w_p+t]$ y contiene $w_p+w_0$ porque $t\ge w_0$.
Así vale también la segunda inserción y queda probado STMCX1.

Se pueden omitir cualesquiera de las ternas que usan $p$ o $q$.
Cada pareja que deja de ser un rayo se sustituye por sus dos letras,
conservando todos los cortes anteriores. En la primera inserción el mínimo
corte sigue siendo $w_0$. Si se omite $\{p,q,0\}$, se conserva también
el corte $w_p+w_0$ de la segunda inserción.

## 4. Pesos y emparejamientos para STMCX2

Sea $h=8s$ y suponga la condición de potencia impar.
Cada órbita de la multiplicación por dos en los residuos no nulos
tiene longitud impar. No contiene junto con un elemento a su opuesto,
pues así la acción de cambio de signo sería una traslación de orden dos
en un ciclo impar. Elija una órbita por cada pareja de órbitas opuestas.
Sea $B$ la unión elegida. Tome
$$
      P=\{\{x,-2x\}:x\in B\},\qquad Q=-P.
$$
Como $2B=B$, los extremos de $P$ recorren una vez $B$ y una vez $-B$.
Estos son los dos emparejamientos requeridos.

Para cada residuo no nulo use su valor absoluto reducido $j$, entre $1$ y $3h$.
Defina $X(j)$ por la tabla.
Las columnas están en orden de **restos** módulo cuatro.
$$
\begin{array}{c|rrrr}
 &0&1&2&3\\ \hline
 1\le j\le 2h &6&3&-2&5\\
 2h< j\le3h &2&2&-5&1
\end{array}
$$
El peso central del residuo es $C+L X(j)$ con $L>0$ y $C\ge12L$.
Se puede variar cada peso en valor absoluto menos de $L/(6h)$
de manera independiente. Solo se usan pesos finales enteros positivos
para los monomios. Los tres pesos libres no intervienen en estas cotas.

### La oferta de parejas

Para los pesos centrales cada emparejamiento ofrece las mismas masas.
Escriba una masa como $2C+L u$.
Los valores $u$ son $X(j)+X(|2j|_m)$ para $1\le j\le3h$,
donde $|\cdot|_m$ denota el valor absoluto reducido.
La siguiente tabla da el multiconjunto por tramos.
Cada fila corta se lee de izquierda a derecha y se repite el número indicado.
$$
\begin{array}{c|c|c}
 j&u&\text{repeticiones}\\ \hline
 1,\ldots,h &1,4,3,12&2s\\
 h+1,\ldots,3h/2 &-2,0,0,8&s\\
 3h/2+1,\ldots,2h&4,0,6,8&s\\
 2h+1,\ldots,3h&7,-2,6,5&2s
\end{array}
$$
En los dos primeros tramos $|2j|_m=2j$ y en los dos últimos es $m-2j$.
En el primero y en el último el doble reducido cae en la primera fila de $X$.

### El orden de las parejas

Divida la tabla siguiente en tres partes A, B y C según la primera columna.
Repita toda la parte A $s$ veces, después la B $s$ veces y por último la C $s$ veces.
Las seis entradas de la segunda columna son las desviaciones en unidades de $L$
respecto de $C$ de dos grupos consecutivos en (1).
La tercera columna indica las tres desviaciones $u,v,w$ de parejas que debemos
colocar en ese orden. Para cada valor elija cualquier pareja todavía no utilizada
que lo produzca en los pesos centrales. Conserve esa elección al variar los pesos.

$$
\begin{array}{c|rrrrrr|rrr|r|rrr}
 &a&b&c&d&e&f&u&v&w&y&I&J&K\\ \hline
 A&3&-2&3&5&6&-2&3&8&0&0&2&3&2\\
 A&3&-2&5&5&6&6&4&12&4&-2&1&6&3\\
 A&3&-2&3&5&6&-2&7&8&1&-5&1&4&1\\
 A&3&-2&5&5&6&6&6&12&6&-2&3&4&5\\ \hline
 B&2&-5&3&1&2&-2&0&3&-2&-1&2&6&1\\
 B&2&-5&5&1&2&6&0&6&5&-1&2&8&2\\ \hline
 C&2&1&3&-5&2&-2&5&-2&-2&-1&1&1&1\\
 C&2&1&5&-5&2&6&7&1&4&-1&3&1&4
\end{array}
$$

Haga estos dos ajustes.

* En toda repetición de A salvo la primera, cambie el primer $u=3$ a cuatro.
* En toda repetición de C salvo la última, cambie el último $w=4$ a tres.

Los intercambios conservan el multiconjunto. En una copia de las ocho filas
las cantidades de $-2,0,1,3,4,5,6,7,8,12$ son $3,3,2,2,3,2,3,2,2,2$,
las mismas que en la oferta para $s=1$.
Para comprobar las seis primeras entradas numéricas tome $0\le g<h$.
Sus argumentos son
$$
             4g+1,4g+2,2g+1,4g+3,4g+4,2g+2
$$
con reducción absoluta. Los cuatro términos de la forma $4g+i$
se quedan en la primera zona hasta $g=h/2-1$, pasan a la segunda y
se reflejan a partir de $g=3h/4$. Los otros dos alternan en la primera zona.
Esto da precisamente las partes A, B y C.

### Márgenes

En la tabla $y$ es la diferencia acumulada de los prefijos de parejas
menos los de grupos al comenzar la fila, medida en unidades de $L$.
En la primera fila de A se muestra el valor de la primera repetición.
Se inicia en cero. Cada fila la incrementa en
$u+v+w-a-b-c-d-e-f$.
La primera A termina en $-1$. En las demás A se inicia en $-1$ y el
cambio de $u$ restablece las mismas diferencias tras el primer corte.
Cada B termina en $-1$. El cambio final de $w$ deja la diferencia
en $-1$ en las C que no son la última. Al final de todo queda cero.

Las tres últimas columnas son
$$
 I=y+u-a-b,\qquad J=a+c-y-u,\qquad K=y+u+v-a-b-c-d .
$$
Son positivas incluso con los ajustes anteriores.
El primer corte toca ambos intervalos del primer grupo, con márgenes $LI,LJ$
respecto de los extremos interiores de su intersección.
El segundo toca el primer intervalo del segundo grupo porque su avance
desde el extremo izquierdo es $LK$ y la longitud es $C+Lf$.
Se tiene $K\le5$ y $f\ge-2$.
El tercer corte toca el último intervalo del segundo grupo si se exige.
En efecto, la diferencia al terminar la fila está entre $-5$ y $-1$
salvo en el último corte total, y el intervalo mide $C+Lf$.
Así todos los márgenes exigidos son al menos $L$.
Cada comparación es entre dos sumas de subconjuntos de los $6h$ residuos no nulos.
Tras cancelar coincidencias cambia en valor absoluto menos de $L$
bajo las variaciones permitidas.
Esto prueba (1) y la afirmación sobre el cono, pues se pueden escalar los pesos
hasta disponer de enteros distintos en todos los intervalos.

Finalmente $49^j\equiv1\pmod{48}$. De $2^3\equiv1\pmod7$,
por elevar al séptimo en cada paso, resulta
$2^{3\cdot 7^{2j-1}}\equiv1\pmod{7^{2j}}$.
El exponente es impar. Esto termina la prueba.

## 5. Controles auxiliares

El [programa](steiner_desde_el_circulo.py) y el [registro](steiner_desde_el_circulo.log)
no intervienen en la demostración.
Se comprobaron las tablas y los márgenes en los pesos centrales para $1\le s\le120$.
En este control se examina la oferta numérica sobre los valores absolutos,
sin pedir la existencia de los emparejamientos.
Para $m=49,2401$ se construyeron los emparejamientos y se comprobaron también los
márgenes de 25 perturbaciones por tamaño. Para $2401$ no se construyó el ideal.

Se construyeron ideales para pesos unitarios en 51, 99 y 147 puntos,
para los pesos centrales del §4 en 51 puntos y para un ejemplo de 51 pesos
mutuamente distintos. El ejemplo usa directamente STMCX1.
La opción `--ejemplo` devuelve en JSON los pesos, las ternas, el vector y los exponentes
de los maximales. Los dos puntos añadidos son los índices 49 y 50, contando desde cero.
Se obtuvieron 425 ternas, 800 maximales y 30 393 380 327 divisores distintos.
En cada ideal se verificaron las proyecciones de todos los sitios y la serie completa
por barrido de columnas. El control de la serie usa tiempo cuadrático en la masa.
