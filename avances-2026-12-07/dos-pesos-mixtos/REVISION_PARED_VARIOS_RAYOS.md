# Revisión independiente de la unión por una pared lateral

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** La unión perpendicular evita toda cota sobre los pesos de la recta. Basta mirar la primera parte del primer piso. Esto vale incluso sin conocer la tabla que originó la pila.

## Probado. Un rayo por pivote

Sea $Q$ de tamaño $n$ y peso común $w$. De la recta completa $T$ retiramos centros con a lo sumo un rayo no unitario cada uno.
Quedan al menos dos centros de masa total $D$. Así se mantiene el rango tres.
Anotamos $s_i$ para el tamaño del único rayo no unitario del centro retirado en el paso $i$, o uno si todos son unitarios.
Borramos en orden de $s_i$ no decreciente. Si hay algún borrado, sea $s$ el máximo.

El núcleo debe tener una realización pura de la serie pedida mediante escaleras anidadas de masas $D+rw$, con $r=n-1,\ldots,0$ y espesor $w$ sobre el eje $z$.
Sea $p_r$ la primera parte positiva del piso $r$ en el eje $x$.
Basta que
$$
  p_{n-1}\ge(s-1)w.
$$
La condición es exacta para la orientación y el orden de partes que siguen.

**Pared inicial.** En $x=0$ el piso $r$ llega hasta altura $H_r=D+rw-p_r$ en $y$, con extremo excluido.
En $z$ ocupa $[(n-1-r)w,(n-r)w)$.
Como las escaleras están anidadas, $H_r$ es no decreciente en $r$.
La pared es la unión en $(z,y)$ de los rectángulos
$$
   [0,(n-r)w)\times[0,H_r).
$$

**Primera reinserción.** Usamos W1 con espesor en $x$. Ordenamos las partes de la contracción en el eje $z$ como $(sw,w,\ldots,w,D)$, con $n-s$ copias de $w$.
La masa es $D+nw$.
La esquina superior derecha del rectángulo de índice $r$ está cubierta si y solo si hay un corte propio en
$$
 [(n-r)w,(n-r)w+p_r].
$$
En efecto, para un corte $L$ necesitamos $(n-r)w\le L$ y $H_r\le D+nw-L$.
Los cortes disponibles son $sw,(s+1)w,\ldots,nw$.
Para $j=n-r\ge s$ sirve el corte $jw$.
Para $1\le j<s$ la condición es $p_{n-j}\ge(s-j)w$.
La monotonía de $H_r$ da $p_{n-j}\ge p_{n-1}-(j-1)w$.
Por eso basta la primera desigualdad, que también es necesaria para $s>1$. Si $s=1$, todas son automáticas.

**Reinserciones siguientes.** La nueva pared $x=0$ es precisamente la escalera de la contracción recién añadida.
Al avanzar en orden inverso de borrado, aumenta la masa restante de $T$ y el conjunto de cortes crece por inclusión.
Por eso cada nueva escalera contiene la anterior.
Aplicamos W1 en cada paso. La serie y la pureza son las pedidas para cualquier peso entero positivo de cada centro.

## Aplicación a una tabla

Si una columna extrema de una tabla que cumple (P) tiene altura máxima $h$, alcanza $h$ en $r=n-1$.
En la primera columna, las diferencias de entradas están en $\{0,1\}$ por (P).
En la última se obtiene lo mismo restando del salto de la fila completa el salto del prefijo anterior.
Podemos reflejar todas las escaleras del núcleo al intercambiar $x,y$.
Por eso basta una columna extrema con $h\ge s-1$, incluso de base cero si $s>1$.
Su parte en $r=n-1$ es al menos $hw$.

En particular, las firmas $2111$ y $2211$ dan $p_{n-1}\ge2w$.
Se admiten los centros sin aumentos, con firma $1$ o con firma $21$.
Las rectas puras de esas firmas permanecen en el núcleo.
Cada centro borrado deja allí su grupo no unitario como recta pura.
Así se justifica el reagrupamiento de sus entradas junto a las de las rectas puras originales.
Hay que respetar las sumas de fila, la condición (P) y el multiconjunto global de partes positivas, como en COLUMNAS_RAYOS, §2.

## Extensión a varias partes largas en un centro

Si la composición de rayos del último centro borrado es $(u_1,\ldots,u_m)$, ponemos $D$ al final como antes.
Para cada bloque $i$ escribimos $c=\sum_{b<i}u_b$.
La prueba anterior pide exactamente
$$
 p_{n-c-1}\ge (u_i-1)w
$$
al comienzo de cada bloque. Las condiciones para el resto de ese bloque se deducen por monotonía de $H_r$.
Esto permite reinsertar otros centros con composiciones que refinan sucesivamente la última en orden inverso de borrado.
En ese orden basta incluso la inclusión de las escaleras de contracción, verificable con (1) de RECTA_PERFILES.
La extensión no afirma que toda familia admita esos órdenes.

## Alcance de la revisión

Esta revisión prueba la unión geométrica y su aplicación a cualquier tabla que satisfaga las hipótesis.
No revisa la exhaustividad de la enumeración de nueve puntos ni certifica por separado sus tablas.
