# Revisión de Segmento de cuarenta sitios sin vértices enteros

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Dictamen

Otra instancia del mismo modelo revisó [Vértices de incidencia](VERTICES_DE_INCIDENCIA.md).
Los errores de ambas instancias podrían coincidir.
El autor comunicó los datos numéricos y el desempate.
La primera vuelta incluyó lectura matemática y un programa escrito independientemente.
Terminé ese programa antes de leer el control o el registro del autor.

No encontré errores matemáticos en los §§1–5.
El resultado es candidato asistido por cómputo para un sistema concreto.
El segmento tiene un único punto entero y ninguno de los extremos es entero.
Se fijan las parejas.
Con otro emparejamiento se puede rigidificar el punto medio.
Además falla la identidad matricial $VJ=K$ para las parejas iniciales.
El ejemplo no excluye la existencia de vértices enteros al imponer esa identidad.

## 2. Verificaciones matemáticas

Las cinco ternas usan quince parejas distintas.
La geometría tiene $55-15+5=45$ rectas.
Los dos puntos de pesos uno y seis no pertenecen a ternas.
Cada uno da nueve duraciones.
Los nueve puntos de peso cuatro aportan $9\cdot9-15=66$.
Entre ellos hay $36-15=21$ parejas ordinarias.
Las otras cuentas del §2 se obtienen combinando cada punto excepcional con los nueve anteriores.
La fórmula de [Isometría](ISOMETRIA_MASAS.md), §5, da $h=40$.

La perturbación de cada coordenada cambia sus diferencias en menos de 161 unidades.
Por ello conserva todas las desigualdades estrictas iniciales.
Separa los empates por índice de sitio, en sentido inverso en el tercer eje.
Los órdenes se usan para elegir las formas iniciales.
El dominio posterior conserva las desigualdades de [Incidencias](INCIDENCIAS_ACTIVAS.md), sin imponer aquellos órdenes completos.

Una vez verificadas las ecuaciones, la dirección no nula de la tabla acota el rango por 79.
El rango modular de 79 certifica la misma cota inferior sobre los racionales.
El control independiente calculó directamente el rango racional 79.
Así las ecuaciones dejan exactamente una recta afín.
Para los dos extremos, las comparaciones decisivas son
$$
 y_{35}-y_{13}=1-2t,\qquad z_{36}-z_1=1+2t.
$$
La tabla de pendientes comprueba que ninguna otra reduce el intervalo.
Como $x_3=10+t$, un punto entero exige $t$ entero.
Solo queda el punto medio.

Revisé el uso de [Rigidificación](RIGIDIFICACION.md), §4.
Dos parejas de valor inicial seis tienen pendientes opuestas.
En el punto medio se pueden cruzar sus destinos.
La nueva igualdad actúa con pendiente no nula sobre la dirección libre.
El núcleo se anula por la fórmula de intercambio.
El programa comprueba directamente un ejemplo del cambio de rango.

## 3. Una relación entre etiquetas no emparejadas

En el control se buscó una dependencia lineal que impidiera variar el peso del punto 8.
La entrada $m=n-x_{32}-y_{16}-z_{33}$ queda libre y tiene masa cinco.
Quedan libres también doce duraciones de masa cuatro.
Su suma es
$$
 d_x(16)+\sum_{r=16}^{22}d_z(r)+\sum_{i\in\{x,y,z\}}d_i(31)+d_z(32)=n+m .
$$
En efecto, las dos primeras contribuciones dan $x_{16}-x_{32}$ y $z_{16}$.
Las demás dan $n-z_{33}$.
Al variar únicamente el peso del punto 8, el lado derecho tiene derivada dos.
Todas las duraciones de masa cuatro tienen derivada cero.
Esto descarta $VJ=K$ incluso al permutar las asignaciones de igual masa.
Comuniqué la identidad al autor y revisé su incorporación en el §5.

## 4. Control independiente

El [programa](revision_vertices_de_incidencia/revisar_vertices.py) produjo el [registro](revision_vertices_de_incidencia/revisar_vertices.log).
Use Python 3.10 o posterior con SymPy 1.14 y aserciones activas.

~~~sh
python3 -B revision_vertices_de_incidencia/revisar_vertices.py
~~~

El programa reconstruye los ausentes mínimos mediante barrido.
Para cada par de primeras coordenadas posibles toma la altura máxima de los sitios dominantes.
Esa altura es el primer exponente ausente en la columna.
Se prueba que los vecinos admisibles en los otros dos ejes estén presentes.
Se ordenan los ausentes por sus tres valores numéricos perturbados.
Las duraciones se obtienen aparte desde las comparaciones de los sitios.
El emparejamiento sigue exactamente el desempate del §3.

La verificación reproduce las quince clases de valor y pendiente.
Hay 81 entradas, 120 duraciones y 36 parejas.
La matriz de 165 ecuaciones sobre 80 desplazamientos tiene rango 79.
La columna que impone variar el punto 8 eleva el rango a 80.
Con índices desde cero, el intercambio entre las parejas $(30,5)$ y $(39,9)$ también da rango 80.
Los índices de duraciones corresponden al orden por sitio y eje.

Las 240 incidencias dan frecuencias $5,26,179,29,1$ para pendientes de $-2$ a $2$.
Los mínimos respectivos son $1,1,0,2,1$.
Se comprueban los dos multigrados decisivos y el intervalo $[-1/2,1/2]$.
Al exigir las 117 comparaciones consecutivas de órdenes, solo queda $t=0$.
La unión directa de las cajas contiene 9304 monomios.
Su numerador coincide con el de las rectas.

## 5. Segunda vuelta

Leí el [control del autor](control_vertices_de_incidencia.py) y repetí su ejecución.
Su construcción de los ausentes mínimos parte de las dos incidencias por duración.
Verifica los multigrados y calcula el rango módulo 101.
El resultado coincide con el [registro](vertices_de_incidencia.log) y con las cuentas independientes.
Revisé de nuevo las cotas y la relación telescópica.
No quedaron objeciones pendientes.
