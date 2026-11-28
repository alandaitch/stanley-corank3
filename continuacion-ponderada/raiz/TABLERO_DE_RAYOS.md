# Un tablero único para todos los pesos de un punto

Fijemos un punto $x$ de una geometría simple de rango tres.
Los demás puntos tienen peso uno. El peso $a$ de $x$ es arbitrario.
Las rectas por $x$ dividen los restantes $W$ puntos en rayos.
Sus tamaños son $r=g_1\ge g_2\ge\cdots\ge g_t\ge1$. Ponemos $k=W-r$.
Las rectas exteriores son las que evitan $x$, incluidas las ordinarias.
Su cantidad es $e$ y su longitud máxima es $H$. Escribimos $J=H-2$.
El espacio tiene al menos dos rayos, por lo cual existen rectas exteriores.

Construyamos $r$ filas de longitud $k$, más una de cada longitud $1,\ldots,k-1$.
Retiremos las filas de longitudes
$$z_u=\sum_{j=2}^t(g_j-u)^+,\qquad 1\le u<g_2.$$
Estas longitudes son positivas, distintas y menores que $k$.
Para cada nivel $1\le i\le J$ pedimos
$$E_i=\sum_{L\text{ exterior}}(|L|-i-1)^+.$$

**Teorema.** Basta encontrar cadenas de etiquetas positivas con estas tres condiciones.

1. Las etiquetas de cada cadena decrecen estrictamente, permitiendo repeticiones de $k$.
2. Las etiquetas de nivel $i$ suman $E_i$.
3. Cada etiqueta ocupa una fila suficiente. La primera ocupa dos. Ninguna fila se reutiliza.

Esa única solución prueba la conjetura simultáneamente para todos los pesos $a$.
El certificado tiene una coordenada de exponente siempre menor que $W-r$.

**Construcción.** Para cada $s=1,\ldots,k$ habrá una composición de $W+a-s$.
Cada cadena cuya primera etiqueta alcanza $s$ aporta una parte.
Su longitud es uno más la cantidad de etiquetas que alcanzan $s$.
Añadimos siempre una parte distinguida de longitud
$$a+d_s,\qquad d_s=\#\{u:z_u\ge s\}.$$
Sumamos partes unitarias hasta completar la composición.
En efecto, hay exactamente $W-s-d_s$ filas del tablero de longitud al menos $s$.
La tercera condición garantiza todos los tamaños pedidos por las cadenas.
Además $W-s-d_s$ es positivo porque subsisten $r$ filas completas.
Si ninguna cadena está activa, queda por lo tanto alguna unidad fuera de la parte distinguida.
Siempre hay al menos dos partes.

Al pasar de $s$ a $s+1$, cada parte distinguida o de cadena pierde hasta una unidad.
Esto vale porque los $z_u$ son distintos y las cadenas sólo pueden repetir $k$.
Una parte ordinaria que baja de dos a uno pasa a ser una unidad suelta.
Conservemos el orden entre las partes iniciales.
Por cada pérdida antes de la última, reemplacemos $v$ por $(v-1,1)$.
En la última, reemplacemos $v$ por $v-1$.
Si no hay pérdidas, se quita una unidad suelta.
Tal unidad existe por la factibilidad del piso siguiente.
Todos los cortes nuevos son un corte anterior o ese corte menos uno.
Así las escaleras de cortes sucesivos quedan anidadas.
Colocamos la escalera del piso $s$ a altura $s-1$.
Sus esquinas tienen grado $W+a-3$. La unión es un ideal puro.
Su altura nunca alcanza $k$.

**Polinomio.** Sea $T_c$ la cantidad total de partes de tamaño exacto $c\ge2$.
Pongamos $E_i=0$ por encima del último nivel.
Las cadenas aportan $E_{c-1}-E_c=\#\{L\text{ exterior}:|L|\ge c+1\}$.
Escribamos también $z_0=k$ y $z_u=0$ para $u\ge g_2$.
La cantidad de pisos con $d_s=j$ vale
$$z_j-z_{j+1}=\#\{i\ge2:g_i\ge j+1\}.$$
Por eso la parte distinguida aporta, para $c\ge a$,
exactamente tantas apariciones como rayos secundarios con $a+g_i\ge c+1$.
Cuando $c<a$ no aporta nada.
Equivalentemente, su aporte es el número de esos rayos con masa $\ge c+1$,
menos $(t-1)\mathbf1_{a\ge c+1}$.
Estas fórmulas valen también para $a=1$.

Multiplicando las series de los pisos por $(1-y)^3$, los términos constantes telescopan.
Producen $1-y^k$, correspondiente a la recta principal de masa $a+r$.
Cada parte de longitud $c$ aporta $y^{W+a-c}-y^{W+a-c-1}$.
Las restantes correcciones de los pisos empiezan en grado $W+a-1$.
En grado $W+a-m$, para $m\ge3$ y por debajo del término inicial,
la contribución total es por tanto
$$-\#\{L:w(L)=m\}+(t-1)\mathbf1_{a=m}.$$
Se obtiene restando las dos cantidades consecutivas de partes, incluyendo la recta principal.
Es el numerador geométrico del dual.
En efecto, contar los soportes no generadores por su recta sobrecuenta los puntos.
La corrección de $x$ aporta $t-1$ en el grado indicado.
Las correcciones de los puntos unitarios caen en grado $W+a-1$.
La igualdad hasta grado $W+a-3$ alcanza, pues allí terminan ambos polinomios de Hilbert.
Esto prueba el teorema. Al final se permite también cualquier peso común exterior $b$.

## Qué puede fallar durante la búsqueda

Aplicamos el algoritmo comprimido con poda de [la clase doble](UNA_CLASE_DOBLE.md) sobre estas filas.
Cuando quedan $p$ niveles y existen $p+1$ filas, sus ofertas son
$$u_i=\min(k,f_p+p-i),\qquad 0\le i\le p,$$
con $f_i$ las longitudes libres decrecientes.
Las ofertas caben en las filas reales porque las longitudes menores que $k$ son distintas.

**Lema de vida.** Si hubo suficientes filas en todas las rondas anteriores,
cada nivel positivo $i\ge2$ tiene necesidad estrictamente menor que la del nivel precedente.

**Prueba.** Sean $v$ las rectas exteriores con longitud al menos $i+2$.
Al quitar el rayo mayor, cada una pierde hasta un punto.
Las repeticiones de puntos entre ellas totalizan a lo sumo $\binom v2$.
Por tanto
$$E_i-k\le\binom v2-iv.$$
La diferencia inicial entre niveles vale $\delta=\#\{L\text{ exterior}:|L|\ge i+1\}\ge v$.
Pierde una unidad por cada ronda anterior con $u_i<k$.

Al comienzo, las $r$ filas completas compensan todos los $g_2-1$ huecos.
La lista domina término a término $k,k-1,\ldots,1$.
Además $J\le k-1$, porque una exterior usa a lo sumo un punto por rayo.
La primera oferta del nivel $i$ vale entonces al menos $k-i$.
Si actualmente $E_i$ conserva necesidad positiva después de la primera ronda,
dicho nivel pagó su primera oferta.

Sea $c$ el número de rondas posteriores a la primera donde el nivel ya pagó una oferta submáxima.
Con $d$ de esas rondas aún por ejecutar, incluida la actual,
deben existir al menos $(i+1)d$ filas.
Por otra parte, en esa ronda hay a lo sumo $u_i+i$ filas, al ser $f_p<k$.
Sumando las ofertas y conservando una unidad positiva obtenemos
$$ c+(i+1)\binom c2 < E_i-(k-i)\le\binom v2-i(v-1).$$
Si $v=1$, el último término vale cero y ya hay contradicción.
Si $v\ge2$, evaluar el primer miembro en $c=v-1$ supera o iguala el último.
La diferencia es $iv(v-1)/2$. Resulta $c<v-1$.
Incluso contando la primera ronda submáxima, hubo menos de $v\le\delta$ pérdidas.
Esto da la desigualdad estricta. La primera ronda misma usa las diferencias iniciales. $\square$

Si existen las ofertas actuales, las salidas quedan bajo ellas por el lema.
Se asignan las menores filas suficientes mediante el intercambio del algoritmo comprimido.
Por tanto, el único fallo pendiente es llegar con $p$ niveles positivos y menos de $p+1$ filas.

**Un presupuesto suficiente.** Ponemos $h=g_2-1$. Si
$$e\ge\lfloor k/2\rfloor+\binom J2+Jh,$$
el algoritmo termina. En efecto, el área de estas filas es
$$rk+\binom k2-\sum_{j=2}^t\binom{g_j}2
=\sum_{i<j}g_i g_j=\sum_{L\text{ exterior}}\binom{|L|}2.$$
Por tanto el presupuesto de área es $e$.
En la [amortización con poda](UNA_CLASE_DOBLE.md), los $h$ huecos funcionan como reservas iniciales.
En un supuesto fallo no sobrevive ninguna fila de longitud $k$.
En efecto, $k\ge g_2+(t-2)\ge h+J+1$.
Las demás reservas suman hasta $J-p$.
Si sobreviviera una fila completa quedarían al menos $k-h-(J-p)>p$ filas.
Cada hueco inicial recibe hasta $J$ cargos, incluidas sus parejas con filas libres superiores.
Para verlo, en su primera ronda con a lo sumo $p'$ filas mayores, hubo $z'$ reservas ordinarias.
Antes sólo pudieron cargarlo esas $z'$ reservas. A partir de allí quedan hasta $p'$ cargos.
Siempre $z'+p'\le J$. El resto de la prueba de presupuesto es idéntico.
El último nivel positivo obliga demanda ponderada de al menos $\binom{p+1}2+p$, contradiciendo el agotamiento.

**Consecuencia cuadrática.** Siempre alcanza
$$W\ge6(H-2)^2+H-1.$$
Si $J=0$, no hay etiquetas que asignar.
Para $J>0$, supongamos que falta el presupuesto anterior.
Como $e\ge W-H+1$, resulta $k\le e+H-1-r$.
Por otra parte, las parejas entre los dos rayos mayores dan $e\ge r g_2\ge g_2^2$.
Sustituyendo $k$ y $J=H-2$ en el presupuesto fallido, obtenemos
$$g_2^2\le e<J^2+2Jg_2+1-r-2J<J^2+2Jg_2.$$
Luego $g_2<(1+\sqrt2)J$.
Por eso $e<(3+2\sqrt2)J^2<6J^2$, contradiciendo $W\le e+H-1$ y la hipótesis.

## Agregar puntos que sólo prolongan rayos

Sea $I$ cualquier certificado de un núcleo con peso $a$ en $x$ y exteriores unitarios.
Supongamos que una coordenada $z$ siempre tiene exponente menor que $W-r$.
Podemos agregar clases exteriores arbitrarias sobre rayos existentes o nuevos.
Toda recta exterior que toque una clase agregada debe ser ordinaria.

En cada paso, sea $g$ el tamaño actual del rayo elegido, o cero si es nuevo.
Al contraer el punto agregado aparece un grupo de masa $a+g$ y $W-g$ individuales.
En un rayo nuevo, ese primer grupo es simplemente $x$.
Ordenemos primero los individuales y al final el grupo grande, leyendo en la coordenada $z$.
La escalera cubre toda proyección con $z<W-g$ y grado a lo sumo $W+a-3$.
En efecto, para cada $z$ admisible está disponible el corte $z+1$.
La altura correspondiente es $W+a-z-1$.

Por [eliminación y contracción](MARCAS.md) colocamos abajo esta escalera y desplazamos $I$ en otro eje.
Las nuevas esquinas tienen el grado pedido y la proyección queda contenida.
El nuevo certificado conserva $z<W-g$.
Con $W'=W+1$, alcanza para el paso siguiente si $g'\le g+1$.
Procesemos los rayos por tamaño inicial decreciente, completándolos de a uno.
Esta condición vale entre rayos sucesivos y dentro de cada uno.
El primer paso cumple $g\le r$ por definición. Queda probada la ampliación.

Así basta examinar los puntos situados sobre rectas exteriores no ordinarias.
Las restantes clases se recuperan por el procedimiento anterior.
Si todas las exteriores son ordinarias, podemos sembrar con un punto en cada uno de dos rayos.
El certificado inicial es una caja de anchuras $a,1,1$.
Su coordenada de anchura uno cumple la cota requerida.

**Pesos exteriores comunes.** Colocamos siempre la distinguida al inicio de su composición.
Los desprendimientos de esa parte van inmediatamente después de ella.
En todo piso el primer corte vale $a+d_s$.
Las cajas de cortes en ese piso tienen una coordenada de anchura $a+d_s$ o mayor.
Al reducir $a$ en el modelo unitario hasta cero, interpretamos las anchuras cero como cajas vacías.
Así todos los ápices tienen la forma $(a+X,Y,Z)$, con $X,Y,Z$ enteros no negativos,
y las coordenadas $Y,Z$ son independientes de $a$.
Para el nuevo modelo tomamos cajas de anchuras $(a+bX,bY,bZ)$.
La sección $x<a$ es la proyección bidimensional dilatada de todas esas cajas.
La sección superior se traslada en $x$ y dilata las cajas $(X,Y,Z)$.
La identidad por contracción y eliminación para todo entero $a\ge1$ identifica sus dos histogramas
con los del dual contraído y eliminado, respectivamente.
En efecto, para $H_a=[a]P+y^aQ$ los polinomios $H_1,H_2$ determinan $P,Q$ unívocamente.
Las magnitudes son independientes de $a$, como acabamos de probar.
La contracción de rango dos se dilata con $[b]^2P(y^b)$ y la rama superior con $[b]^3Q(y^b)$.
Si la eliminación queda en rango dos, entendemos $Q=0$.
Las cajas nuevas suman $a+bW$ y dan el modelo requerido para cualquier $a,b$ positivos.
La ampliación por rayos preserva esa dependencia de $a$ antes de dilatar.
Elegimos $y$ como eje de inserción, conservando $x,z$ para la escalera.
Cada corte anterior al grupo final tiene anchuras $(a+W-c,c)$ en $x,z$.
La traslación de las otras cajas afecta sólo a $y$.
Así la misma dilatación por regiones se aplica tras todas las inserciones.

[Constructor y búsquedas de contraejemplos](tablero_rayos.py) · [Registro](tablero_rayos.log)
· [Reconstrucción de todos los grados](rayos_reconstruidos.py) · [Registro](rayos_reconstruidos.log)

## Teorema finito con puntos adicionales ilimitados

**Corolario.** En la unión de las rectas exteriores no ordinarias supongamos hasta 21 puntos.
El resto del espacio puede tener cualquier tamaño y cualquier distribución por rayos.
Entonces $x$ admite cualquier peso y todos los demás puntos cualquier peso común.

**Prueba.** Trabajamos en el núcleo de esa unión, como justificamos arriba.
Si está vacío se aplica la construcción inicial con dos rayos.
Enumeramos las particiones de su número $W\le21$ de puntos en tamaños positivos de rayos decrecientes.
Se requieren al menos dos rayos.
Para cada partición enumeramos los conteos $f_j$ de exteriores de tamaño $j$.
Los tamaños van desde dos hasta $t$, porque cada recta exterior toca cada rayo una sola vez.
Las parejas en rayos distintos determinan una única exterior, así que exigimos
$$\sum_{j=2}^t\binom j2 f_j=\sum_{u<v}g_ug_v.$$
Esto acota cada multiplicidad. Una enumeración elige sus valores desde el tamaño mayor.
La otra agrega longitudes en orden no decreciente y completa las parejas restantes con rectas ordinarias.

Damos las restricciones usadas para excluir perfiles que fallan.
Primero $e\ge W-H+1$ por el conteo de [la recta exterior máxima](../geometry/RECTAS_QUE_EVITAN_EL_CENTRO.md).
También $e\ge g_1g_2$, contando las parejas entre los dos rayos mayores.
Ahora retiremos los $q$ rayos mayores, para cada $0\le q<t$.
Cada exterior conserva al menos $(j-q)^+$ puntos, en rayos distintos.
Sus parejas no se repiten entre rectas, lo cual exige
$$\sum_j f_j\binom{(j-q)^+}2\le\sum_{q<u<v}g_ug_v.$$
Podemos quitar además puntos de una exterior máxima, uno en cada uno de $(H-q)^+$ rayos restantes.
Cada exterior distinta pierde a lo sumo un punto más.
Su demanda inferior de parejas resulta
$$\sum_j (f_j-\mathbf1_{j=H})\binom{(j-q-1)^+}2.$$
La capacidad máxima restante se calcula restando uno a los $(H-q)^+$ rayos mayores todavía presentes.
En efecto, la cantidad de parejas cruzadas vale la mitad de la masa total al cuadrado,
menos la mitad de la suma de cuadrados de los tamaños.
Para una masa total fija, restar en los rayos mayores minimiza esa última suma.
Si un perfil viola cualquiera de estas condiciones, ninguna geometría puede realizarlo.

Ambos programas ejecutan la asignación de cadenas definida arriba.
El primero filtra los perfiles y después simula cada ronda sobre longitudes con multiplicidad.
El segundo simula antes de aplicar filtros y conserva todos los posibles fallos.
Usa un vector ordenado de filas y otra recursión para enumerar las multiplicidades.
Todos los fallos obtenidos violaron alguna condición necesaria.
El primer cálculo verificó 41.217.072 perfiles entre $W=3$ y $W=21$.
El segundo recorrió 90.027.389 perfiles crudos sólo para $W=21$.
No se supone que los supervivientes de los filtros sean realizables.
Cada geometría genuina satisface todos los filtros, lo que prueba el corolario. $\square$

[Enumerador por tamaños](../local/rev_tablero_rayos.cpp) · [Registro hasta 19](../local/rev_tablero_perfiles.log)
· [Registro de 20 y 21](../local/rev_tablero_20y21.log)
· [Enumerador por adición de rectas](auditar_tablero_finito.cpp) · [Registro completo](auditar_tablero_finito.log)
· [Control independiente de las inserciones](../local/rev_quitar_rayospobres.py)

Los 16.700 ensayos del constructor y los 30.000 del segundo programa usan incidencias genuinas.
La [búsqueda sobre perfiles generales](../local/rev_tablero_virtual.log) también muestra fallos en datos imposibles.
El caso sin cota para este tablero sigue abierto.

**Mejor cota cuadrática.** Basta $W\ge3H(H-1)$.
Para $J\ge6$ basta incluso $W\ge3J^2+H-1$.
En efecto, las parejas entre rayos suman $B=(W^2-\sum g_i^2)/2\ge Wk/2$.
Cada exterior aporta a lo sumo $\binom H2$ parejas. Así $k/2\le eH(H-1)/(2W)$.
Ambas hipótesis implican $e\ge W-H+1\ge3J^2$.
También $g_2\le\sqrt e$ por las parejas entre los dos primeros rayos.
Resultan $\binom J2\le e/6$ y $J(g_2-1)\le e/\sqrt3$.
Bajo la primera hipótesis $k/2\le e/6$.
Bajo la segunda, $2H(H-1)\le3J^2+H-1$, pues $J^2-5J-3\ge0$.
Entonces $k/2\le e/4$. En ambos casos alcanza el presupuesto porque
$1/4+1/6+1/\sqrt3<1$. $\square$
