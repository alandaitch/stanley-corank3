# Dos tramos con pagos obligatorios en las filas finales

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

Sean $7\le D\le a-1$, $a-1-D$ par, $0\le n\le m\le a-1$, $E=m+n$, $S=Da/2-E$, $0\le d\le a$. Numeramos las filas desde el final. Una capacidad $w$ está presente en $[1,w]$. Se elegirán $D$ capacidades distintas en $[1,a-1]$, en un conjunto $W$ estable por $w\mapsto a-w$.

**Lema.** Supongamos $n\le a-2$. Podemos dividir $W$ en dos tramos de letras $A$, uno que paga $m$ y otro que paga $n$, y además pagar $\lfloor S/3\rfloor$ parejas $AA$. Cada pago de color usa una letra exterior del tramo respectivo. Hay a lo sumo uno de cada color por fila. Para cada tramo con $z>0$ pagos y capacidad mayor $H$ se cumplen estas condiciones.

1. Se paga en $\min(z,d)$ de las últimas $d$ filas.
2. Si $1\le d\le H$, se puede exigir un pago en la fila $d$. Basta tomar las filas $[1,z]$ y, cuando $d>z$ y se exige esa fila, cambiar una de ellas por $d$.

El segundo requisito puede imponerse a los dos lados a la vez, aun si $d$ no es capacidad asignada a ese lado. Si $n=0$, el segundo tramo queda vacío. Si $m=n=0$ se puede usar un solo tramo, a elección. El caso $m=n=a-1$ se discute por separado en §6.

## 2. Cotas válidas con filas prescritas

Usamos $\pm j$ para el par $j,a-j$. En toda la prueba para $n\le a-2$ tomamos $W$ con los pares $\pm1,\ldots,\pm\lfloor D/2\rfloor$ y, si $D$ es impar, el centro $h=a/2$. Se llaman $M,N$ los tramos con demandas $m,n$. En el reparto usual $M$ recibe $\pm1$ y $N$ el resto. En todos los repartos el máximo de cada tramo no vacío alcanza su demanda.

Para un tramo de demanda $z$ y máximo $H$ sea $O$ el número de filas con una cantidad impar de letras presentes antes de pagar. Se obtiene sumando las capacidades de mayor a menor con signos alternados y primer signo positivo. Si $u$ pagos caen en las impares, el número de filas con una cantidad impar después de pagar es
$$
 L=O+z-2u\le \min(H,O+z,2H-O-z).
$$
La última cota suma las filas pares de $[1,H]$ y las filas sin pago de ese intervalo. En particular para $M=\{\pm1\}$ se tiene $O=a-2$ y $L_M\le a-m$ independientemente de dónde pague. Para un tramo simétrico de cardinal impar, $O=h$ porque su lista de capacidades es la reflexión de la lista complementaria y las posiciones reflejadas tienen el mismo signo.

Como se retira una letra exterior al pagar, las demás siguen siendo consecutivas y admiten todas las parejas posibles. La oferta total es $(S-L_M-L_N)/2$. Por integridad, alcanza para $\lfloor S/3\rfloor$ si y solo si
$$
 3(L_M+L_N)\le S+4. \tag{1}
$$
Sobra elegir exactamente el total pedido entre las parejas ofrecidas.

Si $n=0$ damos todo $W$ a $M$. Para $D\ge8$ se tiene $S\ge3a+1$ y $L_M\le a-1$. Para $D=7$ se tiene $L_M\le\min(a-1,3h-2-m)$. Con $m\le h$ basta el primer límite y con $m\ge h$ el segundo. En adelante $1\le n\le a-2$.

## 3. Siete capacidades

Aquí $a=2h$ con $h\ge4$.

**Si $E\le h$**, damos $\pm1,h$ a $M$ y $\pm2,\pm3$ a $N$. Las cuentas impares son $h,2$, luego $L_M+L_N\le h+2+E$. Esto da (1) para $E\le h-1$. Si $E=h$ se tiene $m\ge2$. Conservamos el pago en la fila 1 de $M$, que es impar por tener tres letras. Si se exige $d>m$ omitimos otra fila. Así la suma baja al menos dos y basta.

**Si $E\ge h+1$**, usamos el reparto usual. En $N$ las filas impares son $1,2,[4,h],a-2$. Hay $h$ en total. Pagando en $[1,n]$ se cubren al menos $\min(h,n)-1$ impares. Si se exige $d>n$ y $n\ge3$ quitamos la fila 3. Para $n\le2$ cualquier sustitución conserva la cota. Por consiguiente
$$
 L_N\le |h-n|+2.
$$
Con $n\le h$ se obtiene $L_M+L_N\le3h-E+2$, que da (1) pues $E\ge h+1$. Con $n>h$ la suma es a lo sumo $h-m+n+2\le h+2$, suficiente por $S\ge3h+3$.

## 4. Ocho y nueve capacidades

**$D=8$.** Hay dos repartos.

- Si $E\le a-2$, damos $\pm1,\pm2$ a $M$ y $\pm3,\pm4$ a $N$. Hay lugar para $n\le E/2\le a-3$. Las cuentas impares son $2,2$, por lo que $L_M+L_N\le E+4$, suficiente por $4E\le4a-8$.
- Si $E\ge a+1$, usamos el reparto usual. En $N$ se tiene $H=a-2$ y $O=a-6$, así que $L_N\le a+2-n$. La suma es a lo sumo $2a+2-E$, suficiente por $E\ge a+1$.

Restan $E=a-1,a$. Si $n\le3$, usamos el reparto usual con la otra cota $L_N\le a-6+n$. La suma es a lo sumo $2a-6-E+2n\le2a-E$, suficiente en ambos valores. Si $n\ge4$, usamos el primer reparto y conservamos el pago de la fila 2 en $M$ y el de la fila 4 en $N$. Ambas son impares. Si se exige $d>z$, se omite la fila 1 del tramo correspondiente. Ahora $L_M+L_N\le E$, suficiente por $E\le a$.

**$D=9$.** Aquí $a=2h$ con $h\ge5$. Si $E\le3h-2$, damos $\pm1,\pm2,h$ a $M$ y $\pm3,\pm4$ a $N$. Se tiene $n\le(3h-2)/2\le a-3$. Las impares de $M$ son $1,[3,h],a-1$. Se cubren al menos $\min(h,m)-1$ impares, omitiendo la fila 2 en caso de sustitución si $m\ge2$. Para $m=1$ la cota es cero. Por tanto
$$
 L_M+L_N\le |h-m|+n+4.
$$
Si $m\le h$, basta $h+4$ pues $E\le2h$. Si $m\ge h$, basta $E-h+4$ por $4E\le12h-8$.

Si $E\ge3h-1$, usamos el reparto usual. En $N$ tenemos $O=h$ por simetría. Así $L_M+L_N\le5h-4-E$, suficiente por $E\ge3h-1$.

## 5. Diez capacidades o más

Con el reparto usual sirven cualesquiera filas de pago dentro de los intervalos disponibles.

- Para $D=10$, $O_N=4$. Si $n\le a-4$ usamos $L_M+L_N\le a-m+n+4$. Basta $2n-m\le a-4$. Si $n\ge a-3$ usamos $L_M+L_N\le3a-8-E$, suficiente por $E\ge2a-6$.
- Para $D=11$, $O_N=h$. Si $n\le h$ usamos $L_M+L_N\le3h-m+n$ y $2n-m\le h$. Si $n\ge h$ usamos $L_M+L_N\le5h-4-E$ y $E\ge2h$.
- Para $D\ge12$ usamos $L_M+L_N\le a-m+a-2$, suficiente por $S\ge6a-E$ y $E\le2m$.

Esto prueba el lema sin cálculo asistido.

## 6. Dos demandas de tamaño a menos uno

El argumento de [Dos tramos](DOS_TRAMOS.md), §3, funciona con los pagos tardíos obligatorios en filas distintas si $d\le a-2$. Recordamos el detalle. Se usan $\pm1,\pm2$ y las $k=D-4$ capacidades consecutivas centradas en $a/2$. Se da a $M$ la capacidad $a-1$ y las $k$ centrales. Se paga en todas las filas posibles, usando la estación tardía en las últimas $d$. Tras quitar un extremo quedan tantas letras disponibles como capacidades centrales estén presentes. Las capacidades de lugares pares en la lista central decreciente suman $r(a-1)/2$ si $k=2r$ y $ra/2$ si $k=2r+1$. Alcanzan para $\lfloor(ka/2+2)/3\rfloor$. Para $k$ par basta $r(a-3)\ge4$ y para $k$ impar basta $(r-1)a\ge4$ o, cuando $r=1$, el redondeo.

Al segundo color se le da $a-2$ para pagar en todas las filas posibles y 1 en un auxiliar exterior para completar el pago restante, simultáneo con el último pago tardío si $d>0$. Son letras y puestos distintos. La capacidad 2 se deja libre.

Si $d\ge a-1$ y se requieren $a-1$ **filas distintas** en cada color, no hay solución con las condiciones numéricas solas. La fila $a$ no tiene letras $A$ y la $a-1$ tiene a lo sumo una, pero ambos colores necesitarían pagar en esa penúltima posición del índice inverso. Si se admite contar pagos simultáneos en lugar de filas distintas y el auxiliar exterior está disponible, el arreglo anterior da los totales igualmente. Solo $a-2$ de los pagos del segundo color pueden ir en su estación tardía.

[Revisión independiente y control](REVISION_DOS_TRAMOS_FINALES.md). Véanse los calendarios para [seis](SEIS_FINALES.md) y [cinco](CINCO_FINALES.md) capacidades. El segundo tiene condiciones propias para el auxiliar.
