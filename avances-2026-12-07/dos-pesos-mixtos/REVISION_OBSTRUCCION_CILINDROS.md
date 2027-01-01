# Revisión independiente de la obstrucción por cilindros

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [Obstrucción por cilindros](OBSTRUCCION_CILINDROS.md) sin consultar el programa del autor.
No hallé errores de prueba.
Pedí precisar que las etiquetas corresponden a los cilindros infinitos.
También propuse expresar exactamente el exceso.

### Modelo y serie

La simplificación es simple de rango tres y carece de colazos.
Una descomposición no trivial exigiría una componente de rango uno.
Por simplicidad, esa componente sería un colazo.

La contracción de $p$ produce $m+1$ puntos en rango dos.
La eliminación deja la recta de tamaño $m$ con un colazo.
Sus series dan $[f]R_{m+1}+t^fR_m$.
Cada celda transversal determina exactamente un monomio en grado $D$.
La condición (1) impide choques entre orientaciones.
La suma de áreas agota ese grado y determina también los siguientes.

Una marca $v$ permite longitud $f+D-|v|$.
El máximo entre las marcas dominantes da la fórmula de la columna.
El histograma (2) resta formalmente todas las colas.
Si una celda pertenece a $k$ cilindros, la resta parte de una sola copia.
Con una cola retirada en una celda compartida, siempre se produce exceso.
Esto vale también al retirar sus $k$ copias.
Así, una pérdida formal nunca compensa otra en el mismo grado.

### Umbral y exceso

Trasladar horizontalmente la segunda proyección completa el triángulo de grado $D$.
Cada diagonal de grado $q<D$ aporta una marca nueva en la columna inicial.
Las otras $q$ celdas tienen distancia $D-q$.
La diagonal de grado $D$ está enteramente marcada.
Resultan $2m-1$ marcas y las frecuencias requeridas.

La proyección sobre el eje $y$ cubre todo el solape.
En la orientación $x$, solo las filas con $1\le y\le a$ pierden cobertura compartida.
Escriba $j=x-f$.
El exceso es exactamente el producto de dos conjuntos.
La primera coordenada libre cumple $1\le y\le a$.
Las otras dos cumplen $j,z\ge0$ y $j+z\le3a-f-2$.
Para $f<3a-1$ su serie resulta
$$
 t^{f+1}[a]R_{3a-f}.
$$
La suma de coeficientes vale $a\binom{3a-f}{2}$.
Para $f\ge3a-1$ el exceso es nulo.
El segundo certificado tiene un solo cilindro y conserva el histograma.
Por tanto sirve para todo peso positivo.

### Cambio de etiquetas

A peso uno, una celda de distancia $m-2$ tiene grado hasta uno.
Su cola empieza en $2-|u|$.
Un monomio de otra orientación que supere los tres umbrales daría un solape retirado.
Basta disminuir sus coordenadas transversales hasta $u$.
Luego una orientación reúne al menos $\binom{m-1}2$ etiquetas.
Para $a\ge5$ la mayor área inicial es $\binom{3a}2$.
La diferencia supera o iguala $2a^2=m^2/8$.
Permutar las direcciones conserva esa cota.
La cuenta solo limita cambios de etiquetas dentro del modelo.

## Control independiente

Escribí el [programa de alturas](revision_obstruccion_cilindros/alturas.py) antes de leer el otro control.
Use Python 3.10 o posterior con las aserciones activas.

~~~sh
python3 -B revision_obstruccion_cilindros/alturas.py
~~~

Generé los maximales mediante fórmulas explícitas.
Calculé la altura sobre cada pareja $(y,z)$ recorriendo ambas coordenadas en orden decreciente.
Cada columna aporta un intervalo de grados.
Así obtuve la serie por diferencias de intervalos.
La comparé con la serie por contracción y con el exceso exacto por grado.
También conté los umbrales de etiquetas y las áreas iniciales.

El [registro](revision_obstruccion_cilindros/alturas.log) cubre $5\le a\le15$, $1\le f\le8a$.
Los 1760 ideales contienen en conjunto 96408807 celdas.
Los 308 excesos coinciden con la fórmula en cada grado.

## Segunda vuelta

Verifiqué la precisión sobre las etiquetas y la fórmula agregada al §3.
Leí el programa del autor y comprobé la nueva aserción.
Reproduje ambos registros sin diferencias.
No quedan observaciones pendientes.
