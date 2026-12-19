# Tres excepciones iguales con dos cadenas

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Proposición.** En la notación de [UNA](UNA.md), si `A≤B` y `d−V≥2`, vale Stanley sin restricciones adicionales. En particular se pueden alojar parejas AA y AB en un mismo punto de L.

Para `m≤2` ya basta [GENERAL](../virtual-extension/GENERAL.md). Supongamos `m≥3`. Conservá todos los puntos de tipos 0, 2 y 3. Dividí el tipo 1 en dos familias, F con pareja AA y E sin pareja AA. Hay a lo sumo tres puntos en F. Si alguna familia es vacía aplica UNA. En cada familia i elegí un punto de carga máxima `bᵢ` para conservarlo como extremo. El resto de esa familia forma una lista en orden de carga creciente. Su carga máxima es `Pᵢ`, o cero si está vacía. Hay a lo sumo `W+V+2≤m` columnas mixtas conservadas.

## Cargas y soporte

Prepará los dos extremos con cargas provisionales

```
qᵢ = max(bᵢ,2Pᵢ).
```

En cada familia hay suficientes parejas BB liberadas porque `qᵢ−bᵢ≤Pᵢ`. Las parejas BB libres restantes usan columnas nulas individuales. Escribí `n=m−1` y `K=⌊m/2⌋`. Cada `qᵢ≤n` por `2p+1≤m` en el tipo 1. Las otras cargas son a lo sumo K y la suma es `T=m(m−1)/2`.

Para un extremo de peso al menos B se puede usar b directamente, pues ya tiene la ventana B requerida. Las comprobaciones que siguen se hacen para los q de la fórmula. Reemplazar uno de ellos por b no aumenta la suma de extremos ni disminuye el soporte, pues se devuelve cada uso liberado a una columna nula propia y `qᵢ>0` implica `bᵢ>0`.

**Si la suma de extremos excede `2n−1`.** Ambos deben ser n. Esto solo ocurre si m es impar y `P_F=P_E=K`. Hay dos puntos de F de carga K. Conservá uno de ellos y también el único de F de carga menor si existe. Así todos los puntos E seguidos de los F restantes forman una sola lista de carga creciente, sin transición de pareja AA a dos sueltos. El extremo conservado de carga K cubre la carga máxima de la lista. Se aplica el argumento de una cadena de UNA con esta elección.

**Si hay menos de n columnas positivas.** Si algún extremo fuera cero, las otras `m−2` columnas positivas como máximo sumarían a lo sumo `n+(m−3)K<T`. Luego ambos son positivos. Hay a lo sumo `m−4` columnas positivas fuera de los extremos. Por tanto

```
T ≤ q_F + q_E + (m−4)K.
```

Con m impar el lado derecho es a lo sumo `2n−1+(m−4)K=T−1`, imposible. Con `m=2K` resulta `q_F+q_E≥3K`. Como `qᵢ≤2K−2`, ambas cargas superan K, ambas valen `2Pᵢ` y `K≥4`. Si sobrara una sola pareja BB sin anfitrión en una columna individual ajena a los extremos, tendríamos

```
T ≤ 4K−4 + 1 + (m−5)K = T−3,
```

imposible. Por lo tanto se consumieron todas las parejas liberadas. En cada lista se liberaron al menos `Pᵢ` y se usaron `2Pᵢ−bᵢ≤Pᵢ`. La igualdad obliga a `bᵢ=Pᵢ` y a que la lista tenga un único punto de carga positiva. Cada familia original tiene exactamente dos puntos positivos, ambos de su carga máxima.

Si `b_F≥b_E`, conservá un máximo de F y el único punto de carga cero de F si existe. Si `b_E>b_F`, conservá los dos positivos de E. En cualquiera de los dos casos los E restantes seguidos de los F restantes forman una sola lista creciente. El máximo entre los conservados cubre la carga máxima de la lista y se aplica UNA como antes.

## Las dos paredes

Fuera de esas alternativas, se cumplen todas las hipótesis de [EXTREMOS](EXTREMOS.md). Usá las marcas y la pila por sufijos de UNA, con el extremo de F primero y el de E último. En el extremo derecho abrí como `c,B` en vez de `B,c`, incluyendo con c cualquier ficha A. El corte de la apertura se compara después de contar la ficha A en esa columna y antes de B. Por eso sigue teniendo diferencia cero o A entre filas A. La última fila A fusiona ambas marcas.

Los extremos inflados tienen peso menor que B. Devolvé los usos provisionales a fichas libres abriendo la clase extrema de la manera indicada, en tantas filas ordinarias ocupadas como sea necesario. La verificación de UNA se aplica a la izquierda y por reflexión a la derecha. En efecto, un testigo de exceso δ en una ventana B pasa a tener exceso `B−δ` al tomar cortes complementarios. Las aperturas conservan los cortes viejos, por lo que se pueden hacer en ambos extremos a la vez.

Cada lista tiene cortes anidados. En la lista F se usa siempre el comienzo `2A,A+B` y en la lista E se usa siempre `A,A,A+B`. En cada lado la ventana B alcanza para los tres pivotes A y para los índices ordinarios `2,4,…,2Pᵢ`, únicos que faltan en la pared correspondiente. La base conserva al menos dos puntos de L. Por [CW″, §3](../../avances-2026-12-05/cubrimiento/RESULTADO.md) se pegan las dos listas, una por eje. Su prueba usa de la base solo el ideal y las proyecciones de sus losas, disponibles también en la pila virtual. ∎
