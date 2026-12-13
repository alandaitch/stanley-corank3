# Revisión independiente de las 2676 tablas de nueve exteriores

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen.** Rehice el conteo sin usar la búsqueda y verifiqué todas las tablas de [columnas_nueve.txt](segmentos/columnas_nueve.txt). Cada familia aparece exactamente una vez. Todas las tablas cumplen (P) de [COLUMNAS_RAYOS](COLUMNAS_RAYOS.md) y la condición de pared para recuperar los centros retirados. El control trabaja con familias formales. No supone que todas sean realizables.

## 1. Reducción geométrica

Usé los centros por cantidad de ternas y parejas, en lugar de las palabras de la búsqueda. El dominio es $t,p\ge0$ con $3t+2p\le9$. Para una anticadena de tres perfiles $(t,t+p)$, la primera coordenada crece estrictamente y la segunda decrece estrictamente. La segunda empieza a lo sumo en cuatro y termina al menos en dos. Por tanto debe ser $4,3,2$. Las primeras coordenadas son $0,1,2$. Resultan los parámetros
$$
 (t,p)=(0,4),(1,2),(2,0).
$$
Fuera de esta situación alcanzan las dos cadenas por el argumento de [OCHO_EXTERIORES, §1](OCHO_EXTERIORES.md) y [RECTA_PERFILES](RECTA_PERFILES.md). La primera partición de la anticadena tiene cuatro parejas y un punto suelto. Una recta enteramente exterior intersecta cada pareja en a lo sumo un punto, así que tiene a lo sumo cinco puntos.

Quitamos de la recta los centros con $t+p\le1$. La recta sigue teniendo al menos los tres centros de la anticadena, y el matroide sigue teniendo rango tres. Por unicidad de la recta de un par exterior, un rayo de dos o tres puntos de un centro retirado queda como recta exterior del mismo tamaño. Los rayos unitarios no dejan ningún par. Los centros conservados mantienen todas sus particiones.

## 2. Enumeración y lectura de cada tabla

La anticadena usa $4+5+6=15$ de los 36 pares exteriores. Para el resto enumeré los multiconjuntos de centros conservados adicionales por combinaciones con repetición. Cada uno cuesta $3t+p\ge2$ pares. Por eso puede haber a lo sumo diez adicionales. Para cada multiconjunto completé la diferencia con soluciones enteras no negativas de
$$
 c_2+3c_3+6c_4+10c_5=21-\sum_{\text{adicionales}}(3t+p).
$$
Aquí $c_s$ cuenta las rectas enteramente exteriores del núcleo con tamaño $s$. Esta enumeración contiene toda familia necesaria. Da 2676 claves distintas.

El [verificador](segmentos/revision_columnas_nueve.py) exige ocho entradas por columna. Agrega la fila cero. En cada columna con signo $+$ cuenta los doses para recuperar $t$ y resta esa cantidad de la de unos para recuperar $p$. Comprueba la capacidad de nueve puntos y que el centro deba conservarse. En las columnas sin signo, cuenta globalmente $h_i$ entradas de valor $i$ para $1\le i\le4$. Obtiene $c_s=h_{s-1}-h_s$ con $h_5=0$. Esto invierte el aporte $s-1,\ldots,1$ de cada recta. Como las bases son cero, preservar estas cantidades conserva el multiconjunto global de partes, aunque cambie la distribución entre columnas. La fórmula de COLUMNAS_RAYOS, §2, solo usa ese multiconjunto y los totales de las filas. Las columnas positivas conservan sus entradas individuales para asignar cualquier peso propio.

Para cada línea exigí que su clave siguiera disponible y la retiré. Al terminar no quedó ninguna. Verifiqué además que cada fila $r$ suma $r$, y que en cada prefijo y cada paso de una fila a la siguiente el incremento es cero o uno. Fueron 196.176 comparaciones de filas por prefijo.

## 3. Pared y reinserción

Escribimos $D$ para la masa de los centros del núcleo. Los cortes de la pila en $z$ se miden en $x$, con altura en $y$. En la losa $jw\le z<(j+1)w$ corresponde $r=8-j$. Si la primera columna vale $k_r$, la altura en $x=0$ es a lo sumo $D+(r-k_r)w$. En efecto, la primera parte efectiva tiene longitud al menos $k_rw$. El argumento vale incluso si se omite una primera entrada nula de base cero.

La contracción de un centro a reinsertar tiene composición $(sw,w,\ldots,w,D)$, con $9-s$ partes intermedias y $s=3,2,1$ según el tamaño del mayor rayo. Con cortes medidos en $z$, su altura en esa losa es $D+(9-\max(s,j+1))w$. El último corte $9w$ es propio. Las 2676 tablas tienen $k_8=2$ y $k_7\ge1$. Verifiqué directamente las 72.252 desigualdades
$$
 8-j-k_{8-j}\le9-\max(s,j+1)
$$
para las nueve losas y los tres tamaños. Permiten la primera reinserción por [W1](../../avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md) en $x$. Después la pared es la escalera recién usada. Al reinsertar en orden $3,2,1$, la masa final aumenta y el primer tamaño no aumenta. Así la altura de la escalera siguiente es al menos la precedente en cada losa y ambas se anulan desde $z=9w$. W1 aplica en cada paso. No hace falta comparar los pesos de los centros con $w$.

**Reproducción.** Desde esta carpeta ejecutá `python3 segmentos/revision_columnas_nueve.py`. El [registro](segmentos/revision_columnas_nueve.log) incluye la huella SHA-256. El control es exacto sobre las tablas y la pared. No requiere un muestreo de pesos ni decide la realizabilidad de las claves.
