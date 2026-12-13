# Un núcleo uniforme con tres emparejamientos simultáneos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Enunciado

Sea $Q$ uniforme de rango tres con pesos enteros positivos arbitrarios y masa $W$. Dados tres emparejamientos parciales de sus puntos, agrupamos cada pareja en una parte de peso igual a la suma. Los demás puntos son partes individuales. En cada emparejamiento podemos ordenar sus partes. La escalera de ese orden es la unión de los rectángulos de anchuras $(t,W-t)$ para las sumas parciales propias $t$. Trabajamos con exponentes desde cero. Una anchura $d$ permite los enteros de cero a $d-1$.

**Teorema.** Si ninguna pareja está en los tres emparejamientos a la vez, se pueden elegir sus órdenes y un ideal puro del uniforme ponderado cuyas tres proyecciones están contenidas en las tres escaleras respectivas. Cada emparejamiento usa un plano distinto.

**Antecedente.** El [teorema de tres centros independientes](../../continuacion-ponderada/local/TRES_CENTROS_UNIVERSAL.md) ya prueba la consecuencia geométrica siguiente. Usa también dos órdenes en la pila. Aquí se permite que una pareja figure en dos colores. El caso de los dos caminos pares se trata por mezcla de listas. La [necesidad](NECESIDAD_TRES.md) completa la caracterización para todas las asignaciones de pesos.

**Consecuencia.** Sean tres centros independientes fuera de $Q$. Supongamos que toda recta de al menos tres puntos contiene exactamente un centro y dos puntos de $Q$. Entonces vale Stanley para el dual de la expansión con todos los pesos arbitrarios. En efecto, cada centro define un emparejamiento. Son disjuntos en aristas. Las rectas entre centros evitan $Q$. Aplicamos [el pegado de tres paredes](../../continuacion-ponderada/raiz/PAREDES_PONDERADAS.md) con las tres masas de intersección nulas.

El [criterio de los tres órdenes](../../continuacion-ponderada/raiz/tres_ordenes.md) pide una palabra común con restricciones sobre los pesos pendientes. Usaremos dos órdenes distintos. El orden de las letras en una escalera no obliga a borrarlas en esa secuencia.

## 2. La pila del núcleo

Sean $a,b,c$ los tres puntos de mayor peso en ese orden, rompiendo empates libremente. Denotamos por $w(u)$ el peso de $u$. Elegimos el emparejamiento $M_0$ sin la pareja $ab$. Llamamos rojo y azul a los demás.

Escogeremos una permutación $p,q,r$ de $a,b,c$. Borramos todos los puntos salvo $q,r$ en una lista de pivotes que empieza en $p$. En la primera fila escribimos una palabra de $Q-p$ que empieza y termina en $q,r$, en uno de los dos sentidos. En cada paso posterior solo borramos de la palabra el nuevo pivote, donde esté. Cada fila es la escalera de la palabra resultante, sin agrupar letras. Se apila en el eje $x$ con espesor igual al peso del pivote. Sus dos ejes son $y,z$.

Es la pila usual de [borrado y contracción](../../avances-2026-11-28/estrategia/PROPUESTA.md). La contracción en un uniforme de rango tres deja todas las letras individuales. Un corte tras un borrado existía antes con un aumento entre cero y el peso borrado. Por eso las escaleras son anidadas. La restricción final de dos puntos no genera rango tres. La serie es la pedida y cada maximal tiene grado $W-3$.

La proyección en $y,z$ es la primera escalera. Si $s$ es la suma de los pesos de los pivotes hasta una fila inclusive, los mayores anchos individuales en esa fila son $W-s-w(q)$ y $W-s-w(r)$. Esto resulta de los dos extremos fijos de la palabra. Para cada uno de los dos colores bastará hallar un corte $t$ de sus grupos con
$$
 0\le t-s\le w(u), \qquad u=q\ \text{o}\ r, \tag{1}
$$
usando un terminal distinto por color. Elegimos cuál eje corresponde a cada uno. Cada corte así obtenido es propio, pues $0<s\le W-w(q)-w(r)$. El rectángulo de anchuras $(t,W-t)$ cubre toda la proyección lateral de la fila.

## 3. Primera escalera

Para cada prefijo propio de masa $l$ de la primera palabra buscamos un corte de $M_0$ en $[l,l+w(p)]$. Es la condición exacta de inclusión.

Si $q,r$ no están emparejados entre sí, ordenamos los grupos de $M_0$ con el de $q$ primero y el de $r$ último. Abrimos las parejas, orientando esos extremos hacia afuera. Borramos $p$. En una frontera de grupos el adelanto del corte original es cero o $w(p)$. En un corte interior de una pareja anterior al grupo de $p$ usamos el final de la pareja. La segunda letra pesa a lo sumo $w(p)$. En una pareja posterior usamos el comienzo de la pareja. El adelanto es $w(p)$ menos el peso de su primera letra, que es no negativo. El grupo de $p$ deja a lo sumo una letra.

Si $q,r$ están emparejados, llamemos $r$ al menor de los dos en este párrafo. Se tiene $w(r)\le w(p)$ porque $ab$ no es pareja de $M_0$. Ponemos primero el grupo $qr$ y último el de $p$. La palabra empieza con $q$, sigue con las letras de los grupos intermedios, luego el compañero de $p$ si existe y finalmente $r$. Después de $q$ y en las fronteras intermedias el adelanto es $w(r)$. Al atravesar una pareja usamos el corte previo. Lo mismo hacemos al agregar el compañero de $p$. En ambos casos resta $w(r)$ menos el peso de una letra que no es de las tres mayores. Esto sirve.

En ambos casos los testigos son propios, pues $l+w(p)<W$. Invertir todo el orden refleja la inclusión. Por tanto podemos asignar los extremos a los planos laterales como lo pida (1).

## 4. Regla para los dos colores

La unión de rojo y azul consta de caminos y ciclos pares alternantes. Una pareja repetida da un ciclo de dos aristas. Cerramos cada camino en un ciclo par. Si en los extremos falta el mismo color, añadimos una arista de ese color. Si faltan colores distintos añadimos un punto de peso cero y las dos aristas que faltan. Para un punto aislado usamos otro de peso cero y dos aristas. Estas operaciones solo agrupan dos partes individuales o añaden ceros. Al final se deshacen sin perder cortes positivos propios. Omitimos los pivotes ficticios de peso cero.

Mientras listamos los pivotes iremos consumiendo aristas de cada color. Se escriben en el orden de consumo, seguidas de las que sobren. Consumir una arista añade al corte de su color el peso de sus dos extremos. Definimos el **adelanto** como el peso consumido de un color menos la masa de los pivotes ya listados. Queremos mantener ambos adelantos en los intervalos de (1) después de cada pivote. Todos los vértices salvo $p,q,r$ pesan a lo sumo
$$
 m=\min(w(q),w(r)).
$$

**Camino positivo.** Consideremos un camino entre terminales, con un número impar de vértices interiores. Se admiten dos copias del mismo terminal en las puntas. Arrancamos con adelantos cero. Elegimos como primer pivote cualquier vértice interior. Si el camino contiene a $p$ en su interior empezamos en él. Tras procesar un tramo impar contiguo consumimos exactamente las aristas que tocan el tramo. Las dos aristas salientes son de colores distintos. Los adelantos son los pesos de los vecinos exteriores, uno en cada color. Si un vecino es terminal, asignamos su peso como cota para ese color. Cuando ambos extremos son el mismo terminal, lo usaremos solo si es el menor. Así, siempre se respetan las cotas.

Para crecer en dos vértices llamemos $u,v$ a los vecinos actuales con $w(u)\le w(v)$. Podemos elegir $u$ interior. En efecto, si el tramo no está completo queda un número par positivo de interiores, y un terminal pesa al menos tanto como cualquiera de ellos. Tomamos $u$ sin consumir aristas. Los adelantos quedan en cero y $w(v)-w(u)$. Elegimos ahora otro interior adyacente al tramo ampliado, de cualquiera de sus lados, y consumimos todas las nuevas aristas que lo tocan o tocan a $u$. Se recupera el invariante de tramo impar. Cuando acabamos los adelantos son los dos pesos terminales, o dos veces el menor, una vez en cada color.

**Ciclo positivo sin terminales.** La misma regla permite comenzar en cualquier vértice, en particular en $p$. Cuando queda un único vértice sus dos aristas ya están consumidas. Lo agregamos sin consumir nada. Los dos adelantos vuelven a cero.

## 5. Camino con descuento

Ahora partimos de adelantos $d_R,d_A$ ya admisibles, ambos al menos $m$. El camino tiene un número impar de interiores y ninguno es $p$. No consumiremos las aristas que tocan terminales. Después de cada tramo impar de interiores habremos consumido exactamente sus aristas internas. Así los descuentos respecto de $d_R,d_A$ son los pesos de los dos extremos interiores del tramo, uno por color. Con un solo vértice ambos descuentos son su peso.

El orden se prepara hacia atrás. Del tramo impar quitamos dos vértices del lado de menor peso extremo. Repetimos hasta una sola letra. Al reconstruir, si crecemos a la derecha en dos letras $u,v$, el nuevo extremo $v$ pesa a lo sumo lo que el antiguo extremo izquierdo $l$. Al tomar $u$ consumimos las dos aristas nuevas, incluso $uv$. El descuento del lado derecho se vuelve cero. El otro queda en $w(l)-w(v)$. Al tomar $v$ se restablece la regla. El caso izquierdo es simétrico. Todos los descuentos están entre cero y $m$.

En un ciclo sin terminales ni $p$, reservamos un vértice. Procesamos los demás con esa regla. Al final tomamos el reservado y consumimos sus dos aristas. Se recuperan los adelantos iniciales.

## 6. Dos caminos con número par de interiores

Supongamos que $q,r$ están en un mismo ciclo en posiciones de distinta paridad y que $p$ está en otro ciclo. Los dos caminos entre $q,r$ tienen cantidades pares de interiores. Llamamos $U$ al que empieza y termina con arista roja, recorrido de $q$ a $r$. El otro, $V$, se recorre de $r$ a $q$. Puede haber caminos sin interiores.

En cada camino agrupamos los vértices interiores de dos en dos, en orden de recorrido. Mezclamos esas dos listas de pares sin alterar su orden interno. Pedimos que al agregar un par de $U$ el peso de su segundo vértice no supere el del segundo vértice del último par ya agregado de $V$. Si aún no hubo par de $V$, no hay condición. Pedimos lo simétrico para $V$.

Tal mezcla existe. La hacemos de atrás hacia adelante. Comparamos los últimos pares de ambas listas por el peso de su segundo vértice. Quitamos el de menor valor como último de la mezcla. Ese paso era admisible en sentido directo. Seguimos hasta vaciar las listas.

Empezamos con adelantos cero. Después de pares completos el adelanto rojo es $w(q)-w(u)$, donde $u$ es el último vértice tomado de $U$, o cero si no lo hay. El azul es $w(r)-w(v)$ para $V$, o cero si no lo hay. En un nuevo par de $U$ tomamos su primer vértice y consumimos la arista roja de llegada y la azul del par. El rojo pasa a $w(q)$. El azul sube en el peso del segundo vértice. Lo permite la regla de mezcla, o la cota $m$ si aún no hubo par de $V$. Tomamos el segundo sin consumir aristas. Se recupera el invariante. En $V$ intercambiamos colores y terminales. Esto prueba (1).

## 7. Elección de los terminales y del primer pivote

Si $a,b$ están en el mismo ciclo y allí está $c$, elegimos como terminales dos de los tres que tengan la misma paridad en ese ciclo. El restante es $p$. Si $c$ no está en ese ciclo, tomamos como terminales $a,b$ y como $p$ a $c$.

Si $a,b$ están en ciclos distintos y $c$ está en el de $a$, elegimos como terminales $b,c$ y como $p$ a $a$. En todo otro caso de ciclos distintos usamos los terminales $a,b$ y $p=c$. Así, cuando los terminales pertenecen a ciclos distintos y $p$ comparte ciclo con alguno, lo comparte con el menor de ellos.

- Si $p$ está en un ciclo sin terminales, procesamos primero todos los ciclos sin terminales por la regla positiva, comenzando en $p$.
- Con terminales en posiciones de distinta paridad del mismo ciclo, ya solo falta §6.
- Con terminales en posiciones de igual paridad del mismo ciclo tenemos dos caminos de cantidad impar de interiores. Elegimos como positivo el que contiene a $p$ si lo hay. El otro va con descuento.
- Con terminales en ciclos distintos tenemos también dos caminos de cantidad impar de interiores. El del menor terminal va en positivo y el otro con descuento. Los adelantos entre los dos son $m,m$.
- En los dos últimos casos, si quedaron ciclos sin terminales, se insertan entre los dos caminos con la regla de descuento de §5. Conservan ambos adelantos.

En todos los casos la lista empieza en $p$. Cada color ha cumplido (1) y cada arista se ha consumido a lo sumo una vez. Por §§2 y 3 las tres proyecciones caben simultáneamente. $\square$

## 8. Alcance y límite

Recorrer un ciclo siempre en el mismo sentido desde el pivote prescrito puede perder el control. Por ejemplo, en un ciclo de pesos sucesivos $10,6,5,2$ con primer pivote de peso 10, consumir sus dos aristas deja adelantos 6 y 2. Tomar a continuación el 6 sin consumir nada da un adelanto negativo. El tramo positivo elige el 2 primero.

La prueba usa un núcleo uniforme y emparejamientos. Un grupo de tres vértices no se procesa como una sola arista de un ciclo alternante. Para rectas entre centros que contengan puntos del núcleo se necesitan otras condiciones sobre los extremos. El teorema no resuelve esas extensiones.

[Revisión independiente de las tres proyecciones](REVISION_TRES_EMPAREJAMIENTOS.md).
