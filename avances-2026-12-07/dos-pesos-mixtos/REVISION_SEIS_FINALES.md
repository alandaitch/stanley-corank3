# Revisión independiente de seis capacidades con pagos finales

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen favorable tras dos correcciones locales.** Revisé [Seis finales](SEIS_FINALES.md) en papel. No consulté programas de control del autor. La primera versión tenía una diferencia de una unidad al contar las filas impares sobrantes y una descripción demasiado restrictiva de la fila que se omite. Las correcciones mantienen las conclusiones. La última ronda verifica el refuerzo incorporado al enunciado para igualar la exigencia de [Dos tramos finales](DOS_TRAMOS_FINALES.md).

## Ronda 1. Recuento y casos extremos

Con $D=6$ la simetría y la paridad $a-1-D$ par dan $a=2h+1\ge7$. El total de disponibilidades es $3a$. Una capacidad $w$ aparece en las filas $[1,w]$ desde el final. Si en un tramo con máximo $H$ y $O$ filas impares se retira una letra en cada una de $z$ filas, exactamente $u$ de ellas impares, quedan $L=(O-u)+(z-u)$. El primer término es a lo sumo $H-z$ y el segundo a lo sumo $H-O$. Esto da $L\le2H-O-z$, además de $L\le H,O+z$. La letra retirada es exterior y el resto se puede emparejar por adyacencia. Con $S=3a-E$ la oferta $G=(S-L_M-L_N)/2$ es entera y $G\ge\lfloor S/3\rfloor$ equivale a $3G+2\ge S$, exactamente la desigualdad (1) del lema.

- Si $n=0$, las seis capacidades extremas elegidas son distintas incluso para $a=7$. La suma alternada da $O_M=a-4$. Con $m=0$ basta esa cantidad y el otro tramo queda vacío. Con $m\ge1$ la cota $a+2-m$ da (1) porque $3a+6-3m\le3a-m+4$.
- Si $m=n=a-1$, las dos centrales $h,h+1$ son distintas de las cuatro extremas. Un tramo recibe $a-1,h,h+1$ y paga en cada fila de disponibilidad. Tras retirar una letra exterior quedan al menos dos en las últimas $h$ filas, lo cual cubre $\lfloor(a+2)/3\rfloor$. El segundo tramo usa $a-2$ y completa con el auxiliar de capacidad 1. La capacidad 2 queda libre. En las últimas $d\le a-2$ filas ambos tramos pueden pagar y el auxiliar usa otra letra y otro puesto. Se conserva la excepción citada para $d\ge a-1$ si se exigen $a-1$ filas distintas en cada color. La fila $a$ no tiene ninguna letra y la $a-1$ solo una.
- Si $1\le n\le a-2$ y $2E\ge3a-1$, el reparto de dos y cuatro capacidades respeta los máximos $a-1,a-2$. Las sumas alternadas son $a-2$ y $(a-2)-(h+1)+h-2=a-5$. De aquí la suma de sobrantes es a lo sumo $2a+1-E$, que da (1) exactamente por la hipótesis $2E\ge3a-1$. Ninguna elección de las filas de pago puede romper esta cota.

## Ronda 2. Reparto de tres y tres, errores localizados

Supongamos $1\le n\le a-2$ y $2E<3a-1$. Si $n=a-2$ se tendría $2E\ge4a-8\ge3a-1$, incluida la igualdad extrema en $a=7$. Así $n\le a-3$. El número $j$ del borrador pertenece a $[3,a-3]$ y cumple $j\le a-n$. Las seis capacidades son los tres pares complementarios de 1, 2 y $j$. La paridad impar de $a$ impide $j=a-j$. El máximo de cada tramo permite su demanda.

En $M$ las filas impares son $[1,j]$ y $a-1$. En $N$ son $[1,a-j]$ salvo la fila 2. Por tanto $O_M=j+1$, $O_N=a-j-1$ y $L_N\le a-j+1-n$. Para $m\le j$ el prefijo de pago de $M$ solo usa impares y pierde a lo sumo una al sustituir una fila. Bajo la exigencia original del borrador, la única capacidad de $M$ donde eso puede ocurrir es $a-2$. Para $j<m<a-1$ basta omitir la fila par $j+1$ si se exige otra posterior. Con $m=a-1$ ya están cubiertas todas. Así se obtiene $L_M\le |m-j|+1$ con el único posible exceso de dos descrito en el borrador.

Encontré dos imprecisiones en la primera versión.

1. En la rama $E<4$ con exceso se paga una vez en $N$ sobre la fila 1. Eso da $L_N=(a-j-1)+1-2=a-j-2$. La primera versión decía $a-j-3$. Frente a la cota general $a-j$ se ahorran exactamente las dos unidades que hacen falta.
2. En la rama $m=a-2$, $E\le a$, se omite la primera fila de disponibilidad en orden de inserción solo si no se exige pagar en ella. Cuando se exige $a-1$ debe omitirse otra fila. La propia construcción ya indicaba que se podía quitar la $a-2$.

## Ronda 3. Comprobación del texto corregido

Volví a leer las dos ramas afectadas. La primera ahora da $L_N=a-j-2$. La segunda dice que se paga en todas las filas del primer tramo o en todas salvo una. Concuerdan con el cálculo anterior. Verifiqué además las cuatro cotas finales.

- Si $m<a-2$ y $E\le a$, se tiene $j\ge m$. La suma sin exceso es a lo sumo $a-E+2$, suficiente desde $E=1$. Con exceso, $a-E+4$ basta desde $E=4$. Si $E<4$, entonces $n=1$ y el ahorro de dos recién comprobado restablece la primera cota.
- Si $m\ge a-2$ y $E\le a$, se tiene $j=a-3$, $n\le2$. El primer tramo tiene una sola fila par, $a-2$. Si paga en todas da $L_M=1$, y si omite una da cero o dos. El segundo tiene máximo 3, por lo que $3(L_M+L_N)\le15\le S+4$.
- Si $E>a$ y $n\ge3$, se tiene $j=a-n<m$. El segundo tramo paga en todas sus filas y $L_N=1$. La suma es a lo sumo $E-a+2$ y (1) se sigue de $2E\le3a-1$.
- Si $E>a$ y $n\le2$, se fuerza $m=a-1,n=2$ y $j=a-3$. Se obtiene $L_M=1$ y $L_N\le2$. La desigualdad (1) tiene margen para todo $a\ge7$.

Todos los repartos dejan fuera pares complementarios completos. Se pueden abrir las parejas internas sobrantes sin alterar los pagos de color. Las filas indicadas siguen dando $\min(z,d)$ pagos en las últimas $d$, incluso si se exige $d>z$ y se cambia una fila por ella.

## Ronda 4. Verificación de la versión final con exigencia simultánea

Se puede pedir simultáneamente el pago en la **misma** fila $d$ en cada tramo de demanda positiva con $1\le d\le H$, aun si $d$ no pertenece a sus capacidades. Se conserva la salvedad de dos demandas máximas.

En el reparto de tres y tres basta admitir que el exceso de $M$ pueda darse con $m\le j$ y $j<d<a-1$, pues estas son todas sus filas pares. Las cotas generales de $N$ no dependen de qué fila se elija. El único punto que debe comprobarse de nuevo es $E<4$ con exceso. Allí $n=1$ y $d>j\ge3$. Si en $N$ se exige la fila $d\le a-j$ se paga en ella, que es impar porque solo la fila 2 es par. En otro caso se mantiene la fila 1. Así se conserva $L_N=a-j-2$. Fuera de esta rama la prueba ya permite el cambio simultáneo.

Volví a revisar el texto completo una vez incorporado el refuerzo. La excepción de dos unidades se especifica ahora para $j<d<a-1$ y $m\le j$. El argumento de los dos posibles pagos de $N$ en la rama pequeña incluye el cambio a $d$ cuando es exigible. En particular, para $d>a-j$ solo se usa la fila 1 de $N$. Si $d$ se exige en ambos tramos sus letras y puestos son distintos, por lo que ninguna sustitución afecta la oferta del otro tramo. El dictamen favorable cubre el enunciado simultáneo y conserva la excepción de las dos demandas máximas.
