# Una recta de pesos libres y otras clases ponderadas en posición general

Sea $L$ una recta y sea $B$ su complemento, simple y uniforme de rango tres.
Dividimos $B=Z\sqcup U$. Las clases de $U$ tienen peso uno.
Las clases de $L$ y $Z$ tienen pesos positivos arbitrarios.
Para cada centro $q\in L$, sus secantes particionan $B$ en parejas e individuales.
En principio, cada pareja contiene al menos una unidad de $U$.

Escribamos $s=|Z|$, y $m_q$ para la cantidad de parejas enteramente en $U$.
Podemos colocar en $Z$ también puntos de peso uno.
Los pesos de $Z$ y de los centros pueden variar independientemente.

**Teorema de reserva.** Supongamos $|U|\ge s+2m_q$ para todo $q$.
Entonces el vector $h$ del dual admite un ideal monomial puro.
Las parejas entre $Z$ y $U$ pueden formar cualquier patrón de incidencias realizable.

**Teorema de prefijos.** Fijemos un orden $z_1,\ldots,z_s$.
Sea $n_q(j)$ el número de anclas entre las primeras $j$ emparejadas con unidades desde $q$.
Supongamos que existe un orden de incorporación $q_1,\ldots,q_r$ con
$$0\le n_{q_{i+1}}(j)-n_{q_i}(j)\le w(q_i)$$
para todo $i,j$.
Entonces existe un ideal puro, con cualquier número de unidades.
Las cantidades $m_q$ son libres.

## La primera incorporación

Sea $V$ la masa total de $B$.
En la primera fila elegimos cualquier orden de los grupos exteriores.
Refinamos las parejas en dos partes individuales, en cualquier orden interno.
Sean $P_1,\ldots,P_{|B|-1}$ los prefijos propios de los individuos.
El uniforme ponderado admite las cajas de anchuras $(P_i,P_j-P_i,V-P_j)$, con $i<j$.
Con tres clases, es la caja de sus tres pesos.
Supongamos construidas las cajas hasta masa $V'$ y agreguemos una clase de peso $w$.
La contracción ordena las clases anteriores individualmente.
Sus cajas planas son $(P_i,V'-P_i)$.
Contienen toda proyección previa $(P_i,P_j-P_i)$, pues $P_j<V'$.
La incorporación aumenta por $w$ el tercer lado de cada caja anterior.
Además incorpora $(P_i,V'-P_i,w)$, exactamente las cajas nuevas de último corte $V'$.
La identidad de eliminación y contracción demuestra la fórmula por inducción.

Cada caja proyecta el rectángulo de lados $P_i,V-P_j$.
Un corte retenido en $[P_i,P_j]$ lo contiene en la escalera verdadera.
Al agrupar las parejas sólo desaparecen prefijos aislados.
El intervalo contiene dos prefijos consecutivos o más, así que conserva alguno.
Podemos incorporar el primer centro por la [identidad de eliminación y contracción](../raiz/MARCAS.md).

## Las ventanas siguientes

En cada composición colocamos los grupos de $B$ primero.
La parte correspondiente a $L$ va al final, cuando ya tiene masa positiva.
Llamemos $C_q$ a los extremos acumulados de grupos de $B$, incluyendo $V$.
En la primera fila omitimos $V$, que todavía es el extremo total.

Al incorporar el centro $q$ de masa $a$, trasladamos el ideal anterior en el eje normal.
Añadimos cajas $(c,a,N-c)$ para cada corte propio $c$, con $N$ la masa antes de incorporar.
Las cajas nuevas y trasladadas tienen el mismo grado maximal.
El pegado es cerrado por divisores si la proyección anterior cabe en la nueva escalera.
Después del primer paso alcanza verificar, para cada corte anterior $c$, que
$$[c,c+w(q_{\rm anterior})]\cap C_q\ne\varnothing.$$
En efecto, la caja proyectada mide $c,N_0-c$, donde $N_0$ era la masa previa al centro anterior.
Las cajas más antiguas también caben porque sus proyecciones quedaron contenidas en esas mismas cajas.
El extremo $V$ ya es propio a partir de la segunda fila.

## Rellenar una posición por ancla

Fijemos cualquier orden de $Z$.
En la fila $q$, cada pareja $z_j u$ forma un bloque de masa $w(z_j)+1$.
Para cada ancla individual, coloquemos una unidad individual después de ella.
Disponemos de $|U|-2m_q-n_q(s)$ unidades individuales.
La hipótesis garantiza las $s-n_q(s)$ unidades requeridas.
Al final, colocamos los grupos unitarios sobrantes, de tamaños uno o dos.

Los bloques iniciales tienen iguales extremos en todas las filas.
Cualquier corte interno queda una posición antes del extremo común de su bloque.
Después del último bloque, el próximo corte se alcanza en hasta un paso.
Así se cubren todas las ventanas para cualquier orden de los centros.
Esto prueba el teorema de reserva.

## Comparar los prefijos sin rellenar

Coloquemos los grupos de las anclas en orden $z_1,\ldots,z_s$.
Después agreguemos los grupos restantes de $U$, en cualquier orden.
El corte tras el ancla $j$ vale $\sum_{v\le j}w(z_v)+n_q(j)$.
La condición de prefijos lleva cada uno a la ventana requerida de la próxima fila.

Sea $c$ un corte antiguo de la cola de unidades.
Si precede el final de las anclas nuevas, ese final está a distancia hasta $w(q_{\rm anterior})$.
Esto se sigue comparándolo con el final antiguo de las anclas.
Después del final nuevo, los saltos nuevos son hasta dos.
Como los pesos son positivos, también allí se cubre la ventana.
Esto prueba el teorema de prefijos. □

Los centros totalmente genéricos se pueden reservar para después de toda la construcción.
Para el primero refinamos individualmente los grupos de la última fila.
Sus cortes anteriores quedan literalmente presentes. Repetimos ese orden para los restantes genéricos.

## Consecuencias combinatorias

- Si cada centro tiene hasta una pareja $ZU$, incorporemos primero quienes carecen de ellas.
  Después usemos índice de ancla decreciente. Todas las diferencias están entre cero y uno.
- Si los centros contactan ventanas de $t$ anclas consecutivas, ordenemos las ventanas por inicio decreciente.
  Cuando el inicio se mueve una posición, los prefijos aumentan en hasta uno.
  Esto admite $t$ arbitrario si aparecen sucesivamente todas las ventanas.
- Supongamos que cada centro contacta dos anclas.
  Sus pares de anclas definen aristas de un grafo, admitiendo repetición.
  Si éste es conexo y posee una disposición lineal sin aristas estrictamente anidadas, basta.
  Ordenemos las aristas por extremos izquierdos crecientes, desempatando por los derechos crecientes.
  Los extremos derechos también crecen, pues una inversión estricta anidaría las dos aristas.
  Dos aristas consecutivas deben solaparse como intervalos.
  En caso contrario las anteriores terminan antes de las posteriores, desconectando el grafo.
  Por ello sus dos conteos prefijales difieren en hasta uno.
  Incorporándolas en orden inverso se obtiene el signo requerido.
  Cualquier árbol admite tal disposición: ordenemos por niveles, agrupando hijos por el orden paterno.
  Dentro de una misma transición de niveles, los hijos respetan el orden de los padres.
  Las aristas de transiciones consecutivas tampoco pueden anidarse.
  Los árboles con cualquier cantidad de vértices quedan incluidos.

## Geometrías y controles

El [primer control](rayo_con_anclas_exteriores.py) utiliza la parábola racional y direcciones del infinito.
Comparó 3.443.319 monomios en cien geometrías, con 412 parejas $ZU$ y 664 parejas $UU$.
También emplea dos cilindros, lo que comprueba otra realización del mismo vector. [Registro](rayo_con_anclas_exteriores.log).

El [segundo control](rayo_con_intervalos.py) agrega puntos racionales sobre secantes prescritas.
Revuelve las coordenadas hasta evitar toda colinealidad adicional y reconstruye cada recta por determinantes.
Incluye ventanas con hasta seis anclas y árboles. [Registro](rayo_con_intervalos.log).

El [control de la pila](pila_de_anclas_exteriores.py) verifica cada proyección y cada coeficiente.
Ensaya matrices arbitrarias con reserva y una fila con parejas entre anclas.
Los ejemplos con esa fila adicional son espacios lineales abstractos verificados por parejas.
Las demás incidencias ensayadas provienen de coordenadas racionales. [Registro](pila_de_anclas_exteriores.log).

La [revisión independiente](../geometry/rev_contactos_recta.py) confirmó setenta matrices con reserva y diecisiete cadenas.
Recalculó 77.254 monomios por soportes. [Registro](../geometry/rev_contactos_recta.log).
La variante adicional de parejas entre anclas sigue sin un segundo programa específico.
