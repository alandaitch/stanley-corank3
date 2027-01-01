# Anticadenas en una cuadrícula periódica

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Un orden circular

Sea $Q$ la simplificación de un dual de rango tres.
Supongamos que las únicas rectas largas son ternas.
Tomemos un orden circular de sus $m$ puntos y numerémoslos desde cero en ese orden.
Cada pareja aparece a lo sumo en una terna.
Un levantamiento de una terna es una lista de enteros
$$
                            i<j<k<i+m
$$
cuyos residuos módulo $m$ son sus tres puntos.
No se impone una cota adicional a los enteros.

**Teorema candidato ACIRX1.** Supongamos que las ternas admiten levantamientos
que forman una anticadena en el orden producto de $\mathbb Z^3$.
Entonces vale Stanley para el dual de la expansión con pesos individuales arbitrarios.

**Teorema candidato ACIRX2.** Para cada orden fijo, la existencia de esos levantamientos
se decide en tiempo cúbico en la cantidad de ternas, dados los índices de los puntos.
Es un problema de caminos mínimos con diferencias enteras.

El criterio admite todos los sistemas de [suma cero en el círculo](MOSAICOS_DE_ROMBOS.md), MHRX1.
El §5 da también un sistema sin tales etiquetas.
No todos los sistemas pueden satisfacer ACIRX1.
Por la cota MHRX2 para el mosaico unitario resultante,
se necesitan al menos $m-\gcd(m,3)$ parejas ordinarias cuando $m\ge4$.

## 2. Una superficie en la cuadrícula periódica

Demos pesos reales positivos $a_0,\ldots,a_{m-1}$ a los puntos.
Escribamos $N=\sum a_i$.
En los tres ejes usemos la misma sucesión de cortes
$$
     s_0=0,\qquad s_{i+1}-s_i=a_{i\bmod m}
                   \quad (i\in\mathbb Z).
$$
Así $s_{i+m}=s_i+N$.
Pongamos $I_i=[s_i,s_{i+1}]$.
La celda de índices $i,j,k$ es el producto de los tres intervalos correspondientes.

Elijamos un entero $b$ menor que la suma de índices de cada levantamiento.
Cuando no hay ternas usemos $b=0$.
Marquemos todas las celdas de suma de índices a lo sumo $b$.
Marquemos también los levantamientos y todas las celdas menores en orden producto.
Este ideal inferior contiene cada levantamiento como elemento maximal.
Su conjunto de sumas de índices tiene cota superior.

Tomemos todas las caras rectangulares cerradas comunes a una celda marcada y una sin marcar.
Su unión es la superficie.
Cada recta paralela a $(1,1,1)$ encuentra la superficie en exactamente un punto.
En efecto, para una recta que no toca aristas de la cuadrícula,
las celdas pasan de marcadas a no marcadas exactamente una vez.
Esto se debe a la monotonía y las dos cotas de suma.
El caso general se obtiene aproximando por esas rectas.
Las intersecciones para rectas próximas se mantienen en una caja acotada por las mismas cotas.
En esa caja hay solo finitas caras cerradas.
Además dos puntos de la superficie no pueden estar estrictamente ordenados en las tres coordenadas.
De lo contrario cerca del menor habría un interior sin marcar
y cerca del mayor uno marcado, todavía estrictamente ordenados.
Sus índices estarían ordenados en sentido débil, una contradicción.

Recortemos la superficie por
$$
                D=\{x\le y\le z\le x+N\}
$$
y proyectemos mediante
$$
                \pi(x,y,z)=(z-y,x+N-z,y-x).
$$
Las fibras de la proyección son precisamente las rectas usadas.
La preimagen de $T_N$ es $D$.
Por tanto el recorte parametriza todo $T_N$ sin identificaciones.
Solo intervienen finitas caras.
En efecto las diferencias de coordenadas están acotadas en $D$
y una cara de transición tiene suma de índices acotada por ambos lados.

## 3. Piezas y pesos

Con $x$ fijo en un corte tenemos $x\le y\le z\le x+N$.
Los dos ejes libres recorren los mismos $m$ intervalos.
Si sus intervalos son distintos y están en el orden correcto, se conserva todo el rectángulo.
Si coinciden, queda media cara cortada por la diagonal.
En el orden inverso solo puede quedar contacto de dimensión menor.
Con $z$ fijo se usa $z-N\le x\le y\le z$.
Con $y$ fijo se usa $y-N\le z-N\le x\le y$.
De nuevo los extremos son cortes y se comparan los mismos intervalos en ambos ejes.

La proyección de una cara entera es un paralelogramo con las dos etiquetas respectivas.
En la media cara se tiene un triángulo de la orientación de $T_N$.
En efecto para posiciones locales $0\le u\le v\le a$,
las coordenadas tras restar los mínimos son $v-u,a-v,u$, salvo permutación.
La etiqueta es la del intervalo repetido.
Los recortes de área positiva cubren $T_N$ por cierre.
Las caras comparten únicamente aristas enteras o vértices antes del recorte.
Las diagonales anteriores no cortan aristas en sus interiores.
Por inyectividad, la partición proyectada es cara a cara.

Para cada levantamiento, su celda entera está en $D$ por las desigualdades estrictas de índices.
Sus tres caras superiores pertenecen a la superficie por maximalidad.
Las imágenes de esas caras llenan la proyección de la celda.
Cada recta paralela a $(1,1,1)$ que encuentra la celda sale por alguna de ellas.
Como en [Particiones planas](PARTICIONES_PLANAS.md), §3,
reemplacemos las tres piezas por el hexágono de lados opuestos iguales.
Sus lados son las seis aristas exteriores y las etiquetas son los tres residuos.
Los reemplazos no comparten ninguna cara.

La lista de piezas y sus etiquetas es independiente de los pesos.
En el recorte solo se usa el orden de índices y el traslado de $m$ intervalos.
Las etiquetas de cada paralelogramo son distintas porque sus intervalos están en un mismo período.
El área normalizada es $N^2$.
Una media cara proyectada aporta $a_p^2$.
Un paralelogramo aporta $2a_pa_q$.
Un hexágono aporta dos veces la suma de los tres productos de parejas.
La comparación de coeficientes da exactamente un triángulo por punto y una aparición por pareja.
Con pesos enteros las posiciones son enteras.
[Polígonos truncados](POLIGONOS_TRUNCADOS.md), §§1–4, da el perfil correcto
como en MHRX1, §2 de la nota de mosaicos.
Esto prueba ACIRX1. $\square$

## 4. Prueba de existencia con el orden dado

Para una terna $A$ usemos también $A$ para su lista creciente en $[0,m)$.
Definamos
$$
          \tau(i,j,k)=(j,k,i+m).
$$
Es un automorfismo del orden producto.
Todos los levantamientos de $A$ son $\tau^{t_A}A$ con $t_A$ entero.
Como los índices de un levantamiento son estrictos, la sucesión crece en las tres coordenadas.

Para dos ternas distintas pongamos
$$
           d(A,B)=\min\{d\in\mathbb Z:A\le\tau^d B\}.
$$
Basta probar $0,1,2,3$.
Con $d=-1$ la primera coordenada de la derecha es negativa.
Con $d=3$ las tres son al menos $m$.
Al aplicar $\tau^{-t_A}$ obtenemos que las comparaciones prohibidas se evitan exactamente cuando
$$
                   t_B-t_A\le d(A,B)-1
                       \quad\text{para todo par ordenado distinto}.         \tag{1}
$$
Usemos arcos de $A$ a $B$ con esos costos, y una fuente nueva con arcos de costo cero.
Un ciclo dirigido de costo negativo contradice la suma de las desigualdades.
Sin ciclos negativos, las distancias mínimas desde la fuente son enteras y cumplen (1).
Para $r$ ternas bastan $r$ rondas de relajación desde la fuente.
Si no hay ciclos negativos, existe un camino mínimo simple a cada terna.
Si las distancias resultantes incumplen alguna desigualdad, no existe solución.
Cada ronda requiere $O(r^2)$ operaciones.
Esto prueba ACIRX2. $\square$

No basta comprobar los pares por separado.
Para $m=7$ tomemos $A=012,B=034,C=056$ en ese orden de puntos.
Los costos de $AB,BC,CA$ son $-1,-1,1$.
El ciclo es negativo, aunque cada par por sí solo es factible.
La obstrucción es para este orden.

## 5. Comparación con la suma cero

Si los puntos tienen etiquetas circulares distintas con suma cero en cada terna,
ordénense según sus representantes en $[0,1)$.
Extiéndanse esos representantes a índices enteros, sumando uno al avanzar $m$ posiciones.
Para cada terna creciente, la suma de representantes es entera.
Aplicar $\tau$ la aumenta en uno.
Así se puede escoger un levantamiento de suma de representantes cero para cada terna.
La sucesión de representantes extendidos es estrictamente creciente.
Dos levantamientos distintos no pueden ser comparables con esa suma.
Esto recupera MHRX1 sin usar denominadores grandes.

Para comprobar que el criterio es más amplio, usemos nueve puntos y los levantamientos
$$
\begin{array}{rrr}
 (-2,0,1)&(-3,-1,5)&(-5,2,3)\\
 (-4,1,4)&(-2,-1,3)&(-3,1,2).
\end{array}
$$
Son incomparables dos a dos.
Sus residuos dan seis ternas sin repetir parejas.
La primera fila usa cada residuo una vez.
La segunda reemplaza el cero por una segunda aparición del uno.
Si cada terna sumara cero en un grupo abeliano, las dos sumas darían $b_0=b_1$.
Así no existen etiquetas circulares distintas.
Se pueden añadir puntos sin ternas conservando el orden de los anteriores.
Para ello se extiende la inclusión creciente de los nueve índices a todos sus períodos.

## 6. Sitios y ensayos

Para un vértice de cortes de índices $i,j,k$ estrictamente dentro de $D$
se exige $i<j<k<i+m$.
Antes de las fusiones está en la superficie exactamente cuando
$(i-1,j-1,k-1)$ está marcado y $(i,j,k)$ no.
En efecto estas son las celdas extremas incidentes.
Entre ambas se puede pasar cambiando los tres índices de uno en uno.
Si hay cambio de marca aparecen caras de la superficie que contienen el vértice.
En el otro sentido toda cara de transición exige esas dos marcas.
Las fusiones quitan exactamente los vértices superiores de las celdas seleccionadas.

Sea $H(i,j)$ el mayor índice de tercera coordenada de una celda marcada
con esos dos primeros índices.
Se toma el máximo de $b-i-j$ y las terceras coordenadas de los levantamientos
cuyas dos primeras coordenadas dominan a $i,j$ respectivamente.
Así basta tomar
$$
                    H(i,j)<k\le H(i-1,j-1)+1 .
$$
La suma de índices del vértice queda entre $b+1$ y tres más
que la máxima suma de una celda marcada.
Estas cotas y la separación menor que $m$ acotan el recorrido.
La proyección usa $x=s_i,y=s_j,z=s_k$ en la fórmula del §2.

El [programa](anticadena_circular.py) requiere Python 3.12, aserciones activas
y [el verificador de tres rayos](asignar_tres_rayos.py).
Reproducí el [registro](anticadena_circular.log) con

~~~sh
python3 -B anticadena_circular.py | diff - anticadena_circular.log
~~~

Para las ternas de suma fija cero o uno módulo $m$, con $4\le m\le39$,
se prueban los levantamientos de suma fija y los de caminos mínimos.
Son 144 ensayos con 24 360 maximales.
Se agregan 155 anticadenas aleatorias con 25 995 maximales.
Se comprueba el ejemplo de nueve puntos, con 22 maximales en cada uno de dos ensayos.
En cada caso positivo se verifica el numerador en todos los grados.
También se comprueba la inviabilidad del orden del §4.
Los ensayos no intervienen en las pruebas.

Con la opción `--entrada` se recibe por entrada estándar un objeto JSON.
La lista `pesos` está en orden circular y `ternas` usa índices desde cero.
Se puede agregar la lista `levantamientos`.
Si falta, se aplica ACIRX2.
El valor falso de `factible` descarta solo el orden dado para este método.
Los máximos de la salida usan exponentes efectivos.
El barrido de verificación es cuadrático en la masa total.

~~~sh
echo '{"pesos":[2,1,3,1,4],"ternas":[[0,1,2],[0,3,4]]}' | python3 -B anticadena_circular.py --entrada
~~~
