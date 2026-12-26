# Revisión de Representabilidad y descenso de piezas rectangulares

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance y dictamen

Otra instancia del mismo modelo revisó [Piezas rectangulares](RECTANGULOS_TOTALES.md).
Los errores de ambas instancias podrían coincidir.
La primera vuelta incluyó lectura matemática y un control propio.
El revisor terminó ese control antes de leer el programa o registro del autor.

No hallé errores matemáticos en los §§1–6.
La prueba candidata es a mano.
La representabilidad usa el perfil de [Abanicos](ABANICOS_FERRERS.md), §5.
El descenso usa la perturbación de [Ciclos](DESCENSO_CICLICO.md), §4.
Se tomaron esos resultados como antecedentes.
La condición rectangular no exige que las piezas de la diagonal sean rectángulos.
No se prueba existencia universal.

## 2. Comprobaciones a mano

**Contribución exterior.**
Por monotonía, la unión interior $F$ es un ideal de orden.
Los triángulos del §2 que contienen una celda forman un intervalo de índices.
En efecto, la desigualdad de una coordenada selecciona un prefijo.
La otra selecciona un sufijo.
Si hay $r>0$ triángulos, se restan exactamente $r-1$ intersecciones.
Con $x_i=1$, la intersección correspondiente es vacía y $C_1=0$ sirve.
En el balance la corrección lineal exterior da $-nt$.
La corrección por los puntos también da $-nt$, incluidos los de peso uno.

**Huecos.**
En un entrante $(A,B)$, los dos segmentos empiezan en celdas vecinas de la celda sudoeste.
Si ambos empezaran dentro de una pieza ya comenzada, ambas piezas contendrían esa celda.
La rectangularidad obligaría a incluir $(A,B)$.
Basta entonces un segmento que recorra lados completos.
Para una sola esquina maximal solo se necesitan los dos casos extremos.
La inducción es válida porque primero descompone los huecos de la masa considerada.
Así una cancelación a la misma masa no produce dependencia circular.

**Coordenadas.**
Para $y,z$ sirven filas y columnas completas hasta la esquina de la pieza.
Para $x$ verifiqué las posiciones del rectángulo noreste en el §4.
Si falta la celda noreste, una vecina disponible da un lado completo.
Por ejemplo, la pieza del norte empieza justo arriba del sitio.
Acaba a su derecha porque allí falta la celda noreste.
Si existe esa celda, su pieza ocupa cero o una de las dos vecinas.
Con cero se usan ambos lados y con una se usa la otra pieza.
La suma transversal crece hasta llegar a una de las esquinas maximales.

**Descenso.**
Para enteros $a<b$, la pertenencia de $i$ al intervalo de extremos reducidos equivale a
$$
 a\le(i+1)D-1<b .
$$
Por tanto la misma celda testigo funciona simultáneamente para todas las piezas.
Se conserva la cobertura de la proyección y la disjunción.
La representabilidad asegura que cada lado original supera $D$.
Como cada sitio particiona los puntos, la etiqueta reducida se calcula desde su primera coordenada.
El muestreo conserva el orden de las celdas y las etiquetas conservan el orden débil.
Las columnas exteriores completan la partición sin introducir sitios.

**Ciclo estricto.**
En el §6 las alturas de las tres franjas son $C+D+X,C+D,D$.
La lista de huecos es $A+B,B+X,C+X,D+X$.
La suma y resta del balance (2) recuperan las dos rectas largas y los cuatro pares.
Para el ausente $(X,A,C)$, el primer lado tiene dos sitios porque $D>C$.
Los otros tienen uno cada uno.
Los ganadores sucesivos son el segundo, el tercero y el primero en las comparaciones cíclicas.
La cuenta de potencias para la representación única de 129 es correcta.
El ejemplo permite ciclos incluso cuando todas las piezas interiores son rectángulos.

## 3. Control independiente

El [programa](revision_rectangulos_totales/revisar_rectangulos.py) produjo el [registro](revision_rectangulos_totales/revisar_rectangulos.log).
Ejecute con Python 3.10 o posterior y las aserciones activas.

~~~sh
python3 -B revision_rectangulos_totales/revisar_rectangulos.py
~~~

Se eligió cada conjunto no vacío de sitios interiores posibles.
Para cada celda cubierta se buscaron todas las esquinas dominantes de etiqueta mínima.
La monotonía obliga a adjudicar la celda a alguna de ellas.
Se recorrieron todos los desempates y se exigieron rectángulos por área y extremos.
No se contaron las formas de llenar el exterior.

| $n$ | Adjudicaciones | Con piezas interiores rectangulares |
|---|---:|---:|
| 3 | 1 | 1 |
| 4 | 8 | 8 |
| 5 | 102 | 87 |
| 6 | 3207 | 1826 |
| 7 | 296984 | 80551 |

Para cada partición rectangular interior se calculó el numerador por intersecciones de cajas.
Se comparó con el balance de la nota.
Se generaron sumas desde las masas con coeficiente neto negativo en (2).
Todas las coordenadas de sitios y todos los lados aparecieron entre esas sumas.

También se hicieron 744 descensos por la perturbación de la nota.
Se usaron tres a cinco puntos con pesos de uno a tres.
Hubo 351 uniformes y 351 ejemplos con un punto exterior a una recta.
También hubo 42 casos de cuatro puntos según la construcción de [Subconjuntos](SECCIONES_SUBCONJUNTOS.md), §6.
Para estos últimos se exigió $a_2\le\min(a_0,a_1)$.
Se verificaron las piezas, su monotonía y el numerador antes y después de descender.

El ejemplo del §6 se verificó para 425 listas de pesos de uno a cinco.
Se usaron todas las que satisfacen las desigualdades del ejemplo.
También se probaron las 30 permutaciones válidas de $(16,30,24,31,28)$.
Para estas últimas se contó por separado la representación única de 129.
Los espesores son representables en el segundo eje en las 30.
En los otros dos ejes falla algún espesor.
Los controles finitos no se usan en las pruebas.

## 4. Segunda vuelta

El autor aclaró en el §1 que la matroide sin lazos de rango tres es $N$.
Se estudia el dual de $N$.
Revisé la redacción y el §6 definitivo.
Sin objeciones pendientes.

Leí después el [control del autor](control_rectangulos_totales.py).
Busca recubrimientos por rectángulos admisibles mediante máscaras de celdas.
Es suficiente comprobar la etiqueta de cada rectángulo en su extremo sudoeste.
Todas las demás etiquetas quedan entre esa y la del extremo noreste, que coinciden.
Los recuentos de particiones en los cinco tamaños coinciden con los del §3.
La repetición del control produjo el [registro publicado](rectangulos_totales.log).
