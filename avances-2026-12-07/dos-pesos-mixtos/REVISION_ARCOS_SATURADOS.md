# Revisión de Tres arcos saturados

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Recuperar las salidas y decidir los arcos

Conforme en dos lecturas con [Tres arcos saturados](ARCOS_SATURADOS.md), §§1–4.

La minimización por superconjuntos da una función creciente y submodular.
La prueba por incrementos solo necesita la primera aparición de cada nodo.
En efecto, si se dejan únicamente los nodos de un conjunto $U$, las bases sobre las que se toman los incrementos se vuelven menores.
Por tanto la suma original de aportes a $U$ se acota por el valor final de la lista restringida y así por $W(U)$.
Se puede trazar la salida en esa primera aparición, aun cuando el paseo de la cara exterior vuelva a visitar el nodo.
La hipótesis $M_F<n$ impide que un solo puerto baste para un color.
En la dirección inversa se pueden separar los arcos compartiendo los puertos de cambio de color.

El corte mínimo del §4 cuenta la suma de las masas de nodos elegidas y la de los pesos de las aristas no contenidas en ellos.
La capacidad grande elegida basta porque hay un corte que no paga ninguna capacidad de ese tipo.
Al desplazar el inicio de un intervalo, un final antes insuficiente sigue siendo insuficiente por inclusión.
Esto da el barrido lineal en el período y justifica iterar los extremos mínimos.
En un intervalo no saturado, el conjunto de sus nodos es conexo por el paseo.
Retener la componente que lo contiene disminuye débilmente $W$.
Al tomar después una componente del complemento de incremento positivo, todas las demás se pueden añadir preservando la conexidad y la desigualdad estricta.
Los dos lados conexos de este corte no pueden tener puertos alternos en la frontera de un disco porque los caminos que los conectarían serían disjuntos.
Así se incluyen también las fallas que abarcan todos los puertos.

## 2. La imposibilidad de cuatro

Para cualquier elección de tres colores, borrar solo las salidas del restante conserva la conexidad, los cortes y los dos momentos.
La estricta desigualdad en las aristas internas permite usar la igualdad de área de [Flujos débiles](FLUJOS_DEBILES.md), §2, y la identidad del signo de [Flujos de caras](FLUJOS_DE_CARAS.md), §3.
Cada terna conserva un cero y un máximo.
Con cuatro colores esto obliga a dos ceros y dos máximos.
Si una incidencia comparte dos colores opuestos, los otros dos se pueden tomar en posiciones distintas.
De lo contrario solo podrían estar en una posición común que debería suministrar toda la masa del nodo por ambos colores.
Al alternar el color escogido en la primera incidencia se contradice el signo.
Dos incidencias con el mismo par también contradicen el signo por intercambio.

**El sector.**
La orientación para cada color carece de ciclos dirigidos por la perturbación de su reparto sobre el ciclo.
La cantidad perturbada puede ser real, pues en esta parte solo se usa la identidad de área.
Con las salidas 1 y 2 de un nodo $F$, abra el orden local después de una incidencia que tenga color 3.
En ese orden una incidencia con 1 precede a cualquiera distinta con 2, omitiendo de la comparación la propia incidencia de apertura.
En particular un tipo $12$ debe ir entre ambas salidas.
El signo prohíbe en el sector los colores 3 y 4.
El sector corresponde en el vértice exterior al tramo de 1 a 2 por el sentido de giro opuesto.
Las dos salidas son arcos simples disjuntos salvo en sus extremos comunes, por lo que juntas delimitan los dos lados.

De haber una interna en ese sector sería la única y llegaría a un nodo distinto de $F$.
En el subgrafo del lado elegido, excluidos $F$ y el vértice de las salidas, tome una fuente en la orientación del color 3.
El balance de ese nodo tiene que provenir de alguna salida 3 o de una arista interna desde fuera del subgrafo.
El primer caso está excluido.
En el segundo solo hay una arista y su peso es menor que la masa pedida en el extremo.
Así no hay interna en el sector.
Por conexidad interior tampoco contiene otros nodos, y las dos salidas son consecutivas.

**El cierre.**
Cada separación de colores vecinos se usa a lo sumo una vez.
El balance de las sumas alternas de los cuatro colores obliga a que, si hay salidas, haya una pareja vecina.
Con tres o cuatro colores de salida en un mismo nodo se gastan más separaciones que la mitad del número de colores.
Esto contradice las ocho apariciones necesarias y el límite de cuatro separaciones.
Por tanto quedan cuatro nodos de salidas con las parejas cíclicas, una de cada tipo.

En los nodos de paso de la familia $12,34$ cada tipo tiene la misma masa que el opuesto y aparece exactamente una vez.
Un ciclo de esta familia estaría dirigido en el color 1, lo que ya fue descartado.
Con dos nodos de grado uno y los demás de grado dos, esto fuerza un solo camino por todos los nodos, de peso constante.
Lo mismo ocurre en la otra familia.
Los balances dan en cada nodo la suma de los dos pesos, incluso en los extremos.
El primer momento exige que esa suma sea $n$, imposible por la cota estricta de masas.
Esta última prueba y la de las fuentes se propusieron durante la revisión.

## 3. Control independiente

Preparé y ejecuté el [programa propio](revision_arcos_saturados/prueba.py) antes de consultar el programa de la nota.
Reproduje el [registro propio](revision_arcos_saturados/prueba.log) y el del autor sin diferencias.
El código propio usa Python 3.10 o posterior, sin bibliotecas externas.

En la prueba local se verifican las exclusiones de pares opuestos o repetidos y después las listas circulares con los tipos vecinos y a lo sumo una salida por color.
Se admiten 160 órdenes de signo positivo y se contrastan 196 sectores.
Además se revisan 5160 balances enteros hasta masa nueve en los tipos vecinos.

Para la prueba global se ensayan los regímenes siguientes.

- Grafos simples de tres, cuatro y cinco nodos hasta masas totales de doce, ocho y cinco, respectivamente.
- Grafos de tres nodos con aristas paralelas y hasta cuatro aristas, hasta masa total diez.

Se consideran rotaciones planas por la característica de Euler y se identifican palabras por giros y reflexión.
Se toman las masas de nodos en orden no decreciente y los pesos de aristas paralelas ordenados.
Se exigen los dos momentos, las cotas estrictas y la no negatividad de $W$.
Resultan 4913 conjuntos de datos.
Se compara la saturación de cada subconjunto con todos los repartos enteros de un color, tomando como nodos de salida los que aún requieren masa después del reparto interior.

En 15 006 paseos se comprueban las diferencias de rango para construir salidas, la prueba de fallas por lados conexos y el criterio por iteración de extremos mínimos.
Se ensayaron 58 600 divisiones en tres y 28 054 en cuatro.
Hubo 207 divisiones saturadas en tres y ninguna en cuatro.
Los recuentos son del programa, sin pretender identificar clases de isomorfismo.
