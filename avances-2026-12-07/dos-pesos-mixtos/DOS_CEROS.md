# Dos residuos nulos al liberar parejas mixtas inferiores

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Alcance

Tomamos las clases, los pesos y las cantidades de Mixtas constantes. Suponemos
$$
 Z=as-\Delta,\qquad s\ge2,\qquad
 \Delta=2d+\epsilon,\quad 0\le\epsilon\le1,\quad 0\le\Delta<2a .
$$
Escribimos $P_i=aq_i+m_i$ con $0\le m_i<a$. En esta nota se pide
$$
 R_i=b_i-s-2q_i=0\qquad(i=B,C).
$$
Ordenamos los dos $m_i$ como $m\ge n$, indistintamente de sus pesos. Ponemos
$$
 E=m+n,\qquad D=a-1-2(q_B+q_C),\qquad
 f=\left\lfloor\frac{Da/2-E}{3}\right\rfloor .
$$
El recuento de pares reales da
$$
 U_i+m_i\le d,\qquad F\le f,\qquad D\ge0.
$$

**Proposición.** El vector $h$ del dual de la expansión es una O-sucesión pura si $D=0,1,2,4$. La entrada usa el lema de Dos primeras. Los pagos en capacidades complementarias y las activaciones proceden de Mixtas constantes. Aquí se precisa la oferta cuando dos parejas $X=[BC]$ ocupan inicialmente las letras que necesitamos para los pagos.

## 2. Dos zonas de letras superiores

Si $a=1$ entonces $U_i=m_i=F=0$ y $q_i=0$. Basta pedir en la única fila $s-\Delta$ mixtas y el resto sueltas por Dos primeras. A partir de aquí $a\ge2$.

Supongamos primero $\Delta\le2a-2$. Pedimos a Dos primeras la fila inicial con $s$ parejas $X$, todas al principio, y los $q_i$ pares puros de cada color, abiertos. Apartamos al principio dos de las $X$. Cada par puro $ii$ abierto tiene asignadas dos llegadas de $A$ en orden $i,A,A,i$, con inserciones en su lugar al llegar. Usualmente pagan desde que entran emparejándose con las dos letras exteriores. También podrán emparejarse entre sí o quedar sueltas. Llamamos permanentes a estos lugares. Las $D$ letras $A$ restantes se reparten entre dos zonas, una a la izquierda de las dos $X$ y otra a la derecha, antes del resto de la lista.

Tomamos
$$
 y=\max(d-n,\Delta-a+1),\quad z=\Delta-2y,\quad H=y+z .
$$
Se tiene $0\le y\le d$, $z\ge0$ y $H\le a-1$. Como $\max(U_B,U_C)\le d-n$,
$$
 H\ge\min(a-1,d+n+\epsilon)\ge\min(a-1,E).
$$
En particular $H\ge m$. Las dos $X$ se conservan hasta las últimas $H$ filas. En $z$ de estas se usa $B\,X\,C$ y en las $y$ restantes se usa $B\,B\,C\,C$. Se han retirado $z+2y=\Delta$ parejas mixtas. La letra inferior exterior de cada lado puede emparejarse con la $A$ contigua de su zona. A esta posibilidad la llamamos pago en ese lado. Se hacen a lo sumo $m_i$ pagos en cada lado, en filas distintas para ese color.

**Elección de las filas.** En los casos de dos zonas activas ambas tienen cantidades impares de letras. Tomamos los $m,n$ pagos incluyendo la última fila en ambos lados si $n>0$. Escribimos $r=d-y$, de modo que $0\le r\le n$ y $z=2r+\epsilon$. Si $r>0$, elegimos $r$ pagos de cada lado incluyendo el último. En conjunto ocupan a lo sumo $2r-1$ filas. Pedimos ahí $B\,X\,C$ y también en la primera de las $H$ filas. Completamos hasta $z$ de cualquier modo. Cuando $r=0$ y $z>0$ se usa directamente la primera fila. Así, en cada lado quedan al menos $y-(m_i-r)=d-m_i$ oportunidades de pareja pura. Los pagos que se hacen íntegramente en un permanente en §3 son una excepción a la regla de ambos lados activos. En ese caso podemos elegir $y=d$ y hacer los pagos del único lado activo en las últimas filas. Con $z=0$ y un solo lado activo, si su primera llegada coincide con la primera de las $d$ filas pedimos un pago allí, en vez de uno posterior si es necesario.

Las ventanas entre los niveles $XX$ y $B\,X\,C$ salen del orden maestro sobre $B,C,B,C$. Entre $B\,X\,C$ y $B\,B\,C\,C$ se usa el orden maestro sobre $B,B,C,C$. La orientación interna de la $X$ intermedia se cambia sin alterar cortes. Si $z=0$ se pasa directamente a $B,B,C,C$. El único corte viejo que no está cubierto por el orden maestro es el de en medio de $XX$. Si la llegada es por la derecha, ese corte usa la frontera entre las dos $B$ y las dos $C$, con diferencia $\beta-\gamma$. Si es por la izquierda, pedimos un pago de $B$ en esa fila. El corte tras la primera $B$ queda entonces presente y la diferencia es $\alpha-\gamma$. Si $z=0$ y los dos lados están activos, se tiene $d=a-1$, pues $y=d$ y $n>0$. La primera llegada a la izquierda que coincida con la conversión será entonces la primera letra de su zona. Podemos pedir ahí el pago de $B$ por la prioridad a las filas impares de §4. Si no hay ningún pago $B$, damos las letras libres de su zona a una cola independiente a la derecha. Toda llegada permanente es por la derecha.

Si $\Delta=2a-1$, pedimos inicialmente $s-2$ parejas $X$. Las dos cantidades puras son pares positivas y se elige una frontera entre dos pares puros $BB,CC$, en cualquier orden. Reservamos esos pares, usando los otros para los lugares permanentes. En las primeras $a-1$ filas se usa la lista $B,B,C,C$ y en la última $B,X,C$, o las reflejadas si hace falta. Las zonas laterales se establecen junto a los dos pares elegidos. Rige siempre el orden maestro. Aquí $H=a-1$ y aun descartando la última fila queda para $U_i$ una capacidad de al menos $a-1-m_i=d-m_i$.

## 3. A lo sumo dos capacidades libres

Con $D=0$ los pagos permanentes por capacidades complementarias ya cumplen todo. No hay demanda residual ni interna. Con $D=1$ escribimos $a=2h$. Si $a=2$, se puede hacer a lo sumo un pago total y no se exige ninguna pareja interna. En otro caso hay un lugar permanente. Sea $r$ el residuo de su color y $r'$ el del otro. Se tiene $r+r'+3f\le h$.

Si $0<r+2f<h$, damos a ese lugar las capacidades $h+r+2f,h$ y a la zona de $r'$ la capacidad $h-r-2f\ge r'$. El resto son complementarias. En el lugar distinguido hacemos $f$ parejas internas en las últimas $h$ filas. Las dos letras pagan al color del lugar desde su llegada, salvo en esas $f$ filas. Quedan $a+r$ pagos. Si $r+2f=0$ basta usar todos los lugares permanentes con complementarias y la zona restante con $h$. Si $r+2f=h$, forzosamente $f=r'=0$. Usamos la misma regla con $r-1$ en vez de $r$ en el lugar distinguido y pagamos la unidad faltante en el lado de ese color con la capacidad uno. Se conservan los cupos puros según la regla de filas de §2.

Con $D=2$, $a$ es impar y $E\le a$. Si $m=n=0$ usamos $\lfloor a/2\rfloor,\lceil a/2\rceil$ para activaciones internas en una cola. Si $m>0$ elegimos dos capacidades distintas $w>v$ para los lados de $m,n$.

- Si $m>n>0$ usamos $w=m,v=n$.
- Si $m=n>0$ usamos $w=m+1,v=m$.
- Si $n=0$ usamos $w=\max(2,m),v=1$.

Ambas son positivas, $w+v\le a$ y $\lfloor(a-w-v)/2\rfloor\ge f$. En efecto, la pérdida $w+v-E$ es cero o uno, salvo $m=1,n=0$ en que es dos y $a-E$ es par. Con pérdida dos y $a-E=2$ o 4 se comprueba directamente la desigualdad. Para $a-E\ge6$ es inmediata. Si $m=n>0$ damos $w$ al lado de $C$. Se pagan las cantidades residuales en las últimas $m,n$ filas, respectivamente, con la salvedad del §2 para la caída directa. Si $n=0$, $m=1$ y $w=d=2$ en el lado de $B$, se paga en la fila 2 de la numeración inversa. Si $n>0$ y $z=0$, la caída directa está en $d=a-1$. Toda llegada izquierda en esa fila paga allí, pues $w=m$ salvo en el empate que asigna $w$ a la derecha.

**Compensación en los permanentes.** Quitamos $w,v$ y emparejamos los extremos de la lista restante, de tamaño $a-3$. Cada par tiene suma $a+e$ con $e=0,1,2$. Todos los unos forman un tramo. En efecto, con $a=2h+1$, si $w\le h$, en los pares de índice $1\le j\le h-1$ el miembro mayor es $a-j$. El menor es $j$ antes de $v$, $j+1$ desde $v$ hasta $w-2$ y $j+2$ desde $w-1$. Si $w>h$, se quitó un miembro de cada mitad. El menor del par de índice $j$ es $j+\mathbf1_{j\ge v}$ y el mayor es $a-j-\mathbf1_{j\ge a-w}$. Vale $v\le a-w$.

Intercambiamos los miembros mayores de cada dos pares vecinos dentro del tramo de unos, sin repetir índices. Las sumas $a+1,a+1$ pasan a $a,a+2$. Queda a lo sumo un uno. Como la suma de los excesos es $a-w-v$, hay $\lfloor(a-w-v)/2\rfloor$ doses. En cada uno se usa una activación interna en la última fila. En el posible uno se omite uno de los pagos en esa fila. Los pares permanentes dan exactamente $a$ pagos cada uno. Si sobran activaciones internas se abren sin reponer pagos. Esto vale también para las demás construcciones.

## 4. Cuatro capacidades libres

Ahora $D=4$ y $a=2h+1$ con $h\ge2$. Asignamos dos capacidades bajas distintas entre 1 y $h$ y sus dos complementarias. Se reservan todas las demás capacidades para los pares permanentes complementarios, sin modificar su uso. Salvo en el último caso, dedicamos una capacidad $w_m\ge m$ al lado de $m$ y las tres restantes $x>y'>v$ al lado de $n$, con $x\ge n$. El lado de $m$ puede elegir $m$ de sus últimas $\min(w_m,H)$ filas. Si $m>0$ se incluye la última.

Para el lado de $n$ hay una pareja $AA$ disponible en $y'$ filas antes de los pagos. En las últimas $H$ filas, el número con cantidad impar de letras presentes en esa zona vale
$$
 O=\min(x,H)-\min(y',H)+\min(v,H).
$$
Damos prioridad a esas filas para los $n$ pagos. Incluimos la última cuando $n>0$. En cada una de ellas el pago no cuesta una pareja, pues queda disponible un segmento de longitud par. Si la primera llegada de esa zona coincide con la caída directa de las dos $X$ y hay que pagar allí, también es una fila impar. En ese caso no se exige incluir además la última, pues $z=0$. La oferta es $y'-\max(0,n-O)$.

- Si $m<h$, sea $b_0=\max(1,m)$. Tomamos bajas $b_0,b_0+1$ y $w_m=b_0$. La terna restante es $a-b_0,a-b_0-1,b_0+1$. Hay $O\ge n$ y $a-b_0-1\ge\lfloor(2a-E)/3\rfloor$. Para $m=0$ basta $a\ge5$ y para $m>0$ basta $a\ge2m+1$.
- Si $m=h$, tomamos bajas $h-1,h$ y $w_m=h$. La terna es $h+2,h+1,h-1$. Se tiene $O\ge n$, pues para $n=h$ llegamos a $H=2h$ y en otro caso basta la última capacidad truncada. La oferta $h+1$ alcanza para $f$.
- Si $m=h+1$, usamos las mismas bajas y $w_m=h+1$. La terna es $h+2,h,h-1$. Para $n\le h$ se tiene $O\ge h$ porque $H\ge h+1$. Para $n=h+1$ vale $H=2h$ y $O=h+1$. Basta la oferta $h$.
- Si $m>h+1$ y $m>n$, ponemos $t=a-m$, $w=\max(t+1,f)$. Se tiene $1\le t<w\le h$. Elegimos bajas $t,w$ y $w_m=m$. La terna es $a-w,w,t$. Se cumple $H\ge m>a-w$ y $O=a-2w+t$. Para $w=t+1$ tenemos $n\le a-w$ y $n+f\le a-1$ porque $m=a-t$ y $f=\lfloor(a+t-n)/3\rfloor$. Para $w=f$ se tiene $n+3f\le a+t$ y por tanto $n\le a-w$. En ambos casos $n+f+w\le a+t$. Esto y $w\ge f$ implican $w-\max(0,n-O)\ge f$.
- Si $h+1<m=n\le a-2$, sea $t=a-m\ge2$. Tomamos bajas $t-1,t$ y $w_m=m+1$. La terna es $m,t,t-1$. Como $H\ge m$, $O=m-1$ y la oferta es $t-1\ge\lfloor2t/3\rfloor=f$.

**Ambos residuos son $a-1$.** Tenemos $d=a-1$, $U_B=U_C=0$ y $f=0$. Usamos $a-1,a-2,2,1$. Los dos primeros pagan desde sus llegadas un pago de cada color, empezando por $B$. Si $\epsilon=0$, en la última fila introducimos la letra de capacidad uno entre los dos pares liberados para hacer el pago extra de $C$ con su segunda letra. La llegada de capacidad dos queda en una cola a la derecha. La caída inicial directa a $B,B,C,C$ funciona con el primer pago de $B$.

Si $\epsilon=1$ en este caso particular, usamos $s-1$ parejas $X$ en la primera fila y $s-2$ en todas las restantes. Los dos inventarios puros iniciales tienen $2q_i+1$ letras. Además de los permanentes, elegimos la suelta de cada color para los pagos desde las dos primeras llegadas. Una de las $X$ iniciales se abre al pasar a la segunda fila y queda disponible su letra $C$ para el pago adicional de la capacidad uno en la última fila. No hay que activar parejas puras y todas las inserciones son de orden maestro.

## 5. Cierre y límite

La elección de los lugares y de las parejas en los intervalos es virtual, como en Mixtas constantes. Podemos abrir cualesquiera de las parejas puras disponibles y las parejas internas sobrantes. Al pagar exactamente todos los tipos, la serie y la pureza se siguen por Dos primeras y Todos los tipos. Esta prueba no trata $D=3$ ni $D\ge5$.

[Revisión independiente](REVISION_DOS_CEROS.md). Usamos [Dos primeras](DOS_PRIMERAS.md), [Dos arriba](DOS_ARRIBA.md) y [Mixtas constantes](MIXTAS_CONSTANTES.md).
