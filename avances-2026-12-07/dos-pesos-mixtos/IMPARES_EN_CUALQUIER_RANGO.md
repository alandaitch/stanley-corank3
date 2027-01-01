# Lados impares en cualquier rango y ejes de altura mínima

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Use el reparto de [Orígenes y subconjuntos](ORIGENES_Y_SUBCONJUNTOS.md),
§6. Sea $N$ una matroide simple de rango $q\ge1$ con $m$ puntos en $E$.
Ponga $K=\max\{|F|:r(F)<q\}$, el mayor tamaño de un hiperplano.
Cada fila de un reparto es una lista de $q$ subconjuntos no vacíos,
llamados lados, disjuntos dentro de la fila. Recibe los subconjuntos
de su unión que tocan todos sus lados. Se exige que cada conjunto
generador de $N$ sea recibido una vez, y ningún otro se reciba.
No se piden pesos ni una disposición de cajas.

En cada fila escoja un lado arbitrario. Sea $M$ la matriz entera con
$m$ filas y una columna indicadora por cada lado escogido.

**Teorema candidato a mano.**

1. Sobre los racionales y sobre cualquier cuerpo de característica dos,
   el rango mínimo de $M$ al variar las elecciones es $m-K$.
   Se alcanza exactamente cuando hay un hiperplano de tamaño $K$ que
   todos los lados escogidos evitan.
2. Si se ha alcanzado el mínimo, los indicadores escogidos generan
   en enteros un subgrupo de índice impar en el retículo coordenado
   que evita ese hiperplano. Cuando $q=3$ el índice es uno por
   [Elección de un lado](ELECCION_DE_UN_LADO.md).
3. Más generalmente, si el rango módulo dos es $m-d$, se puede
   elegir un conjunto $D$ de $d$ puntos independiente en la
   representación del §3. Para **cada** elección de ese tipo hay
   un conjunto que no genera, que contiene a $D$ y que tiene la
   forma descrita en (3).

El argumento de paridad del §2 fue propuesto por la instancia que
revisó [Elección de un lado](REVISION_ELECCION_DE_UN_LADO.md).
La caracterización del mínimo utiliza además el carácter simple de $N$
en un argumento de intercambio de coordenadas del §3.

## 2. Un conteo por el polinomio de Tutte

Sea $S\subseteq E$. Cuente las filas en que todos los lados tocan a
$S$ en una cantidad impar de puntos. Si $S$ no genera, la cuenta es
cero, pues en una de esas filas cualquier elección de un punto de $S$
en cada lado sería una base. Para $S$ generador la cuenta es
$$
                       T_{N|S}(1,-1)>0.                               \tag{1}
$$

En efecto, restrinja el reparto a $S$, quitando las filas que pierden
algún lado. Evalúe en $-2$ la suma por tamaño sobre los generadores.
Por cada lado de tamaño $a$ en la restricción, la elección de un
subconjunto no vacío da el factor $(-1)^a-1$. Dividiendo por $(-2)^q$
se obtiene la cuenta pedida. La fórmula por subconjuntos del polinomio
de Tutte da precisamente
$$
     T_{N|S}(1,-1)=\sum_{X\subseteq S:\ r(X)=q}(-2)^{|X|-q}.
$$

Damos la prueba de positividad aun sin suponer conocido un reparto.
Para cualquier matroide simple en la que todos los elementos formen
una base, la suma vale uno, incluido el conjunto vacío. En otro caso
elija un elemento que no sea colazo. Separe los subconjuntos según
lo contengan. La suma es la de la eliminación más la de la contracción
porque la eliminación mantiene el rango y la contracción lo baja en uno.
La eliminación es simple y da un valor positivo por inducción sobre
la cantidad de puntos.

La contracción no tiene lazos pero puede tener clases paralelas.
Cada clase de tamaño $a$ que interviene en el soporte aporta
$(-1)^a-1$ antes de dividir por $(-2)^{q-1}$, si $q$ era el rango
antes de contraer. Por tanto se quitan las clases pares y se reduce
cada impar a un representante. Si el rango baja de $q-1$, la
contribución es cero. De lo contrario vale el número positivo de la
matroide simple menor así obtenida. Esto prueba (1).

## 3. El caso de igualdad

Trabaje sobre $\mathbb F_2$. Tome como filas de una matriz $P$ una base
del núcleo izquierdo de $M$. Sus $d$ filas son independientes. Escriba
$c_p\in\mathbb F_2^d$ para su columna en el punto $p$. En particular
$$
            \sum_{p\in A}c_p=0\qquad
                       \text{para cada lado escogido }A.             \tag{2}
$$
Para cualquier forma lineal $\lambda$ sobre $\mathbb F_2^d$, el conjunto
$$
                S_\lambda=\{p:\lambda(c_p)=1\}                       \tag{3}
$$
no genera. En efecto el lado escogido en cada fila del reparto lo
corta en una cantidad par, así que se aplica (1). Tome cualquier
conjunto $D$ de $d$ puntos cuyas columnas en $P$ sean una base. La
forma que vale uno en esa base da un conjunto (3) que contiene $D$.
Esto prueba el punto 3 y $d\le K$.

Suponga $d=K$. Entonces $S_\lambda=D$ para la forma elegida y $D$ es
un hiperplano, pues la clausura no puede aumentar el cardinal. Use
sus columnas como vectores unitarios. Todas las demás columnas tienen
un número par de unos. Para cada $i\in D$, cambie a cero el valor de
la forma solo en la columna básica $i$. El nuevo conjunto (3) contiene
$D\setminus\{i\}$ y, fuera de $D$, exactamente los puntos con un uno
en la coordenada $i$. Como su tamaño no supera $K$, hay a lo sumo un
punto exterior de ese tipo para cada $i$.

Para $p\notin D$ denote por $J_p\subseteq D$ el soporte de su columna.
Estos soportes son por tanto disjuntos dos a dos. Si $i\in J_p$,
el conjunto $(D\setminus\{i\})\cup\{p\}$ no genera por (3).
Como $p$ está fuera del hiperplano $D$, el conjunto $D\setminus\{i\}$
no puede tener rango $q-1$. Así **todo elemento de $J_p$ pertenece
a toda base de la restricción a $D$**.

Por (2), en cada lado escogido un punto $i\in J_p$ ocurre exactamente
cuando ocurre $p$. En efecto, los únicos unos de la fila $i$ de $P$ se
encuentran en $i$ y $p$. Los puntos de $D$ que no pertenecen a ningún
$J_p$ no pueden aparecer en un lado escogido por el mismo argumento
con una sola entrada uno.

Suponga que hay algún $J_p$ no vacío. Tome una base $B$ de la restricción
a $D$ y agregue ese punto $p$. Se obtiene una base de $N$. Un lado
escogido que la toque contiene necesariamente algún $J_x$ completo
no vacío. Esto vale si toca a $B$, por las condiciones de las filas
de $P$, y si contiene a $p$, porque debe contener a $J_p$.
Cada uno de esos conjuntos está contenido en $B$ y tiene por lo menos
dos elementos por la paridad. Entonces ningún lado escogido puede
cortar a la base en un solo punto. Es imposible en la fila que la
recibe, pues reparte los $q$ puntos en $q$ lados no vacíos.

Quedan anuladas todas las columnas exteriores de $P$. Luego (2) impide
usar cualquier elemento de $D$ en los lados escogidos. Se obtiene así
la necesidad cuando $d=K$. Para la suficiencia, si los lados escogidos
evitan un hiperplano de cardinal $K$, el rango es a lo sumo $m-K$.
Se puede hacer tal elección para cualquier hiperplano porque nunca
toca todos los lados de una fila.

El rango sobre cualquier cuerpo de característica dos coincide con el
rango binario por el criterio de menores. Sobre los racionales es al
menos el rango binario porque un menor impar no es cero. Por tanto el
mínimo y la caracterización de igualdad se conservan. Si se alcanza
el mínimo, un menor impar de orden $m-K$ da un subgrupo de índice impar
en el retículo exterior. El subgrupo generado por todas las columnas
contiene a ese subgrupo y su índice también es impar. Esto prueba el
teorema. $\square$

## 4. Ejes de una M-partición

Sea $N$ la simplificación del dual, con los $m$ pesos enteros positivos.
Suponga que la suma de esos pesos solo se representa usándolos todos
una vez. Suponga que se ha obtenido un ideal puro en $q$ variables
con M-partición y con el vector buscado. Se permiten variables que no
se usen en los monomios. Llame altura en un eje al exponente maximal
en ese eje más uno, para cada maximal por separado.

**Corolario.** En cada eje hay al menos $m-K$ alturas distintas.
Si hay exactamente $m-K$, todos los indicadores de altura de ese eje
evitan un mismo hiperplano de cardinal $K$ y los indicadores distintos
restringidos a su exterior forman una matriz cuadrada de determinante
impar.

En efecto se tiene el reparto por lados de Orígenes y subconjuntos,
§6. Los indicadores de altura son los de los conjuntos de puntos cuyas
masas son las alturas. En cada caja la coordenada inferior y la altura
en ese eje son sumas de masas de subconjuntos, posiblemente vacío para
la inferior. Fijando los otros ejes en el origen de la caja, todos los
tramos que la preceden en la fibra se suceden desde cero sin huecos.
Así, por la unicidad de las representaciones de sumas de subconjuntos,
el indicador de una altura es suma de indicadores de lados en ese eje,
y el indicador de un lado es diferencia entre dos de altura, admitiendo
el cero. Elegir ese eje en todas las cajas y aplicar el teorema prueba
la afirmación. Vale también la cota para indicadores restringidos a un
subconjunto de rango $q$, usando sus propios tamaño y máximo de
hiperplano, como en Elección de un lado, §3.

El corolario presupone que se logró una M-partición. El teorema no
impone que una elección que evita un hiperplano se pueda realizar por
cajas disjuntas que formen un ideal.

## 5. Control auxiliar

El [programa](control_impares_en_cualquier_rango.py) forma 27 matroides
binarias simples de rangos de uno a ocho. Construye un reparto en cada
una, separando generadores según contengan el punto elegido. Para la
contracción agrupa las clases paralelas antes de recursar y las repone
en cada lado. Comprueba la cobertura y la cuenta de impares en 7574
subconjuntos.

Para el rango binario prueba una selección por cada hiperplano de
cardinal máximo. Son 89 selecciones. Recorre además todas las opciones
cuando hay a lo sumo 100 000 por reparto y toma muestras en los demás
casos. En total esos dos recorridos dan 21 246 y 1800 selecciones,
respectivamente. El [registro](impares_en_cualquier_rango.log) se
reproduce con Python 3.12 y las aserciones activas. El control no es
parte de la prueba.
