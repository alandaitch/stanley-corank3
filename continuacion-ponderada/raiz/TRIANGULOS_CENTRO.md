# Un centro excepcional y varias rectas exteriores largas

En un espacio lineal de rango tres, fijemos un punto $p$ de peso arbitrario.
Los $W$ puntos exteriores comparten un peso positivo.
Tomemos primero pesos exteriores unitarios.
Los grupos por $p$ son sus rectas después de retirar el centro.
Sea $G$ el mayor tamaño de grupo.
Sean $L_1,\ldots,L_r$ todas las rectas que evitan $p$ con al menos cuatro puntos.

**Teorema.** Para $r\ge1$, basta la desigualdad
$$\sum_i(|L_i|-2)\le W-G-1.$$
Bajo ella, cualquier peso del centro da una O-sucesión pura.
También vale con $r=0$, sin esa condición.

**Corolario.** Se permiten dos rectas exteriores arbitrariamente largas y cualquier cantidad de triples.
Más generalmente, basta $|\bigcup_i L_i|\ge\sum_i|L_i|-r+1$.
Esto incluye incorporar cada recta larga con hasta un punto previamente utilizado.

**Prueba del corolario.** Un grupo por $p$ corta cada $L_i$ en hasta un punto.
Fuera del grupo máximo quedan al menos $|\bigcup_i L_i|-r$ puntos.
La hipótesis implica la desigualdad del teorema.
Dos rectas distintas sólo pueden compartir un punto. $\square$

**Construcción.** Para un orden cualquiera de grupos, sea $E$ la escalera de su contracción.
Con cada corte interior $c$ unimos el rectángulo $[0,W-c)\times[0,c)$ de celdas enteras.
Sus esquinas tienen grado $W-2$. Hay $s-1$ esquinas para $s$ grupos.
Si $x+y\le W-G-1$, el intervalo $[y+1,W-x-1]$ contiene al menos $G$ enteros.
Está entre $1$ y $W-1$. Cada tramo sin cortes tiene longitud inferior a $G$.
Luego toda esa región triangular pertenece a $E$.

Pongamos $m_i=|L_i|-2$, $u_i=\sum_{j<i}m_j$, y
$$T_i=\{(u_i+x,y):x,y\ge0,\ x+y\le m_i\}.$$
Por hipótesis $T_i\subseteq E$.
Cada $T_i$ comparte solamente su extremo derecho con el triángulo siguiente.
Llamemos interior positivo a las celdas donde $x+y<m_i$, usando coordenadas locales.
Estos interiores son disjuntos. Dejémoslos sin marcar.
Inicialmente marquemos todas las demás celdas.

Dentro de un interior, la distancia noreste mínima a una marca es $m_i-x-y$.
Antes de esa cantidad de pasos todo recorrido permanece dentro del interior.
Subiendo verticalmente esa cantidad llegamos a la diagonal marcada.
Su abscisa es estrictamente menor que el extremo derecho compartido.
El único punto compartido recibe el valor correspondiente al triángulo siguiente.
En distancia $j>0$, el interior aporta exactamente $(|L_i|-1-j)^+$.

**Triples y rectas ordinarias.** Sean $t,e$ sus cantidades exteriores, respectivamente.
La escalera cuenta los pares procedentes de grupos distintos.
Cada par pertenece a una única recta exterior. Resulta
$$|E|=e+3t+\sum_i\binom{|L_i|}{2}.$$
Cada huella $T_i$ tiene $\binom{|L_i|}{2}$ celdas.
Después de descontar las intersecciones, quedan $e+3t+r-1$ celdas fuera de las huellas.

Si el exterior es colineal, usamos directamente su escalera multiplicada por el intervalo central.
En el caso restante, la simplificación exterior tiene al menos $W$ rectas.
En efecto, la matriz punto-recta $A$ satisface
$AA^{\mathsf T}=\boldsymbol1\boldsymbol1^{\mathsf T}+\operatorname{diag}(d_x-1)$.
Cada punto pertenece a $d_x\ge2$ rectas exteriores o de grupo, contando dentro de la eliminación.
La matriz tiene rango $W$.
Al retirar las rectas que eran grupos de al menos dos puntos, quedan exactamente las exteriores.
Así, $e+t+r\ge W-\#\{i:g_i\ge2\}\ge s$.
Quitando todas las esquinas, quedan fuera de las huellas al menos $2t$ sitios disponibles.

Elijamos $t$ de esos sitios del mismo grado módulo dos. Dejémoslos también sin marcar.
Cada sitio elegido conserva un sucesor marcado.
Si existe el sucesor vertical, sigue fuera de todas las huellas y cambia la paridad.
En efecto, cada huella tiene secciones verticales que empiezan en cero.
Si falta el sucesor vertical, debe existir el derecho, pues el sitio no es esquina.
El derecho tampoco puede pertenecer a un interior positivo.
En tal caso tendría sucesor superior dentro de $E$, obligando el mismo sucesor vertical anterior.
Por paridad el derecho queda marcado. Cada sitio nuevo aporta entonces distancia uno.
Las marcas de las diagonales utilizadas dentro de los triángulos siguen presentes.

Para $r=0$ aplicamos directamente el criterio para rectas exteriores de hasta cuatro puntos.
Para $r>0$ acabamos de realizar todas las distancias positivas exigidas.
La igualdad del área determina la cantidad de ceros.
Cada recta exterior simple de tamaño $l$ exige $(l-1-j)^+$ sitios en distancia $j$.
[La identidad de pegado](MARCAS.md) construye entonces el ideal para cualquier peso del centro.

Finalmente un peso común exterior $b$ reemplaza cada celda por un cuadrado de lado $b$.
Marquemos el rincón superior derecho de cada cuadrado correspondiente a una marca anterior.
El histograma cambia de $F(t)$ a $[b]_t^2F(t^b)$.
La misma transformación vale para la escalera de cada recta exterior.
Volvemos a aplicar la identidad de pegado. $\square$

**Controles.** Se reconstruyeron las incidencias, distancias y coeficientes en 130 espacios.
Hubo hasta diez rectas largas, con 6.296.568 monomios contabilizados.
[Constructor](triangulos_centro.py) · [Revisión independiente](../geometry/rev_triangulos_pegados.py)
