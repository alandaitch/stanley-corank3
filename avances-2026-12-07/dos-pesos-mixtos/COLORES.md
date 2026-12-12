# Una inducción para cualquier cantidad de pesos

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** Agrupá los puntos del matroide simple de rango tres por sus pesos distintos $b_1<\cdots<b_r$. A cada grupo lo llamamos color. Las rectas de un solo color admiten cualquier longitud. Para los dos colores menores se admite toda configuración de [ternas mixtas](RESULTADO.md), o la extensión a [dos más dos](CUATRO.md) bajo su cota. Si aparece algún color superior, pedimos lo siguiente en cada recta mixta de al menos tres puntos cuyo peso máximo es $A=b_k$, $k\ge3$.

1. La recta tiene tres puntos y uno solo de peso A.
2. Los otros dos tienen el mismo peso o pesos de colores consecutivos. Para cada punto de peso A, por cada frontera de colores consecutivos entre los menores, a lo sumo una pareja cruza esa frontera.

Entonces vale Stanley. En particular **basta que cada recta mixta de al menos tres puntos tenga pesos $b,b,A$ con $b<A$**. La cantidad de colores, el número de puntos de cada color y las proporciones entre sus pesos son arbitrarios.

**Actualización de la base.** El [cierre del caso impar](IMPARES.md) permite también todas las rectas mixtas de dos puntos de cada peso en los dos colores inferiores. Conserva las cotas de altura de la cuadrícula. Se puede quitar la restricción en la cantidad de cuadrados de la base.

## 1. Qué se conserva

Usamos una palabra formada por los pesos de los puntos en orden creciente, incluidos los repetidos. Se pueden fusionar dos letras consecutivas sumando sus pesos. Se permite cualquier conjunto de tales fusiones disjuntas. En las coordenadas $z,y$, la escalera de una palabra de masa D tiene altura $D-P(z)$, donde P es el extremo derecho del tramo que contiene z y el primer tramo comienza en cero. Se incluyen los tramos finales de altura cero.

En cada paso construiremos **un solo ideal** puro cuya proyección sobre $z,y$ quepa simultáneamente en todas esas escaleras. Para un z dado, el extremo de la letra individual se conserva o avanza en el peso de la letra siguiente. Así las alturas de dos escaleras cualesquiera difieren a lo sumo en el mayor peso de la palabra. En la última letra todas tienen altura cero.

Si el conjunto considerado tiene rango menor que tres usamos ideal vacío y serie cero, correspondientes a la ausencia de soportes que generen rango tres. Para un solo color de n puntos de peso A, el ideal unitario dilatado por A tiene la inclusión deseada. En la letra de índice j desde cero la altura de su cara es a lo sumo $\max(0,(n-2-j)A)$ por el grado unitario $n-3$. Una fusión sólo puede saltarse un extremo.

Para dos colores aplicamos la cuadrícula de [dos pesos](RESULTADO.md), con m puntos de peso a y n de peso $w>a$. Si z está en la letra i del color menor, la altura central es a lo sumo
$$(n-1)w+(m-1-i)a.$$
La altura sin fusiones es $nw+(m-1-i)a$. Toda fusión, incluso una que cruce la frontera, consume a lo sumo w. La pieza del color menor desplazada en x cabe por su grado y no alcanza la última letra de ese color. En el bloque del color mayor sólo se ve su ideal dilatado, que ya tiene la inclusión. También sirve la construcción con cuadrados porque sus rebajas sólo reducen la altura central.

## 2. Agregar el color de peso A

Sean T los puntos previos, de masa D, y Q los n puntos que se incorporan, de peso A y masa total $W=nA$. Toda recta por dos puntos de Q evita T. Para el punto j de Q, sus rayos sobre T son parejas y puntos individuales. Podemos ordenar las letras dentro de cada color de T para que todas esas parejas sean consecutivas. Una pareja que cruza de un color al siguiente ocupa el último lugar del primero y el primero del siguiente. Si un color tiene cruces por los dos lados, los dos lugares son distintos pues los rayos son disjuntos. Las parejas internas se ordenan entre ellos. El orden se puede elegir por separado para cada j.

Llamamos $g_j(z)$ a la altura de la escalera de esos rayos. En la columna $jA\le x<(j+1)A$, para $0\le z<D$, usamos altura
$$h_j(z)=(n-1-j)A+g_j(z),\qquad 0\le j<n.$$
Adjuntamos $G_T+W e_x$ y $G_Q+D e_z$, donde $G_T$ es el ideal previo y $G_Q$ es el del nuevo color dilatado.

La caída A entre dos columnas cubre cualquier aumento de g. El borde $x=W-1$ recibe la cara de T por el invariante. En $z=D-1$ la altura $(n-1-j)A$ recibe la cara de Q. En la parte central un maximal sólo puede encontrarse donde $x=(j+1)A-1$, $z+g_j(z)=D-1$ e $y=h_j(z)-1$. Su grado es $W+D-3$, el mismo que el de los maximales de las dos piezas exteriores.

En variable u, con $[a]=1+\cdots+u^{a-1}$, la serie de la región central es
$$[D]H_{J_Q}+u^{W-A}[A]\sum_{j=0}^{n-1}H_{g_j},$$
donde $J_Q$ es la escalera de los puntos de Q sin fusiones. En efecto, cada columna se descompone en el rectángulo hasta altura $(n-1-j)A$ y la escalera trasladada. El primer término cuenta las selecciones con al menos dos puntos distintos de Q y algún punto de T. Todas generan. Cada sumando del segundo cuenta las que usan un único punto j de Q y generan en su contracción sobre T. Los soportes contenidos por entero en Q o en T corresponden a los ideales trasladados. Es el [cálculo por soportes](../h-salto/REVISION_SUBSISTEMA.md) con Q cerrado por rectas. Se obtiene la serie requerida, incluso si todavía no se alcanza rango tres.

## 3. La siguiente cara

Sea g cualquier escalera admitida en T. Si no se fusiona la frontera entre T y Q, la altura solicitada para $z<D$ es $W+g(z)$. La pieza central cabe porque $g_j(z)-g(z)\le A$. La trasladada de T cabe por inducción. Si se fusiona la frontera, sólo se pierde A en la última letra de T. Allí $g_j=0$ y $G_T$ ya no ocupa ese tramo. Para $z\ge D$ basta la cota del color único en Q. Esto restablece el invariante y prueba el teorema. $\square$

## 4. Colores separados

En un paso con $A\ge2b_{k-1}-1$ basta que **un centro** del color nuevo cumpla la condición 2. Ese centro va último. Para los demás se permiten parejas arbitrarias de colores anteriores. Sigue vigente la condición 1.

En efecto, cada paso de los cortes mide a lo sumo $2b_{k-1}$. En el mismo z, los extremos derechos de dos perfiles distan a lo sumo $2b_{k-1}-1\le A$, pues ambos están entre $z+1$ y $z+2b_{k-1}$. El último perfil admite la cara de T. Si se desea continuar, en la primera columna se pone al final una clase que contenga un punto de peso $b_{k-1}$. Así $g_0$ vale cero en la última letra de T. Si hay una sola columna, el orden de la palabra ya cumple esto. En las columnas $j\ge1$ se tiene en esa letra $g_j(z)\le b_{k-1}-1\le A$, suficiente por la caída adicional de al menos A. Esto cubre el cruce de la frontera al verificar la cara de salida.

La [revisión por otra instancia](REVISION_COLORES.md) comprueba las dos bases, la serie por soportes, los casos de rango bajo, las fusiones fronterizas y la variante del último apartado.

## 5. Control de la inducción

El [programa de control](control_colores.py) arma las rectas de 25 ejemplos de tres a cinco colores con una semilla fija. Incluye 151 parejas que cruzan una frontera y 25 que saltan más de una frontera en las 20 columnas libres del último apartado. En cada paso construye el ideal y verifica la proyección contra la altura mínima posible en cada letra de la palabra. Para cada restricción de rango tres compara el histograma por incidencias y comprueba todos los divisores y sucesores inmediatos. Se verificaron **87 ideales completos** contando los pasos intermedios y **188.877 monomios**. Las etapas de rango menor dieron el conjunto vacío. El control de la base con cuadrados figura en [la prueba de cuatro puntos](CUATRO.md).

Desde la raíz con un proceso y tope interno de 65 segundos se ejecuta con

```sh
python3 ~/skills-compartidos/compartido/cola.py --gb 1 --nombre stanley-colores -- python3 -B avances-2026-12-07/dos-pesos-mixtos/control_colores.py
```
