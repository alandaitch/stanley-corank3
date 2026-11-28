# Una recta ponderada y varias clases exteriores en diseños uniformes

Sea N un diseño S(2,k,v) de rango tres, con k≥4.
Tomemos una recta L completa y un conjunto no vacío X fuera de L.
Ninguna otra recta contiene tres puntos de L∪X.
Cualquier punto de L puede conservar el peso común.

**Teorema.** Demos peso común b a las clases exteriores a L∪X.
Los pesos sobre L y X son independientes.
Sólo pedimos que algún x∈X tenga peso al menos (k−2)b.
Entonces el h-vector del dual admite un ideal puro.

## La última pared

Escribamos c=k−2, d=k−1 y n=(v−1)/d.
Fijemos q∈X como última excepción.
Si |X|≥2 elegimos q diferente del punto cuyo peso alcanza cb.
Si |X|=1 ambos puntos coinciden.
Tras borrar los demás puntos de L∪X, hay m=k+|X|−1 rayos cortos por q.
Cada uno contiene c clases del fondo F.
Los n−m largos tienen d clases.
En efecto, ninguna pareja de los borrados comparte una recta por q.
Ponemos N₀=binom(n,2), A=binom(m,2), B=m(n−m), C=N₀−A−B y A₀=binom(k,2).

Contemos las rectas exteriores con respecto a q tras esas eliminaciones.
Sólo L contiene más de dos puntos borrados.
Por eso quedan A−A₀ rectas de tamaño c.
Las incidencias entre borrados y rectas exteriores originales suman m(n−1).
Restemos las dos incidencias de cada pequeña y las k pertenecientes a L.
Así quedan B+k(k−2) rectas medianas, de tamaño d.
La recta L desaparece completamente.
El total restante, de tamaño k, vale

    2dN₀/k − 1 − (A−A₀) − (B+k(k−2)).

La escalera unitaria tiene A cuadrados cortos, B mixtos y C cuadrados largos.
Ordenemos los grupos cortos consecutivos y orientemos las celdas mixtas con ancho d.
Usamos la notación Q_l del [teorema de caps](DISENOS_Y_CAPS.md).
Sobre cada celda, D marca techo y derecha.
Para ancho j, llamemos Δⱼ al aumento del histograma al abrir el techo.
Aquí los únicos anchos son c y d.
Si la altura es j o j−1, vale

    Δⱼ = (j−1)Q_(j+1) − (j+1)Q_j.

Restando los histogramas de D de las demandas anteriores resulta

    λ Δ_d + γ Δ_c,       λ=(N₀−A₀)/k,       γ=A₀/(k−1)=k/2.

Para verificarlo, el coeficiente de Q_c disminuye A₀ y el de Q_k aumenta cλ.
El coeficiente de Q_d queda determinado por el área de todas las parejas.
También sale directamente de las expresiones anteriores.

Apartemos A₀ cuadrados cortos. Allí abrimos γ techos cortos.
Si γ no es entero, c es impar y usamos una media apertura en uno.
Los A₀−⌈γ⌉ restantes conservan D.
Para λ procedemos como en el mosaico de caps.
Usamos primero P=B+C rectángulos de ancho d.
Cuando P≥λ, bastan aperturas enteras y, si corresponde, una media.
Cuando P<λ abrimos todos y formamos los grupos de cuadrados cortos necesarios.
Su consumo es k(λ−P)=N₀−A₀−kP≤A−A₀.
La identidad de medias aperturas vale porque 2λ es entero.
En efecto, 2N₀/k es entero por el conteo de rectas, y 2A₀/k=k−1.

Una precaución controla los atajos.
En cada columna de ancho c, ubicamos primero, desde abajo, las celdas con izquierda marcada.
Las celdas de abertura corta sin esa protección van más arriba.
Podemos reordenar los patrones dentro de cada columna, pues todos sus cuadrados cortos coinciden.
Las posiciones de cuadrados cortos son consecutivas dentro de la columna.
Ninguna abertura corta desprotegida puede alcanzar una izquierda superior nueva.
Las derechas permanecen alineadas y el siguiente techo exige al menos c pasos.
Las demás distancias son las verificadas en el mosaico de caps.
Así obtenemos un certificado para F contenido en la contracción por q.
Escalar todos sus anchos por b da el fondo común pedido.

## Orden de los centros

Eliminemos primero toda L, luego el punto x cuyo peso alcanza cb.
Eliminemos después los demás puntos de X, terminando en q.
Describimos las composiciones remontando ese orden desde la última fila.

Cada paso dentro de X convierte una parte cb en cb+w_u.
Los cortes anteriores quedan fijos y los posteriores aumentan por w_u.
Reservemos k partes cb consecutivas para los antiguos puntos de L.
Es posible porque inicialmente todas las partes cb eran consecutivas.
Cada grupo convertido contiene su excepcional y c fondos verdaderos.

Al pasar de x al último punto eliminado de L, reemplacemos esas k partes.
Usamos una parte w_x+cb y luego k−2 partes db.
Su masa total aumenta en w_x, porque (k−2)b=cb.
Los demás grupos se conservan: las otras excepciones futuras tienen sus grupos cb+w_u.
Los restantes grupos exteriores tienen los tamaños exigidos por el diseño.

Sea V el comienzo del tramo reemplazado.
Para un corte anterior V+jcb, con 1≤j<k, usemos el corte nuevo

    V+w_x+cb + db · ⌊(j−1)c/d⌋.

Es un corte propio del tramo, pues (j−1)c<(k−2)d.
Su diferencia con V+jcb es w_x menos un múltiplo de b entre cero y cb.
La diferencia pertenece a [0,w_x] por la hipótesis sobre x.
Fuera del tramo se conservan las ventanas exactas anteriores.

Los pasos restantes sobre L añaden el grupo de L y aumentan su masa sucesivamente.
Los demás grupos permanecen idénticos, porque ninguna otra recta contiene dos puntos de L.
Insertamos ese grupo al comienzo cuando estaba vacío y siempre conservamos su posición.
Las ventanas de cada paso incluyen las nuevas sumas parciales.
La pila de eliminación y contracción produce el certificado puro. □

El orden anterior explica el umbral del punto x.
En esa transición el tramo superior tiene k grupos de masa cb.
El inferior tiene k−1 grupos, con un corte interno menos.
Con w_x<cb, sus ventanas disjuntas impiden realizar el reemplazo local prescrito.
Esta observación sólo concierne a ese reemplazo.
