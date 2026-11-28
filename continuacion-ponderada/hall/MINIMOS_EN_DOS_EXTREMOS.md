# Pesos exteriores arbitrarios con al menos tantos mínimos como exteriores

Sean $l$ las clases de peso mínimo común $b$.
Las restantes $h$ clases tienen pesos independientes mayores que $b$, con $l\ge h$.
Supongamos que cada recta no ordinaria tiene tres clases y toca algún mínimo.
Sea $t_0$ la cantidad de triples enteramente mínimas.
Entonces el dual ponderado admite un ideal puro si
$$t_0\le\left\lfloor(l-h-1)^2/4\right\rfloor.$$
En particular, $t_0=0$ siempre sirve. Pueden coexistir todos los tipos de pares exteriores.

## Orden y asignación de celdas

Llamemos exterior a una clase fuera del conjunto mínimo.
Sea $G$ el grafo exterior cuyas aristas corresponden a triples con un mínimo.
La unicidad de cada pareja exterior hace simple a $G$.
Sea $t_u$ el número de triples que contienen $u$ y dos mínimos.
Contando las parejas entre $u$ y un mínimo resulta
$$2t_u+\deg_G(u)\le l.$$

Dividamos los exteriores en dos partes de tamaños $\lceil h/2\rceil,\lfloor h/2\rfloor$.
Inyectemos cada exterior $u$ en un testigo mínimo distinto $h_u$.
Primero vienen los exteriores izquierdos, emparejados como $(u,h_u)$.
Después vienen los $k=l-h$ mínimos sobrantes.
Por último vienen los exteriores derechos, emparejados como $(h_v,v)$.
La profundidad de un exterior cuenta sus parejas desde su extremo del orden, empezando en uno.

Para cada arista exterior borraremos la celda con ambos extremos como clases exteriores.
Para cada exterior $u$ necesitamos además $t_u$ celdas con otro extremo mínimo.
Si $u$ es izquierdo, elegiremos mínimos estrictamente posteriores a $h_u$.
Si $u$ es derecho, elegiremos mínimos estrictamente anteriores a $h_u$.
Existen $l-\operatorname{prof}(u)$ candidatos antes de las siguientes prohibiciones.

Orientemos las aristas cruzadas de $G$, entre ambos lados, equilibrando entradas y salidas.
Tal orientación siempre existe. Unamos cada vértice impar con un vértice auxiliar.
Orientemos cada componente siguiendo un recorrido euleriano y borremos las aristas auxiliares.
La diferencia entre entradas y salidas vale como máximo uno en cada vértice.
Para cada arco $u\to v$, prohibamos que $v$ utilice el mínimo $h_u$.
Así $v$ pierde a lo sumo $\lceil\deg_{cr}(v)/2\rceil$ candidatos.

Si $l=2m$, toda profundidad es a lo sumo $m$.
Cada exterior dispone de al menos $m-\lceil\deg_{cr}(u)/2\rceil$ mínimos permitidos.
La cota geométrica de $t_u$ asegura que son suficientes.
Si $l=2m+1$, las profundidades de hasta $m$ permiten al menos
$m+1-\lceil\deg_{cr}(u)/2\rceil\ge m-\lfloor\deg_G(u)/2\rfloor$.
Puede existir un solo exterior de profundidad $m+1$, cuando $h=l$.
Invirtamos toda la orientación si necesitara más de $\lfloor\deg_{cr}(u)/2\rfloor$ prohibiciones.
La orientación sigue equilibrada. Ese exterior también dispone de suficientes candidatos.
Elijamos los $t_u$ mínimos permitidos independientemente para cada exterior.

Los $k$ mínimos centrales son consecutivos.
Dentro de ese bloque habilitemos las celdas de fila local par, numeradas desde cero.
Sus extremos deben tener al menos una posición intermedia.
Existen $\lfloor(k-1)^2/4\rfloor$ tales celdas, incluyendo los casos $k=0,1$.
En efecto, para $k=2m$ hay $m(m-1)$ y para $k=2m+1$ hay $m^2$.
Borremos $t_0$ de estas celdas.

## Pérdidas exactas

Cada celda borrada tiene pérdida de altura al menos $b$.
Cada acortamiento significativo excluye una clase de ese peso o mayor.
Comprobemos que existe siempre un acortamiento de coste exactamente $b$ con celda conservada.
Interpretamos un intervalo vacío como altura cero.

- En una celda exterior-mínimo, retiramos su testigo $h_u$ de la primera o última posición interior.
  El nuevo par de extremos consta de dos mínimos.
  Uno es $h_u$, situado fuera del bloque central. Esa celda quedó conservada.
- Para una arista entre dos exteriores izquierdos, retiramos el testigo del extremo izquierdo.
  Llegamos a una celda con extremo inicial mínimo y exterior final izquierdo.
  Nuestros exteriores izquierdos sólo pueden iniciar una celda exterior-mínimo.
  Por tanto el nuevo par quedó conservado. El caso de dos derechos es simétrico.
- Para una arista cruzada $u\to v$, retiramos el testigo $h_u$ desde el lado de $u$.
  El vecino resultante tiene extremos $h_u,v$.
  La prohibición asociada al arco garantiza que esa celda está conservada.
- En una celda de mínimos centrales, retiramos la primera clase interior.
  La nueva fila es impar y quedó conservada.

Por [la fórmula de las columnas](PRIVADAS.md), cada celda contribuye la caja de sus tres pesos.
Para aristas exteriores se usan ambos extremos y el peso mínimo.
Para las demás se usan un peso exterior y dos mínimos, o tres mínimos.
Las celdas son distintas por construcción.
La [identidad de relajación](../geometry/RELAJACION.md) identifica la suma de pérdidas con la exigida.
Todos los ápices conservados alcanzan el grado total. El rango tres asegura un ideal no vacío. ∎

minimos_dos_extremos.py controla los monomios, las alturas y el polinomio geométrico.
Incluye las dos paridades y el borde $l=h$ impar.

**Consecuencia cuantitativa.** Las parejas entre mínimos dan $t_0\le\lfloor l(l-1)/6\rfloor$.
Siempre que esta cota no supere $\lfloor(l-h-1)^2/4\rfloor$, toda triple mínima es admisible.
