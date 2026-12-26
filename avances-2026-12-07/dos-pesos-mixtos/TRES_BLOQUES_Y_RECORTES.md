# Tres bloques y recortes en esquinas máximas

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Una forma de comenzar

Use la palabra de [Recorte por esquinas](RECORTE_ESQUINAS.md), §§3–4.
Ponga primero un punto $p$ y después los rayos de $p$ en cualquier orden.
Cada rayo ocupa un bloque consecutivo.
Dentro del rayo se admite cualquier orden.

Se pueden cruzar inicialmente todas las parejas de las rectas por $p$.
Para cada rayo fusione sucesivamente el bloque de su recta que contiene $p$ con el siguiente punto del rayo.
Después de incorporar el rayo completo, deje la horizontal de $p$ al final del tramo horizontal.
De este modo puede empezar el rayo siguiente con $p$ solo.
En cada paso el peso vertical ya leído coincide con el horizontal ya leído al llegar al vértice.
La etiqueta vale el peso total de todos los puntos, el máximo posible.

Para un conjunto $A$ escriba $V_A,H_A$ por las letras correspondientes juntas, en cualquier orden interno.
Tras el inicio descrito quedan la vertical de $p$ al principio y su horizontal al final.
Al suprimir ambas, la palabra intermedia es
$$
               V_A H_A\ V_B H_B\ \dots \ V_Z H_Z,                       \tag{1}
$$
donde $A,B,\ldots,Z$ son los rayos.
La supresión deja intactas las parejas por cruzar y las etiquetas de las cimas restantes.
Cada recta pendiente toca cada bloque a lo sumo una vez porque dos puntos de un mismo bloque ya determinan la recta por $p$.

## 2. Separación con un centro prescrito

Tome diez puntos numerados de cero a nueve.
El centro prescrito es $p=9$.
Hay tres rayos $A,B,C$.
En ese orden son las listas $(0,1,2),(3,4,5),(6,7,8)$.
Los índices internos de las listas van de cero a dos.
Además de las tres rectas por $p$, use las nueve rectas
$$
               A_i B_j C_k,\qquad i+j+k\equiv0\pmod 3.                  \tag{2}
$$
Cada pareja está en una sola recta.
En efecto, si los dos puntos pertenecen a bloques distintos, la congruencia determina el tercero.
Esto da una geometría simple de rango tres.

Los pesos de los diez puntos en el orden de sus números son
$$
                 a=(1,46,185,\ 77,125,32,\ 3,43,190,\ 70).
$$
Considere también
$$
                 a'_i=1024(8\cdot772\,a_i+1)-2^i.
$$
El total original es $772$.
La perturbación tiene representación única por [Ciclos](DESCENSO_CICLICO.md), §4.
Así la separación no depende de coincidencias de sumas.

**Resultado candidato asistido por cómputo.**
Para cada uno de estos dos vectores y cada orden de los tres bloques de (1) se cumplen estas afirmaciones.

- Ninguna continuación con letras indivisibles y esquinas máximas completa las rectas.
- Sí hay continuación con recortes geométricos en esquinas máximas.

No se fijan los árboles de las ternas al buscar la primera continuación.
El orden inicial dentro de cada rayo no afecta (1) porque las letras de una misma dirección se pueden permutar en su tramo.
Se prescribe el inicio del §1.
No se descartan otros inicios, ni siquiera para el mismo orden de puntos.

## 3. Agotamiento con letras indivisibles

Llame $X,Y,Z$ a los tres bloques en el orden que se esté probando.
La condición (2) es simétrica en las tres letras.
En cada terna $X_i Y_j Z_k$ solo hay cuatro posibles estados locales.

- Estado 0. Ninguna fusión.
- Estado 1. Se fusionaron los dos primeros puntos.
- Estado 2. Se fusionaron los dos últimos puntos.
- Estado 3. La terna quedó completa.

Guarde los nueve estados y la palabra de tramos.
Un tramo se especifica por el signo de su dirección y el conjunto de sus letras.
Al enumerar un paso, recorra todas las esquinas máximas.
Para cada una recorra las transiciones de cada terna.
Desde 0 se puede ir a 1 o 2 y desde cualquiera de esas dos a 3.
Pida que el bloque izquierdo de la fusión esté contenido en el tramo horizontal y el derecho en el vertical siguiente.
Intercambie las partes, retire los tramos vacíos y junte los consecutivos de igual dirección.

Son todas las posibilidades del §4 de Recorte.
Las letras pueden acercarse al vértice exactamente en el caso de las dos inclusiones.
No hace falta guardar el historial.
La palabra y los estados locales determinan la lista de movimientos futuros y sus efectos.
El número de fusiones pendientes disminuye en cada paso.

El [programa](control_tres_bloques_y_recortes.py) da el [registro](tres_bloques_y_recortes.log).
Se cuentan una vez cada estado alcanzado y una vez cada transición desde él, incluidas las que visitan un estado conocido.
Los órdenes reflejados se probaron también por separado.

| Orden y reflejo | Estados con $a$ | Transiciones con $a$ | Estados con $a'$ | Transiciones con $a'$ |
|---|---:|---:|---:|---:|
| $ABC,CBA$ | 1493 | 2053 | 1477 | 2002 |
| $ACB,BCA$ | 1144 | 1537 | 1066 | 1406 |
| $BAC,CAB$ | 1202 | 1622 | 1138 | 1499 |

En ninguno de los doce recorridos se alcanzó el estado final.

## 4. Listas de recortes geométricos

Ponga $x_i,y_j,z_k$ para los pesos de $X_i,Y_j,Z_k$.
En cada terna codifique las cuatro piezas posibles con el número $4(3i+j)+h$, usando $k=-i-j$ módulo tres.
Las dimensiones respectivas son

| $h$ | Anchura | Altura |
|---|---:|---:|
| 0 | $x_i$ | $y_j$ |
| 1 | $x_i+y_j$ | $z_k$ |
| 2 | $y_j$ | $z_k$ |
| 3 | $x_i$ | $y_j+z_k$ |

Use las listas siguientes en el orden indicado.

~~~text
ABC    0  5 24  4 28 14 19  9  8 32 33 18  1 21 25 20 15 29
ACB    0  5 24  4 28 18 14  8 32 33  9  1 22 15 19 25 29 23
BAC    0  5  4 32 24 28  8 15 14 33 25 18  1  9 19 29 20 21
~~~

Para cada pieza elija la primera esquina de izquierda a derecha entre las de etiqueta máxima que admiten la pieza.
Para reflejar el orden de los tres bloques, refleje cada pieza cambiando $(i,j,h)$ por $(k,j,h+2\bmod 4)$.
Conserve el orden de la lista y escoja la última esquina posible entre las máximas.
Esto intercambia las dos coordenadas del tablero.

La verificación usa solo las esquinas.
Con $x,y,z$ las masas totales de los tres bloques, empiece en $(x,y+z),(x+y,z)$.
Para recortar $b\times d$ en $(u,v)$ debe cumplirse
$$
               u-b\ge l,\qquad v-d\ge r,
$$
donde $l$ es la abscisa de la esquina anterior y $r$ la ordenada de la siguiente.
Use cero en un extremo sin vecina.
Reemplace la esquina por $(u-b,v),(u,v-d)$, omitiendo respectivamente la primera en caso de igualdad con $l$ y la segunda en caso de igualdad con $r$.
El programa comprueba en los doce casos que se agotan las esquinas.
En cada terna los códigos usan $h=0,1$ o $h=2,3$, exactamente las dos piezas de uno de los árboles permitidos.

Por ejemplo, en $ABC$ con $a$, la primera pieza cruza una horizontal de peso 1 y una vertical de peso 77.
El segundo recorte usa $X_0,Y_1$ como anchura y $Z_2$ como altura.
Se puede retirar geométricamente aunque todavía no se fusionaron $X_0,Y_1$ en su terna.
El árbol asigna las dimensiones de las dos piezas.
El recorte geométrico no prescribe cuál de ellas debe salir antes.

## 5. Qué pasa al cambiar de centro

Para los pesos originales $a$, el punto 0 sí permite comenzar con su haz completo y terminar con letras indivisibles y esquinas máximas.
Use los rayos siguientes en este orden, con los números originales.
$$
                 (4,8),\ (3,6),\ (5,7),\ (1,2,9).
$$
Una vez en (1), vuelva a numerar de cero a ocho en el orden concatenado de esos rayos.
Cada pareja de la lista siguiente indica dos representantes.
Fusione los bloques que los contienen en su recta común.

~~~text
(0,2) (3,5) (4,6) (2,5) (5,6) (3,4) (2,6) (3,8) (0,3)
(0,5) (0,4) (0,8) (0,7) (1,2) (2,7) (1,3) (1,4) (1,7)
~~~

El control comprueba la disponibilidad de ambos bloques en una cima máxima en cada turno.
Las etiquetas son
$$
 771,771,771,768,739,728,725,725,694,691,679,679,655,646,527,523,407,407.
$$
Al final solo quedan verticales seguidas por horizontales.
Esto distingue la obstrucción del §2 de una obstrucción con elección libre del centro.

Para reproducir los §§3–5 use Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_tres_bloques_y_recortes.py
~~~
