# Tres clases con ternas arcoíris y geometrías internas arbitrarias

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sean tres clases no vacías $U,V,W$ en un matroide simple de rango tres. Sus pesos enteros positivos son $u\le v\le w$ y sus tamaños son $d,m,n$. Toda recta de al menos tres puntos que toca más de una clase es una terna con un punto de cada clase.

**Teorema con comprobación finita de desigualdades.** La serie del dual de la expansión se realiza por un ideal puro en tres variables.

Se permiten pesos iguales. El enunciado impone la condición de las rectas sobre la partición elegida. Las geometrías internas son arbitrarias.

Partimos de [ARCOIRIS_COLINEAL](ARCOIRIS_COLINEAL.md). Basta tratar las filas que sobrevivieron a su criba. Tenemos $v>2u$, la clase intermedia $V$ tiene rango tres y su recta máxima tiene tamaño $K\ge 2\lceil v/u\rceil+1\ge7$. También $m\ge2K$. Ponemos $k=m-K$.

Usamos la [pila intercalada](PILA_ARCOIRIS.md) para $U,V$. El primer piso de $V$ admite parejas de letras de peso $v$. Cada pareja paga una unidad de la demanda del nivel uno. El segundo piso determina dónde se ubican esas parejas.

## 2. Entre la cara y el segundo piso

Escribimos $a=u$, $b=v$, $c=a+b$. La cara es una composición $P$ con $\min(d,m)$ partes de masa $c$ y las letras restantes de peso $a$ o $b$. Cada parte de masa $c$ representa una pareja mixta. Los pisos primero y segundo son composiciones $C_1,C_2$. Contienen todas las letras de peso $a$ y respectivamente $m-1,m-2$ letras de peso $b$, algunas agrupadas. Para $P,C_1$ y para $C_1,C_2$ se pide que cada corte de la segunda lista tenga un corte de la primera entre él y él más $b$. Se incluyen ambos extremos.

**Lema.** Supongamos que el segundo piso de $V$ tiene partes de tamaños enteros positivos en unidades de $b$ con suma $m-2$. Se permite ordenarlas e insertar letras de peso $a$ entre ellas. Entonces se puede usar en el primer piso de $V$ cualquier cantidad entera de parejas entre cero y $\lfloor(m-2)/3\rfloor$. Las demás letras quedan individuales. Ambas ventanas se cumplen.

Entre las partes del segundo piso, agrupamos las de tamaño uno de dos en dos. Puede sobrar una. Cada parte de tamaño $l\ge2$ o grupo de dos unidades, con $l=2$, da un tramo. Le asignamos hasta $l$ letras de peso $a$. La unidad suelta admite una. Repartimos así $\min(d,m-2)$ letras.

En un tramo de tamaño $l\ge2$ preparamos
$$
 p=\lceil l/3\rceil,\qquad j=l-2p\ge0 .
$$
La lista del primer piso empieza con $j$ copias de $(a,b)$. Siguen $p-1$ copias de $(a,a,2b)$. Termina con $(2b,a,a)$. Se suprimen letras de peso $a$ hasta dejar el número asignado. Llamamos $f$ a las que quedaron antes del último $2b$ y $g$ a las que quedaron después. Cada $2b$ puede quedar como pareja o abrirse en dos letras de peso $b$.

En $P$ se usa una parte $c$ por cada letra de peso $a$ retenida y una $b$ por cada letra suprimida. Dentro de cada copia con dos letras iniciales de peso $a$ los $c$ van primero. En la copia final van al final.

Comprobamos la ventana desde $P$ al primer piso. Al abrir todos los $2b$ solo se agregan cortes que verificar. Las copias con una $b$ son inmediatas. Con dos $b$ y ambas $a$ retenidas, en $(a,a,b,b)$ los dos primeros cortes positivos alcanzan $c$ y el tercero alcanza $2c$. En $(b,b,a,a)$ el primero alcanza $c$ y los dos siguientes alcanzan $2c$, pues $2a\le b$. Si queda una sola $a$, las listas $(a,b,b)$ y $(b,b,a)$ tienen respectivamente como respaldo $(c,b)$ y $(b,c)$. Sin letras de peso $a$ las listas coinciden.

En el segundo piso escribimos $a^f$, la parte de masa $lb$, y $a^g$. La potencia indica repetición. Todos los cortes del sufijo ya están en el primer piso. Para el prefijo basta que el primer piso tenga saltos de a lo sumo $b$ hasta alcanzar $fa$. Antes de la primera pareja posible esto se cumple. En efecto, con $p\ge2$ y sin supresiones, la masa anterior al primer $2b$ es
$$
 jc+2a\ge (3j+2)a\ge(l-2)a .
$$
La última desigualdad equivale a $l\le 3j+4$ y se verifica en las tres clases de residuos de $l$ módulo tres. Una supresión anterior a la primera pareja resta lo mismo a la cobertura y al pedido. Una posterior no reduce la cobertura. Si $p=1$, todas las $a$ del prefijo estaban antes del único $2b$. En el caso de dos unidades agrupadas, $l=2$, se debe comprobar también el corte intermedio $b$ porque $f=0$. Alcanza $2b$ en el primer piso.

En la unidad suelta se puede usar $(a,b)$ o $(b)$ en los dos pisos, según la asignación, y $c$ o $b$ en $P$. Las listas de cada tramo tienen la misma masa. Las parejas disponibles suman al menos $\lceil(m-3)/3\rceil\ge\lfloor(m-2)/3\rfloor$.

Al final faltan una $b$ en el primer piso y dos en $P$. Si quedan $z$ letras de peso $a$, terminamos las listas así.

| $z$ | $P$ | $C_1$ | $C_2$ |
|---:|---|---|---|
| 0 | $b,b$ | $b$ | vacía |
| 1 | $c,b$ | $a,b$ | $a$ |
| $\ge2$ | $c,c,a^{z-2}$ | $a,b,a^{z-1}$ | $a^z$ |

En la última fila, cada corte positivo de $C_2$ aparece en $C_1$ aumentado en $b$. Los cortes $a,c$ de $C_1$ alcanzan $c$ en $P$. Los posteriores aparecen en $P$ aumentados en $b$. Las otras dos filas son directas. Se obtiene la cantidad exacta de parejas mixtas en la cara. Termina el lema.

## 3. Las demandas después del primer piso

Trabajamos en $V$ con peso uno. Sean $B$ la cantidad de rectas secundarias, después de retirar una máxima, y $\beta_i^0$ la cantidad de **todas** las rectas con $|F|\ge i+2$. Ponemos
$$
 J=K-2,\qquad h=m-3,\qquad R_i^0=\sum_{F} (|F|-1-i)^+ .
$$
La suma incluye la recta máxima. Usamos $P_0$ parejas en el primer piso, con
$$
 0\le P_0\le \lfloor(m-2)/3\rfloor,\qquad
 \beta_1^0-P_0>\lfloor(m-2)/3\rfloor .
 \tag{1}
$$
En los pisos de masas $m-2,\ldots,2$ se aplicará [D′](../../continuacion-2026-11-27/informe.md) con las demandas $R_1^0-P_0,R_2^0,\ldots,R_J^0$. El tablero tiene dos filas de longitud $h$ y una de cada longitud positiva menor. Su área es $\binom m2-(m-1)-1$. La demanda ponderada original, con el nivel uno contado dos veces, era $\binom m2-(B+1)$. El margen es
$$
 M=B-(m-1)+2P_0.
$$

**Criterio.** Sea
$$
 C=\min\left(\lfloor h/2\rfloor,
 \left\lfloor\sqrt{\max(0,R_1^0-P_0-h)}\right\rfloor\right).
$$
Basta que
$$
 M\ge C+\binom{J+1}2 .
 \tag{2}
$$

Verificamos los cambios en la prueba de D′. Para el Lema 2 solo se usa el margen y $J\le h-1$. Hasta un hipotético fallo, sea $c_0$ el número de rondas con prefijo regular no vacío y diferencia $u_0-u_1=1$ entre las ofertas de índices cero y uno. La suma de las pérdidas de ese tipo es $c_0\le\lfloor h/2\rfloor$. Si $c_0>0$, la primera ronda tuvo pago regular $h$ al nivel uno, pues $u_1=h$ en esa ronda. No cuenta entre las $c_0$. En una ronda contada con $e$ rondas contadas aún por pagar, incluida ella, quedan al menos $2e$ filas. Como $u_1<h$, quedan a lo sumo $u_1+1$ por la cuenta de [ARCOIRIS_UMBRAL, §3](ARCOIRIS_UMBRAL.md). Los pagos contados suman al menos $c_0^2$. Por tanto $c_0\le C$. Sustituyendo ese límite en el Lema 2, los demás cargos y el área libre en el fallo quedan cubiertos por $\binom{J+1}2$ como allí. Esto prueba la existencia de las filas necesarias.

Para el Lema 3 hace falta que mientras quede demanda positiva de nivel $i\ge2$, la del anterior sea estrictamente mayor. Para $i=2$, todos los pagos anteriores de ambos niveles fueron regulares. Cada uno consumió al menos tres filas y disminuyó la diferencia en a lo sumo uno. Hay $m-2$ filas. Basta (1).

Para $i\ge3$ sea $b_0=\beta_i^0$. La primera oferta al nivel $i$ es $m-2-i<h$. Por [TABLERO_DOS, §3.2](TABLERO_DOS.md), al contar las anteriores ofertas menores que $h$ con pago regular, si hubo al menos $b_0$ se pagó como mínimo
$$
 m-2-i+(b_0-1)+(i+1)\binom{b_0-1}2 .
$$
En efecto, después de la primera, con $e$ pagos contados pendientes, hay al menos $(i+1)e$ filas libres y a lo sumo $i+u_i$. Si $b_0=1$ basta $R_i^0\le K-1-i$. Si $b_0\ge2$, por la cuenta de repeticiones de puntos,
$$
 R_i^0\le m+\binom{b_0}2-(i+1)b_0 .
$$
El pago mínimo menos esta cota es $(i+1)(b_0-1)+i\binom{b_0-1}2-1\ge0$. Así, mientras quede demanda positiva, hubo menos de $b_0$ pagos que pudieran disminuir la diferencia. Esta empezó en $\beta_{i-1}^0\ge b_0$. Se verifica el Lema 3. La Proposición 4 de D′ construye las cadenas.

## 4. La pila

En el segundo piso se ordenan las partes de D′ según §2. A partir de ese piso cada parte inicial forma un bloque separado. Las letras de peso $u$ quedan intercaladas como en [TABLERO_DOS, §4](TABLERO_DOS.md) hasta llegar a la masa cero de $V$. No hay que reunir las cadenas persistentes porque el tablero llega a masa dos.

El primer piso de $V$ añade $P_0$ partes de tamaño dos. La ventana unitaria sin intercalación también vale hacia el segundo piso, pues entre dos enteros consecutivos siempre hay un corte del primer piso si se cuentan los extremos. En total se tienen las demandas $R_i^0$ de todas las rectas. La prueba de serie de TABLERO_DOS, §3.3, usa solo esas cantidades y las masas de los pisos. Conserva su conclusión.

Después de la dilatación y la intercalación, §2 da las dos ventanas iniciales. Por [PILA_ARCOIRIS, §§2 y 4](PILA_ARCOIRIS.md), la base de $U,V$ es pura y su proyección cabe en la cara de todas las parejas mixtas posibles. Las columnas anidadas agregan $W$ y el número real de ternas arcoíris. Se obtiene el ideal puro de grado $du+mv+nw-3$.

## 5. Comprobación de las desigualdades

El programa [criba_tres.py](criba_tres.py) recorre las filas que sobrevivieron en [ARCOIRIS_COLINEAL, §5](ARCOIRIS_COLINEAL.md). Usa su función de admisibilidad y repite su prueba de capacidad. Allí quedó $3\le s=\lceil v/u\rceil\le23$. Para cada $s$ se vuelven a calcular las cotas $d_*,r_*$ para $d,\lceil w/v\rceil$. Se conservan todos los $m,K$ posibles. El mínimo recorrido para $m$ es $4s+2$ porque $m\ge2K$ y $K\ge2s+1$.

Para cada una de esas filas se toma el límite inferior $L$ de aquella nota para $B$ con $t=r_*$. Se recorren todos los enteros
$$
 L\le B\le 3m-2K-4 .
$$
Un límite inferior entero para $\beta_1^0$ es
$$
 b_* = 1+\max\left\{
 \left\lceil\frac{Kk-B}J\right\rceil,
 \left\lceil\frac{m(m-1)-K(K-1)-2B}{J(J+3)}\right\rceil
 \right\}.
$$
En efecto, cada secundaria cubre a lo sumo un par entre la máxima y el exterior si tiene tamaño dos. Si es más larga cubre a lo sumo $1+J$. Para los pares ordenados totales, una secundaria de tamaño dos aporta dos y una más larga a lo sumo $K(K-1)=2+J(J+3)$. Se suma uno por la máxima.

Tomamos
$$
 P_0=\min(\lfloor(m-2)/3\rfloor, b_*-1-\lfloor(m-2)/3\rfloor).
$$
Comprobamos que no es negativo, lo que da (1). Para (2) reemplazamos $R_1^0$ en $C$ por
$$
 R_* = \left\lfloor\sqrt{m(m-1)(B+1)}\right\rfloor-(B+1).
$$
Es una cota superior por Cauchy en los $B+1$ valores $|F|-1$. Sus cuadrados suman a lo sumo $m(m-1)$ y la suma es $R_1^0+B+1$.

Ejecutamos por la cola `python3 -B criba_tres.py`. Pasaron **1 041 051** filas $(s,m,K,B)$. El menor margen en (2) con la sustitución indicada fue cero. Se usaron solo enteros, incluidas raíces cuadradas enteras. La comprobación trata las desigualdades necesarias para el argumento. Las filas incluyen sobreestimaciones y no se supone que todas correspondan a geometrías existentes. Esto completa la prueba.

## 6. Intentos y alcance

El primer intento colocaba parejas dentro de los bloques del segundo piso del tablero que termina en una recta máxima. En ese tablero puede ser necesario reunir varias partes persistentes en un solo bloque. Los cortes internos de ese bloque quedarían sin verificar en §2. El tablero hasta masa dos permite tratar por separado cada parte real.

También se probó con el tope $\lfloor h/2\rfloor$ para las pérdidas regulares. Por ejemplo, con $m=37$, $K=7$, $B=41$ y $P_0=11$, el margen $M$ vale 27. Con ese tope se pedirían $17+15=32$. Al descontar el pago de la primera ronda antes de contar los impares se obtiene $C\le12$ y se llega a 27.

El teorema admite cualquier cantidad de ternas arcoíris permitida por la geometría. No abarca una recta larga que corte varias clases y contenga dos puntos de una de ellas. Tampoco resuelve la conjetura de corrango tres con pesos e incidencias arbitrarios.

[Revisión de la construcción](REVISION_ARCOIRIS_TRES.md). [Revisión del tablero con cálculo independiente](REVISION_ARCOIRIS_TRES_TABLERO.md).
