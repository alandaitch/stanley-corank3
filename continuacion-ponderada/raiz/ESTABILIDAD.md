# Un peso libre sobre una configuración exterior fija

Usamos $Q,P,W,N(a)$ y $T$ como en MARCAS.md, con $Q$ de rango tres.
Sean $C$ y $B$ las cantidades de bases de $P$ y $Q$, respectivamente.
Pongamos
$$ L=\max\{W,3C,\lceil 3B/W\rceil\},\qquad A_*=5L+1.$$

**Teorema.** Si algún $a\ge A_*$ admite un certificado puro, también lo admite cada $a'\ge3L-W$.
En particular, toda la familia tiene certificado si lo tienen $1,\ldots,A_*$.
La decisión requiere sólo búsquedas finitas sobre ese intervalo.

**Prueba.** Sea $I$ un certificado para $a\ge A_*$.
Tiene a lo sumo tres variables, por el coeficiente de grado uno.
Todos sus maximales tienen grado $W+a-3$, como muestra la fórmula por rectas.
Cada maximal determina una caja de lados enteros positivos.
Cada lado es el exponente correspondiente más uno.
Las tres longitudes suman $W+a$.
La identidad por borrado da $|I|=aC+B$, evaluando en uno.
En efecto, el valor en uno del polinomio cuenta las bases.

En una caja designemos sus tres lados $u\ge v\ge w$.
Por el volumen, $uvw\le aC+B$ y $u\ge(W+a)/3$.
Por tanto
$$v w\le 3(aC+B)/(a+W)\le L.$$
La última comparación usa $3C\le L$ y $3B\le LW$.
Los dos lados cortos miden hasta $L$.
El largo es único, pues $a+W>3L$.
Orientemos cada caja según ese lado largo.

Reemplacemos $a$ por cualquier $a'\ge3L-W$.
Conservemos ambos lados cortos y cambiemos el largo a $a'+W-v-w$.
El nuevo lado largo mide al menos $L$.
Así, el núcleo de la unión dentro de $[0,L)^3$ permanece fijo.
Todas las cajas nuevas tienen sus maximales en grado $W+a'-3$.
Su unión sigue siendo pura.

Afuera del núcleo, cada monomio tiene una sola coordenada de exponente $\ge L$.
Las colas de los tres ejes son disjuntas.
Fijemos un eje y exponentes transversales $s,t$ cubiertos por alguna caja de esa orientación.
Sea $m$ el mínimo de $v+w$ entre esas cajas.
La longitud longitudinal máxima allí es $a'+W-m$.
La contribución de esa cola, multiplicada por $1-y$, vale
$$y^{s+t+L}-y^{a'+W+s+t-m}.$$
Una cola vacía también satisface esa identidad.

Sumando sobre ejes y fibras obtenemos
$$(1-y)H_{I(a')}=D(y)-y^{a'}F(y).$$
Aquí $D$ suma el núcleo multiplicado por $1-y$ y los términos iniciales.
Tiene grado hasta $3L-2$.
El polinomio de Laurent $F$ suma los monomios $y^{W+s+t-m}$.
Sus exponentes pertenecen a $[W-2L,W-2]$.
En efecto, $s+t\le m-2$ para una caja que alcanza el mínimo.
Tanto $D$ como $F$ son independientes de $a'$.

En $a'=a$, la identidad matroidal da $D-H_P=y^a(F-T)$.
La izquierda tiene grado hasta $3L-2$.
$T=H_P-(1-y)H_Q$ tiene grados entre cero y $W-2$ cuando es no nulo.
Como $L\ge W$, el primer grado posible derecho es $a+W-2L>3L-2$.
Así $D=H_P$ y $F=T$ coeficiente por coeficiente.
Sustituir cualquier $a'\ge3L-W$ da el polinomio requerido.
Cada búsqueda finita enumera subconjuntos del grado maximal en tres variables. $\square$

Para $Q$ de rango dos, $N(a)$ es suma directa con una clase de rango uno.
El producto de su escalera por una columna de longitud $a$ resuelve todos los pesos.
El teorema no asegura que el valor ancla tenga certificado en cada exterior.
