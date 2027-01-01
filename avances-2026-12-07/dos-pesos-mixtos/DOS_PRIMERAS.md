# Las dos clases más livianas pueden tener cualquier tamaño

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

**Teorema.** Para cada $r\ge3$ existe $M_2(r)$ con la siguiente propiedad. Sea $N$ simple de rango tres con $r$ clases no vacías de pesos enteros positivos no decrecientes. Puede haber además un punto $f$ de peso positivo arbitrario. Se admiten rectas de cualquier tamaño contenidas en la primera clase. Todas las demás tienen a lo sumo tres puntos. Si $m_i\ge M_2(r)$ para $3\le i\le r$, entonces el vector $h$ del dual de la expansión es una O-sucesión pura.

En particular, con tres pesos y rectas de hasta tres puntos alcanza que la clase de mayor peso sea suficientemente grande, independientemente de las otras dos. No se exige margen en los pares. La prueba usa la tabla finita de [Cinco tipos sin cota](CINCO_TIPOS_SIN_COTA.md), en adelante SC, y el [teorema de todos los tipos](TODOS_LOS_TIPOS.md), en adelante TT. Las clases iniciales se llaman $C,B$ de tamaños $c,b$ y pesos $\gamma\le\beta$ para coincidir con SC.

## 1. La entrada que proporciona la tabla de dos colores

En las filas de $B$ hay que realizar $H,Y,F$ parejas de tipos $BC,CC,BB$ en total, por las ternas $BBC,BCC,BBB$. Usaremos solo las desigualdades
$$
 H\le\min\{\tbinom b2,c\lfloor b/2\rfloor\},\quad
 Y\le b\lfloor c/2\rfloor,\quad 2(H+Y)\le bc,\quad
 3F+H\le\tbinom b2 . \tag{1}
$$
Valen contando pares y emparejamientos en los centros reales. Sea $P$ un perfil arbitrario de parejas y sueltas en las letras de $B,C$. No se presupone que la geometría real de la base permita agregar un punto que lo induzca.

**Lema.** Bajo (1) existe un orden de los bloques de $P$ y una pila virtual en las $b$ filas de $B$ que paga $H,Y,F$, entrega su última fila a $P$ con ventana $\beta$ y recibe la base de $C$ en su primera fila. Para recibir la base solo hace falta que esta primera fila tenga unos y doses en unidades de $\gamma$.

**Justificación.** Tomamos una sola columna superior, la de $P$. Llamamos $s$ a su número de parejas mixtas. Si $H\le bs-s(s+1)/2$, usamos [Cinco tipos en tres colores, §§2 a 4](CINCO_TIPOS_TRES_COLORES.md). Si no, usamos SC, §§2 a 5. En ambos casos $s$ es el mínimo y el máximo de la lista de cantidades mixtas. En SC solo se necesita la columna $P_0$ de la tabla, pues las $s$ parejas mixtas ya se separaron.

Para verificar las hipótesis, el $k$ mínimo que cubre $H$ mediante $bk-k(k+1)/2$ está entre cero y $\min(b-1,c)$ por (1). Con $H=0$ se toma $k=0$, también para $b=1$. Las cantidades $h_j$ de parejas mixtas para $j=0,\ldots,b-1$ de la nota citada suman $H$. Las capacidades de los otros tipos se calculan allí únicamente con (1). En efecto, el entero $j-h_j$ toma el valor uno a lo sumo dos veces y $3\lfloor d/2\rfloor\ge d$ salvo $d=1$ para $d\ge0$. Por tanto $\sum_j\lfloor(j-h_j)/2\rfloor\ge F$. Para $c$ par la pérdida de parejas $CC$ frente a $bc/2$ es a lo sumo $H$. Para $c$ impar y $H\le b-1$ no hay pérdida frente a $b\lfloor c/2\rfloor$. Para $c$ impar y $H>b-1$ hay $b-1$ valores positivos y la pérdida frente a $b\lfloor c/2\rfloor$ es a lo sumo $H-(b-1)$, que también deja capacidad para $Y$.

Las dos pruebas disponen todas esas plazas a la vez y permiten abrir cualquier subconjunto de las parejas puras superiores. Se usa el número de parejas puras pedido en $P$. La verificación de SC es la de sus catorce filas y las tres extensiones de §4. No se necesita la identidad de un solo par superior. Así se puede aplicar el lema incluso a inventarios que cumplan (1) sin venir de un espacio lineal. $\square$

## 2. Dos tramos laterales de tamaño par

Supongamos $c=c'+2t$ con $c'\ge b$. Dividimos el perfil objetivo en una primera parte sobre todas las $B$ y $c'$ letras $C$ y una cola de $2t$ letras $C$ exclusivamente. La cola puede tener **cualquier orden prescrito** de sueltas y parejas. Ningún bloque atraviesa la división.

Aplicamos el lema a $b,c'$ con $H,F$ intactos y $Y'=\max(0,Y-bt)$. En efecto $H\le\binom b2\le b\lfloor b/2\rfloor\le c'\lfloor b/2\rfloor$, se tiene $Y'\le b\lfloor c'/2\rfloor$ y $2(H+Y')\le bc'$. Para la última cota usamos $2H\le b(b-1)$ cuando $Y'=0$.

A cada una de las $b$ filas de la construcción del lema añadimos al final $2t$ letras $C$, con hasta $t$ parejas en cada una, para pagar exactamente $Y-Y'$. Se puede elegir cualquier cantidad entre cero y $bt$. A la fila superior se añade la cola prescrita. La masa anterior a la cola aumenta en $\beta$ en cada paso, incluida la entrega a la fila superior. A cada corte local viejo de la cola le sirve el mayor corte local nuevo que no lo supera. La diferencia local es cero o $-\gamma$ porque son listas de unos y doses en unidades de $\gamma$. Con el desplazamiento vale la ventana. Los cortes de la parte inicial conservan sus servidores. La primera fila sigue siendo de unos y doses de $C$, por lo que sirve para la base completa de tamaño $c$.

Se puede repartir la cola en un tramo inicial y otro final, ambos con cantidad par de letras, con órdenes prescritos sin cortar bloques. Sus capacidades suman lo mismo. En el tramo inicial no hay desplazamiento. Cada corte viejo usa el menor corte nuevo que lo alcanza, con diferencia cero o $\gamma$. En el tramo final sigue valiendo la regla anterior. La parte central se desplaza por una misma masa en las dos filas.

## 3. Unión con los paquetes

Sea $M$ el umbral del [corolario de extremos](EXTREMOS_TIPOS.md) para $r$. Si $b\ge M$ basta aquel resultado con $M_2(r)\ge M$. Nos limitamos a $b<M$. En particular $b$ está acotado según $r$, incluso si $c$ es muy grande.

En TT se usan perfiles completos, reservas y turnos solo para clases $3,\ldots,r$. En el cuadro del §6 conservamos los tamaños $c,b$ y sus ecuaciones en todas las clases superiores. Se omiten las etapas 1 y 2. Si hay un $f$, se reserva su fila como en el corolario de extremos. Se obtiene una descomposición en paquetes de tamaño acotado. La primera fila de la clase 3 tiene únicamente letras de $C,B$, en un perfil de emparejamiento dado por el perfil extremo de TT sin letras de la clase 3.

En una agrupación central reunimos todos los paquetes que contienen alguna $B$. Son a lo sumo $b$. Si hacen falta más letras $C$, añadimos paquetes hasta tener por lo menos $b$ letras $C$ o tenerlas todas. Si el número de $C$ que quedó afuera es impar, añadimos un paquete de afuera con un número impar de $C$. Así la agrupación se forma con a lo sumo $2b+1$ paquetes. Tiene todas las letras $B$ y una cantidad $c'$ de letras $C$. Se tiene $c'=c$ o $c'\ge b$ con $c-c'$ par.

Entre los otros paquetes juntamos de a dos los que tienen cantidad impar de $C$. Ahora cada paquete exterior tiene una cantidad par de $C$ y ninguna $B$. Elegimos los grupos extremos de TT entre ellos con las mismas exclusiones de TT. La agrupación central puede quedar entre grupos de ambos lados. Los otros paquetes exteriores se colocan a cualquiera de sus lados.

El perfil objetivo se restringe a la agrupación y al resto sin cortar un solo bloque. Para $c'=c$ usamos el lema, incluyendo el caso $c<b$. En otro caso usamos §2, con los órdenes laterales que resultan de concatenar los demás paquetes. En la agrupación central se asigna a cada bloque ordenado la pareja o suelta prescrita de ese tipo. Se obtiene así la disposición inicial de la clase 3 con todas sus identidades dentro de cada agrupación. La primera fila de $B$ recibe el ideal de D′ de la clase $C$ por la proyección de [Extremos](EXTREMOS_TIPOS.md), incluso en rango bajo.

Si $K$ acotaba el tamaño de un paquete, podemos usar $K^{\prime}=(2M+1)K$ y luego la cota $rK^{\prime}$ para los paquetes agrupados de las anclas, antes de fijar los pasos orientados. Las agrupaciones de anclas se eligen con la misma abundancia de TT, pues solo se han separado una cantidad acotada de paquetes. Las constantes dependen de $r$ y del umbral anterior $M(r)$, luego solo de $r$. Así se fija $M_2(r)$ sin circularidad. Para los demás empalmes, los pagos y la serie se aplica TT con el corolario de extremos. La nueva entrada ya pagó todas las ternas de $B,C$, y la geometría interior de $C$ se contó en su ideal de base. $\square$

## 4. Revisión

[Revisión independiente por IA](REVISION_DOS_PRIMERAS.md). La revisión comprueba las catorce entradas de SC a mano. Su §5 da además fórmulas directas para las tres ramas del lema de entrada. El texto final explicita la asignación de bloques concretos y la cota ampliada antes de elegir las anclas.
