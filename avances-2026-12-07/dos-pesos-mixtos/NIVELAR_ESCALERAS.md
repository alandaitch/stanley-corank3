# Nivelar escaleras de exteriores con pesos distintos

30 de diciembre de 2026. Prueba candidata a mano.
No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ un matroide de rango tres sin lazos.
Trabajemos en la simplificación con pesos dados por las multiplicidades.
Fijemos una recta $A$. Sus puntos se llaman centros.
Sean $Q$ los $e\ge2$ puntos exteriores, de pesos $b_i$,
y pongamos $K=\sum_i b_i$, $b_*=\max_i b_i$.
Incluimos las rectas de dos puntos.

Cada centro agrupa los exteriores por sus rectas distintas de $A$.
Lo llamamos simple si todos los grupos son unitarios en cardinalidad.
Para cada centro no simple elijamos un grupo distinguido de tamaño al menos dos.
Para todo grupo $G$ sea
$$
                 \rho(G)=\sum_{i\in G}b_i-\max_{i\in G} b_i .
$$
Conviene distinguir un grupo de $\rho$ máximo.
Sea $C$ el máximo entre $b_*$ y los valores $\rho(G)$ de los grupos
no distinguidos de todos los centros.

Llamemos líneas de $Q$ a las intersecciones de las rectas con $Q$
que contienen al menos dos puntos. Estas líneas reparten los pares
de $Q$. Sea $\mathcal B$ la familia formada por los grupos distinguidos
y las demás líneas de $Q$ de tamaño al menos tres. Definamos
$$
             U=\sum_{L\in\mathcal B}\left(2+\binom{|L|}{2}\right).
$$

**Teorema candidato NDE1.** Si hay al menos $U+1$ centros simples
de peso al menos $C$, entonces el vector $h$ de independientes de
$N^*$ es una O-sucesión pura.
No se acotan los otros pesos ni el número de caídas.

En particular basta tener $4\binom e2+1$ centros de peso al menos
$\max(b_*,\lfloor K/2\rfloor)$.
En efecto $U\le3\binom e2$ y hay a lo sumo $\binom e2$ centros
no simples. Distinguimos en cada uno un grupo de $\rho$ máximo.
Si otro grupo $G$ tiene $\rho(G)>0$, la unión de ambos pesa
al menos $2\rho(G)$.
Si los grupos no distinguidos tienen a lo sumo dos elementos
basta el peso $b_*$ con la misma cantidad de centros.

Usamos el recorte de una pareja de columnas de la construcción
de [Quitar descensos](QUITAR_DESCENSOS_DE_UNA_UNIDAD.md)
para exteriores de un mismo peso. La novedad es mover la columna
que da la altura del descenso. Cada intercambio usa un centro
simple y elimina de la cuenta el producto asociado a un par
de exteriores. Primero describimos el mecanismo y luego hacemos
la cuenta para la matroide.

## 2. Regla de contacto para capas

Numeramos filas y columnas desde uno. Las edades son las distancias
a una marca avanzando hacia arriba o a la derecha. El histograma
se escribe en $z$ desde la edad cero. Sea $[d]=1+\cdots+z^{d-1}$
con $[0]=0$.

Una capa pasa de un perfil de alturas $P(x)$ a uno $P'(x)\ge P(x)$
en $1\le x\le K$. Ambos son no crecientes.
Partimos las abscisas en intervalos consecutivos.
En cada intervalo $I$ el perfil final es constante.
Si la parte nueva en $I$ no es vacía, marcamos
$(\max I,P'(\max I))$. Esta celda es nueva porque $P$ es
no creciente. Para cada $x\in I$ definimos
$$
                        M(x)=\max I+P'(x)
$$
incluso en los intervalos sin celdas nuevas.

Pedimos que $M$ sea no decreciente en $x$, y que al pasar a
la capa siguiente no disminuya en ninguna abscisa.
Entonces cada celda nueva de $I$ puede usar la marca indicada
y no hay otra más próxima. En efecto la primera se alcanza
dentro del rectángulo que domina. Las capas anteriores no pueden
dar una marca alcanzable porque $P$ es no creciente.
En la misma capa o en las siguientes, cualquier marca alcanzable
tiene suma de coordenadas al menos $M(x)$, lo que prueba la regla.

En una capa rectangular ordinaria con base horizontal se usan
anchos $b_i$ en algún orden y altura común $c$.
Da $[c]\sum_i[b_i]$. La función $M$ es no decreciente.
Para dos de estas capas consecutivas con igual orden vale la regla
sin restricción. Si se cambia el orden basta que la nueva altura
sea al menos $b_*$, pues el extremo derecho de un intervalo anterior
quedaba a distancia horizontal a lo sumo $b_*-1$.

## 3. Crear una escalera

Tomemos una línea $L$ de $s\ge2$ exteriores. En este apartado
los primeros anchos del tablero serán sus pesos $b_1,\ldots,b_s$
en algún orden. Sea
$$
     H_i=\sum_{l=i+1}^s b_l,\qquad
     T_L=\sum_{i=1}^s[b_i][H_i].
$$
Este último polinomio es simétrico en los pesos, pues
$$
      (1-z)^2 T_L=s-1-\sum_{i=1}^s z^{b_i}+z^{\sum_i b_i}.
$$
Para un conjunto de un elemento se usa $T=0$.

Construimos un tramo de capas por línea de $\mathcal B$.
Si $L$ es el grupo distinguido de un centro de peso $d$,
los demás grupos de ese centro se ponen a continuación, cada uno
con sus puntos consecutivos y uno de peso máximo primero.
Si $L$ no es distinguido, usemos $d=0$ y los demás puntos como
grupos individuales.

Empecemos el tramo con una capa ordinaria de altura al menos
$C$ con este orden de los puntos individuales.
Midiendo ahora desde su borde superior, agreguemos una capa
de alturas $d+H_i$ en los anchos de $L$, con un intervalo por
punto. En los grupos restantes la altura es $d$, con un intervalo
por grupo entero. El perfil es no creciente y la función $M$
es constante en $L$, luego crece por escalones.
El contacto con la capa ordinaria es inmediato porque los nuevos
intervalos son uniones de los anteriores.

La contribución de los primeros anchos es
$$
  \sum_i [b_i][d+H_i]=[d][w_L]+T_L,\qquad w_L=\sum_i b_i.        \tag{1}
$$
Se comprueba desarrollando $[d+H_i]=[H_i]+z^{H_i}[d]$.
Los demás grupos aportan cada uno $[d][w_G]$ con
$w_G=\sum_{i\in G} b_i$.

## 4. Mover la columna del descenso

En cada paso gastamos una capa de altura nominal $c\ge C$.
El nivel de referencia comienza en $d$ y sube en $c$ con el paso.
Los perfiles se describen por encima de ese nivel, que se
actualiza al terminar cada paso.
Fuera de $L$ las alturas relativas son siempre cero y ponemos
intervalos individuales. En el primer paso, dentro de cada
grupo anterior, el extremo del intervalo viejo supera al
nuevo en a lo sumo $\rho(G)\le c$ porque se puso primero un
peso máximo. Así se mantiene el contacto fuera de $L$.
Luego los intervalos de esa parte no cambian.

Recorremos $r=2,\ldots,s$.
Al comenzar $r$, los puntos $1,\ldots,r-1$ están en su orden
original a altura relativa $H_{r-1}=H_r+b_r$. Desde $r$ cada
punto $i$ tiene altura $H_i$. Movemos $r$ a la izquierda
intercambiándolo sucesivamente con $j=r-1,r-2,\ldots,1$.
Justo antes de un intercambio el orden es
$$
                 1,\ldots,j,\ r,\ j+1,\ldots,r-1,\ r+1,\ldots,s .
$$
Los primeros $j$ están a altura $H_r+b_r$ y desde $r$ hasta
el punto $r-1$ que ya haya cruzado se usa $H_r$.
Es decir, la altura de $r$ y de todos los puntos ya cruzados
es $H_r$. Los puntos de índice mayor que $r$ están a las
alturas originales $H_i$.

En el paso mantenemos todas las alturas relativas salvo la de
$j$, que baja en $b_r$. Se agregan entonces $c$ filas en cada
columna salvo en el ancho $b_j$, donde se agregan $c-b_r\ge0$.
Damos un solo intervalo a la pareja $j,r$, con marca en su
extremo superior derecho. Los otros puntos son individuales.
Después del paso se pueden permutar $j,r$ para preparar el
siguiente, pues quedaron a la misma altura.
Al terminar $r$ se restablece el orden original en el prefijo
ya nivelado de $r$ puntos. Al terminar $s$ se obtiene un
borde horizontal.

**Contacto.** En cada paso el perfil es no creciente.
Los descensos del nuevo perfil tienen por tamaño el ancho
$b_r$ al entrar en la pareja, si hay prefijo anterior,
y los $b_i$ al entrar en los puntos $i>r$.
Cada descenso es a lo sumo el ancho del intervalo al que se
entra. Así $M$ es no decreciente en la capa.

En el primer intercambio de $r=2$ se agrupan dos intervalos
anteriores y el perfil nunca baja en términos absolutos.
Dentro de un mismo $r$, al avanzar al intercambio siguiente
solo se parte la pareja anterior. En su porción izquierda,
de ancho $b_r$ después del intercambio, el extremo de intervalo
retrocede el ancho del punto ya cruzado. La altura allí aumenta
en $c$, suficiente para el retroceso. En la porción derecha
se conserva el extremo. El punto que se cruza ahora queda
en un intervalo más largo y su altura absoluta no baja.
Las demás posiciones conservan sus extremos.

Entre el final de $r$ y el comienzo de $r+1$ la última pareja
ocupaba el principio, con ancho $b_1+b_r$.
Restablecer el orden original solo vuelve a dividir esa pareja
en $1,r$ para $r=2$. Para $r>2$ el orden antes de restablecerlo
es $r,1,2,\ldots,r-1$. Al quitar $r$ del principio y ponerlo al
final, los antiguos extremos de los intervalos de $1,\ldots,r-1$
se desplazan a la izquierda en $b_r$.
Por tanto el nuevo extremo en cualquier abscisa del prefijo
retrocede a lo sumo $b_r$. La altura en los primeros $r-1$
puntos del orden original sube en $c$. En el ancho del punto
$r$ que va a intercambiarse con $r+1$, el nuevo extremo
sobrepasa todo el prefijo y la altura no baja.
Esto comprueba el contacto en todos los pasos.

Terminamos con una capa ordinaria de altura al menos $C$ en
el orden original. Por el mismo argumento, ahora con $r=s$,
ningún extremo anterior queda más de $b_s$ a la derecha del
nuevo. El contacto también vale aquí.

**Cuenta del intercambio.** La pareja ocupa un rectángulo
de ancho $b_j+b_r$ y alto $c$ salvo un recorte inferior
izquierdo de ancho $b_j$ y alto $b_r$. Solo se usa la marca
de la esquina superior derecha. La parte retirada tendría
histograma $z^c[b_j][b_r]$. Por tanto el aporte es
$$
   [b_j+b_r][c]-z^c[b_j][b_r]
        =([b_j]+[b_r])[c]-[b_j][b_r].                              \tag{2}
$$
Todos los demás anchos dan $[b_i][c]$. En total el tramo
descuenta exactamente $\sum_{\{i,j\}\subset L}[b_i][b_j]$
de lo que darían las capas ordinarias usadas en los intercambios.

## 5. Cerrar el tablero

Escojamos uno de los $U+1$ centros simples como punto $p$.
A los demás de esa reserva se les asignan las $U$ capas
ordinarias o de intercambio de todos los tramos. Cada una usa
como altura nominal el peso del centro asignado.

Ponemos primero las capas ordinarias de todos los centros
simples restantes, aun si son livianos, con igual orden de
exteriores. Luego ponemos los tramos completos, uno tras otro.
Sus capas ordinarias de entrada y salida permiten cambiar
el orden por el §2. Cuando no hay tramos, basta la parte inicial.
Se alcanza una altura constante $D$ igual a la suma de pesos
en $A\setminus\{p\}$. En efecto las alturas relativas de
cada tramo terminan en cero y cada centro no simple aportó
su peso $d$ en un solo tramo.

Fijemos para los exteriores el último orden ordinario.
Sobre el rectángulo agregamos la escalera de esos anchos,
con altura sobre cada ancho igual a la suma de los anchos
posteriores. Se obtiene por capas, desde el último punto
hasta el segundo. Para el punto $j$ agregamos su peso de
altura solo sobre los puntos de índice menor que $j$.
En cada uno de esos anchos ponemos la marca superior derecha.
Los intervalos individuales se mantienen siempre, incluso
cuando no crecen. Los perfiles son no crecientes. En los
extremos de intervalos la suma de abscisa y altura es constante
en la parte ya escalonada y no decrece en el resto.
Así se cumplen las condiciones del §2. El aporte es
$$
                           \sum_{\{i,j\}\subset Q}[b_i][b_j].       \tag{3}
$$

El tablero es el de
[Transversales acotadas](TRANSVERSALES_ACOTADAS.md), §2,
para el punto $p$ con el rayo $A\setminus\{p\}$ al final.
Como $p$ es simple, cada otro rayo es un punto individual.
Usamos solo la reducción al tablero, sin las condiciones
de tamaño del teorema de esa nota.
Se pide sumar $T$ sobre las rectas que evitan a $p$.

A cada centro no simple de peso $d$ y a cada grupo $G$ suyo
le corresponde $[d][w_G]+T_G$ por (1).
A cada otro centro simple, salvo $p$, le corresponde la
contribución ordinaria de su peso. Faltan las rectas
enteramente exteriores con su $T$.
Por tanto la suma requerida contiene exactamente un $T_L$
por línea de $Q$, además de los productos con los centros.
Para las líneas de $\mathcal B$, el término $T_L$ se obtuvo
al empezar el tramo y la resta de (2) cancela las parejas
de (3) en esa línea. Para las que no pertenecen a $\mathcal B$
basta el término de (3) porque son parejas. Los productos
con los centros se obtuvieron completos. Esto termina
la demostración. $\square$

El argumento permite reducir la reserva. Solo la primera
capa de intercambio de cada grupo distinguido necesita
cubrir los $\rho(G)$ de los otros grupos del mismo centro.
Basta que cada una de esas capas alcance su máximo propio
y que todas las capas de la reserva alcancen $b_*$.
El punto $p$ puede ser cualquier centro simple adicional.

## 6. Control auxiliar

El [programa](control_nivelar_escaleras.py) comprueba 348 casos
con dos a once puntos exteriores. Verifica las desigualdades de
cada capa y reúne sus marcas. Para cada posición de la proyección
busca el mayor exponente de la tercera variable entre los máximos
que la dominan. Suma los divisores por grados mediante intervalos
y compara todos los coeficientes del numerador con el cálculo
por rectas. Incluye el uso de la reserva reducida del §5.
Se ensayaron 1 169 tramos con 4 899 intercambios, 73 869 marcas
y 2 293 188 celdas. La masa total máxima fue 624.

El [registro](nivelar_escaleras.log) se reproduce con Python 3.12
y aserciones activas.

~~~sh
python3 -B control_nivelar_escaleras.py | diff - nivelar_escaleras.log
~~~
