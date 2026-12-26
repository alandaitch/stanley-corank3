# Revisión de Separación superior y límite del término aditivo

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Dos lecturas

Conforme con [Separación superior](SEPARACION_SUPERIOR.md), §§1–5, en ambas vueltas.

Para el paso $A,B$ de margen $g$, un hueco nuevo que empieza en $s$ y mide $H$ impide exactamente los cortes viejos del intervalo abierto $(s,s+H-g)$.
En particular, los huecos de longitud $g+1$ no impiden cortes enteros.
El cálculo reflejado es válido porque la masa de $B$ excede a la de $A$ exactamente en $g$.

Verifiqué los extremos que debe mantener la inducción.
La llegada a una fila ligera acepta todo orden.
Al preparar varios desplegables con una fila pesada, sus letras sueltas se toman del extremo libre sin mover los pesados.
Cuando hay mixtos se dispone de toda la fila anterior.
Los desplegables de la derecha coinciden en abscisa por el balance del último rayo de masa $g+D$ y de su parte previa de masa $D$.
La reserva intermedia ocupa rayos completos distintos de las sueltas elegidas, incluso si en alguno coinciden letras de residuos diferentes.
La primera suelta de cada mixto cubre toda la zona prohibida desde una posición desplazada hacia la izquierda a lo sumo $g-y_i$.
Cuando se pide que la fila nueva mantenga extremo libre, las hipótesis apartan tanto los mixtos como la presencia de pesados en extremos opuestos.

El refinamiento del §3 para $g$ par es necesario en la estimación del primer régimen.
Si $F=g/2+1$ y $Y=K=F$, las únicas pérdidas de la cota elemental serían $y_i=F$, $e_i=F-1$.
Al ordenar primero los residuos críticos, las demandas que éstos encuentran son múltiplos de $F$.
Si el siguiente rayo de la reserva pesa $F$, todos los anteriores pesan $F$ y el prefijo máximo consumió exactamente la demanda.
Si pesa menos, la pérdida es a lo sumo $F-2$.
El orden de las masas de los mixtos admite esos primeros puestos porque $x_i=g$ en ellos.

En el segundo régimen la condición suplementaria se usa en una letra de índice al menos tres seguida todavía por el centro de la fila.
Por tanto sí se aplica cuando se estima por un tercio la masa que queda al retirar la mayor letra de un rayo largo.
En los dos regímenes revisé también la condición que evita el bloqueo por una fila posterior.
En el primero, si una fila contiene un pesado, la masa de su centro supera el doble del peso anterior.
En el segundo, si la transición posterior tiene otros pesados, el peso del nuevo centro es menor que ese doble, lo que impide tanto el rayo no trivial de la letra nueva como los mixtos en el paso actual.

**Ejemplo de paridad.**
Con índices desde cero tome pesos $(1,1,1,2,2,4,4,4,12)$ y rectas largas $037,147,1358,2468$.
En las filas de centros 7 y 8, los pesos de los dos mixtos son siete, con $x_i=4$, $y_i=3$.
Los rayos de la reserva son $03,14,2$.
Si se usa la reserva en el orden $2,03,14$, la lista anterior puede quedar con masas $(4,1,4,3,3)$ frente a $(7,7,1,4)$.
El corte nueve cae en la zona prohibida $(7,10)$.
Por masas decrecientes la reserva permite $(4,3,4,1,3)$ y cubre todas las ventanas.

## 2. El término menos tres no basta para todos los desempates

Se conserva el orden no decreciente de pesos y se exige que las filas sean de rayos reales sin herencias, como en el teorema.
Para esta garantía, incluida la libertad de desempatar, en el primer régimen no se puede sustituir el $-2$ por $-3$.

Use catorce puntos.
Sean $u_i,v_i,w_i$, para $1\le i\le4$, de pesos uno, dos y tres, respectivamente.
Agregue $p,q$ de pesos tres y nueve.
Las rectas largas son
$$
 \{u_i,v_i,w_i,q\}\quad(1\le i\le4),\qquad
 \{u_1,u_2,p\},\qquad\{u_3,u_4,p\}.
$$
No se repite ninguna pareja.
Agregando las parejas restantes como rectas ordinarias se obtiene una geometría simple de rango tres.
En las primeras cuatro rectas los pesos $1,2,3,9$ dan igualdad para las dos condiciones relajadas.
En las otras dos vale la desigualdad para $1,1,3$.

Tome todos los $u_i$, luego todos los $v_i$, después todos los $w_i$ y termine en $p,q$.
Las dos últimas filas tienen masas
$$
       A:\ 2,2,2,2,2,2,3,3,3,3,\qquad B:\ 6,6,6,6,3 ,
$$
aún sin fijar el orden de los rayos.
El margen es tres.
Un hueco seis iniciado en $s$ obliga a evitar cortes viejos en $(s,s+3)$.
Como los huecos de $A$ miden a lo sumo tres, tiene que haber exactamente uno de longitud tres iniciado en $s$.
Los cuatro huecos seis consumen así los cuatro huecos tres.
En cualquier orden de $B$ hay dos huecos seis consecutivos.
Entre el final del primer tres forzado y el inicio del segundo quedan tres unidades que se tendrían que llenar solo con doses.
Es imposible.

**Dos reparaciones.**
Las siguientes elecciones verifican también que la obstrucción se refiere únicamente a ese procedimiento y orden.

- Ponga $p$ antes de los cuatro $w_i$.
  La penúltima fila, con centro $w_4$, tiene una pareja $u_4,v_4$, tres $u_i$ sueltos, tres $v_i$ sueltos y cuatro sueltas de peso tres.
  Use $(3,1,2)$ repetido tres veces y termine con $(3,3)$.
  La última lista $(6,6,6,6,3)$ tiene zonas prohibidas abiertas desde $0,6,12,18$ de longitud tres.
  Todas quedan cubiertas por los huecos anteriores de longitud tres que empiezan en esas mismas abscisas.
- Conserve el orden objetado y permita una sola herencia según [Puente con herencia](PUENTE_CON_HERENCIA.md), §2.
  Use $A=(3,3,2,2,2,3,2,2,2,3)$ y los huecos $(6,6,3,6,3,6)$ en $B$.
  Dé edad tres a la primera esquina de $B$ y cero a las demás.
  La masa adicional tres paga esa edad.
  Los intervalos interiores son
  $$
                 [3,6],\ [9,9],\ [12,12],\ [18,18],\ [21,21].
  $$
  El primero hereda el corte tres de $A$.
  Los demás cortes interiores $6,8,10,12,15,17,19,21$ alcanzan respectivamente los puntos $9,9,12,12,18,18,21,21$ en su ventana de longitud tres.

En las dos construcciones las filas hasta la penúltima son ligeras.
Por tanto los órdenes anteriores pueden elegirse arbitrariamente.

## 3. Controles independientes

Preparé el [programa](revision_separacion_superior/prueba.py) y ejecuté las comprobaciones antes de consultar el del autor.
Reproduje el [registro propio](revision_separacion_superior/prueba.log) y el registro del autor sin diferencias.

Se ensayaron parejas de particiones sobre cinco puntos previos con pesos de uno a seis, agregando la letra nueva.
Se filtraron los pasos que tienen otros pesados y satisfacen las reglas de las rectas utilizadas.
Se recorrieron 66 705 pasos locales sumando tres regímenes, el segundo del teorema y el primero con términos $-1$ y $-2$.
Se generaron además 1024 geometrías por régimen, con tamaños entre seis y dieciséis.
Tras elegir los órdenes se revisaron de nuevo las ventanas en las pilas completas y el extremo máximo final.
Son 27 680 pasos en esas pilas.

El control incluye el ejemplo de paridad, los 1050 pares de órdenes distintos por masas en la obstrucción y las dos reparaciones.
En cada reparación se construyen los 5022 monomios, se verifica cierre por divisores y pureza, y se compara la serie por el numerador de las rectas.

## 4. Revisión de la obstrucción

El autor de la nota hizo dos comprobaciones del §2.
La primera fue la cuenta de las cuatro posiciones obligadas.
Para dos seises consecutivos la separación de los treses forzados deja una masa impar, sin otro tres disponible.
En la segunda comprobación revisó ambas reparaciones, incluido el orden de las filas anteriores.

El [control adicional](control_agudeza_superior.py) y el [registro](agudeza_superior.log) se obtuvieron sin consultar el código del ejemplo.
Se probaron los 1050 pares de órdenes de masas.
No hay transición puntual.
Para las dos reparaciones se reconstruyeron todas las filas, las ventanas y los 64 sitios.
La unión de los divisores tiene 5022 elementos en ambos casos.
Se verificó el numerador contra las rectas y las incidencias.
Es un control de la transición considerada, sin utilizar la enumeración del Teorema 4 de dos pesos mixtos.
