# RLω falla con todos los pesos de L iguales a 2 y todos los de R iguales a 3

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** Existe un matroide simple de rango 3 con una recta `L`, con `R` en posición general y con todas las rectas de pares de `R` alojadas en `L`, tal que esos pesos no admiten ninguna pila de recta fija. Esto refuta [RLω, §6.14](../../avances-2026-12-04/w2-fichas/RESULTADO.md). En estos mismos ejemplos hay pila de un eje por LU (§6.3 del mismo documento). Allí el orden de las clases puede cambiar en cada etapa.

La demostración es de existencia. Se puede tomar `n = 2^42`, `C = 2^18`, `q = Cn`. Los tamaños se eligieron para simplificar las cotas.

## 1. Modelo aleatorio

Coloreamos cada arista de `K_n` en forma independiente y uniforme con uno de `q` colores. Llamamos propio al coloreo si no repite color en aristas incidentes. Al exponer las aristas una a una, como máximo `2(n−2)` colores están prohibidos. Por tanto

```
P(propio) ≥ (1−2/C)^(n(n−1)/2) ≥ exp(−2n²/C).
```

Usamos `log(1−t) ≥ −2t` para `0 ≤ t ≤ 1/2`.

Con un coloreo propio tomamos los vértices como puntos de `R`. En `L` ponemos un punto por color, incluso los no usados. Las otras rectas de tamaño al menos 3 son los dos extremos de cada arista junto con su color. Completamos los pares restantes con rectas de dos puntos. Cada par pertenece a una sola recta por la condición de coloreo propio. Es un espacio lineal de rango 3.

Fijemos los órdenes `σ` de los vértices y `ω` de los colores. La fila de un vértice registra, en orden `ω`, los colores de sus aristas a vértices posteriores. Hay una clase por color. Su peso es 5 si el color aparece y 2 en otro caso. Vemos la fila como un recorrido desde 0 con pasos de 2 y 5. Sus cortes son los extremos de paso interiores.

La ventana hacia la fila siguiente es 3. Si la primera fila tiene un paso de 5 que empieza en `b` y la segunda tiene un corte en `b+1`, el anidamiento falla. No hay corte de la primera en `[b+1,b+4]`.

## 2. Dos recorridos independientes

Consideremos dos filas consecutivas con `m` y `m−1` aristas hacia adelante, ambas con al menos `n/2`. En el modelo original las aristas de filas distintas son disjuntas como conjuntos de aristas. En particular son independientes. Esta afirmación se usa **antes** de imponer que el coloreo sea propio.

Si pedimos sólo que los colores de cada fila sean distintos dentro de esa fila, sus dos conjuntos son subconjuntos uniformes independientes de los tamaños indicados. Reproducimos esta distribución con dos sucesiones independientes de `q` ensayos de Bernoulli, con probabilidades `p=m/q` y `p'=(m−1)/q` de paso largo. Condicionamos a tener exactamente `m` y `m−1` pasos largos. Cada total pedido es una moda binomial, como se comprueba dividiendo probabilidades consecutivas. Su probabilidad es al menos `1/(q+1)`. Deshacer ambos condicionamientos cuesta a lo sumo un factor `(q+1)²` en una cota superior. La probabilidad original de tener dos filas sin repeticiones y anidadas es a lo sumo esta misma cota.

En las sucesiones sin condicionar, las dos probabilidades de paso largo están en `[1/(2C),1/C]`. Prolongamos ambas sucesiones con ensayos independientes si hace falta. Hasta la coordenada `2q` siempre alcanzan los primeros `q` pasos.

**Lema de bloque.** En cada intervalo de coordenadas `[x,x+4C)`, con `x` múltiplo de `4C` y `x+4C ≤ 2q`, la probabilidad de la falla anterior es por lo menos `1/4096`, aun conociendo los recorridos hasta su primera llegada a una coordenada mayor o igual que `x`.

*Prueba.* Las posiciones de llegada `a,d` están en `[x,x+4]`. Los ensayos posteriores de cada recorrido son frescos. Pedimos los siguientes sucesos sobre los próximos `3C/4` pasos, numerados desde cero. Aun si todos fueran largos, estos pasos terminan a más tardar en `x+4+15C/4 < x+4C`.

- En el primero, un solo paso largo, en un índice `j` con `C/4 ≤ j < C/2`. Empieza en `b=a+2j`.
- En el segundo, si `d` y `a+1` tienen la misma paridad, todos los pasos son cortos. En otro caso pedimos exactamente un paso largo, con índice entre 0 y `C/8−1`.

El paso largo del segundo recorrido, si lo hay, termina a más tardar en `x+C/4+7`. A partir de ahí se visita cada coordenada de la paridad de `a+1` hasta al menos `x+3C/2`. En particular se llega a `b+1`, que está entre `x+C/2+1` y `x+C+3`. Es un corte propio. El primer recorrido salta desde `b` hasta `b+5`, dentro del bloque.

En el primer recorrido hay `C/4` opciones disjuntas para el índice. La probabilidad es al menos `(1/8)(1−1/C)^C`. En el segundo hay `C/8` opciones o se piden todos cortos. La probabilidad es al menos `(1/16)(1−1/C)^C`. Como `(1−1/C)^C ≥ 1/4` para `C ≥ 2`, el producto es al menos `1/2048`. Basta la cota más débil `1/4096`.

Al alcanzar el borde derecho en ambos recorridos ya se sabe si ocurrió el suceso del bloque. Los pasos que siguen a esas dos llegadas son independientes del pasado. ∎

Hay `n/2` bloques. Multiplicando las cotas condicionales, la probabilidad de evitar esas fallas es a lo sumo `exp(−n/8192)`. Luego una pareja de filas del modelo original tiene colores distintos dentro de cada fila y pasa la transición con probabilidad a lo sumo `(q+1)² exp(−n/8192)`.

## 3. Todos los órdenes

Usamos las parejas de filas `(1,2),(3,4),…,(n/2−1,n/2)` en el orden `σ`. Hay `n/4` parejas independientes y la última fila tiene `n/2` aristas hacia adelante. Cualquier pila de recta fija de un coloreo propio pasa todos esos controles. Por unión sobre los órdenes,

```
P(propio y admite recta fija)
    ≤ n! q! (q+1)^(n/2) exp(−n²/32768)
    ≤ exp((q+3n/2) log(q+1) − n²/32768).
```

Con los valores elegidos, `q=2^60` y `log(q+1)<61`. Dividiendo el exponente por `n`, se tiene

```
61 (2^18 + 3/2) − 2^27 < −2^25 = −2n/C.
```

La cota superior es estrictamente menor que la cota inferior para un coloreo propio. Algún coloreo propio carece de pila de recta fija, incluso permitiendo cualquier orden inicial de los vértices. ∎

**Consecuencias.** Un orden que satisface HI daría una pila de recta fija para estos pesos por (F). Se pueden insertar los colores no usados en cualquier lugar, pues no afectan las diferencias de fichas. En efecto, en cada prefijo la masa común de base se cancela y la diferencia entre cortes del mismo índice es 0 o 3. Así, esta prueba también refuta HI. El argumento específico de HI da una cota de tamaño mucho menor. Permanecen abiertas RL, GP y la conjetura general de Stanley.
