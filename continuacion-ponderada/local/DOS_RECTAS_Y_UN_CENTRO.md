# Dos rectas y un punto adicional

El soporte consiste en dos rectas disjuntas $L,T$ y un punto $z$ exterior.
Las rectas adicionales con tres puntos son tríos $(a_i,b_i,z)$, con $a_i\in L$, $b_i\in T$.
Forman un emparejamiento, pues dos puntos determinan una recta.
Denotemos los pesos respectivos por $A_i,B_i,Z$.

**Teorema.** Cualquiera de las condiciones siguientes garantiza una realización pura.

1. Todos los $A_i$ salvo a lo sumo uno satisfacen $A_i\ge Z$.
2. Existe un orden de los pares con $0\le B_i-B_{i+1}\le A_{i+1}$ entre vecinos.

Podemos también intercambiar $L,T$ antes de aplicar cualquiera de las condiciones.
En particular, la segunda admite compañeros $b_i$ de peso común.
Los pesos de todos los otros puntos quedan libres en ese caso.

**Reducción.** Primero suprimamos los puntos de $L$ sin pareja.
Los puntos sin pareja de $T$ permanecen.
Pondremos sus grupos individuales al principio de todas las composiciones, en el mismo orden.
Denotemos este prefijo constante por $G$.

Borremos sucesivamente $a_1,\ldots,a_m$, luego $z$.
En cada fila $a_i$, los $a_j$ posteriores forman un único grupo final, cuando existen.
Además de $G$, hay un puesto individual para cada $b_j$.
Sólo el puesto de $b_i$ incorpora también $z$.
Cada composición así descrita exhibe exactamente los grupos de la contracción real.

**Primera condición.** Pongamos primero el eventual $a_i$ de peso menor que $Z$.
Después de $G$, ordenemos los puestos por $b_1,\ldots,b_m$ en todas las filas.
Entre filas consecutivas, el peso $Z$ pasa del puesto $i$ al siguiente.
Cada corte superior aparece abajo en la misma posición, igual o aumentado en $Z$.
El último grupo sobre $L$ solamente genera el corte que lo precede.
Como $Z\le A_{i+1}$, todas las ventanas llegan al corte inferior correspondiente.

**Segunda condición.** Después de $G$ pongamos $b_i$ primero.
Continuemos con los restantes $b_j$, respetando el orden global.
El peso $Z$ pertenece siempre al primer puesto posterior a $G$.
Entre las filas $i,i+1$, intercambiamos $b_i$ y $b_{i+1}$ dejando los demás puestos fijos.
Estos dos puestos pueden estar separados por compañeros anteriores.
En cualquier prefijo, la diferencia inferior menos superior vale cero o $B_i-B_{i+1}$.
El extremo anterior al grupo final sobre $L$ mantiene igual peso.
La desigualdad del enunciado vuelve a garantizar todas las ventanas.

**Terminación.** Para borrar $z$ conservamos el último orden sobre $T$.
Se desprende $Z$ del puesto del último compañero.
Los cortes anteriores difieren de los nuevos en cero o $Z$.
El resto es colineal, por lo que la construcción termina como un prisma.
El resultado tiene su primer centro en $L$.

Si quedan puntos suprimidos de $L$, podemos agregarlos uno a uno.
La primera extensión es libre cuando sobre $L$ solamente sobrevive un punto.
En otro caso se aplica directamente el lema de extensión principal sobre $L$.
Ambos pasos devuelven un primer centro sobre $L$.
Cuando no existen parejas, partimos de $T$ y $z$, que forman un prisma.
Agregamos primero dos clases libres de $L$, si están disponibles.
Luego completamos su recta mediante extensiones principales. ∎

En particular los ejemplos ponderados de PALOMAR_CONJETURA_C.md admiten una pila alternativa para todo $m$.
dos_rectas_sumidero.py construye las pilas y compara sus coeficientes con la fórmula por rectas.

**Intento más fuerte.** También ensayamos borrar primero $z$ utilizando el certificado de bloques para $L,T$.
Una pared en los dos ejes exteriores requiere cortes de sumas parciales $A_i+B_i$ alrededor de $\sum A_i$.
Cada extremo tiene un margen dado por el máximo peso del lado correspondiente.
La búsqueda dos_rectas_centro.py encontró fallos conjuntos para esa prueba y la segunda condición.
El primer ejemplo usa $A=(2,8,2048)$ y $B=(2,32,1024)$.
Esto deja abierta la construcción para dos rectas y un centro con todos sus pesos libres.
