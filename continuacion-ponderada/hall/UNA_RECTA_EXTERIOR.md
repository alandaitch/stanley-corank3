# Una recta exterior excepcional y las restantes de hasta tres puntos

**Teorema.** Fijemos un centro $p$ con peso entero positivo arbitrario.
Todos los puntos exteriores tienen un mismo peso positivo.
Supongamos que cada recta que evita $p$, con una posible excepción, tiene hasta tres puntos.
Entonces el dual tiene un vector $h$ que es una O-sucesión pura.

**Prueba.** Por la dilatación de CUATRO_EXTERIORES, basta considerar pesos exteriores unitarios.
Si la eliminación de $p$ tiene rango dos, usamos el producto directo habitual.
Supongamos que su eliminación $Q$ tiene rango tres, con $W$ puntos.
Escribamos $s$ para la cantidad de grupos de $N/p$.
Sean $g_1,\ldots,g_s$ sus tamaños, y $g_*$ el mayor.
Si no hay recta excepcional, ya se aplica CUATRO_EXTERIORES.
Sea $L$ la excepción, con $\lambda\ge4$ puntos.

Cada grupo contiene a lo sumo un punto de $L$.
Entonces $W-g_*\ge\lambda-1$.
La escalera $E$ contiene todos los puntos de grado hasta $W-g_*-1$.
En efecto, para una celda $(x,y)$ basta un corte en $[y+1,W-x-1]$.
Ese intervalo tiene al menos $g_*$ enteros bajo la cota de grado indicada.
Entre cortes sucesivos, incluyendo los extremos, hay hasta $g_*-1$ enteros omitidos.
En consecuencia $E$ contiene el triángulo inicial $T=\{(x,y):x+y\le\lambda-2\}$.

Dentro de $T$ marquemos solamente su diagonal superior.
Todas las distancias internas valen $\lambda-2-x-y$.
Cualquier camino noreste que salga del triángulo pasa antes por la diagonal marcada.
Esto realiza exactamente el histograma de $L$.

Llamemos $e$ y $m$ a las restantes rectas exteriores ordinarias y triples, respectivamente.
Los pares entre grupos distintos se corresponden con las celdas de $E$ por bandas.
$L$ aporta $\binom\lambda2$ pares, tantos como celdas contiene $T$.
Por tanto $|E\setminus T|=e+3m$.

La matroide simple $Q$ tiene al menos $W$ rectas.
En efecto, su matriz de incidencia tiene producto con su traspuesta positivo definido.
Ese producto suma la matriz de unos y la diagonal de entradas $d_x-1$.
Aquí $d_x\ge2$ porque $Q$ tiene rango tres.
Al restar las rectas de $Q$ que eran grupos, quedan sólo rectas exteriores.
Restamos tantas como grupos tienen al menos dos puntos.
$W$ menos ese número es al menos $s$, sumando grupo por grupo.
Así $1+e+m\ge s$.

La escalera tiene $s-1$ esquinas.
Fuera de $T$ quedan al menos $e+3m-(s-1)\ge2m$ celdas que no son esquinas.
Al menos $m$ tienen el mismo grado módulo dos.
Dejemos $m$ de ellas sin marcar; marquemos todas las otras celdas exteriores a $T$.
Cada celda elegida tiene algún sucesor inmediato en $E$.
Éste sigue fuera de $T$ y tiene la paridad contraria.
Luego está marcado. Las distancias exteriores son uno en $m$ celdas y cero en las restantes.
Ese histograma corresponde precisamente a las $m$ rectas triples y las $e$ ordinarias.
Todas las esquinas están marcadas.
Aplicamos el criterio de pegado y concluimos. $\square$

una_recta_exterior.py controla directamente 480 espacios y 56.187 celdas.
El control independiente rev_diagonales.py reconstruye el ideal tridimensional.
