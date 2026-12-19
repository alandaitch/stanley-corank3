# Revisión de la reinserción por una pared lateral

13 de diciembre de 2026. Otra instancia de Codex, de la misma familia que el autor. Ningún humano revisó este texto.

**Dictamen.** El pegado perpendicular es válido sin cota sobre la masa residual de la recta. Para la orientación y el orden propuestos hay un criterio exacto en la primera parte efectiva del primer piso. En la familia de nueve exteriores de [PIVOTES_NUEVE, §3](PIVOTES_NUEVE.md), una sola tabla sirve para todos los pesos.

## 1. Criterio de inclusión

Borramos centros de $T$ con a lo sumo un rayo no unitario. Tomamos como tamaño uno si todos sus rayos son unitarios. Los ordenamos por tamaño no decreciente. Quedan al menos dos centros de masa total $D$ y los $n$ exteriores de peso común $w$. Se conserva el rango tres. Si no hay centros que reinsertar, alcanza el núcleo. En otro caso sea $s$ el mayor tamaño borrado.

Supongamos que el núcleo admite una pila anidada con eje $z$, filas $r=n-1,\ldots,0$ de espesor $w$ y composiciones de masa $D+rw$. Medimos los cortes en $x$ y la altura en $y$. Escribimos $p_r$ para la primera parte positiva después de omitir los ceros. La pared en $x=0$ tiene altura
$$
 H(z)=D+(n-j)w-p_{n-j},\qquad (j-1)w\le z<jw,\quad 1\le j\le n.
$$
En efecto, en $x=0$ la altura máxima corresponde al menor corte de la composición. La pared es la unión de los rectángulos de anchos $jw$ y alturas indicadas porque la pila está anidada.

Aplicamos [W1](../../avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md) en el eje $x$. La contracción del último centro borrado usa la composición $(sw,w,\ldots,w,D)$ con $n-s$ partes unitarias de masa $w$ entre los extremos. En el plano $(z,y)$, con cortes medidos en $z$, la altura vale
$$
 H_E(z)=D+(n-\max(s,j))w,\qquad (j-1)w\le z<jw.
$$
El corte $nw$ es propio pues $D>0$. La inclusión equivale por tanto a $p_{n-j}\ge (s-j)^+ w$ para todo $j$. En términos de rectángulos, el corte necesario está en $[jw,jw+p_{n-j}]$.

**Basta y hace falta**
$$
 p_{n-1}\ge (s-1)w.
$$
La necesidad se ve en $z=0$. Para $0\le z<sw$ la altura de la contracción es constante y la del núcleo no crece. Para $sw\le z<nw$ la altura de la contracción alcanza incluso antes de restar $p_{n-j}$. Esto incluye $s=1$ y $s=n$. La equivalencia se refiere a esta orientación y a esta composición. También se puede intercambiar $x,y$ en el núcleo para aprovechar la última parte.

Tras la primera reinserción, la nueva pared $x=0$ es la escalera de la contracción recién usada. Para la reinserción siguiente el tamaño del rayo no aumenta y la masa restante de la recta aumenta. Por tanto se mantienen todos los cortes previos y la altura en cada uno no disminuye. W1 aplica en cada paso, con el peso propio del centro, y garantiza cierre, pureza y serie.

## 2. Columnas y nueve exteriores

En una tabla de [COLUMNAS_RAYOS](COLUMNAS_RAYOS.md), (P) obliga a que la primera columna tenga incrementos cero o uno. Si su máximo es $h$, termina en $h$. En particular, $h\ge s-1$ basta. También se ve fila por fila, pues $k_{n-j,1}\ge h-j+1$. Si la columna tiene base cero y su entrada desaparece, en esa fila la cota que se le exige ya es no positiva. La primera parte efectiva sigue existiendo porque quedan dos centros.

En la tabla de nueve exteriores, la primera columna es $B=00001112$, de base $a_B$. El máximo es dos. En las filas ocho y siete las primeras partes son $2w+a_B$ y $w+a_B$. Los centros borrados tienen tamaño a lo sumo tres. Así la tabla sirve para cualquier $a_A,a_B,a_C$ y cualquier peso en los centros borrados. Se mantiene la redistribución de las columnas de base cero porque respeta la serie por el multiconjunto global de partes positivas, las sumas de fila y (P).

El argumento es condicional a la existencia de la pila del núcleo con la parte extrema necesaria. Por sí solo no construye esa pila para toda geometría ni cubre todos los casos de nueve exteriores.

## 3. Control adicional

El [programa](segmentos/control_pared_lateral.py) arma la pila en $z$ y comprueba la pared completa en $x=0$ antes de cada reinserción. Arma el ideal final por traslación en $x$. Reutiliza de [control_pivotes_nueve.py](segmentos/control_pivotes_nueve.py) las incidencias, las entradas de la tabla y las rutinas de control por divisores, maximales y clausuras de subconjuntos de copias.

Pasaron doce ideales, con 50.825 monomios. Seis ensayan la familia de nueve exteriores con y sin ternas borradas y pesos que incluyen $a_A+a_B>3w$. Otros seis usan una primera columna de base cero, con pares $(n,s)$ iguales a $(2,2),(5,2),(6,4),(8,5),(10,9),(11,11)$. En estos últimos se alcanza la igualdad $p_{n-1}=(s-1)w$. El [registro](segmentos/control_pared_lateral.log) se reproduce con `python3 segmentos/control_pared_lateral.py` desde esta carpeta. La prueba es a mano.
