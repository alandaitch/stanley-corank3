# Orden simultáneo de las palabras y recortes con letras indivisibles

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Criterio

Use [Sumideros del tablero](SUMIDERO_TABLERO.md), §4.
Fije un orden de los puntos y árboles binarios de intervalos en las rectas.
Cada pieza $R$ representa un producto $P\times Q$ de parejas.
Reserve la palabra de $p$ para los bloques $Q$ con $p\in P$.
La palabra de $q$ del otro lado ordena los bloques $P$ con $q\in Q$.
Antes de esos bloques aparecen respectivamente $Y$ y $X$.
Ponga $U=X\cup P$, $V=Y\cup Q$.
Exija los acuerdos, la separación $U<V$ y los cuadros del criterio citado.
Para pesos positivos fijos la etiqueta de $R$ es $w(U)+w(V)$.

**Teorema candidato a mano.**

1. Las palabras admiten un orden simultáneo de todas las piezas.
   Cada palabra es la restricción de ese orden a sus piezas.
   Esto vale sin condiciones sobre las etiquetas.
2. Los siguientes pedidos son equivalentes.

   - Las etiquetas crecen débilmente en cada palabra.
   - Existe una ejecución completa de [Recorte por esquinas](RECORTE_ESQUINAS.md), §4, con estos datos.
     Debe producir los árboles fijados y las palabras dadas.
     Se leen las uniones en orden inverso para obtener las palabras.

Toda ejecución completa del §4 citado produce datos admisibles de Sumideros.
Por tanto el criterio también vale sin fijar de antemano los árboles ni las palabras.
No se sabe si para toda geometría y pesos existe alguna elección que funcione.

## 2. Extensión al producto completo

En una cuadrícula use filas $p$ y columnas $q$.
Las casillas válidas son las parejas $p<q$.
Compare cualesquiera dos casillas distintas de una misma fila o columna.
Dirija la comparación hacia la posterior en su palabra.

Dentro de cada pieza elija cualquier orden de $P$ y cualquier orden de $Q$.
Use el mismo orden de $P$ en todas las columnas de $Q$.
Use el mismo orden de $Q$ en todas las filas de $P$.
Los órdenes de piezas distintas pueden elegirse independientemente.
Quedan orientadas todas las comparaciones entre casillas válidas.

Todo producto no vacío $A\times B$ de casillas válidas tiene sumidero único.
En efecto, $A<B$.
Por Sumideros, §1, hay una sola pieza con
$$
 A\subseteq U,\quad B\subseteq V,\quad A\cap P\ne\varnothing,\quad B\cap Q\ne\varnothing.
$$
Los últimos elementos de ambas intersecciones dan el sumidero.
Los demás elementos de $A,B$ pertenecen a bloques previos o al mismo bloque.
Recíprocamente todo sumidero exige esas inclusiones y esos últimos elementos.
Esta prueba conserva la unicidad bajo cualquier refinamiento simultáneo de los indicados.

Agregue ahora las casillas inválidas $p\ge q$.
Colóquelas después de todas las válidas en cada fila y columna.
Entre inválidas oriente hacia $p$ mayor en cada columna.
En cada fila oriente hacia $q$ menor.

Si un producto $A\times B$ contiene una casilla inválida, también contiene $(\max A,\min B)$.
Esta última es el único sumidero entre las inválidas.
Toda otra inválida puede avanzar hacia algún extremo en su fila o columna.
Una válida solo podría ser sumidero sin inválidas en su fila ni columna restringidas.
Entonces su pieza exigiría $A\subseteq U$ y $B\subseteq V$.
Esto contradice $\max A\ge\min B$, por la separación $U<V$.

Así toda subcuadrícula no vacía tiene sumidero único.
Por [Gärtner, Morris y Rüst, teorema 3](https://people.inf.ethz.ch/gaertner/subdir/texts/own_work/ipco.pdf#page=6), la orientación es acíclica.
Se usa una cuadrícula con dos factores.

## 3. De las casillas a las piezas

Trace una flecha entre piezas distintas cuando una precede a otra en alguna palabra.
Suponga que existe un ciclo dirigido simple entre piezas.
Para cada flecha fije una comparación testigo entre dos casillas válidas.
Son de la misma fila o columna y la dirección no depende del refinamiento interno.

Cada pieza del ciclo tiene una casilla de entrada y una de salida.
Elija sus órdenes internos colocando al final ambos índices de la casilla de salida.
Bastan dos comparaciones internas como máximo para ir desde la entrada hasta la salida.
Se permiten cero comparaciones si las casillas coinciden.
Estos refinamientos simultáneos convertirían el ciclo en un recorrido dirigido cerrado de longitud positiva.
Esto contradice el §2 y prueba la primera afirmación.

## 4. Recortes y palabras

**Desde los recortes.**
Considere una ejecución completa con letras indivisibles.
Fije una unión de $P,Q$ en una recta.
Inmediatamente antes del intercambio, acerque sus letras al vértice.
Llame $U$ a los índices horizontales anteriores al vértice.
Llame $V$ a los índices verticales posteriores.
Todo horizontal anterior a un vertical corresponde a una pareja todavía pendiente.
Por tanto $U<V$.

Las parejas pendientes de $p\in P$ son precisamente $(p,q)$ con $q\in V$.
Después del intercambio quedan las correspondientes a $Y=V\setminus Q$.
Así $Y$ es el conjunto anterior a este bloque en la palabra inversa de $p$.
Simétricamente se obtiene $X=U\setminus P$ para cada $q\in Q$.
Los acuerdos se cumplen.
El rectángulo tiene la colocación prescrita y la etiqueta del vértice.

La misma ejecución vale con cualquier cambio de pesos si omitimos el requisito de máximo.
Las letras de cada tramo y las uniones permanecen iguales.
Luego las piezas recubren exactamente el tablero para todos los pesos.
Sumideros, §1, da la condición de cuadros.
Para los pesos originales las etiquetas de extracción no aumentan por Recorte, §2.
Por tanto crecen débilmente en cada palabra inversa.

**Desde las palabras.**
Suponga que las etiquetas crecen débilmente en cada palabra.
Ordene las piezas por etiqueta creciente, desempatando por el orden del §3.
Así se respetan todas las palabras.
Extraiga en orden inverso.
Los hijos internos de cada nodo se extraen antes que él.
En efecto, sea $P'\times Q'$ la pieza del hijo izquierdo.
Para $p\in P'$ la palabra de $p$ debe colocar $Q'$ después de $Q$.
De otro modo $Q'\subseteq Y$, imposible por $Q'\subseteq P$.
El hijo derecho se trata intercambiando los lados.
Por tanto cada extracción pide dos bloques vecinos ya formados.

Proceda por inducción sobre las extracciones.
Antes de cada una, las parejas pendientes corresponden a las piezas restantes.
Son las parejas cuyo horizontal precede al vertical en la trayectoria actual.
Estas afirmaciones valen al inicio.
Sea $P\times Q$ la pieza siguiente.
Por las palabras, los vecinos pendientes de cada $p\in P$ son exactamente $V$.
Los de cada $q\in Q$ son exactamente $U$.
Así las horizontales de $P$ pertenecen a un mismo tramo.
Lo mismo vale para las verticales de $Q$.

Esos tramos deben ser consecutivos.
En caso contrario habría cuatro letras en el orden
$$
                           H_p,\ V_r,\ H_s,\ V_q
$$
con $p\in P$, $q\in Q$.
Aquí $r\notin Q$ y $s\notin P$ por los tramos comunes.
Al suprimir $P\times Q$ quedarían pendientes $(p,r)$ y $(s,q)$.
Faltarían $(p,q)$ y $(s,r)$.
Esto contradice [Palabras y Ferrers](PALABRAS_FERRERS.md), §2.
En efecto, tras esa supresión las piezas siguen siendo un segmento inicial en cada palabra.

Acerque las letras al vértice común de ambos tramos.
Los horizontales anteriores son precisamente $U$ y los verticales posteriores son $V$.
La extracción quita el rectángulo prescrito y conserva el ideal.
Toda esquina actual pertenece a alguna pieza restante y coincide con su esquina superior derecha.
En efecto, las piezas originales recubrían exactamente el tablero por Sumideros.
Nuestra pieza tiene etiqueta máxima entre las restantes.
Así cumple también la condición de máximo.
El intercambio elimina exactamente las parejas requeridas, cerrando la inducción.

La demostración funciona para cualquier orden simultáneo que respete las etiquetas.
Los empates no introducen otra condición.

## 5. Todas las colocaciones universales

**Consecuencia candidata a mano.**
Omita la condición de esquina máxima del intercambio con letras indivisibles.
Toda colocación universal de Sumideros admite una ejecución completa con esas letras.
Puede elegirse una misma ejecución para todos los pesos enteros positivos.
En efecto, extraiga en sentido inverso a cualquier orden simultáneo del §3.
Toda la inducción del §4 funciona salvo la afirmación sobre la etiqueta máxima.
La construcción inversa tampoco necesita el máximo para recuperar las palabras y la colocación universal.

Para exigir además monotonía geométrica en los pesos solicitados, basta esta prueba local.
En cada extracción compare su etiqueta con las piezas retiradas que la tocan superiormente.
Compare también con las retiradas que la tocan por la derecha.
Se exige no superar ninguna de esas etiquetas.
Solo cuentan contactos de longitud positiva.

La prueba local es necesaria por la definición de monotonía.
También es suficiente porque tras cada extracción queda un ideal.
Toda pieza en contacto superior o derecho tuvo que retirarse antes.
Así se verifican todas las comparaciones entre celdas vecinas de piezas distintas.
Dentro de cada pieza la etiqueta es constante.
Por tanto basta buscar ejecuciones con letras indivisibles y esta prueba local.
El §4 de [Palabras y Ferrers](PALABRAS_FERRERS.md) muestra la diferencia respecto del máximo.
La afirmación concierne a colocaciones universales, sin presuponer universalidad para todo certificado.

## 6. Control

El [programa](control_orden_de_palabras.py) produce el [registro](orden_de_palabras.log).
Los controles no intervienen en las pruebas.
Usé Python 3.12 con aserciones y el [control de Recorte](control_recorte_esquinas.py).
Para tres y cuatro puntos probé todos los refinamientos simultáneos del §2.
Comprobé el sumidero único de cada subcuadrícula no vacía del producto completo.

Para tres a cinco puntos probé todos los recubrimientos del control citado.
El orden de los puntos fue el de los índices.
Los pesos fueron uno, $128-2^{i-1}$ y $3^{i-1}$.
En cada turno tomé las piezas últimas en todas sus palabras restantes.
Comprobé que siempre hubiera alguna.
Elegí entre ellas una de etiqueta máxima, desempatando por el mayor índice de pieza.
Verifiqué la formación previa de ambos hijos y el intercambio en los tramos correctos.
También comprobé los extremos del rectángulo y la trayectoria final.

| Puntos | Recubrimientos | Refinamientos | Pruebas | Prueba local | Esquinas máximas |
|---|---:|---:|---:|---:|---:|
| 3 | 3 | 3 | 9 | 9 | 9 |
| 4 | 107 | 175 | 321 | 274 | 211 |
| 5 | 15732 | — | 47196 | 30187 | 11306 |

La prueba local coincidió siempre con la monotonía por contactos del control anterior.
Las extracciones en esquinas máximas coincidieron exactamente con la monotonía en palabras.
Los refinamientos se cuentan sin repetir por pesos.
