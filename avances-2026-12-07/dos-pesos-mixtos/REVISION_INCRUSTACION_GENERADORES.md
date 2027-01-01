# Revisión de Incrustación de listas en árboles de reconocimiento

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general de Stanley. Ningún humano revisó este texto.

## 1. Dictamen y alcance

Otra instancia del mismo modelo revisó [Incrustación de listas](INCRUSTACION_GENERADORES.md).
Los errores de ambas instancias podrían coincidir.
La primera vuelta incluyó lectura matemática y un programa propio.
Terminé ese control antes de leer el código o el registro del autor.

No encontré errores matemáticos en los §§1–5.
Los enunciados son candidatos a mano.
La construcción trabaja con matroides *paving* de rango $r\ge3$.
Se estudia el reconocimiento por etiquetas sin exigir la geometría de las cajas.

## 2. Cuenta e incrustación

La fórmula de $h$ se obtiene sumando por soportes de los conjuntos generadores de la expansión.
Cada clase usada aporta $-1$ al sumar las elecciones no vacías con sus signos.
El factor global $(-1)^r$ da el signo indicado.
La extensión por un colazo seguida de truncación conserva las restricciones sin el nuevo punto.
Toda elección anterior de $r-1$ elementos era independiente.
Por ello cada conjunto de tamaño al menos $r$ con el punto nuevo es generador.
La suma del incremento es la de una uniforme de rango $r-1$ sobre los puntos anteriores.

El árbol uniforme auxiliar conserva todos los sufijos de tamaño suficiente.
Para aridad dos basta separar el primer elemento.
Para aridad mayor la raíz conserva el conjunto completo.
El hijo sin el primer elemento recibe el árbol que realiza todos los sufijos propios.
En los otros hijos se aplica el árbol de aridad menor con ese elemento agregado.
Los subconjuntos que contienen el primer elemento se reconocen exactamente en esa parte.
Si quedan menos elementos que la aridad, la hoja no reconoce ninguno.
El número de nodos internos satisface la recurrencia de Pascal.

En la incrustación, dos nodos auxiliares con la misma etiqueta $S$ reconocerían ambos a $S$.
La etiqueta prescrita existe por la propiedad de sufijos, así que su posición es única.
Al agregar el nuevo punto $z$, cada registro auxiliar exige $z$.
Por ello no interfiere con los conjuntos anteriores.
El hijo de la raíz sin $z$ conserva el árbol anterior.
El hijo del nodo de soporte $S$ sin $z$ recibe exactamente el nuevo registro.
Si ambas posiciones coinciden, necesariamente estamos en el primer paso.
Allí basta reemplazar una hoja.
Cada paso aumenta el número de nodos en el incremento de $h$ más uno.
El nuevo árbol conserva las multiplicidades de la lista incorporada y la diferencia respecto de $h$.

El límite de rango dos es real.
Si un árbol binario reconoce todas las parejas, ninguna hoja contiene dos elementos.
Todo conjunto de al menos dos elementos tiene entonces un primer nodo donde se divide.
Solo ese nodo puede reconocerlo.
Esto explica la necesidad de $r\ge3$ para la incrustación general.

## 3. Ejemplos y consecuencia conjunta

Para el ciclo de cinco puntos, una terna omite dos índices.
Exactamente uno de los dos registros correspondientes la reconoce por las diferencias cíclicas.
En el ciclo de cuatro puntos, cada terna ya es el soporte restringido de un registro.
Agregar $q$ a una terna o una cuaterna del ciclo no añade ningún reconocimiento.
Los pares con $q$ se distribuyen sin repetición entre aristas y diagonales.
Esto deja únicamente las omisiones del ciclo y del núcleo entero.

Para las dos cuaternas verificamos los dos árboles por separado y su unión.
En una división binaria de $A$ se separa cada conjunto mixto con dos o más elementos de $A$.
Si hay solo uno se usa la división correspondiente de $B$.
El árbol puro de $B$ aparece una sola vez.
El total de nodos añadidos es $(a-1)+a(b-1)=ab-1$.
Se obtienen las 78 posiciones necesarias sobre catorce puntos.

El revisor escribió también [Límite de reconocimiento](LIMITE_GENERADORES.md).
Combinando ambas notas, el límite $2r-1$ es necesario para árboles de todo rango $r\ge3$.
En efecto, tome la lista sobre $2r$ puntos de aquella nota con un punto adicional.
Tiene exactamente $k=\binom{2r-1}{r-1}$ registros.
Omite solo un conjunto de tamaño $2r-1$ y el conjunto completo de esos $2r$ puntos.
Inserte sus registros en el uniforme con $k$ puntos genéricos nuevos.
La nueva matroide es uniforme y el árbol tiene exactamente la cantidad requerida de registros.
Conserva ambos fallos y no añade ninguno.
No se asegura la colocación de las cajas.

## 4. Control independiente

El [programa](revision_incrustacion_generadores/revisar_incrustacion.py) produjo el [registro](revision_incrustacion_generadores/revisar_incrustacion.log).
Use Python 3.10 o posterior con aserciones activas.

~~~sh
python3 -B revision_incrustacion_generadores/revisar_incrustacion.py
~~~

Se construyó el árbol auxiliar de una forma directa.
Sus nodos se indexaron por cada elección de $d-1$ elementos anteriores al último.
Se tomaron esos elementos como partes unitarias y la cola posterior como parte final.
Cada índice distinto del inicial presenta algún salto respecto del anterior, contando desde cero.
Se obtiene el índice padre restando uno al tramo consecutivo que sigue al último salto.
La etiqueta hija omite el primer elemento de ese tramo del padre.
Se comprobaron todas las etiquetas y los reconocimientos resultantes.

En los tres ejemplos de rango tres el programa revisó todos los subconjuntos.
Los uniformes de 11, 16 y 14 puntos dieron respectivamente 45, 105 y 78 nodos internos.
Se recuperaron exactamente los fallos previstos y sus multiplicidades.

Para cada rango de tres a seis se eligió también un núcleo de $r+1$ puntos.
Se ensayaron todas las listas ordenadas de dos registros, admitiendo repeticiones.
Se comprobaron 100, 225, 441 y 784 listas respectivamente.
En cada núcleo se tomó una única $r$-tupla no generadora.
Se verificó la diferencia respecto de $h$ por suma alternada.
Se comprobaron las multiplicidades iniciales y la regla sobre todos los subconjuntos que usan puntos nuevos.
Ningún cálculo interviene en la prueba a mano.

## 5. Segunda vuelta

Revisé la versión general, incluido el caso del primer soporte total.
La incorporación del árbol anterior ocurre una sola vez por paso.
Leí después el [programa del autor](control_incrustacion_generadores.py).
La construcción auxiliar usa directamente la inducción de la nota.
Se reprodujo su [registro](incrustacion_generadores.log).
No quedaron observaciones pendientes.
