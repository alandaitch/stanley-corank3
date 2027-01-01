# Separación de los mayores en cada recta

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Dos criterios para rectas de cualquier tamaño

Sea $N$ una geometría simple de rango tres con pesos enteros positivos.
En cada recta de $l\ge3$ puntos escriba sus pesos en orden no decreciente $v_1,\ldots,v_l$.
No hay condiciones en las ordinarias.

**Teorema candidato a mano.**
El vector $h$ del dual de la expansión ponderada es una O-sucesión pura en cualquiera de los dos regímenes siguientes.
Cada régimen se impone en todas las rectas.

1. Para $3\le j\le l$ se tiene $v_j\ge 2\sum_{i<j}v_i-2$.
2. Para $3\le j\le l$ se tiene $v_j\ge3v_{j-1}$ y para $3\le j<l$ se tiene además $v_j\ge3\sum_{i<j}v_i$.

En particular basta que en toda terna colineal de pesos $x\le y\le z$ se tenga $z\ge4y$.
Si todas las rectas tienen a lo sumo tres puntos basta $z\ge3y$.
No se exige separación entre los menores de una terna.
En [Separación por terna](SEPARACION_POR_TERNA.md) la comparación es entre esos dos menores.

El orden de inserción es el de los pesos no decrecientes, con desempates libres.
Se usan los rayos reales en cada paso, sin herencias.
En la última fila se obtiene un rayo de masa máxima en un extremo.

## 2. Un criterio local que admite otros pesos

Use las filas de [Puente con herencia](PUENTE_CON_HERENCIA.md), §§1–2, con listas puntuales.
Un rayo de una fila es pesado si su masa supera el peso del centro precedente más uno.
Los demás son ligeros.
La fila del segundo punto tiene un solo rayo, ligero.

Considere dos filas sucesivas $A,B$.
Escriba $g$ para el peso del centro de $A$, que entra como letra en $B$.
El rayo de $B$ que lo contiene tiene masa $g+D$.
Si $D>0$ las demás letras de ese rayo forman un rayo entero de $A$ de masa $D$, por unicidad de la recta por los dos centros.
Llame a los rayos pesados de $B$ que no contienen la letra nueva los **otros pesados** del paso.

Para cada paso con otros pesados pedimos las condiciones siguientes.

1. Cada otro pesado, de masa $H$, tiene un punto de peso $x$ suelto en $A$ con $H-x\le g$.
   Si todos sus puntos están sueltos en $A$, se llamará desplegable.
   Los restantes se llamarán mixtos.
2. Todos los rayos de $A$ que tocan otros pesados son ligeros en $A$.
   Entre los mixtos, sea $Y$ el máximo de $H-x$ usando las elecciones del punto anterior.
   Sea $K$ la máxima masa de los rayos de $A$ que tocan algún mixto fuera del punto elegido de ese mixto.
   Si hay mixtos pida que $A$ solo tenga rayos ligeros y que $Y+K\le g+1$.
3. Si también hay otros pesados en el paso siguiente $B,C$, todos los del paso $A,B$ son desplegables y el rayo de masa $g+D$ es ligero en $B$.

Si no hay otros pesados en $A,B$ pero los hay en $B,C$, pida también que el rayo de masa $g+D$ sea ligero en $B$.
No se pide nada para un paso que no tenga otros pesados ni los tenga el siguiente.

**Proposición.**
Estas condiciones bastan para todas las conclusiones del teorema sobre la pila.
En particular se pueden verificar sin producir antes las listas de cortes.

## 3. Prueba de la proposición

Se ordenan las filas desde el principio.
En cada una se obtiene un rayo de masa máxima en un extremo.
Cuando la transición siguiente tendrá otros pesados, se obtiene además lo siguiente.

- Si hay rayos pesados en la fila, todos ocupan un solo extremo, empezando por uno de masa máxima al leer desde él.
  Quedan los ligeros en el extremo opuesto y se puede elegir libremente su orden.
- Si no hay rayos pesados, todos se pueden ordenar libremente.

Aquí la libertad significa que la transición de llegada sigue siendo válida.
Se deduce de la prueba de zonas de [Filas sueltas](FILAS_SUELTAS.md), §2.
En efecto, si un hueco nuevo de masa $H$ empieza en $s$, los cortes viejos que impide son exactamente los del intervalo abierto
$$
                        (s,s+H-g).                                   \tag{1}
$$
Un hueco ligero nunca impide un corte entero.
Permutar un tramo de ligeros no cambia las posiciones de los pesados.
Los extremos se pueden incluir porque un corte viejo interior no alcanza un extremo global en su ventana.
Además se puede medir desde cualquiera de los dos extremos, pues la masa de la fila aumenta exactamente en $g$.

**Paso sin otros pesados.**
Si $B$ es ligera, su orden es libre.
Si tiene un pesado, es el de masa $g+D$ y no se requieren los ligeros libres de $B$ para otro paso con otros pesados, por hipótesis.
Coloque ese pesado en el extremo donde $A$ tiene un máximo.
Ese máximo pesa al menos $D$, de modo que (1) queda cubierto por el primer hueco viejo medido desde ese extremo.
El pesado es máximo en $B$.

**Paso con otros pesados.**
Lea desde el extremo libre de $A$, que llamaremos izquierdo.
Si $A$ es ligera, escoja el extremo libremente.
Si hay un máximo en $B$ entre los otros pesados, elija uno de ellos para colocarlo primero.
Ponga el rayo de masa $g+D$ en el extremo derecho de $B$.
Cuando es pesado basta que el último rayo de $A$ tenga masa al menos $D$.
Si $A$ tiene pesados, ya termina en un máximo.
Si $A$ es ligera y $D>0$, reserve para el final de $A$ el rayo de masa $D$ antes descrito.
No pertenece a los pedidos de los otros pesados.
Si $D=0$ no se necesita reserva.

Cuando todos los otros pesados son desplegables, escríbalos juntos en el extremo izquierdo de $B$, respetando el máximo elegido.
En el izquierdo de $A$ despliegue cada uno con la suelta de peso $x$ primero y luego sus restantes letras.
Las posiciones de inicio coinciden.
La suelta cubre (1) porque $x\ge H-g$.
En lo que queda de $A$ respete las posiciones de sus pesados si los tiene.
En $B$ el resto anterior al rayo de masa $g+D$ es ligero.
Si la transición siguiente tiene otros pesados, este último rayo también es ligero y el tramo entero se podrá permutar.

**Si hay mixtos.**
No se requiere libertad para el paso siguiente.
Si el máximo elegido es desplegable, póngalo primero y despliéguelo como antes.
Coloque seguidos los mixtos en $B$, comenzando por el máximo si fue elegido entre ellos.
Del extremo derecho hacia la izquierda reserve en $B$, inmediatamente antes del rayo de masa $g+D$, los desplegables restantes.
Ahora $A$ es ligera.
Despliegue en $A$ estos últimos rayos inmediatamente antes del de masa $D$, o al final cuando $D=0$.
Sus posiciones iniciales coinciden con las de $B$ porque las masas de los sufijos y las masas totales aumentan en el mismo $g$.
Se cubren así sus zonas desde el inicio de cada desplegable.

Resta preparar los mixtos.
Denote por $x_i$ sus sueltas elegidas y por $y_i=H_i-x_i$ las masas restantes.
Ordene arbitrariamente los rayos de $A$ que tocan las letras restantes de los mixtos.
No incluyen ninguna suelta elegida ni de los desplegables, tampoco el rayo final reservado.
Su masa total alcanza la suma de los $y_i$, aunque contengan además otras letras.

En $A$ intercale las sueltas elegidas con esta lista, a partir del lugar donde empieza la sucesión de mixtos en $B$.
Ponga la suelta de masa $x_i$ después del prefijo más largo de la lista de masa a lo sumo
$$
                           T_i=\sum_{j<i}y_j .
$$
Estos prefijos están anidados y en caso de empate se usa el orden de los mixtos.
La masa del prefijo queda a distancia $e_i$ de $T_i$, con $0\le e_i\le K-1$, porque el hueco siguiente mide a lo sumo $K$ y las masas son enteras.
Si el mixto empieza en $s$, su suelta comienza en $s-e_i$ y termina en
$$
               s-e_i+x_i\ge s+x_i+y_i-g=s+H_i-g.
$$
Se usó $e_i+y_i\le K-1+Y\le g$.
Por tanto esa sola suelta cubre toda la zona (1).
Esto aplica la idea de [reserva común](REVISION_EXTREMOS_ALTERNADOS.md), §2, a los rayos viejos, sin necesidad de reconocer en ellos una partición exacta de los residuos.

Complete en ambas filas los espacios centrales con los rayos restantes, en cualquier orden.
Son ligeros.
Los extremos preparados en $A$ no se invaden porque se usaron conjuntos disjuntos de rayos de esa fila.
El máximo de $B$ está en uno de los extremos por construcción.
La primera fila de la pila es ligera y no plantea ningún pedido de llegada.
Queda probada la inducción y con ella la proposición. $\square$

**Una unidad adicional con paridad.**
La revisión independiente observó que la prueba también vale bajo la siguiente excepción a $Y+K\le g+1$.
Para $g$ par ponga $F=g/2+1$.
Admita $Y=K=F$ si todo mixto con $y_i=F$ tiene $x_i=g$.
Ordene primero esos mixtos dentro de la lista de mixtos.
Tienen la mayor masa posible entre los mixtos y no impiden respetar el máximo exigido.
Ordene los rayos viejos de la reserva por masas no crecientes.

Solo hay riesgo con $y_i=F$ y $e_i=F-1$.
En tal paso $T_i$ es múltiplo de $F$.
Si el primer rayo aún no usado de la reserva pesa $F$, todos los consumidos pesan $F$ y el atraso es cero.
Si pesa menos, el atraso es a lo sumo $F-2$.
Esto basta porque $g=2F-2$.
Se mantienen todas las demás condiciones del §2.

## 4. Deducción de los dos regímenes

Mantenga las letras $A,B,g,D$.
Llame $h$ al peso inmediatamente anterior a $g$ y $b$ al del centro de $B$.
Los puntos de un rayo de $B$ que no contiene la letra de peso $g$ tienen pesos a lo sumo $h$.
Las filas se consideran solo cuando existen.

**Primer régimen.**
En una fila de centro $g$, todo rayo no trivial mide a lo sumo $F=\lfloor(g+2)/2\rfloor$.
Cada una de sus letras pesa a lo sumo $F-1$.
Es la condición de la recta en el punto que se inserta.
En cualquier rayo de masa $H$ con punto mayor de peso $x$ se tiene $H\le2x$.
En efecto vale para dos o menos puntos, y si hay al menos tres el resto mide a lo sumo $\lfloor(x+2)/2\rfloor\le x$ por la condición en ese punto de la recta.

Si $A$ tiene un pesado, $F\ge h+2$, luego $g>2h$.
Así todo rayo de $B$ sin la letra nueva mide a lo sumo $2h<g$.
En particular cuando hay otros pesados en el paso, $A$ es ligera.
La misma observación aplicada a $B,C$ comprueba la tercera condición y la adicional del §2.

Para un pesado de $B$ sin la letra nueva, $x\ge H/2>g/2$ y por ello es suelta de $A$.
Si el rayo tiene dos puntos el resto pesa a lo sumo $g$.
Si tiene al menos tres el resto pesa a lo sumo $F$.
En el caso mixto de dos puntos la letra restante pertenece a un rayo no trivial de $A$ y pesa a lo sumo $F-1$.
En todos los mixtos se obtiene $Y\le F$.
Los rayos viejos que tocan esos residuos son de masa a lo sumo $F$, incluso si son sueltas.
Para $g$ impar basta $Y+K\le2F=g+1$.
Para $g$ par el único caso adicional es $Y=K=F$.
Un resto de masa $F$ debe proceder de un rayo con al menos tres puntos y exige $x=g$ por $F\le\lfloor(x+2)/2\rfloor$.
Vale el refinamiento del §3.

Finalmente la hipótesis $z\ge4y$ en las ternas colineales implica el primer régimen.
En el tercer punto el doble de la suma anterior es a lo sumo cuatro veces el segundo peso.
En los siguientes, por inducción, la suma anterior al penúltimo a lo sumo iguala a ese penúltimo peso.
Basta de nuevo el factor cuatro.

**Segundo régimen.**
En $A$ cada letra de un rayo no trivial pesa a lo sumo $g/3$ y la masa del rayo es a lo sumo $2g/3$.
Para tres o más letras del rayo, el resto tras la mayor de peso $x$ mide a lo sumo $x/3$, ya que ese punto tiene índice al menos tres y aún no es el último en su recta.
La misma regla vale en $B$.

Para un pesado $H$ de $B$ sin la letra nueva, tome su letra mayor $x$.
Se tiene $x>g/2$ y por ello es suelta de $A$.
De nuevo $H-x\le g$.
En un mixto, si son dos letras, el resto pertenece a un rayo no trivial de $A$ y mide a lo sumo $g/3$.
Si son tres o más, $H-x\le x/3\le g/3$.
Por tanto $Y\le g/3$ y $K\le2g/3$.
Además si hay un mixto se tiene $h\ge x>2g/3$, de modo que $A$ es ligera.
En los desplegables todas las sueltas viejas son ligeras automáticamente.

Si hay otros pesados en $B,C$, necesariamente $b<2g$ porque los rayos sin la nueva letra de ese paso tienen masa a lo sumo $2g$.
En $B$ el rayo que contiene la letra de peso $g$ debe ser trivial, pues en caso contrario $b\ge3g$.
Ningún otro pesado en $A,B$ puede ser mixto, pues su letra $x>2g/3$ exigiría $b\ge3x>2g$.
Esto comprueba las condiciones restantes. $\square$

## 5. Comprobaciones y límite de la regla

El [programa](control_separacion_superior.py) y su [registro](separacion_superior.log) usan Python 3.12 con aserciones habilitadas.
Las demostraciones son a mano.
Se generaron 4800 muestras de cinco a doce puntos con semilla fija, la mitad en cada régimen.
Hubo 2947 con alguna recta de al menos cuatro puntos.
El programa construye los órdenes, comprueba las ventanas después de todos los cambios y compara el numerador de la suma por filas con el de las rectas.

Se agregaron dos ejemplos, con índices desde cero.
En el primero los pesos son $2,2,2,2,6,6,6,18$ y las rectas largas son $016,236,0247,1357$.
La última fila usa dos mixtos con $Y=K=4$ y $g=6$.
En el segundo los pesos son $8,8,14,14,24,42$ y las ternas son $014,235$.
Las dos filas finales tienen parejas pesadas sin la letra nueva.
En el total se efectuaron 427 pasos con mixtos, cuatro de ellos con la regla de paridad.

La [revisión independiente](REVISION_SEPARACION_SUPERIOR.md) da una obstrucción al cambiar el término $-2$ por $-3$ en el primer régimen para el orden indicado con listas puntuales.
La obstrucción se resuelve tanto cambiando un empate como permitiendo una herencia.
No descarta certificados.
