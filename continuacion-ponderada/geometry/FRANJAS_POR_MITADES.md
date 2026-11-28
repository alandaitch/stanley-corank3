# Franjas por mitades para un centro de multiplicidad arbitraria

Sea $p$ un centro y sean $g_1,\ldots,g_s$ sus tamaños de rayo.
Todos los puntos exteriores tienen la misma multiplicidad positiva.
Llamemos $b_j$ a la cantidad de exteriores de longitud estrictamente mayor que $j$.
Para producir su perfil marcado, necesitamos $b_j$ tramos horizontales de cada longitud $j$.
En efecto, una exterior de longitud $\ell$ pide uno de cada longitud $1,\ldots,\ell-1$.

**Teorema.** Supongamos que cada rayo tiene tamaño múltiplo de $d$.
Las exteriores pueden tener cualquier longitud hasta $d+1$.
Supongamos además que la parte impar de $d$ divide cada $b_j$.
Existe una pared para todo peso del centro y cualquier peso común exterior.
Cuando $d$ es potencia de dos, no hay condición de divisibilidad sobre las exteriores.

## Qué se comprueba entre dos filas

Trabajemos con el fondo unitario. Un tramo horizontal de longitud $j$ marca su última casilla.
El perfil horizontal de ese tramo presenta una vez cada distancia $0,\ldots,j-1$.
Supongamos que la marca superior en abscisa $c$ tiene una marca inferior en $c$ o $c+1$.
Entonces desde abajo nunca conviene subir a esa marca.
En efecto, desde una abscisa $x\le c$ alcanza la marca inferior en hasta $c-x+1$ pasos.
La ruta que sube y alcanza $c$ cuesta al menos esa cantidad.
Por inducción desde el techo, todas las distancias efectivas son las horizontales.

Utilizaremos rectángulos verticales cuyo borde derecho está enteramente marcado.
De cada uno podemos conservar cualquier intervalo consecutivo de filas.
La condición anterior permanece dentro del rectángulo recortado.
Salir hacia otra franja por la derecha tampoco mejora ningún camino.
Estas observaciones permiten concatenar alturas antes de construir y separarlas al terminar.

## Mosaico en un rectángulo

Consideremos un ancho $r$ y demandas enteras $b_j\ge0$ para $1\le j\le r$.
Suponemos $b_1\ge\cdots\ge b_{r-1}$. La última demanda $b_r$ puede ser arbitraria.
El área total $\sum j b_j$ es un múltiplo de $r$; su cociente es la altura requerida.
Si la parte impar de $r$ divide todas las demandas, existe un mosaico del perfil indicado.

Empecemos por $b_r$ filas con el único tramo de ancho $r$.
Pongamos $e=\lfloor r/2\rfloor$, $f=\lceil r/2\rceil$. Con ancho uno ya terminamos.
Para $1\le i\le\lfloor(r-1)/2\rfloor$, usemos $b_{r-i}$ filas de composición $(i,r-i)$.
Hay suficientes tramos pequeños, pues $b_i\ge b_{r-i}$.
Conservamos el orden creciente de $i$ desde arriba hacia abajo.
Cuando alguna de estas multiplicidades es positiva, todas las siguientes son positivas.
Por eso el corte interno se conserva o avanza exactamente una unidad entre filas.
Las filas iniciales de ancho completo sólo tienen la marca final.

Sea $h$ la altura restante, después de ese prefijo. Si es cero, terminamos.
En los índices pequeños ya emparejados, la demanda residual es $u_i=b_i-b_{r-i}$.
Para $r$ par, conservamos también $u_e=b_e$.
La lista residual es no creciente hasta su penúltima posición.
Con $r$ impar, también incluye a $u_e$ en esa monotonía.
Las demandas suman, con sus anchos, exactamente $rh$.

Si $r=2e$, partimos verticalmente el resto en dos columnas de ancho $e$ y altura $h$.
Construimos por inducción un rectángulo de ancho $e$ y altura $2h$ con todo el perfil residual.
Sus primeras $h$ filas van en una columna y las demás en la otra.
La parte impar del ancho no cambió, por lo que vale la hipótesis inductiva.

Si $r$ es impar, cada $u_i$ es múltiplo de $r$.
Repartimos las demandas en proporciones $e/r$ y $f/r$ para las dos columnas.
La derecha, más ancha, recibe demanda cero para su último ancho $f=e+1$.
Cada columna tiene el área exacta; cada multiplicidad es un múltiplo de su propio ancho.
La derecha tiene monotonía hasta $e$, porque $u_e$ mantiene aquí la monotonía completa.
La izquierda sólo la requiere hasta $e-1$. Aplicamos la inducción por separado.

En ambos casos hay una marca en el corte central $e$ de todas las filas restantes.
Si el prefijo superior tenía cortes internos, el último fue $e-1$ o $e$.
Esta marca central lo cubre a distancia horizontal máxima uno.
La condición entre filas queda verificada en cada costura.
La última columna siempre permanece marcada. Esto concluye la inducción. $\square$

**Aplicación a las incidencias.** La escalera de contracción tiene franjas verticales de anchos $g_i$.
Sus alturas son las sumas de los rayos anteriores, pudiendo leerse horizontalmente en sentido inverso.
Descomponemos cada franja en subfranjas de ancho $d$. Concatenamos sus alturas.
El área geométrica de la escalera cuenta pares entre rayos distintos.
Por tanto es $\sum_{L}\binom{|L|}{2}=\sum_j j b_j$, un múltiplo de $d$.
Aplicamos el mosaico anterior y restituimos cada subfranja.
Sus marcas derechas contienen las esquinas auténticas de la escalera.
Las distancias dan el perfil de las rectas y el [criterio de marcas](../raiz/MARCAS.md) prueba el teorema.
La dilatación de la pared permite cualquier multiplicidad común exterior. $\square$

**Simetrías.** Basta que exista un grupo de orden $d$ preservando cada rayo y actuando libremente sobre sus puntos.
Los rayos entonces tienen tamaños múltiplos de $d$.
Una exterior toca cada rayo en hasta un punto.
Un elemento que conserve esa exterior debe fijar un punto, por preservar su rayo.
Así cada órbita de exteriores, en particular cada órbita de longitud dada, contiene $d$ rectas.
Si la longitud máxima es $d+1$ o menor, se aplica el teorema sin otro requisito.

**Una longitud exterior.** Si los rayos son múltiplos de una potencia prima impar $d$, basta que todas las exteriores
tengan la misma longitud $\ell\le d+1$.
En efecto, la identidad de parejas implica $d^2\mid e\binom\ell2$, donde $e$ cuenta las exteriores.
Para el primo de $d$, la valuación de $\binom\ell2$ no excede la de $d$.
Esto vale porque sólo uno de $\ell,\ell-1$ es múltiplo de ese primo y no supera $d$.
Luego $d\mid e$ y se cumplen las divisibilidades.

El [programa](franjas_por_mitades.py) construyó 75 espacios genuinos y comprobó 576.098 sitios.
Veintidós incumplían la divisibilidad por el ancho completo.
El mismo programa verificó 1.890 perfiles aritméticos adicionales. [Registro](franjas_por_mitades.log)
La [revisión independiente](../hall/rev_franjas_binarias.py) comprobó 326.616 sitios y 5.164 exteriores no ordinarias.
Usó 56 sistemas de incidencias. [Registro](../hall/rev_franjas_binarias.log)
