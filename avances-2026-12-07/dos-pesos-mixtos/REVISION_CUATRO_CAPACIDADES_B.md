# Segunda revisión independiente de hasta cuatro capacidades

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen favorable sobre la versión corregida y ampliada.** Revisé [Cuatro capacidades](CUATRO_CAPACIDADES.md) en papel y sin consultar código del autor ni otros informes sobre este borrador. La versión revisada al cierre incluye el caso $a=1$, separa $m=h$ en la construcción de §4, invoca [Tres ceros](TRES_CEROS.md) en §5 y utiliza [Mixtas constantes](MIXTAS_CONSTANTES.md) en §7. El dictamen se aplica al enunciado actual con $b\equiv c\pmod2$ y $D\le4$.

## Ronda 1. Alcance, incidencias y borde de una fila

Para $Z>0$ el mínimo $s$ de la paridad elegida satisface $1\le s\le\min(b,c)$ y $0\le\Delta<2a$. Restando $as$ en la cuenta de pares entre $A$ y cada color inferior se obtiene $2(U_i+m_i)\le aR_i+\Delta$. Los $R_i$ son pares y no pueden ser negativos. La cuenta de pares internos da $E+3F\le Da/2$. El caso $Z=0$ usa Mixtas constantes con la cota por centro $U_i\le a\lfloor b_i/2\rfloor$.

Señalé que si $a=1$ y $\Delta=1$, el protocolo de entrada con $s-2$ mixtas no se podía aplicar literalmente, porque la fila inicial es ya la última. La versión actual usa la única fila de la contracción real con $Z$ mixtas y $U_i$ parejas de cada color. Las letras caben por disjunción en ese centro y Dos primeras admite el perfil. No hay pagos con dos o tres letras de $A$.

Para $a\ge2$ se cuenta en cada caso el número de capacidades retiradas y las que quedan para los $q_B+q_C$ permanentes. Las asignaciones de capacidades a puestos se eligen antes de fijar el orden de inserción. El orden $i,A,A,i$ permite dos pagos simultáneos de color o una pareja interna. Corregir una suma $a+1$ omitiendo un pago o $a+2$ con una pareja interna es lícito en la última fila, donde ambas letras están presentes.

## Ronda 2. Cupos puros y calendario de liberación

Con $s=1$, si $G_i\le m_i$ basta que $G_i$ de los pagos residuales no consuman parejas puras exteriores. Se incluyen los que se trasladan a un permanente. Con $G_i>m_i$ se tiene $q_i>0$ por la cota por centro y se necesitan $U_i-aR_i/2=G_i-m_i$ lugares adicionales. Los pagos residuales van a la letra liberada o al permanente y se puede reservar como permanente una pareja junto al tramo.

El traslado con capacidades complementarias conserva el número de letras consecutivas disponibles para $AA$. La alternativa (2) también es válida. Antes de llegar la mayor capacidad $w$ hay $a-w$ filas en que puede cerrarse $i_1i_2$. Entre las llegadas se puede cerrar $i_2i_3$ si se ha liberado $i_3$ y el tramo todavía está vacío, exactamente en $\max(0,\min(d,w)-\max(v,t))$ filas. Son intervalos disjuntos. Con $t\le v$, $d\le w$ y $w+v\le a+2$ la suma es al menos $\max(1,d-2)\ge\lfloor d/2\rfloor$. Con $d>w$ y $t\le v$ queda $a-v$, suficiente por $v<w$ y $d<a$. Si $t>v$ y $t\le m_i+1$, basta $\min(a-t,d-t+1)\ge\lfloor d/2\rfloor-m_i$. Ninguna de estas ganancias usa simultáneamente una fila que corrige excesos en un permanente. Los préstamos de suma mayor que $a+2$ tienen su propia comprobación.

Con $s\ge2$ y $\Delta\le2a-2$, fuera de §7 se tiene $n\le d$. Con dos tramos activos se obtiene $0\le r\le n$, $z=2r+\epsilon$, $H=\min(a-1,d+n+\epsilon)$. Para $m>d$ el color mayor tiene pareja exterior disponible. Basta que $r$ pagos de ambos lados estén en $[1,H]$ y compartan una fila si $r>0$. La unión y la fila $H$ ocupan a lo sumo $2r$ posiciones, de modo que se pueden usar $z$ filas de $BXC$ incluyendo esas. Quedan $aR_i/2+d-m_i$ cupos puros por color. Si $z=0$ y hay dos tramos activos, $d=a-1$, pues $n>0$ y $y=d$. La primera llegada coincide con la conversión. Si es izquierda se pide el pago de $B$ y el corte tras la primera $B$ avanza $\alpha-\gamma$. Por la derecha sirve el corte tras $BB$ con avance $\beta-\gamma$.

Con un único tramo activo se puede cobrar en una pareja exterior no seleccionada si existe, con todas las llegadas a la derecha del prefijo. Cuando falta se paga en las últimas $d$ filas y la llegada izquierda que coincide con la conversión directa admite sustituir una fila por $d$. En este caso se usa una sola capacidad en el tramo. Para $\Delta=2a-1$ el protocolo de entrada de Paridad inferior proporciona $d=a-1$ oportunidades puras por lado más el pago exterior disponible en la última fila.

## Ronda 3. Hasta dos capacidades

Con $D=0$ la cuenta de pares obliga $E=F=0$. Para $D=1$, $a=2h$, los permanentes son $h-1$. Si $h=1$ basta el pago eventual de la única capacidad. En los demás casos, si $0<p+2f<h$, las tres capacidades del préstamo son el centro y un par complementario, todas distintas. El permanente paga $a+p$ tras sus $f$ activaciones internas. La capacidad restante es al menos $r'+f$. En los dos extremos de $p+2f$ vale el reparto sin préstamo porque el extremo cero obliga $p=f=0$ y el superior obliga $p=h$, $f=r'=0$.

En el préstamo con $s=1$, si el color prestamista solo tiene un permanente y se necesita recuperar, la elección de color impone $h\le3$. Para $f=0$ basta $h-p$ antes de la primera llegada. Si $f>0$ se tiene $h=3,p=0,f=1$. La suma de (2) es $1+\max(0,d-3)$ para $d\le5$, suficiente. Si hay más permanentes del color se puede usar uno complementario para el traslado.

Para $D=2$, retirando $w,v$ como en el texto queda una lista de longitud par. Si las dos retiradas están en la mitad baja, el índice del menor miembro de un par aumenta una vez desde $v$ y otra desde $w-1$. Si hay una retirada de cada mitad, el índice bajo aumenta desde $v$ y el alto disminuye desde $a-w\ge v$. Esto prueba las dos fórmulas de exceso. Los unos forman un tramo de altos consecutivos y las transposiciones disjuntas dan un dos por cada par de unos. La suma total de excesos es $a-w-v$. Para $T=a-E$ la cota $\lfloor(T-1)/2\rfloor\ge\lfloor T/3\rfloor$ vale desde $T=1$. La pérdida de dos solo se da con $T$ par y basta comprobar $2,4$ además de la desigualdad desde seis. Con ambos residuos cero, la pareja central ofrece directamente $\lfloor a/2\rfloor\ge f$.

La salvedad de la caída directa evita fijar indebidamente el pago en la última fila cuando $m=1,n=0,w=d=2$ y la llegada es a la izquierda. En el empate con ambos activos, una llegada izquierda en la conversión directa admite sustituir un pago pues no se necesita a la vez la intersección. Para $s=1$, cada tramo con demanda tiene máximo a lo sumo $m_i+1$ y puede usarse (2).

## Ronda 4. Tres capacidades y $n<h$

**Ambos menores que $h$.** Si $m=n=0$ la terna central ofrece $h=f$. Si $m\ge2n$ y $m>0$, $m<h$ garantiza la distinción entre $m,h,a-m$. El menor cuenta con las dos últimas capacidades y $n+f\le h$ por $3f\le3h-m-n$. Si ambos tramos están activos, $m\ge2$ y tampoco $a-m$ coincide con la primera llegada.

Si $m<2n$, cada elección de color prestamista satisface $p<2r'$. De aquí $p+2f<2h$ y $W>V$. Las capacidades complementarias de $W,V$ ofrecen $f$ parejas porque $a-V>f$. Si $V=h$ y $f\ge2$, al aumentar en uno ambas capacidades prestadas no se excede $a-1$. Son distintas, mayores que $h$, y la pareja complementaria ofrece $f-1$ activaciones, completadas por una en el préstamo. Con $s=1$ y $V<h$, la fórmula geométrica (2) con tramo vacío da al menos $d-p$ para $d\le W$ y $a-V$ para $d>W$. Con $V>h$ basta $f>h-p$, y con la corrección de $V=h$ basta $f-1=h-p-1$.

La excepción $V=h,f=1$ da $p=h-1$ y $r'\ge2h-4$, luego $h=3,p=r'=2$. Los pagos de la segunda zona en 2 y 3 dejan la fila 1 para la pareja interna. La fila 2 sirve de intersección. Para $h=2,m=n=1$ los dos pagos en 2 y la pareja interna en 1 caben simultáneamente. En la caída directa se puede mover a 3 el pago del lado de la capacidad 3. No se necesita la intersección en ese caso.

**Error inicial en $m=h$.** La primera versión retiraba $m,n,1$ también con $m=h$, $2\le n<h$. El último bajo de la fórmula era $h$, ya retirado. Por ejemplo, con $h=3,m=3,n=2$ quedaban 4 y 5, de suma $a+3$. La misma colisión aparecía al quitar $h,1,2$ para $n\le1$ y $h\ge3$. Avisé al autor y revisé los dos arreglos de la versión siguiente.

**Revisión con $m=h$.** Para $2\le n<h$ se retiran $h+1,n,1$. Los excesos son $1+\mathbf1_{j\ge n-1}$. Se tiene un solo tramo de unos y una pareja adicional con las capacidades $h+1,1$ en la última fila. La oferta total es $1+\lfloor(S_0-2)/2\rfloor\ge f$. La zona mayor paga en $2,\ldots,h+1$. Para $s=1$ conserva al menos $\lfloor d/2\rfloor$ pagos tardíos. Para dos tramos activos con $s\ge2$ existe intersección en 2. Si $d\ge h$, $H\ge h+1$. Si $d<h$, $H\ge2n$ deja al menos $n$ de esas filas para el mayor, suficientes para la elección de $r$.

Con $n\le1$, $h\ge3$, se retiran $h+1,1,2$. Todos los excesos son dos, y la pareja de capacidades 1 y 2 da una activación adicional. La oferta es $h-1\ge f$. El pago eventual del menor se hace en 2 y el mayor cobra en sus últimas $h$ filas. Para $h=m=2$ se comprueban directamente los puestos 2 y $3,1$ con la misma posible sustitución en 3.

**Revisión con $m>h$.** Para $n\ge2$ los bajos son $j+1+\mathbf1_{j\ge n-1}$ y los altos $a-j-\mathbf1_{j\ge a-m}$. Los unos se transponen dentro de cada uno de dos intervalos, sin cruzar la retirada de un alto. Con exceso total $S_0-1$ quedan a lo sumo dos unos y hay al menos $\lceil(S_0-3)/2\rceil$ doses, suficientes desde $S_0=4$. Para $S_0=3$ los extremos permitidos son $m=a-1,n=h-2$ o $m=a-2,n=h-1$. En el primero se transponen los últimos dos altos. En el segundo se retira $a-1$ en lugar de $m$ y se usa la pareja con 1 en la última fila. La intersección de pagos puede elegirse en 2 y el mayor empieza a pagar con su primera llegada.

Para $n\le1$ y $m\ge3$ el exceso de índice $j$ es $2-\mathbf1_{j\ge a-m}$. Los unos son consecutivos y las capacidades 1 y 2 ofrecen una pareja interna. Se llega a $1+\lfloor(S_0-3+n)/2\rfloor\ge f$ pues $S_0\ge h+1-n$ y $h\ge2$. El pago en la fila 2 del menor, si corresponde, satisface las condiciones tardías. En los calendarios con permanentes no complementarios que requieren recuperación se puede usar (2), desplazando a la cola las letras sin pagos.

## Ronda 5. Tres capacidades con las dos demandas altas

Para $s=1$, $n\ge h$ obliga a que ambos $R_i$ sean positivos y $G_i\le\lfloor d/2\rfloor<h$. Para $n=h$, la lista sin $m',h,1$ da exceso $1-\mathbf1_{j\ge a-m'}$. Si $m>h$ el número de unos es $a-m-1$, y el emparejamiento de unos vecinos alcanza $\lfloor(a-m)/3\rfloor$. En el empate se retira $h+1$ en lugar de $m$ y se hace una pareja con 1 en la última fila. La oferta adicional de los unos es $\lfloor(h-2)/2\rfloor$. El pago desplazado deja suficientes filas tardías.

Con $n>h$, $f=0$ admite el auxiliar para $n-h$ pagos porque $m+n\le3h$. Si $f>0$, en la notación de §5 se quitan un bajo $t$ y dos altos $m',n$. Se cumple $t+2\le x'\le y'-1$. La lista creciente de bajos salta en $t$ y la decreciente de altos en $x',y'-1$. En los índices desde $t$ hasta $x'-1$ hay $x'-t\ge S_0-1$ unos con altos consecutivos, suficientes para $f$. En los índices desde $y'-1$ hasta $h-2$ hay $h-y'=t$ déficits de una unidad. Como $2t\le h-3$ y existen $h-2$ permanentes, un color puede absorber los $t$ déficits. La capacidad $t$ paga esas unidades en el auxiliar. Los $t$ cierres puros de los permanentes deficitarios en la fila inicial cubren incluso el coste de un lugar puro por cada pago auxiliar.

Para $s\ge2$, $d\ge m$ entra en [Tres ceros](TRES_CEROS.md), cuya prueba también revisé en [el informe correspondiente](REVISION_TRES_CEROS.md). No exige residuos $R_i$ nulos. Si $d<n$ ambos $R_i$ son positivos y sirve §7. En la rama $n\le d<m$ el lado mayor necesita una pareja exterior, garantizada por (1). Las capacidades $u,v$ de este lado dan $v+u-2f\ge m$ oportunidades. Se puede reservar sobre la letra liberada la última fila porque $u>f$. Para $n>h$ esto se sigue de $3f\le u$ con $u\ge1$ y para $n=h$ de $\lfloor h/3\rfloor<h-1$ desde $h=2$. Al usar $BXC$ en $d+1$ y en 1 para el déficit par, cada lado gana un pago sin gastar su pareja pura en la última fila. La pérdida de una fila $BBCC$ queda cubierta en ambos colores. Como $d<m\le a-1$ la fila $d+1$ es posterior a la inicial.

## Ronda 6. Cuatro capacidades

Para una zona de tres letras, sin pagos se ofrecen $y'$ parejas. Una fila impar de pago no cuesta ninguna. La pérdida es al menos $n-O$ por el total y $b_0-O_H$ por las filas tardías. Dar prioridad a las impares tardías y luego a las otras impares alcanza el máximo de esos dos déficit y cero. La reserva de la fila 1 para la intersección o de la primera llegada para la conversión directa conserva el recuento porque esas filas son impares y no se necesitan a la vez.

- Para $m<h$ las últimas $v=b_1+1$ filas son impares, incluyen espacio para los $n$ pagos y se cumple $\min(v,H)\ge b_0$. El cupo de $y'$ se comprueba multiplicando por tres y añadiendo dos para el redondeo.
- Para $m=h$ y $m=h+1$ las cuentas totales de impares son $h$ y $h+1$. Hasta $b_0=h-1$ basta el último bloque de filas impares. A partir de $b_0=h$ el horizonte contiene toda la terna. En ambos casos $y'\ge f$.
- Para $m>h+1$, $m>n$, la elección inicial de $w$ da (4). Si $w=t+1$, se tiene $n+f\le\lfloor(2n+a+t)/3\rfloor\le a-1$ usando $n\le a-t-1$. Si $w=f$ basta $n+3f\le a+t$. La restricción tardía solo añade trabajo con $t<b_0$ y $H<a-w$, así que $H\ge2b_0$. Con $w=t+1$ basta $O_H=H-1$ y con $w=f$, $b_0\ge f-t$, basta $O_H=H-f+t$ pues $b_0>t$.
- En la rama donde se corrige $w$ se tiene $4b_0<a-2t$ por $b_0+t<f$ y $n\ge b_0$. Luego $2b_0\le h-t$ y $3w\le a+2b_0-2t\le3h$. También $n+f+w=n+2f+b_0-t\le a+t$ y $f>t$ implica $n\le a-w$. El incremento $b_0-t$ de $w$ cubre todo el posible déficit tardío porque $O_H\ge t$.
- Con $h+1<m=n\le a-2$ se pierde exactamente una pareja por la cota total y a lo sumo una por la tardía. Como $t\ge2$, $t-1\ge\lfloor2t/3\rfloor$.
- Para las dos demandas máximas $f=0$. Con $s=1$ las dos mayores capacidades ofrecen suficientes pagos tardíos y el auxiliar usa una segunda letra del color correspondiente. Con $s\ge2$ y $d\le a-2$ se aplica §7. Para $d=a-1$ se sigue el tratamiento de Paridad inferior sin letras centrales adicionales. La capacidad uno en la última fila o la dos en la penúltima completa el segundo pago de $B$ sin obstaculizar la mixta que se cierra en la última fila para $\epsilon=1$.

## Ronda 7. Dos residuos positivos y conclusión

En la versión ampliada, con $s\ge2$, $\Delta\le2a-2$ y $R_B,R_C\ge2$ se aplica el calendario de Mixtas constantes a la parte situada después del prefijo. Para $U_i\ge d$, (1) da $U_i-d+P_i\le a(b_i-s)/2$. Para $U_i<d$ basta $m_i<a\le aR_i/2$. El inventario puro es par y positivo en cada color y permite la frontera requerida. Se usa la construcción numérica de aquel lema, sin necesitar una geometría auxiliar con los totales reducidos.

Todas las llegadas están a la derecha de las primeras dos mixtas. Su conversión deja disponible el corte tras $BB$ con avance $\beta-\gamma$ en el caso directo. El caso intermedio usa las dos orientaciones internas de la mixta. Las $d$ oportunidades adicionales de cada color cubren $U_i-U_i'=\min(U_i,d)$. Para $\Delta=2a-1$ se vuelve a los calendarios con $H=d=a-1$, sin invocar el §7 para esa conversión.

La versión corregida cubre también el caso de ambos $R_i$ nulos con $D=3$ y $n\ge h$ mediante el apéndice. Los lemas de entrada y la cuenta de la pila virtual se usan con las hipótesis declaradas. No encontré una dependencia circular ni una rama pendiente en el enunciado de paridad igual para $D\le4$.
