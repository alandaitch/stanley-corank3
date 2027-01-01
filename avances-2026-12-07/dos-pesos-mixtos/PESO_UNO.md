# Reconocer una inserción para todos los pesos a partir del peso uno

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Prueba local

Sean $G\subseteq J$ ideales de orden finitos no vacíos en $\mathbb N^3$,
puros de grados respectivos $d,d+1$.
Trabajamos con exponentes desde cero.
Escribimos $H_F=\sum_{u\in F}t^{|u|}$ y $\Delta=J\setminus G$.
El rayo de índice $i$ y base $b$ contiene todos los exponentes no negativos
que dan $b$ al suprimir la coordenada $i$.
Denotamos esa supresión por $\pi_i$.

Queremos elegir un eje $i(a)$ en cada maximal $a$ de $J$.
Al retroceder una unidad por ese eje exigimos
$$
                 a_i=0\quad\text{o}\quad a-e_i\in G .                 \tag{1}
$$
El primer caso da una caja vacía.
Para $f\ge1$ tome $J_f$ generado por los $a+(f-1)e_{i(a)}$.
En particular $J_1=J$.
Se pide
$$
       H_{J_f}=H_G+[f](H_J-H_G),\qquad [f]=1+t+\cdots+t^{f-1}.        \tag{2}
$$
Si $G,J$ certifican la eliminación y la inserción con peso uno,
la identidad de eliminación y contracción da exactamente (2) como serie buscada.
Es la misma traslación simultánea que en [Cilindros de inserción](CILINDROS_DE_INSERCION.md).
Se supone que la eliminación conserva el rango y que la clase entra por primera vez.

**Teorema candidato PUNOX1.**
Existe una elección con (1) que cumple (2) para todos los pesos positivos
si y solo si se cumple la prueba siguiente, por separado en cada maximal $a$ de $J$.

> Hay un eje $i$ tal que cada rayo paralelo a $i$ que corta la caja $[0,a]$
> contiene exactamente un punto de $\Delta$.

No se exige que los ejes que pasan las pruebas individuales sirvan juntos tal como se eligieron.
El §3 construye una elección simultánea.
Todo maximal de $G$ se obtiene al retroceder.
En la aplicación se puede formar una pila tropical tipada para la incorporación
de todas las copias consecutivas de la clase nueva.

La decisión es polinómica en la cantidad de maximales y la longitud binaria de sus coordenadas.
No enumera los exponentes de las cajas.
Se fijan **ambos** ideales.
Falta probar la existencia de una pareja que pase el criterio en general.

## 2. Un conteo en cualquier cantidad de variables

**Lema candidato PUNOX2.**
Con $c\ge2$ variables y una elección fija que cumple (1),
sea $E_i$ la unión de las cajas $[0,\pi_i a]$ de los maximales de eje $i$.
Son equivalentes las tres condiciones siguientes.

1. Vale (2) para todo $f\ge1$.
2. Se tiene $\sum_i |E_i|=|\Delta|$.
3. Cada rayo de base en $E_i$ y dirección $i$ contiene un solo punto de $\Delta$,
   y esos puntos no se repiten entre rayos elegidos.

Además, la suma del punto 2 siempre es al menos $|\Delta|$.

**Prueba.**
Al hacer crecer $f$, la unión de cajas de cada eje crece en $|E_i|$
puntos por unidad de peso.
Las intersecciones entre ejes distintos permanecen en una caja fija,
pues cada una de sus coordenadas está acotada en alguno de los dos ejes.
Por tanto, al dividir el cardinal total por $f$ y pasar al límite se obtiene
$\sum_i |E_i|$.
La igualdad (2) evaluada en uno da la condición 2.

Sea $G_i$ la unión de las cajas de eje $i$ tras retroceder,
$U_i$ la unión inicial de ese eje en $J$ y $C_i=\pi_i^{-1}(E_i)$.
Cada rayo de $C_i$ tiene en $U_i$ un punto más que en $G_i$.
Llámelo punta.
Por (1), $G_i\subseteq G$.
Cada punto de $\Delta$ debe ser punta de al menos un rayo.
Esto da la cota y, con igualdad, todas las puntas son distintas y están en $\Delta$.

Veamos que con igualdad en cada rayo de $C_i$ el segmento de $G_i$
coincide con el de $G$.
Si fuese más corto, su punta estaría en $G$.
Además ningún punto de $\Delta$ en ese rayo puede estar por encima de la punta.
En efecto, tal punto pertenecería a $U_j$ para otro eje $j$.
Por divisibilidad la punta también pertenecería a $U_j$.
Como no está en $G$, sería una punta repetida.
Esto demuestra 3.
La vuelta de 3 a 2 se sigue de que las puntas cubren $\Delta$.

Bajo la condición 3, fuera de $G$ dos cilindros $C_i,C_j$ distintos no pueden cortarse.
En caso contrario elija un punto mínimo del cruce fuera de $G$.
Sería el primer punto fuera de $G$ en ambos rayos, una punta repetida.
Aquí el primer punto de un rayo puede tener coordenada axial cero.
Luego al pasar de $J$ a $J_f$ solo se agregan los siguientes $f-1$ puntos
tras cada punta, sin coincidencias.
Esto da (2).
También $\bigcup_i G_i=G$, pues cualquier punto de $G$ pertenece a algún $U_i$
y allí no puede ser punta.
$\square$

En particular, con igualdad se obtiene la prueba individual de PUNOX1.
El argumento no requiere la serie de una matroide.

## 3. Cómo juntar las elecciones en tres variables

Para cada eje $i$ tome ahora $B_i$ formado por todas las bases $b$
tales que para cada $b'\le b$ el rayo de base $b'$ de ese eje
tiene exactamente un elemento de $\Delta$.
Son ideales de orden finitos, posiblemente vacíos.
Los cilindros $V_i=\pi_i^{-1}(B_i)$ cubren $J$ por la prueba individual.
Aplique [SCINX1](SECTORES_EN_CILINDROS.md) a su unión.
Da un color $s(x)$ tal que $x\in V_{s(x)}$ y conserva el color
al subir por ese eje o bajar por los otros.

Use $i(a)=s(a)$ para todo maximal de $J$.
Se cumple (1), pues $a$ es el único punto de $\Delta$ en su rayo elegido.
Cada $E_i$ de PUNOX2 está contenido en $B_i$.
Vamos a verificar que un punto $q\in\Delta$ en un rayo de $E_i$ tiene color $i$.
Por definición hay un maximal $a$ de color $i$ con $\pi_i q\le\pi_i a$.
Si $q_i<a_i$, se tendría $q\le a-e_i\in G$.
Por tanto $q_i\ge a_i$ y la monotonía da el color $i$ en $q$.
Así las puntas no pueden repetirse entre ejes.
PUNOX2 prueba (2) y la afirmación sobre los maximales de $G$.

**Pila.**
En la terminología de [Pilas tropicales](../../avances-2026-11-29/general/RESULTADO.md), §3.1,
use la firma $s$ en los maximales $u$ de $G$.
Se cumple $u+e_{s(u)}\in J$, pues el rayo elegido tiene un punto nuevo
y $u$ es el último del rayo en $G$.
Se obtiene un maximal de $J$ de ese mismo color.
Las imágenes son distintas porque el color permite invertir el paso.
Si un maximal adicional $a$ violara la regla de la recta con $u$ de color $i$,
tendría $a_i>u_i$ y $\pi_i a\le\pi_i u$.
Por monotonía su color sería $i$.
Luego $a-e_i$ sería maximal de $G$ por (1) y tendría color $i$
por monotonía desde $u$.
Esto daría la imagen $a$, contradicción.
En las copias siguientes se mantiene la firma sobre las traslaciones
de los maximales de $J$, pues se sube por el propio color.
No hay coincidencias ni se requieren nuevos maximales.
Se respetan los colores guardados para la clase entrante.
El argumento solo trata copias consecutivas.
$\square$

## 4. Decisión sin desarrollar las cajas

Para cada eje $i$ y cada coordenada transversal corte los enteros no negativos en cero
y justo después de cada valor que aparece en esa coordenada entre los maximales de $G$ o $J$.
En cada rectángulo producto de intervalos consecutivos
las dos longitudes de los rayos son constantes.
Cada una es el máximo de $a_i+1$ entre los maximales correspondientes
con $\pi_i a$ por encima o igual a la esquina inferior, o cero si no hay ninguno.
La diferencia de las longitudes cuenta $\Delta$ en el rayo.
Los rectángulos finales ilimitados tienen diferencia cero.
Las bases que pasan la prueba de $B_i$ se reconocen con mínimos y máximos
de esas diferencias en los rectángulos anteriores o iguales en las dos coordenadas.

Para $m$ maximales en total hay $O(m^2)$ rectángulos por eje.
Una pasada directa sobre los maximales por rectángulo y acumulación por filas y columnas
usa $O(m^3)$ comparaciones y operaciones aritméticas sobre enteros de longitud
a lo sumo la de las coordenadas más una cantidad constante de bits.
Esto basta para decidir el criterio.

## 5. Construcción y controles

El [programa](peso_uno.py) usa los rectángulos del §4 y elige como tercer eje el último.
Para saber si el cono del primer color llega a $(x,y,z)$ desde fuera
de la base $B_3$, basta ensayar la abscisa $x$ y la menor ordenada $y'\ge y$
con $(x,y')\notin B_3$.
En efecto, con la notación de SCINX1, al aumentar la abscisa de un posible origen
se debilita la cota $Q$ y se sigue fuera de $B_3$.
Al reducir la ordenada hasta $y'$ se aumenta débilmente $P$.
Basta por tanto pedir $P(y')>Q(x)$ y $P(y')>z$.
Se procede de forma simétrica para el segundo color respetando el desempate de SCINX1.
Así se construyen los ejes dentro de la misma cota de operaciones.

En tres variables y $d=0,1,2$ se recorrieron los 45 381 pares anidados
de ideales puros de los grados indicados.
Se examinaron las 7 302 605 listas de ejes que cumplen (1).
El criterio por rayos coincidió con la existencia de una lista con igualdad de cardinales
en PUNOX2, y en los 6 020 pares positivos la construcción dio una de ellas.
Para las listas con igualdad se contaron los divisores en pesos dos y $d+4$.
Para $d<2$ se comprobaron también las demás listas en el último peso.
Como ensayo de enteros grandes se usó además un solo maximal
con las tres coordenadas iguales a $10^{50}$ y sus tres sucesores.
El [registro](peso_uno.log) no interviene en las pruebas.

~~~sh
python3 -B peso_uno.py | diff - peso_uno.log
~~~
