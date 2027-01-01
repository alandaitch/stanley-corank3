# Árboles con distintos máximos y sin puntos privados prescritos

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado

Tomamos un árbol finito de al menos dos bolsas de un matroide simple de rango tres. Cada bolsa contiene al menos cuatro puntos. Las bolsas cubren todos los puntos y los nodos que contienen un punto dado forman un subárbol. Las bolsas de cada arista se cortan en un par de puntos. Cada recta de tres puntos o más está contenida en una bolsa. Los pesos de los puntos son enteros positivos.

Sea $m$ el peso mínimo global y sea $\sigma$ la mayor masa de los pares de intersección. Ponemos $H=\sigma-m$. Llamamos $K_Q$ al peso máximo en una bolsa $Q$.

**Teorema.** Supongamos que en cada bolsa hay a lo sumo tres pesos distintos, que sus rectas de cuatro o más puntos están contenidas en la clase de peso mínimo de esa bolsa y que
$$
 H\le K_Q\le 2m. \tag{1}
$$
Entonces el vector $h$ del dual de la expansión es una O-sucesión pura.

Los pares de una bolsa pueden cruzarse, coincidir o ser disjuntos. No tienen por qué coincidir sus masas ni los pesos de sus puntos. Se admiten máximos distintos entre las bolsas, incluso si los puntos de peso máximo de una bolsa pertenecen a sus intersecciones. Por ejemplo, se pueden tomar todos los pesos entre $m$ y $2m$, las masas de las intersecciones a lo sumo $3m$ y el máximo $2m$ en cada bolsa. Si las masas de las intersecciones son a lo sumo $5m/2$ alcanza cualquier máximo local entre $3m/2$ y $2m$.

Como en [Árboles de pares](ARBOLES_PARES.md), basta más generalmente tener en cada bolsa una pila real o virtual en orden no decreciente de peso, con la posible base inicial monocroma dilatada de [Bolsas sin cota, §2](BOLSAS_SIN_COTA.md). Se mantiene (1). Esto da el enunciado por [Tres pesos](TRES_PESOS_TODAS_LAS_TERNAS.md), que proporciona ese orden con las rectas largas indicadas. Con un único peso sirve la dilatación de [D′](../../continuacion-2026-11-27/informe.md). Una bolsa de rango menor que tres usa el ideal vacío. La prueba es a mano.

## 2. Propiedades para un nodo

Enraizamos el árbol arbitrariamente. En cada nodo consideramos primero su bolsa $Q$ y luego la unión $A$ de esa bolsa con las ramas de los hijos ya pegados. Las letras de peso al menos $H$ se llamarán altas. Todas las letras pesan entre $m$ y $2m$. Una letra de un par de intersección pesa a lo sumo $H$, pues la otra pesa al menos $m$ y la suma no supera $\sigma$. En particular una letra alta en un par obliga a que sus pesos sean $m,H$.

Usamos el certificado en ejes $x,y,z$ de [Dos caras](DOS_CARAS_ARBOL.md). Para cada par pendiente $R$ de $Q$, incluida la intersección con el padre si existe, sean $r$ su masa, $D$ la de $A$ y $\tau$ un parámetro entre $2m$ y $\sigma$. Mantenemos palabras $V_R,W_{R,\tau}$ de los pesos individuales de $A\setminus R$ con estas propiedades.

- En cada punto del ideal hay un corte $q$ de $V_R$ con
$$
 z<q\le D-y-1. \tag{2}
$$
Si $A\setminus R$ tiene alguna letra alta, la primera letra de $V_R$ es alta.
- En cada punto del ideal hay un corte $q$ de $W_{R,\tau}$ con
$$
 x<q+r-\tau\le D-y-1. \tag{3}
$$
Si $r<\tau$, la primera letra de $W_{R,\tau}$ pesa a lo sumo lo que la primera de $V_R$.

Los cortes pueden ser iniciales o finales. Las letras de igual peso solo desempeñan papeles numéricos en estas palabras. Se puede cambiar su identificación para cada par y cada comparación. Las caras que se utilizarán en un pegado son (2) y el caso $\tau=r$ de (3).

Se pegan primero las ramas de los hijos que no contienen letras altas fuera de su intersección con el nodo. Las demás se pegan a continuación. Durante la primera etapa mantendremos además una propiedad para todo par pendiente $S$ de pesos $m,H$ cuando $H>m$.

- La palabra $W_{S,\sigma}$ empieza por la lista ordenada de **todas** las letras de $Q$ de peso menor que $H$, salvo una letra de peso $m$.

Esta lista solo se refiere a la bolsa original del nodo. No impone nada a las letras de los hijos.

## 3. Comienzo en la bolsa sola

Colocamos los espesores en $y$. Sean $w_1=u\le\cdots\le w_n=K$ los pesos locales, $K=K_Q$, y $P_j$ la suma de las primeras $j-1$ letras. Como en Árboles de pares, §3, para (3) basta en cada $j=3,\ldots,n$ disponer de un corte que satisfaga
$$
 0\le P_j-q-d\le u,\qquad d=r-\tau.
$$
En la fila $j$ se tiene $x<P_j-u$ e $y<D-P_j$. En el tramo inicial dilatado, para un maximal con $x=(i+1)u-1$ usamos $j=i+3$, que da las mismas cotas. Para (2) sirve la misma regla con $d=0$ en el otro eje.

Si se puede escoger una letra de peso $K$ fuera de $R$, la identificamos en la palabra numérica con la última. Usamos las reglas de emisión de Árboles de pares, §3. Recordamos las verificaciones necesarias porque las cotas ahora son distintas. Se tiene
$$
 |d|\le\sigma-2m=H-m\le m,\qquad
 0\le\tau-K\le \sigma-K\le m.
$$
Para $d\le0$ se emite $K$ al leer las dos primeras letras y se retienen dos en todo momento, con prioridad a las leídas de $R$ y luego a las más livianas. La masa $b$ retenida está entre $2m$ y $r$ por el orden de los pesos. Así $0\le b-K-d\le\tau-K$. Esta palabra empieza por $K$, y para $d=0$ da también $V_R$.

Para $d>0$ se retiene primero una letra de peso $u$. Al llegar el primer miembro de $R$, de peso $v$, se lo retiene solo si $v\le u+d$, emitiendo la primera letra si era distinta. En otro caso se retienen ambos y se emite $K$. Al llegar el segundo miembro se retiene el par y se emite la letra de peso $u$ o la de peso $K$ que aún no se hubiera emitido. Se emiten directamente las restantes letras. Los déficits antes de reunir el par son $u-d$, $v-d$ cuando se retiene solo $v$, o $u+v-K-d$ cuando se retienen las dos letras. El último está entre cero y $\tau-K$ porque $v>u+d$, $K\le2u$ y $u+v\le r$. El déficit final es $\tau-K$.

Si la única letra de peso máximo pertenece al par, necesariamente $K=H$ y el par tiene pesos $m,H$. Omitimos la primera y la última letras en el orden de inserción. El corte de las primeras $j-2$ letras restantes tiene déficit $m-d$, entre cero y $m$ pues $r=\sigma$. Esta palabra sirve también para $V_R$. En este caso no hay letra alta fuera de $R$.

Finalmente, para la propiedad adicional de $S$ de pesos $m,H$ con $H>m$, podemos escoger $W_{S,\sigma}$ de manera especial. Omitimos la primera letra de peso $m$ y sustituimos la primera letra de peso $H$ por la última letra de peso $K$, trabajando en la lista interior $w_2,\ldots,w_{n-1}$. Si la de peso $H$ es ya la última, dejamos esa lista interior. Los déficits son $m$ antes de la sustitución y $\sigma-K$ después. Esta elección tiene exactamente el comienzo solicitado. Solo modifica la palabra en $r=\tau$, por lo que no altera la condición sobre primeras letras cuando $r<\tau$.

## 4. Elementos comunes del pegado

Añadimos a $A$ la rama completa $B$ de un hijo. La intersección $S$ es la de las bolsas de la arista, por la conexión de los nodos de cada punto. Ninguna recta de tres o más puntos usa ambos lados exclusivos. Sean $s$ la masa de $S$, $a=d_A-s$, $b=d_B-s$ y $D=a+b+s$. Se tienen $a,b\ge2m$.

El pegado de Dos caras con
$$
 U=W^A_{S,s},\qquad V=V^B_S
$$
da el certificado puro. Las piezas exteriores son $G_A+b e_z$, $G_B+a e_x$ y la altura en el rectángulo central $x<a,z<b$ es $D-E_U(x)-E_V(z)$, donde $E$ da el corte siguiente estricto. Denotamos por $v$ la primera letra de $V$, usando su peso como valor.

Queremos conservar (3) para el par $R$ del nodo. Tomaremos una palabra de $A\setminus R$, seguida de $W^B_{S,\tau}$. A veces adelantaremos la primera letra de esta segunda lista a la primera. La unión de ambas listas representa exactamente el complemento de $R$, incluso si $R,S$ se cruzan. Bastarán los controles siguientes.

1. **Pieza de $A$.** Cualquier orden de la lista total sirve aquí. Se tiene $x<a$ por la cara de $A$ para $S$ y $D-y-1\ge x+b+2$ por pureza antes del traslado. Hay un corte que supera $x+\tau-r$ porque $d_B\ge\tau$ y $x<a$. Si la cantidad es negativa usamos el cero y en otro caso el primer corte que la supera. Entonces $q+r-\tau\le x+2m$ por el máximo global de las letras y $r-\tau\le m$.
2. **Pieza de $B$.** Un corte $q'$ de $W^B_{S,\tau}$ da el corte $q=a+s-r+q'$ de la concatenación. Así $q+r-\tau=a+q'+s-\tau$, como requiere (3) en la pieza trasladada. Si se adelanta la primera letra, todos los cortes con $q'>0$ siguen estando disponibles, con esos mismos valores. Solo haremos esto cuando $s<\tau$, en cuyo caso el corte cero no puede servir en (3) en $B$.
3. **Rectángulo central.** Para cada corte positivo $t$ de $U$ basta encontrar un corte $q$ de la nueva palabra con
$$
 0\le q+r-\tau-t\le v. \tag{4}
$$
En efecto $t=E_U(x)>x$ y $D-y-1\ge t+E_V(z)\ge t+v$.

## 5. Hijos sin letra alta fuera del par

Aquí la bolsa del hijo tiene máximo al menos $H$, de modo que $S$ tiene necesariamente pesos $m,H$, con $s=\sigma$ y $H>m$. La palabra $U$ empieza por la lista de pesos menores que $H$ de $Q$ salvo una $m$. Usaremos (4) incluso con $m$ en lugar de $v$.

Si $R$ es también de pesos $m,H$, tomamos $U$ en la primera lista de la concatenación. La diferencia de (4) es $\sigma-\tau\in[0,m]$. Se conserva la propiedad adicional para los próximos hijos de esta etapa.

En los otros casos escribimos los pesos de $R$ como $l\le h<H$. Hay que sustituir $l,h$ por $m,H$ en el inventario de $U$. Cuando $l=m$ basta sustituir $h$ por $H$. Los pesos que hay que quitar se encuentran en el tramo inicial ordenado de $U$, incluso si $l=h=m$, pues en ese caso había al menos dos letras de peso $m$ en $Q$.

**Si $r\ge\tau$**, conservamos las posiciones. Para $l=m$ hacemos la única sustitución. Antes y después se obtienen las diferencias $r-\tau$ y $\sigma-\tau$, en $[0,m]$. Para $l>m$ elegimos una posición de $l$ anterior a una de $h$ en el tramo indicado. Si $m+h-\tau\ge0$ sustituimos la primera por $m$ y la segunda por $H$. La diferencia intermedia es $m+h-\tau\le r-\tau$. Si $m+h-\tau<0$ hacemos las sustituciones en el otro orden de pesos, primero $H$ y después $m$. La diferencia intermedia es $H+h-\tau\ge0$ y es menor que $H-m\le m$.

**Si $r<\tau$**, adelantamos $H$ al primer lugar de la lista de $A\setminus R$ y eliminamos la antigua $h$, de índice $j$ en $U$. Si $l>m$ sustituimos además una $l$ de índice $i<j$ por $m$. Usamos el corte del mismo número de letras que el corte viejo. Para las primeras $k$ letras con $1\le k\le j$ la diferencia de (4), llamando $u_k$ a la letra de índice $k$ de $U$, vale
$$
 r-\tau+H-u_k
$$
menos $l-m$ únicamente si se hizo la sustitución adicional e $i<k$. Como $u_k\le h$, la diferencia es al menos $m+H-\tau\ge0$. No supera $H-m\le m$ porque $r-\tau<0$. Después de $j$ la diferencia es $\sigma-\tau$. La palabra comienza por $H$.

En todos estos casos se añade la segunda lista completa al final. Falta (2). Si $A\setminus R$ no tiene letras altas usamos $V\,V^A_R$ por transmisión. Si tiene una, movemos la primera letra $K'$ de $V^A_R$ al comienzo de esa concatenación. En la pieza de $A$ se conservan todos los cortes positivos de la antigua $V^A_R$ con el desplazamiento $b$. Para $z<b$, sea $t=E_V(z)$ y $t_0$ el corte inmediatamente anterior de $V$. El corte $K'+t_0$ está entre $t$ y $t+m$, pues $t-t_0<H\le K'\le2m$. Sirve en la zona central porque $E_U(x)\ge m$, y en la pieza de $B$ porque la cota de (2) para $B$ recibe una holgura $a\ge2m$. La nueva $V_R$ comienza por una letra alta cuando hace falta. Si $r<\tau$ la lista de (3) comenzó por $H$, como se requería.

## 6. Hijos con letra alta fuera del par

Ahora $v\ge H$. La transmisión directa $V\,V^A_R$ asegura (2) y el comienzo alto. Para (3), en $U$ sustituimos las letras de $R\setminus S$ por las de $S\setminus R$ en cualquier correspondencia biyectiva, sin mover las demás. Esto da la primera lista de la concatenación. Para cada índice $i$ de prefijo de $U$, incluido el cero, sea $d_i$ el valor de la diferencia de (4) usando en esta lista el prefijo de igual índice. Entonces $d_0=r-\tau$, $d_{\rm fin}=s-\tau$. En cualquier índice $d_i$ es la masa de un par de letras de pesos en $[m,H]$ menos $\tau$, pues en $R$ se efectuaron algunas de las sustituciones. Por eso
$$
 -m\le 2m-\sigma\le d_i\le 2H-2m\le H\le v.
$$

Tomamos cada tramo maximal de índices consecutivos con $d_i<0$, digamos del índice $j$ al $k$. Si no alcanza el final, la letra de índice $k+1$ de la primera lista es una de las sustituidas porque la diferencia vuelve a ser no negativa. Su peso está entre $m$ y $H$. La adelantamos inmediatamente después del prefijo de índice $j$. Si el tramo alcanza el final, adelantamos a esa misma posición la primera letra de $W^B_{S,\tau}$. En este caso $s<\tau$ y el peso adelantado está entre $m$ y $v$ por la condición inductiva sobre primeras letras.

Estas operaciones afectan a intervalos de letras disjuntos. En los índices del tramo se usa el antiguo prefijo de la primera lista más la letra adelantada. Es un prefijo de la nueva palabra y la diferencia aumenta en un valor entre $m$ y $v$, quedando en $[0,v]$. Fuera de esos tramos se conservan los prefijos originales, pues al terminar cada movimiento se han usado exactamente las letras del prefijo anterior de esa longitud. Queda probado (4). Si $r<\tau$ el primer tramo comienza en cero, de modo que la primera letra de la nueva palabra pesa a lo sumo $v$.

Así se mantienen las propiedades necesarias para pegar cualquier hijo posterior de esta etapa y para entregar la rama al nodo padre. La inducción desde las hojas hasta la raíz concluye la prueba. $\square$

[Revisión independiente](REVISION_ARBOLES.md) de la [primera versión](ARBOLES_PARES.md), la [extensión sin punto privado](ARBOLES_SIN_PRIVADO.md) y el [corolario con giro](ARBOLES_GIRO.md).
