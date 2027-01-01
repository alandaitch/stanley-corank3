# Dos y tres proyecciones para una unión de rayos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Base y alcance

En un plano proyectivo de orden $q\ge3$ fije un punto $o$.
Elija $b$ rectas por $o$, con $2\le b\le q$.
Conserve los puntos de su unión excepto $o$.
Se obtienen $b$ rayos de $q$ puntos cada uno, en total $m=bq$ puntos.
Use pesos uno.

Escriba $P(q,b)$ para la escalera de $q$ partes iguales a $b$.
En coordenadas positivas de celdas, esto es, sumando uno a cada exponente, su condición es
$$
                   b\lceil u/b\rceil+v\le m.                          \tag{1}
$$
Es simétrica en $u,v$.
Si $p$ está fuera de la base y $p\ne o$, sus rectas distintas de $po$ cortan cada una de las $b$ elegidas en un punto distinto de $o$.
Así $P(q,b)$ es la escalera requerida por la contracción en cualquier punto de ese tipo.

**Teorema candidato a mano.**
Para la base existe un certificado puro en tres variables con sus proyecciones en $xz$ y $xy$ contenidas en $P(q,b)$.
Si $b$ divide a $q-1$, se pueden conseguir simultáneamente las tres proyecciones en $P(q,b)$.

La construcción extiende la idea de los intervalos verticales de [Base de dos rectas](BASE_DE_DOS_RECTAS.md).
En el caso $b=q-1$, aquella nota da dos proyecciones en $P(q,b)$ y una en $P(b,q)$.
Aquí las tres proyecciones pedidas son iguales.
Para $q=19,b=6$ se obtiene la base de la cuarta capa de [Pelado en tres ejes](PELADO_TRES_EJES.md) si se dejan unitarios los pesos de esa capa.
Falta resolver cómo agregar las capas anteriores.

## 2. Reparto de las alturas

Las rectas de la restricción son las $b$ elegidas de longitud $q$ y las $q^2$ rectas que no pasan por $o$, de longitud $b$.
Todas estas rectas conservan al menos dos puntos.
La restricción tiene rango tres.

Use el tablero de coordenadas positivas
$$
                  E_m=\{(x,z):x,z\ge1,\ x+z\le m\}.
$$
Cada columna se parte en intervalos verticales.
Un intervalo con extremo superior $(x,z)$ tiene etiqueta $x+z$.
Exija etiquetas débilmente crecientes hacia arriba y a la derecha.
Cada extremo con etiqueta menor que $m$ da el sitio de anchuras
$$
                           (x,m-x-z,z).
$$
Los máximos buscados se obtienen restando uno a cada coordenada.
Por [Base de dos rectas](BASE_DE_DOS_RECTAS.md), §2, o la verificación directa de su [revisión](REVISION_BASE_DE_DOS_RECTAS.md), §2, basta que cada recta de longitud $l$ aporte una copia de cada altura de uno a $l-1$.
En esta base se piden $b$ copias de cada altura de uno a $q-1$ y otras $q^2$ copias de cada altura de uno a $b-1$.

Agrupe las columnas en $q$ bloques de anchura $b$.
Dentro de un bloque use la posición $u=1,\ldots,b$.
Numere los bloques con $k=q-1,q-2,\ldots,0$ de izquierda a derecha.
La abscisa y la altura de la columna son
$$
                    x=(q-1-k)b+u,\qquad m-x=kb+(b-u).
$$
Reserve arriba un intervalo de altura $b-u$ cuando esta es positiva.
Su etiqueta es $m$ y no da sitio.
Estas reservas forman $q$ copias diagonales de $E_b$ y aportan $q$ copias de cada altura de uno a $b-1$.

Queda en cada bloque un rectángulo de anchura $b$ y altura $kb$.
Si $k=0$ no hay nada más que hacer.
En cada bloque $k\ge1$ produciremos las siguientes alturas.

- Una altura $k$ por columna.
- Además $2k$ copias de cada altura de uno a $b-1$ en el conjunto de sus $b$ columnas.

La primera cuenta da las $b$ copias pedidas para las longitudes $q$.
La segunda suma $q(q-1)$ copias, que con las reservas dan las $q^2$ restantes.
Todo sitio queda en la proyección $xz$ de (1) porque $z\le kb$.

## 3. Regla para dos proyecciones

En una columna de posición $u$ llame período a dos intervalos sucesivos de alturas
$$
                            b-u,\quad u-1,
$$
omitiendo el que valga cero.
La altura del período es $b-1$.
En las $b$ columnas de un período completo aparecen dos veces las alturas de uno a $b-1$.

Use $k$ períodos y un intervalo adicional de altura $k$ en cada columna.
Si $k\ge b-1$, ponga el adicional al comienzo desde abajo.
Si $k<b-1$, póngalo justo después del primer período.
Esto da el reparto del §2.
El primer extremo de la columna tiene altura al menos $b-u$, tanto si empieza con el adicional como si empieza con el período.
En todo sitio resulta
$$
                 z\ge b\lceil x/b\rceil-x=b-u,
$$
que equivale a la proyección pedida en $xy$.

**Monotonía.**
Basta que cada extremo de altura $v$ en una columna derecha tenga en la anterior un extremo a altura $v$ o $v+1$.
La etiqueta de la celda vecina de la izquierda queda entonces a lo sumo en la etiqueta de la derecha.
En las reservas diagonales, de etiqueta $m$, la condición es automática.
Al subir en una columna siempre hay monotonía.

Dentro del bloque coinciden los bordes de los períodos y los del intervalo adicional.
El corte interior de un período desciende una unidad al aumentar $u$.
En la primera columna, el extremo superior del período cumple la función de ese corte para su vecina.
Esto verifica la regla.

Al pasar del bloque $k$ al bloque $k-1$ con $k\ge2$, los períodos de la última columna y de la primera siguiente no tienen corte interior.
Si ambos bloques comienzan con el adicional, los extremos correspondientes descienden una unidad.
Si ambos comienzan con un período, el primer extremo se mantiene y los posteriores descienden una unidad.
En el paso excepcional $k=b-1$ a $k-1=b-2\ge1$, el primer extremo sigue en $b-1$ y el siguiente desciende de $2(b-1)$ a $2(b-1)-1$.
Los posteriores también descienden una unidad.
Esto termina la prueba de las dos proyecciones.

## 4. Una modificación en el primer bloque

Suponga $b\mid q-1$.
Solo se cambia el primer bloque $k=q-1$.
Para conseguir la proyección adicional en $yz$ queremos
$$
                         x\ge b\lceil z/b\rceil-z.                    \tag{2}
$$
Si $x\ge b$ la desigualdad es automática, así que basta tratar ese primer bloque.

En cada columna mantenga abajo la altura $k$.
Como $b$ divide a $k$, este extremo cumple (2).
En el resto del bloque, de altura $k(b-1)$, repita $k/b$ veces un rectángulo de anchura $b$ y altura $D=b(b-1)$.
En cada repetición mida las alturas desde su borde inferior, múltiplo de $b$.

En la columna $u$ de ese rectángulo use como extremos los valores distintos de cero de esta lista, sin repeticiones y en orden creciente.
$$
 D,\qquad tb-u,\qquad
 c_{t,u}=\begin{cases}
              t(b-1) & t<u,\\
              tb     & t\ge u,
          \end{cases}
               \qquad 1\le t\le b-1.                                \tag{3}
$$
Los valores $tb-u$ están a distancia a lo sumo $u$ del siguiente múltiplo de $b$, admitiendo distancia cero.
Los valores $c_{t,u}$ están a distancia cero o $t<u$.
Así (2) se cumple, ya que aquí $x=u$.
La proyección en $xy$ se mantiene por el primer intervalo de altura $k$.

**Monotonía.**
Los valores diagonales $tb-u$ descienden una unidad.
Cada $c_{t,u}$ se mantiene salvo en el paso de $u=t$ a $u=t+1$.
Entonces el nuevo extremo $t(b-1)$ ya figuraba en la columna anterior como $tb-u$.
También se conserva el extremo $D$.
En la última columna $u=b$ aparecen todos los múltiplos de $b-1$ hasta $D$.
Por tanto contiene todos los extremos de la última columna original del §3.
Esto basta para el contacto con el bloque siguiente.

**Recuento en un rectángulo de altura $D$.**
Llamemos pareja de índice $r$ a dos alturas $r,b-r$ sin exigir que estén juntas.
En la columna $u<b$ aparecen una pareja de cada índice $1,\ldots,u-1$ y $b-u$ parejas de índice $u$.
Para verlo, las alturas inicial y final son $b-u$ y $u$.
Entre dos diagonales sucesivas $tb-u$ y $(t+1)b-u$ se intercala $c_{t,u}$.
Si $t<u$, el intervalo de longitud $b$ se divide en $u-t$ y $b-u+t$.
Para $u\le t\le b-2$ se divide en $u$ y $b-u$.
Estas son todas las alturas.
En la columna $u=b$ las diagonales van de cero a $(b-2)b$.
Añada el extremo $D$.
Los $b-1$ intervalos de longitud $b$ se dividen por los $t(b-1)$ en parejas de índices $b-t$, para $1\le t\le b-1$.

Por tanto el índice $r$ aparece $b-r$ veces en la columna $r$ y una vez en cada columna posterior.
Hay $2(b-r)$ parejas de ese índice.
Una altura $j$ aparece en las parejas de índices $j,b-j$, en total $2(b-j)+2j=2b$ veces.
Si ambos índices coinciden, cada pareja aporta dos copias y la misma fórmula se mantiene.
Las $k/b$ repeticiones producen $2k$ copias, como se requería.
Queda probado el teorema.

## 5. Control

El [programa](control_base_de_rayos.py) produjo el [registro](base_de_rayos.log).
Ejecute con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_base_de_rayos.py
~~~

Se probaron los parámetros enteros $3\le q\le25,\ 2\le b\le q$ para las dos proyecciones, y también los casos $b\mid q-1$ para las tres.
Se cuentan las identidades numéricas aunque no exista plano de alguno de esos órdenes.
En los 359 casos se comprobaron los extremos en contacto, el reparto de alturas y las proyecciones.
En los 83 casos con $q\le12$ y también para $q=19,b=6$ se reconstruyó el cierre por divisores y se verificó el numerador.
Al sumar sobre las rectas el numerador es
$$
 1-bt^{m-q}-q^2t^{m-b}+mq\,t^{m-1}-h\,t^m,
$$
donde $h$ es la cantidad de sitios obtenidos.
En el caso de tres proyecciones con $q=19,b=6$ resultaron 1800 sitios y 227430 celdas.
Los controles no intervienen en la demostración.
