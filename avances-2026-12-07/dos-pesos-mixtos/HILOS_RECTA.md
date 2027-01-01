# Pesos libres en toda una recta inicial, incluso con posiciones ausentes

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## Enunciado

Sea $L$ una recta completa de una geometría simple de rango tres y sea $T$ su complemento. No se supone posición general en $T$. Fijamos un orden de inserción en $T$ y pesos enteros positivos de suma $D$ en esos puntos. Buscamos una pila real en un eje que inserte primero $L$ y luego $T$. En el sentido de borrado es la condición (P1) de [Fichas](../../avances-2026-12-04/w2-fichas/RESULTADO.md).

En las palabras de $T$ usamos para cada $f\in L$ las marcas de [Hilo de bloques](HILO_DE_BLOQUES.md). En la palabra de centro $c$ se marca el bloque de la recta $cf$ sin $f,c$, restringido a las letras ya presentes. Si está vacío se elige un corte como marca de longitud cero. Dos marcas positivas no pueden reclamar el mismo bloque porque la recta por dos puntos de $L$ no contiene a $c$.

**Teorema.** Son equivalentes estas tres condiciones.

1. Hay pila para una elección de pesos de $L$ en la que dos subconjuntos distintos de $L$ tienen sumas a distancia mayor que $D$.
2. Las mismas disposiciones y los mismos testigos sirven para todo peso entero positivo de cada punto de $L$.
3. Existe una pila en $T$ con todas las marcas anteriores y un orden común $f_1,\ldots,f_m$ de $L$. En cada palabra las marcas $[l_i,r_i]$ cumplen $r_i\le l_{i+1}$ para $1\le i<m$. En cada transición, con $b$ el peso del centro anterior, cada marca cumple
$$
 l_i^{\rm vieja}\le l_i^{\rm nueva},\qquad
 r_i^{\rm nueva}\le r_i^{\rm vieja}+b.                             \tag{1}
$$

En particular basta ensayar una asignación de pesos $(D+1)2^j$ para $0\le j<m$.

## Demostración

**De 1 a 3.** Una palabra de centro en $T$ tiene una clase distinta por cada punto de $L$, además de posibles clases sin punto de $L$. Entre dos palabras seguidas de ese tipo, cada corte viejo y su testigo nuevo tienen el mismo subconjunto de $L$. En efecto, si las masas exteriores respectivas son $u,v$, se tiene $0\le u\le D-b$ y $0\le v\le D$. La diferencia de masas de los subconjuntos de $L$, nueva menos vieja, pertenece a $[u-v,u+b-v]\subseteq[-D,D]$.

Por tanto todos los prefijos del orden viejo sobre $L$ aparecen entre los prefijos del nuevo. Como ambas listas de subconjuntos sin repeticiones tienen $m+1$ términos, los órdenes coinciden. Quitando $L$ se obtiene una pila de $T$, pues las comparaciones de los testigos conservan sus diferencias. Marquemos los bloques restantes o las posiciones donde se borraron clases enteras. Los cortes inmediatamente anterior y posterior a $f_i$ en la palabra vieja tienen testigos que quedan respectivamente antes y después de $f_i$ en la nueva. Restar las masas comunes de $L$ da (1).

**De 3 a 2.** Insertamos cada $f_i$ en el bloque que marca o como bloque nuevo en su corte. Si coinciden marcas vacías se usa el orden común. Consideremos un corte viejo que contiene los primeros $k$ puntos de $L$. Quitados esos puntos, su masa $t$ está en
$$
 [r_k^{\rm vieja},l_{k+1}^{\rm vieja}].
$$
Por convenio $r_0=0$ y $l_{m+1}$ es la masa exterior total de la palabra respectiva. Tomemos un testigo de $t$ en la pila de $T$. Si está fuera de $[r_k^{\rm nueva},l_{k+1}^{\rm nueva}]$, lo reemplazamos por el extremo más próximo de ese intervalo. Sigue siendo un corte. Sigue en $[t,t+b]$ porque el extremo inferior no supera $t+b$ y el superior alcanza $t$, por (1) y los convenios. Sumamos a ambos cortes los mismos primeros $k$ pesos de $L$. Esto cubre incluso los huecos vacíos entre marcas contiguas. Las palabras iniciales de $L$ carecen de cortes propios y el primer paso hacia $T$ es automático.

**De 2 a 1.** Sirven los múltiplos de potencias de dos indicados. $\square$

## Relación con Fichas

El [Lema N y la Observación F′](../../avances-2026-12-04/w2-fichas/RESULTADO.md), §§2.1 a 2.4, distinguen el caso donde toda recta determinada por dos puntos exteriores corta a $L$. En ese caso no existen clases sin punto de $L$ y cada hueco tiene longitud cero. La comparación queda forzada en el mismo borde, como en (F). Cuando faltan posiciones, (F) puede fallar aun si existe pila. El criterio anterior permite elegir otro corte en el mismo hueco y exige que al borrar $L$ se tenga una pila del exterior. La condición de los bordes se relaciona con el Lema NI de §6.12 bis. El teorema no asegura que exista la pila exterior marcada. Tampoco exige orden fijo sobre $L$ para una pila individual de pesos sin separación.

## Revisión independiente por IA

El revisor comprobó sin código la coincidencia de las cadenas de subconjuntos y el ajuste del testigo, incluso con marcas vacías coincidentes. Señaló los convenios para el primer y último hueco y el arranque de la recta. Ningún humano revisó este texto.

## Con la pila exterior fijada basta comprobar pares

Para un orden dado de $L$ basta que cada marca sea realizable por separado y que cada par lo sea en el sentido pedido, siempre sobre la misma pila de $T$. Para hallar el orden se prueban ambos sentidos de cada par. Si ninguno sirve se rechaza. Si solo sirve uno, se impone esa precedencia. Basta que el grafo resultante sea acíclico. Esto da una decisión en tiempo polinómico para la pila exterior fijada.

**Prueba.** Para el orden dado, cada marca en cada fila o es un bloque forzado o tiene sus dos extremos iguales a un corte libre. Inicializamos los libres en cero. Propagamos como cotas inferiores las desigualdades (1) y $l_{i+1}\ge r_i$. Si una falla, elevamos el destino al menor corte que cumpla la cota. Si es un extremo forzado, rechazamos. Cada elevación es necesaria por monotonía. Cada variable puede subir a lo sumo tantas veces como cortes tiene su fila. Al estabilizar se tiene una solución. Este procedimiento también sirve para los tests individuales y por pares.

Un rechazo se rastrea siguiendo hacia atrás la actualización que originó cada cota. Queda un camino desde un valor inicial hasta un extremo forzado cuya cota excede su valor. Todos los pasos internos pasan por cortes libres. De izquierda a derecha la masa se conserva. Entre filas, avanzar aplica $U(x)$, el menor corte siguiente al menos $x$, y retroceder aplica $V(y)$, el menor corte anterior al menos $y-b$. Siempre existen por las masas totales.

Si el camino no cambia de marca contradice la solución individual. En otro caso empieza en una marca $i$ y termina en otra $j>i$. Olvidamos los pasos horizontales para calcular la cota. Se cumple $V(U(x))\le x$ porque la pila exterior ofrece un corte entre $x$ y $x+b$. Suprimir un avance seguido de retroceso solo puede aumentar la cota final por monotonía. Tras todas esas supresiones quedan retrocesos seguidos de avances, posibles tramos vacíos incluidos.

Tomemos una solución del par $i,j$. El extremo derecho de $i$ domina el valor inicial y sus extremos derechos dominan todas las cotas al retroceder por (1). En la fila más temprana alcanzada pasamos al extremo izquierdo de $j$, que es al menos tan grande. Sus extremos izquierdos dominan todas las cotas al avanzar. El último no excede el extremo forzado de destino. Contradicción. Un orden topológico satisface así todas las condiciones cuando no hay pares rechazados ni ciclos. $\square$

**Segunda revisión independiente por IA.** El revisor confirmó la propagación y propuso una objeción de tres marcas. El supuesto ejemplo ya falla en el par de las dos extremas. Tras comprobar esa falla revisó la supresión de avances seguidos de retrocesos y confirmó la prueba por pares. Ningún humano revisó este texto.
