# Cuatro unitarios con exactamente una terna colineal

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado y cuentas

**Teorema candidato a mano.** Sea $N$ de rango tres sin lazos, con exactamente cuatro clases de peso uno y $n\ge32$ clases de peso dos. Supongamos que hay exactamente una terna colineal de unitarios y que los dobles tienen rango tres. Sea $h$ el vector de independencia de $N^*$, de rango $r=2n+1$. Si $h_{r-2}\ge h_{r-3}$, entonces $h$ es una O-sucesión pura.

Usamos [Cuatro unitarios por superposición](CUATRO_UNITARIOS_INSERTOS.md), en adelante CI, y [Conos en tres caras](CONOS_EN_TRES_CARAS.md), en adelante CC.

Sobre la recta de la terna hay $b$ dobles. Sobre las tres rectas que unen el unitario restante a la terna hay otros $a,d,f$ dobles respectivamente. Sea $X=a+d+f$, y $g$ el número de valores positivos entre esos tres tamaños. Los cuatro grupos son disjuntos, así que $b+X\le n$. Escribimos
$$
           s=n-b-X+g,\qquad \lambda=[b>0].
$$
Definimos $H,\delta,P,T,R$ como en CI, §2. Las privadas tienen exactamente un unitario y su tamaño $k$ cuenta los dobles. Las privadas largas son las de $k\ge3$, $H$ es su tamaño total, $\delta$ la suma de $k-3$ en ellas, $P,T$ cuentan las privadas de tamaño dos y uno respectivamente, y $R$ suma $k-2$ en las rectas sin unitarios.

La recta de la terna cuesta $(2b-1)_+=2b-\lambda$ en la suma de excesos de masa sobre cuatro. Las tres rectas de tamaños $a,d,f$ cuestan $2(X-g)$ en total. Como en CI, la hipótesis sobre el vector $h$ dice que la suma de excesos es a lo sumo $2n$. Al contar los dobles desde los cuatro unitarios obtenemos
$$
 H+2P+T=4n-3b-2X,\qquad H+\delta+P+2R\le2s+\lambda.                 \tag{1}
$$
Por consiguiente
$$
 T\ge H+2\delta+b-2\lambda+2X-4g+4R.                               \tag{2}
$$

## 2. Una cara que recibe un segundo unitario

La numeración de los unitarios es $1,2,3,4$ y los de la terna son $1,3,4$. La pareja $1,2$ tiene tamaño $a$, la pareja $2,3$ tamaño $d$, y la pareja $2,4$ tamaño $f$. Podemos permutar esos tres tamaños y pedimos $d\ge f$. Repartimos las privadas en cuatro listas $V_i$ de sumas
$$
 f_1=n-b-a,\quad f_2=n-X,\quad f_3=n-b-d,\quad f_4=n-b-f.
$$
Exigiremos que $V_4$ se obtenga subdividiendo las partes de $V_3$ y la diferencia $d-f$, sin tener en cuenta el orden. Se omiten tamaños cero.

Los tres primeros centros son independientes. En sus caras usamos los tamaños compartidos $a,b,d$ en los vértices $3,2,1$ respectivamente. Usamos las privadas de $V_1,V_2,V_3$ en los lados correspondientes, agregando a la cara 2 el tamaño $f$ si es positivo. En la lista $V_4$ solo habrá doses y unos. Por tanto los conos simples son los indicados por las rectas del núcleo de dobles. Conservamos ambos extremos prescritos de la cara 3.

Por CI, §3, la sección $x_3=0$ del ideal pegado para los tres primeros unitarios es la escalera con composición
$$
                   2b+1,\quad (2k:k\in V_3),\quad 2d+1 .
$$
Para el cuarto unitario prolongamos el primer bloque a $2b+2$ porque los unitarios 1 y 3 pertenecen a su misma recta. Subdividimos los bloques intermedios según $V_4$ con tamaños duplicados. Reemplazamos el último bloque por $2f+1$ y las partes duplicadas correspondientes a $d-f$. Cada corte anterior reaparece aumentado en uno, lo que da la inclusión de las escaleras. El cuarto inserto queda justificado por CI, §3.

La serie de la unión coincide con la buscada por el argumento de ese mismo apartado. Para las particiones originales la cuenta por complementos generadores da el término de contracción con bloque $2b+2$. En la verificación de invariancia por redistribución, el grupo $b$ es fijo tanto en las primeras tres caras como en la última escalera. Las tres rectas con dos unitarios aportan cada una, descontando su base de tamaño cero, $(y^2+y^3)(y^{2n}-y^{2n-2k})$ al multiplicar por $(1-y)^2$, cualquiera sea su ubicación. Las privadas se intercambian como en CI. Así basta verificar el reparto y la colocación del núcleo.

## 3. Reparto

**Con suficientes privadas unitarias.** Supongamos $T\ge\lfloor H/3\rfloor+5$. Usemos $a\le f\le d$. Las capacidades $f_1,f_3$ son al menos $s-1$ y $f_2$ es al menos $s-3$. La mayor capacidad original está entre $f_1,f_2$.

Ponemos las privadas largas en las tres primeras filas en orden decreciente. La mayor cabe en la mayor de las primeras dos. En caso de empate elegimos la primera. Si $s\ge10$, la segunda y la tercera, si existen, caben en las otras filas. En efecto, para la segunda de tamaño $k$, (1) implica $2(2k-3)\le2s+1$, luego $k\le s-3$. De este modo activamos las tres caras si hay al menos tres privadas largas. Si solo hay dos, elegimos para ellas las dos primeras filas.

Si $s<10$, desde la segunda elegimos cualquier fila de las tres con espacio. En el caso especial $b=0,f\le1$ disponemos todas las largas en la primera, pues $H\le19$ y $f_1\ge n-1$. En todos los casos, si quedaran más partes tras estas elecciones, las ubicamos en cualquier fila de las tres con espacio. Una parte $k$ que no cupiera después de la primera implicaría
$$
 \begin{aligned}
 H+\delta
 &\ge f_1+f_2+f_3-3(k-1)+k+2(k-3)\\
 &\ge n+2s-9>2s+1.
 \end{aligned}
$$
Aquí usamos $f_1+f_2+f_3\ge3n-2b-2X\ge n+2s-6$ y la presencia de una larga anterior de tamaño al menos $k$. La contradicción prueba el reparto.

Para terminar, rellenemos las tres filas con doses y a lo sumo un uno cada una. Al subdividir $V_3$ y $d-f$ en doses y unos se requieren a lo sumo otros $1+1+\lfloor H/3\rfloor$ unos. Por paridad se puede llegar a $T$ como en CI, §4, dividiendo doses primero en la cuarta fila y al final en la tercera.

**Con pocas privadas unitarias.** Si $T\le\lfloor H/3\rfloor+4$, entonces por (2),
$$
            2H/3+2\delta+b+2(X-g)+4R\le4+2\lambda+2g\le12 .
$$
Así $H\le18$, $H+b+X\le21$ y $T+b+X\le20$. Cada fila por separado tiene espacio suficiente para las privadas largas.

Entre $a,d,f$ llamemos malos a los tamaños que difieren de $n-b$ en paridad. Podemos colocar dos tamaños de la misma paridad en $d,f$, el mayor como $d$. Las capacidades $f_3,f_4$ tienen la misma paridad. Si son pares, llenaremos ambas solo con doses. Si son impares necesitaremos por lo menos un uno en la cuarta fila.

Sea $q$ el número de privadas largas impares y $o$ la cantidad de capacidades impares. Esta última no varía al permutar $a,d,f$. Por la distribución original se tiene
$$
                     T+q\ge o,\qquad T+q\equiv o\pmod2 .
$$
Si $T\ge o$ basta colocar todas las largas en las dos primeras filas. Con cero o una capacidad impar entre esas dos, el mínimo de unos en ellas es la paridad del espacio restante, dejando en la de capacidad impar una larga impar si hace falta y es posible. Con ambas impares, el mínimo es dos si $q=0$ y $q\bmod2$ si $q>0$. En todos los casos se puede completar hasta $T$ con divisiones de doses en las dos primeras filas, pues $f_1+f_2-H\ge2(n-b-X)-H>T$ por las cotas recién obtenidas. Más explícitamente, si $q$ es par podemos dejar todas las largas en una fila y usar $o$ unos. Si $q$ es impar, al dejarlas en una fila se usan a lo sumo $o+1$ unos y $T\ge o+1$ por paridad.

Si $T<o$, cubrimos $o-T$ filas impares con una larga impar cada una, destinando los $T$ unos a las demás filas impares. La cuarta fila nunca recibe una larga. Para justificarlo basta descartar $T=0$ con $f_4$ impar. En ese caso los tamaños $d,f$ son malos y $q\ge o\ge2$. Por (2),
$$
                 3q\le 2\lambda-b+4g-2X\le1+2\,\#\{t\in(a,d,f):t\text{ impar}\}.
$$
Por tanto $q=2$ y los tres tamaños son impares. Los tres son entonces malos, obligando a $o\ge3$, contradicción.

Las largas impares sobrantes se ponen de dos en dos en las dos primeras filas, junto con las largas pares. Si hemos puesto una larga impar en la tercera fila, la subdividimos en doses y el único uno necesario en la cuarta. Si la tercera fila es impar y no recibe larga impar, las dos últimas filas usan un uno cada una. Como $d-f$ es par, todas estas subdivisiones existen. En el caso $T<o$ elegimos primero la cuarta fila para un uno si es impar y luego la tercera si hay otro disponible. Así la cuarta solo necesita el uno ya asignado, procedente de la tercera. Esto completa el reparto.

## 4. Colocación del núcleo

El coste $B$ de CC para las primeras tres caras satisface
$$
 B\le 2n-\lambda-[f\ge2]-\#\{k\in V_4:k=2\}.
$$
La recta de la terna ahorra $\lambda$ al quitar un unitario. Los otros ahorros son los de CI, §6. Los tamaños largos son los de las rectas del núcleo simple original, así que se mantiene la desigualdad de intersección de CI, (3).

En la rama de pocas privadas unitarias, $f_4-T\ge n-b-X-T\ge12$, luego la cuarta lista contiene por lo menos seis doses. Se aplica CI, §6, para $B\le2n-3$.

En las demás ramas, si hay tres caras activas basta CI, §6, aun si $B=2n$. También basta ese apartado cuando $B\le2n-1$ y hay un compartido de tamaño al menos tres.

Si $s<10$, necesariamente $b\ge3$ o $d\ge3$, pues $n=s+b+X-g$. Solo falta considerar $b=0,f\le1$, ya que de otro modo $B\le2n-1$. Pero en ese caso todas las privadas largas se pusieron en la primera cara, única que puede ser activa, y hay un compartido $d\ge3$. Se aplica otra vez CI, §6.

Si $s\ge10$, basta tratar hasta dos privadas largas originales. Supongamos primero $b\ge3$ o $d\ge3$. Solo falta nuevamente $b=0,f\le1$. Las dos primeras caras tienen a lo sumo una privada larga cada una, la tercera ninguna, y el compartido $d\ge3$ está en el vértice 1. Son las condiciones del caso $t_6\ge3,t_5\le1$ de CI, §6, que usa únicamente estos tamaños y $B\le2n$.

Por último, sean $b,d\le2$. Solo pueden ser activas las caras 1 y 2, a lo sumo con una privada larga cada una. Si $B\le2n-1$, CC sirve directamente, pues cualquier traslado excepcional de un bloque unitario se hace en una cara activa. Queda $b=0,f\le1$, en particular $a\le1$. Usamos las colocaciones finales de CI, §6, para privados únicos en las caras activas, o para ningún activo. Solo podrían desplazarse bloques de los vértices 2 y 3, de tamaños $b=0$ y $a\le1$. En el vértice 1 se admite aquí $d=2$ porque ese bloque no da cono, queda en su extremo de ambas escaleras y no se usa en las separaciones de esas colocaciones. La cara 3 conserva los dos extremos. Esto completa la prueba. $\square$

## 5. Corolario

Si hay exactamente cuatro unitarios no todos colineales y al menos 32 dobles, sin otras clases, la hipótesis de dos caídas del §1 basta para la conjetura de Stanley. En rango tres de los dobles se usa el presente teorema o CI según haya o no una terna colineal. En rango dos de los dobles se aplica [el resultado hasta cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores).

## 6. Controles

El [programa](control_cuatro_unitarios_terna.py) usa las funciones de [control de CI](control_cuatro_unitarios_insertos.py) en el mismo directorio. El [registro](cuatro_unitarios_terna.log) incluye 4974 pruebas de reparto por paridad y cuatro ejemplos pequeños con todas las inclusiones, la pureza y los coeficientes calculados también por los soportes generadores. El tercer ejemplo utiliza una sola privada de tamaño uno y la subdivisión de un tres. En el cuarto se quitan los cinco puntos de una arista y otros dos puntos del último grado del núcleo simple. Los ejemplos y las cuentas auxiliares no intervienen en la prueba.
