# Torneos de cortes para una recta con masa exterior pequeña

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ de rango tres sin lazos, con puntos de la simplificación
ponderados por las multiplicidades de las clases paralelas. Fije una
recta $A$ y sean $Q$ los puntos fuera de ella, $n=|Q|$ y $K$ la masa
total de $Q$. Los puntos de $A$ se llaman centros.

**Teorema candidato asistido por cómputo.** El vector $h$ del
complejo de independencia de $N^*$ es una O-sucesión pura si
se cumple cualquiera de estas condiciones.

* $K\le8$.
* $K=9$ y $n\ge8$.
* $K=10$ y $n=10$.

No hay restricción sobre el número de centros, sus pesos ni la
cantidad de caídas. La primera condición usa para $n\le5$ el
resultado de [Cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores).
En adelante suponemos $n\ge6$.

Combinamos el pegado por una lista de
[Recta con perfiles](RECTA_PERFILES.md), RP, con las edades de
[Contacto](CONTACTO_Y_TRES_CAIDAS.md), CT. Para ordenar las
composiciones usamos un camino dirigido en un torneo. No necesitamos
que las transiciones de la lista sean transitivas ni que los
perfiles de los centros formen una cadena.

## 2. Lema de una lista

Por cada centro $p$ las rectas por $p$ distintas de $A$ parten
$Q$ en grupos llamados rayos. Tomamos para cada centro una composición
de $K$ dada por las masas de sus rayos en algún orden. Escribimos
$e(x)$ para la primera suma parcial de la composición estrictamente
mayor que $x$, para $x=0,\ldots,K-1$. Denotemos por $E$ el tablero
de columnas de altos $K-e(x)$ a partir de la base cero. En el tablero
una edad es la menor cantidad de pasos arriba o a la derecha desde
la celda hasta una marca. Todas las edades deben ser finitas.

**Lema.** Suponga que se han ordenado los centros $p_1,\ldots,p_m$,
con pesos $a_1,\ldots,a_m$ y composiciones tales que
$$
           e_i(x)\le e_{i+1}(x)+1 \qquad(1\le i<m,\ 0\le x<K).   \tag{1}
$$
Para el centro final considere en $Q$ las rectas que tocan rayos
distintos, incluidas las de dos puntos, llamadas transversales.
Cada una tiene a lo sumo un punto de cada rayo. Sea
$[a]=1+t+\cdots+t^{a-1}$ para $a>0$ y $[0]=0$. A una transversal
de pesos $b_1,\ldots,b_j$ le corresponde
$$
        T(b_1,\ldots,b_j)=\sum_{i=1}^{j-1}[b_i]\left[\sum_{h>i}b_h\right].
$$
Si hay marcas en $E_m$ con histograma de edades igual a la suma de
estos polinomios sobre las transversales, entonces se cumple la
conclusión del teorema.

### El núcleo exterior

Para una familia de puntos ponderados de masa $M$ denotemos por $H_d$
la suma sobre los subconjuntos de elementos que generan rango $d$
de $t^{M-|S|}(1-t)^{|S|-d}$, cuando el rango total no excede $d$.
La serie es cero si no se alcanza ese rango. Si se alcanza es la
serie $h$ de los independientes del dual, pasando a los complementos.
Para una partición de masa $M$ en clases de rango uno, la serie de
rango dos es la del tablero con esos tamaños de clases. En efecto
se requiere tocar dos clases y la suma da
$$
        (1-t)^2 H_2=1-\sum_i t^{M-b_i}+(j-1)t^M ,
$$
que también se obtiene sumando las columnas del tablero. En particular
$H_2=t^{M-2}T(b_1,\ldots,b_j)(t^{-1})$ por CT, (1).

Aplique esto al tablero $E_m$ de los rayos. Los subconjuntos de $Q$
que tocan dos o más rayos generan rango tres o generan en una única
transversal, en cuyo caso bastan dos puntos distintos de ella. Así,
con $d(x,y)$ las edades de las marcas supuestas y $H(E_m)$ la
serie del tablero,
$$
 (1-t)H_3(Q)=H(E_m)-\sum_{(x,y)\in E_m}t^{K-2-d(x,y)} .              \tag{2}
$$
En efecto cada transversal de masa $w$ descuenta su serie de rango
dos multiplicada por $t^{K-w}$. Se obtiene la suma de la derecha por
la condición del histograma.

Sobre cada celda sitúe una columna de $K-2-x-y-d(x,y)$ monomios
en la tercera variable, empezando por exponente cero. Esta longitud
es no negativa porque $x+y+d(x,y)$ es la menor suma de coordenadas
de una marca dominante y ninguna marca pasa de la diagonal $K-2$.
Es la unión de las cajas de los sitios
$(i,j,K-3-i-j)$ de las marcas $(i,j)$ con $i+j\le K-3$.
Resulta un ideal puro $G$ de grado $K-3$ o el ideal vacío, con
proyección contenida en $E_m$. La suma de las columnas y (2) dan
la serie $H_3(Q)$. También se admite $Q$ colineal y tablero vacío.

### La lista

Escriba $s_i=a_1+\cdots+a_i$, $s_0=0$, $D=s_m$. Como en RP, §3,
una a $G+(0,0,D)$ las partes
$$
 \{(x,y,z):0\le x<K,\quad s_{i-1}\le z<s_i,\quad
          0\le y<K-e_i(x)+D-s_i\},\qquad 1\le i\le m .
$$
La unión es cerrada por divisores por (1), $a_{i+1}\ge1$ y la
inclusión de la proyección del núcleo. Cada maximal de una parte
debe quedar al final de un intervalo de abscisas con $x=e_i(x)-1$,
al final de su tramo en $z$ y arriba en $y$. Tiene por tanto grado
$K+D-3$, al igual que los maximales del núcleo trasladado.

Su serie es
$$
 t^D H_3(Q)+[K]H_2(A)+\sum_i t^{D-a_i}[a_i]H(E_i) .
$$
En efecto las alturas $D-s_i$ en la coordenada $y$ dan el segundo
término y las restantes, el tercero. Estos términos clasifican
subconjuntos generadores. Sin tocar centros hay que generar en $Q$.
Tocando al menos dos centros basta tomar algún elemento exterior.
Tocando un solo centro $p_i$ se necesitan dos o más de sus rayos.
Por tanto la serie es la buscada. $\square$

## 3. Familias de composiciones y torneo

Para cada $K$ de seis a diez sea $n_0$ el mínimo previsto en el
teorema, respectivamente $6,6,6,8,10$. Tomemos una partición $p$
de $K$ que aparezca entre los centros, con número mínimo $l$
de partes. Toda otra partición $q$ presente con $m$ partes cumple
$$
           m\ge l,\qquad
           \sum_i(p_i-m)_+\le K-n_0,\qquad
           \sum_j(q_j-l)_+\le K-n_0.                               \tag{3}
$$
En efecto dos rayos de centros distintos se intersecan en a lo
sumo un exterior. Cada rayo del primer centro tiene a lo sumo $m$
puntos. La suma de sus excesos de masa sobre su tamaño, tomando
todos los rayos, es $K-n$. El otro descuento es simétrico.

Forme la familia de $p$ y todas las particiones $q$ que cumplen
(3). Buscamos una composición por cada partición, tal que entre dos
cualesquiera de ellas se cumpla (1) en al menos un sentido. Se
permiten tantas copias como centros tengan ese perfil. Entre copias
se cumple en ambos sentidos. En los centros presentes orientamos
cada pareja en un sentido permitido. Todo torneo finito admite un
camino dirigido que recorre cada vértice una vez. En efecto inserte
un nuevo vértice antes del primer vértice al que apunta o al final
si no apunta a ninguno. Esto da la lista. Como el centro final
depende de las orientaciones, comprobamos la condición del núcleo
para cada una de las composiciones elegidas.

Para comprobar (1) entre dos composiciones basta que **cada extremo
propio de la de llegada** sea un extremo de la de salida o uno menos
que tal extremo, contando entre los extremos de salida el total $K$.
Se evalúa justo antes de cada extremo de llegada, donde el extremo
de salida es máximo dentro del tramo.

## 4. Verificación del núcleo

Para cada composición utilizada en el §3 se verifican todos los
histogramas de transversales que pueden pedirse al final. Usamos la
siguiente lista ampliada de histogramas.

1. Divida la masa de cada parte de la composición en pesos positivos.
   En total deben quedar al menos $n_0$ puntos, repartidos en rayos.
   Se puede deshacer el orden de los rayos en este cálculo pues
   solo interesa el conjunto de histogramas requeridos.
2. Cuente las parejas de puntos de rayos distintos por tipo, el par
   sin orden de sus pesos. Considere las listas de pesos de al menos
   tres puntos que se pueden elegir de rayos distintos, un punto por
   rayo.
3. Use todos los multiconjuntos de esas listas que no gasten más
   parejas de ningún tipo que las disponibles. Cada lista gasta las
   parejas de todas sus posiciones distintas. Exija además que las
   longitudes de cualesquiera dos listas usadas, incluso dos copias
   de una misma lista, sumen a lo sumo $n+1$, siendo $n$ el total
   efectivo del paso 1. Las parejas sobrantes dan listas de dos puntos.
4. Sume los polinomios $T$ de todas las listas, incluidas las parejas.

Se incluyen necesariamente las transversales reales porque cada
pareja de puntos de rayos distintos pertenece a una sola transversal.
Además dos transversales distintas comparten a lo sumo un punto.
La ampliación consiste en no exigir que las listas elegidas
simultáneamente se puedan asignar a puntos concretos.

Para cada tablero $E$ se calcula el conjunto completo de histogramas
de edades posibles. Recorremos las diagonales de suma de coordenadas
decreciente y, en cada una, las celdas por abscisa creciente. Para
cada estado conservamos las edades en la última celda tratada de
cada abscisa y el histograma parcial. Al tratar una nueva celda
conocemos su vecina superior y la derecha si existen. La primera
está en el mismo lugar de la tabla y la segunda en la abscisa
siguiente, todavía sin modificar en esta diagonal. Hay siempre
la opción de marcar la celda y, si hay alguna vecina de ésas, la
de dejarla sin marcar con edad uno más el mínimo de las vecinas.
Así se prueban todas las posibilidades, pudiendo unir estados
iguales pues tienen las mismas continuaciones. En el programa se
omite el número de ceros, determinado por el área y las demás
frecuencias.

## 5. Resultado del control

El [programa](control_torneos_de_cortes.py) y su
[registro](torneos_de_cortes.log) son parte de la prueba. Se ejecuta
con Python 3.12, sin paquetes adicionales y con aserciones activas.

~~~sh
python3 -B control_torneos_de_cortes.py | diff - torneos_de_cortes.log
~~~

Se recorren todas las composiciones de $K$ por el subconjunto de
$1,\ldots,K-1$ de extremos propios. Dentro de cada familia del
§3 se eligen las composiciones por búsqueda con retroceso,
procesando antes las particiones con menos órdenes disponibles.
Se verifica directamente la condición por parejas en la selección
hallada. Para los tableros se reutiliza el resultado de una
composición al invertirla, pues se traspone el tablero. Los
histogramas se codifican en base 64 porque nunca hay más de
$\binom{10}2=45$ celdas.

La última columna cuenta pares de composición e histograma exigido,
sin repetir una composición cuando se usó para varias familias.

| $K$ | $n_0$ | Particiones $p$ | Composiciones usadas | Pares |
|---|---|---|---|---|
| 6 | 6 | 11 | 11 | 54 |
| 7 | 6 | 15 | 15 | 231 |
| 8 | 6 | 22 | 37 | 1972 |
| 9 | 8 | 30 | 49 | 3560 |
| 10 | 10 | 42 | 72 | 7166 |

Para cada familia se obtuvo una elección válida y todos los 12983
pares pasaron la inclusión de histogramas. Esto da las dos
condiciones del lema del §2 y prueba el teorema. $\square$
