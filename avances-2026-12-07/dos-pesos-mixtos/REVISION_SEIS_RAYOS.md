# Revisión de los siete sistemas con cinco rayos

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

**Dictamen favorable** para [Seis sistemas sin un orden común](SEIS_RAYOS.md), incluida su extensión con un séptimo sistema. No consulté el programa ni los registros del autor.

## Primera ronda. Enunciado

La lista fija de rayos está ordenada en la coordenada de los prefijos. Las permutaciones de los otros diez puntos y los órdenes de bloques siguen siendo libres. Invertir todas las palabras de la restricción conserva la ventana al intercambiar las dos coordenadas transversales. La elección del orden de rayos en sentido opuesto después de conocer la geometría sería una libertad adicional. La negativa solo se refiere a la regla de la nota.

Revisé la persistencia. Después de retirar un segmento inicial de los pesos, cada prefijo de rayos superviviente sigue siendo prefijo. Cada centro eliminado da igualdad en la transición proyectada porque su peso desaparece y la dominancia por colas es antisimétrica. Cada último prefijo propio de una palabra reducida está contenido en la imagen del último original. Al elegir puntos ligeros sin ternas, la libertad de intercambiar los dos rayos iniciales puede quedar sin efecto o mantenerse y nunca aumenta.

## Segunda ronda. Cálculo independiente

En [C++17](rev_seis_rayos.cpp) volví a enumerar todos los casos **hacia delante en el orden de inserción**. Se compila y ejecuta sin datos externos.

~~~sh
clang++ -O3 -std=c++17 rev_seis_rayos.cpp -o rev_seis
./rev_seis
~~~

El control comprueba que no haya pares repetidos ni dentro de las ternas de la restricción ni con los cinco pares reservados. Enumera las 120 permutaciones y precalcula para cada conjunto de letras $T$ y posible último corte $P$ los órdenes en que se cumple la proyección de esa fila. Si $P$ es vacío los admite todos.

Se recorren los conjuntos insertados de menor a mayor máscara entera. Toda máscara que resulta de quitar un centro ya fue tratada. Para cada conjunto se guarda la familia de pares de último centro y lista de cortes propios, cada uno acompañado por los órdenes que admiten ese historial. Las restricciones de hasta dos puntos admiten todos los órdenes. Al elegir una nueva lista se intersectan sus órdenes de proyección con la unión de los de las listas anteriores compatibles. Para comprobar la compatibilidad se toma para cada corte viejo el primer corte nuevo que lo domina. Si ese corte supera la cota superior ningún corte posterior puede servir. El índice de búsqueda no necesita retroceder pues los cortes viejos son crecientes por inclusión.

El [registro](rev_seis_rayos.log) imprime las máscaras de admisión con la primera permutación a la derecha. Las exclusiones nuevas son $48,28,18,17,6,3$ para los seis primeros sistemas. Si se permite intercambiar los dos primeros rayos obtuve $22,12,8,8,5,4,1$ pares nuevos excluidos en los siete sistemas. Después del sexto solo quedan las palabras 02431 y 20431, con cifras que numeran los rayos de la nota desde cero. El séptimo excluye ambas. Los totales individuales también coinciden.
