# Revisión de la obstrucción de árboles

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

Revisé [Obstrucción de árboles](OBSTRUCCION_DE_ARBOLES.md).
En la primera vuelta comprobé los §§1–5.
Programé y ejecuté mi propio control antes de leer el programa del autor.
En la segunda vuelta comprobé el §6, revisé ese programa y reproduje ambos registros.
No encontré objeciones pendientes.

## 1. Los límites y las contracciones

La cantidad que se suma sobre el contorno en el §3 es la primera entrada $x$ de la terna local $(x,y,z)$, pues $\max(0,x-z,x-y)=x$ cuando alguna entrada vale cero.
Sumar en orientaciones opuestas cancela justamente el descuento de la arista interna.
El argumento por número de vueltas no requiere que la unión de las caras de $U$ sea simplemente conexa.
De la descomposición del contorno restante en ciclos dirigidos simples, al menos uno positivo encierra el punto elegido y por tanto encierra el interior de esa cara.
La desigualdad triangular y la monotonía del funcional de la envolvente convexa dan (1).

En la sucesión asociada a $p$, la acotación por la masa total se obtiene en una cantidad finita de pasos ascendentes en el orden de las cancelaciones.
Puede usarse el mismo orden en todas las sucesiones.
Las caras y aristas de límite uno dan por (1) un bosque.
La cuenta de cancelaciones fuerza que la diferencia entre las cantidades de vértices y aristas del bosque sea uno.
Queda conexo y sin capacidad para aristas fraccionarias internas a sus vértices.
En consecuencia una cara fraccionaria máxima según la solución de referencia no tiene arista admisible de cancelación.
Solo hace falta esta comparación en el interior, pues en cada arco basta escoger una salida de límite positivo.

En la intersección de los árboles de dos puntos la diferencia vuelve a ser uno, ya que los dos puntos comparten exactamente una recta.
Un soporte con dos puntos determina esa recta aunque la cara sea una cancelación.
Por ello los conjuntos a contraer para distintas rectas son disjuntos, y cada uno corta en un subárbol conexo o en el vacío al árbol de cualquier punto.
En una intersección conexa, contraer todos sus vértices conserva la propiedad de árbol al ignorar los lazos.
Los vértices de soporte unitario pueden incorporarse en su árbol sin afectar los demás.
El resultado usa solo las rectas de la restricción y respeta el orden de las salidas.

## 2. El disco recíproco

El grafo interior ya es biconexo.
Al quitar una recta $L$, para cualesquiera dos rectas restantes elija en cada una un punto fuera de $L$.
Si coinciden se usa el árbol de ese punto.
En otro caso se pasa por la recta de esos dos puntos siguiendo sus árboles.
Ninguno de esos caminos usa $L$.
Al agregar el vértice exterior se conserva la biconexidad por los caminos a la salida de cada árbol de un punto fuera de $L$.

La cuenta de un corte usa aristas distintas de los árboles de los puntos de las rectas del lado separado del exterior.
El único caso donde el número de esos puntos es inferior a tres es una sola recta de tamaño dos.
Para cada punto el subárbol mínimo que conecta las tres salidas en el disco es un trípode.
Las tres componentes de su complemento tienen contacto cada una con solo dos arcos abiertos del borde.
Por tanto dos trípodes deben compartir vértice y el único posible es el de su recta común.
Cada vértice de recta está así en el trípode de cada uno de sus puntos, con grado al menos dos por punto al contar las salidas.
Esto trata el corte restante.
La biconexidad y la exclusión de cortes de una o dos aristas permiten formar el disco dual de [Flujos de caras](FLUJOS_DE_CARAS.md).
Para un arco dado la salida de cada punto se usa una sola vez.
Por la fórmula de componentes del bosque inducido quedan verificados los cortes de flujos.

## 3. Agudeza de la desigualdad de perímetro

El argumento del §5 admite repeticiones en la caminata exterior.
Por la biconexidad interior también puede pensarse en un solo ciclo simple.
Los tres intervalos de salidas sobre él pueden compartir sus extremos.
Esto explica el sumando tres.

Hay igualdad en (2) para el plano de Fano menos un punto.
Una verificación a mano usa las siete rectas siguientes, escritas por concatenación de sus puntos.
Dibuje la rueda con centro $123$ y ciclo exterior
$$
                  145,\ 25,\ 356,\ 16,\ 246,\ 34 .
$$
Cada arista está rotulada por el punto común a los dos extremos.
Para cada punto, las dos aristas de su rótulo son un árbol sobre sus tres rectas.
Los tres tramos consecutivos delimitados por $145,356,246$, incluidos ambos extremos de cada tramo, cubren cada uno los seis puntos.
Dentro de cada tramo se puede sacar una salida por punto desde alguna de sus rectas, en orden de recorrido y agrupando salidas en el mismo vértice.
Por tanto existe la plantilla universal del §4.
Dos rectas no cubren los seis puntos, porque las únicas de tamaño tres se intersecan dos a dos.
Se obtiene $\rho=3$ y $e=12=3(7-3)$.
En cambio la geometría completa no admite una plantilla universal.
Esto no excluye una elección del disco o de los marcados dependiente de los pesos.

## 4. Controles

Mi [programa](revision_obstruccion_de_arboles/prueba.py) y su [registro](revision_obstruccion_de_arboles/prueba.log) consideran seis restricciones del plano de Fano.
Para cada una se enumeran los árboles posibles sobre las rectas de cada punto.
En cada grafo se buscan ciclos de longitud al menos $3\rho-3$ con tres intervalos consecutivos cerrados que cubran todos los puntos cada uno.
Como una recta no cubre todo el conjunto, los tres cortes de los intervalos se pueden colocar en vértices distintos del ciclo.
Para comprobar la disponibilidad del ciclo se exige planaridad al unir un vértice auxiliar a todos sus vértices.
La condición es necesaria para el contorno exterior.
Es suficiente para disponer las salidas requeridas porque las aristas al auxiliar en esa rueda se ven en el orden circular del ciclo o su reverso.
Se pueden trazar las salidas en paralelo a esas aristas, separando las que parten de un mismo vértice.

Se ensayaron 3082 grafos.
En los 44 con salidas se comprobó que el árbol mínimo de cada punto contiene todas sus rectas.
Con un vértice exterior común se verificaron la biconexidad y el tamaño de los cortes.
Con pesos $3^p$ se comprobaron (1) y los tres cortes de flujos para 2828 subconjuntos de caras.
El ejemplo de seis puntos del §3 se obtuvo en esta búsqueda.
El argumento de igualdad del §3 es independiente del cálculo.

El control del autor da 800 perfiles en los ensayos de límites y 468 cumplen el presupuesto.
Los dos recuentos de cortes para las familias respectivas suman 99 375.
Para las restricciones de los planos, el mínimo de cobertura se puede calcular con las rectas originales como hace el programa, porque toda recta que solo aporta un punto en la restricción se puede sustituir por una que contenga además otro punto.
Reproduje los dos registros sin diferencias.
