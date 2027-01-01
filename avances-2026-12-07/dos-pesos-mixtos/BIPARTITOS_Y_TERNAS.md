# Dos familias de ternas por grafos bipartitos

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Enunciado

Tomemos una simplificación de rango tres con pesos enteros positivos arbitrarios.
Supongamos que cada recta larga tiene exactamente tres puntos.
Llamamos larga a una recta de al menos tres puntos.

**Teorema candidato BPTX1.** Supongamos que las ternas se pueden colorear con dos colores.
En cada color pedimos que sus ternas sean disjuntas dos a dos.
Entonces el vector $h$ de independencia del dual de la expansión es una O-sucesión pura.

No se exige abundancia de centros ni restricciones sobre los pesos.
Un ejemplo toma como puntos las aristas de un grafo cúbico bipartito simple conexo.
Sus ternas son las estrellas de los vértices.
Las demás parejas dan rectas de dos puntos.
Dos estrellas distintas tienen a lo sumo una arista común.
Los dos lados de la bipartición dan los dos colores.

Usaremos [Particiones planas](PARTICIONES_PLANAS.md), PPLX1.
Basta separar los puntos en tres listas lineales.
Cada terna debe tener una entrada por lista.
Las ternas deben ser incomparables dos a dos en el orden producto.
Dentro de cada lista queda un uniforme.

## 2. Pasar a un grafo cúbico

El grafo de intersección tiene un vértice por terna.
Dos vértices son vecinos cuando las ternas tienen un punto común.
El grafo es bipartito por hipótesis.
Cada punto está en a lo sumo dos ternas.
Cada arista representa exactamente un punto y cada grado es a lo sumo tres.

Completémoslo a un grafo cúbico bipartito simple.
Tomemos tres copias con su bipartición original y otras tres con la bipartición invertida.
Numeremos cada grupo de copias módulo tres.
Si un vértice tiene grado $k$, conectemos su copia original $i$
con sus copias invertidas $i+j$ para $0\le j<3-k$.
Los nuevos grados son tres y no hay aristas repetidas.
En la primera copia original asociemos a cada arista nueva incidente
uno de los puntos que solo aparecen en su terna.
Los asignamos biyectivamente en cada vértice.

El lema siguiente permitirá ordenar todas las aristas del grafo ampliado.
Restrinjamos después las listas a las aristas que representan puntos en la primera copia.
Toda terna inicial conserva sus tres aristas.
Los puntos sin terna pueden insertarse libremente.
Si no hay ternas, repartamos los puntos en tres listas no vacías.
Por PPLX1 esto probará BPTX1.

## 3. Ordenar las estrellas

**Lema candidato BPTX2.** Las aristas de cualquier grafo cúbico bipartito simple finito
se pueden repartir en tres listas ordenadas.
Cada estrella tiene una arista por lista y las estrellas forman una anticadena.

Basta resolver cada componente.
En la primera y tercera listas concatenamos componentes en un orden fijo.
En la segunda usamos el orden opuesto.
Estrellas de componentes distintas quedan incomparables.

Sea $G$ una componente conexa.
Por Hall, existe un emparejamiento perfecto.
En efecto, las tres aristas por vértice de un lado fuerzan suficientes vecinos.
Quitándolo quedan ciclos pares, que se descomponen en otros dos emparejamientos perfectos.
Los tres emparejamientos serán las listas.
Llamamos color de arista a la lista correspondiente.

Consideremos el espacio real $F$ de etiquetas $f(e)$ de aristas
cuya suma en cada estrella es cero.
Como el grafo es bipartito, cada ciclo simple es par.
Alternar $1,-1$ en sus aristas y usar cero fuera da un vector de $F$.
Dos aristas son equivalentes si tienen siempre el mismo valor en $F$.
Solo pueden ser equivalentes aristas del mismo color.
En efecto, cualquier asignación constante por color de suma cero pertenece a $F$.
Además, un ciclo simple que usa una arista usa todas sus equivalentes.

Elijamos $f\in F$ que separe todas las clases.
Solo debemos evitar una unión finita de hiperplanos propios.
Ordenemos cada lista por $f$ creciente, dejando libres los empates.
Los tres valores de cada estrella suman cero.
Por tanto dos estrellas con valores distintos ya son incomparables.

Llamemos gemelos a dos vértices distintos con la misma terna de valores por colores.
Toda arista de uno tiene su equivalente en el otro.
Cualquier ciclo simple por uno pasa también por el otro.

## 4. Separación en tres ramas

Sean $v,w$ gemelos.
El grafo se divide en tres ramas entre $v$ y $w$.
Sus interiores son disjuntos y no hay aristas entre interiores distintos.
Cada rama usa una arista en cada extremo.
Se admite una rama formada por la sola arista $vw$.

En efecto, ninguna arista de $G$ es puente.
Pertenece al ciclo de su color con cualquier segundo color.
Cada componente de $G-\{v,w\}$ tiene a lo sumo una arista hacia $v$.
Dos permitirían cerrar un ciclo por $v$ evitando $w$.
Vale lo mismo hacia $w$.
Por conexión y ausencia de puentes tiene exactamente una hacia cada uno.
Así se obtienen las tres ramas.

Toda arista de una rama pertenece a un camino simple entre sus extremos
o a un ciclo contenido en el interior.
Para verlo tomemos cualquier ciclo simple que la use.
Si sale del interior debe pasar por $v,w$ usando esa rama.
En este caso podemos cerrar el camino con cualquiera de las otras dos ramas.
Por tanto ninguna clase de equivalencia cruza de una rama a otra.
Podemos elegir un ciclo por la arista que evite las aristas de otra rama prefijada.

Ningún tercer vértice es gemelo de $v$.
En efecto, basta cerrar un ciclo usando las dos ramas que evitan ese vértice.
Asimismo cualquier otra pareja de gemelos está dentro de una sola rama.
Desde un vértice interior podemos elegir una arista incidente
y un ciclo por ella que evite cualquier otra rama prefijada.

## 5. Desempatar sin crear comparaciones

Construyamos un grafo auxiliar bipartito.
En un lado ponemos las parejas de gemelos.
En el otro ponemos las clases de aristas equivalentes.
Conectamos cada pareja con la clase de cada color donde sus aristas son distintas.
Cada pareja tiene al menos dos vecinos, pues $G$ es simple.

Este grafo auxiliar es un bosque.
En efecto, al quitar una pareja, las clases vecinas pertenecen a ramas distintas.
Las aristas de contacto de una misma rama tienen el mismo color.
Para justificarlo, sus clases no salen de la rama
y cada arista en $v$ es equivalente a una arista en $w$.
Cada otra pareja pertenece a una sola rama, junto con todas sus clases vecinas.
Ningún camino residual conecta dos vecinos de la pareja eliminada.
Esto excluye cualquier ciclo.

En cada árbol auxiliar tomemos por raíz una clase.
Ordenemos arbitrariamente las aristas de esa clase.
Recorramos el árbol desde la raíz.
Al llegar a una pareja ya está fijada una comparación estricta por su clase madre.
En una clase hija ordenemos las dos aristas correspondientes con el signo opuesto.
Completemos el orden de esa clase libremente.
Ordenemos también las demás clases hijas sin restricciones.
Cada clase se ordena una sola vez.
Todas las parejas de gemelos quedan incomparables.
Las desigualdades estrictas previas por $f$ se mantienen.
Esto prueba BPTX2 y completa BPTX1. $\square$

## 6. Control auxiliar

En el [programa](bipartitos.py) usamos ciclos fundamentales de un bosque generador.
Para cada arista fuera del bosque tomamos su ciclo con signos alternos.
Damos a los ciclos potencias sucesivas de tres y sumamos.
Esto separa todas las clases.
En efecto, esos ciclos generan $F$ porque eliminan las etiquetas fuera del bosque.
En un bosque todas las etiquetas restantes son cero, retirando hojas.
Las diferencias de dos coordenadas en cada ciclo valen de menos dos a dos.
Por tanto el mayor término no nulo domina la suma de los anteriores.

Fijamos el primer emparejamiento como la identidad.
Para cada tamaño por lado de tres a seis tomamos las otras dos permutaciones sin orden.
Exigimos aristas disjuntas entre emparejamientos.
Son 10 929 ensayos de listas, contando también grafos isomorfos.
En ellos no hubo parejas de gemelos.
Agregamos dos familias con ramas construidas abriendo una arista de $K_{3,3}$.
Intercalamos parejas en serie hasta tener trece.
En cada ensayo comprobamos directamente la incomparabilidad de todas las estrellas.

Reproducí el [registro](bipartitos.log) con Python 3.12 y aserciones activas.

~~~sh
python3 -B bipartitos.py | diff - bipartitos.log
~~~
