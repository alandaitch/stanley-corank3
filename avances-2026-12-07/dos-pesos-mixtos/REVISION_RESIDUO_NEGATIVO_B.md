# Segunda revisión independiente de Residuo negativo

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [Residuo negativo](RESIDUO_NEGATIVO.md) en papel, sin programas del autor ni revisiones ajenas. Tomé las entradas y los calendarios citados como lemas. Confronté con sus enunciados y repartos las exigencias que aparecen al faltar una letra de $J$. No encontré una excepción dentro del intervalo enunciado.

## 1. Extremos y disponibilidades

De $b_J-s=2q_J-1\ge0$ resulta $q_J\ge1$. Para $T$, un residuo negativo sería a lo sumo $-2$ por paridad y contradiría $2(U_T+t)\le aR_T+\Delta$ dado que $\Delta\le2a-2$. Para $J$ queda $2(U_J+p)\le\Delta-a$, de donde $\Delta\ge a$. Los pares de $A$ dan $m+n+3F\le Da/2$ y $a\ge D+3$. Por tanto $a\ge3$.

Si $a=2h$ se tiene $g=d-h$ con las dos paridades de $\Delta$. Si $a=2h+1$, $g=d-h-1+\epsilon$. En este segundo caso $\epsilon=1$ implica $d\le2h-1$. Se deduce siempre
$$
 0\le p\le g\le h-1,\qquad d=h+\eta+g\ge h+p .
$$
Esto incluye $\Delta=a$ con $g=p=0$, y $\Delta=2a-2$ con $d=a-1$.

La subpalabra requerida es la primera opción de Entrada desigual en cualquiera de las paridades. El lado de $J$ tiene exactamente $q_J-1$ parejas fuera de las mixtas y una suelta. En el de $T$ pueden reservarse $q_T$ parejas dejando la contigua al tramo para pagos tempranos cuando $R_T\ge2$. Si $R_T=0$, aun cuando la pareja contigua sea permanente o falte, $t\le d$ y basta la liberada. Los $d$ lugares puros nuevos de $T$ se suman a $aR_T/2$. Los cobros a su cargo cuestan a lo sumo $t$. La eventual unidad adicional por conversión se revisa abajo.

## 2. Las dos disposiciones

**I.** Las $A$ que pagan en $J_3,J_2$ dejan a $W_J$ acceso a $J_1$ desde la liberación. Aunque las llegadas del tramo sean anteriores a ella, quedan fuera de las dos mixtas. $A_v$ se intercala entre las liberadas en $v\le h\le d$. El coste puro es como máximo $v+p$, pues se descartan todas las últimas $v$ filas y luego a lo sumo una más por pago residual. El margen sobre $g-p$ es como mínimo $h+\eta-v$. Si $a$ es par, $v\le h-1$. Si $a$ es impar y la conversión es directa, $\eta=1$ y $v\le h$. Por ello en el paso directo siempre queda una unidad y $v<d$. Para $D=0,a=3$ sigue valiendo, incluso con $d=1$, en cuyo caso hay una fila intermedia.

**II.** Cada capacidad del permanente queda al exterior de las mixtas. La menor necesita que la letra exterior liberada $J_1$ esté disponible. Para suma $a+e$, $e\in\{0,1,2\}$, de $w>v$ se deduce $v\le h$ en tamaño par y $v\le h+1$ en impar. Si $v>d$, se fuerza $a$ impar, $v=h+1$, $d=h$, $\eta=0$, $g=p=0$, $\epsilon=1$ y $w=h+2$. La llegada sigue siendo exterior y $BXC$ ya permite el pago en $J_1$. La mixta central se puede reorientar en el paso siguiente sin tocar esta letra.

El tramo interior para $p>0$ tiene $u\le p+1\le h$ y $u<d$ por $h\ge2$. Sus pagos en $J_2$ son disjuntos del permanente. Para $p=0$ no hay tramo interior. Antes de considerar omisiones, el margen puro es al menos
$$
 h+\eta+p-\max(v,u).
$$
Para $p>0$ es no negativo y, con conversión directa, al menos uno. Para $p=0$ solo se necesita un ajuste si $a$ es par y $v=h$, o si es impar y $v=h+1$. En ambos casos la suma es superior a $a$ y se omite el pago de $v$ en la última fila, de manera que $J_1J_2$ puede cerrarse allí. Esto añade uno incluso cuando $v=d+1$, pues la última fila había sido descartada. Si se quita el $AA$ por exceso de cierres internos, se mantiene esa omisión.

## 3. Ventanas

La fila intermedia permite que la palabra de letras sea $BCBC$ en el primer paso y $BBCC$ en el segundo, cambiando solo la orientación interna de la $X$ central. Las llegadas en cualquiera de esos pasos se insertan según el orden maestro. La única llegada interior de I que puede coincidir con $d$ tiene $v=h=d$ en tamaño impar, con $\epsilon=1$.

En el paso directo, para el corte tras la primera $X$ anterior, los avances son $2\beta-(\beta+\gamma)=\beta-\gamma$ por la derecha y $\alpha+\beta-(\beta+\gamma)=\alpha-\gamma$ por la izquierda. Ambos están en $[0,\alpha]$. Los demás cortes siguen el orden maestro a ambos lados de las cuatro letras de masa conservada. Ninguna llegada separa dos liberadas en ese paso. En I se tiene $v<d$ y en II $u<d$.

Si $J=B$, la apertura por la izquierda queda cubierta por los márgenes anteriores o los del préstamo. Si $T=B$, se paga en la primera $B$ cuando la llegada es del tramo y, si coincide con un permanente de $T$, se admite la apertura recuperando un cierre puro en la fila inicial de ese mismo permanente. Esa oportunidad está fuera de $aR_T/2+d$. Si la llegada corresponde a un permanente de $J=C$, se elige ese par para el lugar incompleto una vez decididas las capacidades y las transposiciones. También si hay préstamo se permite esa elección, pues el préstamo admite un lugar ordinario cuando el par impuesto es otro. Los tramos sin pagos y las capacidades sobrantes se pueden poner en la cola derecha.

## 4. Calendarios pequeños

- **$D=0$.** Todos los pares son complementarios, todos los residuos y $F$ son cero. Basta I.
- **$D=1$.** Si $p+2f>0$, no puede ser $h$ por $p+t+3f\le h$ y $p<h$. El préstamo consume dos capacidades distintas y deja la libre $h-p-2f\ge t$. Si ocupa el lugar incompleto, el segundo pago comienza en $h\le d$. Sus $f$ cierres internos finales devuelven $f$ oportunidades de $J_1J_2$ porque no hay tramo interior. El margen sobre $g-p$ es $p+f\ge1$. Si el préstamo es ordinario, I ofrece al menos la cota previa, con todos los pagos de $J$ ya cubiertos. Sin préstamo, el tramo de $T$ con capacidad $h$ puede cobrar en $d$ si esta coincide con su llegada.
- **$D=2$.** Al retirar $w',v'$ según Cuatro capacidades, §3, las transposiciones dan $\lfloor(a-w'-v')/2\rfloor\ge f$ pares de exceso dos. La pérdida respecto de $a-m-n$ es a lo sumo uno, salvo $m=1,n=0$, donde $a-1$ es par y al menos cuatro. También allí $\lfloor(a-3)/2\rfloor\ge\lfloor(a-1)/3\rfloor$. La capacidad de $J$ cuando cobra es a lo sumo $p+1$. En el empate se da la mayor a $T$. Una capacidad sin pagos puede ir al final. La sustitución exigible para $T$ no afecta ningún $AA$.
- **$D=3$, $0<m<h$ y $m\ge2n$.** El menor tiene dos capacidades y puede cobrar $n$ veces entre las últimas $h$, conservando $f$ cierres por $n+f\le h$. En I el tramo de $J$ puede empezar antes de la liberación. Si el menor es $T$ y debe pagar en la llegada de $a-m$, esa fila no servía para cierres internos. Si debe hacerlo en $h$, reserva esa fila al elegir las $n$ oportunidades. Para $m=n=0$ basta el tramo apartado que produce $h$ cierres.
- **$D=3$, $m<h$ y $m<2n$.** Aquí $0<p<2t$, $1\le f<h$ y $p+2f<2h$, por lo que el préstamo ordinario tiene $w>v$. Si $v\ne h$ se cumple $v\le p+h-1<d$. Si $v=h$ y $f\ge2$, las capacidades corregidas son $2h-f+1,h+1$, con complementarias $f-1,h-1$. Todas y el centro son distintas. El $AA$ final del préstamo restituye un cierre puro en II, dejando pérdida $h\le h+p-1$. En ambos casos el préstamo incompleto conserva margen uno, y si es ordinario vuelve a bastar I. Como $d>h$, el tramo de $T$ no tiene que adelantar su pago. Para $f=1,v=h$ solo ocurre $h=3,p=t=2$, con $d=5$. Los pagos de $J$ en 2 y 3 y el $AA$ en 1 caben en las capacidades 4 y 2, y la llegada de 5 es exterior en I.
- **$D=3$, $m\ge h$.** Entonces $m=t$ y $p=n<h$. En los repartos de Cuatro capacidades, §4, $p\ge2$ usa una sola capacidad $p$, $p=1$ usa $2,1$ cobrando en 2 y haciendo $AA$ en 1, y el caso cero no precisa tramo. Se cumple la cota de $u$ en II. Si $T$ usa $t+1,1$ en vez de $t$, se tiene $d\ge t+1$ tanto para $t=h,p\ge2$ como para $t=2h-2,p=h-1$. En ambas cobra en $2,\ldots,t+1$. Para $p\le1,t=h$ queda la capacidad $h+1$ que puede hacer el cambio de fila. En los demás casos $t$ paga siempre, y si empieza antes de $d$ tiene la pareja exterior. Así se mantienen las cuentas de exceso y los cierres de la referencia, incluido $3h-t-p=3$.

## 5. Cuatro o más

Con $D=4$ y $m\ge h$, la desigualdad $n\le p<h$ excluye la rama de demandas iguales. Los repartos de Cuatro capacidades, §6, dan el individuo de capacidad $m$ a $T$ y la terna a $J$. Su cota de pagos tardíos se aplica con $b_0=n$, $H=d\ge h+p\ge2n$. Si $0<m<h$ la terna tiene tres letras en las últimas $m+1$ filas. Cuando el menor es $T$ y debe alterar un pago por la llegada, pierde a lo sumo una pareja. Hay margen porque $a-2m+n-3\ge n>0$. Para $n=0$ no hace falta sustitución en la terna, y con ambos residuos cero la cola alcanza.

Desde $D=5$ quedan excluidas las ramas con auxiliar y las dos demandas máximas por $n\le p<h$. Los calendarios citados permiten todos los cobros de $J$ en el intervalo final y los de $T$ allí si $R_T=0$, con la sustitución en $d$ cuando corresponde. Las capacidades restantes son complementarias y se aplica I.

En consecuencia cada caso cubre los pagos exactos y deja suficientes cierres puros e internos. Las aperturas sobrantes conservan las ventanas y las omisiones. La serie y la pureza se apoyan en la identidad de la pila virtual citada por el autor. El dictamen se limita a $R_J=-1$ y $0\le\Delta\le2a-2$.
