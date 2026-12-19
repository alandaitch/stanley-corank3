# Una reserva compartida por dos centros

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Usamos los datos de [RESERVAS_CENTROS](RESERVAS_CENTROS.md), abreviada RC. En una recta completa se admiten pesos enteros positivos arbitrarios. Los $n$ exteriores tienen un peso común entero positivo $w$. Toda recta distinta de la primera contiene a lo sumo tres exteriores. Llamamos $p$ a la cantidad de centros con alguna terna y al menos dos rayos no unitarios.

**Teorema.** Para $n$ suficientemente grande basta $n\ge3p+12$ para que el vector $h$ del dual de la expansión sea una O-sucesión pura. No se limita la cantidad de ternas que evitan la recta de los centros.

La prueba es a mano. En RC se pagaban los doses de las ternas libres solo con las unidades que no habían sido reservadas. Aquí también usamos las unidades en espera. Para no perder una unidad por paridad en demasiados lugares, juntamos las reservas de dos centros cuyos tiempos son cercanos.

Retiramos los centros binarios y los de perfil $(1,1)$ como en RC. Podemos suponer $p\ge2$. El perfil de cada centro conservado $i$ consta de $t_i$ ternas y $s_i-t_i$ pares. Sus dos tiempos de aumento son
$$
 a_i=n-t_i-s_i,\qquad b_i=n-t_i .
$$
Tenemos
$$
 a_i\ge n/3\ge p+4,\qquad b_i\ge 2n/3\ge 2p+8,
 \qquad b_i-a_i=s_i\ge2.
 \tag{1}
$$
En la fila $r=0,\ldots,n-1$ la parte del centro incluye, además de su peso, tantas unidades como tiempos suyos ya se alcanzaron. Una unidad tiene masa $w$.

## 2. Dos intervalos para las reservas

Daremos a cada centro una reserva en cada uno de los intervalos de instantes
$$
 I_1=[4,p+3],\qquad I_2=[p+4,2p+3].
$$
En cada intervalo se usarán todos los instantes una sola vez. La primera reserva estará disponible antes del primer aumento y la segunda antes del segundo. La unidad de tiempo uno va a la izquierda de todos los centros. Las de tiempos dos y tres y todos los instantes posteriores a $I_2$ se agregan a la derecha de todos.

Por cada valor distinto de $a_i$ que pertenezca a $I_2$ elegimos un solo representante entre los centros de ese valor. Ponemos a todos los representantes después de los demás centros. En $I_2$ fijamos la reserva de cada representante en su propio instante $a_i$.

Sea $h=\lceil n^{2/3}\rceil$. Dividimos el intervalo $[1,n-1]$ en intervalos consecutivos de longitud $h$, salvo quizá el último. Las parejas de datos $(a_i,b_i)$ caen en $O(n^{2/3})$ celdas de esa cuadrícula. En cada celda emparejamos los centros de dos en dos, por separado dentro de los representantes y dentro de los demás. Sobra a lo sumo uno por celda y por clase. Cada pareja va junta en el orden de centros. Los sobrantes van como bloques individuales. Se conserva la separación entre representantes y demás centros.

En $I_1$ asignamos a cada pareja dos instantes consecutivos y a cada sobrante uno. En $I_2$ las dos reservas de una pareja de representantes distan menos de $h$. Falta completar $I_2$ para los demás. Necesitaremos una regla especial si los dos centros de una pareja suben en el mismo instante.

### 2.1. Preparar los aumentos simultáneos

Para una pareja, llamamos común a un instante de aumento de ambos centros. Ante un instante común $d$ queremos dejar una unidad entre ellos desde algún instante $l<d$ hasta la fila $d-1$. La unidad desaparecerá como unidad suelta justo en el aumento. Elegimos los instantes $l$ como sigue.

- Si $d$ pertenece a $I_2$, por (1) es el primer aumento de ambos. Son dos no representantes, pues no hay dos representantes para el mismo instante. Agrupamos estos aumentos comunes por el intervalo de longitud $h$ al que pertenece $d$. Para cada intervalo con alguno, tomamos como $l$ común a todos ellos el menor de esos $d$ menos uno, salvo que este valor sea $p+3$. En ese caso mantenemos $l=p+3$ y fijamos la última reserva de $I_1$ en el bloque más a la derecha de todos los que se preparan en este instante.
- Para cualquier otro instante común $d$ tomamos $l=d-1$. Por (1) no hay aumentos en $I_1$. Si $d=2p+4$, entonces $l$ es el último instante de $I_2$ y el aumento común es el primero de dos no representantes.

Para que se pueda poner la unidad entre los centros, en cada instante de preparación $l$ dentro de $I_2$ se requiere que la reserva de ese instante no sea para un bloque anterior a ninguno de los que se preparan. Si ya se fijó para un representante, esto se cumple. En otro caso la fijamos para uno de los dos centros del bloque más a la derecha de los que se preparan en ese instante.

La regla es compatible con todas las asignaciones. En efecto, para $l\in I_2$ solo se preparan primeros aumentos. Cada bloque interviene en una sola de esas decisiones como máximo. El número de instantes así fijados para no representantes es $O(n^{1/3})$, uno por intervalo y quizá uno más por el paso a $2p+4$. Cuando $l=p+3$ la última pareja de reservas de $I_1$ se puede asignar al bloque indicado, sin perder la consecutividad.

Completamos $I_2$ asignando a las parejas que aún tienen libres ambas reservas dos instantes consecutivos entre los todavía disponibles, sin exigir que sean consecutivos en $I_2$. La suma de las distancias en esas parejas es a lo sumo $p$ si usamos los instantes disponibles en orden. Completamos las demás posiciones en cualquier orden.

## 3. Distribución de unidades y cortes

En cada bloque las unidades de sus reservas se acumulan a su derecha, salvo las que ya recibió un centro y la que se prepara entre dos centros. La unidad de un intervalo de preparación $[l,d)$ se toma de esas reservas. Para una pareja hay a lo sumo dos intervalos de preparación y son disjuntos. El de un segundo aumento común comienza justo antes de ese segundo aumento. Los aumentos de un mismo centro distan al menos dos. Si un instante común es el primero de un centro y el segundo del otro, es el único común de la pareja.

La distribución es posible. Antes de $p+3$ no se necesitan unidades en los centros ni en los huecos intermedios. Desde $p+3$ y hasta el final de $I_2$ se dispone de al menos dos reservas por pareja. Solo son posibles primeros aumentos. Si hay una preparación, ambos centros aún tienen valor cero. En otro caso la pareja usa a lo sumo dos unidades. Después de $I_2$ están las cuatro reservas. En la preparación de un aumento común que falta, los centros tienen a lo sumo una unidad cada uno. Los bloques individuales tienen una reserva antes de cada aumento por (1).

Sea $A$ la cantidad de unidades a la izquierda del bloque, incluidas las que se sumaron a centros anteriores. Sube en cero o uno. En un aumento de cualquier centro del bloque, $A$ no cambia. En efecto, un aumento durante $I_2$ fija la reserva de un representante de ese mismo valor. El representante está en el mismo bloque o a la derecha. No hay otros aumentos antes de terminar $I_2$. Durante una preparación $A$ tampoco cambia en el instante de inicio, por §2.1.

Para una pareja de alturas $x,y$ en la fila actual, sea $g$ uno cuando hay una unidad en preparación y cero en otro caso. Las cantidades acumuladas inmediatamente antes y después de cada centro son
$$
 A,\qquad A+x,\qquad A+x+g,\qquad A+x+g+y.
$$
Todas suben en cero o uno. En el comienzo de una preparación solo sube $g$. En un aumento simultáneo $x,y$ suben en uno y $g$ baja en uno. En un aumento aislado no cambia $g$. No hay un aumento en el comienzo de una preparación de ese bloque. Para los primeros aumentos esto es inmediato y para los posteriores sirve la separación de dos pasos. En los bloques individuales basta la constancia de $A$ en el instante de aumento.

Así los extremos de cada tramo de unidades suben en cero o uno en coordenadas de unidades, además de una misma suma fija de pesos propios. Los cortes de la fila menor alcanzan la misma posición o una desplazada en $w$ en la mayor. Esto da la ventana y permite fusionar parejas disjuntas de unidades en cualquier fila por el argumento de [CUATRO_TIEMPOS, §4](CUATRO_TIEMPOS.md).

## 4. Paridad

Contamos sobre todas las filas cuántos tramos de unidades tienen longitud impar. Los dos tramos exteriores cuestan a lo sumo $2n$. Los bloques individuales cuestan $O(n^{5/3})$, pues son $O(n^{2/3})$.

En una pareja sean $\alpha,\alpha'$ sus tiempos de reserva en $I_1$ y $\beta,\beta'$ los de $I_2$. Con subíndices uno y dos para sus centros, los dos tramos de unidades de esa pareja contribuyen a lo sumo
$$
 |\alpha-\alpha'|+|\beta-\beta'|+
 |a_1-a_2|+|b_1-b_2|+2\sum_r g(r)
 \tag{2}
$$
filas impares en total. En efecto, el tramo intermedio mide $g$. El de la derecha mide la cantidad de reservas ya hechas menos $x+y+g$. La suma de dos indicadores de tiempos ya alcanzados es impar solo entre esos tiempos. La paridad de la resta se controla sumando estas cotas. Para el último bloque se puede contar su tramo y el de las unidades libres finales por separado, lo que solo aumenta la cota.

La primera distancia de (2) es uno y las dos distancias entre aumentos son menores que $h$. Las preparaciones duran a lo sumo $h$ por aumento. Para la segunda distancia, en las parejas de representantes basta $h$. En las no representantes sin reserva especial basta $p$ sumado sobre todas ellas. Hay $O(n^{1/3})$ parejas con reserva especial y en cada una basta $p$. En conjunto se pierden por paridad
$$
 O(n^{5/3}+nh+n^{1/3}p)=o(n^2)
$$
unidades como máximo.

## 5. Balance

Antes de fusionar hay $F=\binom n2-\sum_i(2t_i+s_i)$ unidades sueltas en total. Se tiene $F\ge\binom n2-pn\ge n^2/6$ por $n\ge3p+12$. Las $V$ ternas sin centro del núcleo piden $V\le F/3$ parejas. Se dispone de al menos $(F-o(n^2))/2$ parejas por §4. Elegimos exactamente $V$. Si tenemos que reinsertar centros de perfil $(1,1)$, incluimos la pareja final de la fila $n-1$, sin disminuir la capacidad al emparejar desde la derecha. En esa fila siempre están las dos unidades de tiempos dos y tres.

La primera parte mide al menos $w$ en todas las filas positivas. Se aplican el balance y las reinserciones de RC. Esto prueba el teorema. $\square$

**Límite.** En el método con una reserva privada por cada altura, las unidades en espera pueden estar aisladas en tramos de tamaño uno. La estimación de RC descarta todas esas unidades para pagar las ternas. Al compartir las reservas y preparar solo los aumentos simultáneos quedan pocas pérdidas por paridad. La construcción todavía necesita que la primera reserva de cada centro esté disponible antes de sus aumentos. No cubre sin más $p>n/3$.

[Revisión independiente](REVISION_PAREJAS_RESERVAS.md).
