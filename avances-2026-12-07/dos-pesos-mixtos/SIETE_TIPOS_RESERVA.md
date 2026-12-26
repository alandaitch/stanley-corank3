# Reservar pisos del peso máximo para los siete tipos mixtos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Condiciones

Sea $N$ simple de rango tres con tres clases no vacías $A,B,C$ de tamaños $a,b,c$ y pesos enteros positivos $\alpha\ge\beta\ge\gamma$. Las rectas internas de $C$ son arbitrarias. Toda otra recta tiene hasta tres puntos. Usamos las cantidades de ternas de cada tipo.
$$
 X=\#ABB,\quad Z=\#ABC,\quad V=\#ACC,\quad
 P=\#AAB,\quad Q=\#AAC,\quad F=\#AAA .
$$

**Teorema.** Se permiten simultáneamente los siete tipos mixtos si existen $d,p\ge1$ con $a=d+1+p$ que cumplen las condiciones siguientes.

1. Hay $d$ enteros $0\le r_j\le\min(b,c)$ con
$$
 \sum r_j=Z,\quad
 \sum\left\lfloor\frac{b-r_j}{2}\right\rfloor\ge X,\quad
 \sum\left\lfloor\frac{c-r_j}{2}\right\rfloor\ge V.
$$
2. Con $u=\lceil P/p\rceil$, $v=\lceil Q/p\rceil$ y $h=u+v$ se tiene
$$
 u\le b,\qquad v\le c,\qquad h\le d+1 .
$$
3. Se tiene
$$
 F\le \sum_{s=0}^{d-1}\lfloor s/2\rfloor+
       \sum_{s=d+1}^{a-1}\lfloor(s-h)/2\rfloor . \tag{1}
$$

Entonces el vector $h$ del dual de la expansión es una O-sucesión pura. No se piden cotas adicionales para $BBC,BCC,BBB$ ni para las rectas internas de $C$. Se usa la tabla finita de [CINCO_TIPOS_SIN_COTA](CINCO_TIPOS_SIN_COTA.md), abreviada SC.

Por ejemplo, si $a=b=c=6t+1$ con $t\ge1$, basta que $X,Z,V,P,Q$ no superen $4t^2$ cada uno y $F\le 2t^2$. En efecto ponemos $d=p=3t$. Al repartir $Z$ lo más igualmente posible, cada $r_j\le\lceil4t/3\rceil\le2t$, de modo que hay capacidad para $6t^2$ parejas puras de cada tipo. Se tiene $h\le2\lceil4t/3\rceil$. Como $2\lceil4t/3\rceil\le 3t+1$, cada suma de (1) es al menos $\sum_{s=0}^{3t-1}\lfloor s/2\rfloor=\lfloor(3t-1)^2/4\rfloor\ge t^2$.

## 2. El núcleo con $d$ letras superiores

Repartimos $F$ entre los dos sumandos de (1). Sea $F_0$ la cantidad para el primero. Construimos una pieza para $d$ letras de clase $A$ junto a todas las de $B,C$. Pagamos $F_0$ ternas internas de $A$, todas las de $B,C$ y todas las de tipos $ABB,ABC,ACC$. No se presupone que esas frecuencias se realicen con $d$ puntos reales de $A$.

En efecto la demostración de SC solo usa la existencia de las $d$ columnas, garantizada por la condición 1. Se equilibran sus $r_j$ de dos en dos como en [TRES_COLORES_PARES_INFERIORES, §2](TRES_COLORES_PARES_INFERIORES.md). Los recuentos por pares sobre $B,C$ usados en SC y en [CINCO_TIPOS_TRES_COLORES, §2](CINCO_TIPOS_TRES_COLORES.md) siguen vigentes en la restricción real a $B,C$. Para la pieza interna de $A$ usamos composiciones de unidades y doses de masas $d-1,\ldots,0$ en unidades de $\alpha$. El primer sumando de (1) da exactamente su capacidad de parejas. La ventana unitaria vale porque los saltos son a lo sumo dos. Así se obtiene la corrección correspondiente a $F_0$ y cada máximo tiene el grado requerido. Para el pegado basta la cota por grado unitario antes de dilatar. Esto incluye piezas vacías.

Escribimos $M=b\beta+c\gamma$ y $D=M+d\alpha$. El ideal del núcleo tiene la siguiente cota de proyección en los ejes de la escalera de las columnas.
$$
 y+z\le D-\alpha-1 . \tag{2}
$$
En efecto, en la región central de [COLORES, §2](COLORES.md), la altura a coordenada $z$ es a lo sumo $(d-1)\alpha+M-z$. La base de $B,C$ trasladada por el otro eje tiene $y+z\le M-3$. En la pieza interna de $A$ trasladada en $M$ por $z$, el grado unitario $d-3$ antes de dilatar da $y+z\le M+(d-1)\alpha-2$.

## 3. La separación y los últimos $p$ puntos

Insertamos una letra de $A$ con todas las letras anteriores sueltas como partes. Cualquier orden recibe la proyección por (2). En efecto el primer corte mayor que $z$ es a lo sumo $z+\alpha$ y tiene complemento al menos $y+1$. La proyección de la nueva pieza es exactamente esa escalera. Ya hay $d+1$ letras de $A$.

Reservamos $u$ parejas disjuntas $AB$ y $v$ parejas disjuntas $AC$, todas entre sí disjuntas. Alcanza por la condición 2. Usamos una palabra de las letras presentes con esas parejas contiguas y con las $d+1-h$ letras de $A$ sobrantes juntas al final.

Al insertar cada uno de los $p$ nuevos puntos de $A$, activamos las parejas reservadas que queramos. Hay $pu$ y $pv$ posiciones disponibles, así que se pagan $P,Q$ exactamente. Con $s$ letras de $A$ presentes, las $s-h$ no reservadas van juntas al final. Formamos allí a lo sumo $\lfloor(s-h)/2\rfloor$ parejas disjuntas. Con el segundo sumando de (1) alcanzan para $F-F_0$.

Para cada inserción, todo corte de la proyección anterior encuentra uno nuevo a distancia entre cero y $\alpha$ hacia adelante. En el primer paso la lista anterior solo tiene individuales de tamaño a lo sumo $\alpha$, con un orden que podemos elegir. **Elegimos la misma palabra abierta** que para la primera activación, omitiendo de ella la letra de separación al preparar la lista que aún no la tenía. Podemos situar dicha letra en cualquier posición, incluso dentro de una pareja que se vaya a activar. Al añadirla, un corte anterior queda en su sitio o aumenta en $\alpha$. Si en su sitio divide una pareja, usamos el final. Si en la posición aumentada divide una pareja, usamos el inicio. La distancia de ajuste es el peso de una letra. Después se repite el argumento añadiendo al final la última letra insertada y permitiendo cambios en las parejas. Los cortes pedidos son siempre cortes de la palabra abierta anterior.

Así se pueden pegar todas las losas, trasladando la pieza anterior por su espesor. Cada fusión aporta la [corrección por pareja](../virtual-extension/APLICACION.md) de los tres pesos. Partiendo del uniforme se descontaron todas las correcciones reales y solo ellas. Las ventanas y la masa de cada piso dan cierre por divisores y pureza. Esto prueba el teorema. $\square$

## 4. Límite

La separación usa una letra superior sin pagar ternas en su piso. Además $P+Q\le ph\le p(d+1)\le a^2/4$. Si $b\ge\binom a2$, se puede asignar a cada par de $A$ un punto diferente de $B$ para formar una terna y completar el resto por pares. Para $a\ge3$ esto da $P=\binom a2>a^2/4$. La reserva no cubre esas frecuencias. La obstrucción es al reparto por pisos.

[Revisión independiente](REVISION_SIETE_TIPOS_RESERVA.md).
