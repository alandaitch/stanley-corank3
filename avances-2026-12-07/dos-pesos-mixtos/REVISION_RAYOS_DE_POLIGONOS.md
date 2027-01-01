# Revisión de rayos y decisiones de intervalo

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

Revisé [Rayos de polígonos](RAYOS_DE_POLIGONOS.md), en el marco de [Polígonos truncados](POLIGONOS_TRUNCADOS.md).
El criterio y su control principal se revisaron antes de leer el programa del autor.
La parte adicional del §7 sobre matroides se comprobó en la segunda vuelta con otro procedimiento.
Los argumentos del §3 sobre conexidad y el ejemplo de los cuatro sitios del §4 fueron aportes de esta revisión.
No encontré errores pendientes.

## 1. Primera lectura de la equivalencia

En el interior del triángulo, los dos rayos ausentes de un mismo descenso dejarían libre su semiplano abierto local.
La convexidad fuerza entonces un ángulo llano o mayor, y el caso llano parte un lado superior.
Así cada sitio tiene los tres descensos.
A la inversa las seis direcciones tienen pendientes consecutivas espaciadas en $60$ grados y los sectores de las caras cumplen las cotas angulares indicadas.
Tras suprimir un vértice, desde cada sitio restante basta seguir un descenso en una coordenada donde el sitio tiene valor menor que el del vértice suprimido.
Se evita el vértice y se alcanza el borde.
La biconexión y la simplicidad de cada ciclo de cara descartan ramas pendientes o regiones con agujeros.
Las caras convexas se recuperan como intersección de sus franjas.
Si los mínimos y máximos son $b,p$, la condición $d_i+d_j\le M$ equivale a $p_i+p_j+b_k\ge n$, consecuencia de que $b_k$ se alcanza.
Esto incluye las caras con lados inferiores de longitud cero.

El requisito del umbral es necesario porque una trayectoria de descenso de un sitio estrictamente por encima de los mínimos del segmento en las tres coordenadas lo cruzaría por dentro.
Para comprobar los choques restantes, sean $A,B$ los extremos bajos en la coordenada común $i$ de dos segmentos que se cruzan.
Si $A_i<B_i$, el extremo $B$ es un sitio interior y supera los tres mínimos del primer segmento.
Se excluye el caso contrario intercambiando los segmentos.
Si hay igualdad y uno partiera del extremo bajo, desde él se llega al otro extremo bajo por un segmento de la red más corto o se alcanza otro sitio antes.
Por tanto dos rayos mínimos que se cruzan descienden ambos en $i$.
Con nivel común positivo cada extremo bajo da la cota del umbral del otro, con nivel cero la saturación es automática.
Esto deja exactamente los intervalos intercalados como en (1).
Con las decisiones obligatorias a derecha propagadas, resolver a izquierda todas las demás evita cada conflicto.
No se requiere prohibir coincidencias de dos segmentos recorridos en sentido opuesto.

## 2. Conexidad y ejemplos

En la demostración del trípode pedí precisar que se conserve una sola arista incidente en cada extremo del borde.
La versión final lo hace.
Así, incluso al coincidir los extremos de distintas componentes en el borde, una segunda componente interior no puede llegar a los tres lados.
Para la equivalencia de los filtros hay que conectar cada pareja por encima de su mínimo coordenado.
La inducción del §3 trata primero los pares sin empate, en los que se reduce estrictamente la semidistancia.
En un empate con distancia igual después del paso, o bien se pasa al caso sin empate de la misma distancia, o ambos recorridos pueden llegar a la tercera esquina.
Este argumento acepta cruces.

En los cuatro sitios de $T_6$ la capa responsable de la obstrucción es el nivel uno en la segunda coordenada.
Las dos opciones forzadas son incompatibles, aunque los filtros son conexos.
Para la serie $(1,3,6,3)$ todo máximo debe aportar un cuadrado y un producto mixto.
Se impone el ciclo dirigido de tres variables y sus tres sitios no tienen ninguna alineación mutua.
La obstrucción concierne al modelo de partición.

Con los permutados de $(b,a,a)$ una cuerda interior a un nivel estrictamente entre $b$ y $a$ separaría al menos un sitio de los demás.
Al no haber sitios en ese nivel tampoco podría cruzarla un segmento por un vértice intermedio.
La cara que contiene el triángulo invertido ha de tener por mínimos las tres coordenadas $b$, ya que cada sitio situado en ella toca un mínimo.
Sus máximos no pueden superar $a$ sin agregar un vértice interior no pedido.
Cuando $a=2b$ la identidad del cubo menos su subcubo superior da exactamente el numerador indicado.
En los pisos puros del §6 las esquinas de dos niveles consecutivos se enlazan con pasos de longitud uno, pues el grado de los máximos de la sección crece en uno al bajar un piso.
Ningún paso de ese largo puede tener un cruce interior por direcciones de la red.

## 3. Control por piezas

El [programa propio](revision_rayos_de_poligonos/control_poligonos.py) y su [registro](revision_rayos_de_poligonos/poligonos.log) comparan tres métodos.

1. Enumero todas las piezas del tamaño pedido y sus celdas unitarias.
   Excluyo una pieza si tiene un vértice interior ajeno a $S$ o contiene un punto de $S$ fuera de sus vértices y lados inferiores.
   Queda un problema de recubrimiento exacto de las celdas, con la condición adicional de que todo sitio aparezca como vértice.
   Este ensayo usa directamente la definición de partición.
2. Para los rayos comparo los puntos enteros de sus interiores relativos, pues un cruce entre dos rectas de ejes diferentes con niveles enteros siempre es entero.
   Busco una opción por descenso mediante ramificación.
3. Para los intervalos recorro las entradas de derecha a izquierda, propagando las decisiones que deben ir a la izquierda.
   Compruebo directamente los segmentos resultantes, además de la conexidad en filtros.

Los tres métodos coinciden en los 33 866 conjuntos hasta $n=7$.
El control por filtros incluye todas las elecciones de segmentos mínimos interiores para $n\le5$.
En $n=6,7$ se prueba además una elección corta con cruces en cada uno de los 6 y 534 casos, respectivamente, en que los filtros son conexos y falla la compatibilidad.
Para dos sitios hay controles adicionales en $n=8,13,18,25$.
Para $(a,b)=(2,1),(3,1),(3,2),(4,2)$ compruebo también que prohibir la pieza invertida elimina todos los recubrimientos.

## 4. Segunda vuelta y matroides

Leí el [control del autor](control_rayos_de_poligonos.py) y su [registro](rayos_de_poligonos.log).
Las elecciones de cada variable se corresponden con posiciones consecutivas en la lista de rayos.
La comprobación por implicaciones omite únicamente segmentos sin cruces interiores posibles.
En la propagación por intervalos es válido ordenar los extremos izquierdos, pues cada implicación de (1) aumenta estrictamente ese extremo.
La prueba de conjuntos de rectas y composiciones no decrecientes cubre todas las clases requeridas.

Para el resultado adicional del §7 añadí [otro control](revision_rayos_de_poligonos/soportes.py) con [registro propio](revision_rayos_de_poligonos/soportes.log).
Construye las geometrías punto por punto.
El nuevo punto puede extender cualquier colección de rectas disjuntas, generando rectas ordinarias con los demás puntos.
Se conserva el estado colineal hasta el último paso, cuando se exige rango tres.
El borrado inverso recupera precisamente la colección de rectas extendidas.
Los pesos se obtienen por cortes de una lista de $n$ unidades.

Para cada base de la expansión en posiciones $a<b<c$ de un orden de las copias, se cuentan todas las posiciones anteriores a $a$, las de entre $a,b$ que no pertenecen a la clase de $a$, y las de entre $b,c$ fuera de la recta de las dos primeras clases.
Esa suma es la pasividad externa tomando como activo el mayor de un circuito.
Por Tutte su distribución es el vector pedido.
Los totales de geometrías con pesos y de perfiles distintos coincidieron en cada masa.
En particular, en $n=7$ las 8822 entradas dan 55 series, todas dentro de las 73 que admiten rayos.
Los programas propios requieren Python 3.10 o posterior.
Reproduje los registros sin diferencias.
