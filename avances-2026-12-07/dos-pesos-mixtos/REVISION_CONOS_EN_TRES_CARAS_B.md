# Revisión de Conos en tres caras mediante ideales completos

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Construcción

Revisé [Conos en tres caras](CONOS_EN_TRES_CARAS.md) en dos vueltas. No encontré brecha. En la primera estaba el control de orientación mediante Z3. Aporté la prueba a mano del §5 que se incorporó antes de la segunda vuelta.

En una escalera que empieza en el vértice $v$, los cortes internos son los prefijos completos. Al otro eje le corresponde el prefijo menos uno y al eje $v$ le corresponde el sufijo menos uno. La falta de un corte en la ventana requerida da precisamente el cuadrante del bloque. Es importante que en el grado $n-3$ o menor los bloques de uno y dos no exigen quitar ningún cono.

Verifiqué las tres cuentas de separación del §4. En la regla de longitud $n-2$ un bloque de longitud $k$ usa un intervalo de longitud $k-2$. En el §5, si las libres van en un lado activo, al repartir el relleno entre los extremos se dispone de una unidad para redondear cuando todo son doses y se necesita un mínimo positivo. Basta redondear una longitud hacia arriba y usar la longitud restante en el otro extremo. Desde el extremo contrario al que recibe las libres quedan al menos los bloques privados de longitud total tres o mayor, suficientes para compensar las dos unidades descontadas a la regla.

En la segunda vuelta revisé las desigualdades de la nueva demostración del §5. El orden por $Y_i$ solo se aplica a lados activos. Con tres de ellos, los dos primeros admiten las dos demandas ordinarias y dejan margen $R$. Al asignar todas las libres al primero, nadie debe asumir una separación contra él. Con dos activos y libres, el inactivo que recibe las libres puede asumir ambas separaciones por $L\ge2$. El otro coste usa una unidad adicional por el vértice sin lado activo enfrente. La compensa $R\ge1$.

Comprobé los desplazamientos excepcionales del §6. Si fallan los dos márgenes sin libres, los defectos son positivos y suman a lo sumo tres. Cuando solo uno de los términos de la cota vale uno, ambos defectos son uno, por lo que se puede mover el bloque correcto. Cuando ambos términos valen uno basta elegir un defecto mínimo. En el caso de una privada y $S=0$, $R=n-r_i-1$, la desigualdad de intersección da $M\le R-2$, lo que garantiza la separación frente al lado elegido. El otro extremo conserva su bloque unitario en la segunda escalera incidente.

## 2. Pureza y pegado

Si un monomio de grado inferior al final no crece, hacen falta tres conos distintos. En efecto, el generador que dividiera dos extensiones diferentes dividiría su máximo común divisor, que es el propio monomio. Las cotas de separación exigen que los tres pares estén en igualdad. Revisé por separado las posibilidades de una compartida, una libre aislada, tres lados y dos lados.

En tres lados, aun descontando el coste inferior de la única libre posible, se gastarían al menos $2n$. En dos lados, las dos ternas del lado $A$ fuerzan $u_A=0$. La tercera, de lado $j$, tiene entrada uno en $A$, insuficiente para asumir frente a $A$ la separación. En la orientación contraria, si su tamaño es $k'$, la distancia de ambas ternas a ese vértice debe satisfacer $r_j\le s\le k'-2\le r_j$. Los dos intervalos comenzarían en la misma posición, lo que es imposible.

La dilatación no cambia las inclusiones porque la proyección de un cubo lleno es el correspondiente cuadrado lleno. En el [pegado por tres vértices](../h-salto/CUBO.md) verifiqué que los terminales de aristas cortas pueden crecer, pues se conserva al menos una igualdad de proyecciones. El vértice donde las tres coordenadas son bajas puede crecer porque los tres intervalos son no vacíos.

## 3. Ejemplos completos

Escribí y ejecuté [prueba.py](revision_conos_en_tres_caras_b/prueba.py) antes de leer el programa original. Luego comprobé su registro de Z3 sin diferencias. Tras el cambio del §5 añadí a mi programa una aserción que verifica también la elección a mano entre las orientaciones admisibles. Los resultados se mantuvieron.

El programa define doce geometrías concretas especificando las rectas de al menos tres puntos y completando con las parejas pendientes. Se comprueban las intersecciones, el presupuesto y los bloques de las tres escaleras. En los casos del §5 se recorren las orientaciones y se elimina la duplicación de diagramas. La prueba de los coeficientes procede por otra vía. Se enumeran los soportes simples que aún generan tras borrar elementos. Si se conserva un punto de peso $w$, las formas de borrar $j<w$ copias se cuentan por el coeficiente binomial correspondiente. Así se obtiene el vector de caras del dual y luego su vector $h$.

Las tres elecciones de peso común y pesos de centros son $(1,1,1,1)$, $(2,2,1,3)$ y $(3,1,4,2)$. El programa construye las ocho regiones de cada ideal por exponentes. Verifica cierre por divisores, grados de todos los maximales y coincidencia de todos los coeficientes con el cálculo por soportes. El [registro](revision_conos_en_tres_caras_b/prueba.log) suma 156 ideales y 235209 monomios contados con repetición entre ejemplos.

Para el doble defecto se usan diez puntos de núcleo, con dos lados que tienen cada uno tres privadas de tamaño tres y dos bloques compartidos de tamaño uno. Para la igualdad de un lado activo y para la libre aislada se usan siete puntos con seis de las rectas de un plano de Fano. En el primer ejemplo una de esas seis rectas se prolonga hasta un centro. En el segundo quedan las seis libres. Los ejemplos son controles y no se necesitan para el teorema.

## 4. Corolario para tres unitarios

También revisé el §9 añadido en la segunda vuelta. Para unitarios colineales la hipótesis de [Tres unitarios colineales](TRES_UNITARIOS_COLINEALES.md) coincide exactamente. Para unitarios independientes con núcleo de rango tres, el cuarto término inverso de la primera diferencia vale $2n-1-\sum_L(2k_L+a_L-4)_+$, como exige el §1. Si los dobles generan una recta se incluyen en ella también los unitarios incidentes. Los restantes son un conjunto independiente de uno a tres puntos y cada uno eleva el rango de la recta. Lo mismo se cumple al formar la recta por el único doble y un unitario cuando hay un solo doble. Son exactamente las condiciones del pegado de núcleo de rango dos. En ausencia de dobles el dual de las tres clases independientes tiene rango cero y el polinomio es uno. No encontré excepciones al enunciado del corolario.
