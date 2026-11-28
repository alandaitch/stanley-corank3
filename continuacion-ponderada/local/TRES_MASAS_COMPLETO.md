# Tres masas exteriores alrededor de tres centros independientes

**Teorema.** Fijemos tres centros independientes y un conjunto exterior uniforme.
Cada recta larga agrupa un centro y exactamente dos puntos exteriores.
Los centros admiten pesos positivos arbitrarios e independientes.
Los pesos exteriores pueden elegirse en cualquier conjunto de tres enteros positivos.
La cantidad de exteriores es arbitraria. El vector del dual admite un ideal monomial puro.

Usamos las paredes del [certificado cúbico](../raiz/PAREDES_PONDERADAS.md).
La pared horizontal corresponde a un emparejamiento $A$.
Las verticales corresponden a $B,C$.
Un exterior impar puede completarse con una única clase formal de peso cero.
Completemos después cada color con parejas artificiales. Esto añade restricciones a sus cortes.
Tras la prueba se restablecen los cortes originales y se retira la clase nula.

Designemos dos clases mayores por $M,N$ y una siguiente por $f$.
La pared horizontal sólo requiere que $M,N$ estén en grupos separados de $A$.
Las [ventanas de la pila](../raiz/PILA_DE_TRES_PAREDES.md) permiten permutar sus extremos.
Cada pared usa solamente la lista de masas de sus parejas.
Por eso pueden relabelarse por separado las clases de igual peso en las tres listas.
La pila se construye sobre el uniforme. Sus clases iguales también son intercambiables.
Así, podemos elegir sus identidades en la horizontal después de resolver las dos verticales.

Si $M,N$ están emparejados en todas las completaciones elegidas, se aplica la reducción centrada.
Ambas clases sólo pueden tener su posible pareja verdadera entre sí.
Se borran y luego se agregan libremente o sobre la recta de su pareja y un centro.
La [prueba de la pila](../raiz/PILA_DE_TRES_PAREDES.md) verifica esas dos reinserciones.
La propiedad de tener a lo sumo tres masas exteriores se hereda.
El pequeño caso inicial se obtiene con el producto de los centros.
Así podemos elegir $A$ con partes separadas. Si hay al menos tres máximos, siempre hay partes separadas.

## Dividir los ciclos por coincidencias de masa

Las aristas de $B,C$ alternan sobre una familia de ciclos pares, incluyendo aristas dobles.
Si un ciclo repite una masa en dos posiciones de igual paridad, cortémoslo en esas posiciones.
Obtenemos dos ciclos pares con los segmentos interiores originales.
Las dos aristas que se cierran de nuevo tienen el mismo color.
Sólo intercambian sus extremos de masa igual. Sus pesos de pareja se conservan.
Ningún otro grupo cambia. Repitamos: la cantidad de ciclos crece en cada paso.
Al terminar, cada ciclo contiene a lo sumo dos ocurrencias de cada masa.
Si hay tres masas positivas, contiene a lo sumo seis clases incluso con el punto nulo.
En efecto, la cuenta provisional da siete cuando incluye al nulo; la longitud es par.
Este procedimiento sólo reorganiza los números que definen las paredes.

Un ciclo libre de ambas guardas puede recorrerse en su totalidad desde cualquier clase.
La cadena impar crece por ambos extremos, incorporando primero su vecino de menor peso.
Los cortes de ambos colores son la cadena y su vecino en el color respectivo.
Al incorporar el último sitio, los prefijos y ambos cortes alcanzan la misma masa.
Así, cada ciclo libre puede preceder a otro certificado, trasladando todas sus comparaciones.
La [prueba de los barridos](CICLO_CON_GUARDAS.md) también permite otras ubicaciones de estos ciclos.

## Dos criterios sin límite sobre la cantidad de masas

Si al menos tres clases alcanzan el máximo, la pila funciona para cualquier resto exterior.
Cuando todos esos máximos están en un ciclo, dos ocupan posiciones de igual paridad.
Elijámoslos como guardas. La tercera clase máxima puede ser el inicio indicado.
Sirve el teorema de distancia par, incluida su inserción de componentes libres.
Si los máximos aparecen en más de un ciclo, elijamos guardas en ciclos distintos.
Es posible dejar un tercer máximo en el ciclo de $N$ o en un ciclo libre.
En efecto, si sólo hay dos ciclos con máximos, usemos como $N$ alguno del ciclo repetido.
Con tres ciclos puede elegirse cada clase en uno diferente.
Sirve entonces el teorema correspondiente a guardas separadas.

Si el máximo $M$ es único y hay al menos cuatro clases submáximas, también basta.
Dividamos primero los ciclos por coincidencias de masa como arriba.
A lo sumo dos submáximos quedan en el ciclo de $M$.
Tomemos $N,f$ entre los restantes. El inicio está fuera del ciclo de $M$.
Se aplica otra vez el teorema de guardas separadas.
En la horizontal se puede asignar $N$ fuera del grupo de $M$.

## Quitar dos clases de la menor masa

Sea $b$ el peso exterior positivo mínimo. Llamemos $h$ a la cantidad de exteriores mayores.
Si quedan más clases $b$ que otras clases, ambos colores tienen una pareja $bb$.
Para esta cuenta, el punto formal nulo cuenta entre las otras clases.
Podemos suprimir una pareja $bb$ de cada pared y dos clases $b$ de la lista puntual.
Las parejas pueden corresponder a distintas identidades reales.
Sólo se han suprimido los mismos números de las dos paredes de un núcleo uniforme.

**Levantamiento.** Sea $P$ el peso de un prefijo puntual par anterior.
Los cortes $G$ de ambos colores cumplen $P\le G\le P-a+g$.
Aquí $a$ es el último peso de esa pareja y $g$ el margen del color.
Elijamos una pareja cuyo $a\ge b$.
Agreguemos los dos nuevos $b$ a continuación y una pareja $bb$ a cada pared.
El corte nuevo $G+2b$ domina $P+2b$.
También vale $G+2b\le P+b+g$, pues $a\ge b$.
Así se cubren las dos ventanas nuevas. Todo nivel posterior recibe el mismo traslado $2b$.
El argumento puede repetirse en la pareja que acaba de agregarse.
La existencia de dos grupos consecutivos preserva todos los órdenes de cada pared.

Si $h\le5$ y el total par completado supera doce, la mayoría exigida siempre existe.
En efecto, a lo sumo seis clases tienen masa distinta de $b$, contando la formal.
Podemos reducir hasta doce. Para doce se aplica el [control de todos los pares](rev_pila_doce.cpp).
Su prefijo comienza en $f$ y reserva $M,N$. Si quedan empates, se eligen las identidades apropiadas.
Entre las parejas puntuales del núcleo de doce, al menos una evita el único peso cero.
Si hay menos de tres clases por encima de $b$, conservemos los máximos designados al suprimir copias.
Las identidades con peso $b$ pueden relabelarse libremente, dejando copias para $f,M,N$.
Cuando el total inicial ya es menor, se aplica directamente el teorema de hasta doce.

Si no hay punto formal, el mismo argumento cubre $h\le6$.
En efecto, por encima de doce clases hay mayoría estricta de $b$.
Con punto formal, el único caso adicional hasta $h=6$ es
$$6\text{ mayores independientes},\quad7\text{ clases }b,\quad1\text{ clase nula}.$$
Las seis mayores y la nula determinan los grupos, salvo permutación de los siete $b$.
Cada pareja especial puede usarse o corresponder a dos parejas especial-$b$.
Cada especial no emparejada con otra consume un $b$, y los restantes forman parejas $bb$.
Existen 232 particiones por pared y 27.028 parejas no orientadas.
Una [verificación independiente de las identidades](fondo_constante.cpp) comprueba ambas orientaciones por dominancia.
En cada nivel enumera la pareja puntual siguiente y una arista aún disponible de cada color.
El prefijo de tamaño par debe ser dominado por ambos cortes.
Cada corte debe ser dominado por el prefijo impar y su guarda.
Esta comprobación exacta da cero pares pendientes.
Así, seis pesos superiores al mínimo también se admiten para todo tamaño exterior.
Esta extensión fronteriza no interviene en la prueba del teorema de tres masas.

## Terminación con tres masas

Si hay al menos tres máximos, usamos el primer criterio de ciclos.
Si el máximo es único y hay cuatro submáximos, usamos el segundo.
Con máximo único y hasta tres submáximos, quedan a lo sumo cuatro clases sobre el mínimo.
Se aplica la supresión de parejas $bb$.

Supongamos finalmente que el máximo ocurre dos veces.
Con hasta dos medianos, otra vez bastan las parejas $bb$.
Con al menos tres medianos, dividamos los ciclos por repeticiones de igual paridad.
Si los máximos quedan separados, intercambiemos sus nombres cuando haga falta.
Así un mediano $f$ queda fuera del ciclo de $M$.
Las guardas separadas resuelven la pila.
Si los máximos quedan juntos, su ciclo contiene a lo sumo dos medianos.
Elijamos $f$ en otro ciclo. Eliminemos primero todos los ciclos libres empezando por $f$.
La masa total de este prefijo coincide con ambos cortes finales de los ciclos libres.
Sólo queda el ciclo de $M,N$, con a lo sumo seis puntos.
La [prueba finita de la pila](../raiz/PILA_DE_TRES_PAREDES.md) resuelve ambos emparejamientos verticales allí.
Su primer punto local puede elegirse por su propia masa.
La pared horizontal ya quedó resuelta por la primera fila global en $f$.
Si el ciclo residual sólo contiene las guardas, no se necesita otro piso.
El corte completo de los ciclos libres es entonces propio en ambas paredes globales.

El pegado cúbico entrega la afirmación. $\square$

[Prueba numérica por incidencias](tres_masas_completo.py) · [Auditoría independiente](../geometry/rev_tres_masas.py)

[Control con incidencias reales](tres_masas_completo.py) · [Registro](tres_masas_completo.log)
