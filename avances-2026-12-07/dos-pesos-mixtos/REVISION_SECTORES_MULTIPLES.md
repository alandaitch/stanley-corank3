# Revisión independiente de la inserción por sectores con varios centros

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura

Revisé [Sectores múltiples](SECTORES_MULTIPLES.md) sin consultar el programa del autor.
La pertenencia de los centros al complemento de la imagen garantiza que ningún ausente exterior entra al centro.
El criterio A detecta exactamente los fallos de cierre.
Si las etiquetas difieren en el cuadrado de A, el vértice opuesto no tiene preimagen.
Una preimagen por el tercer eje forzaría ese color en el vértice de partida.
Las otras dos preimágenes posibles tienen la etiqueta equivocada.

La contribución de un centro al complemento de la imagen en grado $l$ es la diferencia de tamaños de su cono en dos grados consecutivos.
Los tamaños se suman por disjunción.
El cálculo no exige que las regiones exteriores estén conectadas.

B decide la pureza después del cierre porque solo se deben prolongar los elementos de $J$ que antes faltaban y tienen grado a lo sumo $d$.
Para la condición con etiqueta, un maximal trasladado que cubra $\psi(v)$ debe partir de un maximal que domine a $v$.
Si $v$ faltaba y pertenece a $J$, ese maximal debe conservar la coordenada de su etiqueta.
Pedí explicitar que aumentar esa coordenada implicaría la pertenencia de $\psi(v)$ a $J$.
Por monotonía se conserva la etiqueta al bajar las otras coordenadas.
Si el primer inflado pierde una posición, la inyección impide compensarla en los pasos posteriores.
Revisé también el criterio para dos centros y la reducción al cubo finito.

## 2. Comprobación independiente

[Programa](revision_sectores_multiples/control.py) y [registro](revision_sectores_multiples/control.log).
Generé tres escalas crecientes con valores intercalados al azar y tomé la mayor para cada etiqueta.
Elegí máximos al azar y centros compatibles con el grado, la separación y la suma de masas.
Los ideales de entrada son combinatorios.
No presupuse que todos provinieran de geometrías.

Para $2\le d\le8$ se obtuvieron 4050 ensayos no vacíos.
De ellos, 2995 tenían al menos dos centros.
Calculé la escalera por rectángulos y los ideales por divisores.
Cotejé el perfil prescrito, A contra cierre y la conjunción de A y B contra pureza en grado $d+1$.
Al cumplirse ambas condiciones cotejé los inflados con la recurrencia hasta peso cinco.

Falló A en 2656 casos.
Tras A, falló B en 681.
De los 713 restantes, 414 solo dieron peso uno y 299 dieron los cinco pesos.
No hubo discrepancias con el criterio.

## 3. Segunda lectura

El autor incorporó la precisión del §4 y corrigió la notación.
Revisé el texto completo y su control, incluida la verificación directa de las parejas de centros.
Reproduje los dos registros.
Sin objeciones pendientes.
