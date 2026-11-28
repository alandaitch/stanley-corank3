# Una obstrucción racional al tablero de columnas modulares

Sea $A$ una recta modular en una matroide simple de rango tres.
Hay $k$ puntos exteriores. Cada punto $p$ de $A$ determina su partición exterior $\pi_p$.
Una recta modular encuentra todas las secantes exteriores en algún punto del espacio.
Consideremos el [tablero de alturas permutadas](OCHO_EXTERIORES_COMUNES.md).
Situemos simultáneamente todos los puntos de $A$ como columnas distinguidas.
Supongamos que todos tienen pesos individuales y los exteriores tienen peso común.
No quedan rectas sin un centro, excepto la principal.
La suma de parejas entre los grupos de todos los centros vale $\binom{k}{2}$:
cada pareja exterior pertenece exactamente a uno de esos grupos.
Por tanto, los $k$ pisos únicamente contienen las partes distinguidas.
En el piso $s$ sus alturas ordinarias suman $k-s$.

El criterio simbólico de anidamiento exige pendientes cero o uno en cada prefijo interior.
También cumplen esa condición los prefijos vacíos y completos.
La altura individual de una columna es la diferencia entre dos prefijos consecutivos.
Por tanto puede cambiar a lo sumo uno entre pisos.
En el último piso todas las alturas valen cero.

Si $\pi_p=(g,1,\ldots,1)$, su multiconjunto de alturas contiene $1,2,\ldots,g-1$ exactamente una vez.
Todos sus demás elementos valen cero.
Para $g\ge3$, la altura $g-1$ debe figurar en el primer piso.
En efecto, un máximo interior necesitaría dos vecinos distintos de altura $g-2$.
El último piso tampoco acepta una altura positiva.
En particular, esas columnas deben cumplir
$$\sum_{p:\,\pi_p=(g_p,1,\ldots),\ g_p\ge3}(g_p-1)\le k-1.$$

Tomemos los siete vectores binarios no nulos, como puntos proyectivos sobre los racionales.
Sus secantes comprenden seis triples y tres parejas.
Tomemos $A$ de ecuación $X+2Y+4Z=0$.
Intersectemos las nueve secantes con $A$ e incluyamos esos nueve puntos.
Son distintos entre sí y ninguno pertenece al conjunto inicial.
Estas afirmaciones se verifican por productos vectoriales en el [control exacto](obstruccion_modular.py).
Al pasar al espacio resultante, cada centro tiene un único grupo exterior no individual.
Las seis triples exigen $12$ unidades iniciales, pero hay seis plazas.
Falla el criterio simbólico de columnas incluso en una configuración proyectiva racional.

Este ejemplo admite una pared distinta: sus particiones se ordenan por refinamientos.
La prueba para [una secante por centro](../raiz/PESOS_EN_RECTA_CON_SECANTES.md) cubre todos sus pesos.
El ejemplo identifica el obstáculo para el tablero con todos los centros distinguidos.

[Registro de incidencias y columnas](obstruccion_modular.log)

Un [segundo cálculo](../raiz/rev_obstruccion_modular.py) utilizó coordenadas afines y pendientes racionales.
Obtuvo nueve direcciones y la demanda forzada doce. [Registro](../raiz/rev_obstruccion_modular.log)
