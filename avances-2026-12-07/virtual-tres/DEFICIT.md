# Tres excepciones iguales y hasta m anfitriones con dos o tres mixtas

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** Sea N simple de rango tres con una recta L y sin ternas colineales entre los puntos exteriores. Tres exteriores pesan A y los otros m pesan B. Si a lo sumo m puntos de L alojan dos o más parejas AB cada uno, el vector h del dual de la expansión ponderada es una O-sucesión pura. No se pide relación entre A y B ni cota sobre los pesos de L.

Usamos la notación de [TRES](TRES.md). El número de parejas AB en un punto de L es su tipo t. Su carga p cuenta las parejas BB. Escribimos U, V, W para los números de puntos de tipos 1, 2, 3 y `d=m−W`. La hipótesis es `V≤d`. Si `m≤2` se aplica [GENERAL](../virtual-extension/GENERAL.md) intercambiando los grupos. Para `U+V≤d` basta [UNA, §2](UNA.md), que no compara A con B. Suponemos `m≥3` y `U+V>d`.

## 1. Listas y extremos

Conservá todos los puntos de tipos 0, 2 y 3. Si `V<d`, conservá además un punto de tipo 1 de carga máxima entre los de ese tipo, como primer extremo h. Si `V=d`, elegí como h un punto de carga máxima entre **todos** los de tipos 2 y 3. Marcá cada punto mixto conservado y completá las m marcas con columnas nulas. Elegí como segundo extremo h′ una marca de carga máxima entre las restantes, eventualmente nula. Sean b y b′ sus cargas, g y g′ sus pesos.

Los puntos quitados son de tipo 1. Formá las listas de [TRES, §1](TRES.md). Si todos tienen pareja AA, usá una sola lista por carga creciente. En otro caso, en la primera van los que no tienen pareja AA y luego los que tienen AA y carga al menos igual a la máxima de los anteriores. En la segunda van los demás. Cada tramo se ordena por carga creciente de afuera hacia adentro. Escribí P y Q para las cargas máximas de las listas. Si falta la segunda usá `Q=0` y no pidas nada a su pared. Con dos listas no vacías se tiene `P>Q≥0`.

Si `b≥P`, para una lista sirven la financiación y la apertura de [UNA, §§1 a 3](UNA.md). Para dos listas sirven [TRES, §§2 y 3](TRES.md). En efecto, esas secciones solo requieren de la elección de los extremos que `b≥P`, que `b′≤⌊(m−2)/2⌋` y que las otras marcas tengan carga a lo sumo b′. Esto vale también si h es de tipo 3. Para cualquier relación entre A y B se termina con la sección 4 de este texto.

En adelante `b<P`. Por la elección de h esto exige `V=d`. Las m marcas son ahora puntos reales de tipos 2 y 3, y se cumple

```
b′ ≤ b ≤ P−1,       1 ≤ P ≤ ⌊(m−1)/2⌋,       0 ≤ Q ≤ P−1.
```

## 2. Reparto del déficit

Escribí `n=m−1`, `K=⌊m/2⌋`, `T=m(m−1)/2`. Para los lados 1 y 2 usá respectivamente `Pᵢ=P,Q`, `bᵢ=b,b′` y `gᵢ=g,g′`. Sea S el número de parejas BB sin anfitrión tras quitar las listas. Se tiene `S≥P+Q`. Las cargas provisionales en los extremos son

```
qᵢ = bᵢ               si gᵢ ≥ B,
qᵢ = max(bᵢ,2Pᵢ)     si gᵢ < B.
```

Una segunda pared ausente da `q₂=b′`. En todos los casos `q₁≤2P` y `q₂≤2(P−1)`. Subir de la carga verdadera a la provisional exige `aᵢ=qᵢ−bᵢ` parejas sueltas. Sea `D=max(0,a₁+a₂−S)`.

Si `D=0`, probá la tabla con esas cargas y una columna nula de carga uno por cada pareja suelta sobrante. Los extremos satisfacen `q₁≤n`, `q₂≤n−1`. Si hay al menos n columnas positivas, aplica [EXTREMOS](EXTREMOS.md). Si falla el soporte, ambos extremos superan K, m es par, no sobra ninguna pareja suelta y existe un punto de tipo 0 con carga positiva. Es el argumento de [TRES, §2, falta de soporte](TRES.md). Solo usa la suma T, las cotas de los dos extremos y que las otras marcas positivas tienen carga a lo sumo `K−1`. En este caso modificaremos únicamente el lado 1, con `D₁=D₂=0` y `Sᵢ=aᵢ`. Se tiene `a₁>0`. Esta contingencia es imposible con una sola lista, pues entonces `q₂=b′≤K`.

Si `D>0`, repartilo en enteros no negativos de modo que

```
D₁+D₂=D,       Dᵢ ≤ max(0,aᵢ−Pᵢ).
```

Es posible porque `S≥P+Q`. Reservá `Sᵢ=aᵢ−Dᵢ` parejas sueltas para el lado i. Así `S₁+S₂=S`. En cada lado con déficit positivo se tiene

```
gᵢ<B,       qᵢ=2Pᵢ,       bᵢ+Dᵢ≤Pᵢ,       Sᵢ≥Pᵢ≥1.
```

Solo modificaremos los lados con déficit positivo.

### Carga disponible en tipo 0

Para `D>0`, la carga total R de tipo 0 satisface

```
R ≥ T − q₁ − q₂ − (m−2)b′ + D,
```

pues `b+b′+S=q₁+q₂−D` y las otras `m−2` marcas tienen carga a lo sumo b′. Con un solo lado deficitario usá `q₁≤2P`, `q₂≤2(P−1)` y `b′≤P−1`. Resulta

```
R−D ≥ T−(m+2)P+m ≥ 1     para m=2K+1,
                   ≥ K+2  para m=2K.
```

Esto incluye la segunda lista vacía. Si ambos lados tienen déficit, vale además `b′≤Q−1≤P−2`. Se gana `m−2` en la cota anterior, así que `R−D≥2K` para m impar y `R−D≥3K` para m par.

## 3. Agrupar los donantes

Elegí un lado j de los que hay que modificar. Si solo falla el soporte, es el lado 1. Al lado j asignale objetivo de carga donada `Dⱼ+1`. Si hay otro lado i por modificar, su objetivo será `Dᵢ`. Procesá primero j. En cada lado usá solo puntos de tipo 0 de carga positiva aún disponibles.

* Si hay uno de peso `c≥B`, agrupá únicamente ese punto con el extremo. Sea r su carga. Fijá `qᵢ*=bᵢ+r` y devolvé las `Sᵢ` parejas reservadas a columnas nulas individuales. Este donante mantiene una clase de ancho al menos B aun cuando se agoten sus fichas. Por eso no necesita alcanzar el objetivo de carga.
* En otro caso sumá donantes de peso menor que B hasta alcanzar por primera vez el objetivo. Si C es la suma obtenida, usá `qᵢ*=max(2Pᵢ,bᵢ+C)`. Consumí `max(0,2Pᵢ−bᵢ−C)` de las `Sᵢ` parejas reservadas y devolvé las restantes a columnas nulas individuales.

En estas reglas el subíndice i representa el lado que se está procesando. Para un solo lado hay carga suficiente por la sección 2, incluso cuando solo falló el soporte. Para dos lados, el primero consume a lo sumo `Dⱼ+K` porque cada donante aporta a lo sumo K. Queda carga al menos `Dᵢ` para el segundo. Los dos grupos son disjuntos.

Con donantes livianos se tiene `Dᵢ≤C≤Dᵢ+K`. El gasto nunca supera `Sᵢ`, ya que en un lado modificado `2Pᵢ−bᵢ=Sᵢ+Dᵢ`. En j sobra al menos una pareja, tanto con donantes livianos como con uno pesado. En efecto, `Sⱼ≥1` y en la alternativa liviana se exigió `C≥Dⱼ+1`.

Para cada lado modificado se cumple `qᵢ*≤Pᵢ+K`, pues `bᵢ+Dᵢ≤Pᵢ` y `Pᵢ≤K`. Esto también vale al corregir solo el soporte, porque entonces se modificó el primero y `b<P`. En un lado sin modificar mantené el valor original. Se obtiene en ambas paridades

```
q₁* ≤ P+K ≤ m−1,       q₂* ≤ max(b′,Q+K) ≤ m−2.
```

En particular la suma es a lo sumo `2n−1`. Retirá de la tabla agregada las columnas donadas. Su carga se contó en los extremos. Las demás cargas siguen acotadas por K y el total sigue siendo T.

Hay al menos n columnas positivas. De lo contrario con un solo extremo superior a K se tendría `T≤n+(m−3)K<T`. Con ambos superiores a K y m impar se tendría `T≤2n−1+(m−4)K=T−1`. Con m par se cuenta también la columna nula unitaria que sobró en j. Hay al menos tres columnas positivas, de modo que el supuesto de soporte insuficiente da `m≥5`, y resultaría `T≤2n−1+1+(m−5)K=T−2`. Aplica [EXTREMOS](EXTREMOS.md).

Desplegá cada bloque desde su extremo hacia adentro, como en [TRES, §3](TRES.md). Para un donante pesado, las filas ordinarias empiezan por `c+B,gᵢ` durante r filas, por `c,gᵢ+B` durante las `bᵢ` siguientes y luego por `c,gᵢ`. Con donantes livianos cada ficha activa ocupa el primer lugar con su base, o va sola si está en préstamo. Al desactivar se pone primero la mayor base. Los cortes internos tienen los testigos de aquella sección y los bordes de ambos bloques los de la tabla agregada. A la derecha se usan las listas reflejadas, también en las aperturas. Las dos modificaciones son independientes porque preservan las masas de los bloques de cada fila.

## 4. Una pareja AA libre en cada borde necesario

Esta parte vale también si `b≥P`. Las paredes de tipo 1 comienzan por `A,A,A+B` o por `2A,A+B` según no haya o haya pareja AA. En cada lista los cortes solo se pierden al ir hacia adentro. Frente a la base, la única petición que podía requerir `A≤B` era la primera altura A cuando la pared interna empieza por `2A`.

Por cada lado con ese comienzo, el punto interno quitado libera una pareja AA. Reservá para ella una columna nula independiente de carga BB cero, sin marca, por fuera del extremo correspondiente. Si hacen falta los dos lados, se liberaron dos parejas distintas. Mover estas columnas no altera la tabla de B, ya que todas sus entradas son cero.

Tras desplegar los donantes, numerá las tres posiciones AA en su nuevo orden. Asignales las filas 1, 2, 1. Cada borde elegido recibe así una ficha A en la primera fila y desaparece en las siguientes. Se conservan las fusiones AB por sufijos de [UNA, §2](UNA.md). En efecto, una posición AA real que también sea mixta es de tipo 1, de modo que solo se fusiona con B en la tercera fila. En un corte interior de una apertura se mide la diferencia de fichas A antes de la base si la apertura es `B,c` y después si es `c,B`. En ambos casos la diferencia es cero o A.

La altura A queda cubierta con exceso A en los bordes elegidos y con exceso cero en los demás. En `2A` hay corte exacto. En `3A` sirve `3A+B`, pues las columnas adicionales de los bordes ya desaparecieron y las marcas extremas están fusionadas. En `3A+sB` faltan solo los índices pares desde 2 hasta `2Pᵢ` del lado correspondiente. Para ellos se usa el siguiente índice con exceso B, permitido por las cargas o por el peso del extremo.

Las cuentas de parejas de cada tipo son las de [APLICACION](../virtual-extension/APLICACION.md). El pegado de una o dos listas por [CW″](../../avances-2026-12-05/cubrimiento/RESULTADO.md) concluye como en [TRES, §4](TRES.md), incluida la convención de filas vacías si solo queda h en la recta. ∎
