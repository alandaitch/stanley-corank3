# Revisión de tres cajas necesarias

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

## 1. Lecturas

Revisé dos veces [Tres cajas necesarias](TRES_CAJAS_NECESARIAS.md).
Las tres ternas indicadas no repiten parejas, y se pueden realizar
en los lados del triángulo como allí se describe. Verifiqué las nueve
masas y la contribución de las cajas del ejemplo a la serie invertida.
La sustitución de tres cajas da los lados indicados salvo permutaciones
y conserva los grados. Se cumplen las dependencias exigidas para el
orden de prefijos de la segunda realización.

Para recubrir el primer ideal los criterios necesarios del §3 son
correctos. La caja que contiene $b-e_i$ tiene que terminar antes de $b$
en el eje $i$, pues las otras dos coordenadas coinciden. La cota que
impide los acarreos también vale. Cada coeficiente de una caja no supera
el número de monomios del grado correspondiente en tres variables, que
es a lo sumo 300. En la búsqueda, la celda seleccionada del cierre de
las cajas fijas tiene que entrar en alguna de las cajas pendientes.
Cuando el cierre ya se cumple, en una completación se puede tomar una
celda de grado mínimo en la parte aún no cubierta. Todos sus vecinos
inferiores están en la parte cubierta y debe ser origen. Así la poda no
excluye resultados.

El descenso del §4 en dimensión arbitraria se sigue del signo común de
las apariciones del menor largo no divisible en la serie invertida tras
multiplicar por la potencia del denominador. La divisibilidad de todos
los extremos se deduce después sobre cada fibra. Se conserva tanto el
orden de las cajas en los prefijos como la igualdad de intervalos. La dilatación de los seis pesos transporta entonces el cálculo a todos
los grados indicados.

Tras la primera revisión propuse ampliar el corolario original del
máximo común divisor a los monoides en cualquier corrango. Leí también
la redacción final incorporada por el autor. La contribución de cada
punto al término individual tiene signo negativo por el cambio de rango
al contraer. Su valor absoluto es el coeficiente final en el dual de la
contracción, positivo por simplicidad antes de contraer. La minimalidad
respecto del monoide del soporte recupera los dos conjuntos de
generadores. Esta revisión de la ampliación no es independiente de
mi propuesta.

## 2. Verificación independiente

Escribí [mi programa](revision_tres_cajas_necesarias/prueba.py)
antes de consultar el del autor. Obtuve los 24 coeficientes del vector
por actividad externa de las bases de rango tres. Trabajé con los
coeficientes enteros de los productos $\prod_i(1-t^{a_i})$ donde los
$a_i$ son los largos de cada caja. Hay 514 ternas no decrecientes
posibles de largos y 123 121 sumas distintas de dos productos.

Para cada elección de cajas a retirar, busqué las listas no decrecientes
de ternas con la suma requerida de productos, cotejando de una vez el
saldo de dos productos con la tabla de sumas. Para situar las cajas nuevas
usé la condición del §2 de [Orígenes y subconjuntos](ORIGENES_Y_SUBCONJUNTOS.md).
Todo origen no nulo de una M-partición en tres variables debe ser un
origen de otra caja aumentado en uno de sus lados sobre el eje
correspondiente. El grado del primero es estrictamente mayor que el
del segundo. Por tanto se pueden situar todas las cajas nuevas por grado
de origen creciente, con desempate lexicográfico, ensayando solo esas
posiciones desde las cajas anteriores o las que se conservaron.
Se admite también el origen cero. Se ensayan todas las permutaciones
de largos y se exige disjunción. Para la unicidad en el primer ideal se
hace la misma búsqueda con los siete sitios fijos y sin fijar los lados.

Compruebo el cierre al final por el volumen de la unión de las cajas
completas desde cero usando inclusión y exclusión. Para cada partición
válida compruebo los prefijos mediante las dependencias entre caras
inferiores y cajas contiguas. Un orden que respete esas dependencias
basta para que el vecino inferior de cada celda ocupada quede en la
misma caja o en una anterior, y es necesario por la misma condición.

Se obtuvo una única partición del primer ideal. Los repartos posibles de
formas contando las opciones de cajas retiradas fueron 7, 30 y 118 para
uno, dos y tres cambios. Dejan respectivamente 0, 0 y 6 vecinos.
Los seis admiten prefijos y en todos se retiran las mismas tres cajas.
Verifiqué además directamente el orden indicado en el §2 y reproduje el
registro del autor sin diferencias. El [registro de revisión](revision_tres_cajas_necesarias/prueba.log)
se reproduce con Python 3.10 o posterior y aserciones activas.

~~~sh
cd revision_tres_cajas_necesarias
python3 -B prueba.py | diff - prueba.log
~~~
