# Revisión de Puentes de pesos divisibles entre órdenes de las columnas

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [la nota](PUENTES_DE_PESOS_DIVISIBLES.md).
PPDV1 y PPDV2 se sostienen como candidatos a mano.

El centro simple elegido garantiza un rayo por exterior, además
del rayo de centros. El conjunto de pares que carga el incremento
de cada índice está particionado entre las listas, ya que cada
pareja tiene una única recta y solo los centros no simples
pueden intervenir en esos grupos. La descomposición (3)
y la conservación (5) se cumplen índice a índice. Al comparar
alturas en una lista se mueve también el ancho respectivo.

La relación (6) fija la altura completa de la banda y (7)
conserva el uso de centros simples por índice. Las comparaciones
horizontales de la primera altura, de las alturas $u$ y de
los sufijos o prefijos de $W$ conservan las sumas de coordenadas.
En la parte final las copias de $W$ caben enteras en el ancho
siguiente, aun si su altura total disminuye.

Al cambiar de orden se puede perder como máximo el ancho
saliente menos uno en la abscisa de la esquina.
En la primera variante la banda ordinaria compensa esta
pérdida con $v$. En la segunda la primera fila de rectángulos
de la cuadrícula tiene alto $b_*$ y al salir de la cuadrícula
se pierde a lo sumo $v-1$, nuevamente compensado. Al pasar de
la banda ordinaria a la lista o a la parte final el ancho
se conserva en cada columna. Los rectángulos nulos omitidos
no crean ningún contacto adicional.

La cota (8) cuenta por separado los usos que pueden recaer
en un mismo peso. Para el conjunto unitario $\{c\}$ se puede
tomar la palabra vacía en (6) y la suma de $K/c$ copias
para el puente, suficiente también si cabe emplear el puente
más corto.

### Control independiente

Preparé y ejecuté [un programa propio](revision_puentes_de_pesos_divisibles/prueba.py)
antes de leer los controles del autor. Tomé subconjuntos de
un plano afín de orden tres y asigné al azar direcciones a
centros o grupos libres. El programa obtiene el histograma
por coeficientes de cada transversal y calcula las edades
reales de las celdas a partir de las marcas.

El [registro](revision_puentes_de_pesos_divisibles/prueba.log)
abarca 162 casos, 845 listas y 925 049 celdas. Se usaron
605 cuadrículas y en 687 listas los anchos quedaron en un
orden distinto del inicial. Se reproduce en Python 3.10 o
posterior con aserciones activas.

~~~sh
python3 -B revision_puentes_de_pesos_divisibles/prueba.py
~~~

## Segunda vuelta

Revisé nuevamente los contactos entre las bandas y las cuentas
de centros, incluido el caso $u=v$. Reproduje el registro del
autor sin diferencias en 182 geometrías y 2 687 311 celdas.
Su control también compara el destino asignado a cada celda
con su distancia efectiva a una marca.

Los controles son auxiliares. No encontré objeciones pendientes.
