# Un punto de peso libre y rectas exteriores de hasta siete puntos

**Teorema.** Fijemos un punto p de una matroide simple de rango tres.
Todas las rectas que evitan p contienen a lo sumo siete clases.
Entonces p admite cualquier multiplicidad positiva y los restantes puntos cualquier multiplicidad común.
El dual ponderado cumple la conjetura de Stanley.

La [prueba para seis](../geometry/SEIS_EXTERIORES.md) cubre máximos exteriores de hasta seis.
Supondremos que existe una recta exterior con H=7 puntos.
Si todos los exteriores son colineales, sirve el producto con la escalera de esa recta.
Reducimos inicialmente la multiplicidad común a uno.
Las construcciones de pared admiten después la dilatación del núcleo y de la contracción.

## Cotas para cualquier longitud máxima

Ordenemos los tamaños de rayos g₁≥g₂≥⋯.
Pongamos r=g₁, s=g₂, W=Σgᵢ, k=W−r y J=H−2.
Sea e el número de exteriores y B=Σ_{i<j}gᵢgⱼ.
Contamos también las exteriores ordinarias.
La unicidad de parejas da B=Σ_L binom(|L|,2). Se siguen estas cotas:

    e ≥ W−H+1,    e ≥ rs,    e ≥ (r−1)(H−1)+1,
    e ≥ ⌈B/binom(H,2)⌉ ≥ ⌈k(W+r−s)/(H(H−1))⌉.

Para la primera, usemos la [cota de incidencia](../geometry/RECTAS_QUE_EVITAN_EL_CENTRO.md).
Los dos rayos mayores dan rs exteriores distintas.
La transversal máxima y el rayo mayor comparten a lo sumo un punto.
Tomemos r−1 puntos exclusivos del rayo y H−1 exclusivos de la transversal.
Sus parejas determinan exteriores distintas entre sí y diferentes de la transversal.
Finalmente 2B=W²−Σgᵢ²≥W²−r²−s(W−r).

Si W≥3H(H−1), tenemos k/2≤e/6. Además e≥W−H+1≥3J².
Por ello binom(J,2)≤e/6 y J(s−1)≤e/√3<2e/3.
Sumando se cumple el presupuesto del [tablero de rayos](../raiz/TABLERO_DE_RAYOS.md):

    e ≥ ⌊k/2⌋ + binom(J,2) + J(s−1).

Ese teorema da el certificado solicitado.
Para H=7 ya sólo quedan W≤125.
Si s=1, situemos último el rayo mayor en el [criterio lateral](../local/PARED_EN_NUCLEO_SIMPLE.md).
Todos los grupos anteriores son individuales y no imponen restricciones.

## Un filtro de incidencia

Fijemos una exterior de tamaño H y eliminemos sus H puntos.
Queda al menos |L|−1 de cualquier otra exterior L.
Los puntos eliminados se reparten entre H rayos distintos.
El máximo de parejas exteriores restantes ocurre quitando uno de cada rayo entre los H mayores.
En efecto, quitar un punto de un rayo largo destruye menos parejas cruzadas.
La diferencia entre la cuenta original y la nueva es al menos

    HW−Σ_{i=1}^H gᵢ−binom(H,2).

Por tanto la suma de binom(|L|−1,2), sobre exteriores distintas de la elegida,
queda acotada por las parejas cruzadas originales menos esa cantidad.
Sustituir la identidad de B da la condición necesaria

    e + Σ_L (|L|−2) ≥ H(W−H)+2H−1−Σ_{i=1}^H gᵢ.

## Enumeración finita para H=7

El [verificador](siete_exteriores.cpp) recorre todas las particiones de W con s≥2.
Debe haber al menos H rayos, por la transversal máxima.
Para cada r,s sólo se omiten los inventarios ya cubiertos por las cotas anteriores.
Fijados los rayos, e recorre desde el mayor límite inferior hasta el presupuesto menos uno.
Sean eₗ las cantidades de exteriores de cada longitud.
Enumeramos las soluciones enteras no negativas de

    21e−B = 20e₂+18e₃+15e₄+11e₅+6e₆,
    e₇ = e−e₂−e₃−e₄−e₅−e₆ ≥ 1.

La recurrencia recorre cada valor de eₗ compatible con el déficit restante.
Siempre reserva un exterior de longitud siete.
Descarta una rama si el déficit restante supera la capacidad de las longitudes posteriores.
Al terminar comprueba la desigualdad del filtro anterior.
Así cada geometría genuina pendiente tiene una entrada en la enumeración.

Para cada entrada se prueba primero el [criterio de conos o lateral](../local/PARED_EN_NUCLEO_SIMPLE.md).
En el primero la condición es Σ_L(|L|−2)≤W−r−1.
En el lateral se consideran las rectas del núcleo sin p.
Sus longitudes son los tamaños exteriores junto con los rayos de tamaño mínimo dos.
Se excluye una recta de longitud máxima K.
Para cada grupo g≥3 antes del último comprobamos

    comienzo(g) ≤ Σ_{L secundaria del núcleo}(|L|−g+1)⁺

siempre que comienzo(g)≤W−K. Se ordenan decrecientemente y se pone último el mayor.
Si tampoco se aplica, ejecutamos D″ literalmente sobre el tablero de rayos.
Su lema de vida y su asignación por intercambio ya están demostrados.
El código comprueba la disponibilidad de filas y que cada salida encuentre longitud suficiente.
Terminar da el certificado puro por la reconstrucción del tablero.

Se controlaron 255.570 particiones de rayos todavía pendientes del presupuesto.
Todas tenían W≤57.
El filtro de incidencia dejó 689.603.776 perfiles.
El criterio lateral cubrió 667.886.741 y el de conos cubrió cinco.
En los 21.717.030 restantes D″ terminó con éxito.
El [registro por cantidad de puntos](siete_exteriores.log) incluye todos los conteos.
Esto concluye la parte finita y demuestra el teorema. □

La siguiente ejecución reproduce los 124 tamaños examinados:

    g++ -O3 -std=c++17 siete_exteriores.cpp -o /tmp/stanley_siete_exteriores
    /tmp/stanley_siete_exteriores
