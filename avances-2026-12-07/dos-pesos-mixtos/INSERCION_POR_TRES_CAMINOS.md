# Inserción por tres caminos sobre polígonos truncados

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Objetivo

Trabajamos con la partición de [Polígonos truncados](POLIGONOS_TRUNCADOS.md).
Su perfil es la suma de $[M]-\sum_i[d_i]$ sobre las piezas.
El triángulo $T_n$ tiene coordenadas no negativas de suma $n$.
Una pieza de mínimos $b$ y masa $M=n-\sum_i b_i$ tiene cotas superiores $p_i=b_i+M-d_i$.
Sus lados superiores no admiten vértices intermedios.
Se permiten subdivisiones de los inferiores.

Queremos insertar un punto nuevo de peso entero $a>0$.
Los rayos del punto nuevo agrupan a los antiguos con masas $g_1,\ldots,g_h$, de suma $n$.
El cambio de perfil que se necesita es
$$
         [a]+\sum_{q=1}^h\big([g_q+a]-[g_q]-[a]\big).                  \tag{1}
$$
En efecto, un rayo con dos o más puntos antiguos reemplaza el símbolo de su recta.
Un rayo con un único punto antiguo crea una recta e incrementa en uno la cantidad de rectas por ese punto.
Las dos operaciones suman $[g_q+a]-[g_q]$.
El nuevo punto da la corrección $-(h-1)[a]$.

## 2. Reglas del recorrido

Para los recorridos admita también todos los puntos enteros del borde exterior como vértices auxiliares.
No pueden partir un lado superior en su interior relativo.

Elija como centro una pieza de la partición o uno de sus vértices, admitiendo el borde.
Para una pieza central $C$ use sus mínimos $b$. Registre $M_C$ como primer grupo.
Para un vértice $b$ no registre ningún grupo inicial.

Para cada eje $i$ trace un camino que disminuye la coordenada $i$ desde $b_i$ hasta cero.
Las otras dos coordenadas, llamadas $j,k$, no decrecen.
Se parte de cualquier vértice de la partición en el lado inferior $i$ de $C$, incluso si es un punto.
Si el centro es un vértice se parte directamente de él.
Con $b_i=0$ no hay pasos.
Cada paso es de uno de los tipos siguientes.

1. **Por lados.** Avance por el vector $s(e_j-e_i)$ con $s>0$ entero, o intercambie $j,k$.
   El segmento debe estar contenido en un único lado inferior $k$ de una pieza.
   Empieza y termina en vértices de la partición.
   Puede atravesar vértices intermedios de ese lado.
2. **Por una pieza $D$.** Se exige $d_i(D)=0$.
   Desde el único punto de coordenada $i$ máxima de $D$ vaya en línea recta a cualquier vértice sobre su lado inferior $i$.
   Tome $s=M_D$.
   El recorrido incluye el uso de toda la pieza, incluso si el segmento resulta ser uno de sus lados.

Registre $s$ como grupo en cada paso.
Todos son positivos y el total de los grupos, incluido el inicial si corresponde, es $n$.
Las elecciones para los tres caminos son independientes.
El camino $i$ después de su origen tiene $x_i<b_i$ y las otras coordenadas al menos iguales a sus mínimos $b_j,b_k$ centrales.
Lo mismo vale en el interior de cada pieza usada por él.
Las piezas usadas por pasos distintos del mismo camino tienen interiores en franjas disjuntas de coordenada $i$.

**Teorema candidato a mano.**
Si los grupos del recorrido coinciden con los de los rayos como multiconjunto de masas, hay una partición de $T_{n+a}$ con el perfil requerido, para todo peso $a$.
La partición inicial debe tener el perfil correcto antes de la inserción.
Cabe iniciar la construcción con una recta entera de masa $n$, representada por el triángulo único de perfil $[n]$.
En la primera inserción fuera de esa recta los grupos son sus puntos.
La misma cuenta (1) vale entonces porque había una única recta por cada punto antiguo.

## 3. Las piezas nuevas

Usamos sumas de Minkowski. Escriba $J_i$ para el segmento de extremos $ae_j,ae_k$.
Se hacen las siguientes operaciones.

- Reemplace el centro por su suma con $T_a$. Si era un vértice se obtiene $b+T_a$.
  Para una pieza central aumente $M$ en $a$, dejando $b$ y los tres $d_i$ fijos.
- En un paso por lados, agregue la suma del segmento recorrido con $J_i$.
- En un paso por una pieza $D$, reemplácela por $D+J_i$.
  Aumente $M_D$ y $d_i(D)$ en $a$, dejando fijos los demás datos.
- Las demás piezas solo se trasladan por un vector $ae_j$ para un eje adecuado.

Los parámetros indicados se verifican por cortes de coordenada constante, o tomando los extremos de los lados paralelos.
Para el centro, cada lado superior se traslada en su propio eje y cada inferior se alarga en $a$.
En el paso por $D$ las secciones de coordenada $i$ constante se alargan en $a$.
Cada lado superior distinto del de índice $i$ se traslada en su eje.
Los inferiores de índices $j,k$ se trasladan por $ae_k,ae_j$ respectivamente.
Las desigualdades entre los $d_i$ y la masa siguen siendo válidas.

En el paso por lados con dirección $e_j-e_i$, la pieza nueva es un paralelogramo.
Su masa es $s+a$, con $d_i=a$, $d_k=s$, $d_j=0$.
Tiene dos lados de longitud $a$ al principio y al final del paso.
El de longitud $s$ superior queda en el lado de la pieza trasladada por $ae_k$.

Por tanto una pieza central aporta el cambio $[M_C+a]-[M_C]$ y un vértice central aporta $[a]$.
Cada paso aporta $[s+a]-[s]-[a]$.
La suma es (1).

## 4. Verificación de la partición

Damos la regla exacta de traslado y comprobamos la cobertura.
Se descartan temporalmente las fronteras para trabajar en regiones abiertas.
Los cortes se toman respecto de los mínimos centrales $b$ tanto en $T_n$ como en $T_{n+a}$.

**Ninguna coordenada por debajo de $b$.**
En $T_n$ la región es el triángulo de masa $M_C$ o el punto central.
En el primer caso se compone de $C$ y tres esquinas disjuntas en sus interiores, una por $x_i>p_i(C)$.
Traslade la esquina $i$ por $ae_i$.
Se obtiene exactamente la esquina que corresponde a $p_i(C)+a$.
La pieza central agrandada cubre el resto.
Lo mismo vale para el centro puntual sin las tres esquinas.

**Dos coordenadas por debajo de $b$.**
Aumente en $a$ la tercera.
Esta regla es biyectiva entre las regiones correspondientes porque la tercera coordenada supera su mínimo central en más de $a$ en el triángulo nuevo.

**Solo $x_i<b_i$.**
Fije $x_i$. La sección con $x_j\ge b_j$, $x_k\ge b_k$ es un segmento.
El camino da un punto de corte $q$ en este segmento.
Traslade por $ae_j$ la parte con $x_j>q_j$ y por $ae_k$ la parte con $x_k>q_k$.
Queda exactamente el intervalo $q+J_i$ entre ambas partes.
Este intervalo lo llena el paralelogramo si se pasó por lados.
Si se pasó por $D$, él y las dos porciones trasladadas de la sección de $D$ forman exactamente la sección de $D+J_i$.
Esto vale también si $q$ está en uno de sus extremos.

**Coherencia.**
Las reglas de traslado coinciden al cruzar los límites artificiales de estas regiones salvo en el centro, en los caminos o en las piezas atravesadas.
En efecto, al pasar de dos coordenadas bajas a una, si $x_j=b_j$ se sigue aumentando $x_k$ salvo si el corte está justo allí.
Para pasar de una a ninguna, sobre $x_i=b_i$ se encuentra el lado inferior $i$ del centro y a sus lados las esquinas $j,k$.
El camino arranca dentro del lado, de modo que en cada esquina se mantiene la traslación correspondiente.
Para el centro puntual solo hay que considerar el punto mismo en esa transición.

Así el traslado es constante en el interior de toda pieza ajena a las operaciones.
El mismo argumento por secciones cubre los recorridos sobre el borde del triángulo, donde una de las dos porciones es vacía.
Las piezas cerradas llenan todo el triángulo porque cubren un conjunto denso y sus interiores no se superponen.

## 5. Contactos

Basta verificar que cada lado superior positivo se apoye entero en un lado inferior.
En una partición convexa eso impide cualquier vértice intermedio, pues las dos piezas ya ocupan ambos semientornos en el interior relativo.

Cada lado superior antiguo de índice $k$ y longitud positiva se traslada por $ae_k$ si pertenece al centro o a una pieza atravesada.
Para una pieza solo trasladada se usa su propio traslado.
Si no interviene ningún paso por lados sobre ese segmento, el contacto entero se conserva.
En efecto las dos piezas tienen el mismo traslado a lo largo del contacto hasta una posible ampliación del lado inferior en un vértice.
Esa ampliación no puede partir un lado superior antiguo, pues el vértice no puede ser intermedio en él.
En el caso de un paso por una pieza cuyo segmento corre sobre un lado de la propia pieza, su frontera exterior se traslada como la pieza contigua, por la regla de las secciones.

Si un paso por lados interviene en un lado superior antiguo, toma el lado entero por la condición sobre sus extremos.
El lado inferior del paralelogramo recibe el lado trasladado.
Su lado superior se apoya en un solo lado inferior trasladado porque esa era la condición del paso.
Esto incluye el caso de un paso sobre el borde, sin lado antiguo que recibir.

Por último, cada paso de índice $i$ tiene un lado superior nuevo de longitud $a$ en el origen del paso.
Lo recibe la ampliación de longitud $a$ del lado inferior al final del paso anterior, o del centro si es el primero.
Así se conserva la regla de contacto.
La aplicación de Polígonos truncados concluye la prueba. $\square$

## 6. Ejemplo y controles

Considere el plano de Fano con las rectas
$$
                 012,034,135,245,056,146,236 .
$$
Use pesos $(1,2,1,2,2,1,a)$ en ese orden.
Se puede dilatar la construcción de los seis primeros puntos por cualquier entero positivo $w$ y elegir después $a$ libremente.

Empiece por la recta $012$ en $T_4$ y haga las siguientes operaciones antes de dilatar.
Los tres primeros recorridos solo avanzan en la tercera coordenada en sentido decreciente.
Cada segmento de esos tres recorridos es un paso por lados.

- Para $3$ tome como centro el vértice $(0,0,4)$.
  El camino pasa por $(0,1,3),(0,2,2),(0,4,0)$.
- Para $4$ el centro es el triángulo de mínimos $(0,0,4)$ y masa dos.
  El camino parte de $(2,0,4)$ y pasa por $(3,0,3),(6,0,0)$.
- Para $5$ el centro es el triángulo de mínimos $(0,0,4)$ y masa cuatro.
  El camino parte de $(2,2,4)$ y pasa por $(2,3,3),(2,6,0)$.
- Para $6$ tome el vértice $(3,2,4)$.
  Los dos primeros caminos siguen lados hasta $(0,5,4)$ y $(5,0,4)$, respectivamente.
  El tercero atraviesa el triángulo de mínimos $(3,2,0)$ y masa cuatro hasta $(3,6,0)$.

Los multiconjuntos de grupos son respectivamente $(1,1,2)$, $(1,2,3)$, $(1,3,4)$ y $(2,3,4)$.
En el último paso hay tres caminos no vacíos y se utiliza una pieza entera.
La coincidencia solo se pide por masas.
Por ejemplo el centro de la inserción de $4$ tiene masa dos y por sí solo da la masa de un rayo unitario, aunque proviene del punto $3$ que en esa etapa está en un rayo no unitario.

El [control](control_insercion_por_tres_caminos.py) y el [registro](insercion_por_tres_caminos.log) comprueban los recorridos con $w=1$, $a=3$.
La partición final tiene doce piezas y ocho sitios interiores.
La serie calculada por divisibilidad tiene coeficientes
$$
                 1,3,6,10,15,20,24,24,18,8 .
$$

Como datos adicionales, desde el triángulo único con $2\le n\le6$ se probaron 839 recorridos con peso de inserción dos.
En otras 180 sucesiones de cuatro ampliaciones se probaron en conjunto 3600 opciones de peso entre uno y cuatro, contando repeticiones.
Para la muestra de cada etapa solo se tomaron en cuenta las primeras 3001 opciones enumeradas si había más.
En las 3600 opciones hubo 445 centros de pieza, 1348 pasos por piezas y 71 recorridos con tres caminos no vacíos.
Se comprobaron el recubrimiento por triángulos unitarios, la regla sobre lados superiores y la identidad de perfiles.
No se exigió que las masas de esos ensayos correspondieran a extensiones de matroides.
Los ensayos no intervienen en la prueba de los §§1 a 5.
