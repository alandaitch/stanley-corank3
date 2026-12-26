# Revisión de Sitios compartidos por muchos centros

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. Revisión matemática independiente. No hay prueba general.

Leí [Sitios compartidos](SITIOS_COMPARTIDOS.md) y la versión corregida de [Marcas por discrepancia](MARCAS_POR_DISCREPANCIA.md), sin consultar programas de los autores.

## Ronda 1. Asignación y posiciones libres

El número de centros de un sitio no está limitado por su capacidad. Sí lo está el número de centros que en una fila dada se presentan con una unidad adherida. Para una fila $a$ queda por tanto un total de $n-|F_a|$ posiciones ordinarias. Las parejas de dos unidades usan a lo sumo esa cantidad de posiciones porque los rayos por $a$ son disjuntos. El orden de esas parejas no está prescrito y las letras del mismo peso son intercambiables en esa fila.

Al cortar entre dos sitios, las posiciones libres de la izquierda constituyen un prefijo de la lista concatenada. Entre pares de posiciones libres consecutivas y disjuntas, como máximo uno puede tener una posición a cada lado de la frontera. Si ocurre, al escribir la pareja en el segundo sitio solo falta una unidad en la cuenta del lado izquierdo. Esto sigue siendo cierto cuando la pareja cruza muchos sitios consecutivos sin espacio libre.

En concreto, en la frontera tras el sitio $j$ la cuenta real es $\sum_{k\le j} b_k-\delta_j$ con $\delta_j\in\{0,1\}$ y $\delta_0=\delta_m=0$. Un sitio puede llegar a contener $b_j+1$ unidades si recupera la unidad pendiente sin dejar una pendiente nueva. En ese caso empezó con déficit uno. Por monotonía en el sitio, con $C=\sum_{k<j}b_k$, cada corte está en $[C-1,C+b_j]$ en número de unidades. Al invertir, la cuenta de cada frontera es el complemento respecto de $n$. Si $C$ se vuelve a contar desde el nuevo comienzo se obtiene $[C,C+b_j+1]$. Los dos intervalos tienen longitud $b_j+1$.

## Ronda 2. Comparabilidad, inversión y zonas

Para el centro adherido $p$ de un bloque nuevo en el sitio $j$, las cuentas $c,c+1$ a ambos extremos del bloque están en el intervalo correspondiente a ese sitio. En la orientación que no pone a $g$ antes de $p$, todo centro del prefijo de masa $P$ existía en la fila antigua. Si $P'<P$ el corte antiguo omite a uno de ellos y no puede estar en un sitio posterior. Su cuenta es a lo sumo el extremo superior del intervalo, aun si queda en un sitio previo. Si $P'>P$ ya se rebasó la posición de $p$ y la cuenta es al menos el extremo inferior.

Cuando $p=g$, este último caso exige contar algún centro posterior. Su masa es al menos $1+\max b_i$ en unidades normalizadas, pues no es el centro final de peso libre. De ahí la validez también en el caso separado en la revisión de Marcas por discrepancia. Para $P'=P$ la distancia al inicio del bloque es entera y la zona abierta mide a lo sumo uno. Los razonamientos con la orientación inversa no cambian el orden elegido en la construcción. Se usan solo para verificar la condición de un bloque al reflejar la ventana.

Como las capacidades son enteras positivas, el umbral normalizado es al menos dos y domina $b_j+1$ en cada sitio. Los bloques sin adhesión no crean zonas prohibidas y los restantes se tratan por las comparaciones anteriores. La entrada desde la base continúa siendo arbitraria entre palabras de unidades y parejas.

## Ronda 3. Coloración y cota con holgura

La coloración es la del grafo que completa cada $F_a$ en una clique. Cada centro aparece en a lo sumo $d$ de estas filas, con a lo sumo $h-1$ otros centros por aparición. Los solapamientos solo pueden disminuir el grado frente a $d(h-1)$. Una coloración propia por $n$ colores da capacidades uno, incluso si quedan colores sin usar.

Con $h\ge1$ se tiene $d\ge1$. Si $n<b$ el sitio único de capacidad $n$ es válido sin argumento probabilístico y $1+n\le2b$. Para $n\ge b$, el resto es a lo sumo $b-1$, así que todas las capacidades están entre $b$ y $2b-1$, incluida la última si hay un solo sitio. Las probabilidades $b_j/n$ son positivas y suman uno. Para una fila de tamaño $k$, el recuento en el sitio $j$ es binomial de media $\mu=kb_j/n\le(1-\epsilon)b_j$. Con $\mu>0$, la elección de $\lambda$ da exponente $b_j(u+\log(1-u))$ con $u=1-\mu/b_j\ge\epsilon$. Es a lo sumo $-b_j\epsilon^2/2$ porque la derivada de $u+\log(1-u)+u^2/2$ es $-u^2/(1-u)$. Se acota la probabilidad de llegar al límite, lo que también cubre la de excederlo. Las filas vacías no pueden fallar.

Hay a lo sumo $n$ sitios. La unión de sus fallas en una misma fila tiene probabilidad a lo sumo $n\exp(-\epsilon^2b/2)\le1/(4(D+1))$. No se necesita independencia entre sitios de una fila. El suceso entero depende solo de las asignaciones de $F_a$, por lo que tiene a lo sumo $h(d-1)$ vecinos y es conjuntamente independiente de los demás. La inducción del lema local de la nota anterior es aplicable. Por último $D\le n(n-1)$, el redondeo agrega menos de una unidad y $1+\max b_j\le2b$. Se deduce el orden indicado con constante absoluta.

**Dictamen favorable.** No encontré objeciones pendientes.
