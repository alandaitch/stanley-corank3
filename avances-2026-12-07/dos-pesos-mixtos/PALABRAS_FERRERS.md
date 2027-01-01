# Segmentos iniciales de palabras y grafos de Ferrers

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. La cuestión geométrica

Use un recubrimiento por palabras de [Sumideros del tablero](SUMIDERO_TABLERO.md), §4.
Los pesos son enteros positivos.
La pieza $R$ identifica una familia de parejas $P\times Q$ y el rectángulo
$$
                    [w(X),w(X\cup P))\times[w(Y),w(Y\cup Q)).
$$
Llamamos etiqueta a la suma de sus extremos superiores.

Elija cualquier conjunto de piezas.
Forme su unión geométrica $G$ en el tablero.
Forme también su grafo bipartito $F$ sobre dos copias del conjunto de puntos.
Una pareja $(p,q)$ es arista si su pieza fue elegida.
En particular toda arista cumple $p<q$.
El grafo es de Ferrers si los vecindarios de los vértices del primer lado están anidados por inclusión.
Equivalentemente, para dos aristas distintas sin vértices comunes aparece al menos una arista cruzada.
En efecto, el fallo de la equivalencia exigiría dos vecindarios incomparables.
La caracterización es simétrica entre los lados.

Llame inicial a la elección si en cada palabra se eligió un segmento inicial de bloques.
Se admite el segmento vacío y la palabra completa.
Las palabras se toman de la colocación fija.

**Teorema candidato a mano.**
La elección es inicial si y solo si $F$ es de Ferrers y $G$ es un ideal.
La condición se puede verificar directamente en las palabras.
Cuando vale, la unión sigue siendo un ideal para cualquier cambio de pesos positivos.
Esto no exige que el recubrimiento completo sea monótono.

En consecuencia, si las etiquetas crecen débilmente en cada palabra, crecen también en el tablero.
El recubrimiento da entonces un certificado por [Rectángulos por rectas](RECTANGULOS_POR_RECTAS.md).
La condición sobre las palabras puede ser más exigente que la monotonía geométrica.

## 2. Una elección inicial da un grafo de Ferrers

Tome dos aristas $(p,q)$ y $(p',q')$ con $p<p'$ y $q\ne q'$.
Suponga ausentes las dos aristas cruzadas.

Si $p'<q$, los cuatro puntos forman un cuadro separado de dos por dos.
En ambas palabras del primer lado la pareja elegida precede a la no elegida.
Lo mismo ocurre en el otro lado.
Por tanto se invierten ambos órdenes al pasar a la palabra opuesta.
Esto contradice la condición de cuadros.
Dos parejas de estados diferentes no pueden estar en un mismo bloque dentro de una palabra.

Queda $q\le p'$.
Considere la pieza de $(p,q')$, no elegida.
La palabra de $p$ coloca $q$ en $Y$ y la de $q'$ coloca $p'$ en $X$.
Pero $X\cup P<Y\cup Q$ exige $p'<q$.
Esto prueba la propiedad de Ferrers.

## 3. Primeros momentos en ambos ejes

Fije ahora cualquier elección cuyo grafo $F$ sea de Ferrers.
Representamos las celdas mediante cuadrados unitarios semiabiertos y usamos integrales de funciones escalonadas.

Para cada $q$ reúna en $I_q$ los intervalos horizontales de las piezas elegidas con $q\in Q$.
Esos intervalos son disjuntos por su posición en la palabra de $q$.
Su longitud total es
$$
                          g_q=\sum_{p:(p,q)\in F}a_p .
$$
Análogamente defina $J_p$ con los intervalos verticales de las piezas elegidas con $p\in P$.
Su longitud es $l_p=\sum_{q:(p,q)\in F}a_q$.

La longitud ocupada a altura $y$ es
$$
                     K(y)=\sum_p a_p\,1_{J_p}(y).
$$
En efecto, cada pieza presente aporta exactamente su anchura.
Calcule el primer momento horizontal sumando por piezas.
Se obtiene
$$
       2\iint_G x\,dx\,dy
         =\sum_q a_q\int_{I_q}2x\,dx
         \ \ge\ \sum_q a_q g_q^2.                                    \tag{1}
$$
Un conjunto de longitud $g$ en la semirrecta minimiza ese momento ocupando el intervalo inicial de longitud $g$.
La igualdad exige precisamente ese intervalo, salvo extremos.
Esto se ve comparando las partes retiradas y agregadas respecto al intervalo inicial.
La misma comparación en cada fila da
$$
                         2\iint_G x\,dx\,dy\ge\int K(y)^2\,dy.         \tag{2}
$$
Aquí hay igualdad exactamente cuando toda fila es un intervalo inicial.
Los intervalos son semiabiertos con extremos enteros, luego basta la igualdad salvo conjuntos de medida cero.

Además
$$
 \begin{aligned}
 \int K(y)^2\,dy
 &=\sum_{p,r}a_pa_r |J_p\cap J_r|\\
 &\le\sum_{p,r}a_pa_r\min(l_p,l_r)
 =\sum_q a_q g_q^2.                                                   \tag{3}
 \end{aligned}
$$
La última igualdad usa el grafo de Ferrers.
La masa de la intersección de dos vecindarios anidados es la menor de sus masas.
Al contar por $q$ se obtiene el cuadrado indicado.

**Si la elección es inicial**, cada $I_q$ y cada $J_p$ es un intervalo inicial.
Hay igualdad en (1) y (3), luego también en (2).
Todas las filas de $G$ son iniciales.
Por simetría también lo son las columnas.
Así $G$ es un ideal para todos los pesos positivos.

**Si $G$ es un ideal**, hay igualdad en (2).
Las otras dos desigualdades obligan a que haya igualdad en (1).
Luego cada $I_q$ es un intervalo inicial.
Al intercambiar los ejes se obtiene lo mismo para cada $J_p$.
Como los pesos son positivos, esto equivale a pedir que la elección sea inicial.

Para concluir aplique el teorema a los conjuntos de piezas de etiqueta menor o igual que cada umbral.
Cuando las etiquetas crecen en cada palabra, todos estos conjuntos son iniciales.
Cada unión es entonces un ideal, como exige la monotonía geométrica.

## 4. Separación de las condiciones

En $U_{3,4}$ use el orden $1,2,3,4$ y los pesos $(1,2,3,1)$.
En cada columna $p$ de anchura $a_p$ apile las piezas de las parejas $(p,q)$.
Desde abajo use las listas $3,4,2$ en la primera, $4,3$ en la segunda y $4$ en la tercera.
Las palabras horizontales para cada $q$ llevan los puntos anteriores en orden creciente.

Las alturas superiores en la primera columna son $3,4,6$.
En la segunda son $1,4$, y en la tercera solo $1$.
El mayor descenso de extremo superior en un contacto horizontal es dos entre las primeras columnas.
Entre la segunda y tercera es cero.
Los contactos verticales cumplen la monotonía porque las anchuras son fijas dentro de cada columna.
Por tanto se satisface la monotonía geométrica.

La pareja $(1,4)$ tiene etiqueta cinco y $(2,4)$ tiene etiqueta cuatro.
Así las etiquetas decrecen en la palabra horizontal del punto cuatro.
El umbral cuatro elige $(1,3)$ y $(2,4)$ pero omite las dos cruzadas.
Su grafo no es de Ferrers.

## 5. Control

El [programa](control_palabras_ferrers.py) produce el [registro](palabras_ferrers.log).
Los controles no intervienen en las pruebas.
Usamos Python 3.12 con los controles de [Recorte](control_recorte_esquinas.py), [Rectángulos](control_rectangulos_por_rectas.py) y [Sumideros](control_sumidero_tablero.py).
Recorrimos todos los recubrimientos del control de Recorte para tres y cuatro puntos.
Para cinco puntos tomamos uno cada 97 desde el primero, en el mismo orden de enumeración.
Probamos pesos uno, $128-2^{i-1}$ y $3^{i-1}$.
Para cada elección se comprobaron todos los subconjuntos de piezas.
Se comparó la condición inicial con el anidamiento de vecindarios y la condición de ideal.
Para esta última se controló toda pareja de piezas con celdas comparables.

| Puntos | Recubrimientos ponderados | Monótonos en el tablero | Monótonos en palabras | Subconjuntos | Iniciales |
|---|---:|---:|---:|---:|---:|
| 3 | 9 | 9 | 9 | 72 | 39 |
| 4 | 321 | 274 | 211 | 14016 | 2508 |
| 5 | 489 | 309 | 111 | 251136 | 7452 |

También se verificó por separado el ejemplo del §4 con sus 64 subconjuntos.
