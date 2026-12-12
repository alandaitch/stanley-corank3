# Dos filas consecutivas con anfitriones livianos

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

Sean X las fichas que se conservan, H los anfitriones, y $\delta$ el peso de la única ficha adicional de la fila superior. Supongamos $\delta\ge x\ge h>0$ para toda ficha conservada de peso x y todo anfitrión de peso h. En cada fila algunas fichas forman parejas disjuntas con anfitriones. Las dos filas no repiten aristas. Las demás clases son individuales. Para cada corte propio inferior l se pide un corte superior en $[l,l+\delta]$.

## Tres obstáculos

Todos los ejemplos usan pesos distintos y separaciones estrictas.

1. **El orden inferior arbitrario puede fallar.** Tomemos arriba $(51+29,50+30,49+31)$, con $\delta=51$. Los cortes superiores siempre son 80 y 160. Abajo no hay fusiones. El orden $(29,30,31,49,50)$ pide para 90 un corte en $[90,141]$, imposible.
2. **Puede fallar todo orden inferior que deje las fichas juntas.** Arriba hay cinco fichas de pesos 52 a 48 en orden decreciente, emparejadas con los anfitriones de 28 a 32 en orden creciente. Todas las partes miden 80 y $\delta=52$. Abajo no hay fusiones. Si las cuatro fichas conservadas son consecutivas, hay al menos tres anfitriones en uno de los extremos. El corte a distancia igual a la suma de esos tres pesos desde ese extremo mide entre 87 y 93. Su ventana queda estrictamente entre 80 y 160. Se puede medir desde la derecha porque las masas totales difieren en $\delta$.
3. **Puede fallar una primera clase inferior prescrita aunque todo el resto sea libre.** Arriba tomemos $(10+3,9+4,8+5)$ y $\delta=10$. Abajo sólo se fusionan 9 y 5. Si esa clase va primera, la ventana $[14,24]$ no contiene 13 ni 26.

Estos ejemplos se realizan en posición general para las fichas. Se toman dos pivotes consecutivos cuya segunda eliminación pesa $\delta$, se declaran las ternas de cada pivote con las parejas de su fila, se agrega la recta H y se completan por rectas de dos puntos los pares no usados. Ningún par se repite. Los ejemplos refutan las reglas adicionales de orden. La existencia de una pila global de RL queda abierta.

## Un extremo que se puede fijar

Si ambas filas pueden ordenarse, siempre hay solución para la transición. Además, se puede prescribir como primera clase inferior cualquiera de las siguientes.

- Una clase individual.
- Una pareja incidente a un extremo de camino en la unión de los dos emparejamientos.
- En un ciclo de esa unión, una pareja que contenga una ficha de peso mínimo entre las fichas del ciclo o un anfitrión de peso mínimo entre los anfitriones del ciclo.

Por inversión se puede elegir en su lugar la última clase con las mismas condiciones.

*Prueba.* En el grafo de los dos emparejamientos, los vértices son las fichas y los anfitriones. La ficha adicional se incluye como vértice pero no figura abajo. Cada componente es un camino alternante, un ciclo par alternante o un vértice aislado. La ficha adicional sólo puede ser un extremo o un vértice aislado.

En un camino, escribimos los vértices desde un extremo. Si contiene la ficha adicional, la ponemos al final. Leemos en ambas filas esa misma lista agrupando las parejas de cada fila, con la ficha adicional omitida abajo. Cada corte inferior o bien es un corte superior en el mismo sitio o bien atraviesa una pareja superior. En este segundo caso alcanza avanzar un vértice, que pesa a lo sumo $\delta$. Un corte propio inferior global no puede necesitar el final superior global, porque $l+\delta$ es estrictamente menor que la masa superior total. Para empezar por una clase inferior que contiene un extremo del camino, empezamos por ese extremo. Una clase individual inferior es necesariamente un extremo o un vértice aislado.

En un ciclo escribimos los vértices en orden $v_1,\ldots,v_{2m}$, empezando por el mínimo del tipo elegido, con la primera arista de la fila inferior. Abajo se ordenan las parejas $(v_1,v_2),(v_3,v_4),\ldots$ y arriba $(v_2,v_3),(v_4,v_5),\ldots,(v_{2m},v_1)$. En el corte tras j parejas, la diferencia es el peso de $v_{2j+1}$ menos el de $v_1$, contando los índices cíclicamente. Pertenece a $[0,\delta]$. Esto permite empezar con la pareja indicada.

Las componentes sin la ficha adicional tienen igual masa en las dos filas. Se pueden concatenar empezando por la componente prescrita y dejando la componente de la ficha adicional al final. Si se prescribe empezar por esta última, se la pone primera, con la ficha adicional al final de su propia lista. Las demás componentes se concatenan en orden inverso de lectura, de modo que sus cortes se comprueban desde la derecha con diferencia inicial cero. La frontera entre ambas zonas tiene diferencia $\delta$. Esto completa la prueba. $\square$

La solución de una transición no determina que un mismo orden intermedio sirva para las dos transiciones vecinas.

## Control por inclusión

Una segunda instancia de IA revisó los tres ejemplos y el argumento por componentes. En el ejemplo de cinco fichas superiores, cualquier terna de anfitriones pesa entre 87 y 93. Incluso el límite derecho máximo de la ventana es $93+52=145<160$. En el primer ejemplo queda $80<90\le141<160$ y en el tercero $13<14\le24<26$.

Para controlar el argumento sin fijar emparejamientos de cortes, considerá cada rectángulo inferior de lados $l,M-\delta-l$, con M la masa superior. En una componente leída desde la izquierda, el tramo superior correspondiente acaba a la misma distancia de la izquierda o tiene un exceso e entre cero y $\delta$. Sus lados son $l+e,M-l-e$. Contienen al rectángulo inferior. En un camino e es cero o el peso del vértice que completa la pareja atravesada. En un ciclo es la diferencia de dos pesos del mismo tipo al desplazar el comienzo una posición. Después de colocar la componente de la ficha adicional, la lectura por la derecha cambia e por $\delta-e$ en esa fórmula. El argumento admite extremos aislados y un camino reducido a la arista superior de la ficha adicional.
