# Usar parejas en los huecos entre las posiciones fijas

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ un matroide simple de rango tres en que toda recta tiene a lo sumo tres puntos. Como en [POSICIONES_FIJAS](POSICIONES_FIJAS.md), abreviada PF, hay $n$ ordinarios de peso entero positivo común $w$ y $r\ge1$ marcas de pesos enteros múltiplos de $w$, mayores que $w$. Dividimos por $w$ y escribimos $a_1\ge\cdots\ge a_r\ge2$, con suma $A$.

**Teorema.** Si
$$
 n\ge 2A-r ,
$$
el vector $h$ del dual de la expansión es una O-sucesión pura. En particular, para pesos uno y dos basta tener al menos tres puntos de peso uno por cada punto de peso dos. La prueba es a mano.

Usamos la misma construcción de PF con un prefijo más corto. Los huecos enteros entre las partes marcadas se pueden llenar con las parejas de ordinarios que ya se deben usar en ese piso. Solo es preciso reservar unidades para las paridades. La dilatación por $w$ al final es la de PF, §1.

## 2. El prefijo y los huecos

Tomamos $T=\max(0,r-2)$ pivotes ordinarios, luego las marcas en orden de índice y por último los demás ordinarios salvo dos. De momento excluimos el caso de tres ordinarios colineales con $n=3$. Por hipótesis $n\ge3r$.

Pagamos las ternas como en PF, §2. Recordamos los datos. Cada terna exige una fusión de dos letras en el piso de la tercera. Las de al menos dos marcas se pagan en la primera de sus marcas. Para la marca $i$, sean $d_i$ la cantidad de ternas con ella, otra marca y un ordinario, y $f_i$ la cantidad con ella y dos ordinarios. Así $d_i\le r-1$ y $2f_i+d_i\le n$. De las $f_i$ se pagan $\min(T,f_i)$ en los primeros pisos ordinarios, aumentando esa marca en una unidad. El resto pide parejas ordinarias en la fila de la marca. Solo quedan pendientes las ternas sin marcas. Es el balance por recta de [INTERCALAR_MARCAS](INTERCALAR_MARCAS.md), §2.

En el piso de la marca $i$ escribimos $P_1\ge\cdots\ge P_l$ para los tamaños de las partes con marcas posteriores. Cada parte es una marca, dos marcas o una marca con una unidad. Sea $\delta_j$ uno en el último caso y cero en los demás. Se usan $d'_i=\sum_j\delta_j\le d_i$ unidades en esas partes. Las demás partes son
$$
 H_i=(f_i-T)^+\ \text{parejas},\qquad
 U_i=n-T-d'_i-2H_i\ \text{unidades}.
$$
Tenemos $U_i\ge T$. Para $f_i\ge T$ basta $2f_i+d_i\le n$. Para $f_i<T$ basta $n\ge2T+r-1$.

Fijamos los comienzos $s_j=2\sum_{h<j}a_h$ como en PF. Se tiene $P_j\le2a_j$ porque cada una de las primeras $j$ partes usa una marca distinta de peso al menos $P_j/2$. Si $l\ge1$ hace falta llenar los $l-1$ huecos de tamaños $2a_j-P_j$, para $1\le j<l$. Sea $G$ la suma de esos tamaños. Se cumple
$$
 \begin{aligned}
 G+d'_i
 &=\sum_{j<l}\bigl(2a_j-(P_j-\delta_j)\bigr)+\delta_l\\
 &\le 2\sum_{j<l}(a_j-1)+1\\
 &\le 2(A-r)\le n-T .
 \end{aligned}
$$
En efecto, $P_j-\delta_j$ contiene al menos una marca de peso al menos dos y a la suma de los $a_j-1$ en la segunda línea le falta al menos un término. Así $G\le 2H_i+U_i$.

Ponemos tantas de las $H_i$ parejas como quepan enteras en los huecos. Si se usan todas, la cota de masa deja unidades suficientes para completarlos. Si sobran, en cada hueco queda a lo sumo un lugar para unidad y $l-1\le r-2\le T$. Las parejas y unidades restantes se ponen al final. Con $l=0$ no hay huecos y se ponen directamente todas. El número de partes es al menos dos, pues $n-T\ge3$ y, si queda alguna marca, también $n-T-d'_i>0$.

### Ventanas

Todas las posiciones son enteras. Para un paso de espesor $b$, solo una parte anterior de tamaño $h>b+1$ puede impedir un corte entero nuevo, estrictamente dentro del intervalo desde su inicio hasta $h-b$ unidades más adelante. Por eso las parejas usadas en los huecos no imponen nada adicional.

En el paso de una marca a la siguiente, de peso $b$, si $P_j>b+1$ las primeras $j$ partes son parejas de marcas. Los $2j$ miembros pesan al menos $P_j-b$ cada uno, pues ningún miembro supera $b$. Quedan al menos $2j-1$ de ellos en el piso siguiente. Ocupan al menos $j$ partes, de modo que la parte nueva de índice $j$ cubre el intervalo prohibido desde $s_j$. Cuando las marcas se acaban solo quedan unidades y parejas. Si $T>0$, la entrada desde el prefijo al primer piso de marca también es válida porque ninguna parte previa supera $a_1+1$. Esto verifica las ventanas de PF con los nuevos huecos.

## 3. Las parejas puramente ordinarias

En cada piso $s\le T$ usamos los intervalos de ancho $a_i+1$ de PF para las marcas y dejamos $n-s-r$ unidades libres. La fusión de una marca con su unidad ocurre al principio, durante los primeros $\min(T,f_i)$ pisos. Al abrirla su corte interior tiene testigo una unidad más adelante. Hay suficientes unidades libres, pues si $T>0$ se tiene $n-T-r\ge r+2$. Tras los pivotes de marcas, cada piso ordinario tiene todas sus unidades libres.

Para las $V$ ternas sin marcas basta formar $V$ parejas en esos lugares. No se fusionan las dos unidades del último piso. Las parejas añadidas no estorban la ventana entera de ancho uno. Se tiene $V\le\lfloor n(n-1)/6\rfloor$ por disjunción de pares. Como en PF, §4, la capacidad es al menos
$$
 \frac{\binom n2-rT-n-1}{2}.
$$
Es la cuenta sobre $\binom n2-rT-1$ unidades libres, descontando a lo sumo una por paridad en cada uno de los $n-2$ pisos y la pareja prohibida del último piso.

Para $n\ge11$ basta observar que
$$
 rT+n+1\le n^2/9+n/3+1\le n(n-1)/6 .
$$
En efecto, si $r\ge2$ se usa $r(r-2)\le(n/3)(n/3-2)$ y si $r=1$ basta $n\ge6$ para esa primera desigualdad. La segunda equivale a $n^2-9n-18\ge0$.

Para $5\le n\le10$ y $T=0$ la capacidad exacta es $\lfloor(n-1)^2/4\rfloor-1$, sumando las mitades enteras de $2,\ldots,n-1$ y omitiendo la última pareja. Se obtiene respectivamente $3,5,8,11,15,19$. Las cotas sobre $V$ son $3,5,7,9,12,15$. La única opción con $T>0$ en ese rango es $r=3$ y $n=9,10$. Allí $T=1$ y la capacidad vale
$$
 \lfloor(n-4)/2\rfloor+\lfloor(n-2)^2/4\rfloor-1 ,
$$
o sea $13,18$, respectivamente.

Si $n=4$ hay una sola marca. Hay a lo sumo una terna de ordinarios porque dos compartirían un par. La capacidad es una. Si $n=3$ también hay una sola marca y no hay capacidad. Con $V=0$ ya se terminó. Con $V=1$ los tres ordinarios forman una recta. En este caso se usa el producto de su escalera por el intervalo de la marca exterior, por borrado y contracción de esa marca.

En todos los casos la serie es la indicada. Los pisos no vacíos alcanzan el mismo grado total menos tres y la ventana asegura el cierre. Esto prueba el teorema. $\square$

## 4. Obstrucción de la reserva corta sin parejas

Con solo $T=r-2$ la cuenta de unidades sueltas no alcanza por sí sola para la suma de longitudes de los huecos. Por ejemplo, usemos $r=3$ marcas de peso tres y $n=15$ ordinarios. En la primera marca pongamos siete ternas con siete parejas disjuntas de ordinarios, sin otras ternas. Hay un piso de prefijo y en el piso de la primera marca quedan seis parejas obligatorias y dos unidades. El primer hueco mide tres. Puede usarse una pareja y una unidad, pero no se puede ocupar todo el hueco con las dos unidades disponibles. Este fallo corresponde a la receta de solo unidades.

[Revisión independiente](REVISION_POSICIONES_PAREJAS.md).
