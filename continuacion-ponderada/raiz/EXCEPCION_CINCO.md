# Una recta exterior libre y quíntuples secundarias

Sea $p$ un punto de una matroide simple de rango tres.
Asignemos peso entero positivo $a$ a $p$ y peso común $b$ al resto.
El peso indica cuántas copias paralelas reemplazan cada punto.

**Teorema.** Permitamos cualquier longitud sobre una recta exterior distinguida $L$.
Cada otra recta que evita $p$ tiene a lo sumo cinco puntos.
Las rectas que contienen $p$ tienen longitudes arbitrarias.
Entonces el vector $h$ del dual ponderado es una O-sucesión pura.

**Demostración.** Primero ponemos $b=1$.
Si los puntos exteriores son colineales, la suma directa da el producto correspondiente.
Sin quíntuple secundaria se aplica [el teorema para cuatro](../local/EXCEPCION_CUATRO.md).
Si $|L|\le5$ se aplica [el teorema para cinco](EXTERIORES_CINCO.md).
Escribimos $K=|L|$, $W$ para el número exterior, y $k=W-K$.
La quíntuple secundaria aporta cuatro puntos fuera de $L$, luego $k\ge4$.
El [criterio de dominancia](../local/DIAGONALES.md) cubre $K\ge k+6$.
Quedan $5\le K\le k+5$.

Los rayos desde $p$ particionan los puntos exteriores.
Sus tamaños $g$ suman $W$.
Hay $s\ge K$ rayos porque $L$ corta cada rayo en un punto como máximo.
También $g\le k+1$.
La profundidad $i$ de la escalera tiene
$$f_i=W-1-i-\sum_g(g-1-i)^+$$
sitios, contando tamaños con multiplicidad.
Para $k\le i\le W-2$ etiquetamos esas diagonales con $0,1,\ldots,K-2$.
La etiqueta $j$ recibe exactamente $K-1-j$ sitios, la demanda de $L$.
Podemos anteponer cualquier palabra admisible porque el sufijo empieza en cero.

Las rectas secundarias de tamaños dos a cinco tienen conteos $e,t,q,v$.
Necesitamos capacidades simultáneas
$$C_1\ge t+2q+3v,\qquad C_2\ge q+2v,\qquad C_3\ge v.$$
El área $B'$ disponible en el prefijo verifica
$$B'=\binom k2+kK-\sum_g\binom g2=e+3t+6q+10v.$$
La primera igualdad resta los pares interiores a rayos y los interiores a $L$.
La segunda cuenta los restantes por su única recta secundaria.
Así las demandas están acotadas por $B'/3,B'/5,B'/10$.

Para $k\ge210$ usamos dos palabras posibles. Podemos repetir
`01230120101230101201230101201` o `01012301201012301012012301012`.
La elección depende exclusivamente de $k$ módulo 29.
Fijemos una etiqueta positiva y llamemos $\rho$ a su frecuencia.
Para la palabra periódica completa definamos
$$T(n)=\sum_{i\ge0}(n-1-i)^+[c_i=j],\quad
V(n)=29^2\bigl(T(n)-\rho\binom n2\bigr),\quad D(n)=V(n)-nV(29)/29.$$
Como la segunda diferencia de $V$ tiene suma nula en cada período, $D$ es periódica.
En el prefijo,
$$C=T(k)+K\bigl(T(k+1)-T(k)\bigr)-\sum_gT(g).$$
Las partes lineales se cancelan porque $\sum g=k+K$.
Por tanto $29^2(C-\rho B')=D(k)-\sum_gD(g)+K\Delta D(k)$.

Los valores $f_i$ son cóncavos, pues se restan funciones convexas de una lineal.
Además $f_0=s-1$ y $f_{k-1}\ge K-1$.
Sólo un rayo puede contener los $k$ puntos ajenos a $L$.
La cuerda entre ambos extremos da $2B'\ge k(s+K-2)$.
Para $d=3,5,10$ respectivamente, pongamos
$E=(\rho-1/d)29^2k/2$, $M=\max D$ y $z=\Delta D(k)$.
En las dos palabras, todas esas diferencias de frecuencia son positivas.
Basta verificar $E(s+K-2)+D(k)-sM+Kz\ge0$.
Sustituyendo $K=5+u$, $s=5+u+h$, los tres coeficientes exigidos son
$$8E+D(k)-5M+5z,\qquad 2E-M+z,\qquad E-M.$$
En cada residuo tomamos el primer $k\ge210$.
Los tres coeficientes aumentan al subir $k$ dentro del residuo.
El [cálculo racional](../geometry/rev_reserva_quintuple.py) verifica las 29 elecciones.
Enumera ambas palabras y exige una misma palabra para las tres etiquetas de cada residuo.

Para $4\le k\le209$ usamos dos comprobaciones finitas.
Los programas prueban la existencia de una palabra para *todo* perfil geométrico posible.
El [primer verificador](verifica_prefijo_cinco.py) usa las trece palabras periódicas allí escritas.
Añade [28 palabras individuales](palabras_prefijo_cinco.cert) en cinco longitudes.
Cada palabra ensayada se valida antes de calcular sus capacidades.
Con $n_g$ rayos de tamaño $g$, imponemos $\sum gn_g=k+K$, $\sum n_g=s\ge K$.
Todas las variables son enteras no negativas y $v\ge1$.
Exigimos la identidad de pares y
$$t+3q+6v+\sum_g n_g\binom{g-1}2\le\binom k2,\qquad e+t+q+v+1\ge s.$$
La primera desigualdad cuenta pares fuera de $L$.
La segunda sigue por rango de la matriz de incidencia tras eliminar $p$.
Su producto por la traspuesta suma la matriz de unos y una diagonal positiva.
Hay entonces al menos $W$ rectas, y hasta $W-s$ provienen de los rayos.
Para cada $g$ presente imponemos además
$$g(W-g)\le K-1+e+2t+3q+4v,\qquad q+3v\le\binom{k-g+1}2.$$
La primera cuenta pares entre un rayo y su complemento.
La segunda cuenta pares exteriores simultáneamente al rayo y a $L$.
Cada cuádruple aporta al menos uno y cada quíntuple aporta al menos tres.
El área $f_i$ da la capacidad exacta de cada etiqueta sumando sus diagonales.
Para cada palabra se impone que falle alguna de las tres demandas.
El sistema resultante es imposible para cada uno de los 206 tamaños.

Una [segunda demostración finita](../geometry/REVISION_PREFIJO_CINCO.md) evita el solucionador.
Enumera particiones y descarta ramas mediante cotas enteras de mochila.
Incluye la poda demostrada y el [programa completo](../geometry/prefijo_cinco.cpp).
Así existe la palabra simultánea requerida en todo el intervalo.

Agregando el sufijo llegamos a todas las demandas del espacio.
[El lema de sombras](../local/DIAGONALES.md) reconstruye las marcas necesarias.
Para $b>1$ dilatamos cada sitio a un cuadrado de lado $b$.
Cada marca conserva solamente su esquina superior derecha.
El histograma de distancias pasa a $[b]_t^2F(t^b)$, también recta por recta.
[El pegado central](MARCAS.md) admite ahora cualquier $a$. $\square$

**Control geométrico.** Extendimos una transversal en restricciones de cinco columnas sobre campos primos.
Sus nuevos puntos generan rayos unitarios y pares ordinarios fuera de la transversal.
El programa verifica cada par y reconstruye todo el vector, para tres pesos centrales.
[Incidencias y reconstrucción](prefijo_incidencias.py) · [Registro](prefijo_incidencias.log)
