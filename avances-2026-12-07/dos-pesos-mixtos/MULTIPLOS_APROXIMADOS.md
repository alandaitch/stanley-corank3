# Centros cerca de múltiplos de un peso común

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

Usamos la geometría y la entrada de [Masa media por centro](MEDIA_POR_CENTRO.md), en adelante MC. En un matroide simple de rango tres con pesos enteros positivos separamos una base $Q$ y una lista de centros $T$, ambas no vacías. Ninguna recta contiene tres centros. Cada centro agrupa los puntos de $Q$ por las rectas que forman con él. Sea $K$ la mayor masa de un grupo entre todas las listas, incluidas las sueltas. Ordenamos $T$ por peso no decreciente salvo el último, de peso libre. La entrada de MC, §2, vale en particular cuando $Q$ es uniforme y los grupos del primer centro tienen a lo sumo dos puntos.

**Teorema.** Sean $M\ge1$ entero, $U>0$, $E\ge0$. Supongamos que cada peso de centro salvo el último pertenece a alguno de los intervalos
$$
 [cU,cU+E],\qquad c=1,\ldots,M ,
$$
y que
$$
 U\ \ge\ 100M^2(4E+12K).                                      \tag{1}
$$
Entonces el vector $h$ del dual de la expansión es una O-sucesión pura.

La cantidad de centros de cada intervalo es arbitraria, incluso cero. No se pide masa total mínima en $Q$ ni que sus pesos estén en franjas. Por ejemplo se admiten simultáneamente dos grupos de centros cerca de $U$ y $2U$, ambos de tamaños y pesos distintos, en proporciones cualesquiera respecto de la base y entre sí. Para intervalos simétricos $[cU-F,cU+F]$ basta aplicar (1) con parámetros $U-F,(M+1)F$ en lugar de $U,E$.

[Posiciones fijas](POSICIONES_FIJAS.md) y [Dos marcas por posición](DOS_MARCAS_POR_POSICION.md) tratan múltiplos con otras hipótesis, en particular permiten ternas internas de centros. Aquí se excluyen esas ternas y se sustituye la condición de tamaño por una separación de pesos. Para un solo intervalo es preferible la cota de MC.

## 2. Longitudes enteras auxiliares

Normalizamos las masas por $K$ y ponemos
$$
 L=U/K,\quad \sigma=E/K,\quad D=w(Q)/K,\qquad
 d=4\sigma+12,\quad A=6Md,\quad p=7Md,\quad R=30M^2d.
$$
El centro $i$ tiene peso normalizado $w_i=c_iL+e_i$ con $0\le e_i\le\sigma$ y $1\le c_i\le M$, salvo el último. Le asignamos longitud auxiliar entera $c_i$, no decreciente en el orden elegido. Los puntos de $Q$ tienen longitud auxiliar cero. Solo se emplea esta longitud para comparar los cortes. Nunca dividimos un bloque en cortes auxiliares.

Como en MC, §2, la palabra de la fila $m$ contiene $m$ centros anteriores en bloques distintos. Un bloque de centro tiene masa $w_i+v$ con $0\le v\le1$. Los demás bloques son ordinarios de masa a lo sumo uno. Al pasar a la fila $m\ge1$ se incorpora el centro $g=m$ de masa $W=w_g$ y longitud $c=c_g$. El bloque que lo contiene pesa $W+r_{m-1}$, donde $r_j$ es la masa ordinaria reservada en la fila $j$ por la recta con el centro siguiente, o cero si falta el grupo o el centro. Se trata de un solo bloque ordinario cuando existe.

Un bloque nuevo que empieza en $s$ y pesa $a$ solo prohíbe cortes viejos en $(s,s+a-W)$. Podemos invertir ambos órdenes simultáneamente. Solo hay que comprobar los bloques de centro de **longitud $c$** con $a>W$, pues para $c_i<c$ la diferencia entre pesos de centros es al menos $L-\sigma>1$. Todas las zonas miden a lo sumo uno. El corte total viejo está exento.

Para $m\ge1$ escribimos
$$
 C_m=\sum_{i\le m}c_i,\quad \mu_m=\frac{\sum_{i\le m} w_i}{C_m},
 \quad S_m=C_m\mu_m+D,\quad x_m=\frac{S_m-r_m}{C_m}.
$$
Se tiene $L\le\mu_m\le L+\sigma$. Para $m\ge2$ y $0\le k\le C_m$,
$$
 |k(\mu_m-\mu_{m-1})|\le |W-c\mu_{m-1}|\le M\sigma.         \tag{2}
$$
No se necesita que los promedios sean monótonos.

## 3. Primeras filas

Mientras $D\ge dC_m+p$ usamos los dos sectores de [Centros recientes](CENTROS_RECIENTES.md), sin retirar centros. Sea $m_0$ la última de estas filas positivas, o cero si no las hay. El sector bajo de la primera fila sale del extremo que contiene la reserva de la fila cero si existe. Los sectores bajo y alto intercambian sus lados en cada paso. Cada letra de centro vieja se conserva en su lado físico y en el mismo orden desde el borde. La nueva se escribe en el borde bajo, exterior a todas las demás. Así el sector alto suma en longitudes a lo sumo $C_m/2$ porque, por parejas desde los bordes, cada centro alto es anterior al bajo correspondiente.

Para un bloque de centro con longitud acumulada $k$ antes de él desde su borde, fijamos como objetivo de inicio
$$
 k(\mu_m+d) \text{ en el bajo},\qquad A+k(\mu_m+d) \text{ en el alto}.       \tag{3}
$$
Rellenamos con ordinarios sin pasar el objetivo, con error a lo sumo dos hacia abajo. Reservamos $r_m$ al comienzo del lado alto si existe. El primer inicio bajo es cero. Los objetivos consecutivos en un lado difieren en $c_i(\mu_m+d)$ y la masa del bloque interpuesto es a lo sumo $c_iL+\sigma+1$, con margen positivo. Los dos objetivos finales más sus dos últimos bloques suman a lo sumo
$$
 C_m(\mu_m+d)+A+2(\sigma+1)\le S_m.
$$
Así alcanza el relleno ordinario, pues en cada lado su necesidad acumulada máxima es la del último objetivo. La reserva entra en el primer objetivo alto. El redondeo hacia abajo deja a lo sumo una unidad de error y los sobrantes se ponen en el medio. Con un solo lado no vacío hay un único centro, seguido de los ordinarios y con la reserva en el otro extremo.

El centro que entra está protegido por la reserva anterior. Para un centro que pasa de bajo a alto, la diferencia entre su nuevo inicio y el viejo está entre $A-M\sigma-2$ y $A+M\sigma+2$, por (2). Por tanto su zona cabe en el bloque viejo. Para un centro que pasa de alto a bajo y tiene zona, su longitud es $c$. Si la longitud anterior desde el borde era $k$, ahora es $k+c$. La diferencia de inicios está entre
$$
 cL+cd-A-M\sigma-2 \quad\text{y}\quad cL+c(d+\sigma)-A+M\sigma+2.
$$
Es positiva y a lo sumo $cL-1$. La zona cabe dentro del bloque viejo de masa al menos $cL$. Si se agotan las filas, terminamos.

## 4. El enlace

Para $m=m_0>0$ con fila posterior leemos desde el lado alto. Desde entonces invertimos el sentido de lectura en cada paso. Para cada corte $t$ distinto del origen, de longitud auxiliar acumulada $k$, pedimos
$$
 0\le t-r_m-kx_m\le R.                                          \tag{4}
$$
Comprobamos (4) en esta última fila inicial. Abreviemos $C=C_m$, $u=\mu_m+d$, $H$ la longitud del lado alto. Se tiene $D=Cd+\tau$ con $p\le\tau<p+Md=8Md$ por la fila siguiente. Por tanto $S_m=Cu+\tau$ y $x_m=u+(\tau-r_m)/C$.

Si $0<k\le H$, el final del último bloque de centro incluido da
$$
 t\ge A+ku-M(d+\sigma)-2\ge r_m+kx_m ,
$$
porque $k\le C/2$ y $6Md-M(d+\sigma)-2\ge 1+4Md$. Para $k=0$ basta la reserva. Si $k<H$, el próximo inicio alto da $t\le A+ku$. Esto prueba también la cota superior en ese rango.

Si $k\ge H$, tomemos $l=C-k$. Para $k>H$ el siguiente inicio visto desde el borde bajo da $S_m-t\le lu$, suficiente para la cota inferior. En $k=H$ la cota inferior ya fue comprobada. Para $l>0$, el último bloque de centro incluido desde abajo da
$$
 S_m-t\ge lu-M(d+\sigma)-2\ge lx_m-R .
$$
En $l=0$ es inmediato. Esto da la cota superior en todo el rango restante.

## 5. Filas posteriores

Para $m>m_0$ pedimos (4) y, con $m\ge2$, para cada inicio $s$ con zona no vacía y longitud anterior $k$,
$$
 0\le s-kx_{m-1}\le R .                                         \tag{5}
$$
Basta. En el sentido de lectura nuevo, cada corte viejo salvo el total, con longitud acumulada $j$, está entre $jx_{m-1}-R$ y $jx_{m-1}$ por (4). Para $j\le k$ está a lo sumo en $s$, y para $j>k$ está al menos en $s+1$ porque $j-k$ es entero positivo y $x_{m-1}\ge L>2R+1$.

Si $m=1>m_0$, ponemos los ordinarios, primero $r_1$ cuando exista, y al final el bloque del centro, en el mismo extremo físico que la reserva de la fila cero si la hay. Así se verifica la ventana. Se cumple (4) porque $D<dC_1+p\le8Md$.

Para $m\ge2$ escribimos $C'=C_{m-1}$, $C=C_m$ y
$$
 \lambda=\max\{x_m,\ x_{m-1}-r_m/C'\}.
$$
Se coloca la reserva $r_m$ primero si existe. Si $\lambda>x_m$ se aparta para el final el bloque de masa $W+r_{m-1}$. Al restar $\lambda$ por unidad de longitud en cada bloque restante, los resultados suman cero. En efecto, cuando hay bloque final apartado, se tiene masa restante $S_{m-1}-r_{m-1}-r_m=C'\lambda$. En otro caso se usa la definición de $x_m$.

Por $D<dC+p$ y $C=C'+c$ tenemos $D/C\le8Md$ y $D/C'\le9Md$. Así $L\le\lambda\le L+10Md$. Las masas centradas están entre $-10M^2d$ y $\sigma+1$. La regla de MC, §4, las ordena con sumas parciales entre cero y $11M^2d$. Los cortes intermedios satisfacen entonces
$$
 0\le t-r_m-k\lambda\le11M^2d .
$$
Con bloque apartado,
$$
 C'(\lambda-x_m)=cx_m-W-r_{m-1}\le 9M^2d.
$$
Hasta dicho bloque $k\le C'$. Sin bloque apartado $\lambda=x_m$. En ambos casos se deduce (4), y el extremo final cumple la igualdad inferior.

Para (5) se usa que todo bloque con zona tiene longitud $c$, de modo que su inicio tiene $k\le C'$, incluso sin bloque apartado. Luego $r_m+k\lambda\ge kx_{m-1}$. Además
$$
 C(x_m-x_{m-1})= W+r_{m-1}-r_m-cx_{m-1}\le\sigma+1 .
$$
Por la definición de $\lambda$ la cota superior del exceso en (5) es $1+11M^2d+\sigma+1\le R$. Se incluye aquí el inicio del bloque apartado. Si el inicio es el origen y no hay reserva, vale directamente (5).

Quedan verificadas todas las ventanas con los bloques reales de las contracciones. Por la entrada de MC y el [Teorema 1 de la raíz](../../RESULTADO.md) se obtiene la conclusión. $\square$

[Revisión independiente](REVISION_MULTIPLOS_APROXIMADOS.md). Su tercera ronda demuestra que basta la cota lineal $U\ge100M(4E+12K)$.
