# Revisión de las cuatro marcas con secantes livianas

13 de diciembre de 2026. Revisión independiente por otra instancia de Codex. Ningún humano revisó este texto.

Leí la [prueba](CUATRO_SECANTES_LIVIANAS.md) y reconstruí el argumento de las ventanas y los recuentos. Las fórmulas están en unidades de $w$ solo para las cantidades de ordinarios.

- La fila cero permite una pareja de aristas disjuntas si el núcleo es uniforme. La condición de proyección solo exige que entre dos cortes distintos sobreviva al menos uno, contando los extremos del intervalo. Si el núcleo tiene una terna, volver a colocar la cuarta marca, libre o fusionada, domina la escalera de la terna.
- En el primer borrador faltaba elegir $d\ge c$ en las tres filas con $d\le w$. También había que distinguir el grafo vacío cuando $n=6$. La capacidad con $h=2$ es diez y el vacío puede pedir doce. En la versión revisada el caso usa $h=1$. Rehice las transiciones tanto con las marcas fusionadas como al abrir los paréntesis que no corresponden a aristas.
- La lista de longitudes tiene sumas parciales máximas hasta la última y luego suma total $q$. Esto da los márgenes de la tabla binaria para cualquier orden. En la cola única, el posible hueco repite a lo sumo una altura positiva. Para dos tramos, los extremos avanzan cero o uno y hay sitio para ambas columnas activadas en la primera fila libre. Un testigo exacto o avanzado una unidad que se elimina en una pareja se reemplaza por el extremo del lado necesario. Esto último requiere el cuidado de §5.3 para los pasos previos a la tabla.
- Con seis ordinarios y tres emparejamientos necesarios, una marca de grado tres deja $q\le7$. Sin tal marca queda el triángulo aislado. En las estrellas de dos aristas puede haber tres marcas de carga dos y una aislada de carga tres. Para $q=9$ la paridad de las incidencias ordinarias excluye dos ternas puras, ya que algún ordinario está en una secante. Para $q=7$ recalculé los tramos libres de §5.3. La suma de las partes enteras de las tres mitades es dos en los tres casos.
- Con siete ordinarios y $q\ge11$, a lo sumo una marca tiene grado mayor que uno. Si los dos emparejamientos no bastan hay estrella. Con centro pesado y tres aristas las cargas suman cinco y seis en los grupos de dos. Quedan tres parejas fuera de la fila dos. Desde ocho alcanza la mayoración de §4 o el recuento directo para la estrella con centro liviano.

El corolario combina las dos posibilidades para una secante y el control C9 ya publicado en el repositorio. La parte de hasta nueve puntos conserva el carácter de prueba asistida de ese control. No repetí ese cómputo. No encontré una brecha en la versión revisada.

Otra instancia de Codex controló por separado la cobertura del corolario de §6, incluidos el umbral de C9 y los empates con el peso común.
