# Simetría del primer piso y cota para los tres tamaños

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sean tres clases no vacías de un matroide simple de rango tres con pesos enteros positivos $u\le v\le w$ y tamaños $d,m,n$ en ese orden. Las rectas internas son arbitrarias. Las únicas rectas de al menos tres puntos que tocan más de una clase son ternas con un punto de cada clase. Escribimos $s=\lceil v/u\rceil$ y $r=\lceil w/v\rceil$.

**Teorema.** Las construcciones dan un ideal puro para la serie del dual de la expansión salvo, a lo sumo, si simultáneamente
$$
 \begin{gathered}
 3\le s<1024,\qquad r\ge3,\\
 d<15s^2,\qquad m<810s^2,\qquad
 2r+1\le n\le\max(d,m).
 \end{gathered}
$$
Además, en el caso pendiente las dos clases de menor peso tienen rango tres.

En particular, alcanza cualquiera de las dos condiciones $v\le2u$ o $w\le2v$. Se admite que la clase de peso máximo esté contenida en una recta. Se obtiene una cota uniforme para los tres tamaños. Quedan pesos enteros arbitrarios dentro de los intervalos de razones y no se afirma que esos casos tengan solución por los mismos argumentos.

## 2. El primer piso libre en la clase menor

Sea $X$ una clase de $l$ puntos de peso $a$ y rango tres. Sea $Y$ otra de $j$ puntos de peso $b\ge a$. Para $X$ suponemos construidas las composiciones de un primer piso libre como en [GIRO_EXTERIORES, §2](GIRO_EXTERIORES.md#2-una-pila-con-el-primer-piso-libre). En particular, el primer piso unitario tiene $l-1$ unidades y los pisos restantes son escaleras anidadas de masas $l-2,\ldots,1$. El conjunto de todos los pisos realiza la serie interna de $X$. Podemos ignorar la masa cero final.

**Lema.** Bajo estas condiciones se resuelve el sistema completo.

La prueba habitual inserta letras de la otra clase en los pisos restantes. Cuando $b>a$, el descuento al bajar un piso de $X$ puede ser insuficiente para esa intercalación. Usamos otra orientación para todos los pisos posteriores al primero.

Escribimos $H_X$ para la serie interna después de la dilatación por $a$. Quitamos el primer piso de espesor $a$ y bajamos el resto en $a$. Queda un ideal $G'$ puro de grado $(l-1)a-3$ o vacío. En efecto, todo maximal restante procede de un maximal del ideal original. Sea $H'$ su serie. Si $E_X'$ es la escalera de $l-1$ letras de peso $a$,
$$
 H_X=[a]H_{E_X'}+z^a H'.
 \tag{1}
$$
Aquí $z$ en las series es una indeterminada y $[a]=1+z+\dots+z^{a-1}$. El ideal $G'$ es una dilatación de un ideal unitario de grado $l-4$, o vacío. No exigimos una geometría con $l-1$ puntos que lo realice.

Con $X'$ de tamaño formal $l-1$ y $Y$ usamos la cuadrícula de [SERIE](SERIE.md), sin ternas mixtas. Tomamos el eje $x$ para las $j$ columnas de espesor $b$, el eje $z$ para las $l-1$ filas de espesor $a$ e $y$ para la altura. Las piezas exteriores son $G'+jb\,e_x$ y $G_Y+(l-1)a\,e_z$. El cierre y la pureza usan únicamente los grados unitarios de esas piezas. Escribimos $G_0$ para el resultado y $D=la+jb$. La proyección de $G_0$ satisface
$$
 y+z\le D-a-b-1.
$$
En el centro y en la pieza de $Y$ esto se sigue de las alturas de la cuadrícula y del grado unitario. En la pieza de $X'$ basta $y+z\le(l-1)a-3$. Así esta proyección cabe en la escalera de **cualquier orden** de las letras individuales de $X'$ y $Y$. En efecto, el extremo de la parte que contiene la posición $z$ está a lo sumo en $z+b$.

Ponemos una primera losa de espesor $a$ en $x$ con esa escalera individual $E_1$. Detrás va $G_0+a e_x$. Se obtiene el grado $D-3$. Para verificar la serie se puede usar el uniforme en $X$ como referencia y conservar la restricción real en $Y$. Para esa referencia la fórmula
$$
 H_{X\cup Y}=[a]H_{E_1}+z^a H_{G_0}
$$
vale por borrado de un punto de $X$, tomando también el uniforme en $X'$ y las mismas letras individuales. En la referencia el punto borrado no está en ninguna terna del par de clases y la contracción deja todas las letras individuales. Las series de la cuadrícula y de las dos clases reales solo difieren de sus referencias por la pieza interna de $X'$ o la de $X$, respectivamente. Estos cambios llevan el mismo factor $z^{jb}$ por [SERIE](SERIE.md). Por (1), el cambio de la serie de $X$ es $z^a$ veces el de $X'$, pues el primer piso coincide con el del uniforme. Por tanto la fórmula sigue siendo correcta.

Para recibir la tercera clase, formamos $P$ con $\min(l,j)$ parejas de masa $a+b$ y después las letras sobrantes. En el primer piso escribimos primero $\min(l-1,j)$ parejas abiertas en orden $b,a$ y después todas las letras sobrantes de $X'$ o de $Y$. Cada corte del primer piso alcanza un corte de $P$ con aumento entre cero y $a$. Dentro de una pareja basta avanzar hasta su extremo. Si $l\le j$, cada corte tras una letra sobrante de $Y$ alcanza el corte de $P$ aumentado en $a$. Si $l>j$ los cortes de las letras sobrantes de $X'$ ya están en $P$. La proyección de todo el ideal cabe en $E(P)$ y se aplica [GIRO_DOS_RECTAS, §3](GIRO_DOS_RECTAS.md#3-las-ternas-arcoíris). Esto prueba el lema.

## 3. Dos tamaños pequeños

La clase menor y la intermedia deben tener rango tres. Si alguna es colineal, la usamos con otra de peso al menos igual en [GIRO_EXTERIORES, §1](GIRO_EXTERIORES.md). Si la segunda clase elegida no alcanza rango tres se aplica el segundo criterio. Si tiene rango tres sirve uno de los dos criterios según su valor de $R_1$.

Las clases menor e intermedia tampoco pueden admitir el primer piso libre. Para la menor usamos el lema de §2. Para la intermedia podemos aplicar la misma prueba, o intercalar las letras de la clase menor como en GIRO_EXTERIORES.

Sea $K$ el tamaño máximo de una recta interna en la clase menor. Si $s\le2$ y el sistema sigue sin resolver, esa clase tiene $R_2<d-K$ por GIRO_EXTERIORES con las dos clases inferiores. Para $K\ge4$, [ARCOIRIS_DOBLE, §§2 a 4](ARCOIRIS_DOBLE.md#2-una-cadena-y-varias-parejas) construye precisamente el primer piso libre cuando $R_1\ge d-K$. Para $R_1<d-K$ lo hace GIRO_EXTERIORES. Queda solo $K\le3$.

Si $K=2$ la clase es uniforme y sirve el primer piso libre. Si $K=3$ y $d\ge9$, la cantidad $B$ de secundarias es al menos $d(d-1)/6-1$ por los pares. Así
$$
 B-(d-1)\ge d(d-7)/6\ge \lfloor(d-4)/2\rfloor+1
$$
para $d\ge9$, por lo que sirve (1) de [TABLERO_DOS](TABLERO_DOS.md), con $J\le1$. Para $d=8$, por cada punto pasan a lo sumo tres ternas y en total hay a lo sumo ocho. Se tiene $B\ge\binom82-2\cdot8-1=11$ y también alcanza. Solo quedan $d\le7$.

Sea ahora $K_v$ el tamaño máximo en la clase de peso $v$. Si $m-K_v<K_v$, ya sirve TABLERO_DOS. En otro caso su tablero de masa dos tiene bloques de tamaños $l_i\le K_v-1$ con suma $m-1\ge2(K_v-1)+1$. Su capacidad para las letras de la clase menor es al menos $\sum_i\min(3,l_i)$. Si como máximo dos bloques superan tres, cada uno pierde a lo sumo $(K_v-1-3)^+$ al truncar. Esto deja al menos $\min(7,m-1)$. Si hay tres o más bloques de ese tipo, aportan al menos nueve. Por tanto cabe el pedido $\min(d,m-1)$ para todo $d\le7$. Queda resuelto $s\le2$.

## 4. Las tres cotas

Si $s\ge3$, aplicamos el argumento de [ARCOIRIS_UMBRAL, §§2 a 5](ARCOIRIS_UMBRAL.md#2-datos-de-una-clase-y-primer-piso-libre) a las clases de pesos $u,v$, con razón redondeada $s$. Explicitamos las hipótesis de esa aplicación.

- Ambas clases tienen rango tres y en ellas falla la construcción del primer piso libre. En particular para cada una se tiene $k\ge K$ por la prueba de TABLERO_DOS, §2. La clase menor utiliza el lema de §2 de esta nota para esta deducción.
- En la clase menor se tiene $R_s<k$ por GIRO_EXTERIORES. El tamaño del primer prefijo regular es por tanto a lo sumo $s$.
- En la clase intermedia se tiene $K_v\ge2s+1$ y $d>(2s-1)(m-1)/(K_v-1)$ por TABLERO_DOS, usando la clase menor como $U$.

Son las condiciones usadas en ese argumento, que no necesita otra comparación con el peso de la tercera clase. Se obtiene $s<1024$, $d<15s^2$ y $m<810s^2$.

En la clase de peso $w$ la primera condición de TABLERO_DOS exige, para quedar pendiente, una recta de tamaño al menos $2r+1$, incluso si la clase entera es colineal. Por tanto $n\ge2r+1$. Si $n>\max(d,m)$, las ternas arcoíris son a lo sumo $dm\le(n-1)\min(d,m)$ por unicidad de cada par de puntos inferiores. La cuadrícula de las dos clases inferiores cumple el invariante (I) de proyección por el mismo cálculo de §2 con $d$ en lugar de $l-1$. Basta la [columna de separación](REDUCCION_PESOS.md#3-dos-emparejamientos-y-una-columna-de-separación) en el caso $w>v$, que se cumple porque $r\le2$ ya se resolvió en ARCOIRIS_DOBLE. Se obtiene $n\le\max(d,m)$ y termina la prueba.

## 5. Límites

Intentar intercalar letras de peso $b>a$ directamente en todos los pisos de $X$ no garantiza la ventana. Por ejemplo, con $a=1$, $b=5$, un primer piso $(5,1,5,1,1)$ admite la cara de parejas $(6,6,1)$. Si en el siguiente piso de unidades de la clase menor se colocan al final las dos letras pesadas se obtiene $(1,1,5,5)$. Su primer corte exige un corte del piso anterior en $[1,2]$, donde no hay ninguno. El fallo es de ese orden. El lema de §2 deja las letras pesadas en una cuadrícula separada a partir del segundo piso.

La reducción de tamaños no incluye una verificación de los casos restantes. La razón entre el peso mayor y el intermedio queda acotada a través de $n$, pero la escala de los pesos y los denominadores de sus razones pueden seguir siendo arbitrarios.

[Revisión independiente](REVISION_ARCOIRIS_TAMANOS.md).
