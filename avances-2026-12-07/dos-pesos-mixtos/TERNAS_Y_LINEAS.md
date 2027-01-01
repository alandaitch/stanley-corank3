# Ternas de listas y cadenas de rectas para pesos próximos

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general de Stanley.

## 1. La geometría admitida

Use las capas $A_1,\ldots,A_d$ de
[Duplicaciones anidadas](DUPLICACIONES_ANIDADAS.md), §§1–5.
Recordemos los datos sobre la simplificación de rango tres del dual.

* Hay una parte inicial no vacía $T$ y $d\ge1$ capas disjuntas de tamaños $4s_i$, con $s_i\ge1$.
* Cada punto de $T\cup A_1\cup\cdots\cup A_{i-1}$ tiene un emparejamiento perfecto en $A_i$.
  No se repite una pareja entre emparejamientos de una misma capa.
  Cada pareja con su punto anterior forma una terna colineal.
* Las únicas rectas largas fuera de $T$ son esas ternas.

Dentro de $T$ permitimos una lista ordenada de bloques $C_1,\ldots,C_k$ que cubra sus puntos.
Cada bloque es una recta larga completa o un punto individual.
Toda recta larga se incluye una vez.
Cada bloque aporta puntos nuevos.
Al comenzar $C_i$, para $i>1$, pedimos
$$
       C_i\cap(C_1\cup\cdots\cup C_{i-1})
       \ \text{vacío o formado por un solo punto de } C_{i-1}.       \tag{1}
$$
Se admiten una recta de cualquier longitud, rectas disjuntas, una estrella de rectas por un punto o una cadena de rectas unidas por puntos sucesivos.
Los puntos que no están en rectas largas internas pueden ir en bloques individuales.

Ponga $2m=\sum_i |A_i|$.
Así $m$ es par y $m\ge2$.
Sean $M$ el mínimo y $M+\Delta$ el máximo de **todos** los pesos enteros positivos.

**Teorema candidato TELX1.** Si
$$
                                M\ge m\Delta ,                       \tag{2}
$$
el vector $h$ de independencia del dual de la expansión por esos pesos es una O-sucesión pura.

Los pesos pueden ser todos distintos en cualquier orden.
En particular, a desviaciones enteras arbitrarias fijadas de antemano basta sumarles una constante común suficientemente grande.
Este criterio depende del tamaño de la geometría.
Para $T$ uniforme o una terna, DANX1 da otras condiciones que admiten más amplitud en algunos tamaños.

## 2. Intercalar tres perfiles

Una lista de números da el perfil de sus sumas de prefijos, desde el vacío hasta el total.
Ordenamos los perfiles por comparación en todos los índices.

**Lema candidato TELX2.**
Dadas tres listas reales de igual longitud e igual suma,
pueden permutarse las entradas de cada una y ordenarse las tres listas
de modo que sus perfiles satisfagan $F\ge G\ge H$.
La primera se puede tomar en orden no creciente y la última en orden no decreciente.

**Prueba.**
Basta considerar longitud $n\ge2$.
Reste la media común en las tres listas.
Para cada lista $X$ sea $P_X$ su perfil tras ordenarla de mayor a menor.
Es cóncavo, comienza y termina en cero y es no negativo.
Ponga $q=\lfloor n/2\rfloor$.
Como lista central elija una que minimice $P_X(q)$.
Llame $P$ a su perfil decrecientemente ordenado y $C=P(q)$.
En esa lista mueva los primeros $q$ términos al final sin alterar sus órdenes.
Su perfil $G$ es
$$
 G_j=\begin{cases}
 P(q+j)-C & (0\le j\le n-q),\\
 P(q+j-n)-C & (n-q\le j\le n).
 \end{cases}
$$
Sean $U,V$ los perfiles de las otras dos listas calculados en orden de mayor a menor.
Tomaremos $F_j=U(j)$ y $H_j=-V(n-j)$.

Para $0\le j\le n-q$, la concavidad de $P$ da
$$
            -jC/(n-q)\le G_j\le jC/q .
$$
La cota inferior es al menos $-V(n-j)$, por el segmento entre $q$ y $n$ de $V$.
Si $j\le q$ la superior es a lo sumo $U(j)$ por el segmento entre cero y $q$.
El único caso restante es $j=n-q=q+1$ si $n$ es impar.
Allí $G_j=-C\le U(j)$.

Para $n-q\le j\le n$ escriba $k=n-j$.
Ahora $0\le k\le q$ y la misma concavidad da
$$
            -kC/q\le P(q-k)-C=G_j\le kC/(n-q).
$$
Los segmentos entre cero y $q$ de $V$ y entre $q$ y $n$ de $U$ prueban respectivamente $H_j\le G_j$ y $G_j\le F_j$.
La suma de la media restaura los valores y conserva las comparaciones. $\square$

## 3. Filas, esquinas y cotas

Inserte primero las capas de afuera hacia adentro, como en DANX1.
En $T$ siga el orden de los bloques, insertando únicamente sus puntos nuevos.
El orden concreto se decide en los §§5–6.
En cada fila de $T$ los emparejamientos en las capas forman una lista exterior de $m$ parejas, con la misma masa total $L$ en todas las filas.

Consideremos dos listas exteriores cualesquiera con perfiles $U,V$, incluso de centros distintos.
Cada pareja pesa entre $2M$ y $2M+2\Delta$.
Por los prefijos y también por los sufijos complementarios,
$$
 |U_j-V_j|\le 2\min(j,m-j)\Delta\le m\Delta .
$$
Análogamente, para $0\le j<m$,
$$
 2M-(m-2)\Delta
       \le U_{j+1}-V_j\le 2M+m\Delta.                               \tag{3}
$$
En efecto, la cota inferior resta a $2M$ a lo sumo $2\min(j,m-j-1)\Delta$.
La superior suma a $2M$ a lo sumo $2\min(j+1,m-j)\Delta$.
Se usó que $m$ es par.
Por (2), (3) queda entre cualquier peso y cualquier suma de tres pesos.
Además, toda pareja exterior pesa más que cualquier centro, porque $M>\Delta$.

Una fila ordinaria ordena los rayos de la contracción sobre las letras previas.
Sus cortes de masa $x$ dan rectángulos de anchuras $(x,D-x)$ donde $D$ es la masa previa.
El espesor de la losa es el peso del centro.
Para pasar de una fila a otra se traduce el ideal previo en el espesor de la losa nueva.
Basta que cada rectángulo anterior quede contenido en uno nuevo.
Para dos cortes ordinarios se pide que el avance quede entre cero y el peso del centro anterior.
Usaremos [Secciones impuras](SECCIONES_IMPURAS.md), §§2–3, para continuar ciertas esquinas sin aumentar sus anchuras.
Verificamos directamente las inclusiones y la serie.

### Una sección con una esquina continuada

Trabajaremos primero con la parte central de las palabras.
Las listas laterales de puntos individuales se tratan en §6.
Sea $X$ un perfil exterior y $a+e$ la masa del rayo de la recta de centros.
Esto incluye un rayo vacío si la masa es cero.
Use los siguientes rectángulos, escritos por sus anchuras.

* Con $e=0$ tome los de la palabra exterior seguida del rayo de masa $a$.
* Con $e>0$ y $X_m-X_{m-1}>e$, tome
  $$
       (e+X_j,L+a-X_j) \quad(0\le j<m),
       \qquad (L,a)\ \text{si }a>0.                               \tag{4}
  $$

Con $a=0$ la segunda receta es ordinaria, con el rayo de masa $e$ al principio.
Con $a,e>0$ solo se usará si $(L,a)$ es una esquina anterior.
En (4) las primeras anchuras crecen estrictamente y las segundas decrecen estrictamente.
La esquina $(L,a)$ tiene suma $L+a$, frente a $D=L+a+e$ de las demás.
El término de suma menor no produce maximal global porque la misma esquina existe en la losa anterior.

Para la serie, con anchuras sucesivas $(x_j,y_j)$ de una escalera, el numerador de denominador $(1-t)^2$ es
$$
               1-\sum_j t^{x_{j-1}+y_j}+\sum_j t^{x_j+y_j}.
$$
La suma negativa usa también los extremos, con $x$ anterior inicial cero y $y$ final cero.
La positiva usa solo las esquinas.
La fórmula sale por las franjas de anchuras $x_j-x_{j-1}$.
En (4) con $a,e>0$, los exponentes negativos son $D-e$, los $D-(X_j-X_{j-1})$ para $1\le j\le m$, y $D-(a+e)$.
El término $D-e$ se cancela con la esquina $(L,a)$.
Queda exactamente el numerador de la lista ordinaria con la misma masa de rayo y las mismas parejas.
Los extremos auxiliares de la parte central serán siempre $(0,D)$ y $(D,0)$.

## 4. Cómo entrar en $T$

Use como primera fila de $T$ una lista exterior baja $E$ en el orden de capas de DANX1, §3.
Sus §§4–5 dan la pila de todas las capas hasta esa fila.
En efecto, a partir de la segunda capa cada una contiene al menos ocho puntos.
El número de emparejamientos allí incluye los de $T$ y de al menos cuatro puntos de la primera capa.
Se necesitan al menos seis exteriores y el tamaño es múltiplo de cuatro.
Así $m\ge4(d-1)$, y en cada capa el mínimo alcanza cuatro veces la suma de amplitudes posteriores por (2).

**Comparación con una lista decreciente.**
La primera fila $E$ no tiene por qué estar en orden creciente global.
Aun así, cualquier lista exterior $F$ de otro centro ordenada de mayor a menor cumple $F\ge E$.
En efecto, sea $r_i$ la cantidad de parejas de $A_i$ utilizadas en un prefijo de $j$ parejas de $E$.
Las elegidas de cada capa son un prefijo bajo de su propia lista.
Su masa no supera $r_i$ veces la media por pareja de esa capa.
En $F$ podemos elegir las $r_i$ mayores de cada capa.
Alcanzan al menos esas medias y suman $j$ parejas.
El prefijo de longitud $j$ de $F$ pesa al menos tanto como esa elección.

## 5. Una recta

Suponga que la fila local empieza disponiendo de cero o un punto anterior de la recta.
Ese punto, si existe, será la intersección de (1).
Puede usarse una primera fila preparatoria $E$, con la masa previa de recta a la derecha.
Solo en el primer bloque se exige la fila baja por capas del §4.
Las demás filas preparatorias estarán ordenadas de menor a mayor.
También se admite empezar directamente sin preparatoria.

Divida los puntos nuevos restantes en ternas de centros y, si hace falta, una cola de uno o dos.
Antes de dividir ordene esos puntos por la masa **máxima** de una pareja de su emparejamiento exterior, de menor a mayor.
Reordene únicamente dentro de cada terna como sigue.

* Para una terna use los perfiles $F\ge G\ge H$ de TELX2, en ese orden.
* Para la cola use $F$ de mayor a menor y, si se necesita $G$, de menor a mayor.
  Se tiene $F\ge G$ por comparación con la media común.

Una preparatoria seguida de $F$ permite el paso ordinario.
Los perfiles están en el orden pedido por el §4 o por comparación con la media.
Sus diferencias no superan el peso de la preparatoria.
El rayo de recta sigue al final y aumenta en el peso de ese centro.

### Primera y segunda filas de una terna

En la fila $F$ use el rayo de recta al final, de masa $a$.
Sea $b$ el peso del centro de $F$.
En la fila $G$ aplique (4) con $e=b$.
La última pareja de $G$ supera $b$.
Cada corte $F_j$ para $1\le j<m$ usa la esquina $b+G_j$ en la primera coordenada.
El avance está en $[0,b]$ por $F\ge G$ y las cotas del §3.
Si $a>0$, se continúa exactamente la esquina $(L,a)$.
Cuando $a=0$, el extremo auxiliar derecho se apoya en el nuevo extremo derecho.
La misma prueba cubre la cola de dos centros.

### Tercera fila

Sea $u$ el peso del centro de $G$, ponga $s=b+u$ y $h_m=H_m-H_{m-1}$.

Si $h_m\le s$, use $H$ ordinaria con el rayo de masa $a+s$ al final.
Cada esquina $b+G_j$, para $0\le j<m$, usa el corte $H_{j+1}$.
En efecto
$$
             b\le H_{j+1}-G_j\le h_m\le s.
$$
La primera desigualdad es (3).
La segunda usa $H_j\le G_j$ y el orden creciente de las masas de $H$.
La esquina continuada, si existe, se apoya en $(L,a+s)$.

Si $h_m>s$, use (4) para $H$ con $e=s$.
Cada $b+G_j$ usa $s+H_j$.
El avance $u+H_j-G_j$ está en $[0,u]$ por $G\ge H$ y §3.
Si $a>0$ se vuelve a continuar $(L,a)$.

### Regreso a una fila ordinaria

Si sigue una terna o la cola, llame $K$ al perfil de su primera fila, ordenada de mayor a menor, y $v$ al peso del centro de $H$.
La palabra de $K$ tiene al final el rayo de masa $a+s+v$.
Si $H$ era ordinaria con rayo final, use $K_j$ para $H_j$.
Se cumple $H\le K$ por las medias y basta §3.

En la segunda rama de $H$, para $0\le j<m$, envíe $s+H_j$ a $K_{j+1}$.
La sucesión en $j$ dada por $K_{j+1}-H_j$ es cóncava.
Sus extremos son la primera masa de $K$ y la última de $H$.
La primera de $K$ es al menos la última de $H$ porque los centros de grupos sucesivos se tomaron por sus máximas exteriores.
Por tanto
$$
                 s<h_m\le K_{j+1}-H_j\le s+v ,
$$
donde la última desigualdad es (3).
La esquina $(L,a)$, si se conservó, cabe en el nuevo rectángulo de primera anchura $L$.
Queda probado el regreso.
Los extremos auxiliares siempre se cubren con los nuevos extremos.

## 6. Varias rectas

Durante cada bloque mantenga fijas dos palabras laterales de puntos anteriores, no pertenecientes a la recta activa.
Cada letra es individual porque las demás rectas que tocan el centro e incluyen puntos anteriores no contienen dos de ellos en $T$.
En efecto, una recta interna posterior no puede tocar en dos puntos la unión actual por (1).
Una anterior no contiene el centro nuevo.

Ponga la sección local del §5 entre ambas palabras.
Con masas laterales $P,Q$, una esquina local $(x,y)$ se convierte en $(P+x,Q+y)$.
Incluya también las esquinas ordinarias de los cortes en las palabras laterales, con las dos fronteras de la parte local cuando sean cortes propios.
Estas fronteras corresponden a los extremos auxiliares del §3.

La cuenta del numerador se mantiene.
En la parte local las sumas de anchuras de esquinas y valles aumentan en $P+Q$.
Las letras laterales conservan sus valles ordinarios.
Las posibles continuaciones coinciden exactamente con la esquina anterior porque las palabras laterales se mantienen fijas.
Las inclusiones locales bastan y los cortes de las palabras laterales conservan su valor o avanzan en el peso del centro anterior.
En cualquier bloque se pueden intercambiar los dos ejes transversales, invirtiendo simultáneamente el orden de lectura.

### Cambio de bloque

Describimos la operación antes de la posible inversión del bloque siguiente.
En la última fila local sea $z$ el punto que se está insertando.
Hay que soltar todos los puntos de la recta activa, incluido $z$, pues el bloque siguiente usa a lo sumo uno.
No se mueven las palabras laterales preexistentes.
Entre ellas se colocan una lista de individuales, la nueva lista exterior y otra lista de individuales.
Se usan los siguientes dos casos.

1. Si la última fila era una $F$, ponga $z$ a la izquierda de la nueva lista exterior y todos los demás puntos de la recta a su derecha.
   La nueva lista exterior debe ser creciente.
   El corte $F_j$ tiene testigo en $w_z+X_j$, donde $X$ es el perfil nuevo.
   En efecto $X_j\le F_j$ y la diferencia no supera $w_z$.
   La frontera de primera anchura $L$ se apoya en la nueva de primera anchura $w_z+L$.
2. En los demás casos use una nueva lista exterior decreciente.
   La fila antigua tiene $e=0$ en caso de preparatoria o $H$ con rayo final.
   En caso de $G$ final de cola o de $H$ de la segunda rama, use su $e$ del §5.
   Ponga a la izquierda los puntos de la recta que suman $e$, es decir, ninguno, el centro de $F$ o los centros de $F,G$, respectivamente.
   Los restantes, incluido $z$, van a la derecha.
   La nueva lista exterior de perfil $X$ domina la antigua de perfil $Y$.
   En efecto $Y$ es creciente salvo en la primera preparatoria, cubierta por el §4.
   Cada $e+Y_j$ se apoya en $e+X_j$ por §3.
   La posible esquina de primera anchura $L$ y segunda $a$ cabe en $(e+L,a+w_z)$.

En ambos casos cada grupo de puntos liberados puede disponerse en cualquier orden individual.
Solo se usaron sus masas totales y los cortes añadidos no perjudican.
Los dos extremos de la región entre las palabras laterales usan los nuevos extremos.

Si hay un punto común con el bloque siguiente, colóquelo junto a la lista exterior en el lado que le tocó.
Esa letra será la única de su recta antes de insertar el primer punto nuevo del siguiente bloque.
Si quedó a la izquierda, refleje el sentido de lectura para trabajar con esa letra a la derecha.
Para ello intercambie las dos palabras laterales e invierta el orden interno de cada una.
En las coordenadas globales no cambia la posición de sus letras.
Si no hay punto común, basta conservar el sentido.

En el sentido elegido, cuando se necesita un perfil creciente se usa una preparatoria y cuando se necesita uno decreciente se empieza directamente en $F$.
Si hubo reflexión se invierten las dos exigencias de orden al pasar de un sentido al otro.
El resto de los individuales, sin el posible punto común, forma las nuevas palabras laterales junto con las anteriores.
Como (1) garantiza que la posible intersección procede del bloque que acaba de abrirse, no se necesita rescatar ninguna letra del interior de esas palabras.

Se decide el orden de los bloques de $T$ y de sus centros antes de ejecutar las inserciones exteriores.
El primer centro de $T$ determina la entrada del §4 y las elecciones posteriores no la alteran.

Por inclusión entre secciones y el cálculo de las series, cada losa aporta la serie de la contracción multiplicada por el factor de espesor.
La serie total es entonces la pedida por borrado y contracción.
Las esquinas ordinarias producen maximales solo en el grado requerido.
Cada esquina continuada tiene una copia en la losa anterior y no produce un maximal de grado inferior.
Se demuestra TELX1.

## 7. Control auxiliar

El [programa](ternas_y_lineas.py) comprueba el lema, las transiciones y los numeradores de las cajas frente a las incidencias.
Se ensayan 4 080 ternas de listas y 144 geometrías ponderadas con una o dos capas.
Se verifican 36 132 inclusiones y 37 656 maximales, con 329 continuaciones de esquina y 31 cambios de orientación.
Los ejemplos no intervienen en las pruebas.
Véase el [registro](ternas_y_lineas.log).

Para reproducir el control use Python 3.10 o posterior con las aserciones activas.

~~~sh
python3 -B ternas_y_lineas.py | diff - ternas_y_lineas.log
~~~
