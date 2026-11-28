# Pesos independientes sobre una recta completa

Partamos de la [inflación transversal](COLUMNAS_TRANSVERSALES.md) de una geometría macroscópica en $h≥3$ puntos.
Cada punto macroscópico da un rayo de $g$ puntos exteriores.
El centro común es $p$.
Exigimos que cada diseño transversal empleado exista y $g≥h-2$.

**Teorema.** Fijemos un rayo arbitrario.
Los $g$ puntos de ese rayo y el propio centro admiten pesos independientes.
Todos los puntos de los demás rayos comparten un peso positivo arbitrario $b$.

**Identidad en una recta.** Sea $L$ una recta de pesos $w_1,\ldots,w_l$.
Pongamos $P_i=\sum_{j<i}w_j$ y $[n]=1+t+\cdots+t^{n-1}$, incluyendo $[0]=0$.
Su contribución al histograma de marcas es
$$F_L(t)=\sum_{i=1}^l[w_i][P_i].$$
En efecto, la escalera de rango dos contiene una franja $w_i$ por $P_i$ para cada $i$.
La esquina de cada franja tiene grado total $\sum_iw_i-2$.
Invertir los grados convierte el polinomio de esa franja en $[w_i][P_i]$.
Con sólo una clase previa, consideramos su contribución inicial cero.
Así, agregar una clase de peso $c$ a una recta de peso $P$ añade $[c][P]$.

**El núcleo.** Llamemos $v$ al rayo especial y eliminémoslo por completo.
Quedan $h-1$ grupos de $g$ puntos con multiplicidad $b$.
Cada macrorrecta conserva su diseño restringido si todavía contiene dos grupos.
Al conservar sólo uno, desaparece como recta exterior.
Las macrorrectas restantes vuelven a formar un espacio lineal, posiblemente colineal.
La construcción matricial sólo usa las parejas y sigue valiendo en ese caso.

Sea $H$ la mayor longitud macroscópica tras la eliminación.
Tenemos $H≥2$ porque quedaron dos grupos.
Elijamos último un punto de una macrorrecta de longitud $H$.
La matriz $D$ tiene entonces $D_{h-2,H-1}≥1$.
La matriz simétrica construida en el lema tiene diagonal positiva.
Esto resulta directamente de sus incrementos complementarios, la inducción residual y las sumas.
Por tanto, $(AD)_{h-2,H-1}≥1$.
La franja izquierda del núcleo puede comenzar con una parte de longitud $H-1$.
Situemos esa parte en su extremo izquierdo.
Las marcas unitarias de la franja se repiten en todas sus filas.

Dilatemos el tablero por $b$ y marquemos solamente las esquinas superiores derechas de las marcas dilatadas.
Todo sitio con residuos $e,f$ adquiere distancia $bD+(b-1-e)+(b-1-f)$.
Esto se obtiene elevando cada marca dominante al mismo rincón de su bloque.
El histograma resultante se multiplica por $[b]^2$ tras sustituir $t$ por $t^b$.
Coincide con el cambio de cada recta exterior.
Todas las marcas antiguas tienen ahora ordenada congruente con $-1$ módulo $b$.
Desde un sitio inmediatamente a la izquierda del núcleo, una marca exige al menos $(H-1)b$ pasos horizontales.

**Añadir el rayo.** Denotemos sus pesos por $c_1,\ldots,c_g$.
Se añade una franja izquierda de ancho $\sum_jc_j$ y altura $(h-1)gb$.
Subdividamos horizontalmente la franja según $c_1,\ldots,c_g$.
Verticalmente usamos $g$ segmentos de longitud $(|L|-1)b$ por cada macrorrecta $L$ que contenía $v$.
Esas alturas suman $(h-1)gb$ porque las macrorrectas por $v$ particionan los restantes puntos.
Marcamos todos los rincones superiores derechos de este reticulado rectangular.

Consideremos primero los caminos que permanecen dentro de la nueva franja.
La distancia a su propia esquina es mínima porque las subdivisiones son comunes.
El máximo vertical de un segmento de largo $mb$, desde ordenada $y$, vale
$$(m-1)b+\delta_b(y),\qquad \delta_b(y)=b-1-(y\bmod b).$$
Aquí usamos una cota superior, con igualdad sobre su primer subintervalo de longitud $b$.
Siempre $m-1=|L|-2≤H-1$.
En efecto, $L$ conserva $|L|-1$ puntos al borrar $v$.
Al entrar al núcleo hacen falta al menos $(H-1)b$ pasos horizontales adicionales.
Cualquier marca antigua exige además al menos $\delta_b(y)$ pasos verticales.
Así, atravesar la frontera tampoco mejora la distancia local.

Cada segmento horizontal $c_j$ aporta $g[c_j][(|L|-1)b]$ por macrorrecta $L$ incidente en $v$.
Precisamente $g$ bloques de su diseño transversal pasan por ese punto del rayo.
Las restantes clases de cada bloque pesaban $(|L|-1)b$.
La identidad inicial demuestra que la nueva franja paga exactamente su incremento.
Si $|L|=2$, estos bloques eran singletones antes y ahora aportan todo $[c_j][b]$.
Las otras rectas exteriores conservan su contribución.
Las nuevas y antiguas esquinas de la escalera están marcadas.
El criterio de paredes permite cualquier multiplicidad positiva de $p$. $\square$

## Un segundo rayo de pesos independientes

Consideremos ahora un solo diseño transversal con $h$ rayos antiguos homogéneos de peso $b$.
Pongamos $P=hb$ y mantengamos $g$ puntos por rayo.
Añadamos un primer rayo de pesos $c_1,\ldots,c_g$, como en el teorema.
En su franja elijamos ancho $\alpha=\max c_j$ para la primera columna desde la izquierda.
Su reticulado vertical tiene períodos $P$.
Sea $d=\gcd(P,c_1,\ldots,c_g)$.

**Criterio.** Un segundo rayo admite pesos completamente independientes $u_1,\ldots,u_g$,
si las alturas $P+c_j$ admiten un orden con la siguiente propiedad.
Para cada $1≤i≤g$, un corte acumulado, incluyendo el final, cae en $[iP,iP+\alpha]$.

Esto sucede si todos los $c_j$ son múltiplos de $P$.
También sucede si $\alpha-\alpha_2≥P-d$, donde $\alpha_2$ es la segunda mayor masa $c_j$.

**Prueba.** Añadimos una franja de columnas $u_j$ y alturas $P+c_k$.
Cada pareja formada por los dos rayos nuevos pertenece a una única transversal.
Su incremento exacto es $[u_j][P+c_k]$, realizado por su rectángulo.
Miremos una ordenada $y$ desde la franja nueva.
Si $y<gP$, sea $iP-1$ la primera ordenada marcada de la franja anterior.
La condición asegura una esquina propia a lo sumo $\alpha$ pasos más arriba.
Para cruzar hacia la siguiente columna del núcleo se requieren esos $\alpha$ pasos horizontales.
Por eso la distancia de la propia esquina sigue siendo mínima.
Con $y≥gP$ ya no hay núcleo a la derecha de la nueva franja.

En el caso múltiplo de $P$, cada brecha mide a lo sumo $P+\alpha$ y es múltiplo de $P$.
La primera frontera que alcanza $iP$ excede $iP$ a lo sumo en $\alpha$.
Para el otro criterio, situemos la altura $P+\alpha$ primero.
Si este primer corte alcanza $iP$, ya cumple la cota superior.
Las restantes brechas alcanzan a lo sumo $P+\alpha_2≤\alpha+d$.
En la malla de paso $d$, el siguiente corte vuelve a quedar dentro de la ventana.
Las marcas y la identidad anterior completan la prueba. $\square$

**Corolario.** En cualquier $TD(3,g)$, dos rayos enteros admiten pesos independientes si el tercero es unitario.
El centro $p$ también admite cualquier multiplicidad.

En efecto, con un solo rayo homogéneo inicial tenemos $h=1$ y $P=b$.
Inicialmente el tablero está vacío.
La primera franja tiene anchos $c_j$ y $g$ tramos verticales de altura $b$.
Cada pareja de puntos entre ambos rayos aporta exactamente su rectángulo.
El argumento del segundo rayo se aplica directamente.
Para $b=1$, la condición de divisibilidad es automática.
Para $g=1$, basta aplicar directamente el mismo argumento rectangular.

Si cada rayo sucesivo tiene masa constante por punto, puede iterarse la misma construcción.
Al pasar de períodos $P$ a $P+c$ bastan cortes de $P+c$ dentro de $[iP,iP+c]$.
Esto vale si $P\mid c$, o si $c≥(g-1)P$.
En el último paso las multiplicidades puntuales vuelven a quedar libres.

**Controles.** `recta_libre_transversal.py` verificó 32 inflaciones auténticas con pesos independientes.
Reconstruyó 51.514 rectas exteriores y 994.977 distancias.
`transversal_pesos_rayos.py` comprobó 70 diseños, incluyendo 30 con al menos tres multiplicidades exteriores.
`dos_rayos_independientes.py` verificó 140 diseños con ambos rayos de pesos diferentes.
Comprobó 2.763.571 posiciones, incluyendo núcleos de un solo rayo.
Los controles independientes reconstruyeron incidencias y verificaron todas las distancias.
Fueron 75 macroinflaciones ponderadas en `../hall/rev_recortes_y_rayoponderado.py`.
Para el segundo rayo hubo 40 diseños en `../hall/rev_segundo_rayo.py`.
