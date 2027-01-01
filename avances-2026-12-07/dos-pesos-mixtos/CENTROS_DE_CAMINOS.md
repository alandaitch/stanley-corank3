# Dos particiones de las mismas letras y centros de caminos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Lema de las dos particiones

Sean dos particiones de un mismo conjunto finito de letras de pesos reales no negativos a lo sumo $u$.
Asigne signo positivo a los bloques de la primera partición y negativo a los de la segunda.
Cada bloque pesa la suma de sus letras.
En cada bloque de al menos tres letras pida que, al quitar una de peso máximo, la suma restante sea a lo sumo $v$, donde $0\le v\le u$.

**Lema candidato a mano.**
Se pueden intercalar y ordenar todos los bloques, sin partir ninguno, de modo que toda suma parcial con signo pertenezca a
$$
                           [0,2u+2v].
$$
El total es cero.
No se prescribe el primer bloque.

La pregunta es una variante del [problema de existencias](https://drops.dagstuhl.de/storage/00lipics/lipics-vol057-esa2016/LIPIcs.ESA.2016.71/LIPIcs.ESA.2016.71.pdf).
El dato adicional es la partición común en letras.
El argumento usa el recorrido alternado de [Filas sueltas](FILAS_SUELTAS.md), lema 3.
El paso siguiente coordina los recorridos aun cuando cada uno tenga un saldo.

## 2. Intercalar pares por el punto medio

Considere pares reales $(a_i,b_i)$ de entradas en $[-v,v]$, con $\sum_i (a_i+b_i)=0$.
Dentro de cada par se pueden intercambiar las entradas.
Hay un orden de los pares y una elección para cada par tales que la suma hasta la primera entrada de cualquier par está en $[-v,v]$.
En particular, la suma al final de cada par está en $[-2v,2v]$.

Primero emita los pares de suma cero.
Para los restantes ponga $d_i=a_i+b_i$.
En una recta, desde cero, marque consecutivamente intervalos de longitud $d_i$ para los positivos.
En otra, desde cero, haga lo mismo con longitudes $-d_i$ para los negativos.
Use cualquier orden en cada recta.
Ambas terminan en el mismo punto.
Intercale los pares en orden creciente de punto medio de sus intervalos.
En los empates elija cualquier orden.

Al entrar en el par $i$, con saldo acumulado $s$, se tiene
$$
                              |s+d_i/2|\le v.
$$
En efecto, el valor absoluto de la izquierda es la distancia del punto medio actual al extremo alcanzado en la otra recta.
Ese extremo es uno de los más cercanos, porque se recorrieron los intervalos de la otra recta con punto medio anterior, acaso también uno empatado.
Cada intervalo mide a lo sumo $2v$.
Entre $s+a_i$ y $s+b_i$, simétricos respecto de $s+d_i/2$ a distancia a lo sumo $v$, al menos uno pertenece a $[-v,v]$.
Elija esa entrada primero. $\square$

## 3. Prueba del lema

Forme un multigrafo bipartito.
Sus vértices son los bloques y sus aristas las letras, con una incidencia por signo.
El valor de cada vértice es su masa con signo.
La suma de todos los valores es cero.

En cada vértice de grado al menos tres marque para corte todas sus incidencias salvo una de peso máximo.
Haga los cortes simultáneamente.

- Si se marcó una arista en los dos extremos, suprímala.
- Si se marcó en uno solo, mueva esa incidencia a un vértice nuevo de igual signo que el extremo cortado, con valor real cero.
- Conserve las demás aristas.

Los valores reales de los vértices antiguos no cambian.
El valor nominal será la suma con signo de las aristas que ahora inciden en el vértice.
La diferencia entre el valor real y el nominal es el resto.
En un vértice que marcó incidencias queda una sola arista.
Su resto es la suma con signo de lo que cortó, de valor absoluto a lo sumo $v$.
En un vértice nuevo el resto es el opuesto de su valor nominal, también de valor absoluto a lo sumo $v$.
En los demás el resto es cero.

Quedan caminos y ciclos, incluidos los ciclos de dos aristas.
Todo resto no nulo está en un extremo de camino.
Como los valores nominales se cancelan en cada componente, el saldo de cada camino es la suma de los dos restos de sus extremos y la suma de esos saldos es cero.

**Caminos.**
Use el §2 con estos pares de restos.
Recorra los vértices de cada camino desde el extremo elegido.
Tras cualquier prefijo propio no vacío del camino, las aristas internas al prefijo se cancelaron y solo una arista aporta su valor con signo.
Por tanto el saldo global es el del §2 hasta el primer resto de ese camino, más esa contribución de valor absoluto a lo sumo $u$.
En las uniones de caminos el saldo tiene valor absoluto a lo sumo $2v\le u+v$.
Así la lista entera queda en $[-u-v,u+v]$.
Gírela para comenzar inmediatamente después de un mínimo de las sumas parciales.
Como el total es cero, las sumas quedan en $[0,2u+2v]$.
Quite los vértices nuevos de valor cero.

**Ciclos.**
Trate cada ciclo por separado.
Corte el recorrido en una arista y lea todos los vértices en orden cíclico.
En todo prefijo propio no vacío aparece la misma contribución fija de la arista de inicio y una sola contribución variable de valor absoluto a lo sumo $u$.
El intervalo de longitud $2u$ centrado en la contribución fija también contiene el cero inicial y final.
Gire cada ciclo tras un mínimo.
Sus sumas quedan en $[0,2u]$.
Concatenar estos recorridos a la lista de caminos ya girada da la afirmación. $\square$

## 4. Alcance

La prueba necesita que las letras de los dos signos sean las mismas.
No basta tener más masa negativa a disposición.
Por ejemplo, sea $u=1$, $0\le v<1$ y $(1+v)/2<a<1$.
Tome dos positivos de masa $2a$ hechos con dos letras de peso $a$ cada uno.
Cada una de las cuatro letras está en un negativo distinto junto con una letra adicional de peso uno sin pareja positiva.
Tras el primer positivo no se puede usar ningún negativo porque $1+a>2a$.
Tampoco el otro positivo porque $4a>2+2v$.
Este ejemplo de la revisión explica por qué conviene incluir también los bloques positivos que no presentan dificultad local.

El [control](control_centros_de_caminos.py) y su [registro](centros_de_caminos.log) comprueban el orden obtenido y las sumas parciales.
La [revisión independiente](REVISION_CENTROS_DE_CAMINOS.md) contiene otra implementación.
