# Revisión de árboles de intersección en dos grados

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

Revisé [Árboles de intersección](ARBOLES_DE_INTERSECCION.md).
En la primera vuelta comprobé la prueba y escribí un programa propio sin consultar el del autor.
En la segunda comprobé la cuenta directa del §4, el código del autor y la reproducción de los dos registros.
No encontré objeciones pendientes.

## 1. El criterio

Una etiqueta de masa $m$ está en $\binom{m+1}2$ grafos en el grado $n-1$ y en $\binom m2$ en el grado $n-2$.
Por los dos momentos, los presupuestos de aristas hacen que la suma de vértices menos aristas sea al menos la cantidad de posiciones en cada grado.
La conexidad o vacuidad da la desigualdad inversa término a término.
En el grado superior todos los coeficientes de esas cantidades son positivos, incluso para $m=1$.
Se agota por tanto cada presupuesto.
En ambos grados los grafos son árboles no vacíos.

El descenso por intersección se hace en un grafo del grado dos unidades mayor.
La intersección de dos subárboles es conexa si contiene algún vértice, porque contiene el único camino entre cualesquiera dos de sus vértices.
Para la pureza, en cambio, se necesita el grafo del grado tres unidades mayor como ambiente común de los tres subárboles.
El límite $|u|\le n-4$ da exactamente el margen.
Si están los tres aumentos, las intersecciones por parejas de los tres subárboles no son vacías.
La mediana de tres vértices elegidos en esas intersecciones pertenece a la intersección triple.

Los monomios sin vértices forman un ideal de orden por inclusión de los filtros.
La cuenta por incidencia recupera su serie en los grados requeridos.
Se puede prolongar el monomio de grado cero hasta el grado $n-3$ y todas las capas superiores están cubiertas por los vértices.

Para la recíproca comprobé que el único posible ciclo nuevo en la unión de los tres filtros anteriores exige intersecciones dobles no vacías y triple vacía.
Si una intersección doble falta, los dos árboles disjuntos que la definen solo pueden quedar conectados por el tercero, que toca a cada uno en un subárbol.
Si todas las intersecciones, incluida la triple, son no vacías, la unión del tercero con los otros dos se hace por una intersección conexa.
La configuración restante contradice la pureza en $u-(1,1,1)$.
Así las adiciones locales por árbol entre componentes siempre bastan.

## 2. Tamaño y presupuesto

La cuenta directa del §4 se propuso en esta revisión.
Para cada dirección $j$ con alguna coordenada positiva fuera de $j$, el camino en $G(b+(n-1-|b|)e_j)$ obliga a usar una arista con aumento exclusivamente en $j$ desde $b$.
Por incomparabilidad el aumento es positivo.
Como a lo sumo tres vértices tienen soporte unitario, se deduce la cota de grado total.
No se requiere un modelo plano.

En el §5, dos vértices por debajo de $u$ se pueden conectar antes del paso en $u$ usando las aristas ya elegidas si pertenecen a la misma componente de la relación generada por
$$
                             b\vee c<u ,
$$
donde la desigualdad admite empates en algunas coordenadas.
En efecto, para tal pareja ambos están en algún filtro de $u-e_i$ y esos filtros ya son conexos cuando no vacíos.
Toda arista anterior queda dentro de una de esas componentes.
Esto identifica el costo local sin tener que calcular primero una serie.
Los costos dan una cota inferior coordenada a coordenada en cualquier solución.
Si las sumas de cola permiten asignar cada costo a una plaza de masa mayor o igual, la cuenta por $\binom{m+1}2$ en el grado $n-1$ invierte el signo de la desigualdad total.
La positividad y el crecimiento estricto descartan tanto plazas sobrantes como asignaciones de masa estrictamente mayor.
La segunda lectura con costo $m^2$ resulta de sumar los dos grados.

## 3. Control independiente

El [programa](revision_arboles_de_interseccion/prueba.py) y el [registro](revision_arboles_de_interseccion/prueba.log) calculan los grafos por parejas de vértices ordenadas según el grado de su máximo.
Se inserta la arista solo si hace bajar el número de componentes en ese filtro.
Se controla aparte la cuenta de componentes del grafo de parejas de máximo estricto.
En cada grado se comparan los grafos obtenidos con los monomios presentes y en los dos superiores se suman los déficits respecto del valor uno para vértices menos aristas.

Se enumeran todas las anticadenas de etiquetas de grados entre uno y $n-2$, incluida la vacía, para $3\le n\le5$.
Son 8, 95 y 2497 respectivamente.
En cada una se compara la igualdad del costo cuadrático con la pureza.
Para cada perfil puro del mismo $n$ se ensaya el criterio de colas y se comprueba que todo caso aceptado es puro y tiene el perfil requerido.
Resultan 1, 7 y 63 aceptaciones respectivamente.
En $n=6$ se comprueban por separado los 1023 ideales puros de grado maximal tres.
En 31 se alcanza la cota de tamaño del §4.

En el primer ejemplo del §6 construí un árbol en cada filtro del grado cinco sin usar la pareja prohibida, reservando las dos aristas iniciales.
En el segundo usé quince aristas de masa uno fuera del filtro de $(1,1,3)$.
Los ejemplos fallan respectivamente en uno y dos filtros de conexidad del grado omitido.
En los dos queda el monomio de exponente $(2,0,0)$ sin prolongación.

Reproduje los registros sin diferencias.
El programa del autor usa otra elección de aristas en el segundo ejemplo, con la misma separación entre grados.
