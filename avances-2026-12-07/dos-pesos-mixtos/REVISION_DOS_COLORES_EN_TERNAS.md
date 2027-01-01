# Revisión de parejas y ternas de dos colores

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

Revisión independiente de [Dos colores en ternas](DOS_COLORES_EN_TERNAS.md) en dos vueltas.
Quedan conformes el lema de interpolación, el argumento para $n\ge21$ y la prueba finita para $3\le n\le20$.

## 1. Argumento a mano

Volví a deducir (1) por el orden coordenada a coordenada de las tablas de estados parciales.
Para ancho $m$ positivo y hueco $d\le2m$, avanzar por capas de dos agota todas las parejas de cada fila.
Los redondeos del segmento entre extremos distribuyen $d$ en partes que difieren a lo sumo en uno y minimizan los doses por fila.
Los estados de la segunda construcción quedan debajo de los de la primera por la cota de dos por entrada y por el estado final.
Si alguna coordenada debe aumentar, cada vecino que lo impide también necesita aumentar.
La pareja ordenada formada por el valor actual y el negativo de la suma de los índices decrece lexicográficamente al seguir cada impedimento.
Se alcanza así una coordenada modificable.
Por aumentar en uno, las dos entradas alteradas pueden crear un dos y destruir otro, o bien producir a lo sumo un cambio neto de unidad.
Queda probado todo el intervalo.

Para un conjunto de longitudes $S$, contar las alturas de las filas por niveles da suma $\sum S$ y exceso sobre $m$ igual a la suma de las longitudes posteriores a la posición $m$, es decir $\sum_{i>m}s_i$.
El número de filas impares es la suma alternada de las longitudes en orden descendente.
En el tramo restante, desde ese estado hasta la escalera final, el hueco cuenta las longitudes complementarias.
Así basta (3) por el lema y por [Reparto global, §2](REPARTO_GLOBAL_DE_INCREMENTOS.md).
La cota (2) cuenta las incidencias de exteriores con centros, pues por cada centro los grupos de exteriores son disjuntos.

Comprobé las tres construcciones del §4.

- Con ambos colores abundantes la selección voraz tiene tamaño a lo sumo $2m$.
  Cuando la cola es no vacía, su cota se reduce usando (2) a $C\le2mn-3m(m+1)/2$.
  El lado derecho supera o iguala $mn$ para $3m\le2n-3$.
  Para $3m>2n-3$ y $m<n-1$ supera o iguala $\binom n2$, por factorización.
- Si $p\le n-2$, el resto $E$ tras las dos longitudes mayores es a lo sumo $n-3$.
  En el caso de resto positivo y $m=2$ vale $q\ge n/2$ y $E\le3$.
  Para $m\ge3$ la cola pesa a lo sumo $E/2\le q$.
  Las dos longitudes iniciales añaden solo uno a la suma alternada.
- Si $p_0\le n-2$, las elecciones cortas para el complemento dan $|T|\ge2D/n$ y $o(T)\le p_0$.
  En la elección de cuatro o seis longitudes la suma alternada crece a lo sumo uno al repartir el resto.
  Para $s=|S|>m$ tenemos $m\ge n/3$, $s\le2m$ y $C\ge ns/2$.
  El límite superior de la cola $(s-m)(C/s-m/2)$ tiene pendiente en $C$ a lo sumo $1/2$.
  En $C=ns/2$ ya es a lo sumo $(2C-mn)/3$ por $3m\ge n$.
  Esto da la cota por $q$ incluso al volver al valor original de $C$.

Los casos cubren $n\ge21$ pues $\binom n2>6(n-2)$.

## 2. Verificación independiente y segunda vuelta

El [programa](revision_dos_colores_en_ternas/control.py) produce el [registro](revision_dos_colores_en_ternas/control.log).
Primero recorrí todos los pares de estados posibles hasta siete filas y los anchos de uno a cinco.
La recurrencia guarda un conjunto de cantidades de doses en cada estado.
Al pasar a un sucesor se suman los doses de la columna y se reúnen los resultados de todos los predecesores.
Se obtuvo exactamente (1) en 11.765 casos, incluidos los de intervalo vacío por altura excesiva.

Para la prueba finita usé solo estados cuyos saltos forman la unión de a lo sumo dos intervalos.
En cada estado calculé las capacidades de doses por fila para ambos colores, sin usar las sumas alternadas ni enumerar todas las máscaras.
Para cada pedido elegí el mínimo $m$ y busqué un estado que cumpliera (1) con $q$ y con el mayor $q_0$ admisible.
El único filtro adicional fue $q+q_0\le1$ para $n=4$.
A menor $q_0$ la misma elección funciona porque en el segundo tramo el mínimo de doses es cero.
Se cubren 27.680 extremos y 456.853 perfiles contando todas las cantidades de ternas de color cero.
La búsqueda funcionó primero con hasta tres intervalos y luego con la restricción más fuerte de dos, conservada en el programa.

Después del control independiente releí la prueba y revisé el código del autor.
Las máscaras usan el orden decreciente requerido para las sumas alternadas de ambos colores.
Se eliminan pedidos solamente al cumplir (3) con la suma solicitada.
Reproduje ambos registros sin diferencias.
