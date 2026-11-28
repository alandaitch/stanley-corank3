# Cortes del uniforme y pérdida exacta de monomios

Sea $w_0,\ldots,w_{m-1}$ una lista de pesos positivos.
Pongamos $P_i=w_0+\dots+w_i$ y $n=P_{m-1}$.
Usaremos los pares $0\le i<j\le m-2$.
El ápice uniforme del par $(i,j)$ tiene exponentes
$$u_{ij}=(P_i-1,\ P_j-P_i-1,\ n-P_j-1).$$
Escribamos $[b]_t=1+\cdots+t^{b-1}$, con $[0]_t=0$.

**Proposición.** Retengamos cualquier conjunto $K$ de ápices.
Para cada par $(i,j)$ definamos
$$
 h_{ij}=P_j-P_i-\max\bigl(\{P_b-P_a:(a,b)\in K,\ i\le a<b\le j\}\cup\{0\}\bigr).
$$
La diferencia de los histogramas, invertidos respecto de $n-3$, vale
$$
 \sum_{i<j}[w_i]_t[h_{ij}]_t[w_{j+1}]_t .
$$

**Prueba.** Fijemos abscisa $x$ y tercera coordenada $z$ de un monomio uniforme.
Para figurarlo en alguna caja, necesitamos $P_a>x$ y $P_b\le n-z-1$.
Sean $i$ el menor índice posible de entrada y $j$ el mayor de salida.
Entonces los pares que dominan estas dos coordenadas son exactamente $i\le a<b\le j$.
La segunda coordenada varía desde cero hasta $P_j-P_i-1$ en el uniforme completo.
Conservando sólo $K$, su altura disminuye exactamente $h_{ij}$.
El intervalo de $x$ tiene anchura $w_i$.
El intervalo de $z$ tiene anchura $w_{j+1}$.
Su último punto junto al último valor original de la segunda coordenada forma $u_{ij}$.
Tiene grado $n-3$. Por tanto, invertir los grados da el producto indicado.
Los distintos pares $(i,j)$ particionan todas las columnas originales. $\square$

En particular, para un ápice borrado sólo, $h_{ij}=\min(w_{i+1},w_j)$.
Desde $[i,j]$ los vecinos interiores son $[i+1,j]$ y $[i,j-1]$, cuando existen.
Sus pérdidas respectivas son $w_{i+1}$ y $w_j$.
Cualquier subintervalo propio se obtiene pasando por uno de esos dos.
Cuando $j=i+1$, la pérdida siempre es $w_j=w_{i+1}$.
Por tanto, varios borrados conservan sus cajas privadas bajo esta regla.
Cada ápice borrado no elemental conserva al menos un vecino interior de coste mínimo.
No se requiere que todos los borrados sean no adyacentes.

## Una recta doble en Fano

Usemos las siete rectas $\{k,k+1,k+3\}$ módulo siete.
Demos peso dos a los tres puntos de una recta y uno a los restantes.
Sus siete triples se dividen por cantidad de puntos dobles.
Hay seis con exactamente uno y una con los tres.

La estrategia de borrados independientes exigiría un ápice con tres lados dobles.
Sea $b_i=w_i-1$. La cantidad de lados dobles es
$$b_i+b_{j+1}+b_{i+1}b_j.$$
Sólo hay tres índices dobles.
Por tanto $j=i+1$ y los tres pesos dobles son consecutivos.
Existen exactamente cinco posiciones posibles para ese bloque.
En esas posiciones, los máximos cupos independientes simultáneos de tipo uno son $5,4,5,4,5$.
El control independiente rev_fano_binario.py los computa directamente por subconjuntos.
Ninguno alcanza las seis rectas solicitadas.

Permitiendo adyacencias, la palabra $2221111$ sí sirve.
Eliminemos, en índices desde cero,
$$ (0,1),(0,3),(0,5),(1,3),(1,5),(2,3),(2,4). $$
Cada par elemental tiene la pérdida correspondiente a su único salto.
Los demás conservan un vecino interior de coste mínimo.
Así se quitan precisamente sus cajas privadas.
El vector obtenido es $(1,3,6,10,14,18,16,8)$.
La enumeración completa encuentra 4.011 selecciones con ese vector entre 225.225 casos.
Se contaron las 35 palabras sin identificar reflexiones.

## Fano con potencias de dos

Ahora demos el peso $2^i$ al punto $i$.
Permitimos borrar cualquier subconjunto de ápices, incluso con solapes arbitrarios.
Ningún orden de las siete clases permite realizar el vector buscado con ese molde.

Las reflexiones invierten el orden y permutan la primera y tercera coordenadas.
Hay por tanto 2.520 órdenes distintos salvo reflexión.
Se necesitan ocho ápices entre quince, por el último coeficiente geométrico.
En total se comprobaron 16.216.200 conjuntos.
Sólo 4.962 tuvieron el volumen correcto, igual a 80.264.
Ninguno tuvo todos los coeficientes correctos.
fano_cualquier_subconjunto.cpp calcula cada volumen mediante inclusión-exclusión y transformación de sumas por subconjuntos.
Después calcula exactamente el numerador de cada candidato con volumen correcto.
La auditoría independiente rev_fano_todos.cpp divide el tablero por columnas.
Obtuvo los mismos tres recuentos. La conclusión sólo descarta los subconjuntos del uniforme.
