# Revisión de Hasta cuatro capacidades libres con clases inferiores de igual paridad

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

**Ronda 1.** Verifiqué las secciones 1 a 4 a mano. No leí programas del autor. La primera lectura no detectó la omisión de un salto en la frontera $m=h$ del §4, señalada por otro revisor. Verifiqué su corrección en la tercera ronda. Pedí precisar que la expresión geométrica de (2) vale también antes de imponer un límite al exceso de la suma de las capacidades, porque más adelante se usa para préstamos mayores.

**Ronda 2.** Verifiqué las secciones restantes. Señalé una diferencia de alcance entre el primer enunciado y el caso de dos lados con pago temprano que figuraba al final. La construcción con déficit de una unidad por permanente en §5 fue una sugerencia mía al autor. Para ese reparto conviene cotejar también otra revisión independiente. Distingo los argumentos del manuscrito inicial de las eventuales simplificaciones posteriores.

## 1. Entrada y recuperación

Las cuentas de pares reales son las de Paridad inferior. En particular $D\ge0$ por la cuenta interna de $A$, y $R_i\ge0$ porque un valor par negativo haría negativa la cota superior de (1). Con $s=1$ el emparejamiento de cada centro da $U_i\le a(q_i+R_i/2)$. Así $G_i>m_i$ implica que hay un permanente del lado en cuestión. Como los pagos de ese lado se hacen entonces sobre la liberada o dentro de los permanentes, se puede elegir el permanente junto al tramo.

En el traslado de una capacidad complementaria el segmento $A_wW_i$ pierde una letra exterior y conserva la longitud de $W_i$. Para el arreglo sin traslado, $i_1i_2$ se puede cerrar antes de la llegada de $A_w$. Además, con $A_w$ presente, $A_v$ ausente y el tramo vacío, queda disponible $i_2i_3$ si se abrió la mixta. La suma de esos dos intervalos es
$$
 a-w+\max(0,\min(d,w)-\max(v,t)).
$$
Esto vale para cualquier $w>v$. Si $w+v\le a+2$ y $t\le v$, la cota es al menos $\max(1,d-2)$ para $d\le w$ y es $a-v$ en caso contrario. En el último caso $v\le\lfloor(a+1)/2\rfloor$ y $d<a$. En ambos se llega a $\lfloor d/2\rfloor$. Si $t>v$ vale la cota inferior $\min(a-t,d-t+1)$ porque $a-w\ge1$. Basta $t\le m_i+1$. Ninguna de las dos ventanas de recuperación incluye la última fila. Es compatible allí con un $AA$ por exceso de dos o una omisión por exceso de uno.

Con dos mixtas y $n\le d$ se verifica $0\le r\le n$, $z=2r+\epsilon$, $y+z=H=\min(a-1,d+n+\epsilon)$. Si hay una fila común y $r>0$ basta incluir $r$ pagos por color contando el común. La unión y la primera fila de conversión ocupan como máximo $2r$ filas. Poner $BXC$ en ellas recupera la pérdida de $r$ lugares puros por lado respecto de usar $d$ filas con $BBCC$. El caso $r=0$ solo pide un paso intermedio si $\epsilon=1$. Cuando $z=0$ y $n>0$, la igualdad $y=d$ exige $d=a-1$. Toda llegada de permanente queda entonces a la derecha porque $m\le d$. Una llegada de tramo a la izquierda puede atender la primera $B$ si se hace el pago en esa fila. Con un solo tramo activo y sin pareja temprana, el reemplazo por la fila $d$ se hace si la capacidad correspondiente llega por la izquierda en la conversión. Si se paga todo el residuo de un lado en un permanente, no hace falta usar en ese lado la letra liberada.

## 2. Cero, una y dos capacidades

Con cero, el inventario de pares de $A$ se agota en los permanentes. Con una, hay $h-1$ permanentes y para $h\ge2$ al menos uno. El préstamo usa $h+p+2f,h$ y deja $h-p-2f\ge r'+f$ si $0<p+2f<h$. En ese lugar hay $a+p+2f$ oportunidades de pago y se retiran dos por cada pareja interna. Si $p+2f=h$, la cuenta $p+r'+3f\le h$ fuerza $r'=f=0$, por lo que el centro libre basta. La igualdad $p+2f=0$ tampoco requiere préstamo.

Con $s=1$ la recuperación ordinaria usa otro permanente complementario del mismo color cuando existe. Si el color elegido solo tiene uno se tiene $h-1\le2$. Para un préstamo con $f=0$ las $h-p$ filas iniciales bastan. Con $f>0$ solo quedan $h=3,p=r'=0,f=1$ y las capacidades $5,3$. La oferta adicional es $1+\max(0,d-3)$, al menos $\lfloor d/2\rfloor$ para $0\le d\le5$.

Con dos capacidades retiradas de suma $w+v$, la pérdida $w+v-m-n$ vale a lo sumo uno salvo $m=1,n=0$. En la excepción $a-E$ es par y $\lfloor(a-E-2)/2\rfloor\ge\lfloor(a-E)/3\rfloor$, incluido $a=3$. El exceso de las parejas restantes se obtiene saltando las dos capacidades retiradas en la lista de bajos, o una por lado cuando $w>h$. En el segundo caso $v\le a-w$. No hay déficit y los unos tienen altos consecutivos. Intercambiar dos de esos altos contiguos da un cero y un dos. Se obtienen exactamente $\lfloor(a-w-v)/2\rfloor$ doses. La única capacidad de cada tramo satisface $t\le m_i+1$.

## 3. Tres capacidades y $n<h$

Con $m<h$ y $m\ge2n$, $3(n+f)\le3h+2n-m\le3h$. Se pueden evitar las $n$ filas de pago al hacer las parejas internas de la otra zona. Si $n>0$ se tiene $m\ge2$, de modo que $a-1$ no está en ninguno de los tramos. Si $m=n=0$ bastan las tres capacidades centrales.

Para $m<2n$ y $h\ge3$, cualquiera de los residuos $p$ cumple $p<2r'$, luego $p+2f<a$. La pareja prestada de capacidades $a-f,p+f$ tiene orden estricto y suma $a+p$. Las complementarias alcanzan las $f$ activaciones internas. Si $p+f=h$ y $f\ge2$, mover ambas prestadas una unidad hacia arriba deja las complementarias $f-1,h-1$, distintas porque $p>0$. La prestada da un $AA$ en la última fila y conserva $a+p$ pagos. La cuenta pura de ese lugar sin tramo es por lo menos $f-1=h-p-1\ge\lfloor d/2\rfloor-p$. Sin coincidencia central, para $p+f>h$ basta $f>h-p$. Para $p+f<h$ y $d\le a-f$ la oferta es $\max(f,d-p)$. Para $d>a-f$ es $a-p-f>h$.

La excepción con $f=1$ exige $h+2\le3h-E\le5$, por tanto $h=3$ y $m=n=2$. Los cobros en $1,2$ frente a $2,3$ dejan un $AA$ en 1 y contacto en 2. Para $h=2,m=n=1$ los dos pagos pueden hacerse en 2. Si se exige la llegada de capacidad 3 se mueve el segundo a 3 y en ese caso la conversión directa no pide intersección.

Con $m>h$ y $2\le n<h$ el exceso al retirar $m,n,1$ es
$$
 1+\mathbf1_{j\ge n-1}-\mathbf1_{j\ge a-m}.
$$
Los dos tramos de unos tienen altos consecutivos por separado, incluso si los umbrales coinciden. Su suma con los doses es $S_0-1$. Descontados hasta dos unos quedan al menos $\lceil(S_0-3)/2\rceil$ parejas internas, suficientes desde $S_0=4$. Para $S_0=3$, escribir $S_0=(a-m)+(h-n)$ da exactamente las dos posibilidades de la nota. En la segunda, con $m=a-2,n=h-1$, pagar en $[2,a-1]$ deja la fila 1 para el $AA$. La intersección en 2 es posible por $n\ge2$, y hay al menos $r$ cobros del mayor en la ventana porque $H\ge\min(a-1,2n)$.

Para $n\le1$ y $m>h$, las retiradas $m,1,2$ dejan excesos $2-\mathbf1_{j\ge a-m}$. Se suma una pareja interna en la última fila a las $\lfloor(S_0-3+n)/2\rfloor$ de los permanentes. Con $n=1$ el pago en 2 es tardío siempre que $s=1$ lo requiera. Si $s\ge2$ la intersección es posible en 2. Para $h=m=2$ la pareja de capacidades $3,1$ usa la última fila y el posible pago puede hacerse en 2 o en 3 si la conversión lo exige.

## 4. Tres capacidades y $n\ge h$

Para $s=1$ cada color tiene $R_i\ge2$ pues $\lfloor d/2\rfloor<h$. No se requiere recuperar lugares puros por $G_i>m_i$. Con $n=h$ el exceso en los permanentes al retirar $m',h,1$ es uno hasta el índice $a-m'-1$ inclusive. Para $m>h$ se usa $\lfloor(x-1)/2\rfloor\ge\lfloor x/3\rfloor$ con $x=a-m\ge1$. Con $m=h$ el $AA$ añadido en la fila 1 eleva la oferta a $1+\lfloor(h-2)/2\rfloor$ y el cobro común sigue siendo posible en 2.

Si $n>h$ y $f=0$, $n-h\le a-m$ alcanza con una sola letra auxiliar. Si $f>0$, quitar $m',n,t$ con $t=n-h$ hace que los altos salten primero en $x'$ y luego en $y'-1$, mientras el bajo salta en $t$. Se tiene $t<x'\le y'-1\le h-2$. La cantidad de unos es $x'-t\ge S_0-1$, con altos consecutivos, y la de déficits es $h-2-(y'-1)+1=t$. Así se pueden hacer $\lfloor(S_0-1)/2\rfloor\ge f$ parejas internas. El recuento $2t\le h-3$ y los $h-2$ permanentes permiten asignar todos los déficits a un solo color. Al activar cada uno de esos permanentes como pareja pura en la fila inicial se recuperan $t$ lugares, suficientes aun si cada pago en el auxiliar cuesta un lugar puro adicional. Esto evita una exigencia injustificada de separar temporalmente los pagos tardíos y los auxiliares.

En la versión inicial, para $s\ge2$, $d\ge n$ y algún $R_i>0$, el color sin pareja temprana, si existe, tiene residuo $p\le d$ y se puede tomar como $T$. El otro dispone de pareja exterior. Para $p>h$, $v=h$ y $u=a-p$ satisfacen $3f\le u$. Para $p=h$, $v=h+1$, $u=h-1$, se cumple $f<u$ incluso si $h=2$. El tramo de dos letras del lado $J$ puede hacer los $f$ cierres en las filas $u-f+1,\ldots,u$. Quedan $v-f$ cobros exteriores y $u-f$ interiores utilizables simultáneamente con los primeros. Se puede reservar un cobro interior en 1. Si se exige además el de la fila $a-1$ por la izquierda, solo sucede para $h=2,p=h$ cuando llega la letra de $J$. En esa fila es la única de su tramo y la demanda es al menos dos.

Cuando $\epsilon=0$ y $d<a-1$, los dos pasos de una sola mixta en $d+1,1$ permiten hacer los dos cobros hacia dentro en 1. Cada uno ahorra la unidad pura que se perdería respecto de $d$ filas con dos parejas liberadas. Si $d=a-1$ y llega un permanente a la izquierda, se puede abrir $BB$ y recuperar en el inicio cuando $q_B>0$. Con $q_B=0,T=C$ se puede reservar la pareja $S$ para el permanente de la primera llegada. Con $q_B=0,T=B$ y $R_B=0$, $b=s$ hace posible poner todos los permanentes después del prefijo $X^s$.

En la primera versión se incluía un empalme separado para $\Delta=2a-1$. Verifiqué la sustitución de $LS$ por $SBB$ frente a $XX$ o $XC$. El corte tras la primera mixta alcanza $SB$ con avance $\gamma$ y los finales de grupo con avance cero o $\beta$. Se pierde a lo sumo una pareja inicial $BB$, compensada por pagar en la letra exterior de $B$ en la fila donde se cierra la mixta central. Para este caso también se dispone del argumento del apéndice de tres capacidades, dado que $d=a-1\ge m$.

## 5. Cuatro capacidades

En la terna $x>y'>v$ se tienen $y'$ ofertas internas antes de pagar. El máximo de pagos en filas impares coincide con $\min(n,O,n-b_0+O_H)$ por selección primero en las filas tardías. Esto da la fórmula (3). La fila 1 es impar y cuando se exige el primer ingreso por la izquierda, $H=a-1$ y la llegada también es impar. No se imponen ambas prioridades juntas en la conversión directa.

Para $m<h$ la capacidad $v$ cubre $n$ y el truncamiento a $H$ cubre $b_0$. La oferta $a-b_1-1$ basta porque $3(a-b_1-1)+2\ge2a-E$, incluido $m=0$ desde $a=5$. Con $m=h,h+1$, los $O$ respectivos son $h,h+1$ y $y'$ alcanza la parte entera. Si $b_0\ge h$, forzosamente $H=a-1$ y no falta ninguna impar.

Para $m>h+1,m>n$ se tiene $t=a-m\le h-1$, $3f\le a+t-n$. Si $w=t+1$, de $n\le a-t-1$ se obtiene $3(n+f)\le3a-t-2\le3a-3$. Si $w=f$ las dos cotas de (4) se deducen de $n+3f\le a+t$ y $f>t$. Con $H<a-w$ y $b_0>t$ no hay dificultad si $w=t+1$ o $b_0\ge f-t$ porque $H\ge2b_0$ alcanza el segundo escalón. En la excepción $t<b_0<f-t$, la nueva baja $w=f+b_0-t$ satisface
$$
 4b_0<a-2t,\qquad 3w\le a+2b_0-2t<3a/2-3t\le3h.
$$
Se conserva $n+f+w\le a+t$ por $b_0<f-t$ y también $n\le a-w$ por $f\ge t$. Aunque el nuevo máximo cambie de posición respecto de $H$, basta $O_H\ge t$ y $w-(b_0-t)=f$.

Con demandas iguales entre $h+2$ y $a-2$, $t\ge2$ y se pierde a lo sumo una de las $t$ parejas internas. La oferta $t-1$ alcanza $\lfloor2t/3\rfloor$. En la excepción de dos máximos, $f=0$ y los lugares auxiliares de Paridad inferior no necesitan ninguna de las capacidades centrales. En el paso que cierra una mixta en la última fila, la letra de capacidad 2 puede quedar entre las dos $B$ sin tocar el par central.

## 6. Dos lados con pago temprano

Verifiqué también la lectura original para $s\ge2$ con ambos $R_i$ positivos y $n>d$. Se puede usar una pareja exterior no seleccionada por lado. Si $d=0$ o $\epsilon=1$ basta el empleo directo de esas parejas. Si $0<d<n$ y $\epsilon=0$ se sustituye una de las $d$ filas de dos parejas liberadas por dos de una sola mixta. Se pide la primera conversión en $d+1$ y una fila común con cobros hacia dentro. Cuando esa fila común es 2 y $d=1$, los índices 2 y 1 son precisamente los de una sola mixta. Queda recuperada la unidad pura por lado aun con esa coincidencia. Para un solo tramo activo basta situarlo en una pareja exterior después de todas las mixtas. Las disponibilidades en la fila inicial de los permanentes deficitarios siguen cubriendo cualquier coste adicional del auxiliar.

## 7. Ronda 3 y versión final

Verifiqué la revisión completa tras las observaciones de los revisores. El enunciado incluye ya ambos $R_i$ positivos, la fórmula (2) declara el alcance de su cota geométrica y el caso $a=1$ se sirve con la única fila de la clase superior. Los apartados que aquí se refieren a una versión anterior se reemplazan como sigue.

**La frontera $m=h$ y $n<h$.** Al quitar el centro $h$ entre las tres capacidades de la versión anterior, el último bajo de la lista emparejada podía saltar ese centro. Por ejemplo, al retirar $3,2,1$ de $1,\ldots,5$ queda el par $4,5$, de exceso tres y no dos. La versión corregida quita $h+1$ en vez de $h$ para $h\ge3$. Con $2\le n<h$, los altos $2h-j$ ya no saltan ninguna posición en $1\le j\le h-2$, y los bajos son $j+1+\mathbf1_{j\ge n-1}$. Hay un solo tramo de unos y el resto son doses. La oferta interna con la pareja adicional en 1 es $1+\lfloor(S_0-2)/2\rfloor=\lfloor S_0/2\rfloor$. El mayor paga en $2,\ldots,h+1$. Para $s=1$ cubre $\min(h,\max(0,d-1))\ge\lfloor d/2\rfloor$. Para dos mixtas, si $d\ge h$, $H\ge h+1$ pues $n\ge2$. Si $d<h$, se tiene $H\ge2n$ y se cubren al menos $\min(h,H-1)\ge n\ge r$ pagos del mayor en la ventana. La fila 2 permite el contacto común. Para $n=0,1$ se retiran $h+1,1,2$, todos los excesos son dos y se obtiene $1+(h-2)=h-1\ge\lfloor(2h-n)/3\rfloor$. La eventual sustitución cuando hay un único tramo activo no afecta la pareja de capacidades 1 y 2. Para $h=m=2$ se mantiene la construcción directa.

**Las dos mixtas con $n\ge h$ y tres capacidades.** Si $d\ge m$ se usa el apéndice de tres capacidades, con su revisión por otra instancia. Si $d<n$, ambos colores tienen pareja exterior y aplica el §7 nuevo. En el caso restante $n\le d<m$ se toma $p=n$ en la cuenta de esta revisión. Se cumple $d<a-1$ y no se necesita conversión directa. Quedan retirados tanto el argumento de la primera llegada con $d=a-1$ como la construcción separada de tres parejas contiguas para $\Delta=2a-1$. La reducción evita depender de esos dos argumentos.

**El nuevo §7.** Para ambos $R_i$ positivos y $\Delta\le2a-2$ se usan los calendarios de Mixtas constantes en la parte pura de la palabra. Si $U_i\ge d$ se cumple
$$
 U_i-d+P_i\le aR_i/2+aq_i=a(b_i-s)/2.
$$
Si $U_i<d$, $P_i=aq_i+m_i\le aq_i+aR_i/2$. Los inventarios puros son pares y positivos. La frontera entre dos parejas puras y cualquier auxiliar de la parte pura están después de las $s$ mixtas iniciales, incluso si se inserta justo entre la última de esas mixtas y la primera pareja pura. Todas las llegadas caen a la derecha del prefijo distinguido. No se postula otro matroide con los datos reducidos. La construcción aritmética de Mixtas constantes usa las cuentas acabadas de comprobar y el presupuesto inalterado de pares de $A$. Se corrige el déficit de mixtas por separado en las dos primeras y se recuperan hasta $d$ parejas puras por color. En $\Delta=2a-1$ los calendarios correspondientes a $d=a-1$ tienen la entrada alternativa indicada. Esto cubre también el máximo doble de cuatro capacidades, que solo usa el mecanismo de dos pagos de un color cuando $d=a-1$.

**Veredicto.** No encuentro objeciones pendientes en el texto revisado. La conclusión reúne los casos de igual paridad inferior, condicionada a los resultados de entrada, a la pila virtual y al apéndice expresamente citado. No agranda las hipótesis sobre rectas largas.
