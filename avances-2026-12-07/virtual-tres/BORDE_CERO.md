# Dos paredes cuando V=d y b₂≥b₁

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

Con la notación de [UNA](UNA.md), sean `A≤B`, `V=d` y `b₂≥b₁`. Si hay puntos de tipo 1 con y sin pareja AA, se pueden retirar por dos ejes y aplicar [EXTREMOS](EXTREMOS.md). La prueba admite que las máximas cargas de las dos paredes sean iguales.

## Preparación

Para `m≤2` vale [GENERAL](../virtual-extension/GENERAL.md). Si falta una de las dos familias de tipo 1, ya vale UNA. Supongamos `m≥3` y que ambas familias son no vacías. Conservá todos los puntos de tipo 2 y 3, exactamente m anfitriones mixtos, y todos los de tipo 0. Quitá las dos familias de tipo 1, cada una en su propio eje y ordenada por carga creciente. Sean `P≥Q` sus máximas cargas y `F` el número de parejas BB que pasan a estar sin anfitrión o ya lo estaban. Se tiene `F≥P+Q`.

Elegí h₁ de carga b máxima entre las marcas conservadas y h₂ de segunda carga máxima b′. Así `b≥P`. Sean `K=⌊m/2⌋`, `n=m−1` y `T=m(m−1)/2`. Como `P,Q≤b₂`, se tiene `P,Q≤⌊(m−2)/2⌋`. Para el lado P, fijá `q₁=max(b,2P)≤m−2`. Usa `D₁=q₁−b≤P` parejas libres. Quedan `F′=F−D₁≥Q`. Para el otro lado, la primera opción es `q₂=max(b′,2Q)≤m−2`. Su déficit de parejas libres es `D=max(0,q₂−b′−F′)≤max(0,Q−b′)`.

Si h₂ pesa al menos B, usá directamente `q₂=b′` sin absorber donantes. El soporte alcanza: en par `q₁+q₂≤3K−3`, por debajo de `3K`, y en impar basta la cota `q₁,q₂≤m−2`. La masa de h₂ da la ventana B aunque la ficha falte. En adelante podemos suponer que h₂ pesa menos que B.

## Reserva y soporte de la tabla

Si `D>0`, la carga BB en los anfitriones conservados de tipo 0 alcanza para sumar al menos `D+1`. En efecto, los anfitriones mixtos conservados tienen carga total a lo sumo `b+(m−1)b′` y `F≤2P+2Q−b−b′−1`. Como `P,Q≤K−1` y `b′≤Q−1≤K−2`, queda al menos K+1 de carga de tipo 0 si m es par y al menos 2K+3 si es impar. Estas cotas exceden `D≤Q−b′`.

Si `D=0`, probá primero la tabla con las cargas iniciales. Solo hay que modificarla si faltan columnas positivas. Esto puede ocurrir únicamente para m par, pues `q₁,q₂≤m−2` y las otras columnas tienen carga a lo sumo K. Además, ambos extremos deben tener carga positiva y suma al menos `3K`, por la cota `T≤q₁+q₂+(m−4)K`. En particular `q₂>K≥b′`. No quedó ninguna pareja libre sin usar: si quedara una, su columna de carga uno daría `T≤q₁+q₂+1+(m−5)K<T`. Hay una carga positiva en tipo 0, pues si todas las regulares positivas fueran mixtas tendrían carga a lo sumo `K−1` y darían `T≤q₁+q₂+(m−4)(K−1)<T`.

En los dos casos con modificación, absorbemos en la columna de h₂ un conjunto menor por inclusión de columnas de tipo 0 con carga total r al menos `D+1`. De ser todas pequeñas, `r≤D+K`. Ponemos ahora `q₂′=max(2Q,b′+r)≤m−1`. La desigualdad sigue de `b′+r≤Q+K` si `D>0` y de `b′≤K−1` si `D=0`. Como `q₂−b′>0` y basta usar `max(0,2Q−b′−r)` parejas libres en ese extremo, queda al menos una de ellas en una columna individual de carga uno. Cuando se elige una columna donante de peso al menos B, se puede absorber solo esa columna y usar `q₂′=b′+r≤m−1`. El peso del extremo resuelve la ventana aunque `q₂′<2Q`. También queda una pareja libre, ya que `F′≥Q` y, si se necesita modificar, `q₂−b′>0` implica `Q>0`.

Comprobemos el soporte modificado. Queda `q₁+q₂′≤2n−1`. Si algún extremo tiene carga cero, a lo sumo `m−2` positivas sumarían como máximo `n+(m−3)K<T`. Si ambos son positivos y `m` es impar, `2n−1+(m−4)K<T`. Si ambos son positivos y `m=2K`, la columna libre de carga uno da `q₁+q₂′+1+(m−5)K≤4K−3+1+(m−5)K<T`. Así vale [EXTREMOS](EXTREMOS.md).

## Desplegar una columna absorbida

El lado h₁ usa las aperturas de UNA. En el lado h₂ leemos las clases desde su extremo hacia adentro. Las primeras `q₂′` filas ordinarias tienen una ficha B en el bloque absorbido. Alojá b′ fichas en h₂ y `p_j` en cada anfitrión absorbido j, usando una fila por ficha. Las restantes son fichas libres, con anfitrión nulo. En cada fila activa ubicá primero la clase que recibe B. Las clases ajenas al bloque quedan en su lugar.

Si todas las bases del bloque pesan a lo sumo B, se puede construir su orden de abajo hacia arriba. Ordená las filas inactivas con el futuro primer anfitrión activo al extremo. La primera fila activa que se construye fusiona ese primer anfitrión con B. Si en dos filas activas cambia el anfitrión, la fila inferior empieza con `B+v` y la arriba debe llevar B al anfitrión de base u. Sustituí el tramo `[B+v,M…,u]` por `[B+u,v,M…]`. Los cortes inferiores internos tienen arriba testigo con exceso u, que es a lo sumo B. Los bordes del bloque conservan los cortes de la tabla agregada. Se hace lo mismo para pasar de la primera fila ordinaria a la del tercer A, con h₂ como anfitrión de su ficha B.

Si se absorbió un único anfitrión pesado de base `c≥B`, escribí g para el peso de h₂. Usá primero las r filas `[c+B,g]`, después b′ filas `[c,g+B]` y después `[c,g]`. El tercer A usa `[g+B,c]` cuando `r>0`; cubre `c+B` con el final del bloque y exceso g. El paso a `[c,g+B]` o `[c,g]` tiene un testigo con exceso B para el corte c. Si `r=0`, poné c primero ya en la fila del tercer A. En todo caso la clase extrema pesa al menos B en todas las filas ordinarias. Por reflexión, si el lado h₂ está a la derecha, cada comparación de sufijos con exceso δ induce la comparación de prefijos con exceso `B−δ`.

En las filas A preservá el orden desplegado del tercer A y usá las aperturas por sufijos de UNA. En la marca del extremo derecho abrí como `c,B`, interpretando c como la base de la clase. Las columnas absorbidas son de tipo 0, así que pueden alojar su pareja AA en la posición que les toque en el orden `1,2,1` sin necesitar una apertura mixta. El extremo de cada fila A pesa al menos B. Un extremo del bloque pesado que pertenezca a una columna de tipo 0 puede recibir una ficha A y sigue pesando al menos B.

Cada pared tiene los cortes de [DOS](DOS.md) para su familia de tipo 1. Las ventanas B cubren los primeros tres pivotes y todos los índices ordinarios pares que faltan hasta `2P` o `2Q`. Las cargas de BB, AA y AB se restituyeron por anfitrión, de modo que vale la corrección algebraica de UNA. El pegado usa [CW″](../../avances-2026-12-05/cubrimiento/RESULTADO.md), con dos anfitriones distintos de L en la base. ∎
