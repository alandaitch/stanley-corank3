# Bosques excepcionales y fondos reservados

Sea F un núcleo homogéneo de rango tres con L clases, todas de peso b.
Supongamos que todas las rectas del espacio contienen hasta tres clases.
Llamamos excepcionales a los puntos restantes.
Ningún triple tiene tres excepcionales.
Su grafo une p,q si alguna recta contiene ambos y un fondo.
Definimos sₚ como la cantidad de triples por p con dos fondos.

Fijamos un certificado simple del núcleo F y multiplicamos sus anchos por b.
Usaremos pilas que suprimen las excepciones por un solo eje.
Cada fila ordena los grupos de la contracción por la clase suprimida.
Para dos filas sucesivas p,q, cada corte superior u exige un corte inferior en [u,u+w_q].
La última fila contiene la proyección del núcleo.
En efecto, sus partes miden b o 2b.
Los anchos proyectados x,y son múltiplos de b y satisfacen x+y≤Lb−b.
Dos múltiplos consecutivos de b pertenecen a [x,Lb−y].
No pueden faltar ambos, pues los grupos miden hasta 2b.

## Todos los bosques

**Teorema.** Supongamos que el grafo excepcional es un bosque.
Cada peso excepcional puede tomar independientemente cualquier valor entero mayor o igual que b.
También permitimos que la primera clase eliminada tenga un peso positivo menor.

**Prueba.** Enraizamos cada árbol y ordenamos sus hijos.
Eliminamos en posorden, concatenando las componentes.
Un nodo se elimina después de todos sus hijos.
Fijamos otra lista K invirtiendo el orden de las componentes y de los hijos.
Seguimos colocando cada nodo después de todos sus hijos.

Para la fila de p, recorramos K restringida a las excepciones posteriores.
El único vecino posterior posible es su padre A.
Si existe, aumentemos su parte en b por la clase de su triple.
Después de las excepciones, pongamos los fondos individuales y los sₚ pares al final.
Esa lista contiene todos los grupos reales de la contracción.

Consideremos dos pasos contiguos p,q.
Al comienzo del paso q, ningún superviviente separa q de su padre en K.
En efecto, las componentes hermanas anteriores a q ya desaparecieron en el recorrido original.
Las hermanas posteriores aparecen antes de q en K.
Este argumento vale también cuando q es raíz, tomando el límite entre árboles.

Si q es padre de p, consideremos primero que q también tiene padre B.
En la fila inferior, q+b y B son consecutivos.
En la superior queda una sola parte B+b.
Antes del reemplazo, cada corte superior coincide con uno inferior.
Después, se traslada exactamente por w_q.
Si q es raíz, desaparece la última parte q+b correspondiente al árbol.
Los otros árboles pendientes están antes de ella.
Enseguida tratamos el nuevo corte en la cola de fondos.

Si q no es padre de p, q es primera hoja del siguiente subárbol visitado.
Su padre B, si existe, precede al padre A de p en K o coincide con él.
Los recorridos de subárboles hermanos están invertidos en K.
Si p terminó un árbol, entendemos A como el extremo final de las excepciones.
Si q es una raíz aislada, p terminó necesariamente el árbol anterior.
Entonces ambas filas carecen de unión con un fondo.

Supongamos que existe B.
La eliminación retira q y transfiere el fondo adjunto desde A hasta B.
Cuando A es virtual, el fondo sale de la cola.
Antes de q, los cortes correspondientes coinciden.
Después de B y antes de A, su diferencia inferior menos superior vale w_q−b.
Después de A vale w_q cuando A existe.
No hay corte superior estrictamente entre q y B, por la adyacencia anterior.
En el caso A=B, sólo cambia el retiro de q.
Para el A virtual, la diferencia w_q−b llega hasta la cola de fondos.
Todas estas diferencias pertenecen a [0,w_q].

Falta tratar los cortes posteriores a todos los excepcionales.
Sea V el peso de los excepcionales posteriores a q, sumados sin fondos.
Cada corte superior en esa cola se escribe V+jb con 1≤j<L.
Los candidatos inferiores se ubican en V+w_q+jb.
Sólo faltan los índices L−1,L−3,…,L−(2sₚ−1) de los pares finales.
Esto sigue valiendo con un fondo adherido a un excepcional.
En tal caso, la frontera de excepcionales ya está en j=1.
Para j≥2 faltante, retrocedemos al candidato j−1.
Si falta j=1, todos los fondos forman pares en la fila de p.
Entonces no hubo fondo adherido y la frontera j=0 existe.
El retroceso de b es admisible porque w_q≥b.
El corte V, cuando aparece con todos los excepcionales individuales, también queda cubierto.
En efecto, si q es una raíz tras su último hijo, V precede directamente a q+b.
En el restante caso sin padre superior, ambas filas carecen de padre y conservan esa frontera.
Si V=0, no hay corte propio que verificar. La pila queda construida. □

## Un grafo arbitrario con fondos disponibles

**Teorema.** Fijemos un orden cualquiera de los excepcionales.
Sea T un subconjunto que contiene el extremo posterior de cada arista excepcional.
Para cada punto p exigimos

    # {v∈T posteriores a p} ≤ L−2sₚ.

En cada transición p→q pedimos dos condiciones.

1. Cada v posterior, fusionado abajo y separado arriba, cumple w_q≥min(w_v,b).
2. Tenemos w_q≥b o bien sₚ≤s_q.

En particular, w_q≥b siempre basta. El primero admite cualquier peso positivo.

**Prueba.** Para la fila de p ordenemos inversamente los excepcionales posteriores.
Para v∉T usemos la parte w_v.
Para v∈T reservemos un fondo y construyamos un bloque de masa w_v+b.
Si pvF contiene un triple, el bloque consiste en su grupo fusionado.
Si no, pongamos dos partes sucesivas, con la menor al final.
Dos aristas futuras de p usan fondos distintos, por unicidad de parejas.
Ya están separados los 2sₚ fondos que forman pares.
La hipótesis proporciona suficientes individuales para todos los bloques todavía sin fondo.
Completemos la fila con los individuales restantes y los sₚ pares al final.

Al pasar de p a q, ambos órdenes empiezan con los bloques posteriores a q.
Sus masas coinciden bloque por bloque.
Los cortes entre bloques son comunes a ambas filas.
Puede aparecer arriba un corte interno que faltaba abajo porque su bloque estaba fusionado.
El corte final de ese bloque queda a distancia min(w_v,b).
Siempre es propio abajo, porque allí queda al menos el bloque de q.

Sea V la masa total de los bloques comunes, incluidos sus fondos reservados.
Sea M=L−# {v∈T posteriores a q}.
La cola superior tiene M fondos y los s_q pares al final.
Abajo sigue primero el bloque de q. Su masa es w_q o w_q+b.
Para cada corte superior V+jb, con 1≤j<M, busquemos V+w_q+jb.
Puede faltar únicamente si j=M−1,M−3,…,M−(2sₚ−1).
Si q posee reserva, j=1 es el extremo incondicional de su bloque.
Si no tiene reserva, j=0 es el extremo incondicional.
Todo j faltante tiene así un predecesor adecuado.
Cuando sₚ≤s_q, cada índice faltante abajo también falta arriba.
Si usamos el predecesor, la segunda condición asegura w_q≥b.
Así el corte correspondiente queda en la ventana.
Si V es corte propio arriba, también aparece abajo antes del bloque de q.
Los cortes posteriores ya quedaron cubiertos. □

Podemos empezar con cualquier cobertura de vértices T del grafo.
Eliminemos primero su complemento independiente y luego T.
Así toda arista termina en T, como exige la hipótesis.
Por ejemplo, basta tener L−2sₚ≥|T| en todas las filas.
Las cotas exactas del teorema suelen exigir menos.
También podemos aplicar ambos resultados por brazos mediante el pegado sobre un núcleo común.

## Pesos independientes sobre cualquier conjunto sin triples en un sistema de Steiner

**Corolario.** Sea N un sistema triple de Steiner de rango tres.
Elijamos cualquier conjunto E sin triples enteramente contenidos en E.
Asignemos pesos positivos independientes a sus t puntos.
Todos los L puntos restantes reciben un peso común b.
El dual ponderado tiene un certificado puro.

**Demostración.** Todas las parejas pertenecen a exactamente un triple.
Para p∈E, cada otro excepcional pertenece a una recta distinta con p.
El tercer punto siempre es del fondo, porque E carece de triples.
Por unicidad de parejas, estas rectas consumen t−1 fondos distintos.
Los restantes fondos se emparejan sobre las demás rectas por p.
Así 2sₚ=L−(t−1), independientemente de p.
Tomemos T=E y eliminemos por peso no creciente.
Los futuros excepcionales son a lo sumo t−1, exactamente la holgura L−2sₚ.
La primera condición de ventanas vale porque todo excepcional posterior pesa a lo sumo w_q.
La segunda vale por la constancia de sₚ. Aplicamos el teorema. □

Si el fondo tiene rango dos, usemos el núcleo vacío como ideal de rango tres.
La última contracción tiene entonces una o varias partes y la pila sigue siendo válida.
Más precisamente, en masa total positiva y con al menos dos clases del fondo,
la restricción generadora de F es vacía cuando F es colineal.
La identidad de eliminación suma cero en esa última rama.
Para sistemas de Steiner de rango tres hay al menos siete puntos.
En efecto, hay un número impar de puntos, y cinco no permite particionar sus diez parejas.
Además L≥t−1, por el conteo previo. Por tanto el fondo contiene al menos tres clases.

La misma prueba cubre cualquier sistema parcial con sₚ constante y L−2sₚ≥t−1.
Basta, más generalmente, que L−2sₚ cubra las reservas en cada fila.
Los descensos permitidos de sₚ están descritos por la segunda condición del teorema.

## Alcance

Estos resultados no exigen que las rectas sean representables por coordenadas.
Las pruebas usan únicamente los axiomas de las rectas de un matroide.
Siguen abiertas las ponderaciones libres para un sistema arbitrario de triples.
