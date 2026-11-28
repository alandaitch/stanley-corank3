# Pesos independientes sobre cualquier cap de cualquier diseño lineal uniforme

**Teorema.** Sea N un diseño finito S(2,k,v) de rango tres.
Cada pareja pertenece a una única recta, y todas contienen k clases simples.
Sea E un cap: cada recta contiene como máximo dos puntos de E.
Asignemos pesos positivos arbitrarios, independientes, a sus t puntos.
Todos los puntos restantes reciben un peso positivo común b.
El h-vector del dual ponderado admite un ideal monomial puro.

El caso k=2 es uniforme y admite todos los pesos por su pila de individuales.
Si E es vacío, basta el teorema simple y una dilatación.
El caso k=3 también está probado en [bosques y fondos](BOSQUE_Y_FONDOS_RESERVADOS.md).
A continuación damos la construcción para k≥4 y t≥1.

## Reducir todas las excepciones a una sola pared

Fijemos q∈E como última excepción. Denotemos por F el conjunto exterior al cap.
Sea n=(v−1)/(k−1) el número de rectas que pasan por cada punto.
Pongamos c=k−2, d=k−1=c+1 y m=t−1.
Los rayos por q se dividen en dos tipos al restringir a F∪{q}.
Exactamente m pierden otro punto del cap y quedan con c puntos en F.
Los n−m restantes tienen d puntos en F.

Construiremos un ideal para F proyectado dentro de la escalera de esa contracción.
Si F tuviera rango dos, usaríamos el ideal vacío y omitiríamos esa construcción.
Primero trabajamos con b=1.
Para cualquier b, multiplicar los anchos de las cajas por b conserva la inclusión.
La identidad de subconjuntos generadores sustituye y por yᵇ y multiplica por [b]³.
Eso justifica el nuevo histograma sin modificar los pesos futuros del cap.

Aceptemos por ahora el ideal proyectado.
Supongamos que ya elegimos la composición de la fila para q.
Esta fila tiene m partes cb y n−m partes db.
Para agregar un excepcional anterior, cambiamos una parte todavía igual a cb por cb+w_q.
Al agregar sucesivos excepcionales, cambiamos otra copia virgen por cb+w_s para el recién agregado s.
En efecto, en la contracción del nuevo centro, cada excepcional posterior forma un grupo.
Ese grupo contiene exactamente c puntos de F, por la condición de cap.
Los excepcionales anteriores ya eliminados dejan c puntos agrupados en el correspondiente rayo.
Los otros n−m rayos conservan db.
Así cada composición tiene las partes geométricas exigidas.
Los cortes antes del grupo cambiado permanecen iguales.
Los posteriores aumentan exactamente en el peso añadido.
Estas son las ventanas requeridas por la pila.
Por eliminación y contracción se obtiene el ideal puro global.
El orden inicial de la composición, y todos los pesos excepcionales, son libres.

## Área y demanda de la pared unitaria

Para una recta exterior de tamaño l, definamos Q_l(j)=(l−1−j)⁺, j≥0.
Por el [criterio de marcas](../raiz/MARCAS.md), debemos realizar la suma de estos histogramas.
La distancia se mide hacia arriba y hacia la derecha, hasta la marca dominante más cercana.
Todas las esquinas de la escalera deben quedar marcadas.

Sea N₀=binom(n,2). Antes de borrar los otros m excepcionales, hay 2dN₀/(d+1) rectas exteriores.
En efecto, los pares entre rayos suman d²N₀ y cada recta contiene binom(d+1,2) parejas.
Después de borrarlos quedan rectas de tamaños c,d,d+1.
Hay A=binom(m,2) pequeñas y B=m(n−m) medianas.
Dos excepcionales borrados están en una única recta exterior. Ninguna contiene tres.
Cada excepcional borrado toca n−1 rectas exteriores originales.
Al contar las medianas, descontamos dos veces las pequeñas.
El número restante es e=2dN₀/(d+1)−A−B.

Cada pareja de grupos genera una celda rectangular de la escalera.
Ordenemos los rayos para que todo rectángulo mixto tenga ancho d y altura c.
Hay A cuadrados cortos c×c, B rectángulos mixtos y C=N₀−A−B cuadrados largos d×d.
Marcar todo el techo y toda la derecha de un rectángulo define el patrón D.
Su distancia local es el mínimo de las distancias a esos bordes.
En los tres tipos, los histogramas son respectivamente

    Q_c+Q_d,    2Q_d,    Q_d+Q_(d+1).

La demanda excede esa suma por λ copias del vector Δ.
Aquí λ=N₀/(d+1)=N₀/(c+2) y

    Δ(j)=2j−c  para 0≤j≤c;     Δ(j)=0  para j>c.

En efecto, la diferencia es (e−C)Q_(d+1)−N₀Q_d.
Tenemos e−C=(d−1)λ y N₀=(d+1)λ.
Al evaluar en j resulta la fórmula anterior.
Además 2λ es entero: la cantidad original de rectas exteriores era 2dλ.
Como 2N₀−2dλ=2λ, queda demostrada la integridad.

## Las cajas largas y las medias aperturas

En cualquier rectángulo de ancho d y altura d o d−1, marcar sólo la derecha aporta Δ adicional.
Su histograma es constante, igual a la altura, desde cero hasta d−1.
Restar el histograma D da la diferencia indicada.

También necesitamos medias aperturas.
En ancho impar a, con altura al menos a−1, marcamos la derecha.
Del techo marcamos sólo las columnas x≥(a−1)/2, desde x=0.
El histograma es el promedio de D y el patrón exclusivamente derecho.
Para probarlo, contemos los aumentos de la cantidad de distancias al menos j.
Con el techo totalmente abierto, se ganan j(a−j) sitios, para 1≤j≤a−1.
Con la media apertura se gana exactamente j(a−j)/2.
En efecto, pongamos h=(a−1)/2.
Las ganancias cuentan parejas 0≤x<a−j, 0≤z<j con x+z<h.
Aquí z indica el margen vertical dentro de las j filas superiores.
La involución (x,z)↦(a−j−1−x,j−1−z) cambia x+z por a−2−x−z.
Como a−2=2h−1, intercambia exactamente las dos mitades.
La afirmación también vale con a=1, cuando los patrones coinciden.

Si hay al menos λ rectángulos de ancho d, abrimos ⌊λ⌋ completamente.
Si λ es semientero estricto, hacemos una media apertura adicional.
En ese caso d es impar, porque d+1 divide 2N₀ pero no N₀.
Esto realiza toda la demanda.

## Los cuadrados cortos

Supongamos que sólo hay P=B+C<λ rectángulos de ancho d.
Los abrimos completamente y quedan μ=λ−P correcciones.
Para una corrección entera usaremos c+2 cuadrados cortos.
En c cuadrados usamos el patrón D salvo dos marcas.
Quitamos la esquina superior izquierda y la esquina inferior derecha.
Llamaremos D* al patrón resultante.
Su histograma cambia en −2 en distancia cero, +1 en c−1 y +1 en c.
En efecto, la fila inferior y la columna izquierda ganan un paso en cada sitio.
Cada una tenía las distancias 0,…,c−1. Su sitio común tenía distancia c−1.
Los demás sitios conservan todas sus distancias.

En los otros dos cuadrados marcamos enteramente la columna izquierda.
Sobre el rectángulo restante, de ancho c−1 y altura c, ponemos dos patrones distintos.
En el primero marcamos sólo la derecha. En el segundo usamos D.
Los c sitios de la columna izquierda tienen distancia cero.
Los histogramas restantes valen c y 2(c−1−j), respectivamente, para 0≤j≤c−2.
Ambos son cero desde j=c−1.
Al sumar estos dos histogramas y c veces el de D*, obtenemos

    (c+2) · histograma(D en c×c) + Δ.

Se comprueba sustituyendo el histograma D(j)=2c−1−2j para 0≤j<c.
Para una media corrección, c es par.
Usamos c/2 copias de D* y otro cuadrado con izquierda enteramente marcada.
En su rectángulo restante, el ancho c−1 es impar y aplicamos la media apertura.
La identidad anterior queda dividida por dos.

Hay suficientes cuadrados cortos, pues

    (c+2)μ=N₀−(c+2)P≤N₀−P=A.

Usamos ⌊μ⌋ grupos completos y, si corresponde, el medio grupo.
Los demás cuadrados conservan D.

## Las distancias globales

Cada patrón conserva la esquina superior derecha del rectángulo.
Los sitios con D alcanzan una marca antes de salir.
En D*, cualquier sitio llega internamente en como máximo un paso adicional al borde más cercano.
Así su distancia local no supera el coste de alcanzar cualquier sitio exterior.

En las columnas rectangulares de ancho d, todos los patrones contienen la derecha.
Sus únicas otras marcas están en el techo.
Para quien sale hacia arriba, las columnas derechas anteriores permanecen alineadas.
Llegar a otro techo exige atravesar una celda de altura al menos d−1.
La distancia local siempre es a lo sumo d−1, por su propia derecha.
Salir hacia la derecha exige antes atravesar una marca.

En las columnas de ancho c se usan D, D* y las aperturas con izquierda marcada.
Sólo estas últimas necesitan otro control.
Su columna izquierda entera ya está marcada.
Desde una abscisa mayor ninguna izquierda superior de la misma columna es alcanzable.
Las derechas superiores están alineadas, y el próximo techo cuesta al menos c pasos.
La derecha propia cuesta como máximo c−2 desde esa abscisa.
Salir hacia la derecha vuelve a exigir atravesar una marca.
Así los histogramas locales suman exactamente el histograma global.
El criterio de marcas construye el núcleo proyectado. Esto completa la prueba. □
