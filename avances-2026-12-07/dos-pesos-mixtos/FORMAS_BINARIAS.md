# Formas binarias de grados distintos e iniciales puras

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $r\ge2$.
En $K[x,z]$ sobre un cuerpo $K$ sean $f_1,\ldots,f_r$ formas homogéneas coprimas por parejas de grados
$$
                           g_1>g_2>\cdots>g_r>0 .
$$
Sea $G$ la suma de los grados y ponga
$$
                     I=\left(\prod_{j\ne i} f_j : 1\le i\le r\right).
$$
Para un ideal monomial llamamos puros a sus monomios estándar si todos los maximales por divisibilidad tienen igual grado.
Abreviamos diciendo que la inicial es pura cuando sus monomios estándar lo son.

**Teorema candidato a mano.**

- Con $r\ge4$ y $g_1<2g_r$ no hay inicial pura para ningún orden monomial ordinario.
- Con $r\ge5$ y $g_1+g_2<3g_r$ no hay inicial monomial pura ni siquiera permitiendo una valuación del cuerpo y pesos de las variables.
  Se permiten también los desempates monomiales.

Los umbrales en la cantidad de formas son exactos en el sentido del §6.
Las condiciones sobre los grados son suficientes para la exclusión.
No se exige que las formas sean potencias.
En particular la elección de una forma lineal distinta por cada copia de un punto tampoco basta en general.

El vector de Hilbert de $K[x,z]/I$ es el de una escalera pura, como se ve en §2.
La obstrucción afecta la obtención de esa serie mediante una inicial pura.
El problema de Stanley en corrango dos tiene solución.
En corrango tres hay antecedentes para productos de potencias en [Iniciales](../../avances-2026-11-29/grobner/RESULTADO.md) y [Valuaciones](../../avances-2026-11-30/valuativo/RESULTADO.md).

## 2. Las posiciones de los prefijos

Escriba $S=K[x,z]$, $G_k=\sum_{j\le k}g_j$, $F_k=\prod_{j\le k} f_j$ y $I_k=(F_k/f_i:i\le k)$.
El prefijo vacío tiene producto uno.
Para cada $k$, si hay una relación homogénea de grado menor que $G_k$ entre los generadores indicados, reduzca módulo cada $f_i$.
Su coeficiente debe ser múltiplo de $f_i$, luego cero por el grado.
En grado $G_k-1$ ya se tienen $\sum_{i\le k}g_i=G_k$ múltiplos linealmente independientes y se llena todo el espacio.
Así la serie del cociente correspondiente al prefijo de largo $k$ es
$$
                 \frac{1-\sum_{i\le k} t^{G_k-g_i}+(k-1)t^{G_k}}{(1-t)^2}.          \tag{1}
$$
En particular el último grado no nulo para $k\ge2$ es $G_k-2$, con dimensión $k-1$.

Por ahora suponga una inicial pura para $I$.
Los grados y dimensiones se conservan al tomar iniciales.
Para las valuaciones usamos el convenio de preferir el término de menor valor incluida la contribución del peso de las variables.
Si la inicial es monomial, se puede refinar por un orden monomial y queda la misma inicial.
En efecto, en cada grado se puede hacer eliminación sobre las columnas de monomios.
Se elige el mejor término de una fila no nula como pivote y se elimina su columna de las demás filas.
Se repite en el espacio con esa columna nula.
En forma reducida se obtienen tantos pivotes distintos como la dimensión, con términos restantes de prioridad no mayor que la de su pivote.
En una combinación, los mejores de los términos pivotes no pueden anularse.
Así las formas iniciales sin desempate generan en ese grado un espacio de la misma dimensión sobre el cuerpo residual.
Los pivotes refinados son monomios que aparecen en esas iniciales.
Si el espacio inicial es monomial, contiene esos monomios y queda determinado por ellos.

Los $r-1$ máximos estándar de grado $G-2$ ordenados por su exponente de $x$ dan $r-1$ cortes distintos entre 1 y $G-1$, sumando uno a ese exponente.
Ponga $0=c_0<c_1<\cdots<c_{r-1}<c_r=G$.
Los generadores minimales del ideal inicial son
$$
                      x^{c_{j-1}}z^{G-c_j},\qquad 1\le j\le r .                       \tag{2}
$$
Se ve tomando los divisores de los máximos.
Sumando por franjas, o por intersecciones de rectángulos consecutivos, la serie es (1) con los anchos $c_j-c_{j-1}$ en lugar de los $g_i$.
En consecuencia los anchos son los $g_i$ en algún orden.
Esto también verifica que toda lista de anchos de esas medidas da una realización pura.

**Lema de los prefijos.**
Los anchos $g_1,\ldots,g_k$ ocupan posiciones consecutivas en (2).
Al entrar un ancho $g_k$ con $k\ge2$ se añade a un extremo de las posiciones previas.
Si entra a la izquierda, el término dominante de $f_k$ es una potencia de $x$ salvo escalar.
En ese caso existe en $I_k$ una forma de grado $G_{k-1}$ cuyo término dominante es una potencia de $z$.
Al entrar a la derecha se intercambian $x$ y $z$.

**Prueba.**
Hasta el grado $G-g_k$, todo elemento homogéneo de $I$ es múltiplo de $F_r/F_k$.
Su término dominante es múltiplo del de ese producto, por multiplicatividad.
Por tanto el máximo común divisor de los $k$ generadores de (2) de menor grado tiene grado al menos $G-G_k$.
Si $i,j$ son las posiciones extremas elegidas, ese grado es $G-(c_j-c_{i-1})$.
El tramo tiene que medir exactamente $G_k$ porque contiene ya los $k$ anchos.
Esto da la consecutividad e identifica el máximo común divisor con el término dominante de $F_r/F_k$ salvo escalar.

Compare esos divisores antes y después de entrar un ancho.
Al agregarlo a la izquierda, el exponente de $x$ baja en $g_k$ y el otro queda fijo.
El generador nuevo dividido por el divisor común nuevo vale $z^{G_{k-1}}$.
Como el generador era inicial de un elemento de grado $G-g_k$, se obtiene la forma pedida dividiendo ese elemento por $F_r/F_k$.
El otro extremo da la afirmación simétrica. $\square$

## 3. Una comparación de tres formas

Fije la dirección $x$.
Elija tres índices sucesivos **dentro de la lista** de los que tienen término dominante potencia de $x$.
Llame $B,C,D$ a las formas y $b>c>d$ a sus grados.
Exija que las formas de los índices intermedios tengan término dominante potencia de $z$.
Se admite que $B=f_1$.
Denote por $U,V$ los productos intermedios entre $B,C$ y entre $C,D$, respectivamente.
El producto anterior a $B$ se llamará $H$.

Deshomogeneice con $z=1$.
Diremos que domina el grado $i$ en un polinomio si domina su término en $x^i$.
Comparamos términos con el peso relativo de $x$ frente a $z$.
La regla es multiplicativa, incluidos los desempates.
En el orden ordinario se elige el grado más alto si $x$ precede a $z$ y el más bajo en el caso opuesto.

Usaremos dos hechos de división.
Si en $B$ domina su grado $b$ y el término dominante del dividendo tiene grado menor que $b$, ese término se conserva en el resto.
Si el grado dominante del dividendo es $b$, en el cociente domina el grado cero.
En efecto cada cancelación en la división usual por el término de grado más alto de $B$ introduce solo términos de menor prioridad que el cancelado.
Esto vale aunque algún término de grado mayor que $b$ tenga menor prioridad que el de grado $b$.
Al comparar términos de dos polinomios podemos tener empate solo en un mismo grado, después de refinar la regla.

Por el lema hay formas $X,Y,Z$ de los prefijos terminados en $B,C,D$, respectivamente, en los grados pedidos, que al deshomogeneizar tienen término dominante constante.
Si $B=f_1$ tomamos $X=1$.
En cada combinación el coeficiente de la contribución que omite la última forma es un escalar no nulo.
El grado da que es escalar.
Si valiera cero la combinación sería múltiplo de esa última forma y no podría dominar el término constante.

Leyendo las combinaciones módulo $B$ y módulo $C$ se obtienen
$$
 Y\equiv u C U X\pmod B,\qquad
 Z\equiv v C D U V X\pmod B,\qquad
 Z\equiv w D V Y\pmod C,                                               \tag{3}
$$
con $\deg u\le b-c$, $\deg v\le b-d$, $\deg w\le c-d$.
En efecto $X$ es un múltiplo escalar de $H$ módulo $B$.
En $Y$ solo sobrevive módulo $B$ el término que omite $B$, de coeficiente homogéneo de grado $b-c$.
Las demás relaciones se obtienen del mismo modo.

**Conclusiones.**
Si $b-c<d$, en el resto de $B$ módulo $D$ domina el grado $b-c$ y en el de $C$ módulo $D$ domina el cero.

Para verlo tome $Y-u C U X$.
El segundo sumando no puede faltar y su grado dominante está entre $c$ y $b$.
El primero tiene grado dominante cero.
Al ser la diferencia múltiplo de $B$, tiene grado dominante al menos $b$.
Así en $u$ domina el grado $b-c$.
Análogamente en
$$
          Z-w D V Y=C S
$$
el lado izquierdo tiene grado dominante $c$, por lo que en $S$ domina el grado cero.
Además
$$
          u Z-v D V Y=B T
$$
por (3).
El primer sumando tiene grado dominante $b-c<d$ y el segundo, de existir, entre $d$ y $b$.
Como antes, la diferencia es no nula y tiene grado dominante $b$.
Así en $T$ domina el grado cero.

Módulo $D$ quedan $Z\equiv C S$ y $u Z\equiv B T$.
Los grados dominantes en la izquierda son $0$ y $b-c$, ambos menores que $d$.
En cada lado derecho reemplace primero $C$ o $B$ por su resto.
Multiplicar por $S$ o por $T$ conserva el grado dominante del resto, que es menor que $d$.
La división por $D$ lo conserva también.
Esto prueba las conclusiones.

## 4. Exclusión con valuaciones

Suponga $r\ge5$ y $g_1+g_2<3g_r$.
Se deduce $g_1<2g_r$.
Suponga que la inicial sea pura.
Toda terna del §3 cumple $b-c<d$.

Suponga primero que todas las formas tengan términos dominantes de una sola variable.
Alguna dirección aparece tres veces.
Llámela $x$ y tome las primeras tres formas de esa dirección como $B,C,D$.
En $H,U,V$ domina el grado cero.
Por la combinación para $Z$ se tiene
$$
                          Z\equiv \lambda H B U C V\pmod D
$$
para un escalar $\lambda\ne0$.
Reemplace $B,C$ por sus restos módulo $D$.
A la derecha domina el grado $b-c$, entre 1 y $d-1$.
Al tomar restos persiste ese grado.
A la izquierda persiste el grado cero.
Esto es imposible.

Solo falta que en $A=f_1$ domine $x^j z^{a-j}$, con $a=g_1$ y $0<j<a$.
Si hay una forma con potencia dominante de $x$, tome la primera y llámela $B$.
En $X$ domina el término constante.
Módulo $B$ vale el producto de las formas anteriores por un escalar no nulo.
En ese producto domina el grado $j$.
Por división resulta $j\ge b$.
En la otra dirección se obtendría análogamente $a-j\ge g_r$.
Ambas direcciones exigirían $a\ge2g_r$.

Queda una única dirección después de $A$.
Llámela $x$ y tome $B=f_2,C=f_3,D=f_4$.
Ahora $H=A$ y $U=V=1$.
En la división $A=P B+R$ domina el grado cero en $R$, por $X$.
Además $\deg P\le a-b$.
Sustituya $B$ por su resto módulo $D$.
En el producto por $P$ domina un grado entre $b-c$ y $a-c$.
Ese intervalo está entre 1 y $d-1$.
Sumar $R$ deja dominante un grado entre 0 y $a-c$.
Dividir por $D$ lo conserva.

En $Z\equiv\lambda A B C\pmod D$ reemplace cada factor por su resto.
A la derecha domina un grado entre $b-c$ y $a+b-2c$.
Se tiene $a+b-2c<d$ por hipótesis.
Los restos de ambos lados tienen grados dominantes distintos.
Esto termina la prueba con valuaciones. $\square$

## 5. Criterio de los restos para el orden ordinario

Suponga $x$ mayor que $z$.
En esta sección use la misma letra para la forma y su deshomogeneización.
Llame plena a una forma si su grado en $x$ es su grado homogéneo.
Llame constante a una forma si da una constante al poner $z=1$.

**Criterio candidato a mano.**
La inicial es pura si y solo si se cumplen las dos condiciones siguientes.

1. Cada $f_k$ con $k\ge2$ es plena o constante.
2. Para cada $f_k$ plena, el resto de cada $f_i$ anterior módulo $f_k$ es constante.

Los restos exigidos son no nulos por coprimalidad.
A lo sumo una forma puede ser no plena, pues sería divisible por $z$.

**Necesidad.**
El lema de los prefijos da la primera condición.
Quite cualquier forma constante.
Para cada índice pleno $k$ de la lista restante se tiene
$$
                     1=\sum_{i\le k} P_{ki}\prod_{\substack{h\le k\\h\ne i}} f_h,
                    \qquad \deg P_{ki}\le g_i-g_k .                                  \tag{4}
$$
En efecto la forma del lema da una constante al poner $z=1$.
Normalícela.
Si quitó una constante, absorba esta en los coeficientes.
Renumeramos la lista después de quitar la constante.
El término que la omitía es múltiplo del producto de todas las formas restantes hasta $k$.
En este caso todas las restantes son plenas.
Ese producto tiene grado $G_k$ en la lista reducida.
Los demás términos tienen grado a lo sumo $G_k-g_k$.
Por tanto el término omitido es cero.
Para un primer índice pleno vale (4) tomando $P_{11}=1$.

Fije $k$ pleno.
Para $i<k$ pleno, (4) módulo $f_i$ da
$$
                       P_{ki} f_k=P_{k-1,i}+\gamma_{ki} f_i                         \tag{5}
$$
con $\gamma_{ki}$ escalar.
Cancele los demás factores por coprimalidad.
El grado de la diferencia es a lo sumo $g_i$.
Esto prueba (5), también para $k=i+1$, con $P_{ii}$ escalar no nulo.

Descienda desde $i=k-1$ por los índices plenos.
Suponga constantes no nulos los $f_h$ módulo $f_k$ para $i<h<k$.
Itere (5) con $i$ fijo hasta el índice $k-1$.
En cada paso se divide módulo $f_k$ por uno de esos escalares.
Se obtiene $P_{k-1,i}\equiv\alpha+\delta f_i$ módulo $f_k$, con $\alpha\ne0$ y $\delta$ escalar.
Ahora (5) da $0\equiv\alpha+(\delta+\gamma_{ki})f_i$.
Por tanto $f_i$ tiene resto constante.
Si queda una primera forma no plena, use (4) módulo $f_k$.
El producto de todas las anteriores tiene resto constante no nulo.
Así también la primera tiene resto constante.

**Suficiencia.**
Restaure los índices originales.
Mostremos por inducción que para cada $k$ pleno se cumple (4) exactamente.
Para $k=1$ use 1.
Para $k>1$ escriba $f_i=\lambda_i+f_k R_i$ para $i<k$.
Se tiene $\lambda_i\ne0$ y $\deg R_i\le g_i-g_k$.
Reste los productos y obtenga
$$
        F_{k-1}-\prod_{i<k}\lambda_i
       =\sum_{i<k}\left(\prod_{h<i}\lambda_h\right)
                     f_k R_i\left(\prod_{i<h<k} f_h\right).
$$
En cada término con $R_i\ne0$ inserte el factor 1 expresado por (4) para $i$.
Esto es posible por inducción o porque $i=1$.
La cota del coeficiente de la omisión de $h\le i$ queda en
$(g_h-g_i)+(g_i-g_k)=g_h-g_k$.
Despeje el producto de escalares y divida por él.
Esto da (4).
Homogeneice a grado $G_{k-1}$.
Así $z^{G_{k-1}}\in I_k$.

Coloque el primer ancho.
Añada cada ancho pleno a la izquierda y cada constante a la derecha.
Para un ancho constante de índice $k>1$ todas las formas anteriores son plenas.
Así $F_{k-1}$ tiene término dominante $x^{G_{k-1}}$.
Los generadores anteriores se multiplican en cada paso por la nueva forma.
Los términos dominantes obtenidos incluyen por inducción todos los de (2).
La serie (1) obliga a la igualdad. $\square$

## 6. Espectro de grados y ejemplos

**Consecuencia candidata a mano.**
Sobre un cuerpo infinito existe una elección de formas con inicial ordinaria pura exactamente cuando puede borrarse un grado y obtenerse la regla siguiente.
En la lista restante cada grado, excepto el último, cumple una de estas condiciones.

- Es suma de un prefijo no vacío de los grados posteriores.
- Es al menos la suma de todos los grados posteriores.

La necesidad vale también sobre cuerpos finitos.

Para verla, borre la forma no plena o la primera si todas son plenas.
Renumerando, llame $V_k$ al espacio de polinomios con resto constante módulo cada $f_j$ con $j\ge k$.
El criterio da
$$
               V_k=K\oplus f_k V_{k+1},\qquad V_{s+1}=K[x],
$$
donde $s$ es la longitud restante.
En efecto $f_k$ es constante invertible módulo cada forma posterior.
Un elemento no constante tiene grado $g_k$ más un grado de $V_{k+1}$.
Cada $f_i$ pertenece a $V_{i+1}$.
Esto da la regla.

Recíprocamente, construya hacia atrás en la lista restante.
Tome $f_s=x^{g_s}$.
Para una suma de prefijo hasta $m$ tome $f_i=c_i+\prod_{i<j\le m}f_j$.
Para un grado superior al total tome
$$
                 f_i=c_i+x^{g_i-\sum_{j>i}g_j}\prod_{j>i} f_j .
$$
Escoja $c_i$ evitando los finitos valores que anulan algún resto.
Todos esos restos son constantes por inducción.
Homogeneice y reponga el grado borrado mediante una potencia de $z$.
Se obtiene coprimalidad y se aplica el criterio.
Sobre $\mathbb Q$ basta $c_i=1$. $\square$

En particular con $r\ge4$ deben quedar al menos tres grados.
El primero restante debe alcanzar la suma de los dos últimos.
Esto descarta $g_1<2g_r$ y prueba la primera afirmación del §1.
Para tres grados cualesquiera en orden estricto sirven
$$
                   x^{g_1}+z^{g_1},\quad x^{g_2},\quad z^{g_3}.
$$

Con valuaciones sirven cuatro grados cualesquiera en orden estricto.
Sobre $\mathbb Q$ tome la valuación en 2 y pesos cero.
Use
$$
               x^{g_1}+2z^{g_1},\quad x^{g_2},\quad
               z^{g_3}+2x^{g_3},\quad z^{g_4}.
$$
Los dos binomios son coprimos.
Al poner $z=1$ sus raíces complejas tienen módulos mayores y menores que uno, respectivamente.
Ponga $Q_i=F_4/f_i$.
Tome
$$
              Q_1,\quad Q_2-x^{g_1-g_2}Q_1,\quad Q_3,\quad Q_4-z^{g_3-g_4}Q_3.
$$
Sus términos dominantes, salvo escalar, son
$$
      x^{g_2}z^{g_3+g_4},\qquad z^{g_1+g_3+g_4},\qquad
      x^{g_1+g_2}z^{g_4},\qquad x^{g_1+g_2+g_3}.
$$
Dan (2) con el orden $g_2,g_1,g_3,g_4$.
La comparación de series prueba pureza.

## 7. Control

Ejecute con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_formas_binarias.py
~~~

El [programa](control_formas_binarias.py) produjo el [registro](formas_binarias.log).
Sobre el cuerpo de dos elementos se enumeraron las listas coprimas por parejas.
Se fijaron los grados $(4,3,2,1)$, $(5,4,3,2)$ y $(6,5,3,2)$.
Se obtuvo coincidencia con el §5 en las 21456 listas.
De ellas, 52 dieron inicial pura con $x$ mayor que $z$.

Sobre los racionales se verificó el ejemplo valuado del §6 para las 126 elecciones entre 1 y 9.
También se usaron $(12,11,10,9,8)$ y $(14,13,12,11,10)$ con $f_i=x^{g_i}+2^i z^{g_i}$.
Las raíces tienen módulos distintos entre formas.
Se usó $7\nu_2$, con peso de $x$ de $-4$ a $4$ y de $z$ cero.
Se prefirió $x$ al desempatar.
En los 18 casos aparecieron máximos por debajo del último grado.

Para cada grado hasta $G-2$ se eliminan múltiplos de los generadores.
Se comprueba si cada estándar del grado anterior tiene alguna prolongación estándar.
Basta la primera falla para descartar la pureza.
Estos datos no intervienen en las pruebas.
