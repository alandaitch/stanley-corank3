# Nueve exteriores con tres centros distinguidos y rayos adicionales

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** Verifiqué las dos ramas y la extensión a centros con un único par o solo rayos unitarios. Se admiten cero centros de una terna. El argumento prueba Stanley para todos los pesos del vector indicado.

## 1. El vector y la tabla

Escribo $(t,b)$ para las cantidades de ternas y pares de un centro. Los tres distinguidos son $A=(0,4)$, $B=(1,2)$ y $C=(2,0)$. Además hay cinco ternas y seis pares exteriores. Cada uno de estos once grupos puede ser una recta pura o el único rayo no unitario de un centro adicional. Pueden agregarse centros con todos los rayos unitarios. En toda realización hay $4+5+6+15+6=36$ pares de exteriores contabilizados. La restricción a $Q$ tiene ocho ternas y ninguna recta mayor.

Borramos primero los centros adicionales de tipos $(0,0)$, $(0,1)$ y $(1,0)$ en ese orden. En el núcleo quedan $A,B,C$, cinco ternas puras y seis pares puros. Para el núcleo usé las once columnas propuestas. Al tomar la diferencia de las sumas prefijas de la fila $r$ y la anterior obtuve, en el orden de las columnas,

```
1 00000111111
2 00011011111
3 01111101111
4 01111110111
5 10111111001
6 01101111111
7 00110000001
8 10000000011
```

Todas las diferencias pertenecen a $\{0,1\}$. La última en cada fila es uno y la fila cero es nula. Así la fila $r$ suma $r$. Las columnas de base cero $00121221$ y $00001122$ tienen juntas cinco doses y cinco unos. Las seis restantes de base cero aportan un uno cada una. Se respeta el multiconjunto global de partes positivas, que es lo que requiere la identidad de [COLUMNAS_RAYOS, §2](COLUMNAS_RAYOS.md). Agrupar las ternas puras evita la obstrucción que se tenía al mantenerlas en columnas separadas.

## 2. La junta de los pisos

Al borrar un centro adicional, la contracción tiene una clase de masa $D_i$ formada por los restantes puntos de la recta. La ponemos al final. Primero van el rayo de tamaño $s$ y los $9-s$ puntos sueltos, con $s=1,2,3$ en las tres etapas. Los cortes propios son $sw,(s+1)w,\ldots,9w$. Cada piso siguiente de estos centros tiene sus cortes en el anterior porque $s$ no decrece. El peso del centro entrante puede ser cualquiera.

En la fila $r=8$ la masa del núcleo es $a_A+a_B+a_C+8w$. La primera parte mide $2w+a_B$ y la última $2w+a_C$. El menor corte propio es $2w+a_B$ y el mayor $6w+a_A+a_B$. Si $a_A+a_B\le3w$, todos los cortes pertenecen a $[2w,9w]$. El piso entrante tiene espesor $w$. Cada ventana $[x,x+w]$ con $x$ en ese intervalo contiene un múltiplo de $w$ entre $3w$ y $9w$. Si no hay centros de una terna, el piso anterior ofrece todos esos cortes y quizá más. Si no hay ningún centro adicional tampoco hay junta que verificar. Los borrados reales mantienen el rango tres porque permanecen los tres centros distinguidos y los nueve exteriores.

## 3. Las listas

En [RECTA_PERFILES, §§2 y 3](RECTA_PERFILES.md) se puede usar como primera lista la de todos los centros adicionales en el orden indicado, seguida de $C$. Los perfiles ordenados por $(t,t+b)$ son $(0,0),(0,1),(1,1),(2,2)$, con las repeticiones que correspondan. Una elección explícita usa sucesivamente nueve unos, un dos y siete unos, un tres y seis unos, dos treses y tres unos. Cada composición refina la siguiente, incluso si se saltea una etapa. La lista puede consistir solamente en $C$.

Para la segunda lista, si $a_B\ge w$, sirve $A\to B$. Las partes de salida miden a lo sumo dos, luego el salto es a lo sumo $w$. En $B$ se admite la terna inicial o desplazada dos posiciones.

Si $a_A+a_B>3w$ y $a_B<w$, entonces $a_A>2w$. Para $B\to A$ alcanza el salto universal de $2w$. Incluso basta $a_A\ge w$ tomando
$$
 P_B=(3,2,2,1,1),\qquad P_A=(2,1,2,2,2).
$$
El primer tres de $B$ corresponde al inicio $(2,1)$ de $A$ y fuera de ese tramo toda parte de $B$ mide a lo sumo dos. El salto máximo es $w$.

La primera cara de $Q$ pide omitir $(0,6,0)$ y $(3,3,0)$. Si la segunda lista termina en $B$ basta además omitir $(0,0,6)$ con desplazamiento cero. Si termina en $A$ no hay omisiones nuevas. En el símplice unitario de grado a lo sumo seis hay diez monomios de grado seis y color $y-z\equiv0\pmod 3$. Quitamos ocho de ellos, incluidos los tres indicados. Cada punto de grado cinco conserva al menos dos sucesores de otros colores. El conteo concuerda con las ocho ternas. Esto da ambas caras simultáneamente.

## 4. Control finito

El [programa](segmentos/control_pivotes_nueve.py) calcula las diferencias anteriores y construye ocho ideales completos sobre variantes de la geometría de [REVISION_OCHO, §5](REVISION_OCHO.md). Cuatro usan la pila con columnas y cuatro usan las listas, dos en cada sentido. Se incluyen centros adicionales de los tres tipos y ejemplos sin centros de una terna. También se prueba la igualdad $a_A+a_B=3w$ en la junta.

Pasaron los 59.039 monomios. Se comprueban los divisores inmediatos, los maximales y la serie grado a grado. La serie de referencia se obtiene siguiendo la clausura y el tamaño de los subconjuntos de copias. Se toman los complementos de los generadores y se transforma $f$ en $h$. [Registro](segmentos/control_pivotes_nueve.log). Se reproduce con `python3 segmentos/control_pivotes_nueve.py`. La prueba general para este vector es a mano.
