# Parches para dos rectas exteriores de la misma masa

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

En una geometría de rango tres sin lazos fije un punto $p$ de peso entero positivo arbitrario.
Todos los demás puntos tienen peso uno o dos y suman masa $D$.
Llame rayos a las rectas por $p$ quitando $p$ y exteriores a las rectas que evitan $p$.
Incluya las rectas de dos puntos.
Ordene las masas de los rayos como $g_1,\ldots,g_s$.
Ponga
$$
               W=D-g_1,\qquad H=D-g_s.
$$
Conviene poner las dos mayores masas en los extremos.
Para cada exterior $L$ escriba $u_L$ para su cantidad de puntos de peso uno.
Sea $n_l$ la cantidad de exteriores de masa $l$ y $K$ la masa exterior máxima.
Defina
$$
  Q=\sum_L\lfloor u_L/2\rfloor,\qquad
  \sigma_l=\max\left(0,(l-2)^2-\left\lfloor\frac{(l-1)^2}2\right\rfloor\right).
$$

Para los rectángulos del §3 que se usen, denote por $X$ el ancho máximo y por $Y$ la altura máxima.
Se permite girar cualquier rectángulo intercambiando sus dos ejes.
Si no hay rectángulos tome $X=Y=1$.
Siempre se pueden usar las cotas $X=Y=K$.

**Teorema candidato a mano.**
Hay un certificado de Stanley para el dual de la expansión si
$$
               Q\ \ge\ (Y-1)W+(X-1)H+\sum_{n_l\ \mathrm{impar}}\sigma_l.   \tag{1}
$$
La misma elección de marcas sirve para todos los pesos positivos de $p$.

El primer término cubre la pérdida por los bordes del tablero.
El segundo se debe a una recta que puede quedar sin pareja por cada masa.
En el interior no hay pérdida para una pareja de exteriores de la misma masa.
No se exige que tengan la misma lista de pesos.

El resultado aplica con $K$ arbitrario.
Para masa exterior a lo sumo cuatro ya se conoce un resultado sin condición de reserva en [Cuadrados por rayos](CUADRADOS_RAYOS.md).
Aquí se admite que las exteriores tengan masas mayores, incluso en familias donde $K$ crece con $D$.

## 2. Edades requeridas

Si al quitar $p$ queda rango dos, hay una suma directa y basta el producto de la escalera de rango dos y la cadena del peso de $p$.
Suponga que queda rango tres.

Use el tablero inferior $E$ de [Marcas](../../continuacion-ponderada/raiz/MARCAS.md).
Tiene un rectángulo de anchos $(D-a,a)$ por cada suma $a$ de un prefijo propio no vacío de los rayos.
El tablero es la unión de estos rectángulos con el mismo origen.
Su anchura es $W$ y su altura $H$.
Mida las posiciones desde cero.
La edad de una celda es el menor número de pasos hacia arriba o hacia la derecha para llegar a una celda marcada.
Se requieren edades finitas, así que todas las esquinas maximales deben estar marcadas.

Por la ecuación (2) de la referencia basta que el número de celdas por edad sea la suma de los perfiles de las exteriores.
Para una exterior de masa $l$ y $n$ puntos el perfil es
$$
       A_0=n-1,\qquad
       A_j=l-1-j\quad(1\le j\le l-2),\qquad A_j=0\quad(j>l-2).         \tag{2}
$$
En efecto, el perfil invierte los coeficientes hasta grado $l-2$ de
$$
        \frac{1-\sum_{v\in L} t^{l-a_v}+(n-1)t^l}{(1-t)^2},
$$
donde $a_v$ es el peso del punto.
Hasta el grado $l-3$ no se resta nada.
En el grado $l-2$ se resta una unidad por cada doble.

Como $n=\lceil l/2\rceil+\lfloor u_L/2\rfloor$, basta construir el perfil mínimo de cada masa, tomando $n=\lceil l/2\rceil$ en (2).
Las $Q$ celdas adicionales solo deben estar marcadas.
El área del perfil mínimo es
$$
            A(l)=\binom{l-1}2+\lceil l/2\rceil-1
                =\left\lfloor\frac{(l-1)^2}{2}\right\rfloor .          \tag{3}
$$
Para $l=2$ el perfil mínimo es vacío y la recta aporta una celda adicional.
Las áreas satisfacen
$$
                     |E|=Q+\sum_l n_l A(l).
$$
También se ve contando los pares de puntos de rayos diferentes, ponderados por el producto de sus pesos.
Cada exterior aporta la suma de esos productos entre sus puntos, igual a $\binom{l-1}2+n-1$.

## 3. Dos perfiles mínimos en un rectángulo

En cada rectángulo construiremos marcas cuyas edades calculadas dentro del rectángulo son a lo sumo uno en el borde superior y en el derecho.
Así las edades no cambian al juntar las piezas ni al marcar el resto del tablero.
En efecto, para salir por arriba o por la derecha, un camino ya debe haber llegado a uno de esos bordes.
El paso de salida cuesta al menos lo que falta para alcanzar una marca interior desde allí.

Para $l\ge3$ se pueden realizar dos perfiles mínimos en un solo rectángulo de área $2A(l)$, con ambos lados a lo sumo $l$.

**Construcción.**
En un rectángulo auxiliar de anchos $a,b$ marque toda la fila superior y toda la columna derecha.
La edad de $(x,y)$ es $\min(a-1-x,b-1-y)$.
Su polinomio de edades es
$$
        B(t)=\sum_{j=0}^{\min(a,b)-1}(a+b-1-2j)t^j,
$$
por diferencia de áreas de rectángulos sucesivos.

Duplique cada longitud.
Cada celda auxiliar ocupa un cuadrado de dos por dos.
Por cada celda marcada conserve solo la marca en la esquina superior derecha de su cuadrado.
Una celda de edad $j$ produce edades
$$
                          2j,\quad 2j+1,\quad 2j+1,\quad 2j+2.
$$
En efecto, desde cualquiera de las cuatro celdas se pueden alcanzar exactamente las marcas que dominaban a la celda original.
La distancia es el doble de la anterior más lo que falta para llegar a la esquina superior derecha del propio cuadrado.
El polinomio pasa a ser $(1+t)^2 B(t^2)$.
Los bordes superior y derecho tienen edades a lo sumo uno.

**Masa par.**
Si $l=2r+2$ con $r\ge1$, use $(a,b)=(r,r+1)$.
El coeficiente auxiliar de grado $j$ es $2(r-j)$ para $0\le j<r$.
Tras duplicar se obtienen $2r$ marcas y $2(l-1-i)$ celdas de cada edad $1\le i\le l-2$.
Son dos perfiles mínimos.

**Masa impar.**
Si $l=2r+1$ con $r\ge1$, use $(a,b)=(r,r)$.
El coeficiente auxiliar de grado $j$ es $2r-1-2j$ para $0\le j<r$.
Tras duplicar se obtienen $2r-1$ marcas, $2(l-1-i)$ celdas de cada edad $1\le i\le l-2$ y una sola celda de edad $2r$.
Es el origen.
Márquelo también.
Ninguna otra celda puede llegar a él, por lo que solo cambia su propia edad.
Quedan $2r$ marcas, como se requería.

**Una exterior sobrante.**
Si $l=3$ use un dominó con la celda derecha marcada.
Si $l\ge4$, ponga $k=l-2$ y use un cuadrado de lado $k$.
Marque las celdas con $x+y\ge k$.
Las edades son $\max(0,k-x-y)$.
Desde cualquier celda con $x+y<k$ se puede llegar al nivel $k$, pues $2k-2\ge k$.
Los dos bordes de salida tienen edades a lo sumo uno.
El cuadrado da las edades positivas de (2) y usa $\sigma_l$ marcas más que el perfil mínimo.
El dominó no tiene sobrecoste.

## 4. Reserva de borde

**Lema candidato a mano.**
Sea $E$ un tablero inferior de anchura $W$ y altura $H$.
Cualquier lista de rectángulos con anchos enteros de uno a $X$ y alturas enteras de uno a $Y$ cabe en $E$ sin solaparse si la suma de sus áreas es a lo sumo
$$
                         |E|-(Y-1)W-(X-1)H.
$$

Ordene los rectángulos por altura no creciente.
Desde abajo forme franjas horizontales sucesivas.
La altura $h$ de una franja es la del primer rectángulo pendiente.
Si quedan menos de $h$ filas, deténgase.
En una franja completa use el ancho de su fila superior.
Ponga en orden los rectángulos que quepan, apoyados abajo y sin huecos horizontales entre ellos.
Al primer rectángulo que no quepa pase a la franja siguiente, incluso si en la actual no se colocó nada.

Suponga que quedaron rectángulos por colocar al detenerse.
En toda franja completa, llame $w$ al ancho de la fila inferior, $u$ al ancho de la superior y $h'$ a la altura del primer rectángulo que no cupo.
Se pierden a lo sumo las siguientes cantidades de celdas.

- $(h-1)(w-u)$ en los escalones a la derecha de la parte común.
- $(X-1)h$ en la parte común que queda a la derecha de los rectángulos, pues el ancho sobrante es menor que el del siguiente.
- $u(h-h')$ encima de los rectángulos ya colocados, por el orden de las alturas.

La primera y la tercera cota suman $(h-1)w-(h'-1)u$.
El ancho inferior de la franja siguiente es a lo sumo $u$.
Al sumar, los términos intermedios se cancelan o disminuyen el total.
En la última franja incompleta quedan menos de $h'$ filas de ancho a lo sumo $u$.
Se cubren por el último término restado.
Si no hubo franjas completas, la parte sin ocupar tiene a lo sumo $(Y-1)W$ celdas.
Así se pierden a lo sumo $(Y-1)W$ celdas por la primera y la tercera cota junto con el final incompleto, y a lo sumo $(X-1)H$ por la segunda.
Ya se habría colocado al menos el área de toda la lista pese a quedar un rectángulo de área positiva.
Esto prueba el lema.

**Conclusión del teorema.**
Agrupe de dos en dos las exteriores de cada masa $l\ge3$.
Use el §3 para cada pareja y cada exterior sobrante.
Todos los lados son a lo sumo $K$ y la suma de las áreas es
$$
                  |E|-Q+\sum_{n_l\ \mathrm{impar}}\sigma_l.
$$
Por (1) se aplica el lema.
Marque todas las celdas restantes.
De este modo se gastan las $Q$ marcas adicionales, incluidas las usadas por las exteriores sobrantes.
La independencia respecto de los bordes prueba (2) en conjunto.
La ecuación (2) de Marcas da el certificado buscado.

## 5. Dos consecuencias

**Por cantidad de pares.**
Sea $U$ el número de pares de puntos unitarios en rayos distintos.
Para una exterior $L$ de masa $l$ vale
$$
                 \binom{u_L}2\le l\lfloor u_L/2\rfloor.
$$
Por tanto $Q\ge U/K$.
Basta $U\ge3K^2D$ para (1).
En efecto, $U\le D^2/2$ da $K^2\le D/6$ bajo esta hipótesis.
El coste del borde no supera $2KD$ y el de las exteriores sobrantes es a lo sumo $K^3\le KD$.
Esto permite $K$ del orden de $\sqrt D$ cuando $U$ es del orden de $D^2$ con constantes apropiadas.

**Ejemplo con exteriores mixtas de masa sin cota.**
Tome $K\ge5$ y $m\ge18$.
Disponga $m$ filas de $K-1$ puntos.
En cada fila dé peso dos a un punto arbitrario y uno a los demás.
Las rectas largas son las filas y las columnas, agregando a cada columna el mismo punto $p$ de peso libre.
Complete los demás pares con rectas ordinarias.
Las intersecciones tienen a lo sumo un punto, por lo que se obtiene una geometría de rango tres.
Los rayos son las columnas sin $p$ y hay $D=mK$ de masa fuera de $p$.
Cada fila es una exterior de masa $K$.
Las demás exteriores tienen masa dos, tres o cuatro.

Dos filas distintas dan por lo menos $(K-2)(K-3)$ pares entre unitarios de columnas distintas.
Cada uno de estos pares es una exterior ordinaria de masa dos.
Por tanto
$$
                Q\ge\binom{K-2}2 m(m-1)\ge\frac{3}{25}K^2m(m-1).
$$
El lado derecho de (1) es menor o igual que $2K^2m+K^2/2$.
En efecto, solo la masa $K$ puede exigir un sobrecoste y $\sigma_K\le K^2/2$.
Para $m\ge18$ se tiene $3m(m-1)/25\ge 2m+1/2$.
Así el teorema cubre el ejemplo con cualquier elección de los dobles y cualquier peso en $p$.
Ningún punto está en todas las exteriores de masa mayor que cuatro porque las filas son disjuntas.

## 6. Control

El [programa](control_parches_de_dos_rectas.py) produjo el [registro](parches_de_dos_rectas.log).
Ejecute con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_parches_de_dos_rectas.py
~~~

Se calcularon las edades de las 136 piezas de masas $3\le l\le70$, tanto por parejas como aisladas.
Se comprobó la condición en los dos bordes de salida.
También se probaron 2000 listas de rectángulos y tableros inferiores con una semilla fija.
En los 622 casos que cumplían la cota del §4 se empaquetó la lista completa.

En el ejemplo del §5 se tomaron $m=18,19$ y $5\le K\le14$.
Se colocaron los dobles todos en la primera columna o recorriendo cíclicamente las columnas.
Se calcularon las edades en el tablero completo tras colocar las piezas y marcar las celdas restantes.
Para cada ejemplo se comparó el numerador del perfil obtenido por alturas con el calculado directamente por las masas e incidencias de puntos y rectas.
Se usaron pesos $1,3,D+7$ en $p$.
Los controles no se utilizan en la prueba.
