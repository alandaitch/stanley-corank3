# Panales con grupos de tamaños diferentes

Fijemos un núcleo ponderado de rango tres y una cota entera $B$.
Agreguemos $r$ puntos unitarios en cualquier espacio lineal que extienda ese núcleo.
Cada recta que toca el núcleo contiene hasta $B$ puntos nuevos.
Cada recta disjunta del núcleo contiene hasta tres puntos.

**Teorema.** Para todo $r$ suficientemente grande, el dual admite una O-sucesión pura.
El umbral depende solamente del núcleo y de $B$.
Las incidencias y las ponderaciones del núcleo permanecen intactas.

Trabajamos en tres variables y grado final $d=N-3$.
Aquí $N$ es la suma de todas las masas.
Un monomio de exponente $v$ genera el conjunto de sus múltiplos, llamado cono.
Construimos los monomios prohibidos hasta grado $d$.
El complemento debe tener todos sus maximales en ese grado.

## Identidad geométrica

Sea $a_p$ la masa de un punto antiguo $p$.
Escribamos $f_p$ para su número de rectas en el núcleo.
Cada recta antigua produce un agujero individual en grado $N-w_L$.
Usamos su masa verdadera $w_L$, incluyendo las unidades agregadas sobre ella.
Las incidencias finales determinan estas masas directamente.

Sea $r_p$ el número de unidades ajenas a todas las rectas antiguas por $p$.
Se cumple $r-Bf_p\le r_p\le r$.
Las rectas nuevas por $p$ particionan esas unidades en grupos de tamaños $1\le h\le B$.
Denotemos por $s_p$ la cantidad de grupos.
El grado de $p$ en la geometría final es $f_p+s_p$.

Por la [identidad del numerador](../hall/PANALES_GENERICOS.md), a $p$ le corresponde la contribución
$$\sum_{\text{grupos por }p} t^{N-a_p-h}
              -(s_p+f_p-1)t^{N-a_p}.$$
Faltan además las triples puramente nuevas, cada una con un agujero en grado $d$.
Los demás términos tienen grado superior a $d$.
Esto incluye todas las contribuciones negativas de puntos nuevos y las ordinarias entre ellos.

## Construcción con $r_p$ vértices exactos

Fijemos $p$ y escribamos $D=N-a_p-1$.
Cada vértice $(x,y)$ representa el exponente $(x,y,D-x-y)$.
Asignaremos a cada grupo un segmento de $h$ vértices consecutivos y colineales.
Su generador es el mínimo coordenado, o máximo común divisor, de esos vértices.
Tiene grado $D-h+1=N-a_p-h$.

Sea $b$ un tamaño más frecuente entre los grupos.
Aparece en al menos $r_p/B^2$ grupos.
Tomemos constantes $A_0\equiv0\pmod b$ y $B_0=A_0+1$.
Elegimos $A_0$ mayor que $20K$, donde $K$ supera todas las masas lineales posibles.
Podemos elegir estas constantes uniformemente para $1\le b\le B$.

Construimos $f_p$ hexágonos cuyas direcciones siguen
$$(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1).$$
Sus lados tienen longitudes $L,A_0,B_0,L,A_0,B_0$.
Elegimos $L\equiv-1\pmod b$ grande y fijo.
Trasladamos cada hexágono sucesivo por $(-B_0,A_0+B_0)$.
Comparte un lado horizontal completo con su predecesor.
El grafo resultante tiene $f_p$ caras interiores.

Cada horizontal, con ambos extremos, se divide en segmentos de $b$ vértices.
En cada brazo vertical tomamos todos los vértices salvo el extremo horizontal.
Incluimos allí el codo lateral, obteniendo $A_0$ vértices.
En cada diagonal excluimos ambos extremos, obteniendo $B_0-1$ vértices.
Estas tres familias particionan los vértices sin repeticiones.
Todos sus tamaños son múltiplos de $b$.
Sólo consumen una cantidad fija de grupos.

Desde el codo derecho inferior prolongamos una cola en dirección $(1,0)$.
Su longitud es exactamente el número de unidades todavía no asignadas.
La particionamos en segmentos con todos los tamaños restantes, en cualquier orden.
La cola excluye su punto inicial, ya perteneciente al hexágono.
Así cada grupo recibe exactamente un segmento.

Contraigamos cada segmento de $h$ vértices y sus $h-1$ aristas.
El nuevo grafo conexo tiene $s_p$ vértices y $s_p+f_p-1$ aristas.
No aparecen lazos ni aristas múltiples.
Localmente se contraen intervalos disjuntos sobre caminos rectos.
Dos aristas entre iguales segmentos exigirían un ciclo corto, ausente por elección de $A_0$.

## Conteo de múltiplos y pureza

Cada arista del grafo contraído representa una pareja de vértices primitivos adyacentes.
La máxima coordenada de los dos generadores vecinos coincide con la máxima de esa pareja.
Por tanto su mínimo común múltiplo tiene grado $D+1=N-a_p$.

Verifiquemos el cálculo en un tramo recto.
Al avanzar, una coordenada aumenta, otra disminuye y la tercera queda constante.
En la primera coordenada domina el comienzo del segundo segmento.
En la segunda domina el final del primero. Ambas son las coordenadas de la pareja fronteriza.
Si la pareja sale de un codo $c$, un segmento contiene $c$.
Ese segmento puede mover su mínimo respecto de $c$ en una sola coordenada.
La otra rama disminuye una coordenada diferente, así recupera cualquier mínimo reducido.
Esto también vale donde nace la cola, pues su dirección completa la estrella de tres ramas.

Para verificar los múltiples simultáneos consideremos un monomio $v$ de grado hasta $d$.
Cada segmento cuyo generador divide $v$ está a distancia coordenada $O(K)$ de $v$.
En efecto, $|v|-|\gcd|\le K$, y cada vértice del segmento dista hasta $B$ del mínimo.
La misma afirmación vale para los divisores de los tres hijos de $v$.
En esa vecindad sólo se ve una recta o una estrella centrada en un mismo codo.
En cada hexágono, los codos sucesivos distan más de $20K$.
Dos hexágonos no consecutivos tienen franjas verticales separadas por $A_0+B_0$.
Cerca de la horizontal compartida sólo se aproximan ramas de un mismo extremo.
Sus extremos distan $L>20K$. La cola sigue la única dirección exterior del codo elegido.
Estas observaciones cubren también las partes de la cola lejos del panal.

En una recta, los segmentos cuyos mínimos dividen $v$ forman un intervalo.
En efecto, basta que su primer índice no exceda una cota superior.
También debe superar una cota inferior su último índice.
En una estrella, supongamos visibles dos segmentos en ramas distintas respecto del centro $c$.
Cada mínimo sólo puede estar debajo de $c$ en la coordenada decreciente de su rama.
Estas coordenadas son distintas. En consecuencia $c\le v$.
También se ve el segmento del centro, si alguno de los dos no lo contenía ya.
Todas las subcadenas intermedias se ven por el mismo argumento de intervalos.
Así los generadores divisores, cuando existen, inducen un árbol.
Al sumar sus conos y restar los conos de las aristas, obtenemos exactamente su unión.
El balance es el numerador requerido.

La pureza se comprueba localmente en cualquier monomio $u$ superviviente de grado menor que $d$.
Si ninguna de sus extensiones encuentra un generador, cualquier hijo sirve.
En otro caso sólo importan los segmentos de la estrella anterior.
En un solo tramo recto, todos los mínimos comparten una coordenada constante.
Si esa coordenada ya alcanza su valor, aumentarla conserva el complemento.
Si todavía es deficiente, aumentamos otra coordenada.
En adelante consideramos una estrella verdadera.
Si $u\ge c$, ya contendría el mínimo del segmento del centro.
Si faltan dos coordenadas de $c$, aumentemos una tercera.
Ningún mínimo de segmento puede bajar a la vez ambas coordenadas deficientes.
Si sólo falta una coordenada, únicamente podría servir su rama decreciente.
Aumentemos la coordenada constante de esa rama.
Allí todos sus generadores ya estaban dominados en esa coordenada.
Como $u$ sobrevivía, también sobrevive este hijo.
Si el centro pertenece a otra rama mediante su segmento, se aplica igual la comparación.
Para los generadores aislados de rectas antiguas siempre podemos aumentar una coordenada distinta de una deficiente.

## Separación global

Coloquemos las franjas en alturas disjuntas, separadas por $5K$.
Los generadores individuales también quedan separados a esa distancia.
Todas las alturas utilizadas se acotan independientemente de $r$ y de $L$.
Para cada panal, la parte fija tiene al menos $(f_p+1)(L+1)$ vértices horizontales.
Con la cola desplegada, su anchura final es por ello hasta $r_p-f_pL+O(1)$.
El término constante depende solamente de $B$ y del núcleo.
Elegimos $L$ suficientemente grande respecto de todas las alturas de las franjas.
Así cada exponente es no negativo para todo $r$ suficientemente grande.
También hay suficientes grupos del tamaño dominante para construir las partes fijas.
Grupos dominantes diferentes sólo plantean finitísimas elecciones de constantes.

Hasta aquí hay $O(r)$ generadores entre todas las franjas.
Cada generador prohibe hasta $O(1)$ monomios en grado $d$.
Por tanto también hay $O(r)$ sitios a distancia dos de esos agujeros superiores.

Reservemos los monomios de grado $d$ con $x+2y\equiv0\pmod3$.
Cada padre tiene exactamente un hijo de ese color.
Para cada agujero previo de grado superior, protejamos además todos los sitios a distancia dos.
Si falta el hijo reservado, cualquier hijo sobreviviente de ese padre queda ahora protegido.
Tras estas reservas quedan al menos $r^2/3-O(r)$ sitios superiores elegibles.
Hay a lo sumo $\binom r2/3$ triples enteramente nuevas por unicidad de parejas.
Podemos quitar esa cantidad de sitios elegibles conservando un hijo por padre.
Cada retirada cambia únicamente el grado $d$, como se requería.
Esto termina la construcción. □

## Panales cortos para un rectángulo prescrito

Fijemos cualquier $c>0$. Es posible dividir todos los panales en franjas de anchura hasta $cr$.
Para cada $p$, elijamos un número fijo $t>2/c$ de componentes.
Una componente usa $f_p$ caras y cada otra usa una cara.
Por eso el total de aristas sigue siendo $s_p+f_p-1$.
En cada componente reservemos primero los grupos del tamaño dominante para su porción fija.
Asignemos los grupos restantes al conjunto de menor masa total.
Las colas finales miden hasta $r_p/t+O(1)$, porque los grupos tienen tamaño hasta $B$.
Todas las alturas conjuntas siguen acotadas independientemente de $r$.
Esto permite alojar los generadores en una región limpia de anchura $cr$ y altura constante.
El grado de cada monomio fija su tercera coordenada.
Los puntos cercanos al marco se mantienen alejados una distancia $5K$.

El [control geométrico](panapesos.py) usa particiones de rectas paralelas de planos afines finitos.
Ensayó 12 panales, 50.156 segmentos y 7.926 triples puramente nuevas.
Verificó todos los generadores, los coeficientes y los padres fronterizos.
[Registro](panapesos.log)


## Fondo unitario de incidencia arbitraria

Sean $H\ge3$ la mayor cardinalidad de una recta puramente nueva, aumentada hasta tres cuando corresponda.
Sea $G\ge3$ una cota para $B+W_0+3$, con $W_0$ la masa del núcleo antiguo.
Existe una constante $C_P$ dependiente solamente del núcleo.
Para
$$r\ge C_P(H^4G+H^2G^2)$$
tenemos pureza para **todas** las incidencias compatibles con esas cotas.

Construyamos un auxiliar simple sobre $N=r+W_0$ puntos.
Sus rectas largas son solamente las rectas puramente nuevas de la geometría final.
Todas las parejas restantes se completan con ordinarias.
En particular, cualquier subconjunto de unidades situado sobre una mixta queda relajado a parejas.
Las rectas largas preservan unicidad de pareja, por lo cual el auxiliar existe.
Su histograma paga exactamente la contribución de las rectas puramente nuevas.

El [rectángulo de pisos intactos](../hall/PISOS_INTACTOS.md) construye un ideal puro de ese auxiliar.
En la cima contiene toda la región de exponentes $0\le y<C$, $0\le x<A_0-C$, donde
$$A_0=(N-1)/(H(H-1))-2H-3.$$
La altura $C$ puede elegirse mientras $C\le N-H$.

Elijamos $t=16H^2$ componentes por antiguo y $K=G$.
Esta vez el tamaño $b$ maximiza la **masa total** de su tipo.
Hay hasta $G$ tipos y $r_p\ge r-Bf_p$.
Para cada antiguo esa masa disponible es al menos $(r-Bf_p)/G$.
Tomemos $20G<A_0'\le21G$ múltiplo de $b$, $B_0'=A_0'+1$.
Existe $L\equiv-1\pmod b$ entre $40G$ y $41G$.
Usamos estos valores como longitudes laterales de las partes fijas.

Con $f$ caras, la parte fija contiene exactamente
$$(f+1)(L+1)+2f(A_0'+B_0'-1)$$
vértices. Por tanto requiere $O_P(G)$ masa de su tipo dominante.
Las $t$ componentes cuestan $O_P(tG)$ de esa masa.
La hipótesis $r\ge C_P H^2G^2$ asegura la disponibilidad simultánea de todas.
Distribuir las demás unidades por grupos completos deja colas de hasta $r/t+G$.
Los anchos individuales alcanzan hasta $r/t+O_P(G)$.
La altura total, incluyendo separaciones y márgenes de $5G$, vale $C=O_P(tG)$.
Los antiguos son fijos, por lo cual sus cantidades y grados están absorbidos en la constante.
Por $r\ge C_P H^4G$, esta altura es menor que $A_0/4$, aumentando $C_P$ si hace falta.
Los anchos también quedan debajo de $A_0-C$ con todos sus márgenes.

Los agujeros de los panales y de las rectas viejas se realizan dentro del rectángulo.
Cada ancestro inmediato de esos agujeros tiene grado al menos $d-G$.
Todos sus múltiplos hasta grado $d$ quedan dentro gracias al margen previsto.
Así todos pertenecían al ideal auxiliar.
El argumento de pureza ya probado conserva al menos uno de sus hijos.
Los otros monomios supervivientes mantienen su extensión original.
Las contribuciones se suman exactamente. Esto demuestra el corolario.

Para $H,G$ fijos queda sólo una cantidad finita de excepciones posibles al umbral.
También se permiten cotas crecientes. Por ejemplo, basta $\max(H,G)=o(r^{1/5})$ a núcleo fijo.

La [revisión independiente](../hall/rev_fusiones_panales.py) cubrió 72.881 grupos y 36 componentes.
Incluyó seis geometrías afines y 1.871.947 monomios. [Registro](../hall/rev_fusiones_panales.log)
