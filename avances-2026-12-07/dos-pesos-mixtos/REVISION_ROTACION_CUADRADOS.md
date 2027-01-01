# Revisión de la inserción de pivotes en cuadrados latinos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [ROTACION_CUADRADOS](ROTACION_CUADRADOS.md). Los resultados requieren las condiciones indicadas sobre ternas, pesos y órdenes. No usé enumeración.

## 1. Un espacio fijado para cada pivote

Como cada terna tiene exactamente un pivote, los demás pivotes que quedan en el piso son partes individuales. Se les pueden asignar de antemano espacios de inserción. La posición de cada pivote depende del número de términos de la lista auxiliar de $U$ que lo preceden y del orden por índice entre pivotes del mismo espacio. No depende de qué otros pivotes fueron borrados.

En el paso $i$ el pivote que se borra es el primero todavía presente en su espacio $c_i$. Para cualquier corte nuevo del espacio $j<c_i$ se elige el corte de la fila anterior con los mismos términos de $U$ y los mismos pivotes previos, identificando los términos de $U$ por posición. El cambio de coordenada es $\delta_j$. Para $j>c_i$ se añade al prefijo anterior el pivote borrado. El cambio es $\delta_j-b$. Para $j=c_i$ este segundo cálculo se aplica incluso al comienzo del espacio nuevo. Se usa el lugar inmediatamente posterior al pivote borrado. Si en ese espacio hay otros pivotes, el mismo cálculo vale tras cada prefijo de ellos. Esto cubre todos los cortes. No se requiere monotonicidad de la sucesión de espacios elegidos.

Los ceros pueden hacer coincidir varias posiciones auxiliares. Cada posición representa una frontera auténtica o exterior después de omitir los ceros. La pertenencia de los cambios a $[-b,0]$ excluye los extremos exteriores anteriores cuando el corte nuevo es propio. Por tanto no se introduce ningún testigo ficticio.

Tras el último pivote queda el conjunto $U$ de rango tres. Borrar su letra máxima permite abrir todas las parejas en el mismo orden relativo. Antes de la letra borrada basta avanzar al extremo de la pareja en que cae el corte. Después, se restituye la masa borrada y se retrocede al inicio de la pareja. Las distancias son válidas por maximalidad. En el propio hueco del borrado al menos una de las fronteras de la letra era extremo de parte. Ya sin parejas se puede seguir omitiendo una letra en cada paso. Esto verifica la salida incluso para $|U|=3$ y para un solo pivote inicial.

## 2. Cuadrado cíclico

Las masas de $X$ se cancelan posición a posición. La suma de diferencias en $Y$ se reduce a $v_{i+j}-v_i$. El primer índice con vuelta es $j=t-i+1$. Antes el signo es no positivo y desde allí es no negativo, incluidos los empates. El cambio queda entre $v_t-v_i$ y $v_1-v_i$, de modo que la cota del teorema cubre ambas direcciones. Las letras adicionales fijas no aportan cambio.

Rehice el ejemplo con cuatro símbolos. En el paso de la segunda a la tercera fila las diferencias de prefijo son $0,-2,-4,1,0$. Si los pivotes estuvieran todos al final y las letras de $X$ pesaran cien, después del corte $324$ el próximo sería $435$. No se cubre $[325,329]$. El ejemplo identifica el problema de fijar un espacio común.

## 3. Emparejamientos completos y parciales

En los emparejamientos perfectos con pesos constantes en $Y$, el orden de $X$ fija todas las masas de pareja aunque cambien los compañeros. Para un emparejamiento parcial de tamaño $k$ quedan $|Y|-k\ge |X|-k$ letras individuales de $Y$. Se puede dar una a cada letra suelta de $X$. La cantidad que sobra es $|Y|-|X|$, independiente del piso.

Las fronteras exteriores de los intervalos de masas $a_x+w$ coinciden. Al abrir un intervalo el nuevo corte dista $\min(a_x,w)$ de su extremo derecho. La condición de §4.2 lo cubre. Entre dos intervalos abiertos de la misma posición basta conservar el orden, incluso si cambia la identidad de la letra de peso común. Al cerrar se pierde un corte. Las letras de $Y$ sobrantes y las adicionales mantienen sus masas, y en el tramo final de pivotes solo se omite el primero. La misma salida del lema se aplica al final.

El test de ventanas da el anidamiento sin exigir que los pivotes iniciales tengan pesos máximos. La serie y la pureza se obtienen por los pisos de contracciones reales. La revisión no extiende el caso cíclico con pesos distintos de $Y$ a todo cuadrado latino.
