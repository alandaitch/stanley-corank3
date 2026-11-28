# Cualquier número de columnas y longitudes hasta cuatro

**Teorema de la placa.** Sean $r$ particiones de $k$ con partes en $\{1,2,3,4\}$.
Existe un marcado del rectángulo $r\times k$ que realiza todas las longitudes combinadas.
Además, toda la fila superior queda marcada.
Realizar una longitud $j$ significa aportar una vez las distancias noreste $0,\ldots,j-1$.

Cada incidencia genuina de $r$ puntos sobre el rayo aporta precisamente esas particiones.
Por el [teorema del cilindro](CILINDRO_DE_UN_RAYO.md), pueden restituirse simultáneamente para $a\ge3$.
Los pesos centrales uno y dos se obtienen por sus casos generales.
El núcleo previo puede contener otras rectas de longitudes arbitrarias.
Se requiere su certificado planar marcado y una coordenada de altura menor que $k$.

**Reducción.** Si todas las particiones contienen una subsuma común $h$ propia, separémosla.
Resultan sistemas de alturas $h$ y $k-h$.
Apilemos sus placas. Un camino que cruce hacia el bloque superior encuentra primero una marca.
Por tanto se conservan todos los histogramas y la fila superior marcada.

Para $k\ge39$, cada partición admite subsuma doce.
Si le faltaran $12/j$ copias de cada tamaño $j$, su masa sería hasta $38$.
Hasta altura $38$, intersectamos las subsumas de todas las particiones.
El [cálculo detallado](CILINDRO_DE_UN_RAYO.md) deja solamente
$$1,2,3,4,5,6,8,9,12.$$
La inducción reduce a esas alturas, independientemente de $r$.

**Alturas hasta nueve.** Para cada altura inferior a nueve, se elige una palabra por tipo de partición.
Sus marcas son finales de partes. Una tabla ordena los tipos.
Cada corte oriental alcanza otro occidental a su altura o una unidad arriba.
Por eso las distancias siguen siendo verticales al repetir o suprimir cualquier tipo.

En nueve, las particiones especiales son $(3,3,3)$ y $(1,4,4)$.
Si falta una, hay tablas con la misma propiedad.
Cuando ambas aparecen, retiremos una copia de cada una.
Insertemos una pieza de dos columnas con marcas en alturas $7,8,9$ y $3,6,9$, respectivamente.
Sus distancias combinadas aportan ambas particiones retiradas.
Las demás columnas forman dos cadenas, una a cada lado de esa pieza.
Cada pareja y cada borde verifican las desigualdades según la [tabla de nueve](../hall/PLACAS_DE_ALTURA_NUEVE.md).
Suprimir o repetir tipos conserva el testigo.

**Altura doce.** Sean $U_j$ las cantidades de partes de tamaño $j$.
Sólo se usará la condición $12\mid\sum_j jU_j$.
Una columna pura de tipo $j\mid12$ tiene marcas en las alturas $j,2j,\ldots,12$.
Sus distancias verticales, leídas desde arriba, son los residuos módulo $j$.
Añadir columnas puras uno o dos al oeste siempre conserva esas distancias.
En efecto, cada casilla de ellas alcanza su marca en cero o un paso.
Quitamos $\lfloor U_1/12\rfloor$ columnas puras uno y $\lfloor U_2/6\rfloor$ columnas puras dos.

Escribamos $q_3=\lfloor U_3/4\rfloor$ y $q_4=\lfloor U_4/3\rfloor$.
Truncamos $q_3,q_4$ a dos copias cada uno.
Hay 648 perfiles residuales de área múltiplo de doce, incluyendo el vacío.
Necesitamos una columna pura de cada tipo truncado, para restablecer después su multiplicidad.

Para cada perfil buscamos hasta cuatro columnas interiores.
En los extremos colocamos bloques de columnas puras de tipo tres o cuatro, eventualmente vacíos.
Conservamos al menos una columna de cada tipo que alcanzó el umbral dos.
La fila superior interior empieza entera marcada.

La [comprobación finita](puentes_tres_cuatro.py) enumera todas las máscaras en cada fila.
Calcula la distancia de cada casilla desde su vecina norte y su vecina este.
En el extremo oriental se usa su distancia nativa, o infinito si falta el bloque.
Si el bloque occidental tiene tipo $j$, con altura $z$ desde arriba, exigimos
$$D_{\rm libre}\ge(z\bmod j)-1$$
en la casilla libre vecina.
Esta condición conserva su distancia nativa, pues cada casilla no marcada sube un paso hacia su marca.
Cuando no hay columnas libres se aplica directamente la misma comparación entre ambos bloques.
Todas las distancias sobre tres se descartan.

El estado guarda las distancias de la última fila y las frecuencias de uno, dos, tres.
El área fija la frecuencia de ceros.
El conteo aceptó 288 perfiles sin saturación, 144 sólo del primer tipo,
144 sólo del segundo y 72 de ambos.
La [auditoría de Hall](../hall/rev_puente_doce.py) y
la [auditoría de geometría](../geometry/rev_placa_doce.py) confirmaron los 648 perfiles.

Cada bloque extremo recupera sus columnas truncadas insertando copias nativas idénticas.
La nueva columna conserva distancias verticales porque su vecina coincide casilla por casilla.
El resto recibe la misma frontera que antes.
Terminamos añadiendo las columnas puras uno y dos en el oeste.
Esto demuestra el teorema de la placa y la consecuencia geométrica. □

El [reconstructor](placas_cuatro_universales.py) devuelve la ubicación concreta de todas las marcas.
Verificó 553 parejas de las tablas de Hall y 150 rectángulos de anchos hasta 109.
En ellos controló 237.511 distancias. [Registro](placas_cuatro_universales.log)

**Trasposición.** Si el mismo inventario se reparte además en $k$ particiones de $r$,
apliquemos el teorema intercambiando las coordenadas.
La placa traspuesta tiene entero su borde derecho marcado.
En particular, esto vale cuando $12\mid r$.
Para verlo, quitemos grupos de $12/j$ partes iguales a $j$ hasta que desaparezcan.
Los cuatro residuos tienen respectivamente hasta 11, 5, 3 y 2 partes.
Si su masa es múltiplo de doce, se dividen en grupos de masa doce.
Esto se comprueba en los $12\cdot6\cdot4\cdot3$ residuos, mediante subsumas.
Luego agrupamos los lotes de doce en paquetes de masa $r$.
El [siguiente criterio](RESTAURACION_CON_ESPESORES.md) mantiene una pared plana reutilizable en estos casos.

El [control con incidencias](placas_reales_cuatro.py) reconstruye 85 geometrías y 2.072.432 monomios.
En 34 casos reutiliza la soldadura plana.
Los resultados figuran en su [registro](placas_reales_cuatro.log).
