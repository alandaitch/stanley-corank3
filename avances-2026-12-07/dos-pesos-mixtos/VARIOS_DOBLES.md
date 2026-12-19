# Dos adherencias en varios sitios y número cromático mayor que la base

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Criterio

Tomamos el marco de [Sitios unitarios](SITIOS_UNITARIOS.md). En un matroide simple de rango tres hay una base $Q$ de $n$ puntos de peso $w$ y un conjunto no vacío de centros $a_1,\ldots,a_m$. Las rectas mixtas de al menos tres puntos son ternas y no hay tres centros colineales. En $Q$ se permiten rectas arbitrarias. Todos los pesos son enteros positivos. Los centros salvo el último tienen pesos no decrecientes y al menos $w$. El último peso es libre.

En la fila $i$ llamamos $F_i$ al conjunto de centros anteriores que están con $a_i$ en una terna y $p_i$ a la cantidad de ternas de $a_i$ con dos puntos de $Q$. El grafo de conflictos une a los miembros de cada $F_i$ dos a dos. [Sitios unitarios](SITIOS_UNITARIOS.md) sirve cuando este grafo admite una coloración con $n$ colores. [Sitio doble](SITIO_DOBLE.md) agrega una clase en la primera posición. Ahora permitimos dobles en varios sitios, incluso en una misma fila.

Asignemos cada centro a uno de los sitios $1,\ldots,n$. Trabajamos en unidades de $w$, escribiendo $w_x$ para el peso normalizado de un centro $x$. En una fila, los miembros de $F_i$ se llaman activos. Pedimos lo siguiente.

1. Cada sitio contiene cero, uno o dos activos por fila. Lo llamamos vacío, simple o doble respectivamente, sin contar a los centros inactivos que pueda contener.
2. En una fila con $q$ sitios dobles sean $z_0$ el número de sitios vacíos antes del primero y $z_j$ el número de vacíos después del doble $j$ hasta el siguiente o el final, para $1\le j\le q$. Si $q=0$, $z_0$ cuenta todos los vacíos. Se requiere
$$
 z_j\ge1\quad(1\le j\le q),\qquad
 p_i\le\lfloor z_0/2\rfloor+\sum_{j=1}^{q}\lfloor(z_j-1)/2\rfloor .
 \tag{1}
$$
3. Cuando un sitio es doble en la fila $i$ y $g=a_{i-1}$ está en otro sitio, sea $b$ el menor peso de los dos activos nuevos de ese sitio y $W=w_g$. Para cada activo $x$ de **ese sitio** en la fila $i-1$ pedimos
$$
 w_x\ge b\qquad\text{o}\qquad w_x+1\le W .
 \tag{2}
$$

**Teorema.** Bajo estas condiciones el vector $h$ del dual de la expansión es una O-sucesión pura.

La condición (2) es automática si cada doble se da después de una fila sin activos en ese sitio, o si cada sitio tiene a lo sumo dos centros que figuren alguna vez en los $F_i$. También es automática si cada doble usa un centro de peso mínimo del sitio. No se prescribe un extremo especial del orden de sitios.

## 2. Excesos y bloques

Como en Sitios unitarios los extremos $L,R$ de un sitio indican los excesos de unidades ya escritas respecto de la cantidad de sitios terminados antes y después del sitio. Cada exceso es cero o uno. El primero y el último de la lista total son cero. El sitio aporta $1+R-L$ unidades a la lista de centros anteriores que le corresponden. Usamos los siguientes inventarios.

| Sitio | $LR$ | Bloques con unidades |
|---|---|---|
| Simple | $00,11$ | Una pareja de centro y unidad |
| Doble | $01$ | Dos parejas de centro y unidad |
| Vacío | $00,11$ | Una unidad individual |
| Vacío | $01$ | Una pareja de dos unidades |
| Vacío | $10$ | Ninguno |

Para construir los indicadores, antes del primer doble se pueden usar pares de sitios vacíos en orden, con cambios $01,10$. Tras cada doble se necesita un sitio vacío para cambiar a $10$, y se pueden usar además pares de vacíos $01,10$ antes del siguiente doble o del final. Las demás posiciones conservan el indicador. Eso da precisamente el cupo de (1) y admite cualquier cantidad inferior de parejas ordinarias. Las demás letras de centros son individuales. Por la unicidad de cada recta por el par, los bloques de cada fila representan las masas de sus rayos reales.

## 3. Reglas de preparación

Mantenemos las reglas de [Sitios unitarios, §§3–4](SITIOS_UNITARIOS.md) para los sitios que no son dobles. Para un doble ponemos sus dos parejas en los dos extremos. Si hay una comparación siguiente con el centro entrante en otro sitio, medimos desde la izquierda cuando éste se agrega más a la derecha y desde la derecha en el caso opuesto. En ese sentido, en un doble con algún centro individual dejamos el más pesado de los individuales inmediatamente antes de la pareja final. Esta elección no modifica la posición de las dos parejas.

La llegada a un sitio no doble sigue justificada por la referencia. En efecto, cuando el sitio viejo es $01$, aquella llegada solo usa que su primer bloque sea apto en el sentido de comparación, es decir, que tenga masa uno o al menos dos, y que los bloques de la lista completa sean individuales de peso entre uno y $W$ o parejas de peso al menos dos. El nuevo caso $01$ con dos mixtas tiene ambos extremos de masa al menos dos. Para $01$ con pareja ordinaria se conserva la preparación de la referencia.

Precisamos algunas elecciones internas que serán necesarias al llegar a un doble. En un sitio con al menos dos centros presentes, sea $M_2$ el segundo mayor peso entre ellos incluyendo repeticiones. En $00,11$ se dispone de las siguientes elecciones.

- Con una unidad individual se pone ésta en el extremo de aptitud de la referencia, el izquierdo en $00$ y el derecho en $11$. Los dos centros más pesados ocupan el otro extremo y la posición junto a la unidad.
- Con una mixta, los extremos son la pareja y el más pesado de los centros individuales. Si la pareja mide menos que $M_2$, se la pone al inicio en $00$ y al final en $11$. En efecto una pareja tan pequeña no tenía prohibición en la transición de llegada, porque $M_2$ es a lo sumo la ventana de esa transición. En cualquier otro caso se conserva el extremo de la pareja elegido en la prueba de Sitios unitarios.

Estas elecciones respetan el requisito de aptitud o de alcanzar el máximo de la referencia. Si se usa para la pareja el extremo de aptitud, la pareja misma es apta. En el otro extremo, o bien la pareja alcanza el máximo o bien el centro individual opuesto, de peso mayor que la pareja, es apto. En $10$ ponemos los dos centros más pesados en los extremos si hay al menos dos. En $01$ con pareja ordinaria, cuando hay al menos un centro presente, se deja al más pesado en el extremo opuesto a la pareja.

## 4. Llegada a un doble

Usamos la orientación de Sitios unitarios, §4. Si $g$ se agrega antes del sitio, invertimos las palabras. Los indicadores pasan a $(1-R,1-L)$, lo que conserva $01,10$ e intercambia $00,11$ con sus reglas reflejadas. El comienzo de cada lista del sitio es $C+L$ con una misma constante $C$ para ambas filas. Si la masa de sus centros era $S$, el final antiguo es $A=C+S+1+R$. El final nuevo es $C+S+e+2$, con $e=W$ si $g$ entra en este sitio y cero en otro caso.

Colocamos la pareja del centro más liviano de los dos activos nuevos al final en esta lectura. Si empatan se elige cualquiera. La otra queda al inicio $C$. Cada pareja prohíbe una zona abierta de longitud a lo sumo uno porque cada centro de la fila nueva pesa a lo sumo $W$. Para la primera pareja hay un corte viejo en $C$ o en $C+1$ y todos los bloques viejos pesan al menos uno. Esto descarta cualquier corte prohibido.

Para la última pareja, de masa $b+1$, medimos distancias $u=A-t$ desde el final antiguo hasta cada corte viejo $t$. La zona prohibida se transforma en
$$
 W-1+R-e<u<b+R-e.
 \tag{3}
$$
Si $e=W$, la zona queda en $(-1,0)$ o $(0,1)$, o es vacía. La separación de cortes lo resuelve. Si $e=0$, ambos activos nuevos ya figuraban en la lista vieja, por lo que había al menos dos centros y $b\le M_2$.

**Con $R=0$** la zona es $(W-1,b)$. El sitio antiguo es $00$ o $10$ y las elecciones del §3 garantizan que el último bloque pesa al menos $M_2$. Esto incluye el caso en que el extremo lo ocupa una mixta, pues si medía menos que $M_2$ debió ir al comienzo de $00$.

**Con $R=1$** la zona es $(W,b+1)$. El sitio antiguo es $11$ o $01$. Consideramos el último bloque.

- Si es una unidad individual, el bloque que la precede pesa al menos $M_2$. Las dos primeras distancias positivas son por tanto uno y al menos $b+1$.
- Si es un centro individual, pesa entre $M_2$ y $W$. El siguiente sumando pesa al menos uno. Esto incluye $01$ con pareja ordinaria, pues al ser $g$ exterior se preparó esa pareja al inicio de esta lectura.
- Si es una mixta de centro $x$ con $w_x\ge b$, ya pesa al menos $b+1$. Si $w_x<b$, por (2) su masa es a lo sumo $W$. Además uno de los dos centros nuevos activos estaba como individual en el sitio viejo. En efecto, $x$ no es uno de ellos y hay a lo sumo otro activo viejo. El mayor individual antiguo pesa por tanto al menos $b$.

En el último subcaso queremos que el sumando inmediato anterior a la mixta tenga peso al menos $b$. En $01$ doble se preparó precisamente el mayor individual en esa posición. En $11$ si hay más de un individual y el mayor está en el extremo opuesto, es suficiente la siguiente precisión del §3. Cuando la última mixta mide a lo sumo $W$ y tiene $w_x<b$, los **dos** activos de destino eran individuales en $11$. Conservamos el mayor individual en el extremo opuesto y colocamos el segundo mayor individual al lado de la última mixta. Si solo hay dos centros en todo el sitio, el subcaso es imposible. Las elecciones se hacen conociendo la orientación de la transición siguiente, sin mover extremos ya requeridos. Así las dos primeras distancias positivas son a lo sumo $W$ y al menos $b+1$, respectivamente. No queda corte prohibido.

Las nuevas parejas se pueden ordenar a la vez. Se verifican las zonas frente a toda la lista vieja porque los cortes exteriormente próximos a un borde están separados de él por al menos una unidad. Las sucesivas ventanas, la entrada monocroma y la cuenta por las masas de los rayos reales siguen de Sitios unitarios. $\square$

## 5. Grafos de conflictos con muchos colores

Para un primo $q$ tomemos
$$
 n=2q-1.
$$
Usamos $q$ sitios ocupados, uno por cada elemento $v$ del cuerpo $\mathbb F_q$, y dejamos los últimos $q-1$ libres de centros con futuras adhesiones. En cada sitio del cuerpo colocamos $q$ centros iniciales $(v,y)$ con $y\in\mathbb F_q$. No tienen aristas entre sí.

Tras esos centros se ponen dos tipos de centros nuevos, sin aristas entre los nuevos. Para cada par de valores distintos $y,y'$ de un mismo sitio $v$ se crea un centro nuevo que se conecta precisamente a esos dos centros iniciales. Ordenamos estas filas recorriendo los pares $\{y,y'\}$ y, para cada par, todos los sitios en un mismo orden. Así toda fila doble tiene un sitio vacío posterior y en la fila anterior no había activos en ese sitio. Para cada función afín $f:\mathbb F_q\to\mathbb F_q$ se agrega después un centro nuevo conectado a los $q$ centros $(v,f(v))$. En estas últimas filas no hay dobles. En el ejemplo no se necesitan parejas ordinarias.

Cada centro inicial interviene en $q-1$ de las primeras filas de pares y en $q$ funciones afines, pues al fijar el coeficiente lineal queda determinada la constante que da un valor prescrito en $v$. Su grado es $n$. Los centros nuevos tienen grado dos o $q$. El grafo bipartito se marca con los $n$ puntos de la base sin repetir una marca en aristas incidentes. En efecto, se igualan los tamaños de los lados agregando vértices aislados y se completan los déficits de grado con aristas, admitiendo multiplicidad en esta ampliación. En el multigrafo $n$-regular resultante la desigualdad de Hall se cumple por conteo de grados, por lo que se puede quitar un emparejamiento perfecto y repetir. Se restringen los colores a las aristas originales. Las ternas así obtenidas no repiten pares y definen una geometría simple de rango tres al completar con rectas ordinarias.

Dos centros iniciales de un mismo sitio aparecen juntos en una de las filas de pares. Para dos sitios diferentes se pueden fijar independientemente los valores de una función afín en sus dos puntos. El grafo de conflictos tiene por tanto una clique de $q^2$ vértices. Los demás centros no aparecen en ningún conjunto $F_i$, de modo que el número cromático es exactamente $q^2$. Los pesos de los centros pueden ser todos distintos en el orden indicado y arbitrariamente próximos a $w$ en razón tomando $w$ grande.

El número cromático en estas geometrías es $(n+1)^2/4$. El orden cuadrático es el mayor posible salvo constantes, pues cada centro aparece en a lo sumo $n$ conjuntos $F_i$ de a lo sumo $n$ miembros, dando número cromático a lo sumo $1+n(n-1)$. La separación se refiere al criterio de coloración con el orden dado de los centros.

[Revisión independiente](REVISION_VARIOS_DOBLES.md).
