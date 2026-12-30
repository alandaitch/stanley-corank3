# Revisión independiente de Frecuencias por intervalos de edades

30 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones a FPI1 y FPI2 en
[Frecuencias por intervalos](FRECUENCIAS_POR_INTERVALOS.md).
Las conclusiones sobre la interioridad usan coeficientes reales.
Las cuentas enteras en un tablero requieren además la reserva y
las correcciones correspondientes.

## 1. Interioridad

La unión de cuadrados de separación $p$ con marco regular de
paso $p$ mantiene todas sus cuentas al igualar sus lados por
repetición. Tomando un múltiplo también de $a$ se puede añadir
un marco de paso $a$. Los triángulos de separación $a$ están
contenidos en los de separación $p$ en las copias iniciales.
El coste del agregado y del cambio de contactos es proporcional
al lado. Dividir por la cantidad de copias hace desaparecer ese
coste.

Si $p=u+2$ en la inducción del §1, la diferencia entre las
dos ecuaciones de prefijos aporta $(u+2)w_{u+1}$ una vez
eliminadas las coordenadas conocidas. Esta alternativa cubre
también la eventual unión de dos intervalos sin intersección
en índices consecutivos. En la proyección del segundo criterio
las coordenadas desde $A$ están libres dentro del espacio del
rectángulo elegido porque $A\ge p$. Cuando $A=B$ esto sigue
dando un entorno en la recta. Aproximar los vértices del símplex
interior permite usar combinaciones finitas en ambos argumentos.

## 2. Las transversales

El límite superlineal de $F_a$ persiste tras quitar todas las
transversales con pesos menores por la cota fija sobre las masas
y la cantidad acotada de dichos puntos. La contradicción por
parejas mixtas usa que los dos conjuntos de puntos tienen más
que orden lineal de parejas internas en rayos distintos. Si un
punto de la clase mayor tiene solo una cantidad acotada de
vecinos de la clase menor fuera de su rayo, toda pareja de la
clase menor en rayos distintos usa al menos uno de esos vecinos.
Esto da la cota lineal imposible. Tras descartar $O(G)$
transversales todavía quedan cubiertos todos los índices de
positividad por tipos de frecuencia superlineal.

Para las proyecciones tardías, las incidencias de $X$ están
acotadas por $(k+2)V_A$. Cada punto de $X$ está en al menos
$e/(k+2)$ transversales. Fuera de un rayo con más de la mitad
de los puntos, cada uno de ellos requiere incluso orden $G$ de
incidencias. Se sigue que hay $o(t)$ parejas de $X$ en rayos
distintos, también cuando $t=o(G)$. El caso con un solo peso
grande y resto pequeño usa la cota fija sobre el número de puntos
de peso menor que $a$. Para las demás transversales, restar
bloques de tamaño $a$ dejando al final, si hace falta, un tamaño
de $a$ a $2a-1$ produce la proyección requerida. La parte que
alcanza $B$ sobrevive con coeficiente positivo por el límite de
$V_B/t$. En una cola acotada no puede haber ni un punto de $X$
cuando el exterior tiende a infinito.

## 3. Controles

Antes de consultar el programa de la nota preparé y ejecuté
un [control independiente](revision_frecuencias_por_intervalos/prueba.py).
Verifiqué 27 698 cubiertas por eliminación entera en el sistema
dual de ecuaciones. Para cada prefijo cubierto se agrega un
intervalo que contiene al siguiente entero y amplía el prefijo.
Además comparé las proyecciones en 119 789 casos de particiones
de pesos. En cada uno el histograma original se construye por
la suma de los rectángulos de la transversal y el nuevo con las
partes de la descomposición.

El [registro](revision_frecuencias_por_intervalos/prueba.log)
se reproduce con Python 3.12 y aserciones activas.

~~~sh
python3 -B revision_frecuencias_por_intervalos/prueba.py | diff - revision_frecuencias_por_intervalos/prueba.log
~~~

Luego leí el programa de la nota y también reproduje su registro.
