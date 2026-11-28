# Ocho pesos independientes sobre un fondo unitario arbitrario

**Teorema.** En una geometría simple de rango tres, elijamos hasta ocho puntos excepcionales.
Cada uno recibe un peso entero positivo arbitrario. Los demás tienen peso uno.
Cada recta que toca un excepcional contiene a lo sumo tres clases.
Las rectas que sólo contienen puntos comunes tienen longitud arbitraria.
Entonces el vector $h$ del dual ponderado es una O-sucesión pura.
También podemos multiplicar simultáneamente todos los pesos por un mismo entero positivo.

Podemos incluir en el fondo los puntos excepcionales que pesen uno.
En adelante todos los excepcionales pesan al menos dos.
Si hay hasta seis, basta el [teorema de los dos grupos extremos](DOS_GRUPOS_EXTREMOS.md).

## Reducir por las triples excepcionales

Formemos el sistema de triples contenidas enteramente en el conjunto excepcional $E$.
Un punto es bajo cuando pertenece a lo sumo a dos de esas triples.
Cada par excepcional pertenece a una sola recta, luego a lo sumo a una triple de $E$.

Para siete puntos, si existe uno bajo, lo elegimos último.
Insertamos los seis restantes por peso creciente.
En cada uno de esos seis pasos había hasta cinco excepcionales anteriores.
La fila final tiene hasta dos grupos con dos excepcionales.
El teorema de los extremos da el certificado.
Si no hay bajos, cada punto pertenece a tres triples.
Las siete triples cubren todos los pares; es un sistema Steiner sobre siete puntos.

Para ocho puntos el grado máximo sigue siendo tres.
Cada punto de grado tres comparte triple con seis de los otros siete.
Supongamos que hay al menos dos bajos. Fijemos un punto de peso máximo $x$.
Si $x$ es bajo, elijamos otro bajo $y$.
En caso contrario, al menos un bajo $y$ comparte triple con $x$.
En efecto, $x$ sólo tiene un vecino ausente y hay al menos dos candidatos.
Ponemos penúltimo a $x$ y último a $y$. Los primeros seis se insertan por peso creciente.
En esos seis pasos aparecen hasta cinco excepcionales anteriores.
Al llegar a $x$, éste era bajo o perdió una triple que requería a $y$.
En la última fila $y$ es bajo. En todas alcanza el teorema de los extremos.
Los empates se resuelven al elegir el máximo.

Si existe un único bajo, tiene grado cero.
En efecto, la suma de los grados es múltiplo de tres y los otros siete tienen grado tres.
Las triples sobre los siete restantes cubren por tanto todos sus pares.
El último caso tiene ocho vértices de grado tres y se denomina configuración $8_3$.

## Siete puntos que cubren todos sus pares

El conjunto excepcional $A$ de siete puntos admite una pila numérica para todos sus pesos.
Damos una verificación finita independiente de los catálogos originales.
Etiquetemos los puntos por peso creciente.
El [constructor](../hall/rev_fano_fondo.py) genera 30 sistemas etiquetados y guarda sus órdenes de inserción.
El [verificador](fano_y_aislado.py) reconstruye todos los sistemas por cubrimiento exacto de las 21 parejas.
Elige siempre la primera pareja descubierta y prueba todos sus posibles terceros puntos.
Esto agota todas las posibilidades sin presuponer unicidad del plano de Fano.

Para cada sistema comprueba que cada fila agrupa exactamente las clases anteriores según sus rectas.
Cada corte es la suma de los pesos de un subconjunto.
Entre filas consecutivas, para cada corte antiguo $c$ busca uno nuevo $d$ con
$$0\le d-c\le u,$$
siendo $u$ el peso anterior. Los pesos crecientes son sumas de incrementos no negativos.
Por eso basta comprobar las desigualdades en los siete vectores indicadores de sufijos.
Un mismo corte nuevo debe satisfacer los siete controles. El verificador lo exige.
Las 30 pilas cubren todos los pesos, incluidos empates. [Certificados completos](../hall/rev_fano_fondo.log)

Ahora incorporemos el fondo unitario $B$. Para cada centro de $A$ ordenemos primero los grupos de $B$.
Todos son individuales o parejas. Después agreguemos los grupos de la pila sobre $A$.
No hay grupos mezclados: todo par de $A$ ya tiene una triple en $A$.
La masa inicial $|B|$ es fija en estas composiciones. Todos los cortes interiores de $A$ se trasladan igualmente.
Dos filas consecutivas conservan las ventanas de la pila de $A$.
Dentro del primer tramo, un corte antiguo alcanza uno nuevo avanzando hasta una unidad.
Esto vale también al principio de dicho tramo, con saltos de hasta dos.
El final de $B$ es un corte cuando hay puntos anteriores de $A$ y $B$ no está vacío.
Si la primera fila carece de tramo de $A$, sus cortes ya son interiores al tramo de $B$.

Cuando $B$ tiene rango tres, el certificado simple cabe en la primera fila.
Su proyección sólo necesita un corte en una ventana de dos enteros consecutivos.
Cuando el rango es menor, esperamos al primer prefijo de rango tres.
La clase que aumenta el rango da el prisma de su intervalo por la escalera de las clases anteriores.
Los siguientes pasos usan las ventanas recién demostradas.
Para $B$ vacío utilizamos directamente las filas certificadas de siete puntos.

## El octavo punto aislado

Sea $p$ el punto excepcional de grado cero en $E$, con peso $a$.
Utilicemos otra vez las pilas anteriores sobre $A=E\setminus\{p\}$.
Formemos un primer bloque fijo de puntos $Q=B\cup\{p\}$. Su masa es $T=|B|+a$.
Como todo par de $A$ determina una triple interna, los grupos de $Q$ y $A$ siguen separados.
En cada fila de $A$ coloquemos primero el grupo de $p$, de masa $a$ o $a+1$.
Añadamos los otros grupos de $Q$, de tamaño uno o dos, y después los grupos prescritos de $A$.

Si $Q$ tiene rango tres, construimos su certificado apilando la clase $p$.
En su contracción los grupos unitarios tienen tamaños uno o dos.
Cuando $B$ tiene rango tres, cualquier certificado simple cabe en esa escalera.
Cuando tiene rango dos, usamos directamente el prisma correspondiente.
Elegimos como eje $Z$ uno de los dos de esa escalera, cuyas anchuras llegan hasta $|B|-1$.
Al comenzar la primera fila de $A$, cada caja $(X,Y,Z)$ pide un corte en $[X,T-Z]$.
El extremo superior alcanza $a+1$, suficiente incluso para el grupo de $p$ más grande.
Cuando $X$ supera ese primer corte, los saltos de hasta dos garantizan un corte interior.
En efecto, la ventana contiene al menos dos enteros y está entre uno y $T-1$.
Si $Q$ tiene rango menor, iniciamos en el primer prefijo de rango tres mediante el prisma anterior.

Para el resto, los cortes internos del bloque $Q$ alcanzan uno nuevo avanzando hasta una unidad.
En efecto, su primer corte mide $a$ o $a+1$ y todos los saltos internos siguientes miden hasta dos.
El extremo $T$ está disponible desde la segunda fila.
Un antiguo corte menor que el nuevo primero es al menos $a$.
Los cortes propios del tramo de $A$ satisfacen sus ventanas certificadas, trasladadas por $T$.
Así se completa el apilamiento y la identidad [por contracción y eliminación](MARCAS.md) verifica su polinomio.

El [control completo](fano_y_aislado.py) reconstruyó 120 espacios y 9.851.527 monomios sumados sobre los prefijos.
Incluyó fondos de cero, uno y dos puntos. [Registro](fano_y_aislado.log)
Una [tercera implementación](../geometry/rev_fano_aislado.py) comprobó 420 espacios genuinos.
Incluyó 151 arranques de rango bajo. [Registro independiente](../geometry/rev_fano_aislado.log)

## Los ocho vértices de grado tres

Los pares que no comparten triple forman un emparejamiento perfecto.
Sólo esos pares permiten triples con una unidad del fondo.
La [demostración para la configuración regular](../hall/OCHO_REGULARES_Y_FONDO.md) incorpora esas unidades en los cortes.
Cada composición usa primero los grupos excepcionales y después las unidades restantes.
El cálculo cubre los 840 sistemas etiquetados y las 16 máscaras de pares mixtos.
Dos verificadores independientes comprobaron las 13.440 firmas y 215.040 ventanas simbólicas.
[Revisión por cubrimientos](../geometry/rev_ocho_regular.py) · [Revisión de las transiciones](../local/rev_ocho_contaminado.py)

Los casos anteriores agotan los sistemas de hasta ocho excepcionales. $\square$
