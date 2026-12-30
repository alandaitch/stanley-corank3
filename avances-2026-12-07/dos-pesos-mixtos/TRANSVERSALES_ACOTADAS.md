# Transversales de masa acotada con pesos arbitrarios

30 de diciembre de 2026. Prueba candidata a mano.
No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ un matroide sin lazos de rango tres. Los puntos de su
simplificación tienen pesos $a_x$ dados por las multiplicidades
de las clases paralelas. Sea $p$ uno de esos puntos, de peso
arbitrario. Trabajamos con los puntos distintos de $p$.
Llamamos rayos a las rectas por $p$ sin el propio $p$ y
transversales a las rectas que evitan $p$. Incluimos las
rectas de dos puntos. La masa $w_L$ de una recta es la suma
de los pesos de sus puntos.

**Teorema TACT1.** Para cada entero $k\ge2$ existe una
constante $B(k)$ con la propiedad siguiente. Si
$$
    w_L\le k+2\ \text{para cada transversal }L,\qquad
    \#\{\text{puntos de trabajo fuera de }R\}\ge B(k)
                       \ \text{para cada rayo }R,
$$
el vector $h$ del complejo de independencia de $N^*$ es
una O-sucesión pura.

En particular, pongamos $n=\sum_x a_x$, $r=n-3$ y $h_{-1}=0$.
Si $2\le k\le r$ y
$$
                h_{r-k}\ge h_{r-k-1},\qquad a_p\ge k+2,
$$
basta la condición sobre el número de puntos fuera de cada
rayo. La constante no se explicita. A diferencia de
[Centros con dobles](CENTROS_CON_DOBLES.md), CCD1, no se pide
una cantidad mínima de puntos de determinados pesos.

## 2. Reducción al tablero de un punto

Recordamos la construcción de
[Contacto](CONTACTO_Y_TRES_CAIDAS.md), CT, §2, y damos una
comprobación por numeradores. Sea $f_x$ el número de rectas
por $x$. Si $H$ es el polinomio de $h$, se tiene
$$
 (1-t)^3 H
    =1-\sum_{L\ \mathrm{recta}}t^{n-w_L}
       +\sum_x(f_x-1)t^{n-a_x}
       -\sum_{L\ \mathrm{transversal}}(|L|-1)t^n .                 \tag{1}
$$
Aquí $|L|$ cuenta puntos, sin multiplicidades. En efecto, un
conjunto independiente en $N^*$ tiene complemento de rango tres
en $N$. Por la definición del vector $h$, el lado izquierdo es
la suma de $t^{n-|A|}(1-t)^{|A|}$ sobre los conjuntos de
elementos $A$ de rango tres en $N$. Al sumar sobre todos los
subconjuntos sale uno. Restamos los contenidos en cada recta,
recuperamos el exceso de restas de los no vacíos contenidos en
un solo punto y ajustamos el vacío. La corrección final tiene
el coeficiente indicado porque
$$
        1-\#\{\text{puntos}\}+\sum_{L\ \mathrm{recta}}(|L|-1)
                    =\sum_{L\ \mathrm{transversal}}(|L|-1),
$$
al particionar en rayos.

La consecuencia del §1 se verifica como en CT. Sea $s=k+2$.
El coeficiente de $(1-t)H$ en $r-k$ es
$$
       n-s-\sum_{L\ \mathrm{recta}}(w_L-s)_+
             +\sum_x(f_x-1)(a_x-s)_+ .
$$
Si $a_p\ge s$, el primer término, las restas por rectas que
contienen a $p$ y el término del propio $p$ se cancelan.
Queda el opuesto de la suma en las transversales de
$$
           (w_L-s)_+-\sum_{x\in L}(a_x-s)_+
                =\left(\sum_{x\in L}\min(a_x,s)-s\right)_+ .
$$
Cada sumando es positivo si y solo si $w_L>s$, pues cada recta
tiene al menos dos puntos. La no negatividad de la diferencia
del §1 implica la cota transversal.

Sean $g_1,\ldots,g_l$ las masas de los rayos en un orden a elegir
y $W=\sum_i g_i=n-a_p$. El tablero tiene franjas sucesivas de
anchos $g_i$ y alturas $\sum_{j>i}g_j$ con una base común.
Se marcan celdas y se miden edades, con pasos a la derecha o
hacia arriba hasta una marca alcanzable más próxima. Buscamos
el histograma
$$
 q=\sum_{L\ \mathrm{transversal}}T_L,\qquad
 T_L=\frac{|L|-1-\sum_{x\in L} t^{a_x}+t^{w_L}}{(1-t)^2}
    =\sum_{i<|L|}[u_i]\left[\sum_{j>i}u_j\right],                 \tag{2}
$$
con $[u]=1+\cdots+t^{u-1}$ y $u_i$ los pesos de $L$ en
cualquier orden. La última expresión sale por telescopaje.

En efecto, por cada marca $(x,y)$ con coordenadas desde cero
tomemos el maximal de exponentes $(x,y,n-3-x-y)$.
La suma de coordenadas de la marca es a lo sumo $W-2\le n-3$.
Los maximales son distintos y del mismo grado. Sobre cada celda
$(i,j)$ de edad finita $d$ los divisores forman una columna de
altura $n-2-i-j-d$ desde exponente cero. No hay divisores fuera
del tablero por el cierre hacia abajo y hacia la izquierda.
Si $C(t)$ cuenta las celdas por $i+j$, se verifica que
$$
 (1-t)^2 C(t)=1-\sum_{i=1}^l t^{W-g_i}+(l-1)t^W,
$$
sumando $t^{\sum_{j<i}g_j}[g_i][\sum_{j>i}g_j]$, con $[0]=0$.
Al multiplicar la serie de los divisores por $1-t$ queda
$C(t)-t^{n-2}q(t^{-1})$. Multiplicar por $(1-t)^2$ da (1)
porque cada punto distinto de $p$ pertenece a $f_x-1$
transversales. Esto justifica la reducción.

## 3. Reducción de escala

Si fallara TACT1 para $k$ fijo, habría una sucesión de
contraejemplos tal que la menor cantidad de puntos fuera de
un rayo tendiera a infinito. Cada peso de trabajo es a lo sumo
$k+1$, por la transversal con un punto de otro rayo. Podemos
pasar a subsucesiones en que el número de puntos de cada peso
esté acotado o tienda a infinito. Sea $a$ el menor peso cuya
cantidad tiende a infinito. Si $a\le2$ se aplica directamente
CCD1. Queda $a\ge3$, con solo $O(1)$ puntos de trabajo de
peso menor que $a$.

Apliquemos [Compresión por paridad](COMPRESION_POR_PARIDAD.md),
CPP1. Obtenemos una restricción que conserva a $p$ y en la que,
con masa de trabajo $G$ y masa mínima exterior a un rayo $E$,
$$
                   E/\sqrt G\to\infty,\qquad F_a/G\to\infty ,
$$
donde $F_a$ cuenta las incidencias de puntos de peso $a$ con
transversales de esa restricción. Por la cota de los pesos,
la cantidad mínima de puntos de trabajo fuera de un rayo sigue
tendiendo a infinito. La cota transversal se conserva, pues
cada recta restringida viene de una recta determinada por dos
puntos retenidos.

Llamemos $V$ al histograma (2) de la restricción. Para el tablero
permitimos el ajuste de CPP1 en la masa del último rayo, si se
pide. Es de magnitud acotada, se aplica a uno de masa máxima
que tiende a infinito y solo afecta al tablero.
Para obtener $q$ basta realizar el histograma entero no negativo
$z$ que entrega CPP1, de área igual a la del tablero ajustado,
con los triángulos iniciales de radio $a-1$ de las marcas dentro
del tablero. Escribiendo $d_j(v)=(j+1)v_0-v_j$ tenemos
$$
 \begin{aligned}
        d_j(z)&=d_j(V) &&(j<a),\\
        z-V&=O(G),\\
        z_j-V_j&=o(1+V_j) &&(0\le j\le k).
 \end{aligned}                                                       \tag{3}
$$
El objetivo se anula en índices mayores que $k$, como se ve
también por la resta de un histograma en CPP1.

## 4. Aplicación del criterio de frecuencias

Sean FPI y TDF las notas
[Frecuencias por intervalos](FRECUENCIAS_POR_INTERVALOS.md) y
[Tablero de frecuencias](TABLERO_DE_FRECUENCIAS.md).
Tomemos el primer índice $d$ de FPI2 con $V_d=O(G)$, tras pasar
a subsucesiones, y pongamos $D=d-1$. Se tiene $2a-2\le D\le k$.
Vamos a verificar las tres condiciones de TDFR1.

1. Por FPI2, punto 1, la condición sobre las frecuencias iniciales
   se cumple para $V$. La segunda estimación de (3) la conserva
   para $z$.
2. Tomemos $y_j=V_j$ para $j>D$. Todas estas cuentas son $O(G)$.
   Para justificar la partición de FPI2, observemos que
   $V_{j'}\le C(k)V_j$ si $j'\ge j$, porque en (2) cada
   rectángulo tiene soporte inicial y hay finitos tipos.
   Si el primer índice restante $A$ tiene cuenta acotada,
   terminamos con la cola convexa de FPI2, punto 3.
   En otro caso pasemos a una subsucesión con $t=V_A\to\infty$
   y límites de $V_j/t$ para todos los índices restantes.
   Los límites positivos ocupan un intervalo $[A,B]$ por la
   misma cota. Se cumple $V_{B+1}=o(t)$ y por FPI2, punto 2,
   el límite en ese intervalo tiene la interioridad requerida.
   Repitiendo a partir de $B+1$ solo quedan escalas de orden
   estrictamente menor. Todo se hace en un número acotado de
   pasos. Si $D=k$ la condición es vacía.
3. Apliquemos [Déficit de pesos menores](DEFICIT_DE_PESOS_MENORES.md),
   DPM1, con ajustes de déficit nulos. Sus hipótesis se verifican
   por CPP1 y por $V_{D+1}=O(G)$. El ancho y el alto son $O(G)$.
   Para cada lado fijo $P$ suficientemente grande múltiplo de
   $a$ usemos la marcación regular en los cuadrados libres de
   DPM1. El fondo tiene edad máxima a lo sumo $D$ y triángulos
   iniciales interiores. Sus déficits coinciden con los de $V$
   y por tanto con los de $z$. En las edades mayores que $D$
   el fondo no aporta nada. Por la última estimación de (3)
   queda exactamente la hipótesis de TDFR1 con el $y$ elegido.

Las piezas para las frecuencias se eligen usando los límites
de los dos primeros puntos, antes de fijar el lado $P$ del fondo.
Por TDFR1 se realiza $z$ conservando los triángulos interiores.
CPP1 devuelve el histograma inicial $q$. Por el §2 esto contradice
la elección de la sucesión y prueba TACT1.

## 5. Alcance y control

La cota de la masa transversal se fija antes de elegir el umbral
de puntos exteriores. No se obtiene una afirmación uniforme si
se la deja crecer con la geometría. Quedan fuera también los
casos en los que algún rayo deja muy pocos puntos exteriores.

[Programa](control_transversales_acotadas.py) y
[registro](transversales_acotadas.log). Se comprueban las
identidades de reducción y de diferencias en ejemplos de rango
tres, con conteo directo de los subconjuntos independientes
y de los divisores en ejemplos pequeños. Estos
controles no intervienen en la prueba.
