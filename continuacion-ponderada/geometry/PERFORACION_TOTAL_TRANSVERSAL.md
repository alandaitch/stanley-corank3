# Diseños transversales con una supresión posible en cada grupo

**Teorema.** Tomemos un diseño transversal $TD(q+1,q)$ y agreguemos el centro de sus grupos.
En cada grupo podemos suprimir un punto, elegido independientemente.
El centro admite cualquier peso entero positivo.
Todos los puntos conservados fuera del centro pueden recibir cualquier peso común positivo.
El dual tiene una O-sucesión pura.

Un diseño transversal tiene $q+1$ grupos de $q$ puntos.
Cada pareja entre grupos pertenece a una única recta exterior.
Cada exterior toma un punto de cada grupo.
No se requiere representación sobre un cuerpo.
Los casos $q\le4$ ya están cubiertos por [las exteriores hasta cinco](../raiz/EXTERIORES_CINCO.md).
Desde aquí $q\ge5$.

## El perfil residual

Trabajamos con cardinalidades exteriores. Sea $h$ la cantidad de puntos borrados.
Hay $q+1-h$ rayos de tamaño $q$ y $h$ de tamaño $q-1$.
Los colocamos en ese orden y usamos [los techos físicos](TECHOS_ENTRE_RAYOS.md).
Las zonas completas tienen ancho $q$.
La cadena horizontal de longitud $j$ paga una frecuencia en cada distancia $0,\ldots,j-1$.
Cada exterior superviviente de longitud $s\ge2$ pide una cadena $1,\ldots,s-1$ de cada tamaño.
Equivale al histograma triangular de las distancias en el [criterio de marcas](../raiz/MARCAS.md).

Si $h\ge2$, los $h$ borrados forman un espacio lineal $D$.
Sus rectas son las exteriores originales con al menos dos borrados.
Cada pareja borrada pertenece a una sola exterior.
Admitimos el caso colineal y los conjuntos con menos de tres puntos.

Escribamos $b_j$ para las demandas iniciales.
Denotemos por $c_j$ los tramos ya consumidos en los techos físicos.
Para $1\le j<q/2$, la fórmula de los techos da
$$c_{q-j}-c_j=(q-1)\mathbf1_{j\le u},\qquad
u=\max(0,\min(h-1,q-h)).$$
En efecto, todas las alturas de la tanda valen $q-1$.
La tanda tiene $h-1$ miembros cuando $h\ge2$.
La tanda completa de tamaño $q$ es simétrica. Sin tanda, ambas cantidades son cero.

Sea $t$ la cantidad borrada en una exterior original.
Su tamaño superviviente es $q+1-t$.
El emparejamiento de los tamaños complementarios $j,q-j$ deja en la mitad estrictamente inferior
el prefijo de longitud
$$d(t)=\max(0,\min(t-1,q-t)).$$
Esto incluye las exteriores con tamaño superviviente cero o uno.
Antes de considerar el posible tamaño central $q/2$, quedan
$\sum_{L\in D}\mathbf1_{j\le d(|L|)}+(q-1)\mathbf1_{j\le u}$
partes de tamaño $j$.

Pueden pagarse todos los tamaños altos.
Toda exterior que perdió hasta un punto sobrevive con tamaño al menos $q$.
Cada borrado incide en $q$ exteriores. Así hay al menos $q^2-hq/2$ de ellas.
En particular $b_{q-1}\ge q(q-1)/2$.
Las correcciones en la mitad derecha crecen y $c_{q-1}\le2q-3$ por la fórmula del techo.
Entonces cada tamaño $j=\lceil q/2\rceil,\ldots,q-1$ dispone de al menos
$$q(q-1)/2-(2q-3)\ge3$$
partes. Para $q$ par y $q\ge6$, también dispone de al menos $q-1$.
Los tramos $q$ se pagan con filas completas.

## Una escalera para los puntos borrados

Hay composiciones $P_j$ de cada ancho $1\le j<h$.
Su multiconjunto total contiene, por cada recta borrada de tamaño $s$, los tamaños $1,\ldots,s-1$.
Para $h\le1$ la lista es vacía. Tomamos siempre $P_0$ vacío.
Si todos los borrados son colineales, $P_j=(j)$.

En los otros casos, $K$ es el tamaño de una recta máxima de $D$.
Aplicamos [D′ sobre el propio espacio simple](../../continuacion-2026-11-27/informe.md).
Sus pisos tienen anchuras $h-1,h-2,\ldots,K$.
Por el conteo de la sección 4, los tamaños no unitarios tienen las multiplicidades requeridas para las secundarias.
La cantidad de unidades también coincide por el área total de sus parejas.
Completamos con $P_j=(j)$ para $j<K$, pagando la principal.

En anchos sucesivos $j,j-1$ de los pisos de D′ hay dos propiedades.
Cada corte de $P_{j-1}$ obtiene uno de $P_j$ en su abscisa o la siguiente.
Cada corte de $P_j$ obtiene uno de $P_{j-1}$ en su abscisa o la anterior.
Aquí incluimos ambos extremos de cada composición.
La construcción conserva cada suma de bloques antes de la última pérdida.
Después de ella, cada suma disminuye uno.
Las fronteras internas nuevas aparecen justo antes de alguna anterior.
Al quitar una unidad, las dos fronteras adyacentes pueden coincidir.
Estas observaciones demuestran las dos afirmaciones.
El paso desde $P_K$ hacia $(K-1)$ conserva la primera propiedad.
Para las dos composiciones de un bloque se conservan ambas.

## Las placas con columnas verticales

Por cada $j=1,\ldots,u$ construimos una placa de ancho $q$ y alto $j$.
Usamos $q-1$ tramos de tamaño $j$ y todas las partes de $P_j$.
Reservamos a la derecha un cuadrado $j\times j$.
Cada una de sus filas tiene sólo la marca derecha.
A la izquierda quedan $q-j$ columnas.
Cada una tiene sólo su marca superior, salvo la primera.
La primera columna lleva $P_j$ verticalmente y marca sus extremos superiores.

Ninguna columna posterior puede alcanzar marcas de la primera, situada al oeste.
Desde la primera columna, alcanzar otro techo nunca mejora su distancia vertical.
Al entrar horizontalmente en el cuadrado derecho se necesitan al menos $j$ pasos para llegar a su marca.
Así no se acorta ningún tramo vertical, cuyas distancias son hasta $j-1$.
Apilamos las placas de arriba a abajo con tamaños decrecientes.
En las columnas verticales, su techo marcado protege la distancia.
Sobre las horizontales, el cuadrado anterior ocupa al menos la misma anchura.
Las únicas marcas superiores alcanzables dentro de esa anchura están en el borde derecho.
Por inducción las distancias siguen siendo las prescritas.
Toda placa conserva marcado su borde derecho.

Si $q=2m$, $h\ge m+1$ y $K\le m$, agregamos otra placa de tamaño $j=m$.
Su composición especial usa el piso central $P_m$. Sus $q-1$ tramos provienen del tamaño medio disponible.
Esta regla nunca se aplica cuando $h\le1$.

## Las filas de anchos complementarios

Pongamos $s=\lfloor(q-1)/2\rfloor$, y $K=h$ en los casos degenerados.
Los pisos aún no utilizados pueden emparejarse cuando sus anchos suman $q$.
El menor ancho $v$ empieza en $q-h+1$.

Si $K\le\lfloor(q+1)/2\rfloor$, usamos los $v$ hasta $s$.
La composición de una fila es $P_v$ seguida por $P_{q-v}$ en orden invertido.
Leemos estas filas de arriba hacia abajo con $v$ creciente.
En la izquierda, cada corte superior encuentra uno inferior en su abscisa o la siguiente.
Aquí alcanza la primera propiedad, incluso en el paso entre $K-1$ y $K$.
En la derecha invertida se usa la segunda propiedad.
Es aplicable porque todos sus anchos son al menos $K$.
La frontera entre las piezas avanza también en una posición.

Si $K>\lfloor(q+1)/2\rfloor$, usamos los $v$ hasta $q-K$, ahora decrecientes.
Tomamos $P_{q-v}$ seguido por $P_v$ invertido.
La parte izquierda sólo necesita la primera propiedad.
La derecha es de un solo bloque cuando su ancho es positivo.
Las filas descartadas en la zona central tienen tamaños $q-K+1,\ldots,K-1$.
Todas pertenecen a la principal.
Suprimirlas cambia su prefijo inicial de $K-1$ al tamaño requerido $q-K$.
Cuando $K=q+1$, el conjunto es colineal y no queda ninguna fila ni prefijo.

Las demás rectas tienen $t\le h-K+1\le q+2-K$ por unicidad de intersecciones.
Si $q$ es impar o $K>q/2+1$, ninguna de ellas requiere truncamiento.
Para $q=2m$ y $K=m+1$, sólo otra recta con $m+1$ borrados podría exceder el prefijo corto.
Sólo existe si $h=q+1$; dos de tales rectas cubren entonces todos los borrados.
Una tercera tocaría esa unión en hasta dos puntos, imposible para $q\ge6$.
Si existe la segunda, su tramo adicional tiene tamaño $m$, pagado con una unidad del tamaño medio.
La rama que necesita $q-1$ tramos medios para una placa excluye esta segunda utilización.
Las otras partes coinciden exactamente con las frecuencias de la mitad estrictamente inferior.

Todas las filas descritas realizan distancias horizontales.
En efecto, cada corte superior encuentra uno inferior en la misma posición o la siguiente.
Entonces subir disminuye la distancia horizontal hasta la próxima marca en a lo sumo uno.
El borde derecho marcado impide atajos hacia franjas vecinas.

## Costuras y colocación física

No cortamos las placas verticales por el medio.
Las colocamos abajo de la primera franja completa.
El rectángulo de filas plegadas ocupa el fondo de la segunda franja.
La primera puede alojar las placas, cuya altura es hasta $s(s+1)/2$ si $q$ es impar.
Para $q$ par, es hasta $m(m+1)/2$. La segunda requiere hasta $(q+1)/2$ filas.
En efecto cada rayo mide al menos $q-1$.
Al completar tres etapas la primera franja ya alcanzó el ancho $q$.
Quedan al menos $(q-2)(q-1)$ filas completas posteriores.
Después de cuatro etapas la segunda ya alcanzó el ancho $q$.
Quedan al menos $(q-3)(q-1)$ filas completas posteriores.
Ambas cotas alcanzan para $q\ge5$.

Hay tres conjuntos de posiciones libres para las hileras normales.
Son el prefijo de la primera franja, el prefijo de la segunda y las demás franjas concatenadas.
Una hilera normal es completa $(q)$ o paga un par $(q-i,i)$ con $1\le i\le s$.
Para $q=2m$, el remanente de partes medias se paga por pares $(m,m)$.
La paridad necesaria sigue del área.
Cada pieza ya construida tiene ancho $q$, y toda demanda distinta de $m$ ya quedó cubierta.
Por tanto la cantidad restante de partes $m$ es par.
La misma identidad de área da exactamente la cantidad de hileras normales necesarias.

Asignemos en cada conjunto de capacidad $a$ un ejemplar de los últimos $\min(a,s)$ índices
en la lista de cortes $q-s,q-s+1,\ldots,q-1$.
Hay tres ejemplares disponibles de cada uno.
Un conjunto con capacidad menor que $s$ queda completo.
Los demás tienen ya toda la lista. Distribuimos las filas normales restantes hasta llenar sus capacidades.
Dentro de cada conjunto colocamos primero las completas, luego las medias y finalmente los pares,
por corte interior creciente.
Cada corte superior obtiene uno inferior en su abscisa o la siguiente.
La última hilera termina con el corte $q-1$, cubierto por el borde derecho de cualquier pieza posterior.
Al cortar la concatenación de las demás franjas, el techo físico sólo pide ese mismo borde derecho.
Las piezas verticales quedan intactas durante todos los cortes.
Esto da exactamente las distancias prescritas en la escalera auténtica.
El [criterio de marcas](../raiz/MARCAS.md) y la dilatación demuestran el teorema. □

**Controles.** El [primer programa](perforacion_total_transversal.py) reconstruye las dos orientaciones plegadas.
El [programa completo](perforacion_parcial_transversal.py) comprueba cada distancia después de agregar placas y distribuir las filas.
Los cálculos usan los pisos del [cobrador D′](../raiz/tablero_rayos.py).
[Registro completo](perforacion_parcial_transversal.log) · [Registro del caso total impar](perforacion_total_transversal.log).

## Grupos mayores que la cantidad de coordenadas

Más generalmente, sea $d\ge2$ y $d\mid Q$.
En un $TD(d+1,Q)$, también podemos suprimir hasta un punto arbitrario por grupo.
La conclusión ponderada sigue siendo válida.
Para $d\le4$ basta el teorema de exteriores hasta cinco.
Sea entonces $d\ge5$ y $Q=td$. El ancho de franja es ahora $d$.

Las $Q^2$ exteriores originales tienen $d+1$ puntos cada una.
Cada borrado pertenece a $Q$ exteriores.
La diferencia de correcciones en el techo vale $(Q-1)\mathbf 1_{j\le u}$,
con $u=\max(0,\min(h-1,d-h))$, porque las alturas modulares ahora son $Q-1$.
El cargo más costoso es hasta $Q+d-3$.
Quedan en la mitad derecha al menos
$$Q^2-Q(d+1)/2-(Q+d-3)$$
copias de cada tamaño.
Esta expresión crece para $Q\ge d$ y alcanza las reservas ya demostradas en $Q=d$.

Por cada $j\le u$ se usa la placa especial de antes.
Faltan $Q-d$ tramos de tamaño $j$.
Los pagamos con $t-1$ placas más de altura $j$.
En ellas todas las columnas verticales constan de un solo tramo $j$.
El cuadrado derecho tampoco cambia.
Ordenamos todas las placas por tamaño decreciente, incluidas las repeticiones.
Esto conserva las costuras entre cuadrados derechos.
La placa especial media, cuando se usa, sigue necesitando sólo $d-1$ tramos adicionales.

Las alturas físicas bastan para el aumento.
Escribiendo $m=\lfloor d/2\rfloor$, la primera pila requiere hasta $t\,m(m+1)/2$ filas.
Después de las primeras tres etapas quedan al menos $(d-2)(Q-1)$ filas regulares.
Como $Q-1\ge t(d-1)$ y $(d-2)(d-1)\ge m(m+1)/2$, la pila cabe.
La segunda requiere hasta $(d+1)/2$ filas; crece también su capacidad.
Las demás construcciones sólo usan los $h\le d+1$ borrados, independientemente de $Q$.
Esto demuestra la extensión. □

Un [tercer programa](perforacion_transversal_multiples.py) reconstruye diseños sobre extensiones cuadráticas.
Incluye grupos de tamaños $16$, $25$ y $49$. [Registro](perforacion_transversal_multiples.log)

La [revisión externa completa](../hall/rev_todos_los_techos.py) reconstruyó 182 diseños.
Cubrió todas las cantidades de perforaciones y ambas paridades.
Comprobó directamente 3.442.306 distancias. [Registro](../hall/rev_todos_los_techos.log)
La [primera auditoría](../hall/rev_perforacion_transversal.py) comprobó además la orientación de los pisos impares.
Recorrió 220 espacios apuntados. [Registro](../hall/rev_perforacion_transversal.log)
La misma revisión comprobó además 26 diseños con $Q>d$ y $d\mid Q$.
Recorrió otras 742.343 casillas sobre los cuerpos de tamaños $16$, $25$ y $49$.
