# Revisión independiente de la obstrucción en planos proyectivos

25 de diciembre de 2026. Segunda lectura por Codex (OpenAI).

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta

Revisé [Obstrucción a las esquinas máximas](OBSTRUCCION_MAXIMOS.md).
Desarrollé el control para el plano ternario antes de leer el código del autor.
La prueba candidata para todos los órdenes $q\ge3$ es a mano.

En el recorrido inverso, el conjunto de verticales que siguen a una horizontal da su vecindario saliente.
Esos conjuntos se anidan y la ausencia de lazos implica transitividad.
En particular no se pierde una arista ya creada al dividir otros bloques.
La restricción de las aristas a una recta es exactamente la de las divisiones ya realizadas sobre ella.
Esto usa que dos puntos determinan una sola recta.

Las dos clases de primeros pasos entre exteriores son necesarias.
La recta puede seguir intacta o tener solo el centro separado.
En el primer caso, si su centro está en $A$, todas las verticales del bloque $B$ deben quedar a la derecha del intercambio.
Si el centro pertenece a $P$, su horizontal participa en el intercambio.
Si pertenece a $Q$, su horizontal sigue a su vertical.
En ambos casos las verticales de $B$ quedan en $Y$.
La prueba de la nota trata las dos posibilidades y sus reflejos.

Verifiqué también las cotas de las estrellas.
En dos centros salientes, la inclusión de vecindarios exteriores obliga al segundo a cubrir todas las direcciones de su haz distintas de la recta inicial.
La última estrella de ese centro ya tiene en su etiqueta todos los exteriores y el propio centro.
La comparación de cardinalidades excluye esa situación.
La misma cuenta vale con entrantes.
El paso a pesos que preservan el orden de las cardinalidades es válido porque las etiquetas son masas de conjuntos sin repeticiones.

## 2. Refuerzo a mano para pesos de razón menor que dos

**Resultado candidato.**
La imposibilidad de completar los recortes con letras indivisibles y máximos vale también si el peso mayor es estrictamente menor que el doble del menor.
No se exige ordenar las masas por cardinalidad.

Use los §§2–4 de la nota.
Sea $F$ el conjunto de $q^2$ puntos exteriores a la primera recta $C$.
Escriba $R$ para la recta del primer paso que añade una arista entre exteriores.
Ponga $T=R\cap F$, de tamaño $q$, y llame $c$ al punto de $R$ en $C$.
En ese paso la etiqueta es
$$
 \lambda=w(X)+w(Y)+w(L)\le w(C)+w(T).
$$
El bloque dividido es $L=R$ o $L=T$.
En las comparaciones de conjuntos, tras cancelar puntos comunes, cualquier grupo de al menos $2r$ puntos pesa estrictamente más que un grupo de $r>0$ puntos.

**Unicidad de los centros activos de cada tipo.**
Si hubiera dos centros salientes, uno de ellos, $d$, habría enviado todas sus estrellas como en la nota.
Su última estrella tuvo etiqueta al menos $w(F)+w_d$.
Frente a $w(C)+w(T)$ se cancelan $T$ y $d$.
Quedan $q(q-1)$ puntos frente a $q$.
Es imposible porque las etiquetas inversas no decrecen y $q\ge3$.
Lo mismo vale para dos centros entrantes.
Por transitividad, los centros salientes están en $A$ y los entrantes en $B$.
Se tienen $X\subseteq A$, $Y\subseteq B$ y $|X|,|Y|\le1$.

**Reducción a un centro entrante.**
Podemos suponer $c\in A$ por simetría.
Si $L=R$, ya vimos que $B\subseteq Y$.
Si $L=T$, el centro $c$ había enviado la estrella de $R$.
Esa estrella tuvo etiqueta al menos $w(R)+w(B)$, pues todas las aristas de $c$ hacia $B$ estaban presentes desde el primer paso.
Además $c\in X$ porque había enviado aristas hacia todos los exteriores de $Q$.
Por tanto $X=\{c\}$ y $\lambda=w(R)+w(Y)$.
La comparación y la positividad obligan de nuevo a $B\subseteq Y$.
En ambos casos $B=Y=\{d\}$ para un centro entrante $d$.

**Primera comparación.**
La última estrella recibida hasta entonces por $d$ tuvo etiqueta al menos
$$
                     w(C)+w(D),
$$
donde $D$ reúne los exteriores de todas las estrellas que ya recibió.
En efecto, todos los demás puntos de $C$ ya enviaban una arista a $d$.
Los exteriores incorporados o recibidos antes de esa última estrella figuran también en su etiqueta.
Si recibió $r$ estrellas, $|D|=qr$ y $|D\cap T|=r$.
Cada una de esas rectas corta a $R$ en un exterior distinto.

Si $L=T$ o $X$ es vacío, entonces $\lambda=w(R)+w_d$.
Al comparar con la cota previa se cancelan $c,d$ y $D\cap T$.
Quedan $q-1+r(q-1)\ge2(q-1)$ puntos de la etiqueta previa frente a $q-r\le q-1$ de la actual.
Esto es imposible, también si el segundo conjunto es vacío.

**Recta intacta con los dos centros.**
Solo resta $L=R$ y $X=\{e\}$ con $e\in A$ distinto de $c$.
Ahora $\lambda=w(R)+w_d+w_e$.
Si $r\ge2$, la comparación anterior deja al menos $q-2+2(q-1)$ puntos frente a lo sumo $q-2$.
Es otra contradicción.

Si $r=1$, los exteriores de $P$ ya enviaban aristas a $d$.
Como $D$ solo contiene un punto de $T$, hay un único exterior en $P$ y los otros $q-1$ están en $Q$.
El centro $e$ ya enviaba aristas a todos estos últimos.
Para ello debió enviar al menos $q-1$ estrellas, pues cada una toca a $T$ en un punto.
Su última estrella tuvo etiqueta al menos
$$
                    w_e+w_d+w(J),
$$
con $J$ la unión de los exteriores de esas estrellas.
Aquí se usó que $e$ ya enviaba una arista a $d$.
Se tienen $|J\setminus T|\ge(q-1)^2$ y $|T\setminus J|\le1$.
Cancelando $e,d$ y $J\cap T$ quedan al menos $(q-1)^2\ge4$ puntos frente a lo sumo dos, contando también $c$.
La contradicción completa el refuerzo.

## 3. Comprobación independiente

El [programa de vecindarios](revision_obstruccion_maximos/revisar_maximos.py) produjo el [registro unitario](revision_obstruccion_maximos/revisar_maximos.log).
El [control con pesos](revision_obstruccion_maximos/revisar_pesos.py) produjo el [segundo registro](revision_obstruccion_maximos/revisar_pesos.log).
Use Python 3.10 o posterior con aserciones.

~~~sh
python3 -B revision_obstruccion_maximos/revisar_maximos.py
python3 -B revision_obstruccion_maximos/revisar_pesos.py
~~~

Construí el plano ternario con representantes normalizados.
Guardé las filas de la relación de aristas como máscaras.
Las filas iguales identifican las horizontales de un tramo $H$.
Si $V$ es su vecindario, el tramo vertical precedente tiene por conjunto de letras la diferencia entre el vecindario anterior y $V$.
Para la primera fila use todos los puntos como vecindario anterior.
El conjunto $U$ de horizontales previas se obtiene reuniendo las clases de filas estrictamente mayores.

Para dividir $L$ entre estos dos tramos, los puntos exclusivos del horizontal deben quedar en $P$ y los exclusivos del vertical en $Q$.
Recorrí todas las elecciones de los comunes y exigí que $L$ cupiera en la unión.
El coste es $w(U)+w(V)+w(L)$.
Se probaron todas las divisiones no vacías con coste al menos el precedente.
El estado siguiente añade $Q$ al vecindario de cada punto de $P$.

Con pesos uno fijé la primera recta y probé las tres particiones de tamaños distintos.
Para $1+3$ y $3+1$ obtuve 28852 prefijos por caso.
Para $2+2$ obtuve 63961.
Las cuentas por nivel coinciden con las de la nota.
La simetría por cambios de base es suficiente para estas reducciones.
Para el lado de tamaño uno se extiende su punto con otro cualquiera de la recta antes de completar la base.

Con pesos no constantes admití las 182 primeras divisiones dirigidas, sin reducir por simetrías.
Numeré los representantes ternarios normalizados en orden lexicográfico desde cero.
Usé primero los pesos $101+(37i\bmod101)$ y después $100,199$ alternados, empezando por 100.
En el noveno paso quedaron respectivamente 653808 y 1004976 prefijos.
En ninguno hubo paso décimo.
Estas cuentas son ilustrativas.

## 4. Segunda vuelta

Leí el código del autor y reproduje su registro y el mío.
Comprobé sus columnas de $\mathrm{PG}(2,3)$ y el criterio local de cortes.
Una parte de altura tres permite una caída de dos únicamente si la columna derecha termina una parte una unidad sobre el inicio de la parte izquierda.
Las listas excluyen esa posibilidad.
No quedan objeciones matemáticas pendientes.
