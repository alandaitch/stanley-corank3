# Revisión de Torneos de cortes

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

Dos lecturas de [Torneos de cortes](TORNEOS_DE_CORTES.md), con
[programa independiente](revision_torneos_de_cortes/prueba.py)
y [registro](revision_torneos_de_cortes/prueba.log). No encontré
una brecha en el enunciado o su prueba asistida por cómputo.

## 1. Lectura de la prueba

El tablero del centro final es la escalera de rango dos de sus
rayos. Al clasificar subconjuntos que tocan dos rayos, la corrección
por cada transversal de masa $w$ es $t^{K-w}$ multiplicado por
la serie de rango dos de esa transversal. Las transversales no se
confunden, pues ya dos puntos de rayos distintos determinan una.
Los subconjuntos que generan en los exteriores contribuyen con
un factor $1-t$ respecto de $H_3$. Esto da (2).

El máximo de las alturas sobre una celda en la unión de las cajas
del núcleo se obtiene minimizando la suma de coordenadas de una
marca dominante. La altura nula corresponde al caso en que todas
estas marcas están en suma $K-2$. Se permite el núcleo vacío,
incluso si el tablero no lo es. La serie y el grado de los maximales
restantes se siguen de (2) y de los generadores de las cajas.

En la lista la diferencia entre las dos alturas consecutivas en
una abscisa fija es $e_{i+1}(x)-e_i(x)+a_{i+1}\ge0$. El grado en
cada esquina final suma $K+D-3$. Cuando las cajas del núcleo se
trasladan en el último eje su base proyectada cabe en la última
sección. La contribución de las alturas $D-s_i$ a la serie de las
partes es $[K]\sum_i t^{s_{i-1}}[a_i][D-s_i]=[K]H_2(A)$.
El resto de las partes lleva exactamente el desplazamiento
$D-s_i+s_{i-1}=D-a_i$. Esto coincide con las tres clases disjuntas
de generadores, incluso con pesos repetidos o centros arbitrarios.

En (3) cada punto de un rayo y de alguno del otro centro determina
una intersección. Dos intersecciones en ese mismo par de rayos
forzarían que los dos centros y algún exterior estuvieran sobre la
misma recta. El exceso de masa total en los rayos es $K-n$, que
da ambas cotas. La inserción en el torneo garantiza un camino y
solo usa la orientación elegida para cada pareja. Se comprueban
todas las opciones de tablero final, sin requerir que el camino
pueda terminar en un vértice prescrito.

## 2. Dos verificaciones

Antes de consultar el código del autor implementé la búsqueda por
perfiles con las condiciones de altura comprobadas en cada abscisa.
Elijo en cada paso una partición con menos opciones aún compatibles
y construyo también el camino insertando cada composición. Las
transversales posibles se generan desde los rayos, agotando los
recursos de pares por peso de forma parcial o total. Se comienza
con todas las parejas sueltas y por cada lista larga se descuenta
su contribución en parejas y se suma su polinomio. Los coeficientes
se calculan dividiendo el numerador explícito de rango dos invertido
por $(1-t)^2$.

La prueba de las marcas se hace por columnas de derecha a izquierda
y dentro de cada columna de arriba abajo, para un objetivo a la vez.
Se conservan las últimas edades de cada ordenada y las cantidades
aún por hacer. En cuanto hay solución se recuperan sus marcas y se
recalcula desde cero el mínimo entre todas las marcas dominantes
para cada celda. En el primer recorrido se comprobaron 7 351 pares
de composición e histograma. Las 120 familias pasaron.

Luego agregué un segundo recorrido con los desempates comunicados
por el autor. Se obtuvieron las cinco cifras de la tabla de su §5,
con 12 983 pares. La comparación del código original confirmó la
equivalencia de los cortes con (1), las cuentas de los multiconjuntos
y la codificación de las edades. Al invertir la composición, la
escalera se traspone. En la búsqueda del autor las vecinas de la
derecha pertenecen a la diagonal previa y aún no se han sobrescrito.
Ejecuté también el programa original y reproduje su registro.

El programa propio se ejecuta con Python 3 y aserciones activas.
La revisión se limita a la nueva nota y usa el resultado anterior
de cinco exteriores para los tamaños menores.
