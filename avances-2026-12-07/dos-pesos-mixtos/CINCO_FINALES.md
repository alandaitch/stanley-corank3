# Cinco capacidades con dos tramos y un auxiliar

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Hipótesis y dos aplicaciones

Usamos la notación de Mixtas constantes y Dos lados para las tres clases $A,B,C$, con $a=2h$ puntos en $A$, $b_B=b$ y $b_C=c$. Sea $s\ge1$ un entero con $b_i-s$ par no negativo para ambos colores inferiores. Se escribe
$$
 P_i=a q_i+m_i,\quad 0\le m_i<a,\qquad R_i=b_i-s-2q_i\ge0.
$$
Sean $m\ge n$ los dos residuos $m_i$, en cualquier orden si son iguales. En esta nota suponemos
$$
 D=a-1-2(q_B+q_C)=5,\qquad h\ge3,\qquad E=m+n,\quad S=5h-E,\quad
 F\le f=\lfloor S/3\rfloor .
$$
Se eligen cinco capacidades distintas en $[1,a-1]$, en conjunto estable bajo $w\mapsto a-w$. El resto son pares complementarios para los lugares permanentes de Mixtas constantes. Una letra de capacidad $w$ está presente en las filas $[1,w]$, numeradas desde el final. Para el color de residuo $m$ habrá un tramo $M$ y para el de residuo $n$ uno $N$. Cada tramo ofrece pagos en sus letras exteriores y parejas $AA$ entre las letras que quedan. Las dos letras exteriores son una sola cuando el tramo tiene tamaño uno.

En la aplicación se piden los $m,n$ pagos de color y al menos $f$ posibilidades de pareja $AA$. A diferencia de los tramos ordinarios, en el último caso necesitaremos un lugar auxiliar de uno de los dos colores. Cuando $n=0$ se puede dejar vacío el tramo de ese color. Si $m=n=0$ se pone todo en un solo tramo, el de $C$ cuando hay conversión directa.

- Para $s\ge2$, suponemos $as-Z=2d+\epsilon$, con $0\le 2d+\epsilon\le 2a-2$, $\epsilon=0,1$ y $U_i+m_i\le aR_i/2+d$. Las primeras dos $X$ del empalme de Dos lados se convierten en $BBCC$ en las últimas $d$ filas, pasando antes por $BXC$ si $\epsilon=1$. Si $R_i\ge2$ hay un extremo temprano en una pareja pura exterior y un extremo tardío en las dos letras liberadas. Si $R_i=0$ solo está disponible el tardío y entonces $m_i\le d$. Cada pago cuesta a lo sumo una pareja pura. Si en la conversión directa se inserta en el tramo del lado $B$ se puede exigir que haya allí un pago en el extremo liberado en la fila $d$ cuando $m_B>0$. Si $m_B=0$ no asignamos letras al tramo $B$. Para la inserción en el auxiliar se precisará una apertura en un caso de §3.
- Para $s=1$, escribimos $d=a-Z$ con $0\le d\le a$ y suponemos $U_i+m_i\le aR_i/2+\lfloor d/2\rfloor$. Se abre $X$ en las últimas $d$ filas. En cada tramo de demanda $z=m_i$ se pide pagar $g_i$ veces en el extremo tardío y $z-g_i$ en el temprano, para cualquier $0\le g_i\le\min(z,\lfloor d/2\rfloor)$. Si $R_i=0$ exigimos $g_i=z$, posible por la cota de incidencia. El pago tardío usa la letra liberada y no cuesta pareja pura. Para $U_i>aR_i/2$ hace falta además la recuperación de parejas en los permanentes del lado correspondiente. Aquí se da el calendario, compatible con esa recuperación porque esta desigualdad implica $m_i<h$. El auxiliar solo se usa del lado de residuo mayor que $h$.

Los extremos a los dos lados de un tramo pueden cambiar su uso según la fila. Después de quitar una letra exterior las demás siguen consecutivas. Así, si un tramo admite pagar en las primeras $z$ filas de la numeración inversa, sirve para $s=1$ marcando $g_i$ de esas filas entre las últimas $d$ de la pila como tardías. Para $s\ge2$ se usan las mismas filas, salvo que se exija la fila $d>z$ para la conversión. Entonces se sustituye una por $d$. Si falta el extremo temprano todos esos pagos siguen cayendo en las últimas $d$ filas. Con el auxiliar se darán instrucciones especiales.

## 2. Casos sin auxiliar

Escribimos $\pm j=\{j,2h-j\}$. En cada tramo llamamos $O$ al número de filas de tamaño impar antes de pagar. Es la suma alternada de las capacidades en orden decreciente. Si $u$ de los $z$ pagos caen en filas impares, se pierden por sobrantes impares tras los pagos
$$
 L=O+z-2u
$$
letras. Ofrecemos en conjunto $(S-L_M-L_N)/2$ parejas internas. Llegar a $f$ equivale a
$$
 3(L_M+L_N)\le S+4. \tag{1}
$$
En un tramo $\{\pm1\}$ vale $L\le 2h-z$ en cualesquiera filas, pues de las $2h-1$ filas con letra solo la fila 1 es par. Todas las asignaciones siguientes tienen máximo suficiente en cada tramo para su demanda.

**Si $n=0$**, usamos $M=\{\pm1,\pm2,h\}$ y dejamos $N$ vacío. Las filas impares son $1,[3,h],2h-1$, en total $h$. Pagando en $[1,m]$ se cubren al menos $\min(m,h)-1$ impares. Si se exige la fila $d>m$ y $m\ge2$ se omite la 2. Para $m\le1$ la cota es automática. Luego $L_M\le |h-m|+2$, suficiente por $h\ge3$ y $m\le2h-1$.

Suponemos en lo que sigue $n\ge1$.

**Si $m\le h$**, tomamos $M=\{h\}$ y $N=\{\pm1,\pm2\}$. La suma de pérdidas es a lo sumo $h-m+n+2$. Basta si $2n-m\le h-1$. En el caso restante $m=n=h$ se conserva el pago en la fila 2 de $N$, que es impar, de modo que se ahorran dos unidades.

**Si $m>h$, $n\le h$ y $E\le2h$**, ponemos $x=\max(m,h+2)$ y
$$
 M=\{x\},\qquad N=\{h+1,h,h-1,2h-x\}.
$$
Se tiene $O_N=x-h$, por tanto $L_M+L_N\le E-h+2(x-m)$. Basta para $E\le2h-1$ y también si $x=m$. Si $E=2h$ y $x=m+1$ se tiene $n=h-1\ge2$. Conservamos la fila $h-1$ de $N$, impar, aun si se pide la sustitución. Esto ahorra dos unidades.

**Si $m>h$, $n\le h$ y $E\ge2h+1$**, usamos $M=\{\pm1\}$ y $N=\{h-1,h,h+1\}$. Las filas impares de $N$ son $[1,h-1]$ y $h+1$. Siempre se puede tener $L_N\le h-n+2$, pues hay una sola fila de tamaño positivo par. La suma es a lo sumo $3h-E+2$, suficiente por la condición sobre $E$.

**Si $h<n\le2h-2$ y $2n-m\le h+2$**, tomamos
$$
 M=\{\pm1\},\qquad N=\{n,h,2h-n\}.
$$
Se paga en todas las filas de $N$ con letras y se obtiene $L_N=n-h$. Como $L_M\le2h-m$, la meta (1) es justamente consecuencia de $2n-m\le h+2$.

## 3. Dos demandas grandes

Restan $2n-m\ge h+3$ y el caso $m=n=2h-1$ con $h=3$. En el primero se tiene $n\ge h+3$, $h\ge4$, $2\le f<h$ y
$$
 n+f-2h=\left\lfloor\frac{2n-m-h}{3}\right\rfloor\ge1,\qquad
 n+2f\le3h .
$$
Para la última cota basta $h+n\le2m$. En el caso $h=3,m=n=5$ se tiene $f=1$. En ambos ponemos
$$
 v=\max(2,f),\qquad H=2h-v .
$$
Así
$$
 2\le v<h,\qquad h<H<n,\qquad 2\le n-h\le H-f,\qquad f<h.
$$

El primer color usa $M=\{\pm1\}$ como en §2. El segundo recibe en su tramo ordinario solo la capacidad $h$, con pago en todas sus $h$ filas. Ponemos $H,v$ en el auxiliar del segundo color. En $[1,f]$ esas dos letras se emparejan para las $f$ activaciones internas. En $n-h$ filas de $[f+1,H]$ se paga en el auxiliar, reservando entre ellas la fila $h$. La letra de capacidad $H$ queda junto a la letra inferior correspondiente y la de capacidad $v$ en el otro lado de la de $H$. Se omiten las letras ausentes.

**Si $R_i\ge2$ para el segundo color**, el auxiliar se coloca al lado exterior de la pareja que ofrece el extremo temprano en el lado interior. En la fila $h$ los dos pagos pueden tocar las dos mitades de la misma pareja. Para $s=1$ se hacen $g_i\le\lfloor d/2\rfloor\le h$ pagos tardíos en el tramo ordinario, posibles desde que se abre $X$, y se pierden a lo sumo $n-g_i$ parejas puras. Para $s\ge2$ se pierden a lo sumo $n$ parejas puras. Si el segundo color es $B$ y la conversión directa coincide con la llegada central $h$ o con la auxiliar $v$, pagamos en el extremo liberado con la capacidad $h$. Si coincide con la llegada auxiliar $H$, todavía no se dispone de esa capacidad $h$. Se abre el $BB$ recién liberado en la fila $H$. En la fila $h$ cobramos ambos pagos en la pareja exterior, uno por cada lado, con lo cual ahorramos una activación pura y cubrimos la apertura. El corte tras la primera $B$ recién liberada queda presente en todos esos casos, con avance $\alpha-\gamma$ para el corte de en medio de $XX$.

**Si $R_i=0$ para el segundo color**, necesariamente $s\ge2$ y $d\ge n>H>h$. Se dispone de las dos letras liberadas antes de la primera llegada del auxiliar. Se coloca el auxiliar por dentro, entre las dos parejas liberadas, junto a la mitad interior de la pareja del segundo color. El tramo ordinario paga a su mitad exterior. Las llegadas se hacen después de la conversión, de modo que se preserva el orden de todas las letras. Aun descartando por completo las últimas $H$ filas hay $d-H\ge d-n$ parejas puras disponibles.

Los pagos permanentes y la apertura de las activaciones sobrantes se mantienen en todos los casos. El tratamiento de la conversión cuando llega una capacidad de los permanentes y la recuperación adicional de parejas puras de $s=1$ son independientes del presente calendario. $\square$

[Revisión independiente](REVISION_CINCO_FINALES.md).
