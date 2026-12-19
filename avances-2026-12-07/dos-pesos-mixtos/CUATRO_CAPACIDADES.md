# Hasta cuatro capacidades libres con clases inferiores de igual paridad

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Alcance y recuentos

Adoptamos las hipótesis y los símbolos de [Paridad inferior](PARIDAD_INFERIOR.md), §§1 y 2. En particular las clases son $A,B,C$ con tamaños $a,b,c$, pesos $\alpha\ge\beta\ge\gamma>0$ y $b\equiv c\pmod2$. Las rectas contenidas en $C$ son arbitrarias, las demás tienen a lo sumo tres puntos. Consideramos $Z=\#ABC>0$, porque el caso cero está en [Mixtas constantes](MIXTAS_CONSTANTES.md). Sea $s$ el menor entero de la paridad de $b,c$ con $as\ge Z$. Sean
$$
 P_i=aq_i+m_i,\qquad 0\le m_i<a,\qquad
 R_i=b_i-s-2q_i,\qquad D=a-1-2(q_B+q_C),\qquad \Delta=as-Z,
$$
donde $i=B,C$, $b_B=b$, $b_C=c$, $P_i=\#AAi$, $U_i=\#Aii$, $F=\#AAA$. Ordenamos los residuos como $m\ge n$ y ponemos
$$
 E=m+n,\qquad S_0=Da/2-E,\qquad f=\lfloor S_0/3\rfloor.
$$
Los recuentos de pares dan $D\ge0$, $R_i$ pares no negativos,
$$
 U_i+m_i\le aR_i/2+\lfloor\Delta/2\rfloor,\qquad F\le f. \tag{1}
$$

**Proposición.** Para $D\le4$ el vector $h$ del dual de la expansión es una O-sucesión pura. No se exige una cota en $Z$ aparte de las que imponen las hipótesis de rango tres.

Usamos el [apéndice de tres capacidades](TRES_CEROS.md) en la parte de $D=3$ con $s\ge2$ y $\lfloor\Delta/2\rfloor\ge m\ge n\ge a/2$. El caso de dos $R_i$ nulos para $s\ge2$ y $D\ne3$ también está en [Dos ceros](DOS_CEROS.md). En particular, las dependencias de estos dos textos respecto de Paridad inferior son sus definiciones y la regla de las filas, sin usar la conclusión de aquel teorema.

Si $a=1$ se tiene $P_B=P_C=F=0$. La única fila de la clase superior se pide directamente a [Dos primeras](DOS_PRIMERAS.md) con $Z$ mixtas y $U_i$ parejas puras. Hay lugar por el emparejamiento del único centro. Suponemos en adelante $a\ge2$.

Numeramos las filas desde el final. La letra de capacidad $w$ está en las filas $[1,w]$. La fila inicial tiene índice $a$. Las capacidades son $1,\ldots,a-1$. En cada uno de $q_i$ lugares permanentes del color $i$ se insertan dos letras en el orden $i,A,A,i$, omitiendo las ausentes. Si las capacidades suman $a$, se paga desde cada llegada por su extremo. Si suman $a+2$ o $a+1$, en la última fila se hace un $AA$ o se omite un pago, respectivamente. En todos estos casos el permanente da $a$ pagos. Las modificaciones que dan otras cantidades se especifican abajo. Una letra sobrante o un tramo dedicado únicamente a $AA$ puede ir en una cola separada a la derecha.

Las letras de un tramo mantienen un orden fijo, con inserción en el lugar correspondiente. Un pago exterior retira una letra extrema y el resto sigue consecutivo. Las aperturas y los cierres disjuntos son compatibles por el orden maestro de Mixtas constantes. Si se ofrecen más de $F$ parejas internas, se abren las sobrantes sin reponer pagos.

## 2. Cómo interpretar los calendarios

### Una mixta

Para $s=1$ sea $d=\Delta=a-Z<a$. Usamos la entrada $LXS$ de [Dos lados](DOS_LADOS.md), con $L=[BB]$, $S=[CC]$, $X=[BC]$ y la omisión correspondiente cuando faltan letras puras. Abrimos la mixta en las últimas $d$ filas. Los tramos se intercalan a sus lados, entre la mixta y la pareja exterior correspondiente. Definimos
$$
 G_i=\max(0,U_i+m_i-aR_i/2)\le\lfloor d/2\rfloor.
$$
Cuando $G_i\le m_i$, basta realizar al menos $G_i$ pagos de ese color en la letra liberada, o cubrirlos con pagos adicionales de un permanente sin tocar las parejas no seleccionadas. Los demás pagos residuales cuestan a lo sumo un lugar puro cada uno. Si $R_i=0$ se tiene $G_i\ge m_i$. Para $G_i\le m_i$ con $R_i=0$ se harán todos los pagos residuales sobre la liberada o en el permanente.

Si $G_i>m_i$ se tiene $q_i>0$, pues el emparejamiento de cada centro da $U_i\le a\lfloor b_i/2\rfloor$. En este caso todos los pagos residuales se hacen en la letra liberada o en un permanente, y hay que recuperar $G_i-m_i$ lugares puros. Con un permanente ordinario de capacidades complementarias sirve el traslado de [Paridad inferior, §3](PARIDAD_INFERIOR.md), que recordamos. Con $w>v$, desde fuera hacia dentro ponemos
$$
 A_v, i_1,i_2,A_w,\ W_i,\ i_3,
$$
donde $W_i$ es el tramo e $i_3$ la liberada. En toda fila con $i_3$ disponible, $A_w$ presente, $A_v$ ausente y sin pago del tramo, trasladamos el pago habitual de $A_w$ a la última letra del segmento $A_w W_i$, que paga en $i_3$. El resto de ese segmento conserva la oferta anterior de $AA$. Queda libre $i_1i_2$ en esas filas y antes de ambas llegadas. Se obtienen al menos
$$
 a-w+\max(0,\min(d,w)-v)-m_i\ge\lfloor d/2\rfloor-m_i
$$
lugares si $w+v=a$.

Para los permanentes de suma $a+e$, $0\le e\le2$, de los §§3 y 4 también daremos una comprobación sin traslado. Si el tramo tiene capacidad máxima $t\le m_i+1$ (cero cuando está vacío), usamos desde fuera $i_1,A_w,A_v,i_2,W_i,i_3$. Antes de la llegada de $A_w$ se tiene $i_1i_2$. Entre las llegadas, mientras $W_i$ está vacío y $i_3$ disponible, se tiene $i_2i_3$. El total es al menos
$$
 a-w+\max(0,\min(d,w)-\max(v,t)). \tag{2}
$$
La cota geométrica (2) es válida con cualquier suma de capacidades. Ahora usamos $w+v\le a+2$. Para $t\le v$, si $d\le w$ esto es al menos $\max(1,d-2)\ge\lfloor d/2\rfloor$. Si $d>w$ vale $a-v\ge\lfloor d/2\rfloor$ ya que $v<w$ y $w+v\le a+2$. Para $t>v$ se obtiene al menos $\min(a-t,d-t+1)\ge\lfloor d/2\rfloor-m_i$. Así se conserva el cupo puro aun cuando en la última fila se use el exceso para $AA$.

### Dos mixtas

Para $s\ge2$ ponemos $\Delta=2d+\epsilon$, $\epsilon\in\{0,1\}$, $0\le d<a$. Si ambos $R_i$ son positivos y $\Delta\le2a-2$, aplicamos directamente §7. En los demás casos $n\le d$ por (1) o por $d=a-1$. Si $m>d$, el color de $m$ tiene $R_i\ge2$ y su pareja pura exterior se deja sin seleccionar para permanentes.

Usaremos el siguiente calendario, adaptado de Dos ceros, para los casos con un solo pago por lado y fila. Si $\Delta\le2a-2$ y hay pagos **en ambos tramos**, elegimos
$$
 y=\max(d-n,\Delta-a+1),\qquad r=d-y,\qquad
 z=2r+\epsilon,\qquad H=y+z=\min(a-1,d+n+\epsilon).
$$
Se tiene $0\le r\le n$, $H\ge\min(a-1,2n)$. Si $m\le d$, basta la entrada con $XX$ al principio, con todas las llegadas permanentes a la derecha. Si $m>d$ usamos $LXXS$ de Dos lados. En las primeras $a-H$ filas se conserva $XX$. En las restantes usamos $z$ veces $BXC$ y $y$ veces $BBCC$. El descenso total es $2y+z=\Delta$. Las dos letras exteriores de ambos bloques permiten pagar por el lado de las mixtas. Las transiciones de $XX$ a $BXC$ y entre $BXC$ y $BBCC$ se comprueban por el orden maestro sobre $BCBC$ y $BBCC$, cambiando la orientación interna de la mixta cerrada.

Para el menor se harán los $n$ pagos en $[1,H]$. Para el mayor se harán allí al menos $r$ pagos y todos los $m$ si $m\le d$. Cuando $m>d$ los pagos anteriores se hacen sobre la pareja pura exterior. Si $r>0$, elegimos $r$ filas de pago de cada lado, con al menos una en común, todas en $[1,H]$. En la unión, de tamaño a lo sumo $2r-1$, y en la fila $H$ pedimos $BXC$. Completamos hasta $z$ de cualquier modo. Si $r=0$ y $z=1$, se usa $BXC$ en $H$. Al menos $r$ de los pagos de cada color no gastan pareja pura. Así se conservan al menos
$$
 aR_i/2+y-(m_i-r)=aR_i/2+d-m_i
$$
lugares. En general la fila común será la última. Explicitamos las excepciones.

Si $z=0$ y $n>0$, necesariamente $d=a-1$, luego $m\le d$. Se pasa directamente de $XX$ a $BBCC$. El corte viejo entre las dos mixtas alcanza el corte tras $BB$ con diferencia $\beta-\gamma$ si la llegada es por la derecha. Si es por la izquierda pedimos un pago sobre la primera $B$ en esa fila. El corte tras ella da diferencia $\alpha-\gamma$. Al ser la primera llegada, su fila es impar en el tramo. Los calendarios permiten ese pago como se especifica abajo. Los demás cortes se conservan por el orden maestro.

Cuando hay pagos **en un solo tramo**, usamos $y=d$, $z=\epsilon$, con todas las mixtas al comienzo. Si el color del tramo dispone de pareja pura no seleccionada, puede cobrar íntegramente sobre ella en el resto de la lista, dejando las liberadas para puros. Así todas las llegadas quedan a la derecha. Si $R_i=0$, ese tramo cobra en las últimas $d$ filas en las letras liberadas. El $BXC$ eventual se coloca en $d+1$. En la conversión directa pedimos el pago en la fila $d$ cuando allí entra por la izquierda una letra del tramo. En este uso el tramo tendrá una sola capacidad. Si hubiera varios pagos, sustituimos una de sus filas por $d$ cuando haga falta. Cuando no hay tramos que paguen, todas las llegadas quedan a la derecha. Una demanda residual absorbida por completo en un permanente no consume ninguna pareja pura no seleccionada.

Si $\Delta=2a-1$, usamos [Paridad inferior, §5](PARIDAD_INFERIOR.md). Se entra con $s-2$ mixtas y una frontera entre dos parejas puras, una por color, obtenida por [Dos arriba](DOS_ARRIBA.md). Se reservan esas parejas como las liberadas, manteniendo los tramos a sus lados exteriores. En la última fila se cierra una mixta entre sus letras interiores. Se conservan $d=a-1$ filas para las parejas puras y se admiten los pagos en sus letras exteriores hasta el final. Aquí usamos $H=a-1$. El §5 da la variante con dos pagos de un mismo color.

En todos los calendarios, si un tramo no tiene pagos se lo puede mover a la cola. Las reglas de esta sección se aplican con los residuos efectivamente cobrados en los tramos cuando el resto se cobra en un permanente.

## 3. Cero, una y dos capacidades

Si $D=0$ los residuos y $f$ son cero. Los permanentes complementarios bastan, con la recuperación del §2 si $s=1$.

**Una capacidad.** Sea $a=2h$. Tenemos $m+n+3f\le h$. Si $a=2$ basta el único pago posible. Para $h\ge2$, elegimos un permanente cuyo color tenga al menos dos permanentes si tal color existe. Sea $p$ su residuo y $r'$ el otro. Si $0<p+2f<h$, asignamos al permanente
$$
 w=h+p+2f,\qquad v=h,
$$
y al tramo restante $h-p-2f\ge r'$. Quedan parejas complementarias. El permanente hace $f$ parejas $AA$ en sus $h$ filas comunes y paga en todas las demás ocasiones. Da exactamente $a+p$ pagos. El tramo restante cobra sus $r'$ pagos en las últimas $r'$ filas, con la sustitución del §2 si es precisa. Para $p+2f=0$ no hay préstamo y el tramo usa $h$. Para $p+2f=h$ se tiene $f=r'=0$, basta dar $h$ al tramo de $p$ sin préstamo.

En el caso $s=1$ se usa la recuperación ordinaria cuando hay otro permanente del color prestamista. Si solo hay uno en ese color, la elección implica $h\le3$. El lugar prestado sin tramo da por (2)
$$
 h-p-2f+\max(0,\min(d,h+p+2f)-h)\ge \lfloor d/2\rfloor-p.
$$
Para $f=0$ basta el primer sumando. Para $f>0$ solo se tiene $h=3,p=0,f=1$ y $d\le5$, lo cual da la cuenta.

**Dos capacidades.** Sea $a=2h+1$. Si $m=n=0$ usamos $h,h+1$ en una cola para los $AA$. En otro caso usamos [Dos ceros, §3](DOS_CEROS.md). Retiramos dos capacidades $w>v$ para los tramos de $m,n$.
$$
 (w,v)=
 \begin{cases}
 (m,n)&m>n>0,\\
 (m+1,m)&m=n>0,\\
 (\max(2,m),1)&n=0.
 \end{cases}
$$
Cada lado paga en las últimas filas de su demanda, salvo la sustitución en una conversión directa del §2. Con $n>0$ se incluye la última si se necesita intersección. Con $s=1$ vale $t_i\le m_i+1$.

Se tiene $w+v\le a$ y $\lfloor(a-w-v)/2\rfloor\ge f$. En efecto la pérdida $w+v-E$ es cero o uno, salvo $m=1,n=0$, donde $a-E$ es par y la pérdida es dos. En ese caso la desigualdad es directa para $a-E=2,4$ y automática para $a-E\ge6$.

Para ver el pago en permanentes, se emparejan los extremos de la lista restante. En la pareja de índice $j$, $1\le j\le h-1$, la suma es $a+e_j$. Si $w\le h$ se tiene
$$
 e_j=\mathbf1_{j\ge v}+\mathbf1_{j\ge w-1}.
$$
Si $w>h$ se tiene $e_j=\mathbf1_{j\ge v}-\mathbf1_{j\ge a-w}$, con $v\le a-w$. Los excesos son cero, uno o dos, y los unos forman un tramo cuyos miembros altos son consecutivos. Se trasponen los altos de cada dos vecinos sin repetir posiciones. Cada par de unos pasa a cero y dos. Queda a lo sumo un uno y se obtienen $\lfloor(a-w-v)/2\rfloor$ doses. Con cada dos se hace un $AA$ en la última fila. Vale (2) para todas las parejas.

## 4. Tres capacidades con $n<h$

Sea $a=2h$, con $h\ge2$ y $q_B+q_C=h-2$. Salvo indicación se cobra en las últimas filas de cada demanda. Para $s=1$ esto permite tomar $\min(d,m_i)$ pagos en la liberada, con la recuperación del §2 cuando se necesita. Para $s\ge2$ con dos tramos activos se tiene $n\le H$, y si $m\le d$ también $m\le H$.

### Ambos residuos por debajo de $h$

Si $m=n=0$, el tramo único de capacidades $h+1,h,h-1$ da $h$ parejas internas. Si $m\ge2n$ y $m>0$, reservamos $m,h,a-m$. La primera va al mayor, las otras dos al menor. Se puede cobrar $n$ y hacer $f$ parejas internas en filas diferentes entre las últimas $h$, pues $n+f\le h$. Los demás permanentes son complementarios. Con dos tramos activos, ninguna de sus capacidades es $a-1$ en este caso.

Si $m<2n$ y $h\ge3$, elegimos un permanente de cualquier color con residuo $p$, y denotamos el otro residuo por $r'$. Se cumple $p+2f<a$ ya que $p<2r'$. Se tiene $1\le f<h$. Prestamos al permanente
$$
 W=a-f,\qquad V=p+f
$$
con $W>V$. El tramo del otro color usa $h$ para sus $r'$ pagos. Las dos capacidades complementarias de $W,V$ hacen $f$ parejas internas en una cola. La suma prestada da $a+p$ pagos.

Si $V=h$, hay coincidencia de capacidades. Para $f\ge2$ usamos en su lugar $W+1,V+1$. El permanente hace una pareja interna al final, conserva sus $a+p$ pagos y las dos complementarias hacen las $f-1$ parejas internas restantes. En ambos diseños las cinco capacidades son distintas, pues la mayor de las prestadas supera $h$, las prestadas tienen suma superior a $a$ y ninguna es $h$. El resto sigue agrupado en complementarias.

Si $s=1$, en la prestada no hay tramo residual. Para $V<h$, (2) con $t=0$ da al menos $\lfloor d/2\rfloor-p$, pues $W+V=a+p$ y si $d>W$ la cuenta vale $a-V$. Para $V>h$ basta $a-W=f>h-p$. En el caso corregido $V=h$, basta $f-1=h-p-1$ porque $d<a$.

La excepción $f=1,V=h$ requiere $h=3,p=r'=2$. Usamos $3$ para un lado y $4,2$ para el otro. El primero cobra en $1,2$, el otro en $2,3$ y el $AA$ en 1. Para $s=1$ hay al menos $\lfloor d/2\rfloor$ pagos tardíos en el segundo siempre que $d\ge2$, y si $d<2$ no se necesita ninguno. Para $s\ge2$, $d\ge2$, $H\ge4$ y la fila 2 da la intersección.

Si $h=2,m<2n$ se tiene $m=n=1$. Se usan $2$ por un lado y $3,1$ por el otro. Ambos cobran en la fila 2 y el $AA$ en 1. Si $s=1$ y $d<2$ hacen falta cero pagos tardíos. Para $s\ge2$ se tiene $H\ge2$. En la conversión directa con $d=3$ se puede cambiar el segundo cobro a 3 y ya no se pide intersección.

### El mayor alcanza o supera $h$

Primero $m>h$, $n\ge2$. Retiramos $m,n,1$, las dos primeras para los tramos y la última a la cola. Al emparejar los extremos de lo restante, los bajos y altos de índice $1\le j\le h-2$ son
$$
 j+1+\mathbf1_{j\ge n-1},\qquad
 a-j-\mathbf1_{j\ge a-m}.
$$
Los excesos son $0,1,2$. Se separan los unos en los dos intervalos $j<\min(n-1,a-m)$ y $j\ge\max(n-1,a-m)$, incluso si los límites coinciden. Trasponemos dentro de cada intervalo como en §3. La suma de los excesos es $S_0-1$. Quedan a lo sumo dos unos y se obtienen al menos $\lceil(S_0-3)/2\rceil$ parejas internas, suficiente para $S_0\ge4$. Para $S_0\le2$ no se requieren parejas internas.

Si $S_0=3$ hay dos posibilidades. Con $m=a-1,n=h-2$, los dos índices finales dan unos consecutivos en el mismo intervalo. Con $m=a-2,n=h-1$, retiramos $a-1,n,1$. Ahora $e_j=\mathbf1_{j\ge h-2}$. En el lado mayor la capacidad $a-1$ cobra todas sus filas salvo la última, donde se empareja con la de capacidad uno. El tramo menor cobra en $[1,n]$. Para $s=1$, $\max(0,d-1)\ge\lfloor d/2\rfloor$ y el mayor no necesita recuperación. Para $s\ge2$ se tiene $H=a-1$ si $m\le d$. Si $m>d$, hay al menos $r$ pagos del mayor en $[1,H]$ pues $H\ge\min(a-1,2n)$ y $n\ge2$. La intersección requerida se toma en la fila 2.

Si $m=h$ y $2\le n<h$, retiramos $h+1,n,1$. El lado mayor cobra en $2,\ldots,h+1$ y hace un $AA$ con la capacidad uno en la última. Las fórmulas de los bajos y altos se aplican con $h+1$ en lugar de $m$. El exceso es $1+\mathbf1_{j\ge n-1}$, con un solo tramo de unos. Se obtienen $1+\lfloor(S_0-2)/2\rfloor\ge f$ parejas internas. Para $s=1$, el mayor tiene al menos $\lfloor d/2\rfloor$ pagos tardíos. Para $s\ge2$ vale $H\ge h+1$ si $d\ge h$, mientras que si $d<h$ hay al menos $r$ pagos del mayor en $[1,H]$ por $H\ge\min(a-1,2n)$ y $n<h$. Se elige la intersección en la fila 2.

Ahora $n=0,1$ y $m\ge3$. Retiramos $m',1,2$ con $m'=\max(m,h+1)$. La primera cobra en las últimas $m$ filas, con la eventual sustitución de §2. Los excesos son $2-\mathbf1_{j\ge a-m'}$ y hay un único tramo de unos. Las capacidades $1,2$ hacen un $AA$ en la última fila y, si $n=1$, la capacidad 2 cobra en la penúltima. Se obtienen
$$
 1+\lfloor(S_0-3+n-(m'-m))/2\rfloor\ge f
$$
parejas internas. Para $m'=m$ usamos $S_0\ge h+1-n$ y para $m=h$ la oferta es $h-1\ge\lfloor(2h-n)/3\rfloor$ por $h\ge3$. Para $s=1$ el pago en 2 basta porque $d=0,1$ no exige pagos tardíos. Para $s\ge2,n=1$ hay intersección en 2 y $H\ge2$. Si $h=m=2$, tomamos 2 para el mayor. Las otras dos, $3,1$, hacen un $AA$ en la última fila y pagan el eventual $n=1$ en la penúltima. Para la conversión directa con $d=3$ puede cambiarse ese último pago a la fila 3.

En estas construcciones todos los permanentes admiten (2) cuando el color lo requiere. Cuando se usan tramos de más de una letra con permanentes complementarios también rige la recuperación ordinaria del §2. En la conversión directa con dos tramos activos, la capacidad $a-1$ del lado izquierdo, si existe, paga en su llegada con los ajustes indicados.

## 5. Tres capacidades con $n\ge h$

### Una mixta

Para $s=1$ ambos $R_i$ son positivos porque $\lfloor d/2\rfloor<h$. Cada lado tiene una pareja exterior sin seleccionar y no necesita recuperar puros en permanentes ordinarios.

Para $n=h$ retiramos $m,h,1$ si $m>h$, y $h+1,h,1$ si $m=h$. Denotamos por $m'$ la primera capacidad retirada. El lado menor recibe $h$, el mayor $m'$. Si $m'=m+1$ se hace un $AA$ en la última fila con la capacidad uno y se cobra en todas las demás filas de $m'$. En otro caso se cobra en todas las filas. Los restantes, emparejados por extremos, tienen excesos
$$
 1-\mathbf1_{j\ge a-m'},\qquad 1\le j\le h-2.
$$
Si $m>h$ dan $\lfloor(a-m-1)/2\rfloor\ge\lfloor(a-m)/3\rfloor=f$ parejas internas por transposición. Si $m=h$ la oferta total es $1+\lfloor(h-2)/2\rfloor\ge f$. Cuando se omite la última fila del mayor se conservan al menos $\lfloor d/2\rfloor$ pagos tardíos, pues $d-1\ge\lfloor d/2\rfloor$ cuando $d>0$ y $h>\lfloor d/2\rfloor$.

Sea ahora $n>h$. Si $f=0$, se usan las capacidades $m,h,a-m$. Las dos primeras pagan en los tramos de $m,n$ respectivamente. La última da los $n-h\le a-m$ pagos faltantes del menor en un auxiliar, por el extremo exterior de la pareja pura de ese color.

Si $f>0$, usamos la siguiente compensación. Escribimos
$$
 x=a-m,\qquad y'=a-n,\qquad t=n-h,\qquad S_0=x-t\ge3.
$$
Retiramos $m',n,t$ con $m'=m$ salvo que $m=n$, en cuyo caso $m'=m+1$. Sea $x'=a-m'$. Son capacidades distintas pues $0<t<h<n\le m$ y $x'\ge t+2$. Asignamos $m',n$ a los dos tramos y cobramos en las últimas $m,n$ filas. Al emparejar por extremos lo restante, los bajos y altos de índice $1\le j\le h-2$ son
$$
 j+\mathbf1_{j\ge t},\qquad
 a-j-\mathbf1_{j\ge x'}-\mathbf1_{j\ge y'-1}.
$$
En efecto $x'\le y'-1$ y el segundo salto descuenta que ya se retiró un alto. El exceso vale uno para $t\le j<x'$, menos uno para $j\ge y'-1$ y cero en las demás posiciones. El tramo de unos da al menos $\lfloor(S_0-1)/2\rfloor\ge f$ parejas internas al trasponer altos consecutivos.

Hay exactamente $t$ pares de suma $a-1$. Como $2t\le h-3$ por $n\le m$ y $S_0\ge3$, alguno de los colores tiene al menos $t$ permanentes. Le asignamos esos pares. Cada uno paga todas sus capacidades, faltando una unidad. La letra retirada de capacidad $t$ da las $t$ unidades en un auxiliar situado al otro lado de la pareja pura exterior de ese color. Puede pagar a la vez que el tramo, sobre la otra letra. El coste en activaciones puras de este auxiliar requiere atención, porque repone pagos permanentes.

Cada permanente deficitario da una activación pura en la fila inicial, antes de cualquier llegada. Son $t$ lugares y cubren por completo el coste posible del auxiliar. Los pagos ordinarios cubren las últimas $\min(d,m_i)$ filas del lado correspondiente y en particular permiten los $G_i$ pagos necesarios en la liberada.

### Dos mixtas

Si $d\ge m$, usamos [Tres ceros](TRES_CEROS.md). Su prueba deja intactas las parejas puras no seleccionadas de ambos colores y cubre también $\Delta=2a-1$. Si $d<n$ se aplica §7. Resta $n\le d<m$, con $m$ de un color $J$ con $R_J\ge2$. Llamamos $T$ al color de $n$. En particular $d<a-1$.

Si $n>h$, usamos $n$ para $T$ y $v=h,u=a-n$ para $J$. Si $n=h$, usamos $h$ para $T$ y $v=h+1,u=h-1$ para $J$. El resto forma pares complementarios. En ambos casos
$$
 u\le d,\qquad f<u,\qquad v+u=3h-n\ge m+3f.
$$
En el primer caso $3f\le 2h-n=u$. En el segundo $3f\le h$ y $h\ge2$. La capacidad $n$ paga en todas sus filas sobre el lado liberado de $T$. El tramo de $J$ queda entre su pareja exterior no seleccionada y la pareja liberada. Hacemos $f$ parejas internas en las primeras $f$ filas cronológicas de las $u$ comunes. Quedan $v-f$ oportunidades en la pareja exterior y $u-f$ simultáneas sobre la liberada. Alcanzan para $m$. Se incluye un pago sobre la liberada en la fila 1, pues $u>f$.

Entramos con $LXXS$, omitiendo la pareja exterior si falta en el lado $T$. Si $\epsilon=1$ usamos $BXC$ en la fila $d+1$ y $BBCC$ en las últimas $d$. Si $\epsilon=0$ usamos $BXC$ en $d+1$ y 1, y $BBCC$ en $2,\ldots,d$. El cobro simultáneo sobre ambas letras liberadas en 1 recupera la unidad de pareja pura por lado que se perdía al reducir de $d$ a $d-1$ el número de filas $BBCC$. Así nunca se necesita conversión directa en esta rama.

## 6. Cuatro capacidades

Sea $a=2h+1$ con $h\ge2$. Salvo en el máximo doble, elegimos dos bajas distintas entre 1 y $h$ y sus dos complementarias. El lado mayor recibe una capacidad $w_m\ge m$ y cobra en sus últimas $m$ filas. El menor recibe una terna $x>y'>v$ con $x\ge n$. En la conversión directa del §2 con $d=a-1$ se puede exigir un cobro en la llegada del tramo izquierdo si coincide con la conversión. Para el tramo mayor cambiamos una fila si hace falta. Para el menor esa llegada es impar y tiene prioridad como se explica abajo.

Para $s=1$ pedimos al menor al menos $b_0=\min(n,\lfloor d/2\rfloor)$ pagos en $[1,H]$, con $H=d$. Para $s\ge2$ y $n\le d$ pedimos $b_0=n$ con el $H$ de §2. Siempre $H\ge\min(2b_0,a-1)$.

El tramo menor tiene $y'$ posibilidades internas antes de pagar. Las filas impares totales y tardías son
$$
 O=x-y'+v,\qquad
 O_H=\min(x,H)-\min(y',H)+\min(v,H).
$$
Un pago en fila impar no cuesta un $AA$. La oferta tras los pagos puede hacerse igual a
$$
 y'-\max(0,n-O,b_0-O_H). \tag{3}
$$
En efecto, se toman primero hasta $b_0$ impares tardías, completando $b_0$ con pares tardías si hace falta. Luego se toman las demás impares y finalmente las pares hasta llegar a $n$. Hay suficientes filas tardías por $x\ge n$ y $H\ge b_0$. Si se necesita intersección en 1, se prioriza esa fila impar. Si se exige la primera llegada de la izquierda en la conversión directa de §2, entonces $H=a-1$ y no se pide a la vez la intersección. Si $n=0$ se puede desplazar la terna a la cola.

**$m<h$.** Ponemos $b_1=\max(1,m)$ y tomamos bajas $b_1,b_1+1$ con $w_m=b_1$. Queda $x,y',v=a-b_1,a-b_1-1,b_1+1$. Hay suficientes impares entre las últimas $v$ filas. La capacidad $y'$ alcanza $f$ por $a\ge2m+1$ si $m>0$ y por $a\ge5$ si $m=0$.

**$m=h$ o $h+1$.** Tomamos bajas $h-1,h$ y $w_m=m$. En el primer caso la terna es $h+2,h+1,h-1$, en el segundo $h+2,h,h-1$. Hay $O\ge n$ y $O_H\ge b_0$. Para $b_0\le h-1$ basta la última capacidad y si $b_0\ge h$ se tiene $H=a-1$. En ambos casos $y'\ge f$.

**$m>h+1$, $m>n$.** Sea $t=a-m$ y tomemos inicialmente $w=\max(t+1,f)$. Así $t<w\le h$. Elegimos bajas $t,w$ con $w_m=m$, quedando $a-w,w,t$. Tenemos
$$
 n\le a-w,\qquad n+f+w\le a+t. \tag{4}
$$
Si $w=t+1$, esto se deduce de $n\le a-t-1$ y $n+f\le a-1$ por $3f\le a+t-n$. Si $w=f>t+1$, se sigue de $n+3f\le a+t$. Por (4), $w-\max(0,n-O)\ge f$.

Si $b_0\le t$ o $H\ge a-w$, ya alcanza (3). Supongamos $b_0>t$ y $H<a-w$. Si $w=t+1$ se tiene $O_H=H-1\ge b_0$. Si $w=f>t+1$ y $b_0\ge f-t$, se tiene $H\ge2b_0\ge f$ y $O_H=H-f+t\ge b_0$.

Solo si $t<b_0<f-t$ y $w=f$ cambiamos la segunda baja a
$$
 w=f+b_0-t.
$$
Como $4b_0<a-2t$ por $3f\le a+t-n$ y $n\ge b_0$, se tiene $3w\le a+2b_0-2t\le3h$. Sigue valiendo (4) porque $b_0<f-t$ y $n+3f\le a+t$. Ahora $O_H\ge t$ y $w-(b_0-t)=f$. Esto prueba (3) en todos estos casos.

**$h+1<m=n\le a-2$.** Con $t=a-m$ tomamos bajas $t-1,t$ y $w_m=m+1$. Queda $m,t,t-1$, con $O=m-1$ y $O_H\ge\min(H,m)-1\ge b_0-1$. La oferta $t-1$ alcanza $\lfloor2t/3\rfloor$.

**$m=n=a-1$.** Usamos las capacidades $a-1,a-2,2,1$, con $f=0$. Si $s=1$ ambos $R_i$ son positivos. El primer tramo usa $a-1$, el segundo $a-2$ y se completa con 1 en un auxiliar exterior del segundo. Ambos tramos ofrecen al menos $\lfloor d/2\rfloor$ pagos tardíos. Para $s\ge2$ sirve [Paridad inferior, §§4 y 5](PARIDAD_INFERIOR.md) con la lista de capacidades centrales vacía. Damos $a-1$ al tramo $C$ y $a-2$ al $B$. Ambos cobran siempre, usando la liberada en los índices hasta $d$. Si $d\le a-2$ se aplica directamente §7.

Si $d=a-1$ y $\epsilon=0$, la primera llegada es por la derecha. En la última fila la capacidad uno se inserta entre las parejas liberadas y cobra en la segunda $B$. Si $d=a-1$ y $\epsilon=1$ se usa la entrada de §2 con $s-2$ mixtas y las parejas reservadas $BB,CC$ en ese orden, reflejando la entrada si es preciso. La capacidad dos se inserta entre las dos $B$, cobra en la segunda en la penúltima fila y queda suelta en la última, permitiendo el cierre de la mixta. La primera $B$ está ocupada en ambas filas, por lo que no se necesita la pareja pura ahí.

## 7. Cuando ambos lados pueden pagar temprano

Supongamos $s\ge2$, $\Delta\le2a-2$ y $R_B,R_C\ge2$. En particular esto incluye $n>d$. Usamos la construcción de [Mixtas constantes](MIXTAS_CONSTANTES.md) sobre la parte pura posterior a las $s$ mixtas iniciales y con demandas puras reducidas a
$$
 U'_i=\max(0,U_i-d).
$$
Se tiene $U'_i+P_i\le a(b_i-s)/2$ por (1) cuando $U_i\ge d$ y por $R_i\ge2,\ m_i<a$ en otro caso. Las cantidades $b_i-s$ son pares y el recuento interno de $A$ no ha cambiado. Todas las capacidades se insertan después de las primeras $s$ mixtas. Así el calendario de esa prueba, que usa solo estas desigualdades y la frontera entre parejas puras, conserva todos sus pagos.

En las primeras dos mixtas aplicamos el paso $XX$ a $BBCC$ en las últimas $d$ filas, con $BXC$ en la fila previa para $\epsilon=1$. En el paso directo la llegada está siempre a la derecha y el corte tras $BB$ sirve con avance $\beta-\gamma$. Hay $d$ oportunidades puras nuevas de cada color y se eligen exactamente $U_i-U'_i$. Si $\Delta=2a-1$, en cambio, se siguieron los calendarios precedentes con $d=a-1\ge m$ y entrada de $s-2$ mixtas, que también admiten ambos $R_i$ positivos.

## 8. Conclusión y alcance

Se conserva en cada caso el inventario inferior. Cada permanente y cada tramo tiene un orden definitivo y se omiten las letras aún ausentes. Las transposiciones de capacidades se hacen al elegir el reparto, antes de empezar las inserciones. Se eligen exactamente los $U_i$ cierres puros entre los disponibles y $F$ cierres internos. En las conversiones directas se respeta la apertura señalada, aun cuando se necesiten todas las demás parejas puras. Las cuentas de $P_i$ y $Z$ son exactas. El recuento de la serie y la pureza se deducen de [Dos primeras](DOS_PRIMERAS.md) y [Extremos](EXTREMOS_TIPOS.md).

Con el apéndice citado quedan cubiertos los valores de $D$ de §1. Esta construcción no resuelve por sí sola el caso de paridades inferiores distintas. $\square$

[Primera revisión](REVISION_CUATRO_CAPACIDADES.md) y [segunda revisión](REVISION_CUATRO_CAPACIDADES_B.md). La segunda detectó un salto en $m=h$ que cambió la asignación de capacidades del §4. Ambas verifican la corrección. [Resultado conjunto](TRES_PESOS_IGUAL_PARIDAD.md).
