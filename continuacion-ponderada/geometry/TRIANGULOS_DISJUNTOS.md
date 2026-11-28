# Triángulos disjuntos para un centro de peso arbitrario

Sea $p$ una clase excepcional. Las otras clases reciben un mismo peso positivo.
Trabajamos con pesos exteriores unitarios y dilatamos al final.
Sean $s$ los grupos de la contracción en $p$, con tamaños $g_i$.
Escribamos $W=\sum g_i$ y $G=\max g_i$.
Tomemos la escalera $E$ de esa contracción, con cualquier orden de grupos.
Entre las rectas exteriores hay $e$ ordinarias, $t$ triples y $r$ largas.
Aquí llamamos largas a las de al menos cuatro puntos.
Sus tamaños son $\ell_1,\ldots,\ell_r$.
La cantidad de sitios de $E$ es
$$B=\sum_{i<j}g_i g_j=e+3t+\sum_h\binom{\ell_h}{2}.$$

Para $m=\ell-2$ utilizamos el triángulo discreto
$$D_m(a,b)=\{(a+i,b+j):i,j\ge0,\ i+j\le m\}.$$
Su diagonal superior es $i+j=m$.
Su interior, en este texto, es el conjunto $i+j<m$.

**Teorema de colocación.** Supongamos que podemos colocar en $E$ un triángulo por recta larga.
Sus sitios deben ser disjuntos entre diferentes triángulos.
Si $e+t\ge s-1$, existe un certificado para cualquier peso del centro.

**Prueba.** Asignamos marca a cada sitio de las diagonales superiores.
Dentro de un triángulo, las restantes marcas quedarán prohibidas.
Un sitio $(a+i,b+j)$ alcanza una marca a distancia exactamente $m-i-j$.
En efecto, puede subir verticalmente hasta su diagonal.
Cualquier camino noreste sólo sale del triángulo después de alcanzar esa misma diagonal.
Esta contribución al histograma es $\ell-1,\ell-2,\ldots,1$.

Fuera de todos los triángulos quedan exactamente $e+3t$ sitios.
Descartemos los sitios maximales de $E$ como candidatos a huecos adicionales.
Hay como máximo $s-1$.
También descartemos aquellos cuyos sucesores existentes pertenecen todos a interiores triangulares.
Un candidato así debe tener ambos sucesores.
En efecto, cada sitio interior triangulado tiene disponibles sus dos sucesores.
Si el sucesor derecho está en un interior, subir desde allí exige otro sitio de $E$.
Por divisibilidad, el sitio original también puede subir.
La misma conclusión vale intercambiando ambos ejes.

Los dos sucesores tampoco pueden pertenecer a interiores del mismo triángulo.
Entonces su predecesor común también pertenecería a ese triángulo.
Si pertenecieran a interiores distintos, el punto diagonal siguiente pertenecería a ambos triángulos.
En efecto, desde cada sucesor interior se permite otro paso hacia el noreste.
Esto contradice la disyunción.
Por tanto, todos los sitios exteriores no maximales son candidatos.

Quedan al menos $2t$ candidatos.
Elegimos $t$ con la misma paridad de la suma de coordenadas.
Dejamos esos $t$ sitios sin marcar y marcamos todos los demás sitios exteriores.
Cada elegido tiene algún sucesor fuera de todos los interiores.
Si ese sucesor pertenece a una diagonal triangular, está marcado.
Si queda exterior, su paridad opuesta también garantiza la marca.
Por tanto, cada elegido aporta exactamente uno a la distancia.
Todas las esquinas de $E$ quedaron marcadas.
El histograma combina los perfiles correctos de todas las rectas exteriores.
El criterio MARCAS prueba la afirmación para cualquier peso del centro.
La dilatación planar restituye toda multiplicidad exterior común. $\square$

## Una condición sin búsqueda geométrica

Supongamos $r\ge1$.
Pongamos
$$D=\left\lfloor\frac{W-G+1}{2}\right\rfloor,\qquad H=\sum_{h=1}^r(\ell_h-1)^2.$$

**Corolario.** Si $H\le D^2/4$, existen los triángulos y el certificado anterior.

**Prueba.** $E$ contiene todos los sitios de grado hasta $W-G-1$.
En efecto, cada intervalo entero $[y+1,W-x-1]$ correspondiente contiene al menos $G$ enteros.
Por tanto contiene un corte interno de la escalera.
Las brechas entre cortes sucesivos, incluyendo ambos extremos, miden a lo sumo $G$.
En particular, $E$ contiene el cuadrado de $D$ filas y $D$ columnas.

Ordenamos cuadrados de lados $\ell_h-1$ por tamaño decreciente.
Los ubicamos consecutivamente en estantes de anchura $D$.
Abrimos un estante nuevo sólo cuando el siguiente cuadrado ya no cabe.
Todo estante cerrado utiliza más de la mitad de su anchura.
En otro caso, el siguiente cuadrado mediría más de $D/2$.
El estante anterior ya contendría un cuadrado de tamaño al menos igual, contradicción.

El área usada de cada estante cerrado supera $D/2$ veces la altura del siguiente.
En efecto, ninguno de sus cuadrados es más bajo que el primer cuadrado siguiente.
Sumando, la altura total es a lo sumo
$$\max_h(\ell_h-1)+2H/D\le D.$$
Así todos los cuadrados caben dentro del cuadrado declarado.
Alineamos cada triángulo con la esquina inferior izquierda de su cuadrado.
Su huella tiene anchura y altura $\ell_h-1$.
Así las huellas son disjuntas en sitios, que es lo requerido.

Verifiquemos también el cupo de candidatos.
Escribamos $u=W-G$. Se cumple $B\ge Wu/2$ pues $\sum g_i^2\le GW$.
Además $H\le(u+1)^2/16\le u^2/4\le Wu/4$.
Así
$$e+t\ge(e+3t)/3\ge(B-2H/3)/3\ge Wu/9.$$
En efecto, $\binom{\ell}{2}\le2(\ell-1)^2/3$ para $\ell\ge4$.
Como $H\ge9$, la hipótesis fuerza $D\ge6$ y $u\ge11$.
Concluimos $e+t\ge W\ge s-1$, como se necesitaba. $\square$

**Ejemplos.** Tomemos $r$ índices y un punto exterior $u_{ij}$ por pareja.
Añadamos tres grupos por $p$, cada uno con $2r$ puntos nuevos.
Cada $u_{ij}$ forma un grupo individual por $p$.
Para cada $i$, una recta exterior reúne todos los $u_{ij}$ incidentes.
Agreguémosle también el punto número $i$ de cada grupo grande.
Cada recta larga así obtenida tiene $r+2$ puntos.
Podemos agregar triples que respeten la unicidad de parejas.
Todos los pares restantes generan rectas ordinarias.
Es un espacio lineal porque dos rectas especificadas jamás comparten dos puntos.

Aquí $W=\binom r2+6r$, $G=2r$ y $\sum_h(\ell_h-2)=r^2$.
Desde $r=9$, esa suma supera $W-G-1$.
Para $r=9,10,11,13,16,19,21$, el programa da colocaciones bidimensionales explícitas.
En esas siete incidencias comprueba las distancias de todos los sitios.
El corolario garantiza además la construcción para todo $r$ suficientemente grande.
En efecto, $H=r(r+1)^2$ crece cúbicamente, mientras $D^2$ crece cuárticamente.

triangulos_dos_dimensiones.py construye los siete espacios y comprueba sus histogramas.
rev_triangulos_pegados.py comprueba separadamente el caso de triángulos unidos por sus puntas.

**Límite del método.** En el plano proyectivo de orden tres fijemos cualquier centro.
Hay cuatro grupos de tres puntos y nueve rectas exteriores de cuatro.
Cada recta exigiría seis sitios. La escalera completa contiene 54 sitios.
Por ello nueve triángulos disjuntos de grado dos deberían cubrirla enteramente.
Las tres primeras filas tienen nueve sitios.
Cada triángulo contribuye sucesivamente tres, dos y un sitios desde su fila inicial.
En la primera fila deben comenzar tres triángulos.
En la segunda debe comenzar uno.
En la tercera, los anteriores aportan cinco sitios.
Los cuatro restantes impiden comenzar un número entero de triángulos.
Esto descarta esa colocación para esta incidencia.
El método de marcas sí resuelve el ejemplo.
