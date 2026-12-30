# Cortes de masa seis para unitarios y dobles

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Sea $N$ de rango tres sin lazos. Cada punto de su
simplificación tiene por peso el tamaño de su clase paralela.
Sean $n$ la suma de los pesos, $\rho=n-3$ y $\mathbf h$ el
vector del complejo de independencia de $N^*$. Incluimos las
rectas de dos puntos.

**Teorema CMSX1, candidato asistido por cómputo.**
Supongamos que todos los pesos son uno o dos y que hay
$u\ge22$ puntos de peso uno. Si
$$
           \mathbf h_{\rho-5}\le\mathbf h_{\rho-4}>
           \mathbf h_{\rho-3},
$$
entonces $\mathbf h$ es una O-sucesión pura.

La parte asistida recorre ciertas listas de cortes para
$22\le n\le115$. No se impone cota exterior por recta.
Usaremos el criterio de parejas de
[Permutar las diagonales](PERMUTAR_DIAGONALES.md), PDIA.
Aquí puede no haber un punto común a todas las rectas de masa
mayor que seis. Cambiamos la lista de diagonales y volvemos a
probar las cotas de incidencia.

Sean $w_L$ la masa de una recta $L$, $i_L$ la cantidad de
unitarios en ella y $N_j$ el número de rectas de masa $j$.
Llamemos grandes las rectas con corte positivo
$c_L=(w_L-6)_+$. Ponemos
$$
 \begin{gathered}
 W=n-6,\quad p=\#\{L:c_L>0\},\quad k=\#\{L:c_L\text{ impar}\},\\
 r=\max c_L,\qquad s=W-r,\qquad
 \delta=W-\sum c_L .
 \end{gathered}
$$
Por [Cuatro caídas con dobles](CUATRO_CAIDAS_CON_DOBLES.md),
(1), se tiene
$$
                       \delta\ge0,\qquad N_6+p-1-\delta>0 .          \tag{1}
$$
Si todas las rectas grandes tienen un punto común o si
$p\le1$, basta PDIA1. Supongamos $p\ge2$.

### Poca masa exterior

Sea $A_0$ de masa máxima. La masa exterior a ella es $s$.
Cada otra recta grande usa al menos cinco de esa masa.
Si $s\le7$ no puede haber dos de esas otras rectas pues
compartirían al menos tres de masa y una intersección de
rectas distintas pesa a lo sumo dos.
Si la otra recta grande corta a $A_0$, se aplica PDIA1.

De lo contrario $s=7$ y la otra recta contiene todos
los exteriores. Usemos
[Puentes de pesos divisibles](PUENTES_DE_PESOS_DIVISIBLES.md),
PPDV, con $S=\{1\}$ y las reservas efectivas del §5.
Todos los centros de $A_0$ son simples. La única lista
corresponde a la recta exterior y su incremento máximo es
a lo sumo seis. La palabra de compensación es vacía, se usa
un unitario por unidad de incremento y cada puente pide
solo un unitario, pues los exteriores pesan a lo sumo dos.
Contando el punto elegido bastan $1+6+2=9$ unitarios
en $A_0$, donde hay al menos $u-7$.

En adelante $s\ge8$.

## 2. Tablero e histograma

Escribamos $\delta=2\lambda+\Delta$, con $\Delta=0,1$.
Formemos una lista $P$ con las siguientes entradas.

* Por cada corte positivo $c$, los enteros de uno a $c$.
* $\lambda$ copias del par $0,-1$ y $\Delta$ ceros más.

Son $W$ entradas. Las ordenaremos con $P_0=r$,
$P_{W-1}\le1$ y descensos de a lo sumo uno. El tablero
de alturas $H_x=W-x-P_x$, $0\le x<W$, queda cerrado
hacia la izquierda y hacia abajo. Su altura máxima es
$s$ y su área es
$$
 A=\binom{W+1}2-\sum_L\binom{c_L+1}2+\lambda .                       \tag{2}
$$
La suma de coordenadas de una celda es a lo sumo $W$.

Definamos
$$
 \begin{aligned}
 \alpha&=N_6+p-1-\lambda-\Delta,& \beta&=N_5+\Delta,\\
 \gamma&=N_4+\lambda,& M&=N_3,\\
 \Lambda&=\sum_L\lfloor i_L/2\rfloor,& S&=\Lambda+(k-u-\Delta)/2 .
 \end{aligned}                                                      \tag{3}
$$
Por (1) resulta $\alpha>0$. El valor de $S$ es entero,
pues $k+\Delta\equiv W\equiv u\pmod2$.
Con $[d]=1+\cdots+z^{d-1}$, pedimos el histograma de edades
$$
 q=S+(M+\beta)[2]+(\gamma+\alpha)[2]^2+
                  \beta[2][3]+\alpha[2][4].                         \tag{4}
$$

Para justificar el objetivo usemos el cálculo de
[Islas](ISLAS_EN_EL_TABLERO_ORDINARIO.md), §3.
Sea $C(t)$ la serie del tablero por suma de coordenadas.
Por la lista de $x+H_x$,
$$
 (1-t)^2C(t)=1-\sum_{L:c_L>0}t^{n-w_L}
       +(p-1-\lambda-\Delta)t^W+\Delta t^{W+1}+\lambda t^{W+2}.
$$
Se tiene
$$
       C(t)-t^{n-2}q(t^{-1})=(1-t)\sum_j\mathbf h_j t^j .            \tag{5}
$$
En efecto, al pasar la derecha a la izquierda y multiplicar
por $(1-t)^2$, los términos de la serie del tablero menos
los del vector, leídos desde el grado $n$ con $z=t^{-1}$,
dan los coeficientes $\alpha,\beta,\gamma,M$ en los grados
$6,5,4,3$ del polinomio en $z$ por el numerador citado.
En grado uno dan
$$
                -\left(\sum i_L-u\right)=-2S-M-\beta
$$
contando los $N_3+N_5+k$ valores impares de $i_L$.
Son los coeficientes de $(1-z)^2q(z)$.
Los grados restantes cero y dos quedan determinados por la
raíz doble en uno. Esto da (5).

Así basta marcar el tablero para obtener (4), midiendo la
distancia a una marca por pasos arriba o a la derecha.
Se usan monomios maximales de exponentes
$(x,y,n-3-x-y)$ en las marcas como en Islas. En particular
con $J=2M+S$ y $B=J+2\beta$ se tiene
$$
         A=12\alpha+8\beta+4\gamma+J,\qquad
                  4\alpha+2\beta\le\binom s2 .                     \tag{6}
$$
La igualdad sale del área en (5). Para la desigualdad,
cada recta distinta de $A_0$ de masa al menos seis deja
al menos cuatro en productos de pesos de pares exteriores,
porque queda masa al menos cuatro en pesos de uno o dos.
Cada una de masa cinco deja al menos dos.
Por tanto $4(N_6+p-1)+2N_5\le\binom s2$, lo cual basta por (3).

## 3. Orden de las entradas

Un camino de $v$ a $w$ es la lista decreciente por pasos
de uno desde $v$ hasta $w$, vacía si $v<w$.
Llamaremos paquetes a las $\lambda$ copias de $0,-1$,
que ubicaremos siempre juntas y sin invertirlas.
Dentro de cada paridad consideramos los cortes positivos
de mayor a menor.

Agrupamos las columnas en parejas desde la izquierda,
completando con altura cero y prolongando con ceros.
Sean $a_i\ge b_i$ las alturas de cada pareja.
Tendremos $\delta_i=a_i-b_i\in\{0,1\}$ y pondremos
$h=\sum\delta_i$, $o=\#\{i:b_i\text{ impar}\}$,
$L=h+2o$. Nuestra elección da
$$
 h=\begin{cases}
 \lfloor k/2\rfloor & W\text{ par o }\Delta=0,\\
 k/2-1 & W\text{ impar},\ \Delta=1,\ k\ge2,\\
 1 & W\text{ impar},\ \Delta=1,\ k=0 .
 \end{cases}                                                        \tag{7}
$$

**$W$ par.** Los cortes positivos pares toman sus caminos
completos hasta uno. Ponemos esos caminos antes de los
impares si $r$ es par, después en otro caso.
Entre los impares, si $\Delta=1$ usamos primero el camino
del mayor hasta cero. Los impares restantes se reúnen por
parejas consecutivas. Para cada pareja $v\ge w$ ponemos
el camino de $v$ a $w+1$, dos entradas $w$ y dos copias del
camino de $w-1$ a uno. Dejamos los paquetes para el final.
Todas las partes tienen longitud par y los únicos desniveles
son los de las dos entradas $w$.

**$W$ impar.** El camino de un corte par llega a uno
y el de un impar llega a dos. Van primero los caminos de
la paridad de $r$ y luego los de la otra paridad.

* Si $\Delta=1$ y $k\ge2$, tras esos caminos ponemos $1,0$,
  los paquetes y $k-1$ unos.
* Si $k=0$, después de los caminos ponemos los paquetes y
  el cero adicional.
* Si $\Delta=0$ y hay algún corte positivo par, intercalamos
  los paquetes justo después del último camino par.
  Tras todos los caminos y paquetes van $k$ unos.
* Si $\Delta=0$ y solo hay cortes positivos impares, después
  de los caminos ponemos dos unos, los paquetes y $k-2$
  unos. Aquí $k\ge3$, pues $p\ge2$.

Los caminos y paquetes tienen longitud par y alturas iguales
dentro de cada pareja. Solo hay desniveles al emparejar dos
unos o al completar con columna vacía tras un cero final.
Esto verifica (7). También en los dos órdenes se ve que la
primera entrada es $r$, la última es a lo sumo uno y los
descensos no pasan de uno.

Siempre $2o\le W$ y $h\le(s+1)/2$, pues $k\le s+1$.
Si un corte $c>0$ tiene la paridad de $W$, al menos $c-1$
de sus columnas pertenecen a parejas iguales de altura par.
Por tanto en ese caso
$$
                            2o\le W-c+1 .                          \tag{8}
$$

## 4. Incidencias unitarias

Probaremos
$$
          S\ge h,\qquad B\ge L,\qquad
                    J\ge h+18\quad\text{si }r<16 .                 \tag{9}
$$
Sea $t=\max i_L$, elijamos una recta $A_1$ con $t$ unitarios
y pongamos $z=u-t$.

Se tiene $\Lambda\ge\lfloor u/2\rfloor$. Si todos están en
$A_1$ hay igualdad. Si $z\ge1$ vale la mejora
$$
                       \Lambda\ge\lfloor u/2\rfloor+u-3 .
$$
Para $t=2$ basta contar todos los pares. Para $t\ge3$ se
tiene $\Lambda\ge\lfloor t/2\rfloor+t\lceil z/2\rceil$.
En efecto las transversales de cada unitario de $A_1$ con
unitarios exteriores no pueden usarse para otro de $A_1$,
y con $j$ exteriores dan $\lfloor(j+1)/2\rfloor$.
Para $z=1$ basta sustituir. Para $z\ge2$ la diferencia
respecto de la cota pedida es al menos
$((t-3)(z-2)-1)/2$ y es entera.

Por (3) y (7) se tiene
$S-h=\Lambda-\lfloor u/2\rfloor$ excepto cuando $W$ es
impar y $k=0$, en que hay que restar dos más. Este caso
requiere $z\ge1$, pues una recta con los $u$ unitarios
tendría corte positivo impar. Así $S\ge h$ y para $r<16$
vale $z\ge1$ por $u\ge22$. Si se da la excepción se tiene
$u\ge23$ por paridad. Resulta $J\ge h+18$ en todos los
casos con $r<16$.

### Presupuesto para las alturas impares

Por (3) y (7),
$$
  B-h\ge R:=\sum_L p_L-\lfloor u/2\rfloor,\qquad
         p_L=\lfloor i_L/2\rfloor+2{\bf1}_{w_L\in\{3,5\}} .
$$
Basta $R\ge2o$.

Si $z\ge11$, para toda recta de masa a lo sumo seis
$10p_L\ge i_L(w_L-1)$, por inspección de los pesos.
Para una grande se tiene
$$
        i_L(w_L-1)-10p_L=i_L c_L+5{\bf1}_{i_L\text{ impar}}
                    \le(u-10)c_L .
$$
En efecto, si $c_L\ge5$ usamos $i_L\le u-11$, y para los
cortes de uno a cuatro basta $i_L\le c_L+6$ y $u\ge22$.
Al sumar, $\sum i_L(w_L-1)=u(n-1)$ pues cada unitario ve
toda la masa restante. Con $\sum c_L\le W$ resulta
$10R\ge uW-(u-10)W=10W$.

### Hasta diez unitarios fuera de $A_1$

Supongamos $z\le10$. La recta $A_1$ tiene $t\ge12$
unitarios y digamos $d$ dobles. Afuera hay $y$ dobles,
con masa exterior total $K=z+2y\ge s\ge8$.
Si $z$ es par, por (8) basta $R\ge K+1$.
Si es impar buscaremos $R\ge W=t+2d+K-6$.

Llamemos $R_U,R_D$ a las sumas de $p_L$ en las rectas
distintas de $A_1$ que la cortan en un unitario o en un
doble respectivamente. Sean $C_U,C_D$ las sumas de sus
cortes. Tenemos
$$
 R\ge R_U+R_D-\lceil z/2\rceil,\qquad C_U+C_D\le K.
$$
La primera desigualdad cuenta también el aporte de $A_1$.
La segunda resta su corte $W-K$.

Se cumplen las siguientes cotas.
$$
 \begin{aligned}
 R_U&\ge(tK-6C_U)/5,\qquad R_U\ge t\lceil z/2\rceil,\\
 R_D&\ge2d-\max(2/z,1/(z-2))C_D &&(z\ge3\text{ impar}),\\
 R_D&\ge2d-6C_D/5-K/5 &&(z=1).                                    \tag{10}
 \end{aligned}
$$
Para la primera, una recta por un unitario de $A_1$ con
masa exterior $m$ aporta al menos $(m-6c_L)/5$. Para
$m\le5$ aporta al menos uno y para $m\ge6$ el miembro
derecho es no positivo. La segunda cota ya se usó al
estimar $\Lambda$.

Si $z\ge3$ es impar, miremos las rectas exteriores de un
doble de $A_1$. Cuando entre ellas aportan cero a $R_D$,
cada unitario exterior va solo entre los unitarios de su
recta y esta tiene masa mayor que seis. Consumen al menos
$z$ de corte. Si aportan uno, una sola de las rectas
puede tener dos o tres unitarios y las demás que tocan
unitarios tienen uno cada una y son grandes. Si la de tres
aparece también debe ser grande, pues con el doble ya suma
cinco y a masa cinco aportaría tres. Así el corte gastado
es al menos $z-2$ incluso en ese caso. Con estas dos alternativas queda
probada la cota correspondiente.

Para $z=1$, cada doble de $A_1$ aporta dos en su recta
con el unitario exterior, salvo si esta es grande.
Cada excepción gasta al menos una unidad de corte y emplea
dos o más dobles exteriores, sin poder repetirlos con ese
unitario. La pérdida por excepción es dos, que se cubre
con $6/5$ por unidad de corte y $4/5$ por excepción.
Hay a lo sumo $y/2\le K/4$ excepciones.

Para $8\le K\le17$ usaremos además
$$
 R_U+R_D\ge tK+2d\,{\bf1}_{z\text{ impar}}-2\binom{z+y}2.           \tag{11}
$$
En efecto, una recta por un unitario de $A_1$ con un solo
exterior aporta su masa. Con dos exteriores el descuento
frente a esa masa es a lo sumo dos. Con $j\ge3$ exteriores
la masa no supera $2j\le2\binom j2$. Cuando $z$ es impar
fijemos también un unitario exterior. Cada doble de $A_1$
da dos en la recta que lo une a él salvo que haya más
exteriores en ella, caso en que la pérdida vuelve a pagarse
con dos por pareja. Las parejas externas no se repiten.

Terminamos las comparaciones en cuatro pasos.

* Para $z$ par, (10) da $R\ge(t-6)K/5-z/2$.
  Esto alcanza $K+1$ si $K\ge30$ o si $z\le2$.
  Para $4\le z\le10$ y $K\le29$, también da
  $R\ge(t-1)z/2\ge(21-z)z/2\ge34$.
* Para $z=1$, se tiene $R\ge2d+(t-7)K/5-1\ge W$ por
  $(t-12)K\ge5(t-5)$, pues $t\ge21$ y $K\ge9$.
* Para $3\le z\le9$ impar, (10) da
  $R\ge2d+(t-6)K/5-\lceil z/2\rceil$.
  Basta $(t-11)K\ge5(t-6+\lceil z/2\rceil)$.
  Se cumple para $K\ge30$ pues $t\ge13$.
  Si $z=9$ y $K\le29$ tomamos en cambio
  $R\ge2d+5t-2K/9-5\ge W$.
* Si $3\le z\le7$ es impar, $t\ge15$ y la comparación
  del paso anterior sirve ya para $K\ge18$.
  Para $K\le17$, $z+y\le13$, por lo que el descuento en
  (11) es a lo sumo $12K$. Resulta
  $R\ge2d+(t-12)K-5\ge W$ pues $(t-13)K\ge t-1$.

Esto prueba (9).

## 5. Capacidad de las parejas

Tenemos el histograma (4) de la misma forma que en PDIA, §4.
El número de filas prescritas de la primera columna es aquí
cero. De (2), (4) y los desniveles resulta
$S\equiv A\equiv h\bmod2$. Aplicamos PDIA, §4, con
límites ordinarios $c_i=b_i$ para las parejas.
No se vuelven a usar los cortes de rectas con este significado.

Recordemos el criterio para reproducir el cómputo.
Sea $T$ la cantidad de posiciones $(y,i)$ de PDIA, (7),
con $y=0,4,\ldots$, $b_i\ge y+4$ y
$b_{i+1}\ge y+2$ o $a_{i+1}\le y$, contando las dos
alternativas bajo el requisito $b_i\ge y+4$.
Colocamos los $\alpha$ rectángulos de altura cuatro en
las primeras posiciones por $y$ y luego por $i$, con los
cuadrados de protección de PDIA a su derecha.
Sean $m_i$ los altos alcanzados, $n_i=b_i-m_i$,
$\epsilon_i=b_i\bmod2$ y $t_i=\lfloor n_i/3\rfloor$.
Reducimos $t_i$ en uno solo si $3\mid n_i$,
$\delta_{i+1}=1$ y $b_{i+1}-m_i$ es un múltiplo de tres
en $[0,n_i)$. Escribimos
$$
  Z=\sum t_i,\qquad X=\sum\left\lfloor
             \frac{t_i+\epsilon_i}2\right\rfloor,\qquad
  x=\max(0,(L-J)/4).
$$
Como $B\ge L$ da $x\le\beta/2$, basta por PDIA, (9),
$$
                 T\ge\alpha,\qquad Z\ge\beta,\qquad X\ge x.         \tag{12}
$$
La posible pareja final con $a_i=1,b_i=0$ no aporta
capacidad y la regla de excepción ya contempla su suelta.
Hay a lo sumo $W/2$ parejas con altura común positiva.

### Área suficiente

Basta
$$
                         A\ge12W+6s+13h.                           \tag{13}
$$
En efecto, en la cuenta de PDIA, §5, para los límites
ordinarios solo se pierde $b_i-4\lfloor b_i/4\rfloor\le3$
por redondeo. Como $2\sum b_i=A-h$, la cuenta da
$8T\ge A-h-3W-2s\ge8\alpha$ por (6), (9) y (13).
Para $Z$ y $X$, la misma estimación de PDIA, (11),
pide respectivamente
$$
       A\ge8W+8s+12h-3J,\qquad A\ge12W+6s+24h-11J.
$$
Ambas se siguen de (13) y $J\ge h$.

Por (2), usando $\sum c_L\le W$, se tiene
$$
                        A\ge\max(Ws/2,s(W-s)).
$$
En la primera cota se usa $\sum c_L^2\le rW$ y en la
segunda se separa un corte $r$, quedando suma de cuadrados
a lo sumo $s^2$. Como $h\le(s+1)/2$, para $s\ge50$ sirve
(13) por $s(W-25)\ge24W+13$, pues $W\ge s+1$.
Para $W\ge110$ la misma cuenta sirve desde $s=32$.
Cuando $W\ge110$ y $17\le s\le31$, se tiene
$s(W-s)\ge12W+6s+13(s+1)/2$ por concavidad en $s$ y
comprobación en los extremos.

### Poca masa exterior y tablero largo

Quedan para $W\ge110$ los casos $8\le s\le16$.
La lista comienza con un camino de al menos $W-2s$
entradas, pues $r=W-s$ y el segundo corte no supera $s$.
Hay entonces al menos 39 parejas iniciales de altura $s$.
Por (6), $\alpha+\beta/2\le s(s-1)/8\le30$.
Los $\alpha$ rectángulos van en el primer nivel y se usa
a lo sumo otra pareja para proteger el último.
Quedan al menos $\lceil\beta/2\rceil$ parejas iniciales libres
con sucesora sin desnivel. Cada una da al menos dos a $Z$
y al menos uno a $X$, lo que basta.

## 6. Barrido finito

Recorremos $8\le s\le49$, $16\le W\le109$, $r=W-s>0$.
Para cada $0\le\delta<s$ recorremos las particiones de
$s-\delta$ en partes a lo sumo $\min(r,s-4)$.
Son los demás cortes positivos.
En efecto fuera de una recta máxima queda masa $s$ y cada
otra recta puede usar de la máxima a lo sumo dos unidades.

Se omiten los casos de (13). Para el resto armamos la
lista del §3. Escribimos $J_* = h+18\,{\bf1}_{r<16}$.
Por (6) y (9) basta recorrer
$$
   0\le\alpha\le\min\left\{
   \left\lfloor\frac{A-J_*}{12}\right\rfloor,
   \left\lfloor\frac{\binom s2}{4}\right\rfloor\right\}.
$$
Para cada valor usamos
$$
 \beta_*=\min\left\{
   \left\lfloor\frac{A-J_*-12\alpha}8\right\rfloor,
   \left\lfloor\frac{\binom s2-4\alpha}2\right\rfloor\right\},
 \quad
 x_*=\min\left\{
   \left\lfloor\frac{\beta_*}2\right\rfloor,
   \max\left(0,\left\lfloor\frac{L-J_*}4\right\rfloor\right)\right\}.
$$
Entonces $\beta\le\beta_*$ y $x\le x_*$.
El programa comprueba (12) con estas dos cotas superiores.
Se satisface en todo el barrido, que incluye 1 493 558 listas
de cortes con la holgura indicada.
El §5 da (4) y el §2 concluye CMSX1. $\square$

## 7. Reproducción

El [programa](control_cortes_de_masa_seis.cpp) usa solo la
biblioteca estándar de C++17. Al agregar una pieza de altura
cuatro actualiza los sumandos de $X,Z$ de las parejas afectadas.
El [registro](cortes_de_masa_seis.log) da los acumulados al
terminar cada $s$. Se ensayaron 64 470 141 valores de $\alpha$.

Para reproducir desde la carpeta de la nota con aserciones
activas se usa

~~~sh
c++ -O3 -std=c++17 control_cortes_de_masa_seis.cpp -o control_cortes_de_masa_seis
./control_cortes_de_masa_seis | diff - cortes_de_masa_seis.log
~~~
