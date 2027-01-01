# Dos tramos de pagos con una estación tardía por color

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado numérico

Sean $6\le D\le a-1$, $a-1-D$ par, $a-1\ge m\ge n\ge0$, $E=m+n$, $0\le d\le a$. Para cada una de las cantidades $z=m,n$ se pide pagar exactamente $z$ veces en su tramo. El tramo tiene un extremo temprano utilizable desde el comienzo y otro tardío utilizable solo en las últimas $d$ filas. Si el temprano falta se supone $z\le\lfloor d/2\rfloor$. Se exigen $0\le g_z\le\min(z,\lfloor d/2\rfloor)$ pagos en el tardío. Cada tramo puede albergar letras $A$ antes del lanzamiento tardío. Si $m=n=a-1$ suponemos que el segundo color tiene además un auxiliar exterior, disponible en la última fila.

**Lema.** Se pueden elegir $D$ capacidades enteras distintas entre 1 y $a-1$, formando un conjunto $W$ invariante por $w\mapsto a-w$, y distribuirlas entre los dos tramos y el eventual auxiliar para realizar también
$$
 F=\lfloor S/3\rfloor,\qquad S=Da/2-E
$$
pagos $AA$. Los pagos tardíos se pueden fijar exactamente en $g_z$ si hay estación temprana. Si no la hay se hacen todos en la tardía. Salvo el auxiliar se hace a lo sumo un pago de cada color por fila. Si $n=0$ el segundo tramo puede quedar vacío, y si $m=n=0$ basta cualquier tramo para $AA$.

Esto da una cuenta de aperturas. Si el temprano cuesta una pareja pura y el tardío ninguna, se pierden a lo sumo $z-g_z$ parejas puras. El eventual auxiliar forma parte de esa misma cuenta. Si falta el temprano no se pierde ninguna. Es un lema sobre tramos independientes. No demuestra por sí solo cómo abrir físicamente el extremo tardío entre dos filas.

## 2. Desviaciones

Numeramos las filas desde el final, del 1 al $a$. La capacidad $w$ está disponible en $[1,w]$. Cada tramo recibe un conjunto de capacidades y se mantiene en un orden fijo, restringido a las letras presentes. Cuando se paga un extremo se quita de la cuenta una de las letras exteriores del tramo. Las restantes siguen consecutivas.

Si en un tramo los tamaños son impares en $O$ filas y se paga en $z$ filas, de ellas $u$ de tamaño impar, quedan $L=O+z-2u$ filas con sobrante impar. Al ordenar las capacidades de mayor a menor, $O$ es su suma alternada, comenzando con signo positivo. Si $H$ es la capacidad mayor, se puede pagar siempre que $z\le H$ y $g_z\le\min(d,H)$, tomando $g_z=z$ si solo hay tardía. En efecto basta reservar esas filas finales y completar en las demás. En particular siempre
$$
 L\le O+z,\qquad L\le 2H-O-z.
$$
La segunda cota cuenta filas sin pago más filas pares dentro de las $H$ filas. Si al menos $\min(g_z,O)$ impares caen en las últimas $d$ filas, se puede obtener $L=|O-z|$ dando prioridad a impares. Si faltan $e$ impares para esa condición, basta $L\le|O-z|+2e$. En efecto cada pago final reservado que no puede ir en impar pierde a lo sumo una coincidencia. Siempre se pueden usar pagos tempranos en filas tardías.

Sumando en ambos tramos se ofrecen $(S-L_m-L_n)/2$ pagos internos. Una condición suficiente para alcanzar $F$ es
$$
 3(L_m+L_n)\le S+2. \tag{1}
$$
Por integridad de la oferta, $G\ge\lfloor S/3\rfloor$ equivale a $3G+2\ge S$. Al sustituir $G=(S-L_m-L_n)/2$ se obtiene $3(L_m+L_n)\le S+4$. Usaremos siempre la condición suficiente más fuerte (1).

Denotamos por $\pm j$ las capacidades $j,a-j$. En el reparto usual el primer tramo recibe $\pm1$ y el segundo todas las demás. Entonces $O_m=a-2$, con impares en $[2,a-1]$. Se alcanza
$$
 L_m=|a-2-m|\le a-m,
$$
porque entre las últimas $d$ filas hay al menos $\lfloor d/2\rfloor$ impares. En las construcciones de este reparto el segundo tramo tiene $H=a-2$.

## 3. Los extremos de la demanda

**Si $n=0$.** Todo $W$ se asigna al primer tramo. Desde $D=8$ tomamos $\pm1,\ldots,\pm\lfloor D/2\rfloor$ y el centro si corresponde. Basta $L_m\le a$ porque $S\ge3a+1$.

Para $D=6$ usamos $\pm1,\pm2,\pm3$. Las filas impares son $2,[4,a-3],a-1$, en total $a-4$. Cada par de filas consecutivas $[2j-1,2j]$ contiene alguna impar, contando hasta $\lfloor a/2\rfloor$ pares. Por tanto $L_m=|a-4-m|$, que satisface (1) tanto para $m\le a-4$ como para $m>a-4$.

Para $D=7$ escribimos $a=2h$ y elegimos $\pm1,\pm2,h-1,h,h+1$. Las filas impares son $1,[3,h-1],h+1,a-1$. Hay al menos $\lfloor d/2\rfloor$ en las últimas $d$ filas. Para $d\le h-1$ basta contar todas salvo 2, para $h\le d\le h+1$ hay al menos $h-2$ y para $d>h+1$ hay al menos $h-1$, con la última necesaria en $d=a$. Así $L_m=|h-m|\le h$ y $S\ge5h+1$.

**Si $m=n=a-1$.** Usamos $\pm1,\pm2$ y las $k=D-4$ capacidades consecutivas centradas en $a/2$. Damos $a-1$ y las $k$ centrales al primer tramo. Se paga en todas las filas con alguna letra, escogiendo el extremo tardío en las últimas $g_m$. Tras retirar la letra de pago quedan tantas letras consecutivas como capacidades centrales estén presentes. La oferta de parejas es la suma de las capacidades en lugares pares de la lista central decreciente.

La capacidad $a-2$ va al segundo tramo y paga en todas sus filas, incluidas las últimas $g_n$ en la tardía. La capacidad 1 paga en el auxiliar exterior, también si en esa misma última fila hay pago tardío. Son letras y puestos distintos. La capacidad 2 puede quedar suelta al margen. También se la puede incluir en el segundo tramo y se usa el extremo apropiado para cada pago.

El objetivo es $\lfloor(ka/2+2)/3\rfloor$. Para $k=2r$ la oferta $r(a-1)/2$ basta por $r(a-3)\ge4$. Para $k=2r+1$ es $ra/2$, suficiente por $(r-1)a\ge4$ si $r\ge2$ y por redondeo si $r=1$.

En adelante $1\le n\le a-2$.

## 4. Seis capacidades

Aquí $a=2h+1$, $h\ge3$.

**Si $n\le h$ y $4m\le3a+2n+3$.** Usamos
$$
 W_m=\{a-1,a-2,h\},\qquad W_n=\{h+1,2,1\}.
$$
Las impares son $[1,h]$ y $a-1$ en el primero, y $1,[3,h+1]$ en el segundo. Cubren ambas exigencias tardías, incluso para un tramo sin temprano. Luego $L_m=|m-h-1|$ y $L_n=h-n$. Si $m\le h+1$ la suma es $a-E$, suficiente por (1). Si $m>h+1$ es $m-n-1$, suficiente por la condición sobre $4m$.

En los otros casos usamos el reparto usual con
$$
 W_n=\{a-2,a-2-x,2+x,2\},\qquad 1\le x\le h-2.
$$
Las impares de este tramo ocupan $[3,x+2]$ y $[a-x-1,a-2]$, en total $2x$.

**Si $n\le h$ y $4m>3a+2n+3$.** Elegimos $x=1$ y basta $L_n\le n+2$. Se tiene $m\ge2n+2$ porque $3a-6n+3\ge6$. Si $m\le a-2$, $L_m+L_n\le a-m+n$, suficiente por $m\ge2n$. Si $m=a-1$, la suma es a lo sumo $n+3$, y $3(n+3)\le S+2$ se sigue de $m\ge2n+2$.

**Si $n>h$.** Para $a=7$ tomamos $x=1$. Hay dos impares y $n\ge4$. Si $g_n\le2$ se pueden usar ambas impares además de las filas reservadas, pues su unión tiene a lo sumo cuatro filas. Si $g_n=3$ ambas impares están en las últimas seis filas. Por ello $L_n=n-2$. La suma con $L_m=|5-m|$ es a lo sumo cuatro y $S\ge10$.

Para $a\ge9$ tomamos $x=\lfloor(a-1)/3\rfloor\le h-2$. Aquí $2x\ge h$ y $3x\ge a-3$. Si $d\ge3$ y $g_n\le x$, el primer intervalo impar contiene al menos $g_n$ filas tardías. Si $g_n>x$, contiene sus $x$ filas y el segundo aporta al menos $g_n-x$ porque
$$
 d\ge2g_n,\qquad g_n\ge x+1\ge a-2x-2,\qquad g_n\le 2x.
$$
Con $d\le1$ no hay exigencia. Para $d=2$ se puede necesitar una fila par adicional. Si $n>2x$ ya se usa al menos una y se la elige allí.

Si $n>2x$ tenemos $L_n=n-2x$. Para $m\le a-2$, $L_m+L_n\le a-2-m+n-2x$ y (1) se deduce de $n\le3x+3$. Si $m=a-1$, $L_m+L_n=1+n-2x$ y basta $2n\le a-1+3x$, cierto por $n\le a-2$.

Si $n\le2x$ tenemos $L_n\le 2x-n+2$. Para $m\le a-2$ resulta $L_m+L_n\le a-m+2x-n$, suficiente porque $3x\le a-1\le m+n$. Para $m=a-1$ la suma es a lo sumo $2x-n+3$ y (1) se sigue de $3x\le a-1$ y $n\ge3$.

## 5. Desde siete capacidades

Tomamos $W$ formado por $\pm1,\ldots,\pm\lfloor D/2\rfloor$ y el centro $h=a/2$ si $D$ es impar. Usamos el reparto usual salvo en los casos que especifican otro.

**$D=7$.** Si $E<h$, usamos $W_m=\{a-1,h,1\}$ y $W_n=\{a-2,a-3,3,2\}$. Entonces $O_m=h$, $O_n=2$, y basta $L_m+L_n\le h+2+E$, pues $4E\le4h-4$.

Para $E\ge h$ las impares del segundo tramo son $1,2,[4,h],a-2$ y cubren $g_n$ en las últimas $d$ filas. Hasta $h$ se pierde a lo sumo una fila, luego hay al menos $h-1$ impares y para $d=a$ están todas. Así $L_n=|h-n|$. Si $n\le h$, $L_m+L_n\le3h-E$ alcanza por $E\ge h$. Si $n>h$, la suma es a lo sumo $h-m+n\le h$.

**$D=8$.** Si $E\le a-3$ tomamos $W_m=\{\pm1,\pm2\}$ y $W_n=\{\pm3,\pm4\}$. Hay lugar para $n\le E\le a-3$ y $O_m=O_n=2$. La cota $L_m+L_n\le4+E$ alcanza por $4E\le4a-12$.

Si $E\ge a-2$ las impares del segundo tramo son $3,[5,a-4],a-2$, en total $a-6$. En las últimas $d$ filas faltan a lo sumo dos para $g_n$. Para $d\le5$ es inmediato, para $d=6$ está al menos la fila 3 y para $d\ge7$ se pierden a lo sumo seis de las $d$ filas, con $d-6\ge\lfloor d/2\rfloor-2$. Si $n\le a-6$ obtenemos
$$
 L_m+L_n\le a-m+(a-6-n)+4=2a-2-E,
$$
que basta por $E\ge a-2$. Si $n>a-6$, escribimos $e=n-(a-6)\in[1,4]$. Se pueden usar todas las impares y $e$ pares salvo que las reservas finales exijan dos pares y $e=1$. En esa excepción se sustituye una impar por la segunda par. Así $L_n\le\max(e,3)\le4$ y $L_m\le3$. Basta porque $S\ge2a+3\ge21$.

**$D=9$.** Si $E\le3h-1$ tomamos $W_m=\{\pm1,\pm2,h\}$ y $W_n=\{\pm3,\pm4\}$. Aquí $h\ge5$ y $n\le\lfloor(3h-1)/2\rfloor\le a-3$. El primer tramo tiene impares $1,[3,h],a-1$, suficientes para la exigencia tardía por el mismo recuento de $D=7$. Luego $L_m=|m-h|$, $L_n\le n+2$. Si $m\le h$ la suma es a lo sumo $h+2$. Si $m\ge h$ es a lo sumo $E-h+2$, suficiente por $4E\le12h-4$.

Para $E\ge3h$ usamos que el segundo tramo usual tiene $O_n=h$. En efecto es simétrico y tiene cardinal impar, así que en la suma alternada cada capacidad y su complementaria llevan el mismo signo y la media por simetría da $h$. Por ello
$$
 L_m+L_n\le a-m+2(a-2)-h-n=5h-4-E,
$$
que basta por $E\ge3h$.

**$D=10$.** Ahora $O_n=4$ y $L_n\le n+4$. Si $m\le a-2$ la suma es a lo sumo $a-m+n+2$, suficiente por $2n-m\le a-2$. Para $m=a-1$ y $n\le a-3$ la suma es a lo sumo $n+5$, que basta por $4n\le4a-12$. Si $m=a-1,n=a-2$ basta $L_m+L_n\le1+(a-2)$.

**$D=11$.** Por simetría $O_n=h$. Si $n\le h$ usamos $L_m+L_n\le3h-m+n$ y $2n-m\le h$. Si $n\ge h$ usamos $L_m+L_n\le5h-4-E$ y $E\ge2h$. En ambos casos vale (1).

**$D\ge12$.** Basta $L_m+L_n\le a-m+a-2$. En efecto $S\ge6a-E$ y $E\le2m$.

En todos los casos se escoge exactamente $F$ entre las activaciones disponibles, con aperturas independientes. El complemento de $W$ en las capacidades de la clase se divide en pares complementarios, pues si existe un punto fijo de la simetría quedó incluido en $W$. $\square$

[Revisión independiente](REVISION_DOS_TRAMOS.md). El [control aritmético](control_dos_tramos.py) recorre todos los parámetros de tamaño superior entre 7 y 25 con exigencias tardías máximas y los repartos de la nota. [Registro](control_dos_tramos.log). Para el empalme inicial véase [Dos lados](DOS_LADOS.md).
