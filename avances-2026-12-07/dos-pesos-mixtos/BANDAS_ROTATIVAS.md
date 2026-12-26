# Bandas rotativas para centros con distintas proporciones de ternas

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Un lema de tablas

En [TRES_BANDAS_DENSAS](TRES_BANDAS_DENSAS.md), abreviada TB, usamos solo dos filas fijas. Aquí variamos las bandas de cada columna. Una misma columna puede pasar varias veces de valores binarios a valores uno y dos, y volver.

Sea $\eta>0$ fijo. Tenemos $p$ columnas, $p\to\infty$ y $n$ filas $r=0,\ldots,n-1$, con $n\to\infty$. Cada columna $i$ pide $t_i$ doses, $s_i$ unos y $z_i=n-t_i-s_i$ ceros. Suponemos
$$
 \eta n\le t_i\le s_i,\qquad 2s_i+t_i\le n .
 \tag{1}
$$
Escribimos
$$
 \tau_i=t_i/n,\qquad \sigma_i=s_i/n,\qquad
 \lambda_i=2\tau_i+\sigma_i,\qquad \lambda=\frac1p\sum_i\lambda_i.
$$

**Lema.** Se pueden fijar, solo en función de $\eta$, un conjunto finito de números interiores distintos $v_j\in(0,1)$ y un entero $b$. Los bordes son filas $h_j$ con $h_j/n\to v_j$. Alrededor de cada borde se usa el intervalo $[h_j-b,h_j+b]$. Supongamos que se dan enteros no negativos $k_r,A_r$ con las siguientes propiedades.

- Tanto $A$ como $A+k$ tienen incrementos cero o uno.
- $k_r\le2p$, $\sum_r k_r=np\lambda$ y uniformemente en $r$ se cumple $k_r/p=2\lambda r/n+o(1)$.
- En cada intervalo de borde, $k$ es constante y $A$ aumenta entre $b/3$ y $2b/3$ en cada mitad de $b$ pasos.

Entonces, desde cierto índice, hay una tabla entera con los datos de las columnas en algún orden y sumas de fila $k_r$, tal que para todo prefijo $c$ los números
$$
 P_r(c)=A_r+\sum_{i=1}^c x_{ri}
$$
aumentan en cero o uno por paso.

La versión asintótica permite elegir los bordes después de fijar las constantes, siempre que se conserven los límites $v_j$. No se exige que $k$ sea monótona.

## 2. El perfil continuo de una columna

Suprimimos el índice de la columna y usamos $\mu=2\tau+\sigma$. Para $0<v<1$ ponemos $q=\mu v$. Queremos una media $2q$ en esa fila. La columna tendrá base uno una fracción $q$ de las veces y base cero el resto. Al hablar de fracción en una fila damos todavía un modelo continuo. En §3 se realiza por turnos en intervalos pequeños.

Sobre la base uno ponemos un valor residual $a$ entre cero y uno. Sobre la base cero ponemos un valor residual $d$ en el mismo intervalo. Estos residuos representan la fracción del valor superior permitido. Para conservar la media pedimos
$$
 q a+(1-q)d=q .
$$
La contribución a los doses es $q a$. En el punto extremo que los minimiza vale $(2q-1)^+$ y en el que los maximiza vale $q$. Las integrales de esas funciones de $v$ son
$$
 U=\frac{((2\mu-1)^+)^2}{4\mu},\qquad W=\mu/2 .
$$
Se tiene $U<\tau<W$. En efecto, $W-\tau=\sigma/2$. Si $\mu\le1/2$, basta $\tau>0$. Si $\mu>1/2$, la condición $2\sigma+\tau\le1$ da $\tau\ge(2\mu-1)/3$. A su vez $(2\mu-1)/(4\mu)<1/3$ pues $\mu\le1$.

Tomamos la combinación convexa de los dos extremos que da integral $\tau$. Más precisamente, con $\theta=(\tau-U)/(W-U)$ usamos
$$
 f=(1-\theta)(2q-1)^++\theta q,\qquad
 a=f/q,\qquad d=(q-f)/(1-q).
$$
La integral de $f$ cuenta los doses. La de $(1-q)(1-d)=1-2q+f$ cuenta los ceros y es $1-\sigma-\tau$. Todas estas fórmulas son para la columna individual.

En la región compacta (1) normalizada, $\theta$ queda separado de cero y de uno. Para $v$ en cualquier intervalo compacto interior a $(0,1)$ los dos residuos $a,d$ quedan separados de cero y de uno uniformemente. En particular hay una separación positiva que depende solo de $\eta$ en
$$
 I=[1/4,3/8].
 \tag{2}
$$
En ese intervalo se hará toda la corrección de márgenes de columna.

## 3. Elección de las bandas

Elegimos un número $\epsilon\in(0,1/20)$ pequeño en función de $\eta$. Reservamos las dos bandas extremas $[0,\epsilon]$ y $[1-\epsilon,1]$. Partimos $[\epsilon,1-\epsilon]$ en intervalos de largo a lo sumo $1/M$, con $1/4$ y $3/8$ entre sus fronteras. Cada intervalo se divide en $R$ subintervalos iguales. Elegiremos $M,R$ suficientemente grandes después de $\epsilon$. Los $v_j$ del enunciado son todas las fronteras internas de esta partición fina, incluidas las de las bandas extremas. Llamamos banda a cada intervalo fino o extremo. Sea $N$ el número de bandas. Fijamos $b=1000(N+1)$. Las filas entre bordes, excluidos sus intervalos de radio $b$, se llaman ordinarias.

Para cada columna $i$ y cada intervalo de largo a lo sumo $1/M$ usamos su punto medio $v$. Evaluamos allí $q_i,a_i,d_i$ de §2. Sea $l_i$ el entero más cercano a $R q_i$. En las $R$ bandas sucesivas damos base uno a esa columna en $l_i$ de ellas y cero en las demás. Para hacerlo elegimos un desplazamiento $u_i$ módulo $R$, el mismo para todos los intervalos de la columna. En la banda de índice $k=0,\ldots,R-1$ la base es uno si
$$
 (u_i+k)\bmod R < l_i .
$$
En la banda inicial usamos base cero en todas las columnas. En la final conservamos la base de la última banda interior si $\lambda\le3/4$. Si $\lambda>3/4$ usamos base uno en todas las columnas.

En una banda interior empezamos por el valor $1+a_i$ sobre la base uno y $d_i$ sobre la base cero. Podemos elegir los desplazamientos con las propiedades siguientes.

1. En cada banda interior la proporción de bases uno es $\lambda v+O(1/R)+o(1)$ y la media de los valores iniciales es $2\lambda v+O(1/R)+o(1)$.
2. Entre dos bandas interiores vecinas cambian de base a lo sumo una proporción $O(1/M+1/R)+o(1)$ de columnas.

En efecto, tomamos desplazamientos independientes uniformes. Las dos medias tienen la esperanza indicada salvo el redondeo de $l_i$. Al pasar a la banda siguiente se mueve un paso el residuo. Cuando cambia el intervalo, el índice pasa de $R-1$ a cero, también un paso módulo $R$, y $l_i$ cambia en a lo sumo $R/M+1$. Por tanto las esperanzas de los cambios satisfacen la segunda cota. Cada promedio de variables independientes acotadas tiene varianza $O(1/p)$. Hay una cantidad fija de controles. Por la desigualdad de Chebyshev se pueden satisfacer todos con errores respecto de sus esperanzas de a lo sumo $p^{-1/4}$ para $p$ suficientemente grande.

## 4. Filas ordinarias y filas de borde

En cada fila ordinaria interior sumamos a todas las entradas el mismo número para obtener el total $k_r$. El cambio es $O(1/M+1/R)+o(1)$ uniformemente, usando $h_j/n\to v_j$. Por §2, tras fijar $\epsilon$ podemos hacer que respete los dos límites de cada entrada en todas las bandas interiores. En (2) queda al menos la mitad de la separación de §2.

En una fila ordinaria extrema damos a todas las columnas el mismo residuo para obtener $k_r$. Es posible al comienzo por $0\le k_r/p\le2\epsilon+o(1)$. Al final, si $\lambda>3/4$, basta $1\le k_r/p\le2$. Si $\lambda\le3/4$, la proporción de bases uno es $\lambda(1-\epsilon)+O(1/M+1/R)+o(1)$. El residuo requerido está entre $\lambda(1-\epsilon)$ y $\lambda(1+\epsilon)$ salvo esos errores. Cabe por $3\eta\le\lambda\le3/4$.

En cada borde fijamos una fila **entera** admisible con cualquiera de las dos bases de las bandas vecinas. En una columna que cambia de base el único valor disponible es uno. En las demás podemos elegir uno de dos valores consecutivos. Si $D,D'$ son los conjuntos de bases uno a ambos lados, el intervalo de sumas posibles contiene todos los enteros entre
$$
 |D\cup D'|,\qquad p+|D\cap D'|.
$$
En los bordes interiores ambos tamaños de conjuntos, divididos por $p$, son $\lambda v_j+O(1/M+1/R)+o(1)$ por §3. El objetivo es $2\lambda v_j+o(1)$. Hay margen porque $\lambda v_j$ está separado de cero y de uno para $\epsilon$ fijo. En el primer borde el intervalo normalizado va desde $\lambda\epsilon+O(1/M+1/R)+o(1)$ hasta uno. En el último borde con cambio a todas las bases en uno va desde uno hasta $1+\lambda(1-\epsilon)+O(1/M+1/R)+o(1)$. En ambos casos cabe el objetivo. Si se mantienen las bases en el último borde ya sirve la cuenta interior.

Repetimos la fila elegida en todo su intervalo de radio $b$. Las sumas $k_r$ son constantes allí. Más adelante dejaremos fija solo la fila central de cada intervalo.

## 5. Corregir los márgenes sin alterar las filas

Para una entrada de base uno contamos como dosis de dos su valor menos uno. Para base cero la dosis de dos es cero. Para una entrada de base cero contamos como dosis de cero uno menos su valor. Para base uno la dosis de cero es cero. Una entrada entera común a ambas bases es uno y no aporta ninguna de esas dosis.

Hasta aquí, para cada columna difieren de $t_i,z_i$ las sumas de dosis de dos y de cero en a lo sumo
$$
 \rho n,\qquad
 \rho=2\epsilon+O(1/M+1/R)+o(1).
 \tag{3}
$$
En efecto, en cada intervalo interior los $R$ turnos dan a la columna una fracción de bases uno que difiere de $q_i$ en a lo sumo $1/R+o(1)$ por el redondeo y las longitudes de las bandas. La media inicial de las dosis en ese intervalo coincide, con ese error, con $f_i$ y $1-2q_i+f_i$ en el punto medio. Ambas funciones son uniformemente Lipschitz por sus fórmulas de §2. El cambio por fila de §4 añade $O(1/M+1/R)+o(1)$. Los intervalos de borde cuestan $O(bN)=o(n)$ posiciones por columna. Las dos bandas extremas aportan a lo sumo el error $2\epsilon n+o(n)$, comparando dosis de cero a uno en ambos cálculos. Todas las cotas son uniformes en las columnas.

Sea $J$ el conjunto de filas ordinarias de (2). En cada columna hay al menos $c_\eta n$ filas de $J$ de cada base, con $c_\eta>0$ que solo depende de $\eta$. Esto se debe a los turnos completos en cada intervalo y a $3\eta/4\le q_i\le3/8$ allí. En cada fila de $J$ hay a lo sumo $2p/5$ bases uno por §3. Por tanto dos filas cualesquiera de $J$ tienen al menos $p/5$ bases cero en común.

Distribuimos el defecto de doses de cada columna por partes iguales en sus posiciones de base uno en $J$. Para corregir el defecto de ceros restamos ese defecto por partes iguales en sus posiciones de base cero en $J$. Cada entrada cambia en a lo sumo $\rho/c_\eta$. Sea $e_r$ el exceso de la suma de la fila $r$ después de esta operación. Está acotado en valor absoluto por $p\rho/c_\eta$. La suma de los excesos es cero pues los márgenes ya implican la suma total $np\lambda$. Los excesos son constantes dentro de cada banda ordinaria de $J$. En efecto, en ella las posiciones de base uno no cambian y en §4 las filas ya tenían los totales precisos.

Para cada pareja no ordenada de filas distintas $r,s\in J$ sean $m_{rs}$ sus posiciones comunes de base cero, contadas en cantidad. En cada una sumamos a la fila $r$ y restamos a la fila $s$ la cantidad
$$
 \frac{e_s-e_r}{|J|m_{rs}} .
$$
El cambio total de la fila $r$ es $-e_r$. Las dosis por columna se conservan. El cambio absoluto por entrada es a lo sumo $10\rho/c_\eta$. Es constante por columna dentro de cada banda ordinaria porque lo son los excesos y los conjuntos de bases comunes. Los pares de filas de una misma banda no cambian nada.

Para precisar el orden de elecciones, la separación de §2 en (2) y la cota inferior $c_\eta$ se toman solo en función de $\eta$. Por ejemplo, sirve $c_\eta=\eta/100$ una vez que $R,n$ son suficientemente grandes. Primero hacemos $\epsilon$ tan pequeño que $11\cdot3\epsilon/c_\eta$ sea menor que la mitad de esa separación. Luego aumentamos $M,R$ para que se cumplan las condiciones de §4 y para que $\rho<3\epsilon$ desde cierto índice. Así todas las modificaciones de §5 caben en los intervalos de entrada.

## 6. Orden y redondeo

En cada banda ordinaria las filas difieren solo en una constante añadida a todas las columnas. En los intervalos de borde ya se repetían filas. Hay por tanto a lo sumo $2N$ filas distintas después de restar a cada una su media. Cada coordenada está en $[-2,2]$. Aplicamos [TB, §7](TRES_BANDAS_DENSAS.md) a los vectores de columna de esas filas, divididos por dos. Hay un orden con
$$
 \left|\sum_{i\le c}x_{ri}-ck_r/p\right|\le 2(4N+1)=D
 \tag{4}
$$
para todo prefijo y toda fila.

Para cada borde $h_j$ pedimos
$$
 \min(0,r-h_j)\le P_r(c)-P_{h_j}(c)\le\max(0,r-h_j).
 \tag{5}
$$
Dentro del intervalo repetido resulta de la propiedad de $A$. Para comparar con una fila más lejana, recorremos desde la fila de índice menor hasta la mayor.
En una mitad completa del intervalo de borde, tanto $A$ como $A+k$ aumentan entre $b/3$ y $2b/3$. En el resto del recorrido aumentan en cero o uno por paso. La misma cota sobre el recorrido completo vale para cualquier combinación convexa de ambas sucesiones. El valor $A_r+ck_r/p$ es una de esas combinaciones. El margen de $b/3$ en los dos extremos permite el error $2D$ de (4). Resulta (5).

Dejamos fijos solo los bordes $h_j$. En las demás filas del intervalo repetido usamos la base de la banda abierta que contiene la fila. Conservamos por separado en cada columna las sumas residuales sobre **todas** sus posiciones libres de base cero y sobre todas las de base uno. Son enteras. En base uno la suma es el total de doses que faltan después de los bordes. En base cero es el número de tales posiciones menos el total de ceros que faltan. La solución fraccional tiene esas sumas por §5.

Usamos el flujo de [TB, §2](TRES_BANDAS_DENSAS.md) con una fuente de carga por cada pareja de columna y base. Solo envía a las filas libres de esa columna que usan esa base. Los arcos de prefijo respetan (5) para todos los bordes. Por integridad hay solución entera. Al suavizar dos filas vecinas dentro de una misma banda abierta, se conservan las sumas por columna y base pues en cada columna esas dos filas usan la misma base. Cada borde impone límites que crecen en cero o uno entre esas filas. El piso y techo de las medias siguen siendo admisibles para cada uno de los límites. Por tanto los dos objetivos de TB dan la propiedad de prefijos. En las transiciones con un borde basta (5). Las sumas residuales conservan las multiplicidades. Queda probado el lema. $\square$

## 7. Límite

En el intento con una sola base binaria hasta un borde común, todas las columnas debían cruzar el valor uno al mismo tiempo. El lema permite repartir los cambios y controlar a la vez los defectos de columna en un intervalo interior. Si $t_i/n$ puede acercarse a cero, desaparece la separación uniforme del parámetro $\theta$ respecto de cero. No se obtiene la conclusión sin la cota inferior de (1) por esta prueba.

[Revisión independiente](REVISION_BANDAS_ROTATIVAS.md).
