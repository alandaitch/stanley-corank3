# Nueve clases excepcionales con al menos diez triples internas

Sea A un conjunto de nueve clases de peso entero al menos dos.
El fondo B tiene peso unitario, con cardinalidad arbitraria.
Toda recta incidente en A tiene dos o tres puntos simplificados.
Las rectas internas del fondo pueden tener cualquier tamaño.

**Teorema.** Supongamos que al menos diez triples están enteramente contenidas en A.
El h-vector dual admite un ideal puro.

## Clasificación del sistema de triples

Cada triple de A consume tres parejas distintas.
Sólo hay 36 parejas, así que las cantidades posibles son diez, once y doce.
Las parejas no consumidas forman el grafo G.
Cada grado en G vale ocho menos dos veces el grado en triples.
Por tanto, todos sus grados son pares.

Con doce triples G está vacío.
La [enumeración independiente](../geometry/rev_nueve_afin.py) particiona K₉ en doce triángulos.
Sus 840 soluciones etiquetadas son los planos afines de orden tres.
Con once triples G es un triángulo, pues tiene tres aristas y grados pares.
Agregarlo completa un plano afín de orden tres.
Quedan 10.080 sistemas etiquetados con once triples.

Con diez triples, G tiene seis aristas.
Un grafo simple con grados pares se descompone en circuitos disjuntos en aristas.
Cada circuito tiene al menos tres aristas.
Así G resulta un hexágono o la unión de dos triángulos.
En este último caso pueden compartir hasta un vértice.
Agregar ambos triángulos completa un plano afín en los dos casos.

El [clasificador](clasificar_diez_triples_nueve.py) toma un representante de cada forma de G.
Enumera todas las particiones en triángulos de las aristas restantes de K₉.
La recursión elige la primera arista descubierta y prueba todos sus triángulos admisibles.
Después separa los resultados por automorfismos de G, examinando las permutaciones de nueve vértices.
Para triángulos disjuntos hay un tipo.
Para dos triángulos concurrentes también hay uno.
Para el hexágono hay dos tipos. [Registro](clasificar_diez_triples_nueve.log)

## Filas con varias unidades incorporadas

Una pareja de A situada en otra triple con una clase de B es una arista de G.
Marquemos todas esas aristas, independientemente.
Dos aristas pueden usar la misma clase de B cuando la incidencia lo permite.
En cada contracción usamos primero los grupos que contienen alguna clase previa de A.
Los demás grupos contienen una o dos clases del fondo.
El peso de un prefijo inicial vale w(S)+e(S).
Aquí S es el conjunto de clases previas cubiertas.
El entero e(S) cuenta sus parejas marcadas con el centro de esa fila.
Sólo cuenta compañeros ya incorporados.
Esta fórmula usa únicamente los grupos que realmente contienen una clase previa de A.

Llamemos H a la masa total previa de A y η a su contaminación total.
La costura es el final del prefijo, en H+η.
Como antes, un corte antiguo necesita un corte posterior dentro de [c,c+u].
Aquí u es el peso recién incorporado.
Para los cortes internos de ambos prefijos, usamos el cálculo finito descrito abajo.

Un corte antiguo de la cola tiene la forma H+m, con m=η+h y h≥0.
Esto incluye la costura si era un corte propio.
Con η' la contaminación siguiente, definamos f=m−η'.
Cuando f≥0, se cumple f≤|B|−η'−1 por propiedad del corte anterior.
Si f está en la malla siguiente, el traslado por u sirve.
Si falta, f−1 está en la malla por los tamaños uno o dos.
Entonces sirve el traslado por u−1.
La posición cero de la malla es la nueva costura.
Si cualquier extremo global fuera impropio, quedaría fuera de la ventana del corte antiguo.

Cuando m<η', todavía debemos cubrir H+m entre los cortes del prefijo siguiente.
Para esa obligación basta recorrer m=η,…,η'−1.
Si H=0, m=0 tampoco es un corte propio.
De este modo sólo queda un problema finito independiente de la cantidad de clases de B.
La construcción inicial y la recurrencia de las pilas están probadas en [ocho regulares](OCHO_REGULARES_Y_FONDO.md).

## Los conos de pesos

Etiquetamos A en orden no decreciente de pesos.
Para masas enteras al menos dos, comparar w(S)+b y w(T)+c exige

    2|S|+b ≤ 2|T|+c,
    |S∩{j,…,8}| ≤ |T∩{j,…,8}|,  para j=0,…,8.

En efecto, escribimos w_j=2+t₀+⋯+t_j, con parámetros no negativos.
Verificar arriba ambas desigualdades de cada ventana certifica todas las masas.

La [búsqueda por intervalos](nueve_afin_cubos.cpp) comprueba muchas decoraciones simultáneamente.
Un par de máscaras lo,hi indica todos los subconjuntos lo⊆U⊆hi de aristas marcadas.
Para cada candidato enumeramos las aristas opcionales de la nueva fila.
Para un corte previo, ensayamos cada contaminación entre sus cantidades obligatoria y máxima.
En la costura basta ensayar desde la contaminación obligatoria vieja hasta η'−1.
Estas relajaciones pueden añadir obligaciones, manteniendo la suficiencia de cada éxito.
Si la búsqueda inicial se interrumpe, dividimos ese intervalo de máscaras por una arista opcional.
Nunca se acepta una rama sin certificado efectivo.

Cuatro firmas necesitaron comprobar brechas entre cortes.
Sea c antiguo y sean a,b cortes nuevos consecutivos.
Una de estas tres desigualdades basta para excluir que [c,c+u] caiga completamente en esa brecha:

    c≤a,        b≤c+u,        b−a≤u+1.

En la tercera posibilidad usamos la integridad de los pesos.
En los extremos se exigen primer corte ≤c+u y último corte ≥c.
Una pila por firma cumple estas condiciones en todo su cono.
El [verificador de brechas](nueve_huecos_adaptativos.py) las contrasta mediante las sumas de sufijos.
Resultaron sólo cuatro ventanas adaptativas. [Registro](nueve_dos_secantes_parches.log)

## Cobertura

| Triples y forma | Sistemas etiquetados | Máscaras por sistema | Certificado |
| --- | ---: | ---: | --- |
| Doce triples | 840 | 1 | [Pilas](nueve_afin_saturado.cert) |
| Once triples | 10.080 | 8 | [Pilas](nueve_afin_menos_una.cert.gz) |
| Diez, dos triángulos disjuntos | 10.080 | 64 | [Pilas](nueve_dos_paralelas.cert.gz) |
| Diez, dos triángulos concurrentes | 45.360 | 64 | [Pilas](nueve_dos_secantes.cert.gz) y [cuatro parches](nueve_dos_secantes_parches.cert) |
| Diez, primer hexágono | 30.240 | 64 | [Pilas](nueve_seis_ciclo_a.cert.gz) |
| Diez, segundo hexágono | 60.480 | 64 | [Pilas](nueve_seis_ciclo_b.cert.gz) |

Los certificados cubren cada incidencia y cada orden de pesos.
Cada fila usa las contracciones verdaderas de la geometría.
La construcción por eliminación y contracción completa la prueba. □

Los [ensayos geométricos](nueve_afin_incidencias.py) reconstruyeron las incidencias y todos los coeficientes.
Sus 300 espacios incluyeron 693 parejas marcadas de A.
En 88 pasos la contaminación aumentó al menos dos unidades.
Contabilizaron 15.743.488 monomios por grados. [Registro](nueve_afin_incidencias.log)

Para regenerar las tablas principales, compilar los programas con C++17 y optimización.
El saturado usa modo cero de [búsqueda completa](nueve_afin_fondo.cpp).
El sistema con once triples usa modo uno de [búsqueda robusta](nueve_afin_robusto.cpp).
Los cuatro sistemas con diez triples usan modos 2,3,5,6 de [búsqueda por intervalos](nueve_afin_cubos.cpp).
Invocar con argumentos MODO 0 1 produce los certificados por salida estándar.
Los prefijos se escriben como máscaras puras, excepto en el saturado y los cuatro parches.
Allí se escribe 16·máscara+contaminación.
Para los modos 2,3,5,6 las aristas disponibles reciben bits en orden lexicográfico.

El [control independiente](../geometry/rev_nueve_diez.cpp) recorrió todos los sistemas con diez triples.
Comprobó 152.640.516 ventanas y todas las firmas decoradas. [Registro](../geometry/rev_nueve_diez.log)
Para once y doce triples se usó un [segundo enumerador](../geometry/rev_nueve_afin.py).
[Registro](../geometry/rev_nueve_afin.log)
