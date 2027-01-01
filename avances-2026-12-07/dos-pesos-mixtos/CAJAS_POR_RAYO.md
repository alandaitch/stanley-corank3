# Cuántas cajas exige una excepción en el árbol de un plano

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general de Stanley.

## 1. Una cota para proyecciones simultáneas

Use la notación de [Una cadena de excepciones](UN_SOLO_SUBARBOL.md).
Fije un plano proyectivo finito de orden $q$, un punto $p$, una unión
$C$ de al menos dos rayos por $p$ y un reparto por cajas. Suponga que la
caja que recibe $C$ tiene soporte contenido en $C\cup\{p\}$.
Esto ocurre para cada señal de USS2.

Para cada punto $u$ en un rayo exterior a $C$ tome la caja $v(u)$
que recibe $C\cup\{u\}$. Es distinta de la que recibe $C$.
En consecuencia $C$ toca exactamente dos partes de $v(u)$ y $u$ es
de la tercera. Para una caja $v$ así obtenida llamamos $T$ al grupo
de todos los $u$ que la eligen.

**CPR1.** Sea $k$ la cantidad de rayos de $C$, con $2\le k\le q$.
En cada rayo exterior $R$ se tiene
$$
                    |T\cap R|\le \lfloor q/k\rfloor .
$$
Si se trabaja en el plano coordinado sobre el cuerpo finito de orden
$q$ y característica $\ell$, se cumple
$$
                    |T\cap R|\le q/\ell.
$$
En particular en ese plano hay al menos $\ell$ cajas distintas entre
las que reciben $C\cup\{u\}$ para $u\in R$. Si $q$ es primo, en el plano coordinado hay $q$.

**Prueba.** Use las dos partes de $v$ que cortan a $C$ para colorear
los puntos de $C$. Al proyectar por cada $u$ en $T$, entre dos rayos
de $C$, se conserva el color. En efecto $u$ tiene el tercer color
y no hay rectas tricolores dentro del soporte. Cada rayo de $C$ tiene
por tanto puntos de ambos colores y las mismas cantidades por color.
Fije un punto $x$ del color minoritario de un rayo de $C$, eligiendo
cualquiera de los colores en caso de empate. Al proyectar $x$ sobre
otro rayo de $C$ por los puntos de $T\cap R$, se obtienen puntos
distintos del color de $x$. Si dos coincidieran la recta por $x$ y
el punto común cortaría dos veces $R$.
Denote por $r$ el número de puntos del color minoritario en cada
rayo elegido. Así $1\le r\le q/2$ y acabamos de probar $d_R=|T\cap R|\le r$.

Llame transversales a las $q^2$ rectas que evitan $p$.
Cada una corta una vez cada rayo. Agrúpelas según su intersección con $R$.
Resultan $q$ clases de $q$ transversales. En cada clase sus intersecciones
con $C$ lo particionan. Sea $t_L$ la cantidad de puntos minoritarios
de $L$ en $C$. Por Cauchy, en cada clase
$$
             \sum_L t_L(k-t_L)\le k^2r-(kr)^2/q.
$$
En las $d_R$ clases correspondientes a $T$ la suma vale cero.
Sobre todas las clases se cuentan las parejas de colores opuestos
en rayos distintos, con el minoritario primero. Por tanto
$$
      k(k-1)r(q-r)\le (q-d_R) k^2r(q-r)/q .
$$
Resulta $d_R\le q/k$.

En el plano coordinado tome como recta del infinito la recta de $R$
y como dirección vertical el punto $p$. Basta cambiar la base.
Si $d_R>0$, fije una pendiente $m_0$ de $T\cap R$.
Las coloraciones verticales coinciden al parametrizarlas por $y-m_0x$.
Sean $I$ las $k$ abscisas elegidas y $V$ el subespacio generado
por $I-I$ sobre el cuerpo primo. Para cada pendiente $m$ de $T\cap R$
y $x,x'\in I$, la proyección de $x$ a $x'$ conserva los colores.
Esto da el período $(m-m_0)(x'-x)$ de la coloración común.
Los períodos forman un subespacio propio $H$, pues ocurren ambos colores.
Por tanto $(m-m_0)V\subseteq H$. Elija una forma lineal no nula
$\lambda$ sobre el cuerpo primo que se anule en $H$.
El emparejamiento $(a,b)\mapsto\lambda(ab)$ es no degenerado.
En efecto, multiplicar por un escalar no nulo es biyectivo.
Así $m-m_0$ pertenece al ortogonal de $V$, de tamaño $q/|V|$.
Resulta incluso $d_R\le q/|V|\le q/\ell$. $\square$

## 2. Soportes grandes y coordenadas del origen

Bajo la hipótesis (1) de la nota de USS1 para pasar de cajas geométricas a un reparto,
sea $d$ cualquiera de las cotas superiores de CPR1 para el tamaño de
un grupo en $R$. Denote por $h_x,h_y,h_z$ los números de alturas
positivas distintas de sitios sobre cada eje en toda la M-partición.

**CPR2.** Hay al menos $\lceil q/d\rceil$ orígenes distintos $b$
con las siguientes propiedades.

- Sus tres coordenadas son sumas de pesos de subconjuntos disjuntos
  del exterior de $C$.
- Se cumple $|b|\le n-w(C)-\min_{u\in R}a_u$.

En particular, si se cuenta por eje la cantidad $r_i$ de alturas de
sitios que también son sumas de subconjuntos del exterior de $C$ y
no superan esa cota, se tiene
$$
          (1+r_x)(1+r_y)(1+r_z)\ge\lceil q/d\rceil,\qquad r_i\le h_i .
$$

**Prueba.** Elija una caja por cada grupo que se encuentra en $R$.
Su soporte contiene $C$ y al menos un punto de $R$. En el árbol de
OS el origen suma pesos de conjuntos disjuntos omitidos del soporte.
Toda coordenada positiva del origen es una altura del sitio del
último antepasado que cambió esa coordenada. Las cajas disjuntas no
pueden tener el mismo origen. $\square$

No se impone la existencia de una señal. CPR1 se aplica cuando se ha
identificado un receptor con el soporte indicado, independientemente
del método con que se haya construido el reparto.

## 3. Una cota lineal para las alturas cortas

**CPR3.** Tome la primera señal de USS2, si existe, y sea
$\{p\}\cup C$ su etiqueta. Ponga $D=E\setminus(C\cup\{p\})$.
Suponga que
$$
                  w(D)<\sum_{R_i\subseteq C}\min_{x\in R_i}a_x ,
$$
sumando sobre los rayos de $C$. En la situación geométrica de CPR2,
reste a las cajas $v(u)$ para $u\in D$ el desplazamiento del hijo
de la raíz que omite $p$. En cada eje cuente las alturas positivas
distintas de sitios de estas cajas a lo sumo $w(D)$ tras ese traslado.
La suma de los tres conteos es el número de grupos $T$ de CPR1.
En particular, es al menos $\lceil q/d\rceil$ para la cota $d$ de
CPR2 y algún eje aporta al menos $\lceil q/(3d)\rceil$ alturas.
Cada altura contada es suma de pesos de un subconjunto de $D$.

**Prueba.** Cada una de esas cajas pertenece al subárbol que omite
$p$ desde la raíz. En efecto los antepasados estrictos de la primera
señal exigen $p$, sus otros laterales que lo conservan no contienen
$C$, y en esos antepasados distintos de la raíz el hijo que omite $p$
es hoja. El subárbol de la señal no contiene $u$. Al restar el
desplazamiento indicado, cada coordenada de origen está entre cero
y $w(D)$, pues solo se han omitido puntos de $D$.

En cada caja las dos partes que tocan $C$ cortan todos sus rayos por
CPR1. Sus longitudes superan $w(D)$. La tercera parte es exactamente
$T$, puesto que cualquier punto de ella con $C$ elige esta caja.
Su intervalo en el eje correspondiente está dentro de $[0,w(D))$,
al ser disjuntos los puntos omitidos y los de la tercera parte.

Cada caja contribuye por tanto una sola altura, en su eje corto.
Si dos cajas tienen el mismo eje corto, sus intervalos largos en cada
uno de los otros dos ejes coinciden al menos en el valor $w(D)$.
Por disjunción, sus intervalos cortos son disjuntos, lo que obliga
a tener alturas distintas. Esto da la cuenta. $\square$

La demostración permite que distintas cajas tengan ejes cortos
distintos. Un intervalo largo podría comenzar después del final de
un intervalo corto de otra caja.

## 4. Una cota simultánea en todos los rayos exteriores

**CPR4.** En cualquier plano proyectivo finito de orden $q$ vale
$$
                            |T|\le q+1-k .
$$
Por tanto, para $k$ entre dos y $q$ se necesitan al menos $q$ cajas.
En CPR2 esto da $q$ orígenes distintos tomando todos los exteriores.
En la cota de su suma reemplace el mínimo en $R$ por el mínimo
sobre todos los puntos de los rayos exteriores. En CPR3 la suma de
los tres conteos es al menos $q$. Algún eje aporta al menos $\lceil q/3\rceil$.

**Prueba.** Escriba $m=q+1-k$.
Si cada $d_R$ es a lo sumo uno, ya tenemos $|T|\le m$.
Probamos la desigualdad estricta si algún $d_R\ge2$.

Sean $u,v$ puntos distintos de $T$.
Si hay un punto minoritario $x$ de $C$ fuera de $uv$, entonces $r\ge k$.
En efecto, proyecte $x$ por $u$ a cada otro rayo de $C$ y vuelva por $v$.
Los $k-1$ puntos intermedios están en la transversal $xu$, que evita $v$.
Por tanto los retornos son distintos y ninguno es $x$.
Todos conservan el color. En particular, si $d_R\ge2$, elija $u,v$ en $R$.
Entonces cualquier $x$ minoritario sirve.

Elija uniformemente una transversal $L$. Los puntos que determina en dos
rayos distintos son uniformes e independientes, pues cada pareja
determina exactamente una transversal. No se pide independencia triple.
Ponga $\theta=r/q$. En cada uno de los $k$ rayos de $C$ centre y
normalice el indicador del color minoritario. Escriba
$$
 X_i=\frac{\mathbf1_i-\theta}{\sqrt{\theta(1-\theta)}},
 \qquad Y_j=X_1X_j\quad(2\le j\le k),\qquad
 f=\frac1{k-1}\sum_{j=2}^kY_j .
$$
Cada $Y_j$ tiene media cero y segundo momento uno.
Si $L$ pasa por cualquier $u\in T$, todos los $X_i$ coinciden.
Condicionados a ese suceso siguen teniendo segundo momento uno.
Por tanto $\mathbb E(f\mid u\in L)=1$.

Para cada rayo exterior $R$ con $d_R>0$, centre y normalice el
indicador de que la transversal corta $T\cap R$.
La probabilidad antes de centrarlo es $d_R/q$.
El cuadrado del producto escalar con $f$ vale $d_R/(q-d_R)$.
Estos indicadores normalizados son ortonormales por independencia de parejas.
Por Bessel
$$
            \frac{|T|}{q-1}\le\sum_R\frac{d_R}{q-d_R}\le \mathbb E f^2 .
$$
La primera desigualdad es estricta si algún $d_R\ge2$.

Para $2\le i<j\le k$ se cumple
$$
     \mathbb E(Y_i-Y_j)^2\ge\frac r{q-r}\mathbb E(X_i-X_j)^2
                            =\frac{2r}{q-r},
$$
pues $X_1^2\ge r/(q-r)$.
Al desarrollar las diferencias por parejas obtenemos
$$
  \mathbb E f^2=1-\frac{\sum_{2\le i<j\le k}\mathbb E(Y_i-Y_j)^2}{(k-1)^2}
     \le 1-\frac{k-2}{k-1}\frac{r}{q-r}.
$$
Para $k=2$ la suma está vacía.
Si $r\ge k$, la última expresión es a lo sumo
$1-(k-2)/(q-1)=m/(q-1)$, estrictamente menor cuando $k>2$.
Por tanto $|T|<m$ si algún $d_R\ge2$.

En particular, $|T|=m$ obliga a tomar un punto de cada rayo exterior.
Si además $k\ge3$ y $m\ge2$, entonces $r<k$.
Por la proyección de ida y vuelta, cada recta por dos puntos
de $T$ contiene todos los minoritarios de $C$.
Hay al menos dos minoritarios en total. Por tanto esa recta es única.
Resulta $r=1$ y $T$ es la parte exterior de esa transversal.

Finalmente los $mq$ puntos exteriores a $C$ distintos de $p$
se reparten entre grupos de tamaño a lo sumo $m$.
Esto prueba las afirmaciones. $\square$

El límite $m$ es exacto para las restricciones locales de proyección.
Elija una transversal y coloree como minoritarios sus puntos en $C$.
Tome como $T$ sus $m$ puntos en los rayos exteriores.
Cada proyección exigida conserva ambos colores.
Este ejemplo local no afirma la existencia de un reparto completo.

## 5. Orden de las cajas en la igualdad

**CPR5.** Suponga que hay exactamente $q$ grupos y $m=q+1-k\ge3$.
Podemos ordenar los grupos como $T_1,\ldots,T_q$.
Si $S_i$ es el soporte de la caja correspondiente, entonces
$$
             S_i\setminus\{p\}= C\cup\bigcup_{j=i}^q T_j .
$$
Si además $k\ge3$, cada grupo es la parte exterior de una transversal.
En la situación de CPR3 el origen trasladado de la caja $i$ tiene
suma de coordenadas $\sum_{j<i} w(T_j)$.

**Prueba.** Cada grupo tiene $m$ puntos, uno por rayo exterior, por CPR4.
Considere dos grupos $T,U$ y puntos $u\in T$, $v\in U$
en rayos distintos. La caja que recibe $C\cup\{u,v\}$ tiene a $C$
en exactamente dos partes. No puede tocar las tres, pues otra caja
recibe $C$. Si toca solo una, $u,v$ deben ocupar las dos restantes.
Pero la recta $uv$ corta $C$ y sería tricolor.

Luego esa caja recibe $C\cup\{u\}$ o $C\cup\{v\}$.
Son cajas distintas y basta que el soporte contenga al punto restante.
Escribiendo $S(T),S(U)$ para sus soportes obtenemos
$$
        \mathbf1_{v\in S(T)}+\mathbf1_{u\in S(U)}=1 .
$$
Para cualesquiera dos puntos del primer grupo hay uno del segundo
en otro rayo, pues $m\ge3$. Así ambos indicadores son constantes.
Oriente de $T$ a $U$ si $S(T)$ contiene todo $U$.

En tres grupos elija puntos en tres rayos distintos.
La caja que los recibe junto con $C$ vuelve a tocar $C$ en dos partes.
Por tanto, es de uno de los grupos y contiene a los otros dos.
Así no hay ciclo de longitud tres. La orientación es transitiva
y da el orden requerido. La suma del origen sigue de CPR3,
pues se omiten exactamente los grupos anteriores tras retirar $p$.
Esto prueba CPR5. $\square$

De hecho, en CPR3 estas cajas forman un camino de hijos.
El primer soporte es todo el conjunto sin $p$.
Solo el hijo de la raíz que omite $p$ tiene ese soporte.
Para continuar, desde la caja de $T_i$ solo un hijo conserva $C$.
Es el que omite $T_i$. Su soporte ya coincide con el de la caja siguiente.
Esta debe ser ese hijo, pues cualquier descenso adicional perdería puntos.
Por tanto los orígenes trasladados empiezan en cero.
Cada paso suma $w(T_i)$ en el eje de la parte $T_i$.
El eje puede depender de $i$.

## 6. Control auxiliar

El [programa](control_cajas_por_rayo.py) toma las primeras $k$ verticales
sobre cuerpos primos de órdenes dos, tres, cinco, siete y once.
Las colorea con el mismo conjunto minoritario de ordenadas, que contiene cero.
Para once toma solo tamaños uno y dos.
Ensaya todos los centros de proyección posibles en estas 265 coloraciones.
Comprueba las cuentas de pares, las cotas de segundo momento y la igualdad de CPR4.
Comprueba además la transitividad en las orientaciones sin triángulos dirigidos
sobre tres a seis grupos. Las pruebas no dependen del control.

El [registro](cajas_por_rayo.log) se reproduce con Python 3.12 y aserciones activas.

~~~sh
python3 -B control_cajas_por_rayo.py | diff - cajas_por_rayo.log
~~~
