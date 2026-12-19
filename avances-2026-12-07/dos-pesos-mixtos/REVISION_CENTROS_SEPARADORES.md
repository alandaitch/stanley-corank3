# Revisión independiente de CENTROS_SEPARADORES

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano el teorema de [CENTROS_SEPARADORES](CENTROS_SEPARADORES.md), la variante de §4 y los dos obstáculos de §5.

## Masas y ventana

En cada contracción los puntos antes unidos al pivote por una terna usan centros distintos. Dos que pidieran el mismo centro estarían sobre una recta con el pivote y el centro, de al menos cuatro puntos. Ninguna otra clase agrupa dos puntos anteriores. Las letras de peso $A$ son permutables para las masas de rango dos. Los índices de separadores asignados a los colores menores, al central y a los mayores ocupan tres conjuntos disjuntos, incluso con grupos vacíos.

Todo corte anterior propio se encuentra en el intervalo cerrado de algún color. Esto incluye el corte entre separadores consecutivos, que corresponde a un intervalo de largo cero. Al insertar $q_{i-1}$ solo crece el intervalo del color $c$. Los anteriores conservan ambos extremos y los posteriores se trasladan en $b$. En el primero de los tres casos solo puede perderse el extremo izquierdo por fusión. En el último solo puede perderse el derecho. En el central pueden desaparecer ambos, pero entonces son dos letras distintas y queda el corte entre ellas. Así, sobre un intervalo anterior $[u,v]$ hay un primer testigo a lo sumo en $u+b$ y uno último al menos en $v$. Entre los testigos consecutivos hay a lo sumo $b$ de distancia. Esto da la ventana en todo el intervalo.

En la variante cada letra ya agrupada pertenece a un único color. Una letra fusionada con centro ocupa a lo sumo $b$ en el intervalo del color y por eso conserva las cotas de los extremos. Una letra interior puede pesar $b+1$. Para un corte anterior entero que no coincide con un testigo, el salto hasta el primer testigo mayor es a lo sumo $b$ porque entre el corte anterior y el testigo menor ya hay al menos uno de distancia. Las condiciones de asignación de separadores garantizan el multiconjunto real de partes por fila. Las hipótesis de §4 también excluyen una clase con dos centros al contraer el primer punto.

## Base y pegado

Para la base de rango tres, el grado $m-3$ antes de dilatar acota la suma de los dos cocientes enteros de la proyección. El corte propuesto de índice $\lfloor z/A\rfloor+1$ es propio y su complemento excede $y$. En rango dos la pieza vacía sirve porque al añadir el primer punto ya hay rango tres. En cada paso el complemento del testigo nuevo supera o iguala al complemento del corte anterior. La escalera nueva contiene así la proyección anterior. Su producto por el espesor y la traslación del ideal previo dan las dos series del paso de borrado y contracción. Las dos clases de esquinas tienen el grado esperado.

## Alcance

Verifiqué las tres condiciones suficientes de §1. En particular el grado del grafo queda acotado por $d(d-1)$ porque cada aparición en un vecindario aporta a lo sumo $d-1$ vecinos. En el fallo local de §5 el corte $u$ no tiene testigo en $[u,u+3]$. En la construcción de siete ternas sobre los índices de los $x$, las diferencias orientadas de $0,1,3$ cubren una vez cada residuo no nulo módulo siete. Se cuentan los 21 pares una sola vez. Dos colores dejan al menos nueve monocromáticos, incompatibles con uno por terna. Ninguno de los dos obstáculos refuta la conjetura.
