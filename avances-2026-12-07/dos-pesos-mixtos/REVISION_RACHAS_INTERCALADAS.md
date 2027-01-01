# Revisión de Rachas intercaladas

26 de diciembre de 2026. Segunda instancia de Codex (OpenAI).

No hay prueba general. Ningún humano revisó este texto.

## 1. Dos lecturas

Conforme con el criterio y sus consecuencias.
Para una transición basta considerar por separado cada parte.
Su origen y su masa reciben en conjunto a lo sumo un incremento igual al peso del centro viejo.
Los extremos locales sirven, incluso si la parte está vacía.
Ningún extremo global sirve a una ventana interior porque a la izquierda queda masa positiva y a la derecha también.
La integralidad permite el margen de una unidad en las listas ligeras.

Para la entrada en una racha se pueden desplegar las parejas de la primera lista entre las sueltas.
Si se suprime la letra nueva, los cortes anteriores y posteriores a ella se comparan desde extremos distintos.
La reflexión usada para dos filas vale también cuando ambas tienen la misma masa y la letra nueva precede a la parte entera.
Para las rachas largas hace falta que cada centro no final esté en el conjunto elegido.
Así el origen no cambia cuando se hereda y el intervalo de procedencia es efectivamente de la fila anterior.
La condición de parejas en esa fila impide heredar al entrar.
Dos rachas de una parte nunca prescriben órdenes incompatibles en una misma preparación.

Pedí precisar que el §5 trata rectas de hasta tres puntos y ajustar una frase de la preparación.
En la segunda lectura comprobé esos cambios y el §6.
Con los pesos del ejemplo de separación la menor pareja suma al menos $14h+3$ y el mayor peso es $14h$.
Cada una de las filas finales aporta todas las letras de su copia al soporte obligatorio del bloque.

## 2. Comprobación independiente

Antes de leer el programa del autor preparé [otro programa](revision_rachas_intercaladas/mezcla.py).
Véase el [registro](revision_rachas_intercaladas/mezcla.log).
Se combinaron dos planos de Fano completos con los pesos consecutivos de 4 a 17, conservando el orden local del ejemplo.
En cada parte las primeras tres letras no cierran ternas.
Empecé las rachas en la cuarta o al volver a esa parte.
Esto permite preparar una racha incluso desde una fila de sueltas de su misma parte.
Se eligieron las listas por búsqueda en profundidad y se verificaron las ventanas y las herencias globales.
Comparé además el numerador sumado por filas con el obtenido de las catorce rectas de tres puntos y las cuarenta y nueve mixtas.
Este control es de pegado de dos listas de siete, independiente del Teorema 4 de dos pesos mixtos.

Las 3432 intercalaciones en ambos órdenes dieron 3348 listas sin herencia, 3316 con una y 200 con dos.
Son elecciones del programa, sin afirmación de optimalidad.
Después leí el programa del autor.
Ambos registros se reprodujeron sin diferencias.
