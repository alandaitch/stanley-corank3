# Revisión independiente de las mixtas constantes y de la frontera de tres letras

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen.** Revisé en papel [Mixtas constantes](MIXTAS_CONSTANTES.md) y [Frontera de tres letras](FRONTERA_TRIPLES.md). No encontré una obstrucción al teorema con $Z=as$ y los dos límites de su ecuación (1). La primera versión de la prueba necesitaba una precaución para el caso $q_i>0$, $R_i$ impar y $m_i<a/2$. La frontera reforzada de la segunda versión permite recuperar simultáneamente los pagos puros que faltaban en ese caso. No se necesita esa hipótesis adicional. No leí código del autor ni usé ensayos numéricos.

## 1. Hipótesis y capacidad disponible

Cada terna $ABC$ usa una incidencia de cada par de colores. Cada terna $Aii$ o $AAi$ usa dos pares entre $A$ e $i$. La unicidad de la recta que pasa por dos puntos da
$$
 2U_i+2P_i+Z\le ab_i,\qquad
 P_B+P_C+3F\le\binom a2.
$$
Los emparejamientos de cada centro superior dan $s\le\min(b,c)$. Con $P_i=aq_i+m_i$, $0\le m_i<a$, y $R_i=b_i-s-2q_i$, se obtiene
$$
 R_i\ge2m_i/a,\qquad U_i\le\lfloor aR_i/2\rfloor-m_i.
$$
La condición (1) es por tanto automática si $b_i-s$ es par o si $P_i\ge a/2$. Como cada $q_i$ requiere una pareja pura de su color, comprobé también $q_i\le\lfloor(b_i-s)/2\rfloor$. Si $R_i$ es par y $m_i>0$, necesariamente $R_i\ge2$ y se puede excluir de las permanentes la pareja que toca la frontera. Si $R_i$ es impar, toca la frontera una suelta, independiente de las parejas seleccionadas.

Poniendo $m\ge n$ para los dos residuos y $E=m+n$,
$$
 D=a-1-2(q_B+q_C),\qquad S=Da/2-E=\binom a2-P_B-P_C\ge3F.
$$
En particular $0\le D\le a-1$ y $D\equiv a-1\pmod2$. Un conjunto de $D$ capacidades distintas estable por complemento tiene suma $Da/2$. Si $a=2h$, debe contener la capacidad fija $h$. Lo que queda se divide exactamente en $q_B+q_C$ pares complementarios. Para $D=1$ con préstamo se usa una terna simétrica en vez de separar desde el principio un conjunto central simétrico de una sola capacidad.

## 2. Auditoría de la frontera

Para $k\le s$, [CT, §3](CINCO_TIPOS_TRES_COLORES.md) permite $X^s C^q B^p$ en la primera fila de $A$, con $p=b-s$, $q=c-s$. En esa palabra la suelta de cada potencia impar puede colocarse en el extremo de contacto y dejar contigua la pareja inmediata del mismo color cuando hay al menos tres letras. El transporte de CT se verifica sobre la palabra abierta, por lo que la elección no afecta la ventana. El caso de un solo color puro siempre está en esta rama. Si $k>s$, ambos inventarios puros son positivos y $p\ge2$. Para ambos pares, o para $p$ par y $q=1$, basta la frontera de [Dos arriba](DOS_ARRIBA.md).

Para las nueve filas nuevas usé $l=k-s$, $d=p-l-1$, $e=q-l$ y el $u$ de la tabla. El prefijo superior $(LS)^{(l-u)/2}$ y el inferior $X^{l-u}$ tienen igual masa. Por cada $XX$ los cortes inferiores alcanzan los finales de $L$ y $LS$ con diferencias $\beta-\gamma,0$. Quedan $u+1+d$ letras de $B$ y $u+e$ de $C$ arriba, y una $B$ menos abajo. La tabla siguiente da los sobrantes en ambos niveles tras los núcleos indicados y los índices de los bloques superiores que sirven a los cortes inferiores no iniciales. El primer bloque de cada núcleo tiene índice uno.

| Fila | Arriba | Abajo | Sobrantes $B,C$ | Índices de los testigos |
|---:|---|---|---|---|
| 1 | $CBL$ | $XB$ | $d-1,e$ | $2,3$ |
| 2 | $SBL$ | $XX$ | $d,e$ | $2,3$ |
| 3 | $SBL$ | $CXB$ | $d-1,e-1$ | $1,2,3$ |
| 4 | $LCSL$ | $XCXB$ | $d-1,e-1$ | $1,2,3,4$ |
| 5 | $LCS$ | $XCC$ | $d,e-2$ | $1,2,3$ |
| 6 | $LCSL$ | $XXX$ | $d,e$ | $1,3,4$ |
| 7 | $SCBL$ | $XCX$ | $d,e-1$ | $j,3,4$ |
| 8 | $SCBL$ | $XCCB$ | $d-1,e-2$ | $j,3,3,4$ |
| 9 | $LSCBL$ | $XXXB$ | $d-1,e$ | $1,2,4,5$ |

En 7 y 8, $j=2$ si $2\gamma\ge\beta$ y $j=3$ en otro caso. En efecto, al corte $\beta+\gamma$ le corresponden $3\gamma$ o $\beta+3\gamma$ respectivamente. Las diferencias $2\gamma-\beta$ y $2\gamma$ se encuentran en $[0,\beta]$ en las regiones correspondientes. Los otros índices dan exactamente los desplazamientos anunciados. En particular la frontera permite todos los pesos, aunque estos dos testigos cambian de índice según la razón de pesos.

Todas las cantidades de la cuarta columna son pares no negativas bajo las hipótesis de la fila respectiva. Para $u=3$ se tiene $l=q\ge3$. Los sobrantes se pueden concatenar como potencias de $C$ y luego de $B$. El extremo superior del núcleo queda adelantado en $\beta$, de modo que cada corte inferior adicional puede usar el corte superior correspondiente o el inicio de la pareja que lo cubre. Las parejas puras superiores se pueden abrir. Los núcleos de abajo admiten las marcas de parejas de [SC, §5](CINCO_TIPOS_SIN_COTA.md). La posible $C$ sobrante está inmediatamente antes de la última $X$ y una $B$ suelta en la cola no requiere ir al final. Al bajar por primera vez la cantidad de mixtas la $C$ liberada toca a la sobrante previa si existía.

Los contactos $C\mid B$, $S\mid B$ o $L\mid C$ dejan efectivamente la pareja del mismo color junto a cada suelta de un color impar con al menos tres letras. Los prefijos y sufijos añadidos no separan esos bloques. Por tanto los dos contactos reforzados se pueden pedir en una misma palabra. Esta comprobación es necesaria, ya que una mera permutación de las sueltas después de recibir la base podría haber perdido cortes.

## 3. Recuperación de parejas puras

En una pareja permanente ordinaria, $i_1,A_w,A_v,i_2$ con $w>v$ y $w+v=a$, las dos llegadas pueden pagar desde su inserción. El total es $a$. Si $R_i$ es par, los $R_i/2$ pares no seleccionados ofrecen inicialmente $aR_i/2$ pagos puros. Cada pago residual en un extremo o auxiliar inutiliza a lo sumo una pareja de esa fila. Quedan al menos $aR_i/2-m_i\ge U_i$. Si se usan los dos lados de una misma pareja en una fila, solo se pierde una vez esa pareja.

Si $R_i$ es impar, la suelta central permite todos los pagos centrales de ese color sin sacrificar un pago puro. Si $m_i\ge a/2$ y se necesita auxiliar, las construcciones dan al menos $\lceil a/2\rceil$ pagos centrales. El número de pagos auxiliares es a lo sumo $m_i-\lceil a/2\rceil$. Si no se usa auxiliar, se conservan todos los lugares puros no seleccionados. En ambos casos alcanza la cota del §1. Para $m_i<a/2$ y $q_i=0$ alcanza directamente (1).

Queda el caso delicado $R_i$ impar, $m_i<a/2$ y $q_i>0$. Hay al menos tres letras puras de ese color. La frontera del §2 permite elegir como permanente la pareja contigua a la suelta. Desde fuera hacia el centro se fija
$$
 i_1,A_w,A_v,i_2,i_3\mid\text{intervalo},\qquad w>v.
$$
Se pueden activar $i_1i_2$ antes de la primera llegada e $i_2i_3$ desde esa llegada hasta la segunda, salvo las filas en que se use $i_3$ en el intervalo. La primera franja tiene $a-w$ filas contando la inicial. La segunda tiene $w-v$. Por tanto se recuperan al menos
$$
 a-v-m_i\ge\lfloor a/2\rfloor-m_i
$$
pagos puros, ya que $v\le a/2$. No se interrumpe el pago de $i_1$ a la primera $A$ y, al llegar la segunda, se deja de usar $i_2i_3$. Con el préstamo especial del §5 de la nota, $v=a/2$ y el mismo cálculo es válido sin exigir $w+v=a$. En particular
$$
 a\lfloor R_i/2\rfloor+\lfloor a/2\rfloor-m_i
 =\lfloor aR_i/2\rfloor-m_i\ge U_i.
$$
La primera fila solo utiliza parejas de la palabra recibida. La nueva pareja $i_2i_3$ se cierra después de esa fila. Los dos colores pueden recuperar a la vez, pues los tríos de letras inferiores son disjuntos y no se usa auxiliar de un color que recupere.

## 4. Cálculo general dentro del intervalo

Cuando todas las $D\ge2$ capacidades elegidas van al intervalo, las filas con al menos una llegada son las últimas $w_1$, y las que tienen al menos dos son las últimas $w_2$. El número de filas con cantidad impar de letras insertadas es $L=w_1-w_2+w_3-\cdots$. Los $x$ pagos simples y $y=(E-x)/2$ dobles son realizables exactamente bajo (3). Las primeras dos condiciones dan números enteros no negativos $y,m-y,n-y$. Las dos últimas son las condiciones de espacio para $x+y$ filas ocupadas y $y$ dobles.

El orden indicado para reservar los simples permite usar primero las filas de una sola llegada y aprovechar después el máximo posible de filas impares. Si $x\le w_1-w_2$, todas las filas aptas para dobles siguen disponibles. Si $x>w_1-w_2$, quedan $w_1-x\ge y$ de ellas. Los simples invierten la paridad de exactamente $x$ cantidades y los dobles no la alteran. Tras la elección quedan $|L-x|$ cantidades impares. Los pagos a los extremos quitan la primera y/o la última letra disponible, de modo que el resto es un segmento. Dentro de él hay en total
$$
 \frac{S-|L-x|}{2}
$$
lugares para $AA$. No se requiere usar las mismas parejas en filas vecinas. La condición (4) es suficiente para poder marcar $f=\lfloor S/3\rfloor$.

En efecto $L\equiv Da/2\pmod2$ y $x\equiv E\pmod2$. La desviación tiene la paridad de $S$. Para $S>0$, las desviaciones de esa paridad de hasta dos caben en $\sigma=S-2f$. También caben las de hasta $S/3+1$, pues $\sigma\ge S/3$ y la siguiente cantidad de la misma paridad sería $\sigma+2$.

## 5. Capacidades pequeñas y cantidad par

**$D=0$.** Se tiene $E=F=0$. Todos los pagos superiores mixtos se hacen en los puestos permanentes. El recuento de parejas puras del §3 sigue siendo necesario cuando algún $R_i$ es impar y $q_i>0$. También se aplica a $a=1$, con todos los pagos que usan una letra anterior de $A$ nulos.

**$D=1$.** Se tiene $a=2h$ y $S=h-E$. Si $f=0$, basta la única capacidad $h$. Para $f>0$, se tiene $3f\le h-E$, $h\ge3$ y $q_B+q_C=h-1>0$. De aquí
$$
 1\le h-2f<h<h+2f\le2h-1,\qquad h-2f\ge E+f.
$$
Las tres capacidades son simétricas en conjunto. Las dos mayores van a una pareja permanente y la menor al centro. En las últimas $h$ filas están las dos letras de la pareja. Al suprimir sus pagos a las letras inferiores en $f$ de esas filas, la pareja permanente paga $2h+2f-2f=a$. Se pueden cerrar $f$ parejas $AA$. Si se necesitan solo $F<f$, se dejan las dos $A$ sueltas en las $f-F$ filas correspondientes, sin reponer los pagos a las inferiores. El centro tiene filas suficientes para $E$ pagos simples. Los lugares recuperados del §3 son anteriores a la segunda llegada y por tanto independientes de la elección de las $f$ filas.

**$D=2$.** En el problema original $a$ es impar. Por tanto la excepción formal $m=n=a/2$ no se puede presentar. Se tiene $n\le\lfloor a/2\rfloor$, $m\le a-1$ y $m+n\le a$. La intersección prevista para $w$ es no vacía. El valor $(a+t)/2$ pertenece a $[m,a-n]$ y dista a lo sumo media unidad del intervalo de enteros permitidos, incluso en $t=0$ y $t=a-1$. Se obtiene $w> a-w$, $w\ge m$, $a-w\ge n$, y $|2w-a-t|\le1$. Para $S=0$ se elige $w=m$ exactamente.

**$D=2r\ge4$, $n\le a-2$.** Se tiene $a\ge2r+1$ impar y $S\ge(r-2)a+2+t$. Con $x=t$, las condiciones (3) piden solo $m\le w_1$ y $n\le w_2$.

- Para $r=2$, las cuatro capacidades son distintas pues $a-1>w_2>a/2$. El máximo de $L=2(a-1-w_2)$ es al menos $t$ si el límite inferior de $w_2$ es $n$, y es $a-3$ si lo fija $(a+1)/2$. Los valores pares empiezan en dos. Como $t\le a-1$, la desviación mínima es a lo sumo dos.
- Para $r=3$, las tres capacidades altas son estrictamente mayores que $a/2$. La expresión $2+2w_3-a$ recorre de tres a $a-4$ en pasos de dos. La desviación mínima es a lo sumo tres y $S\ge a+2\ge9$.
- Para $r\ge4$ se toman las $r$ capacidades mayores y sus complementarias, sin repeticiones. Si $r$ es par, $L=r$. La cota inferior de $S$ domina $3r$ por $a\ge2r+1$. También domina $3(t-r)$, porque al restarlo queda al menos $(r-2)a+2+3r-2t\ge(r-4)a+4+3r$. Si $r$ es impar se tiene $r\ge5$, $0\le L,t\le a$ y $S\ge3a$.

## 6. Cantidad impar y ramas excepcionales

Para $D=2r+1\ge3$, $a=2h$ y $h\ge r+1$. En una lista simétrica los términos complementarios tienen el mismo signo en la suma alternada. Al sumar sus contribuciones con la de $h$ se obtiene siempre $L=h$. Con las $r$ capacidades mayores y sus reflejos, $w_1=2h-1$ y $w_2=h$ si $r=1$, o $2h-2$ si $r\ge2$.

Dejando aparte $m=n=a-1$ y, para $r=1$, $E=3h$, se tiene $E\le w_1+w_2$. Para $r=1$ se usa $S\ge1$ y para $r\ge2$ se usa $n\le2h-2$. Las cotas de (5) son compatibles porque $t\le E$, $E+t=2m\le4h-2$ y $E-2w_2\le4h-2-E$. Ambas puntas tienen la paridad requerida. Si $h$ cae dentro, la desviación es a lo sumo uno. Si $r\ge3$, basta cualquier punto admisible, pues $x\le2h-1$ y $S\ge3h$.

Para $r=1,2$ comprobé las cuatro maneras de que $h$ esté fuera del intervalo.

- Si $E<h$, se usa $x=E$ y $3(h-E)\le S$.
- El extremo inferior $E-2w_2$ no puede exceder $h$. Para $r=1$ se usa $E<3h$ y para $r=2$ se tiene $E-2w_2\le1$.
- Si $t>h$, se usa $x=t$. Con $r=2$ se tiene $S\ge h+2+t\ge3(t-h)$. Con $r=1$ solo se precisa otra construcción cuando $t-h>\sigma$.
- Si $4h-2-E<h$, se toma $x=4h-2-E$. Con $r=1$ se fuerza $E=3h-1$ y la desviación es uno. Con $r=2$ solo queda por tratar $E-3h+2>\sigma$.

**Tres capacidades con $t-h>\sigma$.** La condición equivale a $m+f>2h$. Como $m+n+3f\le3h$ se sigue $n+2f<h$. Por tanto $0<f<h/2$ y $m>h$. Las capacidades $h+f,h,h-f$ son distintas, positivas y simétricas. Las de los extremos se pueden emparejar durante $f$ de sus $h-f$ filas comunes. Quedan $h$ filas para el primer pago y $h-2f\ge n$ para el segundo. El auxiliar de capacidad $h$ cubre $m-h\le h-1$ pagos. El primer color tiene $R_i\ge2$ y cumple la exigencia de $h$ pagos centrales.

**Tres capacidades con $E=3h$.** Ambos residuos superan $h$ y están por debajo de $2h$. Las capacidades $n,h,2h-n$ son distintas. Al entrar la de $h$ se la inserta del lado del primer color sin quitar a la de $n$ el contacto con el segundo. El auxiliar aporta $2h-n=m-h$ pagos. El objetivo interno es cero. Si $D=3$ y $m=n=a-1$, entonces $4h-2\le3h$ y $h\ge2$ obligan a $h=2$. Por tanto este mismo caso cubre la aparente excepción.

**Cinco capacidades.** Si $E-3h+2>\sigma$ se obtiene $E+f\ge4h$ y luego $2f\le h$. Para $m=n=2h-1$, $f=\lfloor(h+2)/3\rfloor$ también cumple $2f\le h$ para $h\ge3$. Con $v=\max(2,f)$ se tiene $2\le v<h$, $v+f\le h$. La lista $2h-1,2h-v,h,v,1$ es estrictamente decreciente y simétrica. Se coloca la de capacidad $v$ entre las de $2h-1$ y $2h-v$ cuando llega. Hay al menos $f$ filas comunes para el emparejamiento de las dos últimas del intervalo. La primera paga hasta $2h-1$ veces, la de $2h-v$ puede pagar $2h-v-f\ge h$ veces. Si hace falta auxiliar, $n>h$, $R_i\ge2$ y el faltante es a lo sumo $v+f-1\le h-1$. La capacidad uno queda libre.

## 7. Dos residuos máximos y orden simultáneo

Si $m=n=a-1$, las únicas ramas restantes son $D=4$ y $D\ge6$. Pongo $k=D-4$. Las $k$ capacidades centrales consecutivas existen porque $k\equiv a-1\pmod2$ y $k\le a-5$. Sus extremos, si no son vacías, son $(a-k+1)/2$ y $(a+k-1)/2$, entre tres y $a-3$. Las capacidades $a-1,a-2$ mantienen el contacto con los extremos y la de uno completa el segundo pago. Hay lugar auxiliar porque $R_i\ge2$. Además $a-2\ge\lceil a/2\rceil$ para $a\ge5$. La capacidad dos no se necesita.

Colocando las $k$ letras interiores en orden de llegada, cada pareja consecutiva aporta tantas filas como la capacidad menor de sus dos letras. La suma es $l(a-1)/2$ para $k=2l$ y $la/2$ para $k=2l+1$. El objetivo es $\lfloor(ka/2+2)/3\rfloor$. Para $k=0$ es cero. Para $k=2l\ge2$ basta $l(a-3)\ge4$, válido desde $a=7$. Para $k=2l+1\ge3$ con $l\ge2$ basta $(l-1)a\ge4$. Si $l=1$, la oferta y el objetivo valen $a/2$. El caso $k=1$ ya se trató entre las cinco capacidades.

En todas las ramas se puede elegir una única palabra de letras con todas las posiciones futuras. Las permanentes se insertan dentro de sus parejas. Las del intervalo se insertan en el contacto entre colores y las auxiliares al lado exterior de una pareja no permanente. Una auxiliar no se coloca entre las dos letras de una pareja pura que debe poder cerrarse. Si un color recupera en su trío, no usa auxiliar, y la pareja de ese trío se reserva desde el inicio para las permanentes. Las letras sin función se pueden añadir al final. Al omitir las letras ausentes, los extremos del intervalo siguen accesibles cuando se necesitan y no se separa ninguna pareja fija $BC$.

El orden maestro garantiza las ventanas para todas las elecciones de parejas consecutivas disjuntas. Las posibles activaciones puras contadas en el §3 están en letras libres una vez asignados los pagos mixtos. Las $AA$ seleccionadas se pueden abrir sin crear pagos de otro tipo. La entrada desde $B$ sigue siendo válida porque en la fila inicial de $A$ solo se abren parejas puras ya suministradas por la frontera. Así se pueden satisfacer simultáneamente los totales $Z,U_B,U_C,P_B,P_C,F$ y los pagos de las clases inferiores. La conclusión sobre la serie y la pureza se obtiene por el pegado de [Dos primeras](DOS_PRIMERAS.md).

**Alcance.** La prueba requiere divisibilidad de $Z$ por $a$ y la condición (1) en los dos colores inferiores. La frontera reforzada elimina la precaución adicional sobre residuos pequeños, sin eliminar esas dos hipótesis.
