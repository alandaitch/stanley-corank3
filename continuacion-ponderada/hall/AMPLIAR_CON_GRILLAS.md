# Extensiones de cualquier espacio ponderado mediante grillas racionales

Partimos de cualquier espacio lineal simplificado $S$ de rango tres con pesos positivos enteros.
Hay $v$ clases, de masa total $W_0$. Sea $t_m$ la cantidad de clases con peso $m$.

**Teorema.** Existe una grilla fija $G$ de puntos racionales con pesos uno.
Para todo entero $r$ suficientemente grande, agregamos $r$ copias de $G$ a $S$.
Conservamos las rectas internas de cada componente. Todos los pares cruzados forman rectas ordinarias.
El espacio resultante tiene el vector $h$ dual de un espacio simple de rango tres.
En particular ese vector es una O-sucesión pura.
La restricción a las clases originales devuelve $S$ con sus pesos originales.

Las longitudes de las rectas están acotadas independientemente de $r$.
Si $S$ admite coordenadas reales o racionales, podemos conservar esa representación sobre el mismo cuerpo.

## Compensación exacta por copia

Escribamos $g=|G|$ y $c_m$ para sus cantidades de rectas de longitud $m\ge3$.
Sea $d_p$ el número de rectas del espacio simplificado que pasan por $p$.
Usamos el inventario firmado
$$\nu_m=\#\{L:w(L)=m\}-\sum_{p:w_p=m}(d_p-1).$$
Al agregar las copias tenemos, para $m\ge3$,
$$\nu_m(S_r)=\nu_m(S)+r(c_m+g t_{m-1}-g t_m).$$

Cada punto anterior gana exactamente $rg$ rectas ordinarias del soporte.
Cada punto nuevo forma una recta de masa $m$ con cada clase anterior de peso $m-1$.
Las rectas entre copias tienen masa dos.
Las correcciones de grados de los nuevos puntos sólo afectan la masa uno.
Esto prueba la identidad.

## Una grilla con suficientes rectas de cada longitud

Sea $M=\max_p w_p$. Tomemos un entero $d\ge36(v+1)(M+1)^3$.
En la grilla $\{0,\ldots,d-1\}^2$ alcanzamos
$$c_m\ge d^3/(18m^3)>(t_m+1)d^2,\qquad 3\le m\le M.$$
Para demostrarlo usemos pendientes enteras $b\in[d/m,d/(m-1/2)]$.
El intervalo contiene al menos $d/(3m^2)$ enteros, porque su longitud supera $d/(2m^2)$.
Para cada pendiente, comencemos en $0\le x<d/2$ y $0\le y<d/(3m)$.
Un paso $(1,b)$ hacia atrás deja la grilla.
Los siguientes $m-1$ pasos siguen dentro.
En efecto, $1/(3m)+(m-1)/(m-1/2)<1$.
El paso $m$ supera la última fila.
La dirección es primitiva, así cada recta contiene exactamente esos $m$ puntos.
Los puntos iniciales son distintos para rectas con igual pendiente.
Multiplicando los tres conteos obtenemos la cota.

Para $m$ con $t_m>0$ la pendiente de $\nu_m(S_r)$ es positiva.
Para $t_m=0$, su valor inicial y su pendiente son no negativos.
Luego todas las cantidades requeridas son no negativas desde un $r$ efectivo.

## Levantamiento a un espacio simple

Fijemos $H$ mayor o igual que $d$, las masas lineales anteriores y $M+1$.
Todo $\nu_m$ con $m>H$ es cero.
El número de parejas solicitadas por los bloques de tamaño al menos cuatro es $F=O(r)$.
También $\nu_3=O(r)$, por la compensación exacta y el carácter fijo de $G$.

El levantamiento usa $N=W_0+rg$ puntos simples.
Un grafo sobre $N$ vértices con $F'$ aristas tiene un conjunto independiente de tamaño $N^2/(2F'+N)$ o mayor.
En un orden aleatorio, conservemos cada vértice anterior a todos sus vecinos.
La esperanza es $\sum_x 1/(1+d_x)\ge N^2/(N+2F')$, por Cauchy–Schwarz.

Coloquemos los bloques de tamaño al menos cuatro, empezando desde el mayor.
El grafo prohíbe las parejas ya utilizadas.
Para $r$ grande, $N^2>(H-1)(N+2F)$, garantizando todo bloque solicitado.
En $\mathbb Z/N$ existen $(N^2-3N+2\gcd(N,3))/6$ ternas distintas de suma cero.
En efecto, de los $N^2$ triples ordenados restamos las tres igualdades entre coordenadas.
Sus intersecciones son exactamente las $\gcd(N,3)$ soluciones de $3x=0$.
Finalmente dividimos por seis. Cada pareja pertenece a una sola terna como máximo.
Hasta $F$ ternas tocan parejas prohibidas, quedando más de $\nu_3$ cuando $r$ crece.
Usamos las solicitadas y completamos las demás parejas con rectas ordinarias.

El nuevo inventario simple coincide con $\nu_m(S_r)$ para $m\ge3$.
Para todo $j\ge3$, la cantidad de subconjuntos generadores de cardinalidad $j$ es
$$\binom Nj-\sum_{m\ge3}\nu_m(S_r)\binom mj.$$
Todo subconjunto no generador está contenido en una línea.
Un subconjunto apoyado en una sola clase quedó contado tantas veces como rectas por ella.
Esto explica exactamente la corrección de $d_p-1$.
Así los dos matroides tienen las mismas cantidades de generadores de cada cardinalidad.
Sus duales tienen el mismo vector $h$.
El [teorema del dual simple](../../continuacion-2026-11-27/informe.md) termina la prueba. □

Para conservar coordenadas, coloquemos cada nueva copia con una transformación afín genérica.
Hay que evitar un número finito de incidencias cruzadas con puntos ya ubicados.
Cada incidencia prohibida impone una ecuación polinómica propia sobre los parámetros de la transformación.
Una unión finita de esas condiciones no cubre el espacio de transformaciones sobre un cuerpo infinito.
La grilla y las transformaciones pueden elegirse racionales si las coordenadas iniciales lo eran.

## Una familia cuantitativa de pesos hasta tres

Sean $n$ unitarios y $t$ clases de peso dos o tres.
Supongamos que las rectas tienen hasta cuatro clases.
Denotemos por $e_3,e_4$ las rectas enteramente unitarias de longitudes tres y cuatro.
Bastan
$$n\ge512(t+1),\qquad t_3(n+t)\le e_3\le n^2/8,\qquad e_4\le n^2/1000.$$
La única corrección negativa posible está en $\nu_3$, y queda compensada por $e_3$.
Una recta con sólo un pesado y $j\le3$ unidades cuesta a lo sumo $6j$ parejas.
Las rectas con dos o más pesados consumen una pareja de pesados distinta.
Cada una pide hasta $\binom{12}{2}=66$ parejas del nuevo espacio simple.
Entonces $F\le6nt+33t^2+6e_4<0.019n^2$.
Además $\nu_3\le e_3+nt$.
Como $n\le N\le n+3t$, resulta $11(2F+N)<N^2$.
También $\nu_3+F\le n^2(1/8+1/512+0.019)<(N^2-3N)/6$.
Aplicamos el mismo levantamiento.

La [auditoría constructiva](rev_reemplazo_simple.py) generó 16.930 rectas largas en 87 casos.
Contrastó todos los cardinales de conjuntos generadores.
También construyó cuatro ejemplos racionales sobre la cúbica $y=x^3$.
Dos ejemplos incluyen una recta de masa doce, con cuatro clases triples. [Registro](rev_reemplazo_simple.log).
