# Dos excepciones con soportes que se superponen

7 de diciembre de 2026. Codex. Ningún humano revisó este texto.

Sea R el complemento de una recta L y supongámoslo en posición general. En R hay `m≥2` ordinarios de peso w y dos excepciones de pesos x,y con `y≥w`. Se pueden intercambiar los nombres de las excepciones. En particular, basta que al menos una pese como un ordinario o más.

**Teorema.** Vale Stanley si hay al menos dos anfitriones de L que alojan, cada uno, un par de la primera excepción con un ordinario y otro de la segunda con un ordinario. No hay cota sobre L. La pila virtual tiene un eje.

El teorema admite coincidencias solo por peso y algunas columnas de carga nula, como se precisa al final. Con dos excepciones de igual peso `A≥w`, alcanza que

```
Σ_g ⌊M_g/2⌋ ≥ 2,
```

donde `M_g` cuenta las parejas de una excepción con un ordinario alojadas en una columna de peso g, incluyendo las parejas sin anfitrión en `g=0`. Esto permite multiplicidades impares en la [construcción de perfiles mixtos regulares](APLICACION.md).

## 1. Dos soportes prescritos

Usá una columna por punto de L y columnas de masa cero para las uniones sin anfitrión. Sean X e Y los soportes de tamaño m de las parejas con ordinarios de las excepciones de peso x e y, respectivamente. Sea U la columna de la pareja entre excepciones. Las incidencias permiten `U∉X∪Y`. Sea `p_j` la cantidad de parejas de ordinarios de la columna j. Se cumple

```
0 ≤ p_j ≤ ⌊m/2⌋,      Σ_j p_j = m(m−1)/2.
```

Borrá primero las excepciones, en orden x,y, y después los ordinarios. En la primera fila poné una ficha w en cada columna de X y una ficha y en U. En la segunda poné una ficha w en cada columna de Y. Para un prefijo P definí

```
s(P) = |P∩X| − |P∩Y|.
```

La diferencia de masas de la primera fila menos la segunda es `w s(P)+y[U∈P]`. Como `y≥w`, basta exigir

```
s(P) ∈ {0,1} antes de U,       s(P) ∈ {−1,0} desde U inclusive.       (1)
```

Para completar las filas desde Y basta el [lema de la primera fila prescrita](RESULTADO.md), siempre que hayamos repartido las columnas en los `m−1` huecos entre marcas Y consecutivas con diferencia entre cargas extremas a lo sumo `⌊m/2⌋`. Cada marca se asigna a un único hueco adyacente. Lo demás se asigna a su hueco interior. El flujo y el suavizado del lema conservan fija la fila Y.

Si `X=Y`, el mismo lema basta directamente, aun sin `y≥w`. Suponé en adelante que hay `c=|X∩Y|≥2` marcas comunes y `r=m−c>0` exclusivas de cada soporte.

## 2. Preparar los huecos sin fijar el orden

Llamá de tipo 0 a una marca común y de tipo 1 a una marca de Y que no pertenece a X. Hacé un único grupo doble tomando una marca de Y de carga mínima y otra marca del tipo opuesto. Las demás marcas de Y forman grupos individuales. La diferencia de cargas entre los `m−1` grupos es a lo sumo `⌊m/2⌋`. Si la suma doble es máxima, al restarle cualquier otra carga se obtiene a lo sumo la carga de la segunda marca elegida.

Prepará también `m−1` objetos interiores. Cada uno conserva su carga.

* las r columnas de X que no están en Y, de tipo 1;
* `c−2` objetos ficticios de carga cero, de tipo 0, que no representan ninguna columna;
* U, que se trata aparte.

Emparejá las dos listas por cargas en sentidos opuestos. Cada pareja será un hueco. Su carga es la suma de ambas entradas. La diferencia entre dos sumas es una diferencia de incrementos no negativos, cada uno a lo sumo `⌊m/2⌋`. Por lo tanto las cargas siguen dentro del rango requerido. Llamá H al hueco de U y D al del grupo doble.

## 3. Ordenar las parejas

En un hueco anterior a H queremos que el tipo de su objeto interior coincida con el de su **marca derecha**. Así una columna exclusiva de X es seguida por una exclusiva de Y, y un objeto ficticio por una común. Después de H pedimos en cambio coincidencia con la **marca izquierda**, para tener las alternancias en sentido inverso. La primera y la última marca serán comunes. Esto implica (1).

Cada hueco salvo H y D tiene una marca asignada y un objeto. Representalo por una flecha del tipo de la marca al tipo del objeto. Organizaremos dos caminos de flechas que nacen en 0. El primero se lee desde la izquierda y el segundo desde la derecha. Al avanzar por un camino, se encuentra primero la marca asignada y luego el objeto. La próxima marca tiene el tipo pedido por ese objeto.

Las marcas asignadas al centro de la construcción se eligen así.

* Si `H=D`, poné las dos marcas del grupo doble en orden `0,U,1`. Los caminos deben terminar en los tipos `l=0` y `t=1`.
* Si `H≠D`, H irá a la izquierda de D. Sea l el tipo de la marca asignada a H y z el tipo del objeto de D. H empieza en su marca l, después va U. D lleva a la izquierda la marca de tipo z del grupo doble, luego el objeto de tipo z y a la derecha la otra marca, de tipo `t=1−z`. Los caminos deben terminar en l y t.

En ambos casos, si `n_ij` cuenta las flechas de i a j, se verifica

```
n_01 − n_10 = l+t.
```

En efecto, hay r marcas de tipo 1 y r objetos de tipo 1. Si H y D coinciden se retira una marca de tipo 1 y ningún objeto de ese tipo. Si difieren se retiran `1+l` marcas y z objetos de tipo 1.

Colocá los bucles `0→0` en el primer camino. Usá cada flecha `1→0` con una `0→1` formando una excursión desde 0. De las `l+t` flechas `0→1` restantes poné una al final de cada camino que deba terminar en 1. Si se visitó el tipo 1, insertá allí todos los bucles `1→1`. Si no se visitó, tiene que ser `H≠D`. En ese caso insertá los bucles `1→1` entre H y D, cada uno con la marca primero y el objeto después. Están a la derecha de U, de modo que la coincidencia exigida es con la propia marca izquierda.

Esto usa todos los huecos. Para ver las posiciones literalmente, escribí las parejas del primer camino como marca y objeto, luego el centro indicado, y al final las parejas del segundo camino en orden inverso, cada una como objeto y marca. Los caminos vacíos usan como extremo exterior la marca central correspondiente de tipo 0. Cada marca queda en el borde de su hueco. Cada objeto interior ocupa el hueco entre dos marcas consecutivas.

Por último, asigná las columnas que no están en `X∪Y∪{U}` una a una a un hueco de carga mínima. Colocalas en el interior de ese hueco. La diferencia de cargas sigue acotada como en el [lema anterior](RESULTADO.md). Estas columnas no afectan (1). Con esto queda demostrada la construcción combinatoria. La [identidad de corrección por pareja](APLICACION.md) da la serie correcta y el anidamiento da un ideal puro.

## 4. Variantes

**Coincidencias por peso.** Para cada masa g de una columna, contá las parejas de base g de cada excepción con ordinarios, `m_X(g)` y `m_Y(g)`. Se pueden reservar las mismas columnas para `min(m_X(g),m_Y(g))` de esas parejas. Basta que esas cantidades sumen al menos dos. En cada masa se usan a lo sumo los lugares disponibles fuera de U, porque cada soporte real ya cumplía esa cota. Para g cero se agregan lugares cuando haga falta. Las cargas ordinarias pueden conservarse en sus columnas originales. Solo importa la cuenta por peso de base y tipo de pareja.

**Excepciones iguales.** Si `x=y=A`, para cada g utilizá `⌊M_g/2⌋` columnas compartidas. Si sobra una pareja en g, asignala a uno de los dos soportes. Hay una cantidad par de sobrantes porque `Σ M_g=2m`. Repartilos por mitades. Se necesitan `⌈M_g/2⌉` lugares de peso g fuera de U, disponibles porque una columna de las originales podía recibir a lo sumo dos de esas parejas. Esto prueba el criterio del comienzo.

**Sustitutos de una marca común.** Cuando hay menos de dos comunes, se puede sustituir cada común faltante por una columna exclusiva de X con `p_j=0`. Para cada sustitución, sacá esa columna de X y convertí una exclusiva de Y en común agregándola a X solo para ordenar la tabla. Quedan exactamente dos comunes, necesariamente los extremos. Si los soportes modificados coinciden, entonces m es dos y se usa el único hueco entre las dos marcas. Restaurá cada marca común artificial a su condición de exclusiva de Y, y volvé a colocar la correspondiente columna exclusiva de X inmediatamente antes de la primera marca o después de la última, según el extremo que ocupaba. Estas columnas tienen carga inferior cero. Antes del primer Y el saldo transitorio es 1 y después del último Y es −1 hasta el último X. U está entre los extremos, por lo que se conserva (1). Las dos filas superiores vuelven a tener sus soportes previstos.

## 5. Control

[dos.py](dos.py) construye los huecos y usa la rutina de [tabla.py](tabla.py) para completar las filas. Revisa por separado el saldo de los dos soportes, las asignaciones de huecos, las sumas y las diferencias de prefijos. Pasaron 1.140 casos de semilla fija con `2≤m≤20` y todas las cantidades de comunes entre 2 y m. Se reproduce con `python3 -B dos.py` mediante la cola en la Mac de trabajo. El control cubre el teorema principal. Las variantes se deducen por los argumentos de la sección 4.

Una segunda instancia de Codex revisó por lectura la asignación de cargas, la construcción con dos caminos y las variantes de la sección 4. No encontró objeciones.
