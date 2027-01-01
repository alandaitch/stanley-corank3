# Todos los tipos de ternas con una cantidad fija de clases grandes

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

**Teorema.** Para cada entero $r\ge1$ existe $M(r)$ con esta propiedad. Sea $N$ un matroide simple de rango tres cuyas rectas tienen a lo sumo tres puntos. Partimos sus puntos en $r$ clases de tamaños $m_i\ge M(r)$ y damos a la clase $i$ un peso entero positivo $b_i$. Entonces el vector $h$ del dual de la expansión es una O-sucesión pura.

Se permiten todos los tipos de ternas a la vez. No hay margen exigido en ningún par de clases, ni hipótesis sobre las razones de pesos o tamaños. Se permiten empates. El umbral depende de $r$. Esto deja abierto el caso de todos los pesos distintos y tampoco trata las rectas de cuatro puntos o más.

El punto de partida es [Paquetes](PAQUETES.md), que excluía $AAi$ con $i<A$. En [Reservas por tramos](RESERVAS_POR_TRAMOS.md) los tres tipos entraban juntos con margen. La variante de [Pares saturados por dobles](PARES_SATURADOS_POR_DOBLES.md) admitía ciertas saturaciones. Aquí el margen se reemplaza por un recuento de **los dos extremos** de cada terna $AAi$ en la clase $A$. En las filas centrales, algunos puestos de una clase abundante se prestan a los otros colores. Las [anclas](ANCLAS.md) permiten pagar una pareja incluso con la letra que entra en un paso de reordenación.

## 2. Qué se debe pagar

Numeramos las clases por pesos no decrecientes. Insertamos los puntos clase por clase. Una fila de centro de peso $w$ contiene una vez cada letra ya insertada. Se ordenan en bloques de una o dos letras. Para pasar a la fila siguiente entra una letra de peso $w$. Cada corte $c$ entre bloques debe tener en la nueva fila un corte de masa en $[c,c+w]$. Incluimos los extremos.

Usamos la [pila virtual por colores](PAQUETES.md#2-palabras-virtuales). Para la clase $A$ de tamaño $a$ y peso $w=b_A$, sean
$$
 Z_{ij}=\#Aij\quad (i\le j<A),\qquad P_i=\#AAi\quad(i<A),\qquad F=\#AAA.
$$
Basta realizar en el conjunto de las $a$ filas de la clase exactamente $Z_{ij}$ parejas $ij$, $P_i$ parejas $Ai$ y $F$ parejas $AA$. No se pide la identidad de los puntos. Cada una de esas fusiones resta en $T(1,x)$ el producto de los tres factores $[b]_x$ de su terna, igual que en la geometría real. Las ventanas aseguran el ideal de orden y la pureza, como se explica en el §2 citado.

Ponemos
$$
 n=a-1,\qquad S=\binom a2-\sum_{i<A} P_i\ge 3F .
$$
La desigualdad cuenta pares de puntos de $A$. Numeramos las filas de $0$ a $n$ según la cantidad de letras $A$ anteriores. El turno $j$ incorpora una $A$ al pasar de la fila $j-1$ a la $j$. Esa letra está en $a-j$ filas, su **capacidad**. Dos turnos complementarios $j,a-j$ tienen capacidad conjunta $a$. La última inserción de la clase, que lleva a la primera fila de la clase siguiente, se trata aparte. Llamamos $g$ a esa última letra.

Una constante o cantidad *acotada* en esta prueba depende solo de $r$. El sentido de *abundante* es al menos $c(r)a$ para algún $c(r)>0$ y todo $a$ suficientemente grande. Todas las exigencias de tamaño son uniformes en los pesos y en los otros tamaños.

## 3. Perfiles completos y diferencias acotadas

Para cada centro real de $A$ miramos todas las ternas que cierra sobre colores inferiores y todas las $AAi$ en las que participa, aunque el otro punto de $A$ todavía no haya entrado. Obtenemos un perfil con estas entradas.

- $z_{ij}$ cuenta parejas inferiores, con extremos de colores $i,j$.
- $p_i$ para $1\le i<A$ cuenta letras inferiores de color $i$ asignadas a compañeros de $A$.
- $s_i$ cuenta las demás letras sueltas de color $i<A$.
- $p_0$ cuenta compañeros de $A$ sin letra inferior asignada. El índice 0 es ficticio.

Por unicidad de los pares se satisfacen las ecuaciones
$$
 s_i+p_i+2z_{ii}+\sum_{j\ne i,\ 1\le j<A}z_{ij}=m_i,\qquad
 \sum_{0\le i<A}p_i=n,\tag{1}
$$
con notación simétrica para $z$. En la suma de perfiles sobre las $a$ filas, las entradas $z_{ij},p_i$ reales y $p_0$ dan $Z_{ij},2P_i,2S$, respectivamente. En particular se cuenta cada $AAi$ en sus dos extremos superiores.

Elegimos $a$ soluciones enteras no negativas de (1) con la misma suma vectorial que los perfiles reales, minimizando la suma de cuadrados de todas sus entradas. Por promedio de dos perfiles iguales módulo dos hay a lo sumo $q=q(r)$ perfiles distintos. Uno de ellos, $H$, aparece $h\ge a/q$ veces. Las entradas correspondientes de dos perfiles cualesquiera difieren en una cantidad acotada, incluso si los tamaños $m_i$ inferiores son muy grandes.

**Prueba de la última afirmación.** Sea $D$ la diferencia de los perfiles $X,Y$, en el núcleo de la matriz de (1). En cada ortante fijo, las soluciones enteras no nulas mínimas en valor absoluto coordenada a coordenada son finitas por Dickson, como en [Paquetes, §3](PAQUETES.md). Restándolas se descompone $D$ en suma de vectores del mismo ortante, sin cancelaciones. Si un sumando $v$ comparte alguna coordenada no nula con otro, sustituimos $X,Y$ por $X-v,Y+v$. Se conservan no negatividad, totales y ecuaciones. El descenso de cuadrados es $2v\cdot(D-v)>0$. Por tanto los soportes de los sumandos son disjuntos. Queda probada la cota, pues solo hay un número finito de matrices según $r$. $\square$

En todos los perfiles separamos las mismas parejas inferiores y sueltas ordinarias tomando los mínimos de cada $z_{ij},s_i$. Queda por cada perfil un número acotado de esas parejas y sueltas. Para las entradas $p_i$ escribimos $l_i=\min p_i$, mínimo entre los perfiles usados. Elegimos $J$ con $l_J$ máximo, admitiendo $J=0$. Es abundante, por la segunda ecuación de (1) y la cota de diferencias.

## 4. Puestos comunes y letras móviles

Para $i>0$ distinto de $J$ tomamos $c_i$ igual al mayor par que no supera $l_i$. Para el color ficticio tomamos $c_0$ múltiplo de cuatro dado por
$$
 c_0=4\lfloor l_0/4\rfloor\quad(J\ne0),\qquad
 c_0=4\lfloor (5/6)l_0/4\rfloor\quad(J=0).
$$
Llamaremos **ordinarios** a esos $c_i$ puestos. Cada puesto real consiste en una letra inferior de su color y una plaza para una $A$ que formará pareja con ella desde que entre. Cada puesto ficticio es una plaza para una $A$ sola. Además, tomamos $b=l_J$ puestos de reserva de color $J$ si $J\ne0$, o $b=l_0-c_0$ si $J=0$. Así $b$ siempre es abundante. Los de reserva tienen la misma interpretación que los ordinarios.

Restamos estas cantidades de cada vector $p$. Queda un vector $d^R$ propio de cada perfil $R$, con entradas no negativas, suma común
$$
 d=n-b-\sum_{i\text{ ordinario}} c_i
$$
y todas sus entradas acotadas por §3. En esa suma contamos siempre el índice 0 una vez, incluso con $J=0$. Por tanto $d$ está acotado. Hay exactamente $d$ letras móviles de $A$. Los primeros $d$ turnos serán para ellas. De los $b$ puestos de reserva apartamos $d$ puestos **tardíos**, que recibirán sus $A$ en los últimos $d$ turnos. Si $d=0$, los dos intervalos son vacíos.

La parte variable consta de las parejas y sueltas inferiores no comunes, las letras inferiores de las $d_i^R$ plazas residuales reales, las $d$ móviles y los $d$ puestos tardíos completos. Su inventario de letras de cada color es independiente de $R$, por (1) al quitar las partes comunes. Su tamaño es acotado. Durante toda la parte central están presentes todas las móviles y todavía falta la $A$ de cada puesto tardío.

**En los extremos** del recorrido de la clase usamos $H$ con la asignación completa indicada por $d^H$. Cada móvil tiene un destino, una pareja con una inferior o una plaza ficticia. El orden de las $d$ primeras llegadas se fija de antemano. La primera fila usa este emparejamiento restringido a las letras presentes. Al final se usa el mismo emparejamiento con todas las letras salvo $g$. Los puestos tardíos tienen sus propias letras y al completarse usan sus parejas si son reales.

**En el centro**, en una fila de perfil $R$ podemos elegir independientemente
$$
 0\le u_i\le d_i^R\quad (i>0,\ i\ne J)
$$
enteros. Realizamos $u_i$ parejas de móviles con las respectivas letras inferiores de color $i$. Si $J\ne0$, todas las demás móviles se emparejan con letras inferiores de los puestos tardíos de $J$, todavía libres. Hay $d$ disponibles. Si $J=0$, quedan sueltas. Las letras inferiores residuales no elegidas quedan sueltas. Se mantienen las parejas inferiores del perfil y los puestos comunes. Así cada elección define un emparejamiento. Llamaremos **variante** al dato $(R,u)$. En la parte central la variante $H_0=(H,0)$ servirá para pasar de una a otra. Hay a lo sumo una cantidad acotada de variantes.

La diferencia entre lo que ofrece un perfil y sus pagos reales $Ai$ es deliberada. La igualdad se impondrá en el total de las filas. En particular las letras de los puestos tardíos nunca tienen dos parejas en la misma fila.

## 5. Reparto de las variantes

Fijaremos una cantidad acotada de filas al principio y al final con el perfil extremo $H$ del §4. Los números exactos se fijan en el §8 antes de repartir las variantes. Incluyen las primeras y últimas $d$ llegadas. Las otras filas usan variantes centrales.

Para cada $i>0$ distinto de $J$, asignaremos a los $c_i$ puestos ordinarios pares de turnos complementarios. Se pagan así $ac_i/2$ parejas. Falta la mitad de
$$
 E_i=\sum_{\text{filas}} d_i^R=2P_i-ac_i,
$$
un número par. Sea $B_i$ el pago móvil ya fijado en las filas extremas. Está entre cero y el número de filas extremas por $d_i^H$. Podemos dedicar al menos $\lfloor h/4\rfloor$ filas centrales de perfil $H$ a $H_0$ y aun así obtener la suma $E_i/2-B_i$ en las demás filas centrales.

En efecto, si $d_i^H=0$, nada se pierde. En otro caso $E_i\ge h d_i^H$ y $h$ crece al menos como $a/q$. Las filas extremas y las reservadas suman a lo sumo $h/2$ para $a$ grande. Lo pagado en los extremos no supera $E_i/2$ y la capacidad restante alcanza al menos $E_i/2$. Se puede obtener cualquier entero intermedio porque los intervalos de elección parten de cero. Hacemos esto por separado para todos esos $i$. El §4 permite todas las combinaciones. Ordenamos después las variantes sin cambiar sus multiplicidades.

## 6. Paquetes para toda la pila

Necesitamos un orden común de paquetes para pasar de una clase a otra. Explicamos qué se pone en el cuadro del [argumento de Dickson de Paquetes](PAQUETES.md). Para cada $A$ representamos las letras de clases $1,\ldots,A$ mediante las siguientes piezas. Se cuentan incluso las $A$ aún ausentes.

- Una pieza por pareja inferior común o suelta inferior común.
- Una por cada puesto ordinario real completo. Los puestos ordinarios ficticios se reúnen de cuatro en cuatro.
- Una por puesto de reserva no tardío, con la posibilidad de reunir de a dos algunos de esos puestos. En el caso $J\ne0$ reunimos de a dos todos los que podamos. Quedan así disponibles muchas piezas dobles.
- Una sola pieza con toda la parte variable del §4, incluidos los puestos tardíos. Si está vacía se omite.
- Una pieza para $g$, sin pareja en esta clase.

Estos son inventarios por colores. No cambian al pasar de un perfil a otro. Cada pieza tiene tamaño acotado. Formamos un cuadro de cantidades de piezas por tipo en cada clase y tamaños $m_i$. Para cada $i\le A$ la suma de las multiplicidades del color $i$ en las piezas de la clase $A$ vale $m_i$. Son ecuaciones homogéneas con una lista finita de posibles matrices según $r$. Las soluciones enteras no negativas mínimas no nulas son finitas por Dickson. Restándolas descomponemos el cuadro en paquetes, cada uno con a lo sumo $K=K(r)$ letras en total. Cada pieza se queda entera. Dentro de un paquete, en la clase $A$ usamos exactamente sus letras de colores hasta $A$. Los nombres se pueden asignar arbitrariamente por color. En particular podemos decidir cuál es la $g$ de cada clase y, para cada perfil, emparejar la parte variable dentro de su pieza.

**Extremos.** Para cada clase hay un número abundante de puestos de reserva no tardíos, repartidos en al menos una cantidad abundante de paquetes. Podemos formar tantos grupos extremos como pida una constante prefijada, cada uno con a lo sumo $r$ paquetes y con un puesto de reserva no tardío de cada clase. Basta elegir, por grupo, un paquete disponible por clase. Excluimos de los grupos extremos los paquetes que contienen alguna pieza variable o alguna $g$. Son a lo sumo $2r$. El número retirado por elecciones previas está acotado. Los grupos pasan a ser paquetes mayores, con cota $k=rK$ independiente del número de grupos que se pidan. El resto de los paquetes forma la zona central. Este orden rige para todas las clases.

**Empalmes.** En el paso de $A$ a $A+1$ comparamos el perfil extremo completo de la primera, salvo $g$, con el inicial de la siguiente, sin ninguna letra del color que va a entrar. Todos los puestos ordinarios ficticios se toman sueltos. En cada paquete son dos emparejamientos sobre las mismas letras, salvo $g$ en un paquete. Aplicamos el [cambio de clase de Paquetes, §4](PAQUETES.md#4-tres-operaciones-con-cortes), con la letra provisional $g$. La prueba por caminos y ciclos sirve sin exigir sueltas del color $A$ en la última fila. Las masas individuales no superan $w$. Así quedan prescritas la disposición inicial y la final de cada clase. En la primera fila de todo el sistema no hay letras. Al final se puede usar una fila ficticia de sueltas y descartarla.

## 7. Operaciones dentro de una clase

Trabajamos primero sin las activaciones adicionales de $AA$ y sin abrir parejas de reserva. Todas las letras de peso $w$ llegan a una posición prevista. Pueden entrar como sueltas o formando pareja inmediatamente. En una palabra fija de bloques sobre todas las letras, restringir primero a las presentes e incorporar después una letra de peso $w$ respeta las ventanas. Es el orden maestro de [Pares saturados, §2](PARES_SATURADOS_POR_DOBLES.md). El argumento vale incluso si se activan o desactivan parejas de letras consecutivas en las dos filas.

Para reordenar, un paso derecho incorpora la letra en el extremo derecho y permite diferencias locales de cortes en $[0,w]$ en el resto. Uno izquierdo permite diferencias en $[-w,0]$. Usamos [Paquetes, §4](PAQUETES.md#4-tres-operaciones-con-cortes) de las siguientes maneras.

- Con $D=2k^2$ pasos alternados se puede reordenar cualquier disposición de un mismo emparejamiento dentro de cada paquete en paralelo. Basta una transposición adyacente por paquete cada dos pasos. No se altera el emparejamiento.
- Entre dos variantes sobre la misma parte variable presente, se pueden preparar dos órdenes para hacer la ida en un paso derecho y la vuelta en uno izquierdo. Usamos los caminos y la rotación de ciclos desde una letra mínima. Todos los demás bloques quedan fuera de esa parte, en el mismo orden en las dos filas. Durante las repeticiones intermedias pueden llegar otras letras en dichos bloques y se conservan en la vuelta. La parte variable está entera en un paquete. Para un cambio sin vuelta inmediata basta la ida.

**Cómo se suministran esos pasos.** Cuando $J=0$, basta incorporar una suelta de reserva en el extremo indicado. Cuando $J\ne0$, la llegada debe formar pareja con una suelta de peso $x=b_J$. Usamos [Anclas, §§2 a 4](ANCLAS.md). Por cada paso izquierdo se extrae previamente una de esas sueltas al extremo izquierdo. Al recibir su $A$, el bloque pasa de $x$ a $x+w$ en su sitio y desplaza en $w$ todo lo que sigue. Se activan desde la más interior a la más exterior. Esto da exactamente la misma libertad en el resto de la fila que una llegada a la izquierda. Se procede por reflexión en la derecha.

Las anclas de cada lado se sacan de sus grupos extremos, una por grupo, y se conserva una más por lado para la operación final de Anclas. Un grupo para cada una garantiza que la primera ancla de la disposición objetivo vista desde el extremo correspondiente está en el primer grupo. El orden de las demás letras de cada paquete se prepara con los $D$ pasos antes mencionados. Mientras se trabaja en el interior, las anclas y los bloques que formaron se mantienen en los extremos globales. Al salir se llevan a la disposición objetivo con las operaciones de Anclas. En esta salida los puestos tardíos siguen sin sus $A$. Las operaciones de transporte se realizan con incorporaciones en la zona central, a la derecha de todo el extremo izquierdo y a la izquierda de todo el extremo derecho. La última activación de un lado se hace sin movimiento simultáneo en el otro.

Si $J=0$, en vez de extraer sueltas reservamos en cada zona los destinos de las sueltas recién llegadas. Al final se las lleva a esos destinos cruzando un bloque por vez, como en [Paquetes, §5](PAQUETES.md). Los movimientos en los extremos se acompañan también con llegadas en la zona central. En ambos casos los bloques de las zonas externas no reciben otras letras durante el transporte.

## 8. Orden de las filas y elección de los turnos

Damos el orden de las decisiones para justificar que todas las reservas son simultáneas.

1. Por §§3 y 4 están acotados la parte variable, $d$ y el número de variantes. Por §6 también lo está $k$, y por tanto $D$. Usaremos una excursión desde $H_0$ a cada variante central distinta de $H_0$ con multiplicidad positiva. Todas las filas de esa variante van seguidas. Una excursión usa $D$ pasos preparatorios en $H_0$, un paso de ida, las repeticiones necesarias y uno de vuelta. Si falta una variante, se pueden dejar sus $D+2$ pasos como pausas orientadas en $H_0$. Usamos una misma cota $V$ de excursiones para todas las clases. Las pausas de una excursión ausente usan las mismas orientaciones que la excursión.
2. Al comienzo, tras las primeras $d$ llegadas, se prepara en $D$ pasos de perfil extremo la ida a $H_0$. Al terminar el tramo central se prepara en $D$ pasos de $H_0$ el regreso al extremo, y se usan otros $D$ pasos en el perfil extremo para ordenar según la salida del §7. Cada cambio entre extremo y centro usa un paso derecho. Se pueden preparar ambas idas por separado. Los últimos $d$ turnos completan el perfil extremo. Para prepararlo antes de esas llegadas se toma el orden final prescrito quitando las $d$ letras tardías, que son sueltas o partes de una pareja. La entrada inicial se prolonga análogamente en las primeras $d$ llegadas. En efecto, para insertar las móviles del perfil extremo cada nueva pareja solo prolonga una suelta en su sitio, y una nueva suelta puede ir en cualquier borde.
3. Los pasos orientados de 1 y 2, sin contar repeticiones libres, son una cantidad acotada. Elegimos tantos grupos por lado como se necesitan para ellos y para la última activación del §7. En el caso ficticio se puede omitir esa activación. Precisamente, para los pasos izquierdos hacen falta $(V+3)D/2+V$ puestos y para los derechos dos más. Reservamos un grupo adicional por lado para la última activación. Cuando $J=0$ queda sin marcar ese grupo adicional visto desde el interior. Las zonas extremas tienen ahora tamaño acotado, así que la extracción al principio y los transportes al final requieren solo una cantidad acotada de turnos adicionales del perfil extremo. Se completan con pausas hasta las cotas, por ejemplo las del §4 de Anclas. Para $J=0$ vale la misma cota de transporte. Podemos fijar así los números de filas extremas antes de aplicar §5. No dependen de las multiplicidades de las variantes centrales.
4. Aplicamos §5. Hay al menos $\lfloor h/4\rfloor$ filas centrales $H_0$. Sobran para las preparaciones, las vueltas y las pausas, todas acotadas. Las restantes se usan como repeticiones libres de $H_0$ después de las excursiones y antes de preparar el regreso al extremo. Si hay $v$ excursiones no vacías, antes de contar repeticiones libres se necesitan exactamente $1+v(D+1)+(V-v)(D+2)+D$ filas de $H_0$. Las filas extremas, las de las excursiones y las de $H_0$ tienen así exactamente las cantidades asignadas. Queda determinado el calendario de pasos.
5. Además de los primeros y últimos $d$ turnos, marcamos todos los pasos orientados y de transporte descritos, incluidas las pausas fijas. Son una cantidad acotada. Usaremos para ellos puestos no tardíos de la reserva. A cada paso orientado le corresponde su ancla o su suelta del extremo. A cada paso de extracción o de transporte que pide una llegada central le corresponde un puesto de reserva de la zona central. Haremos entrar además al principio, tras las móviles y antes de la extracción, un número acotado de puestos reales de reserva de piezas dobles centrales, para el §9. Este número se fija al conocer $d$ y antes de contar filas extremas. Durante esta preparación inicial y los transportes finales, las llegadas centrales solo prolongan una suelta en su sitio o añaden una suelta en un borde. En la salida se preparan las posiciones de estos puestos en su propio paquete, omitiendo primero las $A$ por insertar. Ninguno pertenece a las zonas que se mueven al mismo tiempo.
6. Faltan los turnos de los puestos ordinarios y del resto de la reserva. Se pueden elegir $c_0/4$ cuartetos disjuntos de turnos libres de la forma
$$
                 j,\ j+1,\ a-j-1,\ a-j
$$
y luego pares complementarios para cada $c_i/2$ real ordinario. Para verlo, agrupamos los turnos menores que $a/2$ de dos en dos consecutivos con sus complementarios. Perdemos un número acotado de turnos por paridad y por cuartetos que tocan algún turno marcado. Si $X$ cuenta todas las filas extremas, se marcan $L=X+V(D+2)+D$ turnos, contando en $X$ los dos pasos entre extremos y parte central en lugar de los dos inicios de tramo. Quedan al menos $n-3-4L$ turnos en cuartetos intactos. Basta $b+d\ge3+4L$ para elegir en ellos los cuartetos ficticios y los pares reales ordinarios, pues en cada cuarteto sobrante hay dos pares complementarios. Se asigna un cuarteto por pieza ficticia de cuatro. Los otros turnos se dan a los puestos restantes de reserva. La asignación entre puestos de un mismo tipo es libre.
7. Las repeticiones libres dentro de una variante o de $H_0$ se hacen con un orden fijo de las piezas permanentes y de las posiciones dentro de cada pieza. Se inserta cada letra en su posición al llegar su turno. Desde los $D$ pasos que preparan la primera ida al centro se pide el mismo orden de las piezas permanentes, restringido a las letras presentes. Se lo conserva en las pausas de excursiones ausentes. Así también está preparado para las repeticiones libres de $H_0$ incluso sin excursiones reales. En los $D$ pasos previos al regreso al perfil extremo se lo puede volver a cambiar. Ponemos contiguas las cuatro letras ficticias de cada pieza, con los dos pares de turnos consecutivos como parejas posibles. En las piezas dobles reales del punto 5, si $J\ne0$, usamos el orden de letras $J,A,A,J$, con las dos parejas exteriores activas por defecto. La parte variable no se mezcla con esas piezas. El paso de ida y el de vuelta de cada excursión solo cambian la disposición de la parte variable y activan el extremo correspondiente. Son válidos aun si entre ambos pasos han aparecido letras dentro de las otras piezas. Los pasos de preparación posteriores se hacen sobre los bloques entonces presentes.

Todos los pasos que exigen una llegada concreta, en lugar de una repetición libre, suman una cantidad acotada. Las elecciones de puestos de reserva en la zona central y en los extremos son disjuntas y simultáneamente posibles porque quedan cantidades abundantes fuera de cualquier conjunto acotado de paquetes.

## 9. Pago exacto de las parejas internas y del color de reserva

Se pueden usar para activaciones independientes todas las filas que estén entre dos pasos de repetición libre del §8. Las llamamos admisibles. Quedan excluidas solo una cantidad acotada $T$ de filas. En efecto, los pasos no libres son acotados y excluimos también los extremos. En particular $T=2L+2$ es una cota suficiente. En toda transición que toca una fila modificada vale el orden maestro, con las letras de cada pieza en el orden preparado. Por ello podemos modificar las parejas consecutivas de las piezas indicadas en el §8, aun con decisiones diferentes en filas vecinas.

**Cuartetos.** En un cuarteto con turnos $j,j+1,a-j-1,a-j$, las dos parejas consecutivas pueden actuar desde sus respectivas segundas llegadas. Ofrecen juntas $a-j-1+j=a-1$ filas de pareja antes de excluir las no admisibles. Así las piezas ficticias ordinarias ofrecen en total al menos
$$
                 c_0(a-1-2T)/4
$$
activaciones $AA$.

Si $J=0$, se tiene $2S/a=l_0+O_r(1)$ y $c_0=(5/6)l_0+O_r(1)$, con $l_0$ abundante. Como $5/24>1/6$, hay oferta para $F\le S/3$. Elegimos exactamente $F$. Todos los pagos reales $P_i$ se hicieron en §5, de modo que este caso termina aquí.

Supongamos $J\ne0$. Definimos
$$
                 S'=S-ac_0/2=\tfrac12\sum_{\text{filas}}d_0^R.
$$
Es entero y está entre cero y $ad/2$. Activamos en los cuartetos $F_0=\min(F,\lceil ac_0/6\rceil)$ parejas. La cota anterior alcanza para $a$ suficientemente grande, también para $c_0=0$. Faltan $F'=F-F_0\le S'/3$.

**Cuenta de la reserva real.** Consideremos las parejas por defecto antes de modificar piezas dobles. Entre las llegadas móviles, las únicas que pueden quedar sueltas son las destinadas al color ficticio en las filas extremas de $H$. Sea $E$ su cantidad sumada sobre esas filas. Está acotada. Si $d_0^H=0$ vale cero. En otro caso $S'\ge h/2$, de modo que $E\le S'/3$ para $h\ge6X$, pues $E\le Xd_0^H$ y entonces $S'\ge h d_0^H/2$. Los únicos otros lugares sin pago mixto son las letras de los cuartetos, con capacidad total $ac_0/2$, pues se eligieron turnos complementarios. Al restar los pagos ya exactos de todos los colores distintos de $J$ a la capacidad total, el pago por defecto de $J$ es
$$
 \binom a2-ac_0/2-E-\sum_{i>0,\ i<A,\ i\ne J}P_i
       =P_J+S'-E.
$$

**Ajuste.** Reservamos $d+1$ piezas dobles centrales de puestos de $J$ en el §8. Sus dos letras de $A$ entraron antes de las excursiones y de las repeticiones libres. En cada fila admisible cada una permite mantener sus dos pagos $JA$, suprimir uno o ambos, o cambiarlos por una pareja interna $AA$. Esto usa exactamente el orden $J,A,A,J$. La oferta de piezas por fila sumada sobre las admisibles es al menos $(d+1)(a-T)$, que supera $ad/2$ para $a$ grande.

En $F'$ de estas ocasiones hacemos el cambio interno, que cuesta dos pagos de $J$ por ocasión. En otras $S'-E-2F'$ suprimimos un pago de $J$. La última cantidad es no negativa por $E\le S'/3$ y $F'\le S'/3$. Las ocasiones pedidas suman a lo sumo $S'\le ad/2$. Se llega exactamente a $P_J$ y a $F$. No se tocaron las parejas inferiores ni los pagos de otros colores.

## 10. Cierre

Las cantidades declaradas acotadas se fijan a partir de $r$. Primero se acotan los perfiles y sus diferencias, de ahí las variantes y piezas, luego los paquetes, los pasos orientados y las zonas extremas, finalmente las filas reservadas y las exclusiones. Los márgenes usados después proceden de la frecuencia $h\ge a/q$ y del número abundante de puestos del único color de reserva, que puede ser el ficticio. Por tanto basta un solo $M(r)$ para todas las clases y todas las geometrías de la hipótesis.

La construcción respeta las ventanas dentro de las clases y en los empalmes. Paga en total todas las ternas del §2. Esto prueba el teorema. $\square$

**Límite de la prueba.** La eliminación del margen en las incidencias usa la posibilidad de cambiar las parejas por otras de igual contribución en la serie. Se obtiene una pila virtual. No se establece la existencia de contracciones reales anidadas para todos los pesos. Al disminuir los tamaños, puede faltar incluso una reserva para una sola reordenación. Al permitir rectas más largas, las parejas ya no describen toda la corrección de la serie.

## 11. Corolario, controles y revisión

[Extremos sin cota inferior](EXTREMOS_TIPOS.md) permite una clase mínima arbitraria incluso con rectas internas largas y además un punto final de peso arbitrario.

Tres instancias de IA hicieron revisiones independientes sin leer el código del autor. La [primera](REVISION_TODOS.md) y la [tercera](REVISION_TODOS_C.md) incluyen el corolario. La [segunda](REVISION_TODOS_B.md) detalla el transporte y la compatibilidad de todas las preparaciones. En respuesta se precisaron el orden común de las piezas permanentes, las pausas de las variantes ausentes, el número de pasos por lado, los turnos excluidos y el cálculo en rango bajo. Las tres revisiones son favorables dentro de las hipótesis.

El [control local](control_todos_los_tipos.py) recorre 47 014 objetivos de transporte con masas enteras y verifica cada paso de la reubicación. También comprueba los 4094 patrones de turnos marcados para tamaños 2 a 12. Véase el [registro](control_todos_los_tipos.log). El [control de Paquetes](control_paquetes.py) trata las otras operaciones locales. No se usó cómputo en la demostración. Estos ejemplos no construyen el umbral ni una instancia completa con tamaños por encima de él.
