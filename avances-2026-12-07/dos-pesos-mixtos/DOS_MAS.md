# Valores de intercambio cuando el primer ancho es dos unidades mayor

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Enunciado

Sean $c\ge2$, $p=c+2$ y $p\le b\le t$ enteros.
Consideremos los cambios de histograma de la terna $b,p,t$ con
separación $c$ y edad máxima a lo sumo $c+t-2$.
Usemos los ciclos de fases de [Dos mínimos](DOS_MINIMOS.md), DMPX, §2.
Sea $w$ un funcional no positivo sobre los cambios.
Escribamos $[i]=1+\cdots+z^{i-1}$ y $[0]=0$.
Para $r$ módulo $c$ sea $\bar r$ su representante entre cero y $c-1$.
Pongamos
$$
 U_r=[\bar r]-\frac{\bar r}{c}[c],\qquad
 F_{LY}(r)=w\bigl(([Y]-[L])U_r\bigr),\qquad
 f=F_{bp},\quad g=F_{pt},\quad h=F_{bt}=f+g.
$$

**Lema candidato DMAS1.** Para la terna indicada las tres funciones
$f,g,h$ se anulan. No hacen falta hipótesis de coprimalidad.

El lema trata los valores de los intercambios. Por sí solo no establece
la hipótesis del cono de AETE1.

Seguimos [Períodos de las fases](PERIODO_DE_LAS_FASES.md), PTFX,
con el incremento dos en el primer intercambio.
Podemos normalizar $w$ restando un múltiplo del área, sin cambiar
ningún $F_{LY}$. Un ciclo que recupera sus fases iniciales tiene valor
no positivo por inserción, para cualquier suma inicial de fases
y cualquier orden de anchos. En la pareja terminal $L,Y$ dos
intercambios de alturas consecutivos dan valor
$F_{LY}(r)+F_{LY}(-r)$. El orden terminal opuesto invierte el valor.
Así todas las funciones son impares. Cada circuito que también podemos
recorrer en sentido inverso por las mismas operaciones vale cero.

Pongamos
$$
     k=t-c,\qquad d=\gcd(k,c),\qquad
     \Delta v(r)=v(r)-v(r-2),\qquad H(y)=c-\overline{-y}.
$$
Si $c=2$ toda función impar es nula. Si $k=2$ todos los anchos
coinciden. Supondremos $c,k\ge3$.
Usaremos que una función impar de período dos se anula, también
sobre cualquier grupo cíclico finito.

## 2. Dos traslaciones y sus contactos

En el orden $b,p,t$ usemos fases $(A,B,C)$ y variables
$r=A-B-2$ e $y=C-B$.
Para un monto $v$ en la primera pareja basta que $H(y)\ge M(v)$,
donde
$$
 M(v)=
 \begin{cases}
 0 & \bar v=0,\\
 c+1-k & \bar v=1,\\
 \bar v-k & 2\le \bar v<c .
 \end{cases}
$$
En efecto, para $v\ne0$ la condición de DMPX, (1), es
$t+H(y)\ge p+\overline{v-p}$. El monto cero es la identidad.

Llamemos $P$ a IFC seguida de IAL en la primera pareja.
Los montos son $r,2-r$. El paso resta dos a $A$ y suma dos a $B$.
Su valor es $\Delta f(r)$. Para $P$ y su regreso bastan
$$
 H(y)\ge M(r),\qquad
 H(y-r)\ge\max(M(-r),M(2-r)),\qquad
 H(y-2)\ge M(r-2).                                      \tag{1}
$$

Escribamos $y=r-e$ con $e$ entero. Las siguientes opciones sirven.

| Valor de $e$ | Condición suficiente |
|---|---|
| $1\le e\le k-1$ | cualquier $r$ |
| $0$ | $r\not\equiv1,3\pmod c$ |
| $k$ | $r\not\equiv1,-1\pmod c$ |

Para los extremos de (1) necesitamos $H(v-e)\ge M(v)$ con
$v=r,r-2$. Si $\bar v\ge2$, vale por $H(v-e)\ge\bar v-e$.
Si $\bar v=1$ y $1\le e\le k$, usamos $H(1-e)\ge c+1-e$.
Esto explica las excepciones en cero.
En el medio, $H(-e)\ge c-e$ y además $H(-e)>0$.
Solo los montos de representante uno pueden exigir una excepción
cuando $e=k$, como indica la tabla.

En la pareja terminal llamemos $Q_k$ a IFC seguida de IAL.
Resta $k$ a $B$ y suma $k$ a $C$. Sus montos son $-y-k$ e $y+2k$.
Su valor es
$$
                       K_k(y)=g(y+2k)-g(y+k).
$$
Repeticiones de $Q_k$ dan el paso $Q_l$ que transfiere $l$ en la
misma dirección, para cualquier múltiplo de $d$.
Fijemos una realización para cada $l$. El valor $K_l(y)$ solo
depende de $y$, y dos realizaciones por pasos terminales reversibles
con el mismo efecto tienen igual valor.

Las traslaciones $P,Q_l$ conmutan en las fases.
$P$ disminuye $y$ en dos y $Q_l$ lleva $(r,y)$ a $(r+l,y+2l)$.
Si $P$ es reversible en ambos órdenes, el circuito de comparación da
$$
          \Delta f(r)-\Delta f(r+l)=\Delta K_l(r-e).        \tag{2}
$$
Para el segundo uso de $P$ hay que verificar (1) con los parámetros
$r+l,e-l$. Al inicio podemos elegir libremente $r,e$.

## 3. Cuando $d<k$

Usaremos $l=d$ y escribiremos $V=\Delta K_d$.
Si $k-d\ge3$, podemos usar $e=d+1,d+2$ para cada $r$.
En ambos usos de $P$ se aplica la primera fila de la tabla.
Por (2) dos valores consecutivos de $V$ coinciden para todo $r$.
La suma cíclica de $V$ es cero y por tanto $V=0$.

Solo quedan los pares $(k,d)=(3,1),(4,2)$ porque $d$ divide a $k$.
La opción $e=d+1$ sigue disponible para todo $r$.
También sirve $e=d$ salvo si $r+d\equiv1,3$.
Por tanto $V(r-d-1)=V(r-d)$ salvo tal vez en esas dos clases.
Otra manera de obtener la misma igualdad es usar (2) con
$r+1$ y $e=d+1,d+2$. Esta vez basta $r+1\not\equiv1,-1$.
Por consiguiente solo pueden faltar enlaces cuando
$$
          r\in\{1-d,3-d\}\cap\{0,-2\}\pmod c.
$$
Para $d=2$ tenemos $c\ge6$ y la intersección es vacía.
Para $d=1$ y $c\ge5$ solo queda el residuo cero.
Aun faltando un enlace los demás conectan todo el ciclo, luego $V=0$.
Si $d=1$, $k=3$ y $c=4$, necesariamente $b=p$ o $b=t$.
En este caso $Q_1$ puede hacerse invirtiendo $Q_3$, por lo que
$K_1(y)=g(y+1)-g(y)$. En (2) con $r=1,e=2$ resulta
$2f(1)=2g(1)$ por imparidad. Como $f=0$ o $f+g=0$, ambas
funciones se anulan y también $V=0$.

En todos los casos (2) da período $d$ para $\Delta f$.
El paso $Q_d$ repetido $k/d$ veces tiene el mismo valor que $Q_k$.
Como $\Delta K_d=0$, la suma de sus trasladadas da $\Delta K_k=0$.
La fórmula de $K_k$ prueba que $\Delta g$ tiene período $k$,
luego también período $d$.

Para $v=f,g$ restemos de $v$ su promedio sobre las traslaciones
por múltiplos de $d$. El resto es impar y su diferencia de paso dos
es cero. Se anula, de modo que tanto $f$ como $g$ tienen período $d$.

## 4. Cuando $k=d<c$

Aquí $c\ge2k$. Escribamos para $v=f,g$
$$
      J_v(r)=\Delta v(r)-\Delta v(r+k),\qquad
      L_v(r)=v(r+k)-v(r).
$$
Luego $J_v(r)=L_v(r-2)-L_v(r)$.
En (2) con $l=k$ obtenemos
$$
                    J_f(r)=-J_g(r+k-e).                      \tag{3}
$$

### Enlaces de índices

Podemos usar las siguientes opciones en (3).

| $e$ | $r$ |
|---|---|
| $k$ | $2,\ldots,k$ y también $k+1$ si $c\ge3k$ |
| $k+1$ | $2$ y $4,\ldots,k+1$ |
| $k+2$ | $4$ |

Para $e=k$ se aplica la tabla del §2 en ambos órdenes.
En efecto, $r\not\equiv1,-1$ y $r+k\not\equiv1,3$.
Para las otras dos filas el segundo uso de $P$ tiene parámetro
$e-k=1,2$, que siempre sirve.
En el primer uso, para $r=2,e=k+1$ solo hay que comprobar el
contacto intermedio del monto $-2$. Basta $c-k-1\ge c-2-k$.
Para $4\le r\le k+1$ se tiene $M(r)\le1$ y $M(r-2)\le0$.
Los representantes de $-r$ y $2-r$ son al menos dos.
Su cota máxima es $c+2-r-k\le c-k-2$ y basta
$H(-e)\ge c-e$.

En consecuencia $J_f$ es constante en $2,\ldots,k+1$ y
$-J_g$ tiene esa misma constante en $1,\ldots,k$.
En efecto, la fila $e=k$ iguala ambos valores en el mismo índice
de $2$ a $k$. Con $r=4$ las otras dos filas enlazan $J_f(4)$
con $-J_g(3)$ y $-J_g(2)$. Con $e=k+1$ los restantes índices
de $J_f$ desde cinco se enlazan con el índice precedente de $-J_g$.
Finalmente $r=2,e=k+1$ incluye $-J_g(1)$.
Si $c\ge3k$, también queda incluido $-J_g(k+1)$.

Si $c=2k$, la imparidad da $J_f(2)=-J_f(k)$.
Así la constante común es cero.
Como $J_v(r+k)=-J_v(r)$, ambas funciones $J_v$ son nulas.
La diferencia $\Delta v$ tiene período $k$, y el argumento del
promedio del §3 da período $k$ para $v$.

### Tres circuitos de alturas para $c\ge3k$

Sean $x,y,z\ge k$ con $x+y+z=c$.
En cualquier orden de anchos $X,Y,Z$ partamos de fases
$(x+y,y,0)$ y alternemos IAL en la primera y la segunda pareja
tres veces cada una. Los montos son $x,x+y,y,-x,-x-y,-y$.
Las alturas positivas de contacto en la tercera columna para
los pasos iniciales valen $c-y,x+y,c-x$.
Son al menos los respectivos montos representados $x,y,z$.
Como $Y-c\le k$, para esos montos $m$ se cumple
$Y+\overline{m-Y}=c+m$. Esto justifica los contactos.

Pongamos $T(v)=v(x)+v(y)+v(z)$.
Por imparidad el valor del circuito es $T(F_{XY}-F_{YZ})$.
Para los órdenes $b,p,t$, $p,b,t$ y $b,t,p$ obtenemos
$$
           T(f-g)\le0,\qquad T(-f-h)\le0,\qquad T(h+g)\le0.
$$
La suma es cero. Así $T(f)=T(g)=0$ porque $h=f+g$.

Para $v=f,g$ resulta $v(r+k)=v(r)+v(k)$ si $k\le r\le c-2k$.
Tomando múltiplos de $k$ tenemos
$v(c-k)=(c/k-1)v(k)$. Por imparidad $v(k)=0$.
Por tanto
$$
                   L_v(0)=0,\qquad L_v(r)=0\quad(k\le r\le c-2k).
                                                               \tag{4}
$$

### Completar el período

Como $J_v$ es constante de $2$ a $k+1$, las dos listas
de $L_v$ en índices pares e impares de $0$ a $k+1$ son progresiones
aritméticas de la misma diferencia.
Para $c\ge4k$ se anulan los términos de índices $0,k,k+1$ por (4).
La lista par tiene dos ceros y la impar al menos uno.
Luego ambas son nulas.

Para $c=3k$, la identidad $L_v(r)=L_v(-k-r)$ por imparidad
da $L_v(k-1)=L_v(k+1)$.
Las dos progresiones son constantes.
Si $k$ es impar basta (4). Si $k$ es par, solo queda la progresión
impar. Para $g$ usamos que $J_g(1)=0$, pues el intervalo de índices
de $J_g$ comienza en uno. Así $L_g(-1)=L_g(1)$.
Por simetría $L_g(2k+1)=L_g(-1)$.
Luego $L_g(1)=L_g(k+1)=L_g(2k+1)$.
Estos tres valores suman cero por telescopaje, de modo que la
progresión impar de $L_g$ se anula.

Si $b=t$, tenemos $f=-g$ y también se anula la de $L_f$.
Si $b<t$, repitamos los circuitos de alturas anteriores para
$x=k-1$, $y=k$, $z=k+1$ en los órdenes $b,p,t$ y $p,b,t$.
Como $k$ es par y $k\ge3$, vale $k\ge4$. En ambos órdenes
$Y-c\le k-1$, de modo que todos los contactos siguen siendo válidos.
Se tiene $T(g)=0$ por $g(k)=0$ y
$L_g(k-1)=-g(k+1)-g(k-1)=0$.
Las dos desigualdades $T(f-g)\le0$ y $T(-2f-g)\le0$
dan $T(f)=0$. Así $L_f(k-1)=-f(k+1)-f(k-1)=0$
y la progresión impar de $L_f$ se anula también.

Obtenemos $L_v(r)=0$ para $0\le r\le c-2k$.
Por la simetría $L_v(r)=L_v(-k-r)$ se cubre hasta $c-k$.
En cada clase módulo $k$ la suma de los valores de $L_v$ es cero.
Queda a lo sumo un índice por clase, luego $L_v=0$ y $v$ tiene
período $k$.

## 5. Anular las funciones en el cociente

En los §§3 y 4 se obtuvo período $d$ para $f,g$.
Si $d=c$ esto vale desde el principio.
En el cociente $\mathbb Z/d$ aplicamos el argumento de
[Cociente de las fases](COCIENTE_DE_FASES.md), CDFX, §§2 y 3,
con incremento dos.

En la pareja terminal podemos modificar la segunda fase por
múltiplos de $d$ compensando en la tercera.
El valor de estos pasos es cero por periodicidad en la fórmula
de $K_k$. Si $d=1$ ya terminamos.
Para $1<d<c$ elijamos el monto efectivo $m$ entre cero y $d-1$
salvo para la clase uno, donde usamos $m=d+1<c$.
Esto se consigue modificando la segunda fase como acabamos de ver.
Si $m\ge2$ el contacto es automático pues $m-k\le1$.
El monto cero es la identidad.
Si $d=c$ todos los montos sirven directamente, pues $k\ge c$
implica $M(1)\le1$.

Por tanto en el cociente podemos usar IAL inicial, IFC inicial
e IAL terminal sin restricciones.
Todo circuito en el cociente vale cero.
En efecto, podemos levantar cada paso desde cualquier representante,
y repitiendo el circuito se repite necesariamente un estado módulo $c$
al final de dos vueltas distintas. El tramo intermedio es un ciclo real
de valor no positivo. Repitiendo con el recorrido inverso en el
cociente obtenemos la desigualdad opuesta, pues las operaciones
proyectadas son involuciones y $f,g$ son impares.

Para $x=A-B$ e $y=B-C$ en el cociente, el paso $P$ vale
$\Delta f(x-2)$ y traslada dos unidades de la primera a la segunda fase.
Conjugándolo por IAL terminal obtenemos una traslación de dos
unidades de la primera a la tercera, de valor
$$
         g(y)+\Delta f(x+y-2)+g(2-y)
              =\Delta f(x+y-2)+\Delta g(y).
$$
Al comparar los dos órdenes se obtiene
$$
      \Delta^2 f(x-2)-\Delta^2 f(x+y-2)+\Delta^2 g(y+2)=0 .
$$
Sumando sobre $x$ tenemos $\Delta^2 g=0$.
Ahora $\Delta^2 f$ es constante y de suma cero, de modo que también
se anula. En cada órbita de suma de dos, $\Delta v$ es constante y
de suma cero para $v=f,g$. Así $\Delta v=0$.
Las funciones impares de período dos son nulas, como queríamos.
Esto prueba DMAS1. $\square$

## 6. Qué ajustes se alcanzan

**Lema candidato DMAS2.** En el orden $b,p,t$ usando solamente
intercambios de alturas y de etiquetas con los contactos permitidos,
se alcanza desde una terna de fases cualquier otra de la misma suma
módulo $c$ si $d$ es impar. Si $d$ es par, es necesario y suficiente
conservar también la cantidad de fases impares.
Los ajustes tienen valor cero por DMAS1.

En efecto, la suma se conserva. Si $d$ es par, $c,p,t$ son pares
y cada intercambio permuta las paridades de las dos fases implicadas.

Cuando $k=2$ los anchos coinciden y DMAS1 es inmediato.
La realización de los pasos del cociente del §5 vale igualmente en
este caso, y también para $c=2$. Para $d>1$ las dos operaciones de
alturas generan las permutaciones del cociente.
Un paso de etiquetas seguido por uno de alturas en la primera pareja
transfiere dos unidades. Por conjugación se transfiere esa cantidad
entre cualesquiera dos posiciones. Esto permite todos los ajustes
de suma fija en el cociente si $d$ es impar.
Para $d$ par primero hacemos coincidir las paridades en cada posición
mediante una permutación. Las diferencias son múltiplos de dos, con
lo cual se llega al objetivo de igual suma.
Si $d=c$ esto termina la demostración.

Para $1<d<c$ pasemos por un estado del cociente en que las dos
primeras clases coincidan. Si $d$ es par, podemos colocar en las
dos primeras posiciones dos entradas de la misma paridad.
En ambos casos podemos igualarlas compensando en la tercera.
Fijemos un camino desde ese estado del cociente hasta la terna objetivo
reducida módulo $d$. Los montos efectivos de los pasos iniciales de
este camino los fijamos según el §5. Su suma es el decremento de la
primera fase módulo $c$. Lo conocemos antes de ejecutar los pasos
porque depende solo del camino proyectado.

En el estado de las dos primeras clases iguales podemos reducir
la primera fase por $d$ cuantas veces se necesite.
Antes de cada paso se elige la segunda fase igual a la primera menos
$d$ mediante un ajuste terminal. Luego se usa IAL inicial de monto
$d$, permitido porque $d\ge2$ y $d\le k$.
No cambian las clases módulo $d$.
Elegimos por tanto un levantamiento de la primera fase que, tras
el decremento calculado, alcance la primera fase objetivo módulo $c$.
Recorremos el camino previsto y ajustamos finalmente las dos fases
terminales por múltiplos de $d$ de suma cero.

Si $d=1$ la pareja terminal admite todos los ajustes de suma fija.
Para $c\ge4$ podemos imponer en la primera pareja los montos dos
y tres, que generan todo el grupo y requieren a lo sumo altura uno.
Para $c=3$ basta el monto dos y para $c=2$ sirve el monto uno.
Se ajusta así la primera fase y se completa el ajuste con la pareja
terminal. Esto prueba DMAS2. $\square$

## 7. Control auxiliar

El [programa](dos_mas.py) comprueba los contactos, las comparaciones
de las traslaciones, los circuitos de alturas y las clases alcanzables
de fases en intervalos finitos. Es un control auxiliar de las pruebas
a mano. El [registro](dos_mas.log) se reproduce con Python 3.10 o
posterior y aserciones activas.

~~~sh
python3 -B dos_mas.py | diff - dos_mas.log
~~~
