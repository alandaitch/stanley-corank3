# Revisión de Excepciones de divisibilidad en una recta

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [la nota](EXCEPCIONES_EN_UNA_RECTA.md).
EXUR1 se sostiene como candidato a mano.

Cada excepción de una lista distinta de $F$ está antes que
todos los demás elementos de su grupo. En efecto el orden
empieza por todas las excepciones, y sus parejas pertenecen
ya a $F$. Por tanto en las sumas de términos posteriores
no se usa ningún peso excepcional fuera de $F$.
El cómputo de parejas da $\sum_L u_{Li}=E_i$ aun con
rectas libres de dos puntos. De ahí salen la divisibilidad
del resto en $F$ y la cuenta exacta de las alturas
adicionales de cada columna. Una lista de base cero puede
omitir su altura inicial en algunas columnas sin modificar
esa cuenta.

En la última lista, desde una altura adicional la ventaja
vertical posible de la columna derecha es menor que $c$.
Cuando su ancho es menor que $c$, ambas columnas están
en el primer grupo. La diferencia de niveles de las
esquinas pertenece así a la clase de ese ancho módulo $c$.
Esto vale aunque se haya omitido la primera altura derecha.
En consecuencia la diferencia no supera el avance entre
las dos esquinas. El cambio de grupo desde una altura
inicial usa que la última del grupo izquierdo vale $d_F$.

### Control independiente

Preparé y ejecuté [un programa propio](revision_excepciones_en_una_recta/prueba.py)
antes de consultar el programa o el registro del autor.
Construí el tablero completo a partir de particiones de
las parejas exteriores, incluidas listas con varios grupos
de dos o más puntos. Probé entre cero y ocho excepciones,
y pesos de reserva de uno a seis. Calculé las distancias
por sucesoras en el conjunto y cotejé los destinos de las
capas de lista, el histograma total, las alturas y las
dos cotas de consumo.

El [registro](revision_excepciones_en_una_recta/prueba.log)
abarca 217 tableros, 1 822 202 celdas y 4 890 movimientos,
con 67 cierres de base cero. Se reproduce en Python 3.10
o posterior y con aserciones activas.

~~~sh
python3 -B revision_excepciones_en_una_recta/prueba.py
~~~

## Segunda vuelta

Verifiqué la identidad del histograma al dejar el centro
al final de cada recta. Para el centro simple elegido los
rayos individuales y la última masa dan exactamente el
tablero tras agregar $E_i$ en cada columna. Cada banda
rectangular cumple la entrada y la salida de RPDG3 y
la lista final solo necesita la entrada en sus columnas
no vacías. Los centros sobrantes pueden colocarse al pie
después de determinar las rotaciones. La suma de las
reservas pedidas queda dentro de (1).

Reproduje el registro del autor en 6 635 164 celdas con los
módulos de RPDG y PPDV en la ruta de importación.
Los controles son auxiliares. No encontré objeciones pendientes.
