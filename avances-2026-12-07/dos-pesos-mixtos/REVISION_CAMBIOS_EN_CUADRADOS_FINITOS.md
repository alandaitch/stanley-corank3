# Revisión de Cambios en cuadrados finitos con separación arbitraria

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [la nota](CAMBIOS_EN_CUADRADOS_FINITOS.md).
La generación de todo el retículo por cambios finitos se sostiene como
candidata a mano.

Recalculé la separación de las ocho marcas y las cotas de cobertura.
Para la celda $(a,2a-1)$ el destino de la última abscisa queda a
distancia $a\le2a-2$. Para las alturas menores en esa abscisa
de partida se usa la marca de abscisa $a$. En la primera banda
la parte intermedia llega a esa misma marca en a lo sumo
$a+(a-2)$ pasos. Las dos diferencias en cantidad de marcas
son $1-a$ y $1-2a$, y su combinación indicada da $-1$.

En las tres franjas del §3 el cambio de fase se hace sólo en la
parte media. Las capas regulares conservan su histograma total.
Toda marca consultada desde la fila móvil en los primeros $2a-2$
pasos tiene su correspondiente bajo la traslación. A la derecha
esto usa la invariancia de las ordenadas módulo $a$.
En la fila izquierda verifiqué que toda celda de altura cero
menos la última tiene destino propio con suma de coordenadas
menor que $a-1$. La última tiene distancias mínimas $a+d$ y $a$,
incluido el empate con el destino propio si $d=a-2$.
Las demás alturas de la fila quedan por encima de toda modificación.

Los cambios altos del §4 son triangulares con última entrada uno.
Eliminando luego la cantidad de marcas sólo queda distribuir
una suma nula entre las edades de $a$ a $2a-2$, tarea vacía
para $a=2$. Como la lista y las matrices de eliminación son fijas
se obtiene la cota lineal en la norma. El margen de $3B$ protege
ambos sentidos del cambio incluso ante un exterior arbitrario.

### Control independiente

Preparé y ejecuté [un programa propio](revision_cambios_en_cuadrados_finitos/prueba.py)
antes de leer los controles del autor. Comprueba las ocho marcas por
distancias directas. Para las transferencias sólo usa los intervalos
centrales de las tres franjas, sin los rellenos alejados de la
modificación. Recorre las columnas de derecha a izquierda guardando
la suma de coordenadas del mejor destino. Compara los histogramas
y también localiza en la fila izquierda la única celda alterada.

El [registro](revision_cambios_en_cuadrados_finitos/prueba.log)
incluye 59 rectángulos para $2\le a\le60$ y 120 transferencias
para $3\le a\le17$ y $1\le d\le a-2$, con 21 838 400 celdas
sumando ambas opciones. Se reproduce en Python 3.10 o posterior
con aserciones activas.

~~~sh
python3 -B revision_cambios_en_cuadrados_finitos/prueba.py
~~~

## Segunda vuelta

Revisé nuevamente la transferencia y la protección.
El autor usa propagación por máscaras binarias y sí ensaya
los cuadrados completos colocando rellenos fijos, también
con el exterior inmediato totalmente marcado.
Reproduje su registro para los 55 pares y 69 rectángulos
de ocho marcas. Los controles son auxiliares.
No encontré objeciones pendientes.
