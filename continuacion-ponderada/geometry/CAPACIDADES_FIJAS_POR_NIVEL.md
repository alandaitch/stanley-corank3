# Caracterización exacta de las demandas para un reparto fijo de filas

Fijemos el máximo $k$. Asignemos previamente algunas filas físicas a cada nivel.
Una fila sirve a una sola etiqueta. Una etiqueta inicial ocupa dos filas.
Podemos permutar las filas y cadenas dentro de cada nivel.
Sean $R_j$ las sumas deseadas.
Las cadenas positivas decrecen estrictamente, admitiendo repeticiones de $k$.
Prolongamos cada cadena con ceros.

**Capacidades efectivas.** Ordenemos las capacidades decrecientemente por nivel, truncándolas en $k$.
En el nivel inicial conservemos las posiciones pares, numeradas desde uno.
Llamemos $C_j$ a las listas obtenidas, completadas con ceros a la derecha.
Definamos
$$f(t)=\min(t,1)+\min(t,k-1).$$
Representa la mínima etiqueta anterior requerida por $t$.
Su inversa superior $g(u)=\max\{t\le k:f(t)\le u\}$ vale $k$ cuando $u=k$.
Para $u<k$ vale $(u-1)^+$.
Pongamos $U_1=C_1$ y, para $j>1$, tomemos
$$U_{ji}=\min(C_{ji},g(U_{j-1,i})).$$

Cualquier testigo permite ordenar las etiquetas decrecientemente en cada nivel.
Esas permutaciones preservan su asignación factible.
En efecto, el estadístico de orden preserva las desigualdades coordenadas.
La función creciente $f$ conmuta con el ordenamiento.
Para el primer nivel, $i$ etiquetas mayores requieren al menos $2i$ filas suficientes.
Recíprocamente, emparejar filas adyacentes alcanza todas las capacidades indicadas.
Así basta exigir filas de etiquetas decrecientes por nivel con $U_j$ como cotas.
El algoritmo puede reservar filas con etiqueta cero y simplemente omitirlas al terminar.

**Algoritmo.** Recorremos los niveles desde el último.
Sea $v$ la asignación ya elegida en el nivel siguiente; inicialmente vale cero.
En el nivel $j$ comenzamos con $L_i=f(v_i)$.
Si $R_j$ queda fuera de $[\sum_i L_i,\sum_i U_{ji}]$, rechazamos.
En otro caso repartimos $R_j-\sum_iL_i$ de izquierda a derecha.
Llenamos cada coordenada hasta $U_{ji}$ antes de pasar a la siguiente.
El resultado $w$ es decreciente y realizable.

**Teorema.** El algoritmo acepta exactamente las demandas realizables con ese reparto de filas.

**Prueba.** Para una sucesión decreciente $x$, escribamos $S_t(x)=\sum_{i>t}x_i$.
Tras cualquier paso, el algoritmo minimiza simultáneamente todos los $S_t$.
En efecto,
$$S_t(w)=\max\big(S_t(L),\ R_j-\sum_{i\le t}U_{ji}\big).$$
Si $S_t(v)\le S_t(v')$ para todo $t$, también ocurre luego de aplicar $f$.
Para cada $a\ge0$ basta usar
$$S_t(\min(v,a))=\min_{s\ge t}\big((s-t)a+S_s(v)\big).$$
Aplicando la fórmula con $a=1,k-1$ y sumando, resulta lo afirmado.
Por inducción, cualquier testigo del sufijo profundo exige al menos $S_t(L)$.
La otra cota de $S_t(w)$ se deduce de las capacidades del prefijo.
Si el algoritmo rechaza por exceso de capacidades, ninguna asignación alcanza el total.
Si rechaza por defecto, ninguna asignación anterior mejora el mínimo necesario.
Esto demuestra la equivalencia. □

**Corolario para cajas cartesianas.** Sean $l_j\le R_j\le h_j$ intervalos enteros.
Ejecutemos solamente el algoritmo en el vértice superior $(h_j)$.
La caja completa es realizable si y sólo si dicho vértice se acepta
y $\sum_i f(v_{j+1,i})\le l_j$ en cada paso de esa ejecución.

En efecto, las dos fórmulas de sufijos son monótonas en sus argumentos.
Por inducción, reducir cualquier demanda profunda nunca aumenta ningún mínimo exigido.
Todas las cotas inferiores de la caja siguen siendo suficientes.
Para la necesidad, fijemos las demandas más profundas en sus máximos y $R_j=l_j$.
El mínimo demostrado obliga entonces a la desigualdad individual. □

El [programa](filas_por_nivel.py) comparó el criterio con asignaciones sin ordenar.
Recorrió 1.600 plantillas independientes.
Coincidieron 27.770 objetivos individuales y 24.000 cajas completas. [Registro](filas_por_nivel.log)
La [revisión independiente](../hall/rev_cadenas_por_niveles.py) enumeró además 100.000 demandas y 100.000 cajas.
Incluyó saturaciones y niveles vacíos. [Registro](../hall/rev_cadenas_por_niveles.log)
