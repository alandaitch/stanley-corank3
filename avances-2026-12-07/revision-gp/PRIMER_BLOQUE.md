# Dos pesos fuera de una recta. Primer bloque

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

Sea `N=L∪R` simple de rango 3, con R en posición general. Los pesos de R son `A>B`, salvo donde se diga lo contrario. Revisé qué se puede extender de [BINARIOS](../pesada/BINARIOS.md) y [EXCEPCIÓN](../excepcion/RESULTADO.md).

## Cota de la diferencia con emparejamientos máximos

**Proposición.** Supongamos que, para cada anfitrión, todos los exteriores salvo a lo sumo uno forman parejas en sus rayos. Si cada anfitrión pesa al menos `A−B`, existe una pila anidada de un eje. Los libres pueden pesar cualquier cosa. En particular, si los dos pesos exteriores son enteros consecutivos, los pesos de L son arbitrarios en este régimen.

**Prueba.** Se borran los anfitriones primero, con la clase residual de L al final. En cada fila van todas las parejas y luego el suelto si existe. Cada pareja se codifica por la cantidad de puntos de peso A, un número de `0,1,2`. Un corte tras `j` parejas pesa `2jB+(A−B)S_j`, con `S_j` el prefijo de esos números. Son los únicos cortes dentro de la masa exterior. Además, si queda L, el corte de masa exterior total existe. Basta ordenar las filas para que, entre sucesivas, todos los prefijos de puntaje difieran en cero o uno en sentido anterior menos posterior.

Si la cantidad exterior es par, la suma de puntajes es fija. Retirá al inicio las parejas puras del tipo mayoritario dadas por la diferencia fija entre los números de parejas de puntaje 2 y 0. En el resto hay igual cantidad de 2 que de 0. Con `t` parejas de cada tipo puro, usá `(20)^t` seguido de 1. Ordená `t` de mayor a menor. Los desvíos de (S_j) frente a la recta de pendiente uno son +1 en los prefijos impares del bloque inicial y cero en los demás. Esto da la cota.

Si la cantidad exterior es impar, cada fila tiene un suelto y el mismo número de parejas. Retirá un prefijo común de parejas puras mayoritarias hasta que las dos posibles sumas para el tramo restante de longitud `n` sean `n+1,n` o `n,n−1`. Esto se obtiene restando tantas parejas mayoritarias como indique el mínimo exceso de los dos totales sobre la longitud, en valor absoluto. Si son `n,n−1`, complementá los puntajes `a↦2−a`, aplicá el algoritmo para `n+1,n` e invertí el orden de las **filas**. Se conserva la diferencia de prefijos requerida.

Para el total `n+1`, reservá un 2 al final. El resto se equilibra con bloques `20` y unos. Para el total `n`, usá bloques `02` y unos. Si `n` es par, la parte equilibrada de `n+1` tiene longitud impar, de modo que dispone de un 1. Poné ese 1 antes de los bloques. Si `n` es impar, reservo un 1 antes de los bloques de la familia de total `n`, que es la que tiene longitud impar. En ambas familias van los otros unos tras los bloques. Ordená las filas de total `n+1` por cantidad decreciente de bloques `20`. Luego las de total `n` por cantidad creciente de bloques `02`. Dentro de cada familia, los desvíos dan la diferencia pedida. Al cruzar de familia, los desvíos +1 y −1 alternan en paridades opuestas, incluido el último 2. Nunca se suman en un mismo prefijo. Las diferencias vuelven a ser 0 o 1.

Los testigos están al final del mismo número de parejas. El corte de masa exterior total, cuando se necesita, coincide. Se completa por [la unión al máximo](../iguales/RESULTADO.md) y se anteponen los libres por E2. Esto cubre también el caso con una sola familia de suelto o con un solo anfitrión. ∎

La condición usa emparejamientos máximos, no completados ficticiamente. Al abrir una pareja ficticia aparece un corte de índice impar que esta prueba no compara.

El [control independiente por puntajes](control.py) recorrió 35.139 perfiles, 31.980 transiciones y 954.070 prefijos, con hasta 80 exteriores. Las diferencias fueron cero o uno en todos los casos. [Registro](control.log).

## Dos cadenas exactas desde los perfiles

Para cada anfitrión escribí `(p_AA,p_AB,p_BB)`, su vector de números de pares por tipo. Si esos perfiles pueden cubrirse con dos cadenas en el orden componente a componente, vale Stanley para pesos arbitrarios de L. El mismo argumento vale con más de dos pesos de R si se lleva una coordenada por tipo de par.

En cada cadena, el anfitrión de perfil máximo es el primero que se incorpora. El [núcleo de los dos centros](../../continuacion-ponderada/local/CICLOS_DE_DOS_CENTROS.md) permite fijar órdenes adecuados de sus rayos para ambas paredes. En las demás filas de cada cadena se hereda ese orden, refinando por separado los pares de cada tipo. Se conservan listas anidadas de pares de cada tipo según su cantidad. Las identidades de igual peso se asignan de nuevo en cada fila para realizar sus clases verdaderas. Los cortes del perfil mayor están en el menor, sin desplazamientos. Se aplica [el pegado de dos listas](../../continuacion-ponderada/raiz/DOS_LISTAS_EN_UNA_RECTA.md), por lo que ningún peso de L necesita ser grande. Una sola cadena es el caso previo de [IGUALES](../iguales/RESULTADO.md). Una excepción exterior da dos cadenas por el indicador de si el excepcional se empareja o no.

## Obstrucción al borrado inicial de todo L

La cota de BINARIOS no puede reemplazarse por `A−B` manteniendo el borrado inicial de **toda** L para perfiles arbitrarios. Hay un ejemplo con `A=21`, `B=20`, ocho exteriores de cada peso y tres anfitriones de peso 1. Los pares de los tres anfitriones son respectivamente:

```
8–9, 10–11, 12–13, 14–15
0–2, 1–3, 8–10, 9–11
0–1, 2–3, 4–5, 6–7
```

Los exteriores `0,…,7` pesan A. Cada lista es un emparejamiento y ninguna arista se repite, lo que define una geometría de rango 3 en la que R está en posición general. Cada perfil contiene cuatro parejas homogéneas y sus cantidades de AA son 0, 2 y 4.

Mirá la transición entre los dos últimos anfitriones de una pila que borrara toda L primero. La fila anterior contiene un punto residual de L y la posterior contiene solo rayos exteriores. Todo corte posterior de índice exterior `j` debe compararse con otro de igual índice. El peso de un prefijo es `20j+α+ε`, con `0≤α≤8` el número de puntos de peso A y `ε∈{0,1}` la contribución residual de L. Entre índices distintos hay una diferencia de al menos 11, mayor que la ventana 1. Cada fila pierde exactamente cuatro índices exteriores propios, uno dentro de cada pareja. Como se necesita inclusión de los índices presentes y las cantidades coinciden, las parejas quedan en las mismas posiciones en las dos filas.

Al menos dos parejas alineadas tienen tipos puros opuestos, porque la diferencia de cantidades AA es al menos dos. Incluí los bordes de índice 0 y 16 con diferencias 0 y 1, respectivamente. En todos los cortes de la fila posterior, elegí un testigo anterior con diferencia en `{0,1}`. Entre índices crecientes la contribución `ε` del testigo nunca retrocede, aun permitiendo poner la clase de L en cualquier posición. Pasar una pareja AA anterior alineada con BB posterior hace crecer la diferencia en al menos 2, imposible. Pasar una BB anterior alineada con AA posterior exige incrementar `ε` para compensar el descenso de 2. Solo puede suceder una vez. Esto hace imposible la transición final.

El mismo ejemplo bloquea el pelado de todo L por dos cadenas CW con L última y base R sola. Alguna cadena tiene dos de esos anfitriones. Dentro de esa cadena habría que alinear tipos opuestos sin el incremento de `ε`, pues los cortes son de masas exteriores. El caso Stanley sigue cubierto, por ejemplo por H2, ya que los anfitriones pesan 1. La obstrucción ataca el orden de borrado y explica por qué hace falta usar exteriores o una construcción virtual en una prueba general.
