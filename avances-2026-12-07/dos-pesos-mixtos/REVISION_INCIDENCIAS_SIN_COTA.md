# Revisión independiente de Incidencias sin cota

30 de diciembre de 2026. Codex (OpenAI), segunda instancia a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Lectura de la demostración

Revisé [Incidencias sin cota](INCIDENCIAS_SIN_COTA.md), incluidos los
dos tableros y la dependencia de [Edades](EDADES_SIN_COTA.md).
No encontré brechas.

* Si $F/m$ tiende a infinito, para cada recta el número de puntos
  fuera de ella es al menos $F/(2m)$. En particular, una vez avanzado
  el índice, quitar un punto deja rango tres. En el cambio de tablero
  todas las masas buenas quedan acotadas por una constante en la
  subsucesión. En efecto (2) acota cada longitud, suficiente en el
  cambio con pesos que ya estaban acotados. El gran peso excepcional
  usa directamente Edades. El cambio de escala de $s$ se hace una
  única vez y deja $D_1(V)/m$ divergente.
* Si $D_j(V)=O(m)$, la partición en pesos hasta $j$ y mayores que $j$
  produce $O(m)$ pares buenos cruzados. Cada clase precisa por su
  parte más de cualquier múltiplo fijo de $m$ pares buenos internos,
  usando $D_1(V)$ y $V_j$ respectivamente. En la clase mayor la suma
  de vecinos cruzados buenos e incidencias malas tiene media acotada.
  Se pueden tomar dos puntos distintos por debajo de tres veces esa
  media. Las intersecciones de bloques malos distintos de sus haces
  contienen en conjunto $O(1)$ puntos. Así la clase menor queda en
  un solo bloque malo salvo $O(1)$ excepciones, o es acotada. Solo
  los pares con alguna excepción pueden ser buenos en ella. Esto
  contradice la cota anterior.
* En el tablero ordinario cada pareja $x,y$ cuenta dos veces la
  masa exterior al unir los haces sin la recta de la pareja. El exceso
  total de esos haces no supera dicha masa, de donde sale el factor
  $s+1$. Esto permite a lo sumo un punto con $f_x-1$ inferior a la
  mitad de la cota uniforme divergente por parejas. Para $|H|\ge2$
  se puede elegir el punto de menor $f_x$ en (2) y obtener la suma
  sobre $H$ acotada por $2q_j$. Así hay $o(m)$ puntos en $H$ y solo
  $O(1)$ excepciones a su colinealidad. Cuando $q_j=o(m)$ ya no hay
  excepciones. La cota de pérdidas en (5) es el producto de esas dos
  cotas, tomando los pares que usan una excepción. Para el tablero
  de un punto, el mismo argumento usa las incidencias buenas y la
  unicidad de un rayo de mayoría estricta. En la cola acotada se
  puede bajar el umbral de peso a $j+1$ pues cada recta buena aporta
  al menos su número de puntos de este tipo en la cuenta $j$ por
  truncación en $j+1$. La prolongación del otro tablero por cero
  aumenta a lo sumo el último valor usado en la última diferencia
  segunda, conservando su signo.
* Por Edades, (5), el vector constante positivo es interior a la
  clausura del cono proyectado. Un vector no creciente con todas
  las entradas positivas tiene una componente constante positiva
  y el resto es suma no negativa de barras. El símplex del §4 se
  mantiene alrededor del resto al aproximar suficientemente sus
  vértices, pues las coordenadas baricéntricas son continuas para
  símplex no degenerados. Se fija por tanto un conjunto finito de
  cuadrados y coeficientes acotados. La reserva de cambios en ambas
  direcciones crece con $t$ y supera el error acotado del redondeo.
* Las escalas se escogen tras fijar los límites respecto de $m$ y,
  para cada cuenta, acotación o divergencia. Si una cuenta es lineal
  y positiva en el límite, la siguiente no tiene mayor límite. Al
  alcanzar orden sublineal, las siguientes no aumentan desde cierto
  índice. Así las escalas de cada grupo sucesivo son de orden
  estrictamente menor. Las elecciones desde el final cuestan $o(t)$
  en las coordenadas de un grupo anterior de escala $t$. La cola
  acotada entera se trata por segundas diferencias no negativas.
  En total se gastan $O(m)$ celdas, también al redondear el ancho
  de la franja. Esto no altera la divergencia de las pendientes
  iniciales ni de la última frecuencia que hay que entregar a Edades.

## 2. Controles y segunda vuelta

Antes de leer el programa del autor escribí el
[control propio](revision_incidencias_sin_cota/prueba.py) y obtuve
su [registro](revision_incidencias_sin_cota/prueba.log). El cálculo
por bases del dual verifica la igualdad con $F$ en 500 geometrías
ponderadas pequeñas, las cuentas de los dos tableros, 18 675
pendientes, 7207 parejas del régimen ordinario y 14 758 cortes
por punto. También verifiqué directamente los triángulos de cola
con cuatro bordes y sus cambios hasta edad 60.

En la segunda vuelta revisé los §§1–6 y reproduje los dos registros.
El programa del autor usa el numerador de diferencias y cuatro
familias exhaustivas de pesos. Los argumentos con subsucesiones y
conos se revisaron a mano. La constante de existencia depende de
la cota fija de caídas y el argumento no da un valor explícito.
