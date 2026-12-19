# Revisión independiente de las dos construcciones de un eje

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

Las dos pruebas de [RESULTADO.md](RESULTADO.md) son correctas. Producen pilas de un eje que borran solo R. La posición general en R se usa para que cada ficha tenga su propia clase y ningún anfitrión aparezca dos veces en una fila.

## Lugares, posiciones ausentes y puntos libres

En una fila, cada lugar positivo tiene un punto de L de su peso y, si se llena con una ficha, ese punto es su anfitrión efectivo. Los anfitriones usados son distintos. Los puntos de L que quedan completan los lugares positivos desocupados del peso que corresponda. Cada lugar cero con ficha representa el punto exterior solo. Los lugares cero sin ficha desaparecen de la fila.

Un mismo prefijo de lugares tiene la misma masa de base en dos filas. Si `l'` es un corte propio de la fila posterior, entonces `0 < l' < W'`. Con diferencia de fichas en `[0,δ]`, la masa del prefijo en la fila anterior cumple `0 < l' ≤ l ≤ l'+δ < W'+δ`, donde `W'+δ` es su masa total. Por tanto el testigo sigue siendo un corte propio aun si hubo lugares cero vacíos. Los puntos libres de pesos ajenos a los tipos de base ocupan lugares con masa fija. Los de un peso usado pueden completar lugares desocupados.

## Dos pesos de base

Poner primero el punto que pesa distinto deja todas las fichas del mismo peso. Los extremos de los tramos del lema binario encajan. En `m=b` ya se usan las `a` dobles centrales. En `m=a` quedan solo dobles, con desplazamiento igual a la paridad de `b−a`.

En el primer tramo, al crecer la zona agrupada se agrega una posición a cada borde. Cada doble nueva se apoya entre dos casillas consecutivas de la fila superior. En el segundo tramo, cambiar la paridad desplaza las dobles una posición y quita exactamente una simple del lado hacia el que se desplazan. La simple disponible existe porque aún no se llegó al extremo del tramo. En el último se quita una posición por lado, y las nuevas dobles se apoyan entre dos dobles consecutivas de arriba. Las posiciones elegidas se entrelazan incluso si coinciden en un extremo. Por eso cualquier prefijo tiene una ficha más en la fila anterior o la misma cantidad.

La cota cuenta el cero entre los dos valores permitidos. Abarca dos pesos positivos con todos los pares alojados, un peso positivo con ausencias y la base cero sola. Los pesos de los puntos libres pueden ser otros. El caso de un solo tipo usa prefijos de la misma lista de lugares.

## Diagonales

Para filas `s` y `s+1`, las etiquetas activas de una tienen la paridad opuesta a las de la otra. Así, un empate entre etiquetas de lugares con distinto peso jamás empata dos fichas activas en esa transición. La elección del orden dentro de una etiqueta es libre. Tampoco hace falta un desempate particular entre los pesos de R.

Cuando un prefijo contiene la misma cantidad `i` de fichas en ambas filas, las dos listas son segmentos consecutivos de R corridos un punto. Se cancelan las fichas compartidas. Queda `a(r_{s+1})−a(r_{s+i+1})`, que está en la ventana por el orden débil desde el segundo borrado. Si la fila anterior tiene una ficha más, la diferencia es exactamente `a(r_{s+1})`. La etiqueta va de 0 a `2k−4`, lo que justifica la cota de `2k−3` copias por peso positivo.

## Control reproducible

[control_indep.py](control_indep.py) comprobó los conteos de prefijos extremos sobre 37.355 filas binarias con hasta 60 lugares. El control cubre todas las elecciones de posición de cada doble por sus extremos. También reconstruyó 1.000 pilas de cada construcción sobre configuraciones con 2 a 13 puntos exteriores, con fusiones, ausencias, empates y libres. Verificó las clases de las 7.452 etapas de cada lote y la inclusión de sus perfiles de escalera en la malla entera. Cero fallas. Estos controles complementan las pruebas escritas.

Desde la raíz, asigná a `COLA` la ubicación de `cola.py`.

```sh
python3 "$COLA" --gb 1 --nombre revisar -- python3 -B avances-2026-12-07/rl/control_indep.py --tope 90
```
