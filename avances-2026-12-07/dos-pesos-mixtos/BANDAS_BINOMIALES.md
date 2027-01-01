# Bandas con alturas arbitrarias acotadas

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Lema de tablas

Fijamos un entero $H\ge2$ y una constante $\eta>0$. Tenemos $p$ columnas y $n$ filas, con $p,n\to\infty$. La bolsa de la columna $i$ se obtiene de una partición de $n$ en grupos de tamaños a lo sumo $h_i+1$, donde $1\le h_i\le H$. Cada grupo de tamaño $d+1$ da los valores $0,1,\ldots,d$ una vez cada uno. Pedimos al menos $\eta n$ grupos de tamaño $h_i+1$ en esa columna.

Sea $\lambda_{id}$ la fracción de los $n$ puntos en grupos de tamaño $d+1$. Escribimos
$$
 m_i=\sum_{d=0}^{h_i} d\lambda_{id},\qquad
 \alpha_i=1-\lambda_{i0},\qquad
 M=\sum_i m_i,\qquad A_*=\sum_i\alpha_i .
$$
El coste de la columna es $nm_i/2$. Tenemos $2\eta\le\alpha_i\le m_i\le H\alpha_i$.

**Lema.** Se pueden elegir en función solo de $H,\eta$ una lista finita de bordes distintos $v_j\in(0,1)$ y un entero par $b$ con la siguiente propiedad. Nos dan filas $r=0,\ldots,n-1$ con prefijos de entrada $A_r$ y sumas pedidas $k_r$ enteras no negativas. Suponemos

- $A$ y $A+k$ tienen incrementos cero o uno.
- Se cumple $\sum_r k_r=nM/2$, $k_r\le\lceil M\rceil$ y $k_r=Mr/n+o(p)$ uniformemente.
- En los $2b$ pasos en torno a cada fila $h_j'$ con $h_j'/n\to v_j$ elegida para el borde, $k$ es constante y $A$ aumenta entre $b/3$ y $2b/3$ en cada mitad de $b$ pasos.

Entonces desde cierto índice se pueden ordenar las columnas y colocar en cada una los valores de su bolsa con las sumas de fila pedidas. Para todo prefijo, su suma más $A$ tiene incrementos cero o uno.

Es una extensión del método de [BANDAS_ROTATIVAS](BANDAS_ROTATIVAS.md), abreviada BR. Hay dos cambios principales. La distribución continua se obtiene de los tamaños de los grupos. Cada cambio entre bases enteras debe ser de a lo sumo uno incluso cuando hay muchas alturas.

## 2. El modelo de cada columna

Omitimos el índice $i$. Dado $0<v<1$, elegimos $d$ con las probabilidades $\lambda_d$. Dado $d$ tomamos el número de éxitos en $d$ pruebas independientes de probabilidad $v$. El valor tiene media $mv$. Si además $v$ es uniforme entre cero y uno, ese número de éxitos es uniforme en $0,\ldots,d$. En efecto
$$
 \binom dj\int_0^1 v^j(1-v)^{d-j}\,dv=\frac1{d+1}
$$
por integración por partes. Así recuperamos precisamente las frecuencias de la bolsa dada.

Para $d\ge1$ separamos la última prueba. La base es el número de éxitos en las $d-1$ primeras y el residuo es el de la última. Para $d=0$ base y residuo son cero. Denotemos por $q_j(v)$ la probabilidad de base $j$ para $0\le j<h$. Son polinomios de grado acotado y la media de la base es $(m-\alpha)v$. El residuo medio condicionado a la base vale
$$
 a_j(v)=v\quad(j\ge1),\qquad
 a_0(v)=v\,\frac{q_0(v)-\lambda_0}{q_0(v)} .
$$
Cada entrada de base $j$ se trabajará en $[j,j+1]$. Su parte sobre $j$ representa la probabilidad del valor superior.

En todo compacto interior en $v$, cada $q_j,a_j,1-a_j$ tiene una cota inferior positiva uniforme según $H,\eta$ y el compacto. Para $q_j$ basta tomar $d=h$, de probabilidad al menos $(h+1)\eta$. Esto también da cota inferior para $q_0-\lambda_0$. Todas las $q_j$ son Lipschitz con constante que depende solo de $H$.

## 3. Turnos en las bandas interiores

Fijamos
$$
 I=[1/(8H),1/(4H)] .
$$
Elegimos $\epsilon>0$ suficientemente pequeña en función de $H,\eta$, de momento menor que $\min(1/(16H),\eta/(4H))$. Subdividimos $[\epsilon,1-\epsilon]$ en intervalos de largo a lo sumo $1/L$, incluyendo los extremos de $I$ en la partición. Dividimos cada intervalo en $2R$ bandas iguales. $L,R$ se elegirán suficientemente grandes después de $\epsilon$. Cada frontera interior de la partición fina será un borde. En los extremos habrá además los bordes de §4. Las filas ordinarias son las no incluidas en los intervalos de radio $b$ alrededor de un borde.

Para cada columna elegimos un $u_i$ uniforme en $[0,2R)$, independiente de las otras columnas. En la banda $k=0,\ldots,2R-1$ de un intervalo tomamos
$$
 z=(u_i+k)\bmod 2R,\qquad \xi=\min(z,2R-z)/R .
$$
La base es el cuantil $\xi$ de la distribución de bases de §2 en el punto medio $v$ del intervalo. Usamos los valores ordenados de menor a mayor, con los mismos criterios de empate. Casi seguramente no se alcanza un extremo de intervalo de probabilidad. Ponemos como valor inicial de la entrada la base más $a_j(v)$ si su base es $j$.

La elección tiene estas propiedades.

1. Cada $\xi$ es uniforme en $[0,1]$. Para cada columna, en las $2R$ bandas la proporción de cada base difiere de $q_j(v)$ en $O(1/R)$. En efecto la preimagen de un intervalo de cuantiles tiene a lo sumo dos tramos en un período y los $2R$ puntos están a paso uno en ese período.
2. Entre dos bandas sucesivas el cuantil se mueve a lo sumo $1/R$, aun al pasar de un intervalo al otro. Las fronteras de probabilidad se mueven en $O_H(1/L)$. Como cada base intermedia tiene probabilidad acotada inferiormente, el cambio de base es de a lo sumo uno para $L,R$ grandes. La probabilidad de cambiar es $O_H(1/R+1/L)$.
3. Podemos fijar los $u_i$ de modo que en cada banda la suma de bases difiera de $(M-A_*)v$ en $o(p)$ y la suma de valores iniciales difiera de $Mv$ en $o(p)$. Entre bandas sucesivas cambian a lo sumo $O_H(1/R+1/L)p+o(p)$ bases. En cada banda de $I$ hay al menos $2p/3$ bases cero, pues la base media allí es a lo sumo $1/4$. En efecto cada control suma variables independientes acotadas. La varianza es $O_H(p)$ y hay una cantidad fija de controles. Podemos añadir por el mismo argumento el control de §4 para la última base.

En las bandas de $I$ hay para cada columna al menos $c n$ filas ordinarias de cada base de esa columna, con $c>0$ dependiente solo de $H,\eta$. Usamos el control individual de los turnos y la cota de §2 en $I$. Los redondeos de filas y las bandas de borde cuestan $o(n)$ en cada intervalo para la partición fijada.

## 4. Extremos y filas comunes de borde

Sea $j_-$ la base de una columna en la primera banda interior y $j_+$ en la última. Para la base final $f$ de esa columna usamos primero el cuantil de la última banda interior aplicado a la distribución en $v=1$. Se cumple $f\ge j_+$ porque el número de éxitos de las primeras pruebas es no decreciente en $v$ si se usan los mismos uniformes para las pruebas. El control adicional de §3 es
$$
 \sum f=M-A_*+o(p).
$$
Si hace falta aumentamos algunas bases finales hasta que
$$
 p+\sum f\ge\lceil M\rceil .
$$
El aumento necesario es $o(p)$ pues $A_*\le p$. Se puede porque $\sum h_i\ge\lceil M\rceil$ y solo se pide $f\le h_i-1$. La estimación de la suma se conserva y $f\ge j_+$ sigue valiendo.

Ponemos $H$ bordes equiespaciados entre $\epsilon-\epsilon/(4H)$ y $\epsilon$, incluidos ambos. Pasamos en esos $H$ cambios de la base cero a $j_-$ usando después del cambio número $d$ la base $\min(d,j_-)$. En el otro extremo ponemos $H$ bordes entre $1-\epsilon$ y $1-\epsilon+\epsilon/(4H)$, incluidos ambos. Pasamos de $j_+$ a $f$ usando $\min(j_++d,f)$. Así entre bandas contiguas ninguna base cambia en más de uno.

En cada borde pedimos una fila entera de la suma pedida, válida con cualquiera de las bases vecinas. Si las bases son $x_i,y_i$, los extremos del intervalo de sumas enteras posibles son
$$
 \sum_i\max(x_i,y_i),\qquad p+\sum_i\min(x_i,y_i).
$$
En cada entrada queda uno de los dos valores, o ambos si las bases coinciden. Justificamos los márgenes para esta elección y para interpolar las filas ordinarias extremas.

- En un borde interior de §3 los extremos son $(M-A_*)v_j$ y $p+(M-A_*)v_j$, salvo $O_H(1/L+1/R)p+o(p)$. El objetivo es $Mv_j+o(p)$. Los márgenes principales son $A_*v_j$ y $p-A_*v_j$, ambos de orden $p$ para $\epsilon$ fijo.
- En la entrada el mínimo común no supera la suma de los $j_-$, a lo sumo $(M-A_*)\epsilon+O_H(p/L)+o(p)$. El menor objetivo de borde es $M(\epsilon-\epsilon/(4H))+o(p)$. Hay margen porque $A_*\ge M/H$. El máximo común es al menos $p$, suficiente por $M\le Hp$. En la primera banda ordinaria la base es cero y $k_r\ge0$.
- En la salida el mínimo común no supera $M-A_*+o(p)$, menor que $M(1-\epsilon)+o(p)$ con margen. El máximo común es al menos $p+(M-A_*)(1-\epsilon)-O_H(p/L)-o(p)$. Supera a $M(1-\epsilon+\epsilon/(4H))$ con margen, pues $p-A_*(1-\epsilon)\ge\epsilon p$. En la última banda ordinaria el máximo es al menos $\lceil M\rceil$ por la elección final.

Las mismas cotas cubren las filas ordinarias de las bandas entre esos bordes extremos. En todas las bandas ordinarias de fuera de $[\epsilon,1-\epsilon]$ interpolamos entre la fila de bases y la de bases más uno, usando un residuo común a toda la fila. En cada intervalo de radio $b$ de cualquier borde repetimos la fila entera elegida para ese borde. Es compatible con las bases de ambos lados y las sumas de fila son constantes allí.

## 5. Márgenes exactos

En las filas ordinarias interiores sumamos una constante a toda la fila para obtener $k_r$. Es $O_H(1/L)+o(1)$ por §3 y la uniformidad de la hipótesis. Se puede hacer sin agotar los márgenes de los residuos, eligiendo $L,R$ después de $\epsilon$. En $I$ queda al menos la mitad de la holgura de §2.

Para cada columna y $0\le j<h$ contamos la dosis por encima de $j$. Una base mayor aporta uno, una menor aporta cero y la base $j$ aporta su residuo. En una fila entera de borde la dosis es el indicador de que la entrada supera $j$, sin ambigüedad. Queremos la suma de dosis prescrita por la bolsa en cada nivel. El error en cada una es a lo sumo
$$
 n\bigl(2\epsilon+O_H(1/L+1/R)+o(1)\bigr).
 \tag{1}
$$
En efecto la probabilidad continua de superar $j$ es una suma de probabilidades binomiales y es Lipschitz con constante según $H$. Su integral da la frecuencia pedida por §2. En cada intervalo interior el error de usar el punto medio es $O_H(1/L)$. La frecuencia efectiva de las bases incurre en $O_H(1/R)+o(1)$ por los turnos, y el ajuste de fila tiene la cota anterior. Los dos extremos cuestan como máximo su longitud y hay $o(n)$ filas de borde o afectadas por los redondeos de la partición.

Para corregir cada nivel $j$ distribuimos el defecto en partes iguales entre sus posiciones de base $j$ en las filas ordinarias de $I$. Esto no cambia las dosis de otros niveles, incluso en la misma columna. Hay al menos $cn$ posiciones por §3. El cambio individual es $O_{H,\eta}(\epsilon)$ una vez ajustada la malla. Si $e_r$ queda como exceso de la suma de una fila, tenemos $\sum e_r=0$, pues la suma de todas las dosis es la suma de las entradas. Se cumple $|e_r|=O_{H,\eta}(\epsilon)p$ y solo puede ser no nulo en las filas ordinarias de $I$, que llamamos $J$.

Dos filas de $J$ tienen al menos $p/3$ posiciones de base cero en común. Para cada pareja $r,s$ usamos en todas sus $c_{rs}$ posiciones comunes el cambio
$$
 (e_s-e_r)/(|J|c_{rs})
$$
en la primera y el opuesto en la segunda. Se corrigen exactamente las sumas y se conservan las dosis por nivel en cada columna. El cambio total por entrada es $O_{H,\eta}(\epsilon)$. Elegimos primero $\epsilon$ suficientemente pequeño para que ambos ajustes quepan en las holguras en $I$, que son independientes de $\epsilon$. Después aumentamos $L,R$ y por último tomamos $p,n$ suficientemente grandes. En una banda ordinaria de $I$ el primer ajuste de dosis es constante por columna. El exceso que crea depende solo de la banda. La transferencia por parejas también es constante por columna en cada banda.

## 6. Prefijos y paso entero

En cada banda ordinaria las filas, tras restar a cada una su media, son idénticas. Las filas repetidas de cada borde también aportan un solo vector. Para $N$ bandas hay a lo sumo $2N$ vectores de entradas centradas con coordenadas en $[-H,H]$. Usamos el orden de Steinitz de [TRES_BANDAS_DENSAS, §7](TRES_BANDAS_DENSAS.md), abreviada TB, tras dividir por $H$. Da en todo prefijo de $c$ columnas
$$
 \left|\sum_{i\le c}x_{ri}-ck_r/p\right|\le H(4N+1)=D .
$$
Fijamos $b=100H(N+1)$, que es par. Su elección depende solo de la partición. Se puede hacer antes de elegir las filas de borde.

Ahora aplicamos BR, §6. Para cada centro de borde $s$ y cada prefijo de suma $P_r$ incluida la entrada $A_r$, pedimos
$$
 \min(0,r-s)\le P_r-P_s\le\max(0,r-s).
$$
En el tramo repetido vale por $A$. Fuera de él, la combinación convexa $A+ck/p$ tiene en el recorrido una holgura de al menos $b/3>2D$ por la mitad de borde incluida. Esto da las desigualdades en la solución fraccional.

Fijamos solo las filas centrales de borde. En las demás posiciones mandan las bases de las bandas abiertas. La suma residual de cada pareja columna y base $j$ es entera. Es la dosis total pedida por encima de $j$ menos los indicadores de las filas fijas y menos la cantidad de posiciones libres de base mayor que $j$. En el flujo de TB, §2, usamos una fuente por pareja columna y base, tal como en BR, §6, ahora con todas las bases. Hay una solución entera. El suavizado entre dos filas vecinas de una banda abierta conserva las sumas porque las bases de cada columna son iguales en esas dos filas y se alternan solo los residuos binarios. Los límites de prefijo anteriores conservan la validez al equilibrar, como en BR. Para las transiciones con un borde bastan las restricciones de ese borde. Obtenemos los incrementos pedidos. Al conservar la dosis de cada nivel queda exacta la bolsa entera. $\square$

## 7. Límites de la construcción

Un giro de los cuantiles en círculo puede pasar en un solo paso de la base más alta a cero. Si la más alta es al menos dos, ningún entero pertenece a ambos intervalos permitidos. El recorrido de ida y vuelta de §3 evita ese salto.

Si la fracción de grupos máximos cae a cero puede faltar una banda utilizable para su nivel superior en el intervalo de ajuste. Este lema no elimina la hipótesis sobre esa fracción.

[Revisión independiente](REVISION_BANDAS_BINOMIALES.md).
