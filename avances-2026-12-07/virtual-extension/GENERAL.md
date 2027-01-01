# Stanley con dos pesos exteriores excepcionales, sin cota en la recta

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** Sea N simple de rango tres con una recta L. Supongamos que R, el conjunto de los puntos exteriores a L, está en posición general. Si todos salvo a lo sumo dos exteriores tienen el mismo peso, el vector h del dual de la expansión ponderada es una O-sucesión pura. Son arbitrarios el número de puntos, los pesos enteros positivos de L y los dos pesos excepcionales.

Se usan una base virtual y una lista de paredes por otro eje. El resultado es sobre Stanley. La base no necesita reproducir las contracciones de la geometría original. Para la [prueba anterior de tres ejes](../dos-pesos/RESULTADO.md) hacía falta una cota inferior sobre el peso de cada anfitrión.

## 1. Elección de las paredes

Con hasta dos exteriores ya hay [una pila de un eje](../iguales/RESULTADO.md). Para el resto escribí `R={X,Y}∪T`, con pesos x,y en X,Y y m puntos de peso w en T. Llamaremos mixtas a las parejas XO e YO con O en T. Un anfitrión es un punto de L sobre alguna secante exterior. La carga de un anfitrión es su cantidad de parejas de T. Las parejas alojadas en cada punto de L son disjuntas.

Si no hay anfitriones mixtos, usá [la tabla prescrita](RESULTADO.md) con m lugares nulos como marcas. Las filas de X e Y tienen las mismas m fichas w sin anfitrión, y la de X lleva además y en el lugar de XY. Al pasar de una a otra, la diferencia de cortes es cero o y. Las filas posteriores se completan como en [la aplicación algebraica](APLICACION.md). El argumento vale para x e y distintos: basta contar por separado los dos tipos de parejas mixtas.

Si hay un anfitrión mixto de peso al menos w, ya se probó el resultado en [PELADO](PELADO.md). En lo que sigue, todos los mixtos pesan menos que w. Elegí un anfitrión mixto h de **carga máxima** entre los mixtos. Elegí los nombres para que h aloje una pareja de Y con T. Escribí g para su peso y b para su carga.

Quitá de L la lista Z de los anfitriones que alojan una pareja de X con T y ninguna de Y con T. Sea P la mayor carga de los puntos quitados, o cero si Z es vacía. Se tiene

```
P ≤ b ≤ ⌊(m−1)/2⌋.
```

Los puntos quitados dejan sin anfitrión al menos P parejas de T. La propuesta es aumentar provisionalmente la carga de la primera columna h a

```
q = max(b, 2P) ≤ m−1.
```

Se usan para ello `q−b≤P` parejas que acaban de quedar sin anfitrión. Las recuperaremos como fichas sueltas en la sección 3. Las demás parejas sin anfitrión usan lugares individuales nulos. La columna de XY, si existe, no es mixta.

## 2. Lema de la primera columna con carga grande

En el [teorema de la primera fila prescrita](RESULTADO.md) se puede imponer que una de las m marcas sea la primera columna y que su carga sea cualquier entero q de cero a `m−1`. Las demás cargas están entre cero y `K=⌊m/2⌋` y la suma sigue siendo `m(m−1)/2`. Como consecuencia, la primera columna estará ocupada exactamente en las primeras q filas inferiores: sus sumas de prefijo no crecen al bajar.

*Prueba.* Para m uno o dos el resultado es inmediato. Si `q≤K`, poné primero la marca distinguida y a continuación la de menor carga entre las restantes. Unilas para calcular la carga del primer hueco. A cada marca posterior le corresponde el hueco inmediatamente anterior. El rango de cargas es a lo sumo K, pues si la suma doble es máxima su exceso sobre cualquier otra carga es a lo sumo q. Asigná las columnas ajenas a las marcas al hueco de carga mínima y aplicá el teorema citado.

Queda `q>K`. Escribí `n=m−1` y `N=n−1=m−2`. El primer hueco recibe la primera marca sola y queda de carga q. Para los N huecos restantes formá un grupo doble con dos de las otras marcas de cargas menores y un grupo individual por cada marca que falta. Distribuí las columnas no marcadas sobre los N grupos, una a una al de carga mínima, empezando por todas las de carga K. La diferencia entre máximo y mínimo no supera K. La suma de las N cargas regulares es `n(n+1)/2−q`, de modo que su media está entre `(N+1)/2` y `m/2`.

**Ajuste para m par.** Sean l y M el mínimo y el máximo regulares. Si `M−l=K` y `l>0`, emparejá tantos grupos individuales de carga M con individuales de carga l como sea posible, excluyendo el grupo doble. Pasá una unidad de cada alto al bajo correspondiente. El rango baja o uno de los dos extremos queda en un solo grupo. En efecto, cada pareja deja de alcanzar ambos extremos porque `K≥2`.

El ajuste se puede realizar con las columnas. Como la media es a lo sumo K, se tiene `l<K` cuando el rango es K. Un grupo individual alto terminó en `l+K` al recibir una columna de carga K desde el mínimo l. Un salto menor no habría alcanzado ese valor, pues los mínimos intermedios son a lo sumo l. Como las columnas de carga K llegaron primero, la marca de ese grupo tenía carga l: una adición anterior de K ya la habría llevado por encima de l.

Poné a continuación del primer hueco el grupo doble y después los grupos individuales, con cada par ajustado en orden alto, bajo. Al desplegar los grupos en la lista de marcas, los individuales tienen su marca en el extremo derecho de su hueco. Así la marca del alto toca también el hueco bajo. Asignale `l−1` usos en el alto y un uso en el bajo. Tras construir la matriz binaria de huecos, elegí primero una fila del bajo para esa unidad y luego `l−1` filas distintas de la elegida en el alto. Hay suficientes, pues el alto tiene `l+K−1` usos. Los pares son disjuntos. El resto de las columnas usa cada una un único hueco y se reparte dentro de él como en el lema original. Los símbolos alto y bajo se refieren aquí a las cargas anteriores al ajuste.

**Cortes de flujo.** Para realizar la matriz con filas de tamaños `n,n−1,…,1`, basta que cualquier selección de t huecos tenga suma a lo sumo `t(2n−t+1)/2`. Usamos el [argumento por cortes del flujo](RESULTADO.md). Volvé a llamar l y M a los extremos regulares después del posible ajuste.

Si la selección no contiene q y viola la cota, `2M≥2n−t+2`. Como `2(M−l)≤m=n+1`, resulta `2l≥n−t+1`. También `2q≥n−t+1`. Los `n−t` huecos restantes suman al menos `(n−t)(n−t+1)/2`, contradicción con la suma total.

Si la selección contiene q, el complemento consta de z huecos regulares. Hay que probar que suman al menos `z(z+1)/2`. Es inmediato para `z=0,N`, por la cota de la media. Si fallara para `0<z<N`, tendríamos `2l≤z`. Los otros `N−z` regulares sumarían más que `(N−z)(N+z+1)/2`, luego `2M≥N+z+2=m+z`. Por el rango, solo es posible con m par, `2l=z`, `M−l=K`. Entonces `z≥2` y `N−z≥2`, ambos pares. La media de los z sería menor que `l+1/2`, y la de los otros mayor que `M−1/2`. Harían falta al menos dos mínimos y dos máximos. El ajuste lo excluye. Esto prueba las cotas.

Cada fila usa a lo sumo una vez cada hueco y ninguna marca partida se repite en una fila. Todas las marcas se usan en huecos adyacentes a su posición. Siguen valiendo los intervalos de prefijos de [§3 del lema original](RESULTADO.md). Su suavizado conserva la primera fila y las cargas de columna y da el entrelazado. ∎

## 3. Devolver las parejas sin anfitrión

En la base tras quitar Z, borrá primero X, después Y y después T. Construí la tabla desde la fila Y con las m marcas de sus parejas mixtas. Usá la carga q en h y la asignación de la sección 1. El lema anterior da el orden de las columnas, empezando por h. Para anteponer X se aplica exactamente el refinamiento de [PELADO, §2](PELADO.md): donde Y tiene pareja y X no, la clase de peso `w+g_j` se abre como `w,g_j`. Se añade la ficha y en el lugar de XY. La primera clase sigue pesando al menos w en las dos filas.

En las primeras q filas de pivotes ordinarios, la primera clase pesa `g+w`. En cualesquiera `q−b` de esas filas abrila en `w,g`. Todos los cortes anteriores a la modificación se conservan. El único pedido agregado es w. La fila precedente empieza por w o por `g+w`, y `g<w`. Cubre el nuevo pedido con ventana w. Esto incluye el salto desde Y.

Se restituyeron exactamente `q−b` parejas de base cero y quedaron b parejas ordinarias en h. Las otras cargas no cambiaron. La [corrección por pareja](APLICACION.md) da la función de Hilbert de la base. Si solo queda un punto de L se aplica la convención justificada en [PELADO, §2](PELADO.md) para una fila vacía.

## 4. Pegar las paredes

En Z usá el orden por carga creciente y las filas de [PELADO, §1](PELADO.md). La pared interna empieza por la pareja de X con un ordinario, sigue Y, después las P parejas ordinarias y luego los sueltos. El total exterior es corte propio porque queda h. La proyección de la base que se debe cubrir usa la primera clase de cada fila como ventana.

Para `C=x` y `C=x+y` basta una ventana w. Para `C=x+y+jw`, con `1≤j≤m`, faltan exactamente los índices

```
j = 2,4,…,2P.
```

En ellos se usa el índice siguiente, con exceso w. Todos esos índices caen entre las primeras q filas ordinarias, cuyo extremo pesa al menos w incluso después de las aperturas. Los demás cortes coinciden. W1 pega la pared y después toda la lista, porque adentro de ella solo se pierden cortes. Si Z era vacía ya bastaba la base. Esto concluye la demostración. ∎
