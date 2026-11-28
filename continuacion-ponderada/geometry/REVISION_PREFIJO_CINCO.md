# Revisión del prefijo para una recta excepcional

Fijemos una recta exterior distinguida de $K$ puntos.
Las demás rectas exteriores tienen hasta cinco puntos.
Sea $k=W-K$, con $W$ el peso exterior unitario.
Reservamos el sufijo de etiquetas para esa recta, como en DIAGONALES.md.
La revisión siguiente cubre el prefijo sobrante.
Los casos con $K\ge k+6$ quedan cubiertos por el criterio de recta dominante.
Sin quíntuples secundarias, basta el teorema para cuatro puntos secundarios.

## La identificación periódica

Para una palabra periódica de longitud $p$ concentrémonos en una etiqueta $j>0$.
Definamos $T(n)=\sum_{i=0}^{n-1}(n-1-i)[c_i=j]$.
Sea $h$ el número de apariciones por período y $\rho=h/p$.
Corregimos $p^2(T(n)-\rho\binom n2)$ restándole su deriva lineal.
El resultado $D(n)$ tiene período $p$.
En efecto, sus segundas diferencias son periódicas de suma cero por período.
Elegimos la corrección lineal para obtener $D(p)=D(0)=0$.

Sea $C$ la capacidad de la etiqueta dentro del prefijo de $k$ diagonales.
Cada rayo pesa $g\le k+1$.
La contribución triangular del rayo a descontar es exactamente $T(g)$.
Como $T(k+1)-T(k)$ cuenta las ocurrencias entre las primeras $k$ letras, obtenemos
$$C=T(k)+K(T(k+1)-T(k))-\sum_g T(g).$$
Para el área $B'$ vale la fórmula análoga usando $T(n)=\binom n2$.
Las correcciones lineales se cancelan por $k+K=\sum_g g$.
Por consiguiente,
$$p^2(C-\rho B')=D(k)-\sum_g D(g)+K(D(k+1)-D(k)).$$

El área satisface $B'\ge k(s+K-2)/2$, por concavidad de sus diagonales.
Escribamos $M=\max D$, $q=D(k+1)-D(k)$.
Para garantizar $C\ge B'/d$ basta
$$\epsilon(s+K-2)+D(k)-sM+Kq\ge0,\quad
\epsilon=(\rho-1/d)p^2 k/2.$$
La condición $s\ge K\ge5$ permite escribir $K=5+u$, $s=5+u+v$.
Verificamos el término constante y ambos coeficientes de $u,v$.
En cada clase residual, el peor $k\ge210$ es el menor.
Esto vale porque las tres fases positivas tienen $\rho>1/d$.
Los denominadores relevantes son $3,5,10$.
rev_reserva_quintuple.py verifica los tres coeficientes exactamente con dos palabras de período 29.
Basta una palabra por residuo, común para las tres etiquetas.

## Enumeración independiente del tramo finito

Fijamos $4\le k\le209$ y $5\le K\le k+5$.
Suponemos presente al menos una quíntuple secundaria.
Denotemos por $t,q,v$ los conteos secundarios de triples, cuádruples y quíntuples.
Pongamos $W=K+k$.
Conocidos los tamaños de rayos, contamos
$$B'=\binom k2+kK-\sum_g\binom g2,\qquad H=\binom k2-\sum_g\binom{g-1}2.$$
Los pares exteriores a la recta distinguida dan $t+3q+6v\le H$.
En efecto, cada rayo consume al menos $\binom{g-1}2$ pares de esos puntos.
Una recta secundaria de tamaño $l$ consume al menos $\binom{l-1}2$ de los restantes.

La cota de incidencia en un rayo da también
$$t+3q+6v\le B'+K-1-\max_g g(W-g).$$
Cada recta exterior de tamaño $l$ aporta a lo sumo $l-1$ pares incidentes al rayo.
El total de pares incidentes es $g(W-g)$.
Así se obtiene la fórmula eliminando las rectas ordinarias por la identidad de pares.

Llamemos $G$ al mayor tamaño de rayo.
Una cuádruple secundaria tiene al menos dos puntos fuera del rayo y la recta distinguida.
Una quíntuple secundaria tiene al menos tres.
Allí hay a lo sumo $k-G+1$ puntos.
La unicidad de pares da
$$q+3v\le \binom{k-G+1}2.$$

Por no negatividad de las ordinarias obtenemos $3t+6q+10v\le B'$.
El mínimo de $s$ rectas exteriores, incluyendo la distinguida, da
$$2t+5q+9v\le B'-s+1.$$
Para justificar ese mínimo, la eliminación exterior tiene rango tres.
Su matriz de incidencia contiene al menos $W$ columnas.
En efecto, $AA^T$ es la suma de la matriz de unos y una diagonal positiva.
Cada punto pertenece a dos rectas como mínimo.
A lo sumo $W-s$ rayos tienen al menos dos puntos en esa eliminación.
Por tanto al menos $s$ rectas evitan al centro.

Para cada fase calculamos las tres capacidades por las definiciones.
Con $v$ fijo consideramos sólo las fases con $C_3\ge v$.
Más abajo, las fases se descartan cuando $q=C_2+1-2v$.
Con $q$ creciente y $v$ fijo, $t_{\max}+2q+3v$ no aumenta.
Esto se deduce sumando $2q$ a cada cota de $t$.
Basta entonces verificar $q=0$ y los umbrales factibles de descarte.
Cada verificación exige $C_1\ge t_{\max}+2q+3v$ y $C_2\ge q+2v$ para una fase.

Enumeramos las partes no unitarias como $g=1+e$ con $e$ creciente.
Cada parte consume al menos $e$ de los $k$ puntos fuera de la recta.
También consume $g$ del total $W$.
El peso sobrante se completa únicamente con grupos unitarios al cerrar cada elección.
Esto recorre todas las particiones admisibles.

En una rama, cada grupo nuevo modifica $dC_j-B'$ en $\binom g2-dT_j(g)$.
Una mochila proporciona la contribución mínima de todo sobrante, para cada fase y etiqueta.
Omitimos la rama si una fase garantiza $dC_j-B'\ge1-d$ en todas sus etiquetas.
Ello implica $C_j\ge\lfloor B'/d\rfloor$, que supera o iguala cada demanda correspondiente.
El programa prefijo_cinco.cpp usa esta poda y las fronteras anteriores.
Las palabras adicionales se leen de [la tabla de palabras adicionales](../raiz/palabras_prefijo_cinco.cert).
El programa valida sus etiquetas antes de usarlas.

La versión final permite también una poda por pares exteriores a la recta distinguida.
Las tres demandas verifican $F_1\le H$, $F_2\le\lfloor H/3\rfloor$ y $F_3\le\lfloor H/6\rfloor$.
Esto resulta comparando, recta por recta, sus aportes con $\binom{l-1}2$.
Para $d'=1,3,6$ usamos la misma mochila con costes $\binom{g-1}2-d'T_j(g)$.
Cada etiqueta de una fase puede certificarse por cualquiera de ambas mochilas.

**Registro.** La enumeración trató 22.145 pares $(k,K)$.
Las mochilas cerraron 21.921 pares sin expandir particiones completas.
El total cuenta 825.260 ramas descartadas y 81.701 particiones individuales.
De esas particiones, 24.261 necesitaron las cotas de incidencia conjuntas.
Sus 2.232.661 puntos de frontera alcanzaron los tres cupos.
