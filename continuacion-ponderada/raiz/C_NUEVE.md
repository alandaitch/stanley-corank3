# Nueve puntos racionales refutan la Conjetura C

Tomemos cinco puntos exteriores $0,1,2,3,4$ y cuatro puntos $A,B,C,D$ sobre una recta.
Sus pesos respectivos son $(2,1,1,1,1;7,3,5,1)$; el peso total es 22.
Las rectas largas son
$$ABCD,\quad A012,\quad B04,\quad B13,\quad C03,\quad C14,\quad D234.$$
Todos los pares restantes determinan rectas ordinarias.
Prescribamos el borrado $1,2,3,4,0$ hasta dejar $ABCD$.
El resto del orden total puede elegirse arbitrariamente.

**Proposición.** Para este orden falla incluso la pila de tres direcciones del manuscrito.
Para los mismos pesos existe un ideal puro obtenido cambiando el orden.

**Realización.** Las siguientes ternas representan los nueve puntos, en el orden inicial:
$$
(1,0,0),(0,1,0),(1,1,0),(0,0,1),(1,1,1),
(1,-1,0),(0,1,1),(1,0,1),(1,1,2).
$$
Los 84 determinantes de tres columnas reproducen las rectas indicadas.
Hay dieciséis triples dependientes y 68 independientes sobre los racionales.
[Control de los determinantes](../geometry/nueve_racional.py)

**Prueba asistida.** Sean $s<t$ dos filas del orden prescrito.
Elegido el eje $d_s$, la losa $s$ es una escalera por un intervalo de longitud $w_s$.
Cada permutación de los grupos de contracción determina todas sus esquinas.
Los ejes transversales se ordenan por índice; invertir la orientación equivale a invertir la permutación.
Entre las filas $s,t$, sumemos $w_j$ en el eje elegido por cada fila intermedia $j$.
Ese vector desplaza la losa $t$ dentro del resto situado sobre $s$.
Para que el pegado cierre por divisores, su proyección desplazada debe caber en la escalera $s$.
Basta comprobar las esquinas porque la escalera contiene todos sus divisores.
Esta condición para todos los pares equivale al pegado fila por fila.
En efecto, cada resto posterior es exactamente la unión de las losas desplazadas que lo componen.

Hay 41 patrones de ejes hasta permutar los nombres.
Para cada fila enumeramos los órdenes de sus cuatro grupos y retiramos las escaleras duplicadas.
Elegimos una escalera de la primera fila y descartamos las incompatibles en cada fila posterior.
Repetimos para las filas siguientes.
Por inducción, cada elección compatible permanece en alguna rama.
La búsqueda agotó los 41 patrones. Ninguna rama completó las cinco filas.
Como control positivo, el mismo verificador admite el orden prescrito con pesos unitarios.

Al liberar el orden, el registro adjunto proporciona una pila numérica explícita para los pesos originales.
El programa reconstruye el ideal y compara todos los grados con el numerador calculado sobre las rectas.
Por tanto el vector es una O-sucesión pura. □

**Controles independientes.** [Enumeración de proyecciones](pilas_nueve.py) · [Pila positiva y registro](pilas_nueve.log)
· [Segunda implementación](../geometry/rev_nueve_ejes.py) · [Enumeración en C++](../local/pisos_nueve.cpp).
El [ejemplo de catorce puntos](OBSTRUCCION_C.md) proporciona otra obstrucción con estructura distinta.
