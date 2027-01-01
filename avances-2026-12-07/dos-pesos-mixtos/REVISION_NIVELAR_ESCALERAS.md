# Revisión de Nivelar escaleras de exteriores con pesos distintos

30 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones a
[Nivelar escaleras](NIVELAR_ESCALERAS.md), NDE1, incluida la
reducción de la reserva del §5.

## 1. Celdas nuevas y alturas

En cualquier intervalo de altura final constante, si hay aporte
nuevo en alguna de sus abscisas, en la abscisa extrema derecha
también lo hay porque la altura inicial no crece.
Para una celda que acaba de entrar en el tablero no hay marca
anterior alcanzable. Cualquier marca de la misma capa o de
una posterior alcanzable desde la celda tiene suma de coordenadas
al menos igual a la de su destino asignado, por las dos
monotonías de $M$. Se cuenta también el valor de $M$ en
abscisas sin celdas nuevas. Esto permite tratar directamente
el caso de una columna que recibe altura cero.

La escalera creada sobre la línea distinguida da la suma de
$T_L$ y del producto $[d][w_L]$ porque los intervalos
$[H_i,H_i+b_i)$ particionan $[0,w_L)$. El resto de los grupos
aporta su producto sin incluir todavía sus términos de rango
dos. En la primera separación de un grupo, cada nuevo extremo
queda retrasado respecto al anterior en a lo sumo la suma de
los pesos distintos del primero. Al colocar un peso máximo al
comienzo, esa cota es $\rho(G)$.

## 2. Intercambios

Con $r$ fijo cada intercambio deja el mismo perfil de alturas
en la pareja al final del paso. La columna que retrocede
horizontalmente en el paso siguiente es la que ha quedado a la
izquierda dentro de la pareja y participa en el nuevo intercambio.
Su ganancia vertical es $c$, suficiente para compensar el
retroceso por el ancho del punto ya cruzado. En el ancho de
$j$ antes del intercambio el extremo derecho avanza y la altura
no baja. La diferencia con la contribución de los dos productos
ordinarios se recalcula con el recorte inferior izquierdo.
Su desplazamiento hasta la esquina superior derecha suma
$b_r+c-b_r=c$. Así se obtiene exactamente (2).

Para el cambio de $r$ a $r+1$ sea $B_i=\sum_{h=1}^i b_h$.
En el prefijo las posiciones de los extremos antes de restablecer
el orden son $b_r+B_i$ con $1\le i<r$, pues la primera pareja
es un solo intervalo. Si el nuevo extremo de una celda está
en $B_i$ con $i<r$, había por tanto un extremo a $b_r$
unidades a la derecha de $B_i$ y el primero que cubría la celda
no estaba más lejos. El crecimiento vertical allí es $c\ge b_r$.
El resto del prefijo se fusiona con el ancho de $r+1$ sin
pérdida de altura ni retroceso. El razonamiento también da el
contacto con la capa ordinaria final.

## 3. Reserva y escalera final

Solo los primeros intercambios de los grupos distinguidos
necesitan la cota de los otros $\rho$. Las entradas, salidas
y demás intercambios pueden usar pesos iguales al mayor de los
exteriores. La elección de $p$ solo utiliza su simplicidad.
Las capas de remate conservan cada intervalo y añaden por cada
par de exteriores su producto rectangular. Cada par que pertenece
a una línea procesada se había descontado una vez por (2).
Cada línea no procesada es una pareja y su término ya es ese
producto. Para el umbral uniforme, si se distingue un grupo
de $\rho$ máximo, cualquier otro tiene $\rho\le K/2$ por
disjunción, de donde se obtiene la cota entera del enunciado.

## 4. Control auxiliar

Antes de consultar el programa de la nota implementé y ejecuté
el [control independiente](revision_nivelar_escaleras/prueba.py).
Verifiqué la monotonía de los dos perfiles por abscisa en 5456
listas de longitudes entre dos y seis y anchos de uno a cuatro.
En 112 tableros completos comparé además los histogramas por
recurrencia de edades con los términos de las transversales,
calculados por numeradores desde grado cero. En una parte de los
ejemplos se permite procesar también una pareja exterior libre.
El mismo cálculo la inserta y la cancela.
Se recorrieron 531 662 celdas. En el conjunto de los controles
hubo 93 429 capas, de las que 54 usaron la mejora del §5 con un
primer intercambio que requirió más que el peso exterior máximo.

El [registro](revision_nivelar_escaleras/prueba.log)
se reproduce con Python 3.12 y aserciones activas.

~~~sh
python3 -B revision_nivelar_escaleras/prueba.py | diff - revision_nivelar_escaleras/prueba.log
~~~

En segunda lectura consulté también el programa de la nota
y reproduje su registro.
