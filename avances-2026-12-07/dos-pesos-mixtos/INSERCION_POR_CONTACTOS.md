# Inserción por contactos en un disco de flujos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Marcas de una inserción

Use el criterio de [Flujos de caras](FLUJOS_DE_CARAS.md), abreviado FC.
Sea $Q$ simple de rango tres con pesos positivos enteros que suman $n$.
Parta de un disco para $Q$ que cumple FC, (1) y (2).
Agregue un punto $p$ de peso entero $f>0$ en una extensión simple $N$.
El rango sigue siendo tres.
Los rayos de $p$ agrupan los puntos antiguos por recta incidente.
Denote por $g_1,\ldots,g_s$ sus masas, sin incluir el peso nuevo.
Hay $s\ge2$ y $\sum_j g_j=n$.

Llamamos perfil a la suma de $t^{M_F}$ menos la de $t^{d_e}$ sobre aristas internas.
El cambio pedido en el perfil es
$$
           \sum_{j=1}^s\big(t^{g_j+f}-t^{g_j}\big)-(s-1)t^f.             \tag{1}
$$
En los rayos de varios puntos la recta antigua aumenta su masa en $f$.
En un rayo de un solo punto aparece una recta de masa $g_j+f$.
Entonces el punto antiguo tiene una incidencia adicional de masa $g_j$.
Por último el punto nuevo pertenece a $s$ rectas.
Esto prueba (1).

Se pueden subdividir libremente las aristas del borde en longitudes enteras positivas.
No se altera el disco como certificado, pues no cambia ningún corte ni el perfil.
Para cada $g_j$ elija una marca distinta de alguna de las clases siguientes.

- Una cara de masa $g_j$.
- Una arista interna de peso $g_j$.
- Una arista del borde de peso $g_j$.

Las elecciones usan solamente las masas.
Por ejemplo, una cara puede servir para un rayo de un punto.
Dos marcas se tocan si contienen un mismo vértice del disco.
Una marca toca un arco del borde si contiene un vértice de ese arco.
Se cuentan también los extremos de los arcos.

**Criterio candidato a mano.**
Si el grafo de contactos de las marcas es conexo y toca los tres arcos,
se obtiene un certificado para el dual de la expansión de $N$.
Sirve la misma construcción para todo $f$.
Además esta condición es necesaria para la regla de inserción del §2 cuando $f\ge n$.
La afirmación de necesidad se refiere únicamente a esa regla, con disco y marcas fijados.

## 2. Regla de inserción y cortes exactos

**Disco auxiliar.**
Para una marca de arista duplique esa arista conservando el peso en ambas copias.
Se inserta entre ellas una cara temporal de dos lados, de masa $g_j$.
La marca pasa a ser esa cara.
En el borde la copia externa conserva el arco y la otra es interna.
Quedan $s$ caras marcadas.
Denote por $M_F$ las masas antes de incrementarlas, incluidas las de dos lados.

En el disco auxiliar hay todavía tres repartos con los totales antiguos.
En cada arista duplicada se mantienen los envíos a las caras antiguas.
La cara temporal recibe los dos envíos complementarios y suma $g_j$ en cada color.
En el borde se combina la copia exterior con el complemento de la interior.
De ahí que todas las holguras
$$
              h_i(U)=\sum_{F\in U}M_F-D(U)-B_i(U)
$$
sean no negativas, en la notación de FC.
No aplicamos al disco auxiliar el teorema de dibujo.
Hay igualdades entre el peso de una arista y la masa de su cara temporal.

**Aumentos.**
Se permite la siguiente operación en cualquier vértice.
Sepárelo en dos vértices unidos por una arista interna nueva de peso $f$.
Se reparten las incidencias en dos intervalos consecutivos del orden local.
La arista nueva, llamada enlace, debe separar dos caras distintas.
Esto equivale a trazar una cuerda entre esas caras en el orden local.
Si el vértice está en el borde, una copia conserva las dos incidencias del borde.
En la otra las incidencias antiguas son interiores.
Se permiten varios enlaces con cuerdas sin cruces en el mismo vértice antiguo.
Todos los extremos nuevos se identifican con el vértice original al contraer los enlaces locales.

En cada arco $i$ agregue exactamente una arista de borde de peso $f$.
Se hace alargando una esquina de una cara incidente a un vértice del arco.
Se divide ese vértice en dos sobre el borde, repartiendo las incidencias consecutivamente.
La cara que recibe el lado nuevo es la raíz del color $i$.
En una esquina común pueden alargarse ambos arcos, respetando el orden del borde.

Se exigen $s-1$ enlaces.
Aumente en $f$ la masa de cada cara marcada.
No se cambia ninguna otra masa ni se agregan caras después del disco auxiliar.
Se exige que resulte un disco con los requisitos topológicos de FC.
En particular cada cara debe terminar con un ciclo simple de al menos tres lados.
El perfil cambia exactamente en (1).
Cada marca de arista agregó una cara y una arista interna de igual masa.
Los otros cambios corresponden a los aumentos y los enlaces.
Cada arco del borde suma ahora $n+f$.

**Cortes.**
Para una elección de enlaces y raíces sean

- $b(U)$ la cantidad de enlaces con ambas caras en $U$,
- $r_i(U)$ el indicador de pertenencia a $U$ de la raíz del color $i$,
- $c(U)$ la cantidad de marcas en $U$.

La condición exacta de cortes es
$$
               f\,\big(b(U)+r_i(U)-c(U)\big)\le h_i(U)                 \tag{2}
$$
para todo $U,i$.
Es la sustitución directa en FC, (2).
La única desigualdad estricta de masas pendiente es $f<M_F$
en las caras no marcadas incidentes a enlaces.
Las demás se conservan o se vuelven estrictas al incrementar las marcas.
Así, para cada elección, los pesos admitidos son todos los positivos hasta cierto límite.
El límite puede ser cero o infinito.
Para calcularlo basta tomar el mínimo de las cotas estrictas y las de (2).
En (2) solo cuentan los paréntesis positivos.

## 3. Suficiencia de los contactos

Trabaje en el disco auxiliar del §2.
El contacto entre marcas sigue significando tener un vértice en común.
No se necesitan posiciones euclidianas.

En cada vértice interior ordene cíclicamente las caras marcadas incidentes.
En un vértice del borde ordénelas linealmente, desde la arista entrante hasta la saliente.
Use el mismo recorrido del borde que en FC.
Conecte marcas consecutivas mediante cuerdas en ese orden.
En el orden cíclico puede omitirse la última conexión para tener un camino local.
Si hay menos de dos marcas incidentes no se usa ninguna cuerda.
Las cuerdas locales no se cruzan.

La unión de los caminos locales conecta todas las marcas por la hipótesis.
Conserve solamente las cuerdas de un árbol abarcador de las marcas.
Para cada arco elija un vértice donde haya contacto.
Use como raíz una marca extrema del orden local.
Si dos arcos eligen la misma esquina, use la primera y última marca, respectivamente.
Si solo hay una, sirve para ambos.

Detallamos la realización por divisiones.
Cada cuerda conservada separa el intervalo entre dos marcas consecutivas.
Separe esos intervalos uno por uno, dejando las demás incidencias en la copia central.
La cuerda pasa a ser un enlace.
Los intervalos solo se tocan en las caras extremas.
Cuando dos consecutivos fueron elegidos, esa cara recibe lados por los dos enlaces.
En los vértices del borde, las dos aristas externas permanecen en la copia central.
Las marcas extremas todavía tocan esa copia.
Agregue allí las aristas de raíz en el orden indicado.

Estas operaciones preservan el disco.
Localmente se reemplaza un vértice por un árbol, con incidencias en el orden anterior.
En cada cara se sustituye la esquina por el camino entre sus dos incidencias antiguas.
Ese camino es simple y las sustituciones en vértices originales distintos son disjuntas.
Por tanto las fronteras de caras siguen siendo ciclos simples.
Las caras temporales reciben al menos un lado nuevo porque el árbol conecta $s\ge2$ marcas.
El borde también conserva su ciclo simple y cada enlace separa dos caras distintas.

En un subconjunto de caras, los enlaces internos forman un bosque sobre las marcas presentes.
Si $c(U)>0$ entonces $b(U)\le c(U)-1$.
Si $c(U)=0$ se tiene $b(U)=r_i(U)=0$.
En ambos casos el paréntesis de (2) no es positivo.
No hay enlaces incidentes a caras sin marcar.
Así el mismo árbol sirve para cualquier peso nuevo y se aplica FC. $\square$

**Observación para perfiles generales.**
Parta de una red con sitios que cumple los dos momentos de FC, (3).
Tome las masas geométricas de la red.
Suponga estrictas las desigualdades $d_e<M_F$ en cada incidencia de arista interna.
Los repartos de FC, §5, dan los cortes.
Use cualesquiera marcas conexas con las masas indicadas y contacto con los tres arcos.
El cambio (1) agrega $f$ al primer momento.
El segundo momento aumenta en
$
          \sum_j(2g_jf+f^2)-(s-1)f^2=2nf+f^2.
$
Así se conservan los momentos con parámetro $n+f$.
El argumento anterior da un disco con los cortes correspondientes.
FC, §§2 a 4, da una nueva red con el perfil modificado.
Se aplica [Redes oblicuas](REDES_OBLICUAS.md), §1, por la igualdad cuadrática.
Todo esto vale incluso cuando el perfil inicial no proviene de una matroide.

## 4. Necesidad para pesos grandes

Primero, toda cara del disco original tiene masa menor que $n$.
Por FC la masa se realiza geométricamente como $n$ menos la suma de mínimos coordenados.
Por tanto no supera $n$.
Tampoco puede valer $n$.
En efecto, las aristas internas pesan estrictamente menos que las caras adyacentes.
Así el coeficiente de $t^n$ en el perfil contaría todas las caras de masa $n$.
Pero vale cero pues $Q$ tiene rango tres.
Las caras temporales también tienen masa menor que $n$, porque $s\ge2$.

Fije $f\ge n$ y suponga una inserción válida por la regla del §2.
Todo enlace une dos marcas por desigualdad estricta de masas.
Toda cara raíz absorbe al menos $f$ en ese color.
Por tanto lleva una marca.
En consecuencia las marcas tocan los tres arcos en el disco inicial.
Basta probar que los enlaces conectan todas las marcas.
Cuando $s=2$ el único enlace ya lo hace.

Suponga que el grafo de enlaces es disconexo.
Para cualquier componente con conjunto de caras $U$ se cumple
$$
                    h_i(U)\le\sum_{F\in U} M_F<n\le f ,
$$
pues las masas iniciales de todas las marcas suman $n$.
Así (2) exige $b(U)+r_i(U)\le c(U)$ para los tres colores.
Por conexidad interna se tiene $b(U)\ge c(U)-1$.
Como en total hay $s-1$ enlaces, existe una sola componente árbol.
Las demás tienen tantos enlaces como marcas y contienen exactamente un ciclo cada una.
Las raíces de los tres colores deben estar en la componente árbol.

Construya tres repartos nuevos usando sin cambios los envíos del disco auxiliar.
En el árbol dirija los enlaces alejándose de la raíz de cada color.
Cada enlace envía todo su peso de ese color a la llegada.
La raíz recibe su incremento mediante la arista de borde correspondiente.
En las otras componentes oriente el ciclo circularmente y las ramas alejándose del ciclo.
Así cada marca recibe su incremento en cada color.
Esto vale también para ciclos de dos enlaces paralelos.
Se obtienen repartos válidos en el disco final.
Pero cambiar el sentido de un ciclo en un color daría otro reparto.
Contradice la unicidad de FC, §6.
Luego los enlaces conectan las marcas y forman un árbol.

Cada enlace une dos marcas en un mismo vértice antiguo.
Esto prueba la necesidad de los contactos. $\square$

## 5. Movimiento de los vértices y cálculo del umbral

Fije todas las elecciones combinatorias del §2, incluidas las posiciones de las raíces.
Suponga posible la inserción para algún entero positivo.
Por (2) también es posible para $f=1$.
Sobre el grafo final considere los repartos $q(1)$ para peso uno.
Denote por $q(0)$ los del disco auxiliar, extendidos por ceros en las aristas nuevas.
Los índices de $q$ recorren las incidencias y los colores.

**Proposición candidata a mano.**
Para todo peso permitido $f$ los repartos son
$$
                        q(f)=q(0)+f\big(q(1)-q(0)\big).                  \tag{3}
$$
Cada vértice final proviene de un vértice $v$ antiguo.
Su posición tiene la forma $v+f e_i$ para algún índice fijo $i$.
Cada terna antigua queda fija o cambia en una sola componente por $\pm f$.

El peso máximo es el mínimo de la lista siguiente.
El mínimo vacío se interpreta como infinito.

- $M_F-1$ para cada cara no marcada incidente a un enlace.
- $q_a(0)$ para cada componente $a$ de incidencia antigua con $q_a(1)<q_a(0)$.

En particular la condición de contactos es necesaria si $f>\max_e d_e$.
El máximo considera las aristas internas del disco auxiliar y se toma cero si faltan.

**Demostración.**
La interpolación entre $q(0)$ y una solución para $f$ produce una solución en uno.
Por unicidad en FC, §6, esto prueba (3).
En cero se contraen los lados de peso cero y se identifican las aristas duplicadas.
Los desplazamientos de FC, (4), coinciden entonces con los antiguos.
La posición inicial sobre el borde también recupera la anterior.
Por linealidad basta probar la afirmación sobre vértices para $f=1$.

Todo camino del grafo final se proyecta sobre un recorrido antiguo al contraer.
Su longitud no aumenta.
Cada lado del triángulo se proyecta en el correspondiente lado antiguo.
La interpretación por distancias de FC, §6, muestra que ninguna coordenada disminuye.
Las coordenadas son enteras y su suma aumenta en uno.
Esto prueba el desplazamiento por $e_i$.

En una incidencia antigua de peso $d$ cada terna tiene mínimo cero y máximo $d$.
Esto vale también para las del disco auxiliar, por la construcción con complementos.
El promedio de las ternas en cero y uno tiene los mismos extremos.
En efecto, da un reparto para peso $1/2$.
Se aplica FC tras duplicar todas las masas, pues los momentos y cortes se conservan.
Por tanto hay una posición común del mínimo y otra del máximo.
Solo puede cambiar la tercera componente.
Por FC, (4), su variación tiene el valor absoluto de una variación del desplazamiento.
Ese desplazamiento cambia por una diferencia de vectores unitarios.
Así cada variación no nula vale $\pm1$.

En (3) las únicas restricciones son no negatividad y desigualdades estrictas de masas.
Las ecuaciones de reparto son lineales y se conservan.
Por tanto la lista del enunciado da el umbral.

Finalmente si $f>\max_e d_e$ ninguna incidencia antigua puede disminuir.
Por complementariedad ninguna puede aumentar.
Cada cara no marcada está ya llena en los tres colores.
No puede recibir una raíz ni tener un enlace.
En efecto, cualquier enlace envía todo su peso en algún color a cada cara incidente.
En una componente $U$ de enlaces sobre marcas, el balance nuevo exige
$b(U)+r_i(U)=c(U)$ para los tres colores.
La prueba final del §4 da entonces el árbol y los contactos. $\square$

## 6. Una inserción sin contactos conexos

Use el uniforme simple $U_{3,4}$ con pesos uno.
Agregue un punto con rayos de masas $(2,1,1)$.
Por ejemplo, una pareja forma una recta con el punto nuevo.
Fije $f=1$.

Dibuje $T_4$ en las dos primeras coordenadas.
Use seis cuadrados unitarios con vértices inferiores izquierdos
$$
 (0,0),(0,1),(0,2),(1,0),(1,1),(2,0).
$$
Denote sus caras por $0,\ldots,5$ en ese orden.
Para completar el triángulo agregue a cada cuadrado de $i+j=2$ el triángulo inmediato derecho.
Sus vértices son $(i+1,j),(i+2,j),(i+1,j+1)$.
Al cuadrado $2$ agregue también el triángulo superior.
Subdivida el borde en segmentos unitarios.
Las seis caras tienen masa dos y las ocho aristas internas tienen peso uno.
Así el perfil es $6t^2-8t$, el del uniforme.

Marque la cara $2$ y las dos aristas

- de $(1,1)$ a $(1,2)$, que da la cara temporal $6$,
- de $(0,0)$ a $(0,1)$, que da la cara temporal $7$.

Esta última marca no toca ninguna de las otras dos.
Agregue los enlaces $1,7$ en $(0,1)$ y $2,6$ en $(1,2)$.
Elija como raíces las caras $2,1,7$ en $(1,3),(0,2),(0,0)$ respectivamente.
Se usa el orden de arcos de FC.
Son cinco operaciones sobre vértices distintos.
Los enlaces separan los intervalos interiores entre las caras indicadas.
Cada cara temporal gana al menos un lado.
La cara $1$, sin marca, recibe una raíz y tiene un enlace.

Ordene las aristas internas finales por sus caras incidentes como sigue.
Se indican debajo las ternas enviadas a la primera cara.
La segunda recibe la terna complementaria.
$$
\begin{array}{c|cccccccccccc}
  &01&12&03&16&64&34&42&35&54&07&17&26\\ \hline
 q(1)&110&100&101&100&101&110&110&101&110&010&001&001
\end{array}
$$
Sobre los arcos iniciales del disco auxiliar las caras son
$(5,4,2,2)$, $(2,2,1,7)$ y $(0,3,5,5)$.
Incluyendo las raíces se comprueban los totales exigidos.
En el disco auxiliar $12$ enviaba $110$ y $16$ enviaba $101$.
Las demás ternas antiguas no cambian.
Por el §5 el máximo es uno.

La separación se refiere a las marcas fijadas.
No impide elegir otras marcas que funcionen para todo peso.

Multiplique por $c$ todas las masas antiguas y todos los vértices, con $c$ entero positivo.
El reparto exhibido se multiplica por $c$ para el peso nuevo $f=c$.
Entonces funcionan todos los enteros $1\le f\le c$, por (2).
Como $\max_e d_e=c$, el §5 prohíbe pesos mayores.
La desigualdad estricta del último enunciado del §5 es necesaria.

## 7. Controles ilustrativos

El [programa](control_insercion_por_contactos.py) requiere Python 3.10 o posterior.
Consulte el [registro](insercion_por_contactos.log).
Las pruebas anteriores son a mano.

El programa ejecuta las separaciones de vértices en el orden local.
Controla los ciclos simples de caras y borde.
Calcula el umbral por todos los cortes.
Calcula posiciones por distancias a los lados y comprueba las ternas de cada incidencia.
Compara ambos umbrales y verifica el perfil, (3) y los desplazamientos.

- Use $U_{3,3}$ con pesos $x,y,z$ de uno a cinco.
  Tome el sitio $(x,y,z)$ en coordenadas completas.
  Únalo con $(0,x+y,z)$, $(x,0,y+z)$ y $(x+z,y,0)$.
  Se ensayan tres reglas.
  La primera marca las tres aristas internas.
  La segunda marca la cara de masa $x+y$ junto a la tercera esquina.
  También marca la arista interna de peso $z$.
  La tercera marca tres aristas consecutivas del primer arco, de pesos $y,x,z$.
  Los 375 umbrales son infinitos.
  Se comprueban los pesos nuevos $1,n,n+1,7n+2$.
- Se ensaya el ejemplo del §6 con factores $c$ de uno a 32.
  En todos se obtiene el máximo $c$ y se prueban $f=1,c$.
