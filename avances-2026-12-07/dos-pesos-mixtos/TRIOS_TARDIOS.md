# Dos centros con dos niveles llenos en la primera cadena

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Usamos las hipótesis de [Salto extremo](SALTO_EXTREMO.md).
En un matroide simple $N$ de rango tres hay dos puntos $p,q$ de pesos enteros positivos arbitrarios.
Los $n$ puntos de $Q=N-\{p,q\}$ tienen un peso entero positivo común.
Si $Q$ no tiene rango tres se aplica [Cubo](../h-salto/CUBO.md).
En adelante tiene rango tres y contamos tamaños en puntos de $Q$.

Cada centro reparte $Q$ en rayos, incluyendo el común de tamaño $d=|Q\cap pq|$ si $d>0$.
El máximo tamaño de rayo entre ambas listas es $A$ y se alcanza en la de $p$.
Sean $K,M$ los dos mayores tamaños de rectas de $Q$, con repeticiones, y $k=n-K$.
Elegimos como recta final $L_0$ un rayo máximo de $p$ si $A=K$, y una recta máxima cualquiera si $A<K$.
En este último caso evita ambos centros.

Llamamos secundarias a las rectas de $Q$ distintas de $L_0$.
Partimos sus $E$ miembros en dos listas.
La primera contiene todos los rayos por $p$ de tamaño al menos dos salvo un rayo elegido de tamaño $A$, que es $L_0$ cuando $A=K$.
La segunda lista $\mathcal D$ contiene las demás secundarias.
Para $i\ge1$ defina
$$
 D_i=\sum_{F\in\mathcal D}(|F|-1-i)^+,\qquad \beta_i=D_i-D_{i+1}.
$$
Es la misma lista de Salto extremo.

**Teorema candidato a mano.**
Si $D_3<k$, el vector $h$ del dual de la expansión es una O-sucesión pura.

Para $D_2<k$ basta Salto extremo.
Si toda recta que evita ambos centros mide a lo sumo cuatro basta [Cuatro bordes](CUATRO_BORDES.md).
Así que suponemos
$$
             K\ge5,\qquad D_2\ge k>D_3,\qquad M\ge4.
$$
La última desigualdad resulta de $D_2>0$.
Construiremos con peso uno en $Q$, dejando la dilatación por el peso común para el final.

## 2. Los extremos y el espacio intermedio

Sea $P$ la lista de tamaños de los rayos de $p$ salvo el elegido, incluyendo los unitarios.
Sea $S$ la de los rayos de $q$ fuera del común, también con los unitarios.
Quitamos de $\mathcal D$ cada rayo de $S$ de tamaño al menos dos y llamamos $Y$ a los tamaños restantes.
Para una lista $F$ escribimos $z_i(F)=\sum_{t\in F}(t-i)^+$.
Las demandas sobre las secundarias son
$$
 R_i=z_{i+1}(P)+D_i,\qquad D_i=z_{i+1}(S)+z_{i+1}(Y).
$$
Necesitamos $k$ composiciones, una en cada piso $1\le s\le k$, de masa $n-s$.
En conjunto deben tener $R_i$ partes de tamaño al menos $i+1$.
Cada corte interno $c$ del piso $s+1$ debe tener en el piso $s$ un corte en $c$ o $c+1$.
Son el balance y la ventana de [Rayos](../../avances-2026-11-29/rayos/RESULTADO.md), Lemas 0 y 4.

A la izquierda se fija una parte $u_s$ mientras sea positiva.
Se ponen en orden decreciente amplio todos los valores $2,\ldots,t-1$ por cada $t\in P$.
Si la lista es no vacía se agrega un uno al final.
Se completa con ceros.
En efecto, $z_2(P)\le k-1$ si es positivo.
Para $A=K$ esto se deduce de $\sum P=k$.
Si $A<K$, hay al menos $K$ rayos por $p$, porque cada uno corta a $L_0$ en a lo sumo un punto.
Entonces $z_1(P)\le n-A-K+1\le k$ y $z_2(P)<z_1(P)$ cuando es positivo.
Se cumple $u_s-u_{s+1}\in\{0,1\}$.
Sea $\xi\le1$ el número de unos puestos así.

A la derecha se fija una parte $v_s$.
Ponemos en orden decreciente amplio los valores $4,\ldots,t-1$ de cada $t\in S$.
A continuación ponemos en el mismo orden los de $Y$.
Se completa con treses, pues hay $D_3<k$ valores antes del relleno.
Sea $\tau=z_4(S)$ el largo del primer tramo.
La frontera derecha del espacio intermedio es $B_s=n-s-v_s$.
Se cumple $B_s-B_{s+1}\in\{0,1\}$ salvo en el posible salto en $s=\tau$, donde la diferencia puede ser mayor.
En particular $B_s$ nunca aumenta.

Tenemos $B_s\ge u_s$.
En efecto, $v_s\le k-s+3$ porque, dentro de su tramo, después de un valor de al menos cuatro aparecen todos los valores menores hasta cuatro.
Esto basta para $u_s\le K-3$.
Para $u_s=j\ge K-2$ se tiene $A\ge j+1$ y $s\le z_j(P)\le n-A-j$.
Si $A=K$ da $n-s\ge K+j$.
Si $A<K$ queda $A=K-1$ y $n-s\ge K-1+j$.
En ambos casos $v_s\le K-1$ prueba la afirmación.

Faltan exactamente
$$
                 r=D_2-k\quad\text{tríos},\qquad
                 \beta_1=D_1-D_2\quad\text{parejas}.
$$
En efecto, para $i\ge3$ ya están todas las partes pedidas.
El extremo derecho ha pagado $k$ en cada uno de los dos primeros niveles.
El balance por pares, Lema 1 de [D′](../../continuacion-2026-11-27/informe.md), se escribe
$$
 \sum_{s=1}^k(n-s)=2R_1+R_2+R_3+\cdots+E .
$$
Restando lo fijado queda
$$
       \sum_{s=1}^k(B_s-u_s)=3r+2\beta_1+E-\xi .                 \tag{1}
$$
La desigualdad importante para las parejas obligatorias es
$$
                       r<\beta_2\le\beta_1,                     \tag{2}
$$
pues $D_3<k$.

## 3. Corrimiento y tríos tardíos

Partimos del origen $l_s=u_s$ de los tríos.
Solo se corrige en caso de salto estricto $B_\tau-B_{\tau+1}\ge2$, con $1\le\tau<k$, si
$$
                      B_{\tau+1}-u_\tau\equiv1\pmod3.
$$
Tomamos el tramo constante de $u$ que termina en $\tau$, empezando tan atrás como sea posible.
Lo prolongamos después de $\tau$ mientras en cada paso $u$ disminuya uno.
Sumamos uno a $l_s$ en todos los pisos de este intervalo.
Llamamos $O$ al número de pisos así cambiados, cero si no hay corrección.

De nuevo $l_s-l_{s+1}\in\{0,1\}$.
Al entrar al intervalo se convierte un descenso en igualdad y al salir se convierte una igualdad en descenso, cuando existen dichos pasos.
Además $l_s\le B_s$.
Hasta $\tau$ esto vale por la constancia en el tramo y $B_\tau-B_{\tau+1}\ge2$, ya que $u_\tau-u_{\tau+1}\le1$.
Después, si hay paso corregido hasta $\tau+1$, se tiene $l_{\tau+1}=u_\tau$.
Como $B_{\tau+1}-u_\tau\ge-1$ y es uno módulo tres, es al menos uno.
En los demás pasos corregidos $B$ decrece a lo sumo uno y $l$ decrece uno.

La elección garantiza en el salto
$$
                     B_{\tau+1}\not\equiv l_\tau+1\pmod3.      \tag{3}
$$
El espacio de longitud $l_s-u_s$ se deja en unidades.
Escriba $L_s=B_s-l_s$.
En §4 probaremos
$$
              E\ge k+O+1,\qquad E+2\beta_1\ge2k+O+1.          \tag{4}
$$
Por (1) y la segunda cota se tiene $\sum_s\lfloor L_s/3\rfloor\ge r$, descontando a lo sumo dos unidades por piso.
Desde el piso $k$ hacia el primero ponemos tantos tríos como quepan hasta pagar $r$.
En cada piso van consecutivos desde $l_s$ hacia la derecha.

**Ventana.**
Antes de fusionar, con todas las unidades libres, los cortes internos son los enteros entre $u_s$ y $B_s$ salvo el cero.
La ventana vale por el descenso de $u$ de a lo sumo uno y la monotonía de $B$.
Una pareja de unidades hace desaparecer un solo corte.
Dos cortes consecutivos desaparecidos tienen que pertenecer al mismo trío porque se conservan los cortes entre bloques y en los bordes internos de la franja.
Un trío desde $x$ hasta $x+3$ quita los cortes $x+1,x+2$.
Solo puede dejar sin testigo el corte $x+1$ del piso siguiente.

Supongamos que ese piso existe.
Por el orden de llenado está completo de tríos salvo un resto de cero, una o dos unidades al final de la franja.
Se tiene $x+1>l_{s+1}$.
Además $x+1\ne B_{s+1}$.
En el salto esto se sigue de (3), y fuera de él $B_{s+1}\ge B_s-1\ge x+2$.
Si $x+1<B_{s+1}$, es congruente con $l_{s+1}+1$ o $l_{s+1}+2$ módulo tres.
Por tanto ya se quitó en otro trío o es el único corte interior del resto terminal de dos unidades.
En este último caso obligamos a formar allí una pareja.
Si $x+1>B_{s+1}$ no hay tal corte.
Por (2) las parejas obligatorias, a lo sumo una por trío, caben en el pedido.

El resto tras los tríos de cada piso es una sola corrida a la derecha.
Cualquier pareja obligatoria ocupa todo ese resto de dos unidades.
Por (1) y la primera cota de (4), la capacidad de parejas, incluso descontando una unidad por piso al dividir por dos, es al menos $\beta_1$.
Completamos con parejas disjuntas arbitrarias hasta esa cantidad y dejamos las unidades sobrantes.
La ventana sigue siendo válida.
Cada piso tiene al menos dos partes ya que $v_s\le K-1<n-s$.

## 4. Presupuesto del corrimiento

Usamos dos cuentas del Lema 1 de D′.
$$
              E\ge k+K-1,\qquad E\ge(K-1)(M-1)+1 .            \tag{5}
$$
La primera sale del rango de la matriz de incidencias y la segunda de las secantes entre dos rectas mayores.

Los pares de todas las secundarias suman $Kk+\binom k2$.
Las de $P$ aportan a lo sumo $(A-1)(n-A)/2\le(K-1)k/2$.
La última desigualdad equivale a $(K-A)(k+1-A)\ge0$, válida porque cuando $A<K$ cada rayo corta $L_0$ en a lo sumo un punto.
Para $2\le t\le M$ se tiene
$$
 \binom t2\le1+5\mathbf1_{t\ge3}+\frac{M+3}{2}(t-4)^+ .
$$
En $\mathcal D$ la suma de los últimos términos es a lo sumo $(M+3)(k-1)/2$ por $D_3<k$.
Así
$$
            12E\ge 2E+10\beta_1
            \ge k(k-3+K-M)+M+3\ge k(k-3)+M+3.              \tag{6}
$$

**Segunda cota de (4).**
Por (6), $5(E+2\beta_1)\ge3E+k(k-3)+M+3$.
Si $O=0$ usamos $E\ge13$ por (5), $K\ge5$ y $M\ge4$.
El lado derecho supera $10k$ pues $k^2-13k+46>0$.
Si $O>0$ necesariamente $M\ge6$, ya que el segundo tramo empieza en un valor de al menos cinco.
Entonces $E\ge26$ y el lado derecho supera $15k$ pues $k^2-18k+87>0$.
Con $O\le k$ e integridad esto prueba lo pedido.

**Primera cota de (4).**
Para $O=0$ vale por (5).
En adelante $O>0$ y por tanto $A\ge5$, pues $S$ tiene un rayo de al menos cinco.
Cada rayo de tamaño $t\ge5$ de $S$ ocupa al menos $t-1$ puntos fuera de $L_0$.
Como $t\le M$ y los rayos son disjuntos,
$$
                     \tau\le\frac{M-4}{M-1}k .
$$
Si $u_\tau=0$ el corrimiento dura a lo sumo $\tau$ pisos, y si vale uno dura a lo sumo dos.
Para $u_\tau=j\ge2$, la meseta mide a lo sumo el número de rayos de $P$ con tamaño mayor que $j$.
Después de $\tau$ hay a lo sumo $j$ descensos seguidos.
Así $O\le\tau+M-1$ y también
$$
 O\le\max\left(\tau,\ 2+\frac{k+K-5}{3},\
                   M-1+\frac{k+K-5}{M}\right).                \tag{7}
$$
En efecto, $\sum P=n-A\le k+K-5$ y el máximo de $j+(k+K-5)/(j+1)$ para $2\le j\le M-1$ se alcanza en un extremo por convexidad.

Supongamos que $E\le k+O\le2k$.
Por (6), $k\le26$.
Por (5), $6\le M\le8$.

- Si $M=8$, $O\le4k/7+7\le22$, luego $E\le48<50$.
- Si $M=7$, (5) da $K\le9$ y (7) da $O\le13$.
  Por $E\ge37$ queda $k\ge24$.
  Pero $12(k+13)<k(k-3)+10$ desde $k=24$, contra (6).
- Si $M=6$, (5) da $K\le11$ y (7) da $O\le12$.
  De $k(k-3)+9\le12(k+12)$ sale $k\le21$.
  Ahora $E\le33$ da $K\le7$ y (7) da $O\le10$.
  De $k(k-3)+9\le12(k+10)$ sale $k\le20$.
  Así $E\le30$ da $K=6$ y (7) da $O\le9$.
  De $k(k-3)+9\le12(k+9)$ sale $k\le19$.
  Por (7), $O\le8$, luego $E\ge26$ da $k\ge18$.

Para $M=K=6$ y $18\le k\le19$ afinamos (6).
Sean $p'$ las secundarias de $P$.
Si $A=6$ sus pares suman a lo sumo $6p'+3k/2$, pues $\binom t2\le6+3t/2$ para $2\le t\le6$ y $\sum P=k$.
Si $A=5$ sirve la misma cota, por $\binom t2\le6+4t/5$ hasta cinco y $4(k+1)/5\le3k/2$.
Las de $\mathcal D$ aportan a lo sumo $6(E-p')+9(k-1)/2$.
Comparar con $6k+\binom k2$ da
$$
                12E\ge k(k-1)+9>12(k+8)
$$
tanto para $18$ como para $19$.
La contradicción prueba (4).

## 5. Las dos paredes

El Lema 0 de Rayos da la serie de $Q$ por el balance de las partes.
Las escaleras de cada composición se anidan por la ventana y sus maximales tienen grado total $n-3$ contando el piso.
El resto sigue [Salto extremo, §5](SALTO_EXTREMO.md).
Se usan las torres mixtas del §10 de Rayos con umbrales dos en $P$ y cuatro en $S$.
En sus tramos altos coinciden con los extremos respectivos, que no fueron fusionados.
Allí toda esquina defectuosa sigue cubierta por la proyección.
En los tramos bajos basta la cota uno para el primer extremo y tres para el segundo.
Las longitudes formales $n-A,n-d$ son al menos $k$ y no superan $n-d$.
Si $d>0$ la segunda pared alcanza la arista de largo $n-d$.
Si $d=0$ se omiten las columnas vacías según [Dos bordes, §3](DOS_BORDES.md).
La dilatación por el peso común y el pegado de Cubo concluyen. $\square$

El método usa que el número de tríos restantes es menor que el de parejas.
Con $D_3\ge k$ pueden quedar partes de tamaño cuatro o mayor.
El argumento del único corte interior de un resto de dos ya no controla esas partes.

## 6. Control

[Programa](control_trios_tardios.py) y [registro](trios_tardios.log).
La verificación numérica de (6) y (7) deja dos cuádruplas $(K,M,k,E)$ que requieren la última cuenta, $(6,6,18,26)$ y $(6,6,19,27)$.
El segundo control recorre 16.840 perfiles numéricos muestreados con $d=0$, sin asegurar realizabilidad como geometrías.
Hubo 4.480 corrimientos y 9.221 perfiles con alguna pareja obligatoria.
Se verifican las composiciones resultantes, el histograma de partes y todas las ventanas.
La prueba no depende de los cálculos.
