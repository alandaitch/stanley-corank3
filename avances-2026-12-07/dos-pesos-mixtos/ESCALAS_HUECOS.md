# Rayos de pares y ternas en escalas distintas

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Usamos la geometría de [VIAJE_HUECOS](VIAJE_HUECOS.md). En un matroide simple de rango tres, una recta completa $T$ tiene pesos enteros positivos arbitrarios. Los $n$ exteriores tienen un mismo peso entero positivo. Cada recta distinta de $T$ contiene a lo sumo tres exteriores. Esto incluye las rectas que no tocan $T$.

Los rayos por un centro de $T$ reparten los exteriores. El perfil $(t,s)$ indica $t$ ternas y $s-t$ pares. La columna del centro recibe $t$ doses y $s$ unos. Su coste es $2t+s$. Ponemos $x=t+s$ y $L=\max s$ sobre los centros.

**Teorema.** Existe una constante absoluta $C$ tal que basta
$$
 n\ge C L\sqrt{\log(L+2)}
$$
para obtener una O-sucesión pura con el vector $h$ del dual de la expansión.

La prueba es a mano. Usamos el [cruce de franjas](CRUCE_HUECOS.md) después de un arranque adaptado a las escalas. La parte de [ARRANQUE_HUECOS](ARRANQUE_HUECOS.md) que requiere costes iguales se sustituye en §§6 y 7 por una elección de medias y el cambio de una longitud de llegada.

Supongamos que no existe tal constante. Por [RECTA_PERFILES](RECTA_PERFILES.md) podemos exigir $L\ge4$ y tres perfiles incomparables. Tomemos una sucesión de contraejemplos con
$$
 \frac{n}{L\sqrt{\log(L+2)}}\longrightarrow\infty .
$$
Por CRUCE_HUECOS podemos suponer $L\to\infty$. En particular $L=o(n)$. Todas las comparaciones asintóticas que siguen se refieren a esa sucesión o a subsucesiones. Una contradicción para cualquier subsucesión infinita elegida alcanza.

## 2. Una clase con muchos centros y una cadena para quitar

Usamos el coste total $\binom n2$. Las rectas enteramente exteriores y los centros con $s\le1$ cuentan juntos menos de $n^2/8$ para todos los índices suficientemente grandes. En efecto, al aplicar §2 de VIAJE_HUECOS se liberarían al menos todas esas entradas. El coste $n^2/8$ bastaría para [CRUCE_HUECOS, §1](CRUCE_HUECOS.md), pues $L=o(n)$.

Dividimos los centros con $s\ge2$ según la escala $S\le s<2S$, con $S$ potencia de dos. Dentro de cada escala subdividimos ambas coordenadas $s,t$ en intervalos de largo $S/1000$. A continuación distinguimos las clases siguientes. Cada una tiene un parámetro $W$ que acota el número de cadenas necesarias para cubrirla.

1. Si $t=0$, usamos $W=1$.
2. Si $0<t<S/100$, separamos por $T_0\le t<2T_0$ con $T_0$ potencia de dos. Usamos $W=T_0$, con una cadena por valor de $t$.
3. Para $t\ge S/100$ y $2t-s\le10000$, separamos $2t-s<-10000$ de $|2t-s|\le10000$. Usamos $W=2S$, con una cadena por valor de $t$.
4. Para $t\ge S/100$ y $2t-s>10000$, separamos según $P\le 2t-s<2P$, con $P$ potencia de dos. Usamos $W=P$. En efecto los perfiles de valor fijo de $2t-s$ forman una cadena.

En cada escala hay $O(\log(L+2))$ clases y la suma de los $W$ es $O(S)$, por las series geométricas de $T_0$ y $P$. Por tanto
$$
 \sum_{\text{clases}}(nW+S^2)
 =O(nL+L^2\log(L+2))=o(n^2).
$$
Conservemos para la elección las clases de coste al menos $10^8(nW+S^2)$. Las demás suman $o(n^2)$. Existe una de las conservadas. Elegimos una en la mayor escala que tenga alguna. Así **los centros con $2\le s<2S$ suman al menos $n^2/4$ de coste** en total. La clase elegida suministrará el arranque.

En esa clase alguna de las cadenas indicadas tiene coste al menos $10^8 n$. Quitamos de ella centros hasta alcanzar por primera vez $10^6 n$. El coste retirado es a lo sumo $10^6 n+6S$. Quedan en la clase elegida más de $10^7 S$ centros porque cada uno cuesta a lo sumo $6S$.

Quitamos además todos los centros con $s\le1$. Si la cadena elegida tiene $t>0$, se incorporan al principio. Si tiene $t=0$, los perfiles $(1,1)$ van en una segunda cadena y los demás en la primera. Como en VIAJE_HUECOS, §2, los rayos no unitarios de todos los retirados pasan a ser rectas enteramente exteriores. Llamamos $U,V$ a los unos y doses libres de esas rectas y de las que ya eran exteriores. Por tanto
$$
 F=U+2V\ge10^6n,\qquad U\ge V,\qquad U\ge F/3 .
 \tag{1}
$$
Cada cadena se reinsertará por una dirección lateral.

## 3. Reservas y objetivo del arranque

Usamos los estados de [VIAJE_HUECOS, §§3 y 4](VIAJE_HUECOS.md). Un estado es un conjunto de longitudes en $[1,n-1]$. La suma del prefijo de columnas en la fila $i$ es el número de longitudes al menos $i$. Un estado en cada prefijo da (P). Añadir una longitud $j$ desocupada cuesta $j$ unos libres en una columna. En el primer centro que reinsertaremos, de perfil máximo $(t_*,s_*)$ entre los de la primera cadena retirada, necesitamos una primera columna que llegue a dos durante al menos $3t_*-2$ filas si $t_*>0$ y a uno durante al menos $2s_*+t_*-1$ filas.

Tomamos una primera columna libre. Especificamos su estado de salida.

- Con $t_*=0$, añadimos $8S$. Si hay segunda cadena, reservamos al final la columna de VIAJE_HUECOS, §3. No ocuparemos las longitudes de su conjunto $E\subseteq\{1,2,3,4\}$ hasta el cierre. Sin esa reserva usamos $E=\varnothing$.
- Con $0<t_*<S/100$, añadimos $g=3t_*-2$ y $8S$. El máximo $t_*$ es aquí el valor fijo de la cadena. Hay al menos tres centros retirados de ese valor. Así hay al menos $g$ doses libres.
- Con $t_*\ge S/100$, añadimos $8S,8S+1$. Para ello hacen falta $8S$ doses. Los centros retirados de la clase elegida son al menos $10^6 n/(6S)$ y cada uno aportó al menos $S/100$ doses. Alcanza por $S=o(n)$.

En los dos últimos casos $E=\varnothing$. En cada caso la primera columna tiene dos en las filas cubiertas por dos longitudes y uno en las cubiertas por una sola. Se respetan los dos mínimos porque $t_*,s_*<2S$. Los estados iniciales incluyen una o dos longitudes altas, $8S$ y eventualmente $8S+1$. Las dejamos intactas durante el arranque.

Nuestro objetivo es ocupar $[1,M_0]\setminus E$ además de esas altas, con
$$
 5\le M_0\le 8S-1,\qquad M_0\text{ impar}.
$$
Si $M_0<8S-1$, pediremos además que $M_0$ supere en al menos cinco al mayor $x$ de la clase elegida. El gasto de unos libres y de coste libre total en el arranque, incluidas las reservas, será a lo sumo $10^4n$. El número de centros de la clase elegida usados será a lo sumo $100 S$. Con $S$ acotado se logra directamente con $M_0=8S-1$ y unos libres. Por paso a una subsucesión resta $S\to\infty$.

**Tablas binarias.** Usaremos [COLUMNAS_RAYOS, §3](COLUMNAS_RAYOS.md) y la observación de [ARRANQUE_HUECOS, §2](ARRANQUE_HUECOS.md). Si $q$ enteros distintos tienen media $\mu$, mayorizan cualquier lista de $q$ números de esa media con desviaciones de a lo sumo $q/4$. En efecto, la suma de los $i$ mayores supera o iguala $i\mu+i(q-i)/2$ en la primera lista. En la otra es a lo sumo $i\mu+\min(i,q-i)q/4$.

Para $q$ cargas de media $\mu$ podemos elegir $q$ enteros distintos de la misma suma en
$$
 [a+1,a+q+1],\qquad a=\lfloor\mu-(q+1)/2\rfloor.
$$
Se quita el entero $a+q+1-(q\mu-qa-\binom{q+1}2)$. Cuando las longitudes son positivas y hay mayoración, el lema binario realiza esas cargas en cualquier orden. Si usamos dos intervalos separados para los saltos $t$ y $x$ del mismo grupo de centros, se anidan los soportes como en [BANDAS_SALTOS](BANDAS_SALTOS.md). Basta que el intervalo superior tenga tantas longitudes como centros. En todas las filas hasta su mínimo, cada centro recibe un uno en esa tabla. Fuera del máximo del intervalo inferior, la tabla inferior solo tiene ceros.

## 4. Si predominan los pares en la clase elegida

**Sin doses.** Si $t=0$ en la clase, usamos $M_0=6S-1$. Sumamos las longitudes de $[1,M_0]\setminus E$ y tomamos centros de esa clase hasta que el siguiente excedería esa suma. Completamos la diferencia con una sola columna de unos si hace falta. Cada carga es menor que $2S$. El estado pedido las mayoriza. La media de sus longitudes es al menos $3S$ por haberse quitado solo valores pequeños. Hasta la cantidad de longitudes, la suma de las mayores supera cualquier suma de igual cantidad de cargas. Después basta el total. El lema binario da la tabla en menos de $20 S$ centros.

**Con $s-2t>10000$.** Este caso incluye $0<t<S/100$ para $S$ suficientemente grande. Ordenamos arbitrariamente los centros disponibles de la clase. Escribimos barras para las medias en los primeros $q$ centros. Ponemos $g=0$ si no había longitud baja en la primera columna. Sea $b=b(q)$ el menor entero con
$$
 \binom{b+1}2\ge q\bar t+g.
$$
Para $S/2\le q\le 7S$ tenemos
$$
 \sqrt{2q\bar t}-1\le b\le\sqrt{2q\bar t}+3.
$$
En efecto $g=0$ o bien $g\le6\bar t$ y $\bar t\le S/100$. En este último caso $g\le b$ porque $\sqrt{2q\bar t}\ge10\bar t$.

Tomamos el mayor $q$ en ese rango con
$$
 \bar x-(q+1)/2-b(q)\ge 2.
 \tag{2}
$$
Existe. El valor $q-\bar s$ sube en pasos positivos menores que dos y pasa de menos de $-15$ a más de cero. Para un $q$ con $13\le\bar s-q\le15$ usamos
$$
 \bar x-q/2-\sqrt{2q\bar t}
 =\bar s-q+(\sqrt{q/2}-\sqrt{\bar t})^2 .
$$
Se cumple (2) por la cota de $b$. Por tanto el elegido satisface $q\ge\bar s-15\ge S-15$. Además $2\bar t\le\bar s-10000$ da $b<q$ por la media aritmética y geométrica. Como $\bar x\le3S$, falla (2) al final del rango. Al pasar de $q$ a $q+1$, la media de $x$ varía en menos de uno. También $b$ sube en a lo sumo cuatro. En efecto, el próximo $t$ es a lo sumo $2\bar t$ en las clases pequeñas o a lo sumo $\bar t+S/1000\le1.1\bar t$ en las otras. Tenemos $b\ge\sqrt{2q\bar t}-1$ y $\bar t\le S$. Por tanto el lado izquierdo de (2) es menor que ocho.

En la tabla inferior usamos las longitudes de $[1,b]$ salvo $g$ si era positivo. Las cargas son los $q$ valores $t$ y, si es positiva, la diferencia
$$
 \delta=\binom{b+1}2-q\bar t-g<b
$$
como una columna adicional de unos. Comprobamos la mayoración.

- Si $t<S/100$, cada $t$ es a lo sumo $2\bar t\le b/3$ para $S$ suficientemente grande. La mayor carga es a lo sumo $b-1$. Al comparar los $j$ mayores para $1\le j\le b-1$, basta
$$
 b-1+(j-1)b/3\le jb-\binom{j+1}2 .
$$
La diferencia es cóncava en $j$ y no negativa en ambos extremos. El segundo lado es la suma de las $j$ mayores de $1,\ldots,b-1$. Si $g>0$, quedan exactamente $b-1$ longitudes. Para índices mayores basta el total.
- Si $t\ge S/100$, tenemos $g=0$ y $b>S/10$. Como $q\ge b$, cada $t$ es a lo sumo $\bar t+S/1000\le (b+1)/2+b/100$. Para $1\le j\le b/2$ basta comparar $b+(j-1)0.6b$ con $jb-j(j-1)/2$. Para $b/2<j<b$, si $\bar t\le0.3b$ basta la misma comparación usando $0.31b$ en lugar de $0.6b$. Si $\bar t>0.3b$, cada $t$ supera $0.29b$ y quedan por contar al menos $b-j$ de esos valores. Su suma supera o iguala $\binom{b-j+1}2$ para $b$ suficientemente grande. Al restar del total se obtiene la mayoración.

Para la tabla superior usamos los $q$ valores $x$ con las longitudes del intervalo de §3 para $\mu=\bar x$. La mayoración se cumple porque la variación dentro de la clase es a lo sumo $2S/1000$. El intervalo empieza por encima de $b$ por (2). En la columna adicional, si la hay, la tabla superior usa carga cero. La unión de las dos tablas conserva los perfiles. Si $g>0$, aplicar el lema binario desde vacío solo daría diferencias de prefijo no negativas en la frontera de $g$. Una diferencia positiva podría sumarse a la unidad inicial. Usamos el lema entre la entrada $\{g\}$ y la salida $[1,b]$. La tabla nueva aporta en esa frontera cero o menos uno en cada prefijo. Al sumar la unidad inicial queda cero o uno. Si $g=0$, la entrada es vacía. En ambos casos las demandas de fila cuentan exactamente las longitudes del intervalo salvo $g$, como ya se verificó.

Completamos los huecos entre las dos tablas, el del intervalo superior y la paridad con unos libres. El extremo superior es $\lfloor\bar x-(q+1)/2\rfloor+q+1$. Es menor que $7S$ y supera holgadamente en cinco el máximo $x$ de la clase. Se usan menos de veinte longitudes libres, además de la primera columna y de $\delta$.

## 5. La región $|2t-s|\le10000$

Usamos cualquier orden en la clase y elegimos $q$ con $12000\le\bar s(q)-q\le12002$. Existe por el mismo argumento de pasos menores que dos de §4. Se tiene $q\ge S-12002$. Usamos los intervalos de §3 con las medias $\bar t,\bar x$. La mayoración vale en los dos porque la variación es a lo sumo $2S/1000$.

La cota de $2t-s$ y la elección de $q$ aseguran que el intervalo inferior empieza en una posición entre 900 y 12000. La distancia entre los inicios de los dos intervalos difiere de $\bar s$ en menos de uno. Por tanto están separados y faltan menos de 12005 posiciones entre ellos. La máxima longitud ocupada o prevista en la tabla superior es menor que $6S$ y supera en más de cinco al máximo $x$ del grupo. Se completan los dos intervalos y todas las posiciones inferiores faltantes con unos libres. Ajustamos también la paridad. Aunque son hasta 25000 longitudes, todas miden a lo sumo $6S=o(n)$. El coste es $o(n)$.

## 6. La región $2t-s>10000$. Dos grupos de media cercana

Tenemos $P\le2t-s<2P$ y $P\ge8192$. Queremos dos grupos. El primero construirá dos intervalos como en §5. El segundo ocupará la zona que falta al inicio. Para ello, sus perfiles deben variar poco en relación con $P$ y su coste medio debe ser muy próximo al del primero.

En la clase elegida apartamos los $3S$ centros de menor coste y los $3S$ de mayor coste, desempatando libremente. En el resto, subdividimos el intervalo de valores de $2t-s$ y el intervalo de los costes $y=2t+s$ por tramos de largo $P/100$. El primero ocupa a lo sumo cien tramos si se empieza en $P$. El segundo, por estar en $[0,6S]$, ocupa a lo sumo $601 S/P+1$ tramos. Como quedan más de $9\cdot10^6 S$ centros, existe una subclase con al menos $10P$ centros. Reservamos esa subclase para el segundo grupo. Allí $y,t,x$ varían cada uno en a lo sumo $P/100$, pues $4t=y+(2t-s)$ y $4x=3y-(2t-s)$.

Sea $Y$ la media de $y$ en la subclase. Formamos el primer grupo con los centros apartados de ambos extremos. En cada paso, si la suma de los $y-Y$ usados es positiva, elegimos del extremo bajo. En otro caso usamos el alto. Así el valor absoluto de cada suma es a lo sumo $3S/1000$, por la variación en la clase original. Podemos llegar a $3S$ términos. Nos detenemos en un $q$ con $10\le\bar s(q)-q\le12$. Existe como en §4 y $q\ge S-12$. El coste medio del primer grupo difiere de $Y$ en menos de uno.

Construimos con esos $q$ centros las dos tablas de §3 de medias $\bar t,\bar x$. La mayoración vale por la variación de la clase original. Están separadas como en §5. Definimos
$$
 p_0=\lfloor\bar t-(q+1)/2\rfloor,\qquad m_0=\lfloor\bar x-(q+1)/2\rfloor+q+1 .
$$
Los intervalos están en $[p_0+1,m_0]$ y faltan menos de veinte longitudes de ese tramo. Por las medias elegidas se tiene
$$
 P/2+3\le p_0\le P+6,\qquad
 |p_0+m_0+1-Y|<2 .
$$

Tomamos $p=p_0-10$ y $c$ el mayor entero par a lo sumo $p-4$. Entonces $p-c$ es cuatro o cinco, y $P/2-12\le c\le P$. En la subclase elegimos $c$ centros con media $Y'$ de costes tal que $|Y'-Y|\le (P/100)/c<1$. Para obtenerlos, si la suma de $y-Y$ ya seleccionados es positiva, elegimos un valor no positivo entre los restantes. Si es negativa, elegimos uno no negativo. Con suma cero basta cualquier centro. La suma de los restantes es la opuesta, lo cual justifica la elección.

Elegimos el entero $m$ de modo que
$$
 \Delta=c(p+m+1)-cY'\in\{0\}\cup[p-c,p-1].
 \tag{3}
$$
Empezamos con $p+m+1=\lceil Y'\rceil$, por lo que $0\le\Delta\le c-1$. Si $0<\Delta<p-c$, aumentamos $m$ en uno. El nuevo valor está entre $p-c$ y $p-1$. De las cotas anteriores se obtiene $m_0\le m\le m_0+16$. Podemos por tanto ocupar $[p+1,m]$ completando la construcción del primer grupo con menos de cincuenta columnas libres de unos.

## 7. Costes distintos dentro de las parejas

Añadiremos las longitudes
$$
 [p-c,p-1]\quad\text{y}\quad[m+2,m+c+1],
$$
omitiendo $\Delta$ si es positivo. La suma es $cY'$ por (3). La longitud omitida permite ajustar exactamente el coste. Ordenamos los $c$ centros del segundo grupo en parejas consecutivas arbitrarias.

Seguimos [ARRANQUE_HUECOS, §3](ARRANQUE_HUECOS.md). En la columna $j$ y las filas $i\le p$ las entradas serán $2-\lambda_{ij}$. En $i\ge m+2$ serán $\rho_{ij}$. Las tablas $\lambda,\rho$ son binarias y pedimos
$$
 \sum_j\lambda_{ij}=(i-p+c)^++\mathbf1_{i\le\Delta},
 \qquad
 \sum_j\rho_{ij}=(m+c+2-i)^+
$$
en sus tramos respectivos. Para $\lambda$ se agrega un uno por cada fila afectada por la longitud omitida. La suma de fila sube en cero o uno. En efecto, si $\Delta>0$, su indicador desaparece en un paso donde el primer sumando aumenta. La última fila de $\lambda$ y la primera de $\rho$ tienen $c$ unos.

Tomamos como cargas $l_j$ de $\lambda$ los enteros más equilibrados de suma $\binom{c+1}2+\Delta$, de modo que difieran a lo sumo en uno. Para cada pareja $j,k$ definimos las cargas de $\rho$ mediante
$$
 r_k=l_j+t_j+x_k-(p+m+1),\qquad
 r_j=l_k+t_k+x_j-(p+m+1).
$$
Suman $\binom{c+1}2$ por (3). Cada $t_j+x_k$ difiere de $Y'$ en a lo sumo $2P/100$. Por tanto los $r_k$ se apartan de su media en a lo sumo $1+2P/100\le c/4$. Ambos conjuntos de cargas son positivos. En cada tabla, las sumas de fila recorren todos los valores de uno a $c$. Por ello las $c$ cantidades de filas con suma al menos $j$ para $1\le j\le c$ son distintas. La mayoración de §3 y el lema binario dan las dos tablas en el orden pedido. Se invierte el orden de filas de $\rho$ para aplicar el lema. Las diferencias de prefijo tienen el signo correcto en ambas.

En las $M=m-p+1$ filas intermedias, la columna $j$ necesita $\alpha_j=t_j-p+l_j$ doses y $\beta_j=m+1-x_j+r_j$ ceros. Las igualdades anteriores dan $\beta_j=\alpha_k$ y $\beta_k=\alpha_j$. Estas cantidades son positivas. En efecto $t_j\ge\bar t-S/1000>p$ por la elección de $q$. También
$$
 M-\alpha_j-\alpha_k=p+m+1-t_j-t_k-l_j-l_k>0 .
$$
Para verlo, $p+m+1\ge Y'$, la variación de $t$ en el segundo grupo es a lo sumo $P/100$, y $l_j+l_k\le c+6$. Además $c\le p\le\bar s(q)/2$ porque $t\le s$ y $\bar s(q)-q\le12$. La expresión es al menos $\bar s(q)-S/1000-2P/100-c-6$, positiva por $P\le 2S$.

De arriba abajo en el tramo intermedio ponemos en la primera columna de la pareja
$$
 0^{\alpha_k},\quad 1^{M-\alpha_j-\alpha_k},\quad 2^{\alpha_j}
$$
y en la segunda el complemento a dos. Las diferencias de filas internas estaban en uno. La primera columna las baja en cero o uno y la segunda las restaura. En cada borde estaban en cero. La entrada inmediata exterior es siempre uno. Las diferencias suben allí a uno y vuelven a cero. Por tanto todos los prefijos cumplen (P). Las posiciones ocupadas $8S,8S+1$ no se alteran, pues el extremo alcanzado es
$$
 m+c+1=(p+m+1)-(p-c)\le 6S+2 .
$$
Ese extremo supera en más de cinco al mayor $x$ de la clase, porque cada $t$ supera $S/2$ y los costes varían en a lo sumo $3S/1000$. Completamos las longitudes bajas omitidas, $p,m+1$ y la paridad con unos libres. Se obtiene el arranque de §3.

## 8. Dos recorridos de las columnas restantes

En todos los casos de §§4 a 7 se alcanzó el objetivo de §3. Las cotas de gasto allí pedidas valen porque solo se usaron cantidades acotadas de columnas libres de coste $O(S)=o(n)$ y, si $S$ está acotado, coste $O(S^2)$. Las cantidades de centros consumidos son menores que $100S$.

Si $M_0<8S-1$, hacemos un primer recorrido con los centros aún disponibles en la clase elegida, por $s$ creciente en sentido amplio. Usamos [CRUCE_HUECOS, §§2 y 3](CRUCE_HUECOS.md). Los estados llevan además las longitudes altas de §3, que no se tocan. Los huecos se mueven entre cinco y $8S-1$. Cada cruce incorpora dos longitudes y sus fórmulas solo necesitan que la primera supere al $x$ que se usa en el cruce. Esto vale por la cota del arranque.

Detenemos el recorrido antes de un cruce que tomaría longitudes superiores a $8S-1$. Debemos llegar hasta allí. Si no, habríamos consumido los centros restantes de la clase elegida, más de $10^6 S$ centros de coste al menos $S$ cada uno, en longitudes cuya suma es menor que $40 S^2$. Al parar, llenamos los dos huecos por separado con unos libres. Ahora están ocupadas todas las longitudes hasta $8S$ o hasta $8S+1$, salvo $E$. Esto también vale si no se hizo el primer recorrido. Si hace falta, añadimos una longitud más para igualar la paridad de $n-1$.

Ordenamos todos los centros todavía pendientes por $s$ creciente en sentido amplio. En el segundo recorrido, mientras $s<2S$, tenemos $x<4S$. Cuando se vaya a usar por primera vez una columna con $s\ge2S$, incluso como segunda columna de un cruce, ya se habrá pagado al menos $n^2/4-(10^6n+6S)$ por los centros de las escalas menores o iguales a la elegida. Por tanto las longitudes usadas hasta ese instante alcanzan al menos $n/2$, pues las menores sumarían a lo sumo $n^2/8+n$. Las nuevas longitudes del cruce son entonces mayores que todo $x\le2L=o(n)$. Si se trata de la segunda columna de un cruce, el coste hasta ese instante está igualmente acotado por la suma de las longitudes hasta el extremo de ese cruce. Así se mantienen las separaciones de los tramos bajos y altos.

El presupuesto de [CRUCE_HUECOS, §4](CRUCE_HUECOS.md#4-presupuesto-y-cierre-de-la-tabla) vale con el nuevo coste inicial. En cada recorrido las correcciones consumen a lo sumo $17n$ unos libres, por los 33 unos por cruce más una posible corrección terminal de a lo sumo $L$. Reservar las columnas extremas, arrancar, efectuar esas correcciones, cerrar dos huecos intermedios y ajustar la paridad cuesta en total a lo sumo $D=11000n$. Alcanza con los unos y los doses comprometidos en las reservas por (1) y §3. Si ya no quedara espacio para un cruce en el segundo recorrido, el coste restante sería a lo sumo $2n+7$, pero queda libre al menos $F-D$. Esto es imposible.

Finalmente solo el primer par de huecos a rellenar puede tener distancia superior a uno. La suma de las distancias es a lo sumo $n$. Los rellenos admiten por tanto una capacidad para doses de al menos $(F-D-n)/2\ge F/3$. Alcanza por (1). La elección de cantidades cuando $E$ no es vacío y la última columna son exactamente las de VIAJE_HUECOS, §6. Así conseguimos (P) en el núcleo y las dos reinserciones de §3. Esto contradice la elección de la sucesión y prueba el teorema. $\square$

## 9. Límites

La separación por los valores de $2t-s$ se usa de dos formas. En una misma escala positiva de esa cantidad, bastan $P$ cadenas para retirar una de coste suficiente. Para colocar las parejas, necesitamos además una subclase con suficientes centros y poca variación de $t,x$. La exigencia de coste de orden $S^2$ por clase acumula el factor logarítmico de §2. Esta prueba no lo elimina.

Intentar variar los costes sin cambiar las longitudes de llegada de ARRANQUE_HUECOS fuerza una suma exacta que no tiene por qué darse. Omitir una longitud arbitraria tampoco basta. Si se omite antes de $p-c$, la fila de $\lambda$ puede bajar cuando debería subir. La elección de (3) corrige ambas dificultades.

La prueba no da un valor numérico de la constante. Tampoco cubre en general $L$ proporcional a $n$ o una recta de cuatro exteriores.

[Revisión independiente](REVISION_ESCALAS_HUECOS.md).
