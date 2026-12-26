# Un solo predecesor aun con rectas largas

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado

En [Testigos entre los predecesores](DOS_PREDECESORES.md), en adelante DP, **basta un predecesor sin cota superior también con rectas de longitud arbitraria**. Se conserva la salida por un bloque máximo.

En detalle, sea $N$ simple de rango tres con pesos enteros positivos. Ordenamos los puntos por peso no decreciente, desempatando a elección. En cada terna colineal de pesos $x\le y\le z$, denotemos por $p$ el último de sus puntos y por $v$ el peso del punto inmediatamente anterior a $p$ en el orden de **todo el sistema**. Con $L=100C$ de [Testigo intermedio](TESTIGO_INTERMEDIO.md) basta que en cada terna se cumpla
$$
 Lx\le y
 \qquad\text{o bien}\qquad
 L^2x\le z\ \text{ y }\ Lx\le v .                                \tag{1}
$$
Se obtiene el vector $h$ del dual de la expansión como una O-sucesión pura, con una pila de rayos reales que inserta al final el último punto del orden dado y expone en su palabra un bloque de masa máxima.

Por ejemplo, la condición única $L^2x\le v$ en toda terna también basta. Una terna $(1,1,L^2)$ puede aprovechar un solo punto anterior de peso $L^2$, aunque ambos estén por debajo del último global. Esto no lo cubre la regla de dos predecesores de DP para ese orden.

## 2. Conservar al primero en Cociente acotado

Para la prueba de DP basta que [Cociente acotado](COCIENTE_ACOTADO.md), en adelante CA, produzca la salida por un bloque máximo conservando el primer centro del orden por peso. No necesitamos preservar el segundo. Para la rama con dos auxiliares ya lo da [Salida máxima de CA](SALIDA_MAXIMA_CA.md). Para la otra rama usamos [Salida máxima de NF](SALIDA_MAXIMA_NF.md), conservando su notación. Elegimos $g$ que dé un bloque máximo de la palabra final. Si $g$ no es el primero de los no libres o solo hay un no libre, el orden de esa prueba sirve.

Queda el caso en que hay $m\ge2$ centros no libres y **el primero** por peso, $g$, da un bloque máximo de la palabra final. Entonces todos los pesos individuales de los no libres están entre $w(g)$ y $w(g)+K$, donde $K$ es la masa máxima de grupo de la base en CA. Por tanto podemos usar directamente [Masa media por centro](MEDIA_POR_CENTRO.md), en adelante MC. En sus unidades se tiene $\sigma\le1$ y $b\ge C_R\ge112$. Esto cubre su hipótesis $b\ge28\sigma+84$. Insertamos por el orden original de pesos hasta el libre final, incluido el desempate. Llamaremos $H$ al bloque final de $g$ y $W$ al peso de la letra incorporada en la última transición. Esa letra es distinta de $g$ y es de peso individual máximo.

## 3. Exponer $H$ en MC

Hasta la palabra anterior a la final inclusive usamos MC. Su primera transición admite la entrada débil por el mismo argumento de [Umbral absoluto](UMBRAL_ABSOLUTO.md), §2.

**Si la última fila todavía usa los dos sectores**, la letra que entra queda en la primera posición baja nueva y recibe la reserva anterior. Ponemos $H$ en la primera posición alta nueva, que existe porque $m\ge2$. Para esta única posición cambiamos el objetivo de $2d$ a cero y no reservamos nada en esta última fila. En el mismo extremo de la palabra anterior estaba el primer bloque bajo, de masa al menos $b$, que cubre la zona de $H$ de longitud a lo sumo uno.

Las posiciones siguientes mantienen exactamente los objetivos de MC, §3. Si la primera alta es también la última de su lado, la necesidad de relleno baja. Si hay otra alta, para llegar a ella desde el origen sigue sobrando espacio tras $H$ y la necesidad máxima de relleno hasta el último objetivo no aumenta. La cuenta de MC depende solo de la cota uniforme de cada bloque y del número de posiciones. En MC los centros restantes se asignan libremente y las comparaciones de sus zonas usan solo los índices. No importa qué bloque ocupaba antes la posición de $H$. No se necesita el enlace a una fila posterior.

**Si la última fila usa el régimen de promedios**, leemos en sentido opuesto a la palabra anterior como en MC. Podemos garantizar que el final de la lectura propia anterior es un bloque de centro. Si es la fila de enlace de los dos sectores, termina en el primer centro bajo. Si usa el régimen posterior, termina con el centro que entró cuando éste fue apartado. En otro caso la ordenación de masas centradas de suma cero y sumas parciales no negativas termina con un término negativo o cero, necesariamente con centro porque los ordinarios pesan estrictamente más de cero. Para la fila uno del régimen posterior el centro es el último por construcción.

Apartamos al final en la nueva lectura el bloque de la letra entrante. Su masa es $W+r_{m-1}$, con la notación de MC. No reservamos ordinario inicial. Centramos los demás bloques restando $\lambda=x_{m-1}$ a los de centro. Suman cero tras el centrado, pues su masa es $S_{m-1}-r_{m-1}$. Los términos están entre $-(\lambda-b)$ y $\sigma+1$. Se tiene
$$
 \lambda-b\le\sigma+D/(m-1),\qquad
 D<md+p,\qquad
 (\lambda-b)+\sigma+1<3d-1 .
$$
La última cota es la de MC, §5.

Comenzamos por $H$. Su zona queda protegida por el bloque de centro que acabamos de garantizar al final de la lectura antigua. Si su masa centrada es negativa, ningún otro centro pendiente tiene masa centrada positiva, por la maximalidad de $H$. Añadimos entonces solo ordinarios hasta recuperar una suma no negativa. Hay suficientes porque la suma final es cero. Durante este tramo no aparece otra zona. Al recuperar el signo, el acumulado es a lo sumo uno. Si la masa centrada de $H$ era ya no negativa, es a lo sumo $\sigma+1$.

Desde allí seguimos la regla de MC, tomando un término positivo si el acumulado es menor que $\lambda-b$ y negativo en otro caso, con los ceros libres. Si se agota un signo los términos restantes llevan monótonamente a cero. Así todos los inicios con zona, incluido el del último bloque apartado, están entre $k x_{m-1}$ y $k x_{m-1}+3d-1$ tras $k$ centros. El inicio de $H$ cumple también esa cota. La condición (3) de MC en la fila anterior da las ventanas por MC, §4. No se necesita (3) en la nueva. El bloque $H$ queda expuesto.

## 4. Inducción

Así en la rama de un intervalo vacío se toma siempre el primer superior del orden fijado, tanto si CA requiere auxiliares como si no. La inducción para los inferiores puede recibir como último a ese primer superior, con su palabra de salida de bloque máximo. Sirve para cualquier reserva que solicite el segundo superior.

En la prueba de DP, al pasar a esa restricción no se pierde ningún predecesor. En la rama de cuatro intervalos el primer intervalo aporta un predecesor de peso al menos $Lx$ para cualquier terna del nuevo máximo que use $L^2x\le z$, por la cuenta de DP, §3. El predecesor inmediato pesa al menos tanto. La primera alternativa de (1) es hereditaria y las ternas del segmento inicial conservan sus predecesores. Quedan satisfechas en cada llamado la condición (1) y la salida por un bloque máximo. Se completa la inducción de DP. $\square$

[Revisión independiente](REVISION_PREDECESOR_UNICO.md).

## Control local

El [control reproducible](control_predecesor.py) y su [registro](control_predecesor.log) prueban el último paso del régimen de promedios en 8800 listas sintéticas de dos a doce centros. Los bloques se miden en décimos de la unidad normalizada. La primera letra tiene peso 112 y aporte uno, y las demás tienen aportes y pesos compatibles con su maximalidad en esta fila. En 8684 listas el acumulado tras el bloque inicial es negativo y se recupera solo con ordinarios. En las otras 116 no hace falta esa recuperación. Se comprobaron 14 691 inicios con zona, además del inventario de masa y del máximo expuesto. Son ejemplos de la operación local. La prueba a mano no depende de ellos.
