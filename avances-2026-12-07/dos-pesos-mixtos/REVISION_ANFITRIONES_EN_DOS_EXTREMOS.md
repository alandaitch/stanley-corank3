# Revisión de Anfitriones en dos extremos

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura y comprobación de las transiciones

Revisé [Anfitriones en dos extremos](ANFITRIONES_EN_DOS_EXTREMOS.md), con atención especial a su §5. Las dos condiciones de (1) dan (3) tomando las capacidades iguales a $K$, sin retiros. Con $r\ge2$ se obtiene $D>K$. Para los pesos acotados separadamente, $D\ge rH+L-1$ también implica $D>L$.

En los §§2 y 3 comprobé que el orden de las dos listas conserva el anfitrión para la fila siguiente. La reserva se coloca en el extremo alto actual, que será bajo. Es un bloque ordinario completo por la condición sobre las ternas de centros. La suma de relleno ordinario requerida en cada posición está acotada por el extremo superior de (4) menos las masas de los anfitriones hasta esa posición. En la lista baja se puede usar el límite $E$ también para la posición inicial. Los incrementos de esas cotas sobre el relleno son no negativos, pues cada aumento de $E$ paga al anfitrión nuevo. El primer bloque alto puede requerir la propia reserva y se cuenta dentro del presupuesto. El posible exceso al rebasar una cota inferior entera con un bloque de masa a lo sumo $L$ es $L-1$. Si en el último paso faltara relleno, se agotaría todo el presupuesto de ambas listas sin alcanzar la cota inferior de una de ellas, contradicción con (3).

En el §4 medí las coordenadas desde el mismo extremo físico en ambas palabras. Un centro que pasa de bajo a alto conserva su prefijo de pesos de centros. Al pasar de alto a bajo se le anteponen $W$ unidades de ese tipo. En ambos casos el intervalo abierto prohibido queda en el interior del bloque antiguo del mismo centro, por las desigualdades de (4) y los dos límites inferiores de $W$. Una retirada no suprime un elemento del prefijo de un centro conservado, porque solo se retiran sufijos. Cada bloque retirado prohíbe a lo sumo un intervalo abierto de longitud uno con extremos enteros. La condición de las ventanas se sigue en ambas direcciones de lectura.

## 2. El primer valor de la torre y el §5

En la primera vuelta pedí explicitar las salidas de [Tres colas](TRES_COLAS.md) que usan resultados anteriores a las torres por corridas. La versión de la segunda vuelta recoge esas referencias y el desempate necesario para usar Cuatro bordes. Verifiqué la siguiente propiedad de las construcciones citadas. Si $S$ es la lista de tamaños de los rayos de $q$ distintos del común, se puede empezar la torre de $q$ con $j_1=\max S-1$. La lista es no vacía por el rango de $Q$.

- En [Dos prefijos](PREFIJOS_DOBLES.md), §5, el primer rayo es el mayor de $S$.
- En [Torres por corridas](TORRE_POR_CORRIDAS.md), §2, si $\max S\ge3$ el algoritmo empieza en $j=\max S-1$. Hay fichas y tanto una corrida completa como una tanda empiezan por $j$. Si el máximo es dos se empieza con $1,0$, y para máximo uno solo hay ceros. Este es el algoritmo de la pared de $q$ en [Dos colas](DOS_COLAS.md), §6, y en Tres colas, §§3 y 8.
- Las torres mixtas de [Rayos](../../avances-2026-11-29/rayos/RESULTADO.md), §10, empiezan por el máximo de los valores en su tramo alto. Si no hay tal tramo, los rayos truncados son los originales y se ordenan de mayor a menor antes de los descensos. Esto cubre [Salto extremo](SALTO_EXTREMO.md), [Tríos tardíos](TRIOS_TARDIOS.md) y [Cuartetos tardíos](CUARTETOS_TARDIOS.md).
- En [Cuatro bordes](CUATRO_BORDES.md), §§5 y 7, el orden de los dos centros se decide por los rayos máximos fuera del común, compatible con el desempate del texto. La pared de $q$ conserva el final común y se puede empezar por el mayor de los valores. Se ordenan primero los de al menos tres, o se empieza por dos cuando es el mayor valor. Si todos son menores, se pueden poner las parejas $1,0$ antes de los ceros restantes.

Por el lema 15 de Rayos, la longitud en $X$ antes de dilatar y trasladar es $n-1-j_1$. Las columnas vacías del caso de final común vacío se eliminan al final de la lista. Como la recta de $q$ con el tercer centro no coincide con el rayo común, la longitud tras dilatar es a lo sumo $D-h$. La sección con $X<a$ se obtiene de la arista de [Cubo](../h-salto/CUBO.md) y su coordenada $Z$ es menor que $D$. En la otra sección el grado de la pared antes de trasladar es a lo sumo $D-2$, incluso en presencia de esquinas defectuosas. Se deducen las tres cotas de (5).

Si el intervalo de cortes de (5) no contuviera un corte, sus al menos $b+1$ enteros quedarían dentro de un mismo bloque. El extremo final del bloque de $p$ no sobrepasa el extremo superior del intervalo y el comienzo del bloque de $q$ no es menor que el inferior. No cabe estrictamente en ninguno y un bloque ordinario tiene masa a lo sumo $b$. Esto da la inclusión que inicia la fila dos.

## 3. Programa independiente y segunda vuelta

Antes de consultar el programa del autor escribí [prueba.py](revision_anfitriones_en_dos_extremos/prueba.py). El [registro](revision_anfitriones_en_dos_extremos/prueba.log) se reproduce desde su carpeta con

~~~sh
python3 -B prueba.py
~~~

El control genera 3000 sistemas de masas con capacidades variables. Retira sufijos cuando todos los pesos futuros lo permiten, incluso sin ordenar los pesos, y mantiene los dos primeros centros en la fila dos. Recorre todas las ventanas y para cada $X$ admisible en (5) comprueba el caso de mayor $Z$, que implica los demás. Junto con los ejemplos geométricos se verifican 195 608 ventanas y 216 916 puntos de las fronteras de (5).

Construí además doce ideales para bases colineales y dieciocho para bases uniformes de rango tres con peso común. En los segundos se parte de las dos paredes y la arista de Cubo, con rayos de tamaño uno y dos y con tamaños del rayo común de cero, uno o dos. Después se agregan las capas de la tercera fila del orden de centros. Se comprueban el cierre por divisibilidad de 121 631 monomios y la pureza de cada ideal completo. Para el vector objetivo se cuentan por soporte y cardinalidad todos los subconjuntos generadores de la expansión. Concuerdan los 940 coeficientes.

En la segunda vuelta releí los argumentos, consulté el programa del autor y reproduje su registro sin diferencias. No quedan observaciones pendientes. Los controles de resultados anteriores como Tres colas siguen siendo dependencias del teorema y no se repitieron en esta revisión.
