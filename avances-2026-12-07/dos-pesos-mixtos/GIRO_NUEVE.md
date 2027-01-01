# Cualquier punto final con un solo cambio de eje en nueve puntos

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

Sea $N$ un matroide simple de rango tres con $n\le9$ puntos y rectas de a lo sumo tres puntos. Fijemos **cualquier** punto $f$ y cualquier orden de los pesos enteros positivos de los otros puntos. Sea $Q=N\setminus f$.

**Teorema asistido por cómputo.** Hay una pila real sobre $Q$ y un orden de los rayos por $f$ tales que una proyección del ideal de la pila está contenida en la escalera de esos rayos. La pila, el orden de los rayos, la proyección elegida y los testigos de todas las comparaciones son los mismos para todos los pesos que respetan el orden dado. El peso de $f$ es libre.

Para $n\le8$ se puede usar siempre la proyección sobre la escalera de la última fila de $Q$. Para $n=9$ hay exactamente 84 sistemas rotulados que no admiten esa conclusión **por dominancia**. En esos 84 basta proyectar sobre el eje de los espesores de la pila y el de los prefijos.

Se obtiene un ideal puro con la serie buscada poniendo la escalera de los rayos en una losa de espesor igual al peso de $f$ y trasladando el ideal de $Q$ ese mismo peso por el eje perpendicular. Es la inserción axial de [Marcas](../../continuacion-ponderada/raiz/MARCAS.md). Si $Q$ es colineal basta la losa. El cambio de eje se limita al último paso.

**Antecedentes.** El [Teorema 2 de la raíz](../../RESULTADO.md) ya resuelve Stanley hasta nueve puntos simplificados, aun con rectas largas. En [Pegados y dominancia, §9](PEGADOS_Y_DOMINANCIA.md) se comprueba hasta nueve puntos la existencia de una pila de dominancia con orden libre en sistemas de ternas. El primer centro de borrado, aquí el último de inserción, se elige allí. La exigencia de que cualquiera sirva en el mismo eje es FC, refutada en [la revisión de noviembre](../../revision/continuacion/t3-29/INFORME.md) y en [Tres bandas](TRES_BANDAS.md). Aquí se prescribe el punto y se permite el cambio de eje. No se prescribe el orden de los otros puntos ni se afirma que cada una de las 84 fallas de dominancia sea una falla con pesos concretos.

## 2. Qué se verifica

El rótulo de $f$ es $n-1$. Los restantes son $0,\ldots,n-2$ por peso no decreciente, desempatados libremente. Para subconjuntos de estos últimos escribimos $A\preceq B$ si cada cola de los rótulos contiene a lo sumo tantas letras de $A$ como de $B$. Equivale a comparar sus masas para todos los pesos del orden, por descomposición en incrementos de peso sobre colas. Para la necesidad, si una cola viola la comparación basta tomar un incremento grande en ella, manteniendo todos los pesos positivos. En cada ventana se exige un único testigo que sirva para todo ese orden de pesos.

La palabra de un centro agrupa los puntos anteriores según las rectas que pasan por él. Un bloque tiene una o dos letras. Por corte entendemos el conjunto de letras en un prefijo de bloques. Para pasar de la fila del centro $p$ a la siguiente, cada corte propio $A$ de la primera necesita un corte $B$ en la siguiente con
$$
 A\preceq B\preceq A\cup\{p\}.
$$
Esto es la dominancia de [la raíz, §5](../../RESULTADO.md). Los cortes extremos tienen testigo automático. Si se mantiene el eje hasta $f$, se prueba también esta misma regla entre la última fila de $Q$ y la de $f$. En ningún paso se compara el peso de $f$ con otro peso.

**Cambio de eje.** Sean $x,y,z$ respectivamente espesor, prefijo y sufijo en la pila de $Q$, y $D$ la masa de $Q$. Para una fila con conjunto de letras $T$ anterior al centro de esa fila, escribamos $P$ para el último corte propio. Si no existe se omite la fila. En la proyección sobre $x,y$, la caja que contiene la proyección entera de esa fila y llega a su esquina tiene anchuras
$$
 D-w(T),\qquad w(P).
$$
En efecto la última altura del espesor es $D-w(T)-1$ y el mayor prefijo propio pesa $w(P)$. Los dos extremos se alcanzan simultáneamente. Basta que para cada una de esas filas haya un corte $C$ en la misma palabra de rayos de $f$ tal que
$$
 P\preceq C\preceq T. \tag{1}
$$
Así la proyección de la fila cabe en el rectángulo de anchuras $D-w(C),w(C)$ de la escalera final. Esta prueba es axial. No necesita los pares interiores de [Inserción por dos ejes](INSERCION_DOS_EJES.md). Intercambiar prefijos y sufijos equivale a invertir las palabras.

## 3. Recorrido reproducible

[Programa en C++17](control_giro_nueve.cpp) y [registro con los 84 testigos](control_giro_nueve.log). Se compila y se ejecuta en el directorio del programa.

~~~sh
clang++ -std=c++17 -O3 control_giro_nueve.cpp -o giro_nueve
./giro_nueve
~~~

Se generan los sistemas rotulados en orden creciente de las máscaras binarias de las ternas agregadas. Solo se agrega una si no repite par con las anteriores. Cada sistema aparece por una única cadena de decisiones, incluida la elección de ninguna terna. El recorrido incluye también la terna única sobre tres puntos, de rango dos e inocua para la prueba.

En cada sistema se empieza por la fila de $f$. Se elige su orden de bloques y luego se quita el centro. Se prueba como centro de la fila anterior cada punto que quede. La construcción de una fila recorre las permutaciones de sus bloques eligiendo una letra representante, la de mayor índice del bloque. Se retira el bloque entero al elegirla. Un prefijo propio que no tiene testigo en la fila ya fijada hace imposible esa rama y se abandona. Al terminar la fila de tres puntos se puede parar porque la de dos puntos carece de cortes propios. Esta búsqueda sin giro no tiene límite de nodos ni restricción en el orden de centros. El resultado negativo excluye toda pila de dominancia con $f$ prescrito en el mismo eje.

En los casos negativos se reinicia la búsqueda. Se omite la ventana directa entre la fila de $f$ y la última de $Q$. En su lugar se comprueba (1) en cada fila no vacía de $Q$, sin alterar las demás ventanas. El registro imprime las ternas antes de la barra y después de ella los centros y sus palabras en orden de **borrado**. El primer centro es $f$, cuya palabra da la lista de rayos. Los puntos entre bloques indican separaciones. Las dos primeras letras de inserción, que no se imprimen como centros, se recuperan de la última palabra y pueden intercambiarse.

| $n$ | Sistemas | Sin cambio por dominancia | Requirieron cambio en el control | Sin resolver |
|---:|---:|---:|---:|---:|
| 3 | 2 | 2 | 0 | 0 |
| 4 | 5 | 5 | 0 | 0 |
| 5 | 26 | 26 | 0 | 0 |
| 6 | 271 | 271 | 0 | 0 |
| 7 | 5 596 | 5 596 | 0 | 0 |
| 8 | 231 577 | 231 577 | 0 | 0 |
| 9 | 21 286 940 | 21 286 856 | 84 | 0 |

Las 84 excepciones tienen diez ternas en 14 casos, once en 35 casos y doce en 35 casos. En todas se comprobó (1). El resultado con doce ternas corresponde al plano afín de nueve puntos. El cálculo es para rectas de a lo sumo tres puntos.

[Revisión independiente](REVISION_GIRO_NUEVE.md). El segundo control también comprueba que cada excepción con once ternas se completa a una de las de doce. Las de diez dejan un ciclo de seis pares sin cubrir y no admiten agregar ninguna terna.
