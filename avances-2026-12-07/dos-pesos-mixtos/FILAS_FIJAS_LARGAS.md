# Filas fijas con rectas largas y ordinarios en posición general

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado

Fijamos $r,h\ge1$, con $r$ centros distinguidos y $h$ colores de puntos ordinarios, como en [Filas fijas](FILAS_FIJAS.md). Fijamos un orden débil de los pesos enteros positivos de los centros y de los colores. Se admiten empates. Las cantidades de ordinarios son variables.

Sea $N$ simple de rango tres. Suponemos únicamente, sobre las rectas, que **ninguna contiene tres ordinarios**. Las rectas pueden contener cualquier cantidad de centros. El perfil registra los tamaños de los colores y, de cada recta de al menos tres puntos, el conjunto de sus centros y el multiconjunto de colores de sus ordinarios. Se cuentan las multiplicidades de estos tipos. No se incluyen las rectas de dos puntos.

**Teorema.** Para esos parámetros fijos son efectivamente semilineales los siguientes conjuntos de perfiles.

1. Los que provienen de alguna geometría como la indicada.
2. Entre ellos, los que admiten una pila real por dominancia, insertando primero a todos los ordinarios y después a los centros en alguno de los órdenes permitidos.

Se puede fijar cualquier lista de órdenes de los centros o permitirlos todos. Ser efectivamente semilineal significa que se puede producir una unión finita de conjuntos $u+\mathbb N v_1+\cdots+\mathbb N v_k$ con vectores enteros no negativos. Se mantienen las decisiones de [Filas fijas, §1](FILAS_FIJAS.md), incluida la búsqueda de un matroide testigo si falla el criterio. Para cada éxito el vector $h$ del dual de la expansión es una O-sucesión pura en todo el orden débil de pesos.

Para $r$ fijo toda recta mide a lo sumo $r+2$. En particular no se propone aquí un único autómata para todas las cantidades de centros. La restricción de los ordinarios es uniforme de rango $\min(3,n)$ si hay $n$ ordinarios.

## 2. Realizabilidad

Adaptamos el filtro de [Filas fijas, §5](FILAS_FIJAS.md). El intercambio que evita pares repetidos tiene un antecedente en [Decisión rectangular uniforme](../../continuacion-ponderada/local/DECISION_RECTANGULAR_UNIFORME.md). Para los puntos distinguidos véase también [Decisión con masa exterior fija](../../continuacion-ponderada/raiz/DECIDIR_CON_MASA_EXTERIOR_FIJA.md).

Tomamos primero todas las rectas de al menos tres puntos que contienen al menos dos centros. Hay a lo sumo $\binom r2$ de ellas porque cada una gasta un par de centros y esos pares no se repiten. Enumeramos los conjuntos de centros de estas rectas y los cero, uno o dos ordinarios que aporta cada una. Para los ordinarios elegimos por casos sus colores y las coincidencias de nombres entre rectas. Dentro de una misma recta todos son distintos. Se necesitan a lo sumo $2\binom r2$ nombres. Se comprueban las multiplicidades del perfil para estos tipos y se rechaza cualquier repetición de un par de puntos, incluidos los pares de ordinarios.

Estos ordinarios se llaman distinguidos. Se descuentan de sus colores y se rechazan saldos negativos. Si en un color quedan a lo sumo $2r+2$ ordinarios, fijamos por casos su número y distinguimos también a todos ellos. En los demás colores dejamos libres los restantes. Por tanto los libres de un color, si existen, son más de $2r+2$. Los distinguidos son a lo sumo $2\binom r2+h(2r+2)$.

Las únicas rectas pendientes de tamaño al menos tres son ternas de un centro y dos ordinarios. Para cada centro deben formar un emparejamiento de ordinarios. Se enumeran las parejas entre distinguidos y las plazas para un libre de color dado junto a un distinguido. Se excluyen los distinguidos que ya compartían una recta fijada con ese centro. Se prohíbe repetir una pareja de distinguidos entre dos centros o usar una ya gastada en una recta fijada. Se añaden variables para las cantidades de parejas de dos libres por centro y por multiconjunto de colores.

Exigimos las cantidades exactas del perfil y que para cada centro la demanda de libres en cada color no supere la cantidad disponible. Cada pareja de libres del mismo color usa dos plazas. Estos requisitos son lineales y necesarios.

Para ver la suficiencia se realizan los emparejamientos uno a uno. En la fila actual se asignan inyectivamente los libres de cada color a sus plazas y se dejan sueltos los restantes. El grafo de parejas prohibidas entre ordinarios consta de las parejas de las rectas fijadas y las de los emparejamientos anteriores. Su grado máximo es a lo sumo $r$. En efecto, por cada ordinario, cada una de esas parejas usa al menos un centro en una recta incidente y dos de esas rectas no pueden usar el mismo centro junto a dicho ordinario. Cada recta aporta a lo sumo una pareja de ordinarios.

Si una pareja actual $xy$ es prohibida, algún extremo $x$ es libre. Se intercambia con otro libre $x'$ del mismo color, que puede estar suelto. Se excluyen $x,y$, los vecinos prohibidos de $y$ y los puntos cuya pareja actual es un vecino prohibido de $x$. Se excluyen a lo sumo $2+2r$ candidatos. Existe $x'$ y las nuevas aristas, $x'y$ y acaso $xz$ con $z$ la antigua pareja de $x'$, no son prohibidas. Los libres no participan en las rectas fijadas y el intercambio preserva los colores y la disjunción de la fila. El número de violaciones baja estrictamente hasta cero.

Para el rango exigimos al menos tres puntos y que **ninguna recta registrada contenga a todos los puntos**. Esto se expresa por condiciones lineales sobre los tipos con multiplicidad positiva. Se completan como rectas de dos puntos los pares no usados. Cada par tiene un único cierre y éste es propio. Declaramos bases a las ternas no contenidas en una recta. Todo par se prolonga a una base. Para el intercambio de bases, al conservar dos puntos de la primera la segunda base tiene algún punto fuera de su recta. Ese punto no está en la primera base si el elemento retirado no pertenecía a la segunda. Esto da el intercambio. Las rectas de la geometría obtenida son exactamente las prescritas y los pares añadidos. El requisito sobre el rango no puede omitirse al pasar de ternas a rectas largas, incluso con más de tres puntos.

Todo el filtro se expresa con uniones finitas, ecuaciones e inecuaciones lineales y cuantificadores enteros. Por Presburger se obtiene el primer conjunto.

## 3. Cómo leer una recta en varias filas

Fijemos un orden de centros y una recta registrada $L$. Escribimos $C_L$ para el multiconjunto de sus ordinarios por colores y $a_1,\ldots,a_\ell$ para sus centros en el orden elegido. En la fila de $a_j$, la recta aporta el grupo
$$
 C_L\ \cup\ \{a_1,\ldots,a_{j-1}\}.
$$
Si tiene al menos dos letras, este grupo es un bloque obligatorio. Si hay a lo sumo una, no se prescribe ningún bloque no trivial. En cada fila, después de contar los bloques no triviales, se obtienen las sueltas por diferencia con el inventario completo de ordinarios y centros anteriores. Así se cuentan también los casos en que una recta tiene una sola letra presente ante el centro.

Por ejemplo, una recta con centros $a_1,a_2,a_3$ y dos ordinarios de colores $U,V$ da en las tres filas los bloques $UV$, $UVa_1$ y $UVa_1a_2$. No bastaría cobrar una sola vez al llegar el último centro. Las letras de una recta larga actúan juntas en la contracción por cada centro de la recta, restringida a los puntos anteriores.

Estos datos de fila son funciones lineales del perfil para cada orden fijado. Los centros anteriores conservan sus nombres. El alfabeto es finito y los bloques tienen a lo sumo $r+1$ letras. En cualquier geometría que realice el perfil, dos rectas distintas por el mismo centro no comparten ninguna otra letra. Por tanto se pueden asignar los bloques reales a sus lugares por tipo y completar las sueltas. La asignación por fila no altera la condición de dominancia. No se exige conservar un orden interno de los nombres ordinarios entre filas.

## 4. Entrada y decisión

Al llegar el primer centro, cada recta por él tiene a lo sumo dos puntos anteriores. La primera palabra solo lleva sueltas y parejas. Como no hay tres ordinarios colineales, el arranque de [Filas fijas, §4](FILAS_FIJAS.md) sigue sirviendo. Abrimos las parejas y usamos el orden inducido en cada fila de ordinarios, insertándolos por peso no decreciente. Al entrar la última letra ordinaria su peso máximo permite cerrar las parejas por dominancia. Si no hay ordinarios se empieza directamente con la primera fila de centro vacía.

Desde ahí aplicamos el autómata de [Filas fijas, §§2 y 3](FILAS_FIJAS.md) con tamaño máximo de bloque $r+1$. Imponemos los inventarios de §3, tomamos la unión finita de órdenes y cruzamos con el filtro de §2. La construcción da el segundo conjunto efectivo. Las filas son contracciones reales restringidas a los puntos anteriores. El [teorema de la pila](../../RESULTADO.md) permite bloques de cualquier tamaño y da la afirmación sobre el vector $h$. Si una restricción inicial todavía tiene rango menor que tres, sus filas vacías de cortes propios no cambian el certificado. $\square$

[Revisión independiente](REVISION_FILAS_FIJAS_LARGAS.md).
