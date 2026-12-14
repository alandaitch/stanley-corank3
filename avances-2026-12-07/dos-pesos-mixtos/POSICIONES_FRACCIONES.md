# Posiciones con cambios de residuo para pesos separados

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

En un matroide simple de rango tres cada recta tiene a lo sumo tres puntos. Tenemos $n$ ordinarios de peso común $w$ y $r\ge1$ marcas de pesos $a_1\ge\cdots\ge a_r$. Todos los pesos son enteros positivos. Denotamos por $A$ la suma de los pesos de las marcas **sin dividir por $w$**.

**Teorema.** Si
$$
 a_r\ge w,\qquad a_i-a_{i+1}\ge w\quad(1\le i<r),\qquad nw\ge3A ,
$$
el vector $h$ del dual de la expansión es una O-sucesión pura. No exigimos que las marcas pesen múltiplos de $w$. La prueba es a mano.

Usamos la palabra de pivotes de [POSICIONES_FIJAS](POSICIONES_FIJAS.md), abreviada PF. En [POSICIONES_PAREJAS](POSICIONES_PAREJAS.md) se rellenaron los huecos enteros utilizando las parejas ordinarias. Aquí ajustaremos en cada paso el residuo de las posiciones para que los huecos sean múltiplos de $w$. La dificultad es cubrir las partes grandes que solo dejan un margen inferior a $w$ en la ventana. En ese caso la identidad de las marcas de los primeros bloques da el desplazamiento necesario.

Tratamos primero $r\ge2$. Entonces
$$
 A\ge w\,r(r+1)/2,\qquad n\ge3r(r+1)/2\ge9 .\tag{1}
$$

## 2. Pivotes y demandas

Usamos $T=r$ pisos de pivote ordinario. Siguen los $r$ pisos de pivote marcado por índice creciente y luego los demás ordinarios salvo dos. El espesor en cada piso es el peso del pivote. Cada composición tiene la masa restante después del pivote y su escalera es la de PF. Un corte propio $l$ nuevo necesita un corte anterior en $[l,l+b]$ para el peso $b$ del pivote nuevo.

Por [INTERCALAR_MARCAS](INTERCALAR_MARCAS.md), §2, basta una fusión por terna, en el piso de uno de sus puntos, con las dos letras de los otros pesos disponibles. Pagamos cada terna de al menos dos marcas en el piso de la primera de ellas. Para cada marca $i$ sean $d_i$ las ternas que la usan con otra marca y un ordinario, y $f_i$ las que la usan con dos ordinarios. Tenemos $d_i\le r-1$ y $2f_i+d_i\le n$ por disjunción de pares. En los primeros $\min(T,f_i)$ pisos de pivote ordinario fusionamos la marca con un ordinario. Las demás de esas $f_i$ ternas se pagan en el piso de la marca reuniendo dos ordinarios.

En el piso de marca $i$ ordenamos las partes que contienen marcas posteriores por masa no creciente
$$
 P_{i,1}\ge\cdots\ge P_{i,l_i},\qquad l_i\le r-i .
$$
Cada una tiene una o dos marcas. Si solo tiene una puede incluir además un ordinario. La cantidad $d'_i$ de partes que incluyen ese ordinario es a lo sumo $d_i$. Hay además $(f_i-T)^+$ partes de $2w$ y
$$
 U_i=n-T-d'_i-2(f_i-T)^+\ge r \tag{2}
$$
unidades ordinarias sueltas de peso $w$. En efecto, si $f_i\ge T$ basta $2f_i+d_i\le n$, y si $f_i<T$ basta $n\ge3r$.

Después de las $l_i$ partes marcadas reservamos una unidad ordinaria. Será la parte de índice $l_i+1$. Fijaremos posiciones para todas las partes de índices $1,\ldots,l_i+1$. Los huecos y la masa posterior a la unidad reservada se llenarán con las partes puramente ordinarias restantes.

## 3. Elegir posiciones compatibles

Para $1\le j\le r$ escribimos
$$
 p_{i,j}=\sum_{h<j,\ h\le l_i}P_{i,h}.
$$
Estos valores se definen aun para índices que no se usen en ese piso. Las posiciones $s_{i,j}$ serán congruentes con $p_{i,j}$ módulo $w$.

Siempre $s_{i,1}=0$. Para $j=2,\ldots,r$ elegimos $s_{1,j}$ como el menor entero congruente con $p_{1,j}$ módulo $w$ que cumpla
$$
 s_{1,j}\ge s_{1,j-1}+2a_j+(r-j)(w-1).
$$
En el paso del piso de marca $i$ al de $i+1$ usamos
$$
 \delta_{i,j}=(p_{i,j}-p_{i+1,j})\bmod w\in\{0,\ldots,w-1\},
 \qquad s_{i+1,j}=s_{i,j}-\delta_{i,j}. \tag{3}
$$
Se conserva el residuo pedido y el inicio retrocede a lo sumo $w-1$.

Si se usa la posición $j\ge2$ en el piso $i$, tenemos $j\le r-i+1$. Por eso ocurrieron a lo sumo $r-j$ desplazamientos y
$$
 s_{i,j}-s_{i,j-1}\ge2a_j\ge P_{i,j-1}.
$$
La última cota se sigue de que cada una de las primeras $j-1$ partes usa una marca de peso al menos $P_{i,j-1}/2$. Son marcas distintas de índice mayor que $i$. La de menor peso entre ellas pesa a lo sumo $a_{i+j-1}\le a_j$. La comparación es válida también para una marca con un ordinario porque $a_r\ge w$.

Todos los huecos tienen por tanto longitudes no negativas múltiplos de $w$. Además el retroceso total previsto y el redondeo inicial cuestan en conjunto a lo sumo $\binom r2(w-1)$ unidades de peso original. Por (1),
$$
 s_{1,r}\le 2(A-a_1)+\binom r2(w-1)\le 3A-rw-2a_1 .
$$
Incluso la unidad reservada del piso $i$ termina antes de agotar la masa disponible, pues
$$
 s_{i,l_i+1}+w\le s_{1,r}+w\le(n-T)w .
$$
En particular hay masa ordinaria suficiente para los huecos. En efecto, la masa total del piso es $(n-T)w+\sum_{h>i}a_h$ y la parte situada hasta el final de la unidad reservada ya incluye todas las marcas posteriores.

Para llenar los huecos ponemos tantas parejas obligatorias de $2w$ como quepan enteras. Si se agotan, la masa alcanza para completar con unidades. Si sobran, se necesita a lo sumo una unidad por hueco. Hay $l_i\le r-1$ huecos y (2) da suficientes unidades aun descontando la reservada. Ponemos el resto de las parejas y unidades al final. Quedan así construidas todas las composiciones de los pisos de marcas.

## 4. Cubrir los intervalos prohibidos

Consideremos dos pisos de marcas consecutivos $i,i+1$. La ventana mide $b=a_{i+1}$. Una parte anterior de masa $h>b$ e inicio $s$ prohíbe únicamente cortes nuevos en
$$
 (s,s+h-b).
$$
En efecto, una ventana sin testigo tendría que estar estrictamente dentro de una parte anterior. Por ello basta cubrir ese intervalo con una parte nueva sin cortes internos.

### 4.1. Las partes con marcas

Sea $P_{i,j}=b+t$ con $t>0$. Las primeras $j$ partes tienen masa al menos $b+t$. Cada una de ellas que no contenga la marca de peso $b$ es una pareja de marcas y ambas pesan al menos $t+w$. En efecto, cada marca diferente pesa a lo sumo $b-w$. Una de ellas y un ordinario no superarían $b$, y en una pareja cada miembro mide al menos $b+t-(b-w)$.

Hay entonces al menos $2j-2$ marcas de peso al menos $t+w$ que siguen presentes tras retirar la de peso $b$. Como en cada parte nueva puede haber a lo sumo dos, $l_{i+1}\ge j-1$. En el piso siguiente existe por tanto la parte de índice $j$, que puede ser la unidad reservada. Sea $H$ su masa. Basta probar
$$
 H\ge t+\delta_{i,j} .\tag{4}
$$
En efecto su inicio es $s_{i,j}-\delta_{i,j}$ por (3). Si $H\ge t+w$ ya tenemos (4).

Supongamos $H<t+w$. En este caso todas las marcas de peso al menos $t+w$ están en las primeras $j-1$ partes nuevas. Las $2j-2$ ya identificadas ocupan por completo esas partes, en parejas y sin ordinarios. En el piso anterior una de las primeras $j$ partes necesariamente contenía la marca de peso $b$, pues si no contaríamos $2j$ marcas de peso al menos $t+w$. Esa parte contiene además una letra de peso $c\ge t$, que puede ser un ordinario. Si fuera una marca de peso al menos $t+w$ tampoco cabría en las primeras $j-1$ partes nuevas. Y un ordinario pesa $w<t+w$. Por tanto
$$
 t\le c<t+w .
$$
Además $H\ge c$. Si esa letra es marcada, permanece en alguna parte de índice al menos $j$ y usamos el orden no creciente de las marcadas. Si es un ordinario, basta $H\ge w$ por la reserva de §2 y el tamaño mínimo de las marcas.

La suma de las primeras $j-1$ partes nuevas es exactamente la suma de las primeras $j$ partes anteriores menos $b+c$. De aquí
$$
 p_{i,j}-p_{i+1,j}=b+c-P_{i,j}=c-t .
$$
Este número ya está entre cero y $w-1$. Así (3) da $\delta_{i,j}=c-t$ y (4) se deduce de $H\ge c$. Esto verifica todos los intervalos prohibidos por partes marcadas, sin acumular una pérdida de residuo dentro del intervalo estrecho.

### 4.2. Las partes puramente ordinarias

Si $b\ge2w$ esas partes no prohíben nada. Si $b<2w$, la separación de pesos obliga a que la marca siguiente sea la última. En el piso anterior hay una sola parte marcada de masa $b$ o $b+w$ al principio. Cada pareja ordinaria posterior empieza por tanto en $s=b+hw$ con $h$ entero no negativo. El intervalo que prohíbe es
$$
 (b+hw,(h+2)w).
$$
Como $b\ge w$, no hay múltiplos de $w$ en ese intervalo abierto. El nuevo piso solo contiene unidades y parejas ordinarias. Esto prueba la ventana restante.

## 5. Pisos de pivote ordinario y cierre

En cada piso $s\le T$ reservamos al principio los intervalos de masa $a_i+w$ de las marcas en orden de índice. El intervalo es una parte durante los primeros $\min(T,f_i)$ pisos y después contiene las partes $a_i,w$. Así se abren las fusiones con testigo adelantado en $w$. Hay $n-s-r$ unidades libres al final, con los mismos residuos de posiciones en pisos sucesivos. En los pisos del sufijo todas las unidades son libres. Pagamos las $V$ ternas sin marcas mediante parejas de unidades en las porciones libres de los pisos ordinarios. En cada una de esas porciones los cortes están en la misma progresión de paso $w$ en pisos sucesivos. Por eso una pareja no impide la ventana de ancho $w$. También vale esto al pasar del último piso de marca al primero del sufijo.

Al entrar desde el prefijo al primer piso de marca la ventana mide $a_1\ge2w$. Los intervalos de las demás marcas del prefijo miden a lo sumo $a_1$ por la separación. Solo puede prohibir cortes la parte inicial de masa $a_1+w$ si sigue fusionada. Su intervalo prohibido es $(0,w)$, y la primera parte nueva mide al menos $w$.

La cuenta de PF, §4, da capacidad de al menos
$$
 \frac{\binom n2-rT-n-1}{2}
$$
parejas en las regiones libres, aun prohibiendo la fusión de las últimas dos unidades del último piso. Para $n\ge10$ es suficiente, pues $3V\le\binom n2$ y
$$
 rT+n+1=r^2+n+1\le n(n-1)/6 .
$$
Para verificar la última desigualdad, (1) da $r^2\le 2n/3-r\le2n/3-2$, con lo que basta $5n/3-1\le n(n-1)/6$ desde $n\ge11$. En $n=10$ se tiene $r=2$ y la igualdad $4+10+1=15$. Para $n=9$ también $r=2$. Los lugares libres de los dos pisos del prefijo son seis y cinco. En el sufijo tienen tamaños de seis a dos. La suma de sus mitades enteras, excluyendo la última pareja, es trece y basta para $V\le12$.

Todos los pisos tienen al menos dos partes. Se ha respetado la ventana, y el balance por ternas da la serie. Las esquinas máximas de cada espesor tienen grado igual a la masa total menos tres. Esto prueba el resultado para $r\ge2$.

Para $r=1$ no necesitamos prefijo. El único piso de marca deja solo unidades y parejas de ordinarios, seguido por el sufijo de pivotes ordinarios. La capacidad para las ternas sin marcas es $\lfloor(n-1)^2/4\rfloor-1$, como en POSICIONES_PAREJAS, §3. Cubre $\lfloor n(n-1)/6\rfloor$ para $n\ge5$ por aquella cuenta. Para $n=4$ hay a lo sumo una terna de ordinarios y entra. Para $n=3$ no hay lugar para ella, pero si existe usamos la escalera de los tres ordinarios por el intervalo de la marca exterior. Es el producto de borrado y contracción por esa marca. El caso sin terna se mantiene en la pila descrita. $\square$

## 6. Límite

Una separación menor que $w$ puede dejar una parte de tamaño mayor que $b$ hecha de un ordinario y una marca distinta de la siguiente. Tampoco se deduce que ambos miembros de una pareja alcancen $t+w$ en §4.1. La prueba depende de esa cota para identificar todos los términos de $p_{i+1,j}$ en el caso de poca holgura. Con pesos arbitrarios no bastaría elegir por separado un redondeo en cada fila y suponer que todos los intervalos siguen cubiertos.

[Revisión independiente](REVISION_POSICIONES_FRACCIONES.md).
