# Marcas rectangulares para diseños con un peso excepcional

Consideremos un diseño $S(2,m+1,v)$, con $m\ge1$.
Cada recta tiene $m+1$ puntos. Fijemos un punto $p$.
Escribamos $s=(v-1)/m$ para su número de rectas incidentes.
Supongamos $s\equiv0$ o $1\pmod{m+1}$.

Les damos un peso exterior común y al centro cualquier peso positivo.
Construiremos marcas para la escalera del pegado.
El criterio lateral también prueba esta familia, incluso sin congruencia.
Aquí obtenemos las marcas por una fórmula directa.

Comencemos con pesos exteriores unitarios.
Al contraer $p$ aparecen $s$ grupos de tamaño $m$.
La escalera tiene bandas de altura $m$.
Sus anchuras son $mj$, con $j=s-1,s-2,\ldots,1$ al subir.
Escribamos $r_j$ para el resto de $mj$ módulo $m+1$.
Reservemos las $r_j$ primeras columnas de la banda.
Dividamos el resto en rectángulos de anchura $m+1$ y altura $m$.
Marquemos todos sus bordes superiores y derechos.
En las columnas reservadas marquemos solamente el borde derecho, cuando existan.

Dentro del rectángulo, la distancia noreste es el mínimo entre ambas distancias a bordes.
Cualquier camino que salga debe pasar antes por alguno de esos bordes marcados.
La cantidad a distancia al menos $d$ vale $(m-d)(m+1-d)$ para $0\le d\le m$.
Restar el siguiente nivel da exactamente $2(m-d)$ a distancia $d<m$.

Dentro de la parte reservada, una celda de abscisa $x$ tiene distancia $r_j-1-x$.
En efecto, el borde derecho proporciona esa distancia, inferior a $m$.
La banda siguiente tiene resto $r_j+1$ si $r_j<m$.
Allí todas las marcas tienen abscisa al menos $r_j$.
Si $r_j=m$, la siguiente tiene resto cero.
Su primera marca bajo la fila superior tiene abscisa al menos $m$.
Alcanzar su fila superior cuesta al menos $m$ pasos.
Las bandas todavía superiores también requieren al menos $m$ pasos.
Así, la contribución reservada vale $m$ en cada distancia $d<r_j$.

Cada recta exterior simple aporta $m-d$ sitios de distancia $d$, para $0\le d<m$.
Cada rectángulo proporciona exactamente dos copias de ese perfil.
Los restos positivos $1,\ldots,m$ aparecen con igual frecuencia.
En efecto, $j$ recorre un número entero de períodos, o carece sólo del resto cero.
Una colección completa de restos positivos aporta $m(m-d)$ sitios de distancia $d$.
El histograma total es un múltiplo del perfil de una recta exterior.
La constante es exactamente el número de rectas exteriores, por el área.
Cada par exterior de grupos distintos pertenece a una única recta exterior.
La suma de sus áreas cuenta esos mismos pares.
El criterio de marcas prueba el resultado para cualquier peso del centro.
La dilatación de cuadrados en CUATRO_EXTERIORES.md da cualquier peso exterior común.

Los planos proyectivos de orden $u$ tienen $s=m+1=u+1$.
Los planos afines de orden $u$ tienen $s=m+2=u+1$.
Ambos cumplen la hipótesis.
Cuando $m+1$ es potencia de primo, la hipótesis también se cumple automáticamente.
La cantidad de rectas exteriores es $ms(s-1)/(m+1)$.
Como $m$ es coprimo con $m+1$, su denominador divide $s(s-1)$.
Dos enteros consecutivos son coprimos. Esto da la afirmación.

El control disenos.py reconstruye las incidencias de planos finitos sobre campos primos.
Calcula el vector del ideal por columnas y verifica su numerador completo hasta el soclo.
Para parámetros abstractos adicionales sólo compara histogramas.
