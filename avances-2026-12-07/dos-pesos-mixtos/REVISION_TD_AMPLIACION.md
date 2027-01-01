# Revisión independiente de la ampliación por diseños transversales

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Leí [TD_AMPLIACION](TD_AMPLIACION.md), AMPLIACION_REAL y REPLICAR_PILAS. No leí código ni hice enumeraciones. La prueba de la cota y de la pila me resulta correcta. Se trata de la geometría ampliada y la inclusión de escaleras con pesos reales se entiende por ventanas, como en las notas citadas.

## Incidencia

Para cada $t$ la aplicación afín $v\mapsto a+bv$ en el cuerpo del orden elegido queda determinada por sus valores en dos elementos distintos. Así, dos rectas de la pieza no repiten un par entre clases y cada punto está en $m$ rectas transversales, una por pendiente. Solo se toman $t\ge2$, también cuando una recta aún no extendida es un par. $m=1$ se usa fuera de la construcción por cuerpos.

Una petición fija designa una sola recta, y el mismo centro no designa dos en la misma pieza. Esto evita también repetir un par centro-copia, aunque varios originales usen la misma copia en sus rectas respectivas. Entre piezas no hay copias compartidas. La preservación de todas las rectas originales y de una terna original independiente asegura el rango. Las rectas nuevas no exceden $t+1\le k$ y completar pares no introduce incidencias adicionales.

## Arranque

Antes de insertar originales solo se ven las rectas de copias. En el paso $j$ de la clase $h\ge2$ hay $m$ bloques de masa formal $B=e_{x_1}+\cdots+e_{x_{h-1}}$ y $j-1$ sueltas de vector $c=e_{x_h}$. Al pasar al siguiente $j$ se agrega una suelta en el hueco siguiente. Al pasar de la última del grupo a la primera del siguiente, el corte $pB+(p-1)c$ usa $p(B+c)$ y el corte $p(B+c)$ se conserva. Esto incluye el extremo final. Para $h=1$ basta mantener todos los cortes. Si $m=1$ no hay separadores y los mismos testigos funcionan. A la salida de la pieza abrir todos los bloques y agregar la última copia al final conserva cada corte y deja las $m$ repeticiones prometidas.

Otras piezas ven esas copias como sueltas. La primera fila de la pieza siguiente usa exactamente la salida, también si la pieza siguiente tiene un único punto libre. Por eso se puede dejar al final de cada familia la repetición de mayor longitud y completar solo las posiciones faltantes. Cuando no hay peticiones se agregan únicamente las copias libres. Si todas las rectas son pares, el orden original con palabras abiertas ya da la pila.

## Pasos originales

En la primera palabra original ninguna petición está activa y ninguna copia forma bloque con otra. En las siguientes, cada bloque exigido consume una letra de cada índice en su segmento. Ninguna letra queda comprometida dos veces. Para los originales esto se debe a la unicidad de la recta con el centro, y para las copias a la unicidad de petición por centro y pieza. Todas las demás letras son sueltas para ese centro. La igualdad del inventario formal y el de posiciones permite rellenar por índice antes de saber los pesos.

Cuando el centro pasa de $i$ a $i+1$, el cambio de identidad física de una copia no altera la multiplicidad formal en su posición. En cada lista solo puede perderse un corte, al crecer un segmento en la posición de $i$. El nuevo final agrega $e_i$. Todas las demás fronteras persisten o reaparecen. La cola nueva se amplía al final. Las listas de distintas rectas son disjuntas y sus largos totales permanecen fijos. Al invertir el orden se termina al llegar al resto colineal.

## Conteo

Para $f_t\le2t$, $f_t^2\le2tf_t$. En la otra rama $4t^2\le2tf_t$ y $4f_t\le2tf_t$, esta última por $t\ge2$. La potencia de dos elegida tiene cuadrado a lo sumo el mayor de los dos miembros izquierdos. Por tanto $tm_t\le\sqrt{2t^3f_t}$ en ambas ramas. Cauchy–Schwarz da exactamente el término $k(k-1)\sqrt{n/2}$. El costo extra a lo sumo $k-1$ queda absorbido porque $1/(3\sqrt3)+1/\sqrt2<1$. La suma final cuenta pares ordenados disjuntos. Se verifica la cota anunciada incluso para $n=3$.
