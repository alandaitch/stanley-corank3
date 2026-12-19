# Una recta con pesos arbitrarios y hasta tres excepciones exteriores

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

Sea M una recta de un matroide simple de rango tres. Fuera de M hay k puntos ordinarios de peso w y un conjunto A de puntos excepcionales de pesos arbitrarios. Sobre M hay m puntos ordinarios de peso w y un conjunto V de puntos de pesos arbitrarios. Todos los pesos son enteros positivos. No hay hipótesis de posición general en los ordinarios.

Para cada $v\in V$, sea $h_v$ el máximo de cero y de $g-1$ sobre los rayos de v distintos de M. Aquí g cuenta **sólo los ordinarios fuera de M** en el rayo. Ponemos $S=\sum_{v\in V}h_v$.

**Teorema.** En los casos siguientes vale Stanley.

1. Si $|A|\le2$, basta $m\ge\max(2k+1,S+k-1)$.
2. Si A consta de tres puntos no colineales, basta $m\ge 3k+S+2$.

Para $k=0$ basta que M sea una recta, sin condiciones de multiplicidad. En ambas afirmaciones se admite cualquier cantidad de pesos distintos en M. Siempre $S\le k\sqrt{|V|}$, por Cauchy y $\sum_v h_v(h_v+1)\le k(k-1)$ contando pares exteriores en los rayos elegidos. En particular, con una cantidad fija de excepciones sobre M, se obtiene una cota lineal explícita en k. Esto cubre todo par de pesos excepcionales cuando la longitud de M domina al tamaño de su complemento.

Usamos el [pegado por caras](CUBO.md) y las [torres MT](../../avances-2026-11-29/algoritmo-t/TEOREMA_MT.md). Es Stanley en tres ejes. Las filas del núcleo pueden ser virtuales.

## 1. Una pila del núcleo

Sea Q el núcleo que se obtiene al quitar A. Escribí W para su masa. Si $k=0$, basta el resultado de [hasta cinco exteriores](../RESULTADO.md) aplicado a M. Suponemos $k\ge1$. La pila que construiremos tiene k pisos de espesor w y masa $W-sw$ en el piso s. En los cálculos de ocupación contamos en unidades de w, dejando aparte la masa propia de cada v.

En cada piso s se coloca una torre por v de masa $a_v+w j_s(v)$, con $j_s(v)$ la torre no creciente de MT. En particular $j_s(v)\le h_v$. Para las rectas de Q que no pasan por V y son distintas de M, escribimos $\ell$ para su cantidad de puntos. Son las remanentes. Una remanente de longitud al menos tres contiene por lo menos $\ell-1$ puntos fuera de M.

Para una sublista cualquiera de las remanentes, sean
$$E_i=\sum(\ell-1-i)^+,\qquad D=2E_1+\sum_{i\ge2}E_i.$$
Un sumando de D es $\binom\ell2-1\le2\binom{\ell-1}2$. Por disjunción de pares exteriores,
$$D\le k(k-1).$$
Para cada entero $t\ge0$ tomamos como cadena los términos positivos de
$$c_i(t)=\min\{k,(E_i-tk)^+\},\qquad i\ge1.$$
Se omiten las cadenas vacías. La suma por nivel es $E_i$. Como los $E_i$ positivos decrecen estrictamente, los únicos empates son en k. En el piso s, cada nivel i aporta $\lfloor(E_i+k-s)/k\rfloor$ etiquetas que alcanzan s, con el primero contado dos veces. Si J es el último nivel positivo, $J\le k-1$. Por tanto la ocupación total satisface
$$T(s)\le \left\lfloor D/k\right\rfloor + k-s\le k-1+k-s.\tag{1}$$
En efecto, para $J>0$ se redondea hacia abajo la suma de los $J+1\le k$ cocientes. Para $J=0$ no se usa ninguna cadena.

Si $|A|\le2$, tomamos todas las remanentes en (1). Tenemos
$$\sum_v j_s(v)+T(s)\le S+k-1+k-s\le m+k-s.$$
Completamos con arena de ancho w. Si hay una sola torre, queda masa ordinaria positiva porque $m\ge2k+1$ y $h_v\le k-1$. Si no hay torres, cada ladrillo mide a lo sumo kw y la masa del piso supera kw. Con dos o más torres hay automáticamente dos partes.

Así se aplican las transiciones y el balance de MT, con el [cambio de escala](MT_DENSO.md#1-el-fondo-común-en-el-criterio-mt). Cuando V es vacío es la misma prueba sin sumandos de torres, o bien la construcción por cadenas de [D′, sección 4](../../continuacion-2026-11-27/informe.md). Se obtiene el ideal puro G de Q. Este argumento también admite sustituir $S+k-1$ por $S+\lfloor D/k\rfloor$ usando el valor de D de todas las remanentes.

## 2. Hasta dos paredes

Ordenamos los dos puntos de A, si existen, como p y q. La pila usa el eje z. La pared de p va en $y,z$ y la de q en $x,z$. Para una composición de masa W con cortes l medidos sobre z, el rectángulo correspondiente en la pared de p es
$$z<l,\qquad y<W-l.$$
La proyección del piso s sobre ese plano satisface $z<sw$ e $y<W-sw$ o una cota mejor. Basta que la pared tenga el corte $sw$.

Para cada punto de A, las rectas que pasan por él y contienen un punto ordinario de M son distintas. Como máximo k de ellas contienen además un ordinario exterior. Descontando también la recta pq, quedan al menos $m-k-1\ge k$ clases individuales de masa w. Las ponemos primero. La clase de pq, cuando tiene masa positiva en Q, va última. Los cortes $sw$, $1\le s\le k$, son propios porque quedan otros puntos de M. Esto da las dos inclusiones y las aristas exigidas por el pegado. Con un solo punto excepcional se usa una sola pared. Con A vacío ya se obtuvo G.

## 3. Tres paredes. Preparar el primer piso

Ahora $A=\{p,q,r\}$ es independiente. Reservamos el eje z para r. La proyección de G sobre $x,y$ es su primer piso. Para que esté dentro de la pared de r vamos a cambiar algunas cadenas.

Las clases de la contracción por r en Q se reparten así.

* Cada $v\in V$ da una clase de masa $a_v+t_vw$, donde $t_v$ es el número de ordinarios exteriores en rv. Si $t_v>0$, vale $h_v\ge t_v-1$.
* Hay clases puramente ordinarias de tamaño $g\ge2$. Cada una determina en Q una remanente de tamaño g. Separamos esas rectas de la lista del apartado 1.
* Las otras clases son unidades de masa w.

Usamos (1) sobre la lista restante. Por cada clase separada con $g\ge3$, agregamos una cadena individual de etiquetas $g-2,g-3,\ldots,1$. Su ladrillo inicial mide $g-1$ y en el piso s mide $g-s$ mientras ese valor sea al menos dos. Para $g=2$ no hay demanda. Estas cadenas dan exactamente las contribuciones retiradas de $E_i$ y tienen etiquetas menores que k, porque $g\le k+1$.

Las clases separadas usan al menos $g-1$ ordinarios exteriores y hay a lo sumo k de ellas. Se sigue que
$$\sum_{g\ge2} g+\sum_v t_v\le 2k.\tag{2}$$
En cualquier piso alcanza la masa para todos los ladrillos y torres. Aun cobrando g por cada clase separada y $h_v$ por cada torre, el costo en unidades, aparte de los $a_v$, está acotado por $2k+S+k-1+k-s$ por (1). Es menor que $m+k-s$. Hay arena de sobra y al menos dos partes. Así MT da G con las mismas transiciones. Elegimos a continuación el orden inicial de las piezas, que la construcción deja libre.

En el piso uno llamamos $\pi$ a la composición de masa $W-w$. Sus cortes l dan los rectángulos $x<l,\ y<W-w-l$. En la pared de r usamos la composición de masa W de sus clases, con rectángulos $x<L,\ y<W-L$ para sus cortes L. Queremos, para cada l, un corte L en $[l,l+w]$.

Construimos trozos correspondientes de ambas composiciones. Los siguientes trozos tienen **igual masa** arriba y abajo.

* Para la clase de v, en $\pi$ ponemos su torre inicial $a_v+h_vw$. Si $t_v=h_v+1$ añadimos una unidad de arena de ancho w en $\pi$, junto a la torre. Si $t_v\le h_v$, agregamos $h_v-t_v$ clases unitarias al lado de la clase de v en la pared.
* Para una clase ordinaria separada de tamaño g usamos en $\pi$ su ladrillo de tamaño $g-1$ y una unidad de arena. Para $g=2$ son dos unidades. En la pared se usa la clase de masa gw.
* Si la clase sobre rp o rq es una sola unidad ordinaria, destinamos una unidad en ambas composiciones para esa clase.

Colocamos el trozo de rp primero y el de rq último cuando existen. En esos trozos la clase de la pared y la torre o ladrillo de $\pi$ van contra el extremo correspondiente. Los demás trozos se ponen, por ejemplo, a la izquierda del centro, con la torre o ladrillo antes de la arena. Así, en la mitad izquierda, cada corte de $\pi$ en un trozo se atestigua por el final de ese trozo en la pared, con exceso cero o w. En la derecha sirve la misma regla reflejada, midiendo desde la derecha. Si un trozo consta de una torre sola en $\pi$, sólo se pide su borde.

En el centro de $\pi$ van los ladrillos de (1) y las unidades sobrantes. En el centro de la pared van todas las clases unitarias restantes, de masa total igual a la del centro de $\pi$ más w. Los cortes centrales de $\pi$ coinciden con cortes de la pared o, en su borde, distan a lo sumo w del corte correspondiente. En efecto los dos centros se llenan con múltiplos de w y el de la pared tiene todos los cortes de esa progresión.

Para verificar que alcanza la arena, los trozos emparejados usan, aparte de los $a_v$, a lo sumo $S+2k+2$ unidades por (2) y $\max(t_v,h_v)\le t_v+h_v$. Los ladrillos restantes usan a lo sumo $2k-2$ si se aplica (1) con $s=1$. La masa disponible es $m+k-1\ge S+4k+1$. Por tanto el centro de $\pi$ tiene masa positiva. En la pared también alcanza por igualdad de masas de los trozos y por la unidad extra. Todos los testigos requeridos son propios. Esto prueba la inclusión del piso uno en la pared de r.

## 4. Las dos paredes laterales

En la pared de p, medimos los cortes en z. Ponemos primero la clase de pr cuando existe, después por lo menos k clases unitarias de masa w, y al final la clase de pq si existe. Hay al menos $m-k-2\ge k$ unidades disponibles una vez excluidas las dos clases extremas y quedan otras clases para que los cortes pedidos sean propios. Procedemos igual en la pared de q con qr y qp.

Sea d la masa de Q sobre pr y sea $\mu_s$ la primera parte del piso s de G. En ese piso la proyección sobre $y,z$ tiene
$$z<sw,\qquad y<W-sw-\mu_s.$$
El menor corte L de la pared de p con $L\ge sw$ sirve si $L-sw\le\mu_s$. Cuando $d=0$ se toma $L=sw$.

Si $d=gw$ proviene de una clase puramente ordinaria, para $s\ge g$ hay corte exacto en $sw$. Para $s<g$, usamos $L=gw$. El ladrillo inicial del extremo izquierdo sigue allí mientras $g-s\ge2$, con masa $(g-s)w$. Cuando $g-s=1$ la unidad que deja al perder su último nivel sigue en ese extremo. Esto último se debe a que la regla de MT sustituye el ladrillo de dos unidades por dos arenas y borra, a lo sumo, la última de ellas. Para $g=2$ el primer piso ya empezaba por una unidad. Por tanto $\mu_s\ge(g-s)w$ cuando se necesita.

Si $d=a_v+t_vw$, la torre de v permanece primera. Para $s\le t_v$ se tiene $j_s(v)\ge t_v-s$: el rayo de tamaño $t_v$ por sí solo aporta al menos s en $z_{t_v-s}$ cuando $t_v>s$. Entonces $\mu_s\ge d-sw$. Para $sw>d$, el primer corte suficiente es d más un múltiplo de w. El exceso es el resto de $a_v$ módulo w, menor o igual a $a_v\le\mu_s$. Para $sw\le d$ y $s>t_v$, basta también $\mu_s\ge a_v$. Esto incluye pesos menores que w.

La última parte y la pared de q cumplen la misma comparación. La torre o el ladrillo de la derecha permanece al final mientras vive, pues cuando pierde es el último afectado y no deja arena detrás. Al morir deja una unidad en ese extremo. Si ningún ítem pierde, se borra arena sin tocar los ítems vivos. Así pasan ambas proyecciones. Las clases de cada recta entre dos vértices ocupan los dos extremos requeridos siempre que su masa sea positiva. Los tres intervalos del [pegado cúbico](CUBO.md) tienen por tanto las secciones exigidas. Esto demuestra el teorema. $\square$
