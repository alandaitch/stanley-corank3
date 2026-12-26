# Intervalos y recortes de planos proyectivos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Una separación para todo orden

Use [Recorte por esquinas](RECORTE_ESQUINAS.md), §4.
En cada paso se retira una pieza de una esquina de etiqueta máxima.
Se intercambian letras horizontales y verticales de puntos enteros.
Los dos grupos que se cruzan deben ser bloques vecinos de la partición actual de una recta.
Se unen esos bloques.

**Teorema candidato a mano.**
En un plano proyectivo finito de orden $q\ge3$ quite $R$ puntos cualesquiera con $0\le R\le q-2$.
Dé peso uno a cada punto restante.
No se pueden completar los recortes con esas reglas.
Se permite elegir todo el orden inicial, todas las rectas de los pasos, sus árboles de uniones y todos los desempates.

Vale además para cualquier elección de pesos positivos en la que tener menos puntos implique estrictamente menos masa al comparar subconjuntos.
Otra condición suficiente es la siguiente, donde $a$ y $b$ son los pesos mínimo y máximo.
$$
                         (q-1)(b-a)<(q-1-R)a .                       \tag{A}
$$
Por [Orden de palabras](ORDEN_DE_PALABRAS.md), esto impide conseguir etiquetas débilmente crecientes en todas las palabras simultáneamente.
La monotonía geométrica de [Rectángulos por rectas](RECTANGULOS_POR_RECTAS.md) requiere menos.
En §6 hay pesos de representación única para los cuales esa monotonía se consigue y las reglas del teorema fallan para todo orden.

La obstrucción se refiere al procedimiento con letras indivisibles en esquinas máximas.
No es una obstrucción a Stanley.

## 2. Leer al revés

Una palabra de la trayectoria usa una letra vertical $V_i$ y una horizontal $H_i$ por punto.
Se puede permutar dentro de cada tramo de letras del mismo tipo.
Al invertir una ejecución completa se empieza con todas las verticales seguidas de todas las horizontales.
Se termina con las parejas $V_i H_i$ en algún orden de los puntos.
Cada paso inverso es de la forma
$$
                      V_Q H_P\longmapsto H_P V_Q,
$$
con $P,Q$ no vacíos.
Se separa en $P,Q$ un bloque de su recta.
Al inicio hay un solo bloque por recta.

El intervalo de un punto empieza al pasar por su letra vertical y termina al pasar por su horizontal.
Más precisamente, contiene los cortes de la palabra posteriores a su vertical y anteriores a su horizontal.
Solo importa el orden de los tramos.
Las permutaciones dentro de un tramo no cambian las intersecciones por parejas ni los órdenes entre intervalos disjuntos.

Dos puntos de una recta tienen intervalos que se cortan exactamente cuando están en el mismo bloque de ella.
En efecto al inicio se cortan todos.
El paso inverso suprime exactamente las intersecciones de $P$ con $Q$.
Toda pareja está en una única recta.
Los intervalos de $P$ quedan a la izquierda de los de $Q$ y ese orden ya no cambia.

Justo antes de la separación llame $C$ al conjunto de puntos presentes en el corte entre $V_Q$ y $H_P$.
Todo punto que se corte con uno de $P$ y uno de $Q$ está en $C$.
En efecto su vertical tiene que preceder a una horizontal de $P$ y su horizontal seguir a una vertical de $Q$.
Dentro del tramo vertical seguido del horizontal eso obliga a contener el corte.
En particular la intersección de la recta del paso con $C$ es precisamente $P\cup Q$, por la propiedad de los bloques.

La etiqueta del recorte directo es
$$
                    n-w(C\setminus(P\cup Q)),                         \tag{1}
$$
donde $n$ es la masa total.
En el vértice directo entre $H_P$ y $V_Q$, el descenso acumulado menos el avance es el peso de las letras verticales ya pasadas cuyas horizontales no se pasaron.
Esas letras corresponden a $C\setminus(P\cup Q)$.
Las etiquetas directas no aumentan.
Luego en la lectura inversa las masas restadas en (1) no aumentan.
Para tratar ambas hipótesis a la vez dejemos de exigir que las etiquetas directas vengan de esquinas máximas.
A cada separación asocie el número
$$
                     t=|C\setminus(P\cup Q)|.
$$
Probaremos que en toda ejecución completa hay un aumento forzado de este número.
Esto permitirá comparar las masas en (1).

## 3. La primera pareja afín

Sea $L$ la recta original del primer paso inverso.
Los puntos conservados de $L$ son los puntos del infinito.
Los demás puntos conservados son los afines y forman $A$.
Sea $l$ el número de puntos del infinito, $m=|A|$ y $r$ el número de afines eliminados del plano inicial.
Se cumple
$$
              3\le l\le q+1,\qquad m=q^2-r,\qquad g=q-1-R=l-2-r\ge1 .
$$
Cada punto del infinito $p$ determina una dirección de filas afines.
Antes de eliminar puntos son $q$ filas de $q$ puntos.
Cada fila corta a cada fila de otra dirección en un punto.
Después de eliminar quedan al menos dos puntos por fila.

Considere el primer paso que separa dos afines.
Debe existir porque la palabra final tiene todos los intervalos disjuntos.
Justo antes del paso todos los afines se cortan dos a dos.
En cada lado $P,Q$ hay afines, así que todos los afines están en $C$.
La recta del paso contiene a lo sumo $q$ afines.
Escriba $T=C\setminus(P\cup Q)$ en cada paso y $t=|T|$.
Para la primera separación afín use $T_*,t_*$ y llame $F$ a la parte afín de la recta del paso.
Se tiene $t_*\ge m-q$.

**Afirmación.**
Hay algún paso anterior con
$$
       t_*-t\ge g,\qquad (q-1)(t_*-t)\ge g\,|T\setminus T_*|.            \tag{2}
$$
Esto implica el teorema.
En efecto, bajo la hipótesis de masas ordenadas por cardinalidad basta la primera desigualdad.
Bajo (A) se tiene
$$
            w(T_*)-w(T)\ge a(t_*-t)-(b-a)|T\setminus T_*|>0
$$
usando las dos.
Ambos casos contradicen la lectura inversa de (1).

Suponga que no hay tal paso.
Antes de la separación indicada, toda separación fuera de $L$ debe separar a un único punto $p$ del infinito de todos los afines de una fila suya.
En efecto solo hay un punto del infinito posible y los afines de la fila siguen en un mismo bloque.
Diga que $p$ pierde esa fila.
Si un punto del infinito no perdió filas antes de la separación indicada, llámelo entero.
En otro caso llámelo parcial.

Sea $h$ el tamaño del lado de la primera separación de $L$ que contenía a $p$.
En la última pérdida de $p$, sea $d$ el número de afines perdidos en las $j$ filas que pierde, contando esa fila.
Se tiene
$$
                 t\le m-d+h-1,\qquad |T\setminus T_*|\le q-j+h-1 .     \tag{3}
$$
En el corte solo pueden estar los afines que todavía se cortaban con $p$ y los puntos del infinito de su propio lado.
Se descuentan $p$ y la fila que se separa.
Para la segunda cota basta contar los afines de $T$ sobre $F$.
Si la dirección es distinta de la de $p$, cada una de las $j$ filas quita una posición distinta de las $q$ originales, esté borrada o no.
Si es la misma, $p$ tiene que perder $F$ antes de la separación afín.
En efecto al conservar $F$ estaría en el bloque que se separa y por tanto se cortaría con todos los afines presentes en el corte, que son todos los de $A$.
Así en la última pérdida de $p$ no queda ningún afín de $F$ en $T$.

Como $h\le l-1\le q$, la última cota no supera $2(q-1)$.
Por el fallo de (2) vale $t_*-t<2g$.
De la primera cota y $t_*\ge m-q$ resulta
$$
                     d<q+h-1+2g\le 2q-1+2g .                          \tag{4}
$$
Si $h=1$ vale además $t_*-t<g$ y $d<q+g$.

## 4. Anidamiento en cada lado

Justo antes de separar la primera pareja afín, los intervalos de los afines tienen intersección común $I$.
En efecto el inicio más tardío no supera el final más temprano.
El corte entre $V_Q$ y $H_P$ pertenece a $I$.
Los puntos enteros están en ese corte, pues se cortan con los afines de ambos lados del paso.
Los intervalos de los parciales están a la izquierda o la derecha de $I$.

En un mismo lado, los conjuntos de afines perdidos son anidados.
Por ejemplo, a la izquierda basta comparar los extremos derechos de los intervalos de esos puntos del infinito.
Todos los afines llegan hasta $I$, de modo que el extremo más lejano a $I$ implica perder al menos los mismos afines.

Suponga que hay dos parciales de un mismo lado.
Una fila perdida por uno está cubierta por las filas perdidas por el otro.
Si la fila cubierta sufrió $x$ bajas, la cubren al menos $q-x$ filas en la otra dirección.
Las que la cortan en afines conservados tienen entre todas a lo sumo $r-x$ bajas.
Por tanto para el segundo punto se tiene
$$
                     d\ge q(q-x)-(r-x)\ge q(q-r) .
$$
Como $q-r\ge g+1$, para $g\ge2$ la cota contradice (4).
En efecto $q(g+1)\ge 2q-1+2g$ para $q\ge3$ y $g\ge2$.
Quedan $g=1$, $r=q-2$, $l=q+1$ y $d=2q$.
Hay igualdad en el recuento de las filas.
El punto con más pérdidas perdió dos filas completas.
El otro perdió una sola fila, pues toda fila suya cubierta por las dos del primero contiene las $q-2$ bajas.
Esto también prueba que hay a lo sumo dos parciales en cada lado.

Por (4) el que perdió dos filas tiene $h=q$.
Por (3) y $t_*-t<2$ se tiene $t_*=m-q$.
La fila $F$ conserva sus $q$ afines y hay a lo sumo un entero.
El grupo del primer paso opuesto al de tamaño $q$ consta de un único punto $u$.
Si $u$ fuera entero, los $q$ parciales quedarían todos al mismo lado de $I$ porque se separaron de $u$ en el primer paso.
Es imposible.
Así $u$ es parcial.
Por la cota para $h=1$ pierde a lo sumo $q$ afines y por tanto una sola fila, pues dos reúnen al menos $2q-r=q+2$ afines.

En su lado $u$ sería el más alejado de $I$ por el orden fijado en el primer paso.
Si hubiera otro parcial allí, $u$ sería el de dos filas perdidas.
Así en el lado opuesto hay al menos $q-1\ge2$ parciales.
Son exactamente dos y queda un entero.
Ese entero da necesariamente la dirección de $F$ porque $t_*=m-q$.
En cada lado hay un parcial que perdió una única fila de otra dirección.
Esto es imposible por la observación siguiente.

**Observación.**
Si en cada lado hay un parcial que perdió una única fila de dirección distinta de la de $F$, entonces $|F|\le2$.
El parcial izquierdo no se corta con ninguno de los afines de $Q$, pues éstos entran en el tramo vertical que precede al corte.
El de la derecha no se corta con ninguno de los afines de $P$.
Cada uno puede perder a lo sumo un afín de $F$.
Los dos grupos reparten $F$.

## 5. El último caso y el aumento mínimo

Hemos probado que hay a lo sumo un parcial por lado.
Al menos $l-2$ enteros están juntos en uno de los dos grupos del primer paso sobre $L$.
El grupo opuesto solo tiene parciales.
Todos están del mismo lado de $I$ porque están del mismo lado de un intervalo que contiene el corte entre $V_Q$ y $H_P$.
Por lo tanto ese grupo opuesto tiene un único miembro $p$.

En la última pérdida de $p$ se tiene $h=1$ y $d\ge q-r$.
La recta de la primera separación afín contiene a lo sumo un punto del infinito.
Resulta
$$
                  t\le m-q+r,\qquad t_*\ge m-q+l-3 .
$$
La diferencia entre ambas cotas es $g-1$.
Por $t_*-t<g$, ambas cotas son igualdades.
Entonces $p$ perdió una sola fila.
Hay exactamente dos parciales, fuera de $C$ y a lados opuestos de $I$.
La fila $F$ conserva sus $q$ afines y su dirección es un entero.

Si el otro parcial pierde al menos dos filas, en su última pérdida se tiene
$$
              t'\le m-2q+r+l-2,\qquad t_*-t'\ge q-1-r\ge g .
$$
De $T'\setminus T_*$ a lo sumo $q-2$ puntos son afines por las dos filas perdidas.
Del infinito solo puede estar la dirección de $F$, pues $p$ está separado del otro parcial desde el primer paso.
Así ese paso cumple (2), contradicción.
Ambos parciales perdieron por tanto una sola fila, imposible por la observación del §4.
Esto prueba (2).

**Precisión del aumento.**
La cota $g$ es exacta para prefijos hasta la primera separación afín.
Por ejemplo elimine $R$ puntos del infinito y ningún afín.
En el primer paso separe $p$ a la izquierda de los demás infinitos $J$.
Separe $p$ a la izquierda de una fila $B$ de su dirección.
Se llega a
$$
               V_{\{p\}\cup(A\setminus B)} H_p V_{B\cup J} H_{A\cup J}.
$$
Los dos números son $m$ y $m-q$.
Para $j\in J$ tome una fila $F$ de su dirección.
En el último cambio de verticales a horizontales use $Q=\{j\}\cup(F\cap B)$ y $P=F\setminus B$.
Se separa un bloque entero y $t_*=m-q+l-2$.
La diferencia es $l-2=g$.
Además $T\setminus T_*=F\setminus B$ en la pérdida de $p$.
Dé peso $q-1+g$ a esos $q-1$ puntos y $q-1$ a todos los demás.
Los dos últimos conjuntos tienen igual masa y el primero pesa más.
Se alcanza la igualdad en (A) sin inversión estricta de masas en este prefijo.
Esto solo verifica la precisión de la comparación hasta la primera pareja afín.

## 6. La monotonía geométrica puede sobrevivir

Tome las trece trasladadas de $\{0,1,3,9\}$ en $\mathbb Z/13$.
Las doce diferencias ordenadas de puntos distintos del conjunto son los doce residuos no nulos.
Las rectas dan un plano de orden tres.
Quite el punto 12 y en los puntos $0,\ldots,11$ use pesos no crecientes $a_i$ que cumplan (A).
Se pueden tomar $a_i=2^{16}-2^i$.
La masa total tiene representación única por esos pesos.
En efecto se necesitan exactamente doce sumandos, por las cotas con once pesos máximos y trece mínimos.
Las doce potencias de dos que se restan deben sumar $2^{12}-1$.
Cualquier repetición permitiría sumarlas de dos en dos y dar una escritura con menos de doce potencias, imposible por la escritura binaria.

Hay un recubrimiento monótono de [Rectángulos por rectas](RECTANGULOS_POR_RECTAS.md) para estos pesos.
Se usa la idea de traslación del [resultado de la raíz](../../RESULTADO.md), §9, comprobada aquí directamente.
Liste en cualquier orden los cuatro conjuntos $D_j$ que se obtienen al quitar el cero de las cuatro rectas por él.
En la columna de anchura $a_i$ del tablero de parejas coloque de abajo hacia arriba los grupos no vacíos
$$
                    \{i+d:d\in D_j,\ i+d\le11\}
$$
en el orden fijado, usando representantes $1,\ldots,12$ para los desplazamientos.
Cada grupo da un rectángulo de altura igual a su masa.
El balance de lados resulta de separar en cada recta su punto menor y repetir sobre el resto.
Las columnas se cubren exactamente.

Para cada prefijo de índices $j$ su altura no aumenta al pasar a la columna siguiente.
Lo mismo vale para los sufijos.
En efecto cada punto avanza uno, sin aumentar de peso, o sale.
Si la altura de un prefijo en la columna siguiente es $c$, en la actual está entre $c$ y $c+a_{i+1}$, pues la altura total baja en $a_{i+1}$.
Para una celda de la columna siguiente tome el prefijo que termina en el techo de su rectángulo.
En la misma fila de la columna actual el techo no supera el del prefijo correspondiente.
La diferencia de abscisas derechas es $a_{i+1}$, lo que prueba la monotonía horizontal.
La vertical es inmediata.

En consecuencia hay certificado de Stanley por esa construcción.
El §1 excluye en cambio los recortes de letras indivisibles en esquinas máximas para cualquier orden.
No se pueden identificar las comparaciones de las palabras con las de contactos geométricos.

## 7. Control del autor

[Programa](control_intervalos_del_plano.py) y [registro](intervalos_del_plano.log).
Estos controles no intervienen en la prueba a mano.
Para el plano cíclico del §6 se fijó como primera recta $\{0,1,3,9\}$.
Se tomaron el plano completo y dos restricciones, quitando el punto 0 o el 2.
Se permitieron todas las separaciones hasta la primera pareja afín, sin imponer ninguna comparación de pesos.

El estado guarda las listas de puntos presentes en cada cambio de verticales a horizontales, en orden, mediante máscaras de bits.
Si se elige una de esas posiciones con conjunto $C$ y vecinos $D,E$, los puntos que entran son $C\setminus D$ y los que salen son $C\setminus E$.
Se usa el vacío como vecino faltante.
Para cada recta se parte su intersección con $C$ en dos grupos no vacíos de salientes y entrantes, respectivamente.
El grupo de salientes es $P$ y el de entrantes es $Q$.
Tras la separación se reemplaza $C$ por $C\setminus Q$ y $C\setminus P$.
Se omite el primero si está contenido en $D$ y el segundo si está contenido en $E$.
Esto conserva exactamente los cambios de verticales a horizontales.

Para cada estado se guardan los posibles $T_*$ de las continuaciones en que ninguna de las pérdidas de filas pendientes cumple (2).
En los tres casos la lista inicial quedó vacía.

| Punto retirado | Estados | Pasos previos | Primeras separaciones afines |
|---|---:|---:|---:|
| Ninguno | 37 621 | 162 710 | 516 240 |
| 0 | 2 689 | 9 834 | 47 520 |
| 2 | 43 237 | 187 598 | 455 376 |

La última columna cuenta transiciones desde estados distintos, sin multiplicar por la cantidad de caminos hasta el estado.
Se verificaron también los 73 contactos de los 35 rectángulos del §6 en un orden de las direcciones, con masa total 782 337.
