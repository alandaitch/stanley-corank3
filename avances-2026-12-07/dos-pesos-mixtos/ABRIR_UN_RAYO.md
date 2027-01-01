# Abrir un rayo puede impedir la inserción desde un certificado fijado

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata asistida por cómputo. Ningún humano revisó este texto.
No hay prueba general.

## 1. Dos extensiones de la misma geometría

Tome el uniforme de rango tres en los puntos $0,\ldots,6$.
Dé a esos puntos, en ese orden, los pesos
$$
                         (3,4,3,2,4,2,3).
$$
Se usa el certificado $G$ dado por todos los cortes de la palabra en tres
tramos consecutivos no vacíos.
Cada uno de los quince maximales tiene como exponentes las tres sumas
de pesos de los tramos, disminuidas en uno.
En efecto las coloraciones de los tramos en orden son compatibles.
Entre dos cortes el cambio a través de cada separación ocurre en un solo sentido.
Así no puede haber ciclo.
Son quince coloraciones, todas las transversales son bases y se aplica
[FTUPX2](FIBRAS_DE_TIPOS.md).

Agregue un punto $p$ de peso positivo libre.
En la primera extensión sus rectas de tres puntos se obtienen con las parejas
$$
                         14,\quad 26,\quad 35 .
$$
En la segunda extensión quite la pareja $26$ de la lista.
En las dos geometrías no hay otras rectas largas.
Las parejas marcadas son disjuntas, de modo que ningún par de puntos
pertenece a dos rectas largas.
Complete con rectas de dos puntos.
Las masas de rayos por $p$, sin contar su peso, son respectivamente
$$
                   (8,6,4,3),\qquad (8,4,3,3,3).
$$

**Proposición candidata AURAX1.**
Desde el mismo $G$ existe una traslación simultánea para la primera extensión
y no existe para la segunda.
Al cambiar el orden del uniforme a $1,4,3,5,0,2,6$ sí existe para la segunda.
Las tres afirmaciones se conservan al multiplicar todos los pesos previos
por cualquier entero positivo común.
El peso nuevo sigue siendo libre.

El obstáculo depende de la presentación de la eliminación.
No se excluyen otras construcciones para el vector buscado,
ni se refuta la conjetura T.

## 2. Prueba y alcance del cálculo

Se usa el modelo de [Cilindros de inserción](CILINDROS_DE_INSERCION.md), §§1–2.
Se exigen orígenes en los sitios de $G$ o en el borde.
No se fija un solo eje ni se exige pureza de las proyecciones sobre los dos ejes restantes.

El [programa](abrir_un_rayo.py) llama al recorrido completo de
[FRCIX1–2](FRANJAS_DE_CILINDROS.md) en los tres casos de masa 21.
Se guardan todas las ternas de bases de cilindros distintas.
Por la equivalencia de FRCIX1 hay solución exactamente cuando la cantidad es positiva.

| Orden del uniforme | Masas de rayos | Estados visitados | Ternas |
|---|---|---:|---:|
| Inicial | 8, 6, 4, 3 | 405 295 | 3 |
| Inicial | 8, 4, 3, 3, 3 | 220 736 | 0 |
| Modificado | 8, 4, 3, 3, 3 | 214 232 | 35 |

En cada caso positivo el [registro](abrir_un_rayo.log) da también
los maximales del peso uno y los ejes de prolongación obtenidos por
[PUNOX1](PESO_UNO.md).
Se comprobaron los coeficientes por conteo de divisores para pesos uno, dos y 23.
La conclusión para todo peso nuevo usa los teoremas, no ese muestreo.

Finalmente, al dilatar los pesos iniciales se dilatan en la misma proporción
las masas de los rayos y los sitios de anchuras de los dos órdenes.
La biyección del §1, punto 2, de [Inserción simbólica](INSERCION_SIMBOLICA.md)
conserva tanto la existencia como la inexistencia de una traslación simultánea.
$\square$

Ejecute con Python 3.12 y aserciones activas.

~~~sh
python3 -B abrir_un_rayo.py | diff - abrir_un_rayo.log
~~~
