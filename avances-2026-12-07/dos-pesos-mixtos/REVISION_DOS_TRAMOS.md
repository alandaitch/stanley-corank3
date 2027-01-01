# Revisión del calendario de dos tramos

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

**Ronda 1.** Revisión independiente a mano de Dos tramos. No leí programas del autor. No encontré objeciones al lema numérico para $D\ge6$. El lema deja pendiente la apertura física de las estaciones, tal como advierte la nota.

## 1. Fórmulas generales

En un tramo con máximo $H$, $O$ filas impares y $z$ pagos, el número $u$ de pagos en impares cumple $u\ge O+z-H$. Esto da las dos cotas generales de $L=O+z-2u$. Con $O_d$ impares entre las últimas $d$ filas basta reservar $g$ filas finales dando prioridad a las impares, y luego completar con todas las impares posibles. Hay $\min(d,H)$ filas finales utilizables. El máximo de $u$ es
$$
 \min\{O,z,z-g+O_d\}.
$$
Lo usé para cotejar los casos de escasez de impares. Una reserva de $g$ pagos tardíos se puede completar con pagos tempranos incluso en filas de las últimas $d$. Sin estación temprana se toma $g=z$. La suma de las capacidades vale $Da/2$ y un pago quita una letra al extremo, dejando contiguo el resto. La condición exacta para el sobrante impar $L=L_m+L_n$ es $3L\le S+4$ por integridad. La cota usada $3L\le S+2$ basta. En el reparto usual el primer tramo tiene impares desde 2 hasta $a-1$ inclusive, suficientes incluso para $d=a$.

Con $n=0$, en $D=6$ los impares 2, $[4,a-3]$ y $a-1$ cubren el mínimo tardío al agrupar las filas de dos en dos desde el final. Con $m\le a-4$ queda $L_m=a-4-m$, suficiente. Si $m>a-4$, $L_m\le3$ y $S\ge2a+1$. En $D=7$ el menor $h$ es 4. Aun en los cortes $d=h,h+1$, $h-2\ge\lfloor d/2\rfloor$. Después las filas $h+1,a-1$ completan la oferta. Desde ocho capacidades alcanza la cota trivial. En el caso de dos pagos máximos, $g_n\le\lfloor a/2\rfloor\le a-2$ deja lugar para el auxiliar de capacidad uno. No puede faltar el extremo temprano de ninguno de los dos colores. Las capacidades centrales en posiciones pares suman $r(a-1)/2$ si hay $2r$ y $ra/2$ si hay $2r+1$. El caso $r=1$ impar da exactamente $\lfloor(3a/2+2)/3\rfloor=a/2$.

## 2. Seis capacidades

Escribí $a=2h+1$. En el primer reparto de tres y tres, los impares del primer tramo son $1,\ldots,h,a-1$ y los del segundo $1,3,\ldots,h+1$, con todos los enteros desde 3. En ambos se alcanza $\min(g_z,O)$ desde las últimas $d$ filas. Si $m\le h+1$, $L=a-E$ y $3L\le S+2$. Si $m>h+1$, $L=m-n-1$ y bastaría $4m\le3a+2n+5$. La hipótesis de la nota deja dos unidades adicionales.

Con $n\le h$ en la otra rama, $4m>3a+2n+3$ implica $4m>8n+6$, luego $m\ge2n+2$. Para $m=a-1$ se usa precisamente $2n+3\le a$, y para $m\le a-2$ basta $m\ge2n$. Esto no requiere colocar un pago impar en un intervalo concreto del segundo tramo.

Con $n>h$ y $a=7$, el segundo tramo tiene capacidad máxima 5 e impares 3 y 5. Para $g_n\le2$ la unión de las dos impares con las reservas tiene tamaño a lo sumo cuatro. Para $g_n=3$ ambas están entre las finales. Se obtiene $L_n=n-2$. El peor $m=6,n=5$ da $L=4$ y $S=10$, igualdad en la cota suficiente.

Para $a\ge9$, $x=\lfloor2h/3\rfloor$ satisface $1\le x\le h-2$, $2x\ge h$ y $3x\ge a-3$. Los intervalos impares del segundo tramo son disjuntos y miden $x$ cada uno. El primero aporta $\min(x,d-2)$ para $d\ge3$. Si $g_n>x$, el segundo alcanza el resto precisamente con
$$
 \min(d,a-2)\ge a-2x-2+g_n.
$$
Lo dan $d\ge2g_n$, $g_n\ge x+1\ge a-2x-2$ y $g_n\le2x$. Si $d=2$ puede ser obligatoria una par. Cuando $n>2x$ ya se cuenta al menos una. De lo contrario se pierden a lo sumo dos unidades en $L_n$.

Sustituí las cuatro cotas de la nota según $n>2x$ o $n\le2x$ y $m\le a-2$ o $m=a-1$. Bastan respectivamente $2n-m\le3x+4$, $2n\le a+3x$, $3x\le m+n+1$ y $3x\le a+n-3$. Todas se deducen de $n>h$, $n\le m$, $n\le a-2$ y las cotas de $3x$.

## 3. De siete a nueve

- Con $D=7$ y $E<h$, los valores $h,2$ de $O_m,O_n$ dan $L\le h+2+E$. Equivale como condición suficiente a $4E\le4h-4$. Si $E\ge h$, el segundo tramo usual tiene impares $1,2,[4,h],a-2$. En $h=4$ son $1,2,4,6$, que ya sirven para todo $d$. En general hasta $h$ se pierde a lo sumo una fila y para $h<d<a$ hay al menos $h-1$. Con $d=a$ se tienen las $h$. Por eso $L_n=|h-n|$. Las dos cotas para $L$ según $n\le h$ o $n>h$ bastan.
- Con $D=8$ y $E\le a-3$, $L\le4+E$ exige $4E\le4a-10$, cubierto. En el otro reparto los impares son $3,[5,a-4],a-2$. El caso mínimo $a=9$ da $3,5,7$. En toda longitud $d$ faltan a lo sumo dos impares para el pedido. Para $d\ge7$ esto resulta de $d-6\ge\lfloor d/2\rfloor-2$. Si $n\le a-6$ obtenemos $L\le2a-2-E$ y basta $E\ge a-4$. Si $n=a-6+e$, $1\le e\le4$, la fórmula del §1 da $L_n\le e+2\max(0,2-e)$. Incluso para $e=1$ queda $L_n\le3$. Como $m\ge a-5$, $L_m\le3$. Así $3L\le21$ y $S\ge2a+3$.
- Con $D=9$ y $E\le3h-1$, el segundo máximo $a-3$ cubre $n$ porque $h\ge5$. Las impares $1,[3,h],a-1$ permiten $L_m=|h-m|$, también en $d=a$. Si $m\ge h$ la cota usada requiere $4E\le12h-4$, con igualdad permitida. Para $E\ge3h$, el segundo tramo usual tiene cardinal impar y es simétrico en torno a $h$. Su suma alternada da $h$ y $L\le5h-4-E$, suficiente.

## 4. Restantes casos

En $D=10$ el segundo tramo tiene cuatro pares de capacidades simétricas y $O_n=4$. La sustitución para $m\le a-2$ requiere $2n-m\le a-2$, cierto. Si $m=a-1$ se separa $n=a-2$. En ese punto basta $L\le a-1$, y para $n\le a-3$ basta $4n\le4a-12$. En $D=11$ la cota $3h-m+n$ sirve para $n\le h$ por $2n-m\le h$, y $5h-4-E$ sirve para $n\ge h$ por $E\ge2h$. Para $D\ge12$, $3(2a-m-2)\le6a-E+2$ se sigue ya de $E\le2m$. La simetría de todos los conjuntos usados presta el centro precisamente cuando existe. El complemento se agrupa por capacidades complementarias distintas.
