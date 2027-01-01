# Frecuencia del penúltimo nivel en vez del último

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Fijamos un entero $H\ge2$ y $\eta>0$. En un matroide simple de rango tres hay una recta completa $T$ de centros de pesos enteros positivos arbitrarios. Los $n$ puntos exteriores tienen un peso común entero positivo $w$. Toda recta distinta de $T$ contiene a lo sumo $H+1$ exteriores.

Sea $h+1$ el tamaño máximo de un rayo de un centro. Si $h\le1$ no imponemos otra condición. Para $h\ge2$ pedimos al menos $\eta n$ rayos de tamaño **$h$ o $h+1$ en total** en ese centro.

**Teorema.** Para $n$ suficientemente grande según $H,\eta$, el vector $h$ del dual de la expansión es una O-sucesión pura.

En particular se admite un único rayo máximo, incluso para alturas arbitrarias dentro de la cota fija. Se puede elegir la altura por separado en cada centro. Para altura tres se requiere una fracción positiva de ternas y cuaternas juntas. Las rectas libres no tienen condición de frecuencia.

Extendemos [BANDAS_BINOMIALES](BANDAS_BINOMIALES.md), abreviada BB, y su aplicación [RAYOS_MAXIMOS_FRECUENTES](RAYOS_MAXIMOS_FRECUENTES.md), abreviada RM. La prueba es a mano.

## 2. Variante del lema de bandas

Usamos todas las hipótesis de BB, §1, con dos cambios.

- Para $h_i\ge2$ pedimos $\eta n$ grupos de tamaño $h_i$ o $h_i+1$ en total. En las columnas binarias del lema seguimos pidiendo al menos $\eta n$ pares.
- El tope de las sumas de fila será $k_r\le\lfloor M\rfloor$.

**Lema.** Con estos cambios sigue valiendo la conclusión de BB.

Omitimos el índice $i$ de una columna. Se mantienen las probabilidades $\lambda_d$ de tamaño $d+1$ vistas desde un punto de la partición, $m=\sum d\lambda_d$ y $\alpha=1-\lambda_0$. Si $h=1$ se usa BB sin cambiar su modelo. En ese caso escribimos $\alpha'=\alpha$.

Para $h\ge2$ usamos la misma variable continua, binomial de $d$ ensayos de probabilidad $v$ dado $d$. Modificamos la base. Cuando $d=h-1$, con probabilidad un medio ponemos en la base el resultado de **todos** los ensayos y el residuo es cero. En el resto de las elecciones conservamos la regla de BB. Escribimos
$$
 \alpha'=\alpha-\lambda_{h-1}/2,\qquad
 \Lambda=\lambda_h+\lambda_{h-1}/2,\qquad
 \theta=\lambda_h/\Lambda .
$$
Entonces la media de la base es $(m-\alpha')v$ y la media total sigue siendo $mv$. Se tiene
$$
 \alpha'\ge\alpha/2\ge m/(2H),\qquad
 \alpha'\ge\eta,\qquad \Lambda\ge\eta .
$$
En efecto la hipótesis da $\lambda_h/(h+1)+\lambda_{h-1}/h\ge\eta$. Las dos cotas de $\alpha'$ también valen para $h=1$.

Usamos $q_j(v)$ para la probabilidad de base $j$ y $a_j(v)$ para su residuo medio condicional. El último nivel satisface
$$
 q_{h-1}(v)=\Lambda v^{h-1},\qquad a_{h-1}(v)=\theta v .
 \tag{1}
$$
En cualquier compacto interior en $v$, todos los $q_j$ tienen cota inferior positiva uniforme según $H,\eta$ y el compacto. Para las bases menores que $h-1$ también la tienen $a_j,1-a_j$. En efecto se puede usar la rama ordinaria con $d=h$ o $d=h-1$, de masa conjunta $\Lambda$, donde las primeras $d-1$ pruebas permiten cualquiera de esas bases y el residuo es un último ensayo. La cota para $q_{h-1}$ es (1). Las binarias tienen las cotas de BB. Las probabilidades de las bases son polinomios uniformemente Lipschitz en función de $H$.

El cambio de base da una fracción positiva de posiciones en la base $h-1$ aunque la cantidad de valores $h$ sea pequeña. Solo el residuo superior necesita cuidado relativo.

## 3. Extremo final

Hacemos los turnos de BB, §3, con las nuevas $q_j$. Las bases conservan su orden estocástico en $v$ porque en cada rama cuentan éxitos de una cantidad fija de ensayos. Ponemos $A'=\sum\alpha'_i$. La suma de las bases en una banda es $(M-A')v+o(p)$. En la tabla fraccional queremos los siguientes máximos por posición de base $j$.

- En una columna binaria el máximo es uno.
- En las restantes es $j+1$ si $j<h-1$. Para $j=h-1$ pedimos como máximo
$$
 h-1+\min(1,2\theta).
$$

Estos máximos son para la interpolación ordinaria en las bandas extremas. En particular la dosis del nivel superior queda acotada por $2\theta$.

Elegimos la base final $f$ con el cuantil de la última banda interior en $v=1$, como en BB, §4. Queremos asegurar que la suma de máximos finales sea al menos $M$ aunque algunas $\theta$ sean muy pequeñas. Definimos en las columnas no binarias
$$
 g(j)=\min(j+1,h-1).
$$
En las binarias usamos $g(0)=1$. Sea $I_0$ el conjunto de columnas no binarias con $\theta\le1/2$ y $I_1$ las otras no binarias. Antes de cambiar los $f$,
$$
 \mathbb E\,g(f)=m+1-\alpha-\lambda_h
$$
en una columna no binaria. En efecto se resta la probabilidad $\Lambda$ de la base más alta a $1+m-\alpha'$. En una binaria la esperanza es $m+1-\alpha$. La parte adicional a cubrir en cada no binaria será en promedio $\lambda_h$.

Podemos elegir los desplazamientos de los cuantiles con todos los controles de BB, §§3 y 4, ajustados a $\alpha'$, y los siguientes.

1. La suma de los $g(f)$ y la de $\theta\mathbf1_{f=h-1}$ sobre $I_1$ difieren de sus respectivas esperanzas en $o(p)$. En la primera suma usamos todas las columnas.
2. Se cumple
$$
 \sum_{i\in I_0}2\theta_i\mathbf1_{f_i=h_i-1}
 \ \ge\ \sum_{i\in I_0}\lambda_{i,h_i} .
$$

Los controles del primer grupo se cumplen con probabilidad tendiente a uno por las varianzas como en BB. Para el segundo sea $X$ la suma de la izquierda sin el factor dos. Tiene esperanza $E=\sum_{I_0}\theta_i\Lambda_i=\sum_{I_0}\lambda_{i,h_i}$. Si $E=0$ no hay condición. Si es positiva, $0\le X\le\sum_{I_0}\theta_i\le E/\eta$. Por tanto $\Pr(X\ge E/2)\ge\eta/2$. Podemos satisfacer todo simultáneamente. Incluimos el control de cantidades de bases cero por banda interior, que tienen esperanza al menos una proporción positiva para $\epsilon$ fijo.

Si la suma de los $g(f)$ no alcanza su esperanza la aumentamos subiendo algunos $f$, de a un nivel con incremento uno de $g$. Se necesita subir en $o(p)$ lugares, pues cada $g$ puede alcanzar su máximo y los incrementos positivos son iniciales. Si la suma sobre $I_1$ no llega a la esperanza, llevamos a la base máxima suficientes $f$ de esas columnas. Cada subida efectiva gana más de $1/2$ en esa suma. Son $o(p)$ columnas y la modificación de la suma de bases es $o(p)$ porque $H$ es fijo. Ninguna subida perjudica los otros controles inferiores. Seguimos con $f$ no menor que la última base interior en cada columna y con
$$
 \sum f=M-A'+o(p).
$$
Ahora la suma de máximos finales es al menos $\sum_i(m_i+1-\alpha_i)\ge M$, como se pidió.

## 4. Filas comunes e interpolación

Conservamos el intervalo $I$ de BB para el ajuste, y sus bordes extremos a distancia $\epsilon/(4H)$ de $\epsilon$ y $1-\epsilon$ respectivamente. Tomamos $\epsilon$ suficientemente pequeño, en particular $\epsilon<\eta/(4H)$. Mantenemos la interpolación de las **bases** en pasos de uno de BB, §4. En cada fila común de borde prohibimos el valor $h$ en las columnas no binarias con $\theta<\epsilon/4$. En esa situación la base $h-1$ solo admite $h-1$. Sigue siendo posible el cambio entre $h-2$ y $h-1$ porque su valor común es $h-1$.

Escribamos $g_{\rm b}(j)$ para el máximo entero en un borde, que es $j+1$ salvo en la prohibición indicada. Es no decreciente. El máximo común de dos bases vecinas $x,y$ es $g_{\rm b}(\min(x,y))$. El mínimo común sigue siendo $\max(x,y)$. En las columnas con prohibición la esperanza del máximo de borde en una banda interior de punto medio $v$ excede el objetivo $mv$ en
$$
 1-\alpha'v-\Lambda v^{h-1}
 \ \ge\ 1-(\alpha+\lambda_h)v
 \ \ge\ 1-v-\epsilon/4 ,
$$
porque $\lambda_h=\theta\Lambda<\epsilon/4$. En las demás la diferencia es $1-\alpha'v\ge1-v$. Se piden también las concentraciones de las sumas de estos máximos en las bandas interiores y de los máximos fraccionales de §3. Tienen probabilidad tendiente a uno y se pueden incluir en los controles de §3. Para los máximos fraccionales la pérdida respecto del máximo $j+1$ en esperanza es a lo sumo
$$
 (1-\theta)\Lambda v^{h-1}
 \le (\lambda_{h-1}/2)v ,
$$
en las columnas no binarias, así que la holgura es al menos $1-v$.

Por tanto en los bordes interiores hay holgura en ambos extremos del intervalo de sumas, como en BB. Para el mínimo se usa $A'v$ y para el máximo al menos $3\epsilon p/4$. Los cambios de base solo restan $O_H(1/L+1/R)p+o(p)$, con los parámetros de malla de BB.

En los bordes iniciales el mínimo es a lo sumo $(M-A')\epsilon+O_H(p/L)+o(p)$, suficiente porque $A'\ge M/(2H)$. El máximo común es al menos $p$. En los bordes finales el mínimo no supera $M-A'+o(p)$, suficiente porque $A'\ge\eta p$. Para el máximo común basta el máximo de borde calculado en la última banda interior, porque las bases solo suben en esos pasos. Supera a $M(1-\epsilon)$ en al menos $3\epsilon p/4-O_H(p/L)-o(p)$. El aumento del objetivo hasta el último borde es a lo sumo $\epsilon p/4+o(p)$. Estos márgenes permiten fijar las filas comunes enteras.

Para las filas ordinarias extremas interpolamos entre las bases y los máximos fraccionales de §3 con un coeficiente común por fila. En el comienzo y en las bandas intermedias finales alcanzan las cotas anteriores para los máximos fraccionales. En la última banda basta la elección de §3 y $k_r\le\lfloor M\rfloor$. Los mínimos son los anteriores.

## 5. Errores relativos y paso entero

Las filas ordinarias interiores empiezan con la base más el residuo condicional. Ajustamos la suma de fila solo en sus posiciones de base cero, con el mismo cambio en esas posiciones. Hay una proporción positiva según $\epsilon,H,\eta$ por §3. El cambio queda arbitrariamente pequeño al aumentar la malla y luego $p,n$. Los residuos de base cero tienen las holguras necesarias porque en altura uno usamos BB. No se altera la dosis del nivel superior de las no binarias.

En los niveles de holgura uniforme vale la estimación (1) de BB, permitiendo que la constante del término $1/L$ dependa de $\epsilon,\eta$ por el ajuste anterior. Para la dosis de valor $h$ en una columna no binaria el error total es a lo sumo
$$
 C_H\,\epsilon\theta n
$$
para malla y tamaños suficientes. En efecto su probabilidad continua es $\Lambda\theta v^h$, de máximo $\theta$ y constante Lipschitz a lo sumo $H\theta$. El error de frecuencia de la base por los turnos y el redondeo de filas se multiplica por el residuo $\theta v$. Las filas ordinarias extremas usan a lo sumo $2\theta$. Las filas comunes de borde cuestan solo $O(bN)$ en cantidad para $N$ bandas. En ellas el valor $h$ está prohibido si $\theta<\epsilon/4$. En otro caso ese coste está por debajo de $\epsilon\theta n$ desde cierto índice, uniformemente.

Aplicamos BB, §5. En $I$ sigue habiendo al menos $cn$ filas ordinarias de cada base en su columna, con $c$ según $H,\eta$ y sin dependencia de $\epsilon$. En la base más alta de una no binaria, el cambio para corregir su dosis es $O_{H,\eta}(\epsilon)\theta$. Cabe con holgura por (1), ya que $v\in I$. En los demás niveles se usan las cotas interiores uniformes. El exceso de fila sigue siendo $O_{H,\eta}(\epsilon)p$. Para las transferencias se conservan al menos $p/3$ columnas de base cero comunes a dos filas de $I$, porque la base media es a lo sumo $Hv\le1/4$ en ese intervalo. Las correcciones caben eligiendo primero $\epsilon$ y luego la malla y los tamaños.

En cada banda ordinaria los vectores de fila son un vector fijo más un múltiplo de otro vector fijo con coeficiente de valor absoluto a lo sumo uno. En las bandas interiores se usa el indicador de base cero, con un posible cambio de signo en el coeficiente. Las correcciones posteriores son constantes por columna y banda, como en BB. En las extremas se usa la diferencia entre máximos y bases. Para Steinitz centramos por separado estos dos vectores y los de las filas repetidas. La dimensión es a lo sumo $3N$ y los valores absolutos centrados no exceden $2H$. Así basta error de prefijo $4H(6N+1)$ y $b=1000H(N+1)$ par. El flujo y la suavización de BB, §6, solo requieren que cada entrada esté entre la base y la base más uno y que las dosis sean exactas. Los topes fraccionales se usan únicamente para construir esa solución auxiliar. Esto prueba el lema. $\square$

## 6. Aplicación a la recta de centros

Seguimos RM. Para las grandes usamos el lema de §2 con parámetro $\min(\eta,\gamma/2)$ de acuerdo con RM, §2. Hacemos dos cambios en esa nota.

### 6.1. Número de saltos exteriores

Con los costes $B,R,F$ y el estado $S$ de RM, §2, pedimos ahora $|S|\ge\lceil2F/n\rceil$. En RM, §2.1, los cuatro saltos ya alcanzan, pues $F/n=1.6+R/n+o(1)$ y $R<n/100$. Para $B\le10n$ modificamos RM, §2.3.

- Si $B=0$ o $0<B<n/5$ basta la misma construcción. Hay al menos un salto si $F>0$ y $2F/n<1$.
- Si $n/5\le B\le n/2$ agregamos una longitud $B$.
- Si $n/2<B\le10n$ tomamos $a=\lceil2B/n\rceil$ longitudes distintas con media $B/a$ y desvío a lo sumo $a+1$ como en RM. Esa media es mayor que $n/4$ y a lo sumo $n/2$.

En los dos últimos casos las nuevas longitudes superan todas las cargas de los binarios pequeños, menores que $\gamma n$. Son disjuntas de las del estado de coste $R$, que aporta al menos un salto si $R>0$. Esto da la cota de techo por $2R/n<1$. Se aplica [COLUMNAS_RAYOS, §3](COLUMNAS_RAYOS.md) como en RM.

### 6.2. Listas para un máximo poco frecuente

En RM, §3, usamos una subfamilia de altura $h$ con límites $y_j$ de las cargas normalizadas. Si $y_h>0$ funciona toda esa prueba. Las diferencias $y_j-y_{j+1}$ siguen siendo positivas porque los grupos de tamaño $h$ y $h+1$ aportan el valor $j$ para $1\le j<h$. Además $1-y_1>0$.

Si $y_h=0$ entonces $h\ge2$, pues las binarias grandes tienen una fracción positiva de pares. Fijamos un umbral entre cero y $y_{h-1}$ tan pequeño que todos los saltos prescritos en los bordes tengan longitud normalizada por encima de ese umbral. Las $h-1$ primeras listas se construyen exactamente como en RM con $m$ saltos por lista. Se reservó el intervalo inferior para la última.

En cada bloque, la suma $T$ de las $m$ cargas $x_{i,h}$ está entre $m$ y $o(n)$ para $m$ fijo. Son positivas por definición de altura. Usamos las dos longitudes
$$
 d,\quad T-d,\qquad 1\le d\le m/3 .
$$
Se evita toda coincidencia con el estado exterior y la otra lista inferior porque sus saltos son una cantidad acotada independientemente de $m$. Las primeras listas tienen longitudes de orden $n$. Tomamos $m$ suficientemente grande antes de completar las listas. Se cumple la mayoración pues la mayor carga es a lo sumo $T-m+1$. Para anidar las tablas binarias como en RM, §3.3, solo las primeras $h-1$ listas necesitan alcanzar la fila de $m$ unos. La última puede tener dos saltos.

Si el coste de los bloques es $E$, cada bloque de este tipo aporta $(h-1)m+2$ saltos. Se tiene
$$
 2E/n\le 2(h-1)m+o(1)
$$
porque los grupos máximos son $o(n)$ en cada una de las $2m$ columnas escogidas, las demás partes de la partición dan media doble a lo sumo $h-1$ y $m$ es fijo. Por tanto también en este caso el número de saltos de los bloques alcanza $2E/n$.

Como los saltos son disjuntos y la cantidad total es entera, se alcanza $\lceil 2(F+E)/n\rceil$ sumando §6.1. El máximo pedido en las grandes restantes es a lo sumo $\lfloor M\rfloor$ para su parámetro $M=n-1-2(F+E)/n$. El resto de RM, §4, se aplica sin cambios con el lema de esta nota. Esto prueba el teorema. $\square$

## 7. Límite

El intento con el modelo binomial de BB sin cambiar la base deja para la base más alta probabilidad $\lambda_h v^{h-1}$. Puede ser de orden $1/n$ y desaparecer por completo tras redondear los turnos. Usar parte de los grupos penúltimos para la base evita ese problema.

Si también escasean los valores $h-1$, las posiciones de base $h-1$ ya no tienen por qué ocupar una fracción fija del intervalo de corrección. Ningún otro grupo puede suministrar directamente ese valor en el modelo usado.

[Revisión independiente](REVISION_PENULTIMO_NIVEL_FRECUENTE_EXTRA.md).
