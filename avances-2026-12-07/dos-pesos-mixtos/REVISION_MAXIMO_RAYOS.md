# Revisión independiente del orden por máximo en diez puntos

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

**Dictamen favorable** para [El orden por máximos](MAXIMO_RAYOS.md). No consulté el programa ni el registro del autor.

## Primera ronda

Volví a formar los bloques a partir de las doce ternas, sin repetir pares. Los rayos de 9, incluidos los unitarios, dan $34,5,16,07,28$ en el orden señalado. Reconstruí la búsqueda desde el final libre en $Q$. Llegué a 432, 177, 125, 48 y 0 estados al incorporar sucesivamente las cinco últimas filas. Después traté de relajarla permitiendo combinar cortes de filas siguientes distintas. Eso deja ramas abiertas y no es una prueba de imposibilidad. Hay que conservar la simultaneidad de los testigos de una misma transición.

## Segunda ronda

Hice un [control independiente hacia delante](rev_maximo_rayos.py) con [registro](rev_maximo_rayos.log). Se reproduce con `python3 -B rev_maximo_rayos.py`. En cada conjunto $T$ de letras ya insertadas guardo los pares de centro final y lista de cortes que se pueden alcanzar. Al iniciar en tamaño cinco admito todos los órdenes de bloques que cumplen (2) de la nota, sin requisitos previos.

Para cada nuevo centro enumero las listas que cumplen (2). A cada prefijo $v$ asigno el conjunto de listas que lo incluyen. Una petición $a$ del centro anterior $h$ permite la unión de los conjuntos que corresponden a $v$ con $a\preceq v\preceq a\cup\{h\}$. Intersecto esas uniones para todas las peticiones de la misma lista anterior. Finalmente uno los resultados sobre todas las listas anteriores alcanzables. Por inducción quedan precisamente las nuevas listas alcanzables. Los conjuntos de listas se representan con vectores de bits.

Con el orden propuesto, a partir del tamaño cinco los totales son 974, 1062, 776, 365 y 0. Intercambiando los dos primeros rayos son 878, 1056, 776, 365 y 0. El último cero prueba en ambos casos la imposibilidad por dominancia incluso olvidando todas las filas previas al tamaño cinco.

Con cualquiera de los otros tres intercambios adyacentes hay solución desde el comienzo. Verifiqué uno por uno los bloques y los índices del ejemplo de §3.

## Tercera ronda

La restricción de la dominancia a una cola de rótulos conserva todos los testigos. En un paso intermedio con centro eliminado las dos cotas se vuelven iguales, por lo que el corte proyectado se propaga sin cambiar. El último corte propio de una fila tras la restricción puede ser menor que la imagen del último original, lo cual solo debilita su cota inferior. La unión testigo sigue siendo un prefijo de rayos y no puede ser total pues el centro que se conserva falta en la cota superior. Las dos posibles ordenaciones del comienzo se restringen a una de las permitidas. Esto confirma la persistencia sin extender la negativa a otros órdenes ni a testigos que dependan de los pesos concretos.
