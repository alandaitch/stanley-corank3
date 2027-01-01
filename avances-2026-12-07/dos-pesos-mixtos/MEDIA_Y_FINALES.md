# La media y los finales de los bloques en una franja de centros

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Dos cotas de masa y orden libre dentro de la franja

Use la partición en una base $Q$ no vacía y $r\ge2$ centros de
[Anfitriones en dos extremos](ANFITRIONES_EN_DOS_EXTREMOS.md), abreviado
AE. En la simplificación de rango tres ninguna recta contiene tres centros.
Los pesos son enteros positivos. Ordene los centros
$t_1,\ldots,t_r$ de pesos $w_1,\ldots,w_r$. Todos salvo el último
pesan entre $b$ y $b+\Delta$, para enteros $b>0,\Delta\ge0$.

En la fila $m$, $0\le m<r$, el centro $t_{m+1}$ reparte la base
$Q$ y los $m$ centros anteriores según las rectas que forman con él.
Cada centro anterior da un bloque con su peso y con la masa de los
puntos de $Q$ de la misma recta, cero si faltan. A esta masa adherida
la llamamos su aporte. Los demás bloques son ordinarios. Sean $A,K$
enteros positivos tales que

- cada bloque ordinario tenga masa a lo sumo $A$,
- la masa de $Q$ en cada recta por dos centros sea a lo sumo $K$.

El bloque de $Q$ en la recta por $t_{m+1},t_{m+2}$ se reserva en la
fila $m$ si existe. En la última fila se puede reservar un bloque
ordinario cualquiera de masa a lo sumo $K$. Sea $r_m$ la masa de la
reserva, cero cuando no se usa.

**Teorema candidato a mano dada la entrada de AE, §2.** Basta
$$
                         b\ge 2A+4\Delta+6K                         \tag{1}
$$
para que el vector $h$ del dual de la expansión sea una O-sucesión pura.
Se respeta el orden dado de los centros. En la última fila se obtiene
la reserva en un extremo. No hay cota sobre la masa total $D$ de $Q$.

La entrada en rango tres pide un ideal puro de la serie del dual de la
expansión de $Q$, con proyección en la escalera de la fila cero para
algún orden con la reserva en un extremo. En rango menor usamos el vacío.
Una fila de un solo bloque da la escalera vacía. La cuenta de series y
la inclusión siguen siendo válidas. Si el ideal anterior es no vacío
la inclusión obliga a tener algún corte propio en la fila que se agrega.

**Segunda entrada.** Si $Q$ tiene un solo peso, con cualquier geometría,
también basta (1). Aquí se admite reordenar los dos primeros centros
cuando $r\ge3$. La cota $A$ no cambia. En efecto, el grupo de la recta común
ya era ordinario en la fila cero, y los otros grupos de ambos centros
permanecen ordinarios en su fila. Este caso usa
[Tres colas](TRES_COLAS.md), asistido por cómputo. Para $r=2$ sirve
directamente ese resultado, sin afirmación adicional sobre el orden
ni la reserva final en la segunda entrada.

La construcción refina [Masa media por centro](MEDIA_POR_CENTRO.md)
y [Dos cotas de masa](TRUNCAR_FRANJAS.md), donde el umbral era
$2A+26(\Delta+K)$. En particular se conserva el coeficiente dos para
los bloques ordinarios, entre los que pueden entrar centros de franjas
anteriores. El control de los finales de los bloques permite que
el sentido de las desigualdades de redondeo sea distinto a cada lado
y que la discrepancia al **terminar** un bloque de centro sea pequeña
incluso si la media supera a todos los pesos de centros.

## 2. Filas iniciales

Escribimos
$$
 d=\Delta+K,\qquad U=b+d,\qquad p=d+K,\qquad
 S_m=D+\sum_{i=1}^m w_i,\qquad \tau_m=S_m-mU.
$$
Los bloques de centro miden entre $b$ y $U$. El parámetro $\tau_m$
disminuye en $U-w_m\in[K,d]$ en cada paso. La condición (1) es
$b\ge2A+4d+2K$.

Llamamos iniciales a las filas positivas con $\tau_m\ge p$. Trabajamos
desde dos bordes físicos, bajo y alto, que intercambian sus nombres en
cada paso. El primer bajo comienza en el extremo reservado de la fila
cero si existe. Se conserva cada centro anterior en su lado y orden
desde el borde. El nuevo $t_m$ se coloca primero desde el lado bajo,
sin ningún bloque delante. La reserva de la fila va primera en el lado
alto si la hay.

Contando las masas **totales** desde el borde de cada sector, pedimos las
siguientes posiciones para el bloque del centro número $j$, con $j$
empezando en uno.
$$
 \begin{array}{c|c}
 \text{inicio bajo }(j=1)&0\\
 \text{inicio bajo }(j\ge2)&[(j-1)U-A+1,(j-1)U]\\
 \text{final alto }(j\ge1)&[jU+p,jU+p+A-1]
 \end{array}                                                       \tag{2}
$$

Primero se llena el lado bajo. En cada posición tras el primer centro
se intercalan bloques ordinarios hasta que el inicio del centro alcance
la cota inferior. El final anterior no excede la nueva cota superior
porque el centro mide a lo sumo $U$. Cuando se requiere relleno, el último bloque
agregado hace sobrepasar la cota inferior en a lo sumo $A-1$.
En el alto se hace lo mismo midiendo ahora los finales e incluyendo
primero la reserva, de masa a lo sumo $K\le p$. Los ordinarios sobrantes se dejan en el medio.

Justifiquemos la disponibilidad. Si hay $l$ centros bajos y $h$ altos,
$S_m\ge(l+h)U+p$. Aun reservando $hU+p$ para el alto, queda al menos
$lU$ para el bajo. En efecto, tras descontar los bloques de centro del
alto y la reserva, la masa de los bloques restantes es al menos $lU$.
En cada posición baja se puede alcanzar la meta con los ordinarios que
queden, pues el centro actual y cada bajo posterior miden a lo sumo $U$.
El bajo gasta a lo sumo $lU$. Ahora la masa restante es al menos $hU+p$.
Al llenar el alto, descontados sus centros posteriores de masa a lo sumo
$U$ por centro, se alcanza siempre la cota **inferior** de (2), que es la
que se necesita. No se tiene que reservar $A-1$ de más para el redondeo.

Para pasar a una fila positiva con $W=w_m$, según AE, §2, un bloque
nuevo de inicio $z$ y final $f$ prohíbe los cortes viejos de $(z,f-W)$.
Se puede leer cada comparación desde cualquiera de los dos bordes.
Los ordinarios no prohíben cortes, y la zona del centro bajo inicial
está cubierta por la reserva anterior.

Para cada otro centro leamos desde su propio borde. Al pasar de bajo a
alto conserva $j$ y su final avanza entre $p$ y
$p+2A-2+d\le b$. Al pasar de alto a bajo gana un lugar y su
final avanza entre $U-p-2A+2-d$ y $U-p$. El primer valor es al menos
$K$ por (1) y el segundo no supera $b$. En ambos casos el avance es al
menos $K$ y a lo sumo $W$. Puesto que su aporte varía a lo sumo en $K$,
el inicio no retrocede. La zona, si no es vacía, está dentro del bloque
viejo de ese centro.

## 3. La última fila inicial

Para $m\ge1$ usamos
$$
 x_m=\frac{S_m-r_m}{m}\ge b,\qquad R=3d+K+A .
$$
Si hay una fila positiva posterior a las iniciales y la última inicial
tiene índice $m\ge1$, leemos esta última desde el lado alto.
Afirmamos que todo corte $t$ distinto del origen, después de $k$ centros,
cumple
$$
              r_m+kx_m\le t\le r_m+kx_m+R.                         \tag{3}
$$
Incluimos el corte total. Tenemos $p\le\tau_m<p+d$ y
$x_m=U+(\tau_m-r_m)/m$.

Sean $h=\lfloor m/2\rfloor$ y $l=m-h$ las cantidades alta y baja.
Para $1\le k\le h$ el final del último centro alto contado es al
menos $kU+p$. Esto da la cota inferior, pues
$$
 r_m+(k/m)(\tau_m-r_m)\le(r_m+\tau_m)/2\le p.
$$
Para $k=0$ basta la reserva. Si $k<h$ el comienzo del siguiente bloque
de centro es a lo sumo $kU+d+p+A-1$, por lo que también tenemos
la cota superior.

Para $k\ge h$ se han contado $m-k$ centros desde el lado bajo hasta
ese mismo corte en la lectura inversa. Si $k>h$, el inicio del próximo
centro bajo queda a lo sumo en $(m-k)U$ por (2), de modo que
$S_m-t\le(m-k)U$. Esto demuestra el límite inferior de (3).
Para $m-k\ge1$ el final del último bajo contado es al menos
$(m-k)U-d-A+1$ y por eso
$$
 t-r_m-kx_m\le \tau_m+d+A-1\le R .
$$
Con $m-k=0$ basta el corte total. Esto prueba (3).

## 4. Filas posteriores

En la primera fila posterior se usa la orientación contraria a la última
inicial y luego se invierte la lectura en cada paso. Si no hubo filas
positivas iniciales, en la fila uno se termina en el borde reservado de
la fila cero. Nuevamente se pone primero la reserva de la fila si la hay.

Queremos (3) en la orientación elegida. Si $m=1$, basta poner todos
los ordinarios y terminar con el bloque del único centro. La reserva
de la fila cero protege su zona y $D<d+p$ da (3).

Sea ahora $m\ge2$ y escriba $x=x_{m-1}$. Ponga
$$
             z=\max\left(x_m,\ x-\frac{r_m}{m-1}\right).
$$
Si $z>x_m$, reserve el bloque de centro entrante, de masa
$\omega=W+r_{m-1}$, para el final de la palabra. En otro caso no
aparte ese bloque. En ambos casos se tiene
$$
 m(x_m-x)=\omega-r_m-x,\qquad
 (m-1)(z-x_m)=(x_m-\omega)_+.                                   \tag{4}
$$

En los bloques por ordenar, excluida la reserva inicial y el eventual
bloque final, reste $z$ a la masa de cada bloque de centro.
La suma restante es cero en ambos casos por (4).
Estos valores ajustados pertenecen a
$$
                   [-(z-b),\ \max(A,U-z)] .
$$
Como en Masa media por centro, ordénelos con sumas parciales $e$ en
$[0,z-b+\max(A,U-z)]$. Basta tomar un valor no negativo cuando
$e<z-b$ y un valor no positivo en otro caso, continuando
monótonamente si se agota uno de los signos.

Se recuperan las masas reales. Todo corte intermedio tiene
$t=r_m+kz+e$ y por tanto satisface el límite inferior de (3).
Cuando el corte va inmediatamente después de un centro, el valor
ajustado del último bloque fue a lo sumo $U-z$. En ese caso
$$
             e\le z-b+\max(A,U-z)+\min(0,U-z)\le d+A.             \tag{5}
$$
Si hay bloque final reservado también sirve (5) al terminarlo para la
cota superior $t\le r_m+kz+d+A$, pues $t=S_m$ y $x_m\le z$.

Para el límite superior general de (3) se usa
$$
 0\le x_m-b<d+p/m,
$$
por $\tau_m<p$. Si $z=x_m$ basta que
$e\le\max(x_m-b+A,d)\le R$. Si se apartó el último bloque y
$k\le m-2$, se tiene
$$
 \begin{aligned}
 t-r_m-kx_m
 &\le \max(z-b+A,d)+(m-2)(z-x_m)\\
 &\le \max(2(x_m-b)+A,\ d+x_m-b)\le R.
 \end{aligned}
$$
La segunda desigualdad usa (4) y $\omega\ge b$, y la última $m\ge2$.
Para $k=m-1$ y ese bloque apartado, el mayor corte es el inmediatamente
anterior al reservado, con $e=0$, y (4) basta. El total es el extremo
inferior de (3). Así (3) se conserva.

## 5. Ventanas entre las dos lecturas

Considere un bloque de centro de la nueva palabra tras $k$ centros.
Su inicio $u$ cumple
$$
 u\ge r_m+kz\ge kx.
$$
Para el final $f$, por (5),
$$
 f-W-kx\le d+A + r_m+x-W+(k+1)(z-x).
$$
Si $z\ge x$, se tiene $z=x_m$ y los términos tras $d+A$ suman
a lo sumo $r_{m-1}$ por (4) y $k+1\le m$.
Si $z<x$, suman a lo sumo $K+x-b$.
Así en ambos casos
$$
                    f-W-kx\le d+A+K+x-b\le x-R,
$$
por (1).

En la lectura actual se ve la palabra antigua al revés.
La propiedad (3) de la fila anterior significa que, salvo el corte total,
cada corte viejo tras $j$ centros está en $[jx-R,jx]$.
Para $j\le k$ queda antes de $u$ o coincide con él, y para $j>k$ queda
a partir de $f-W$. El total viejo nunca está en la zona pues $f\le S_m$.
Esto completa la construcción con la entrada dada y demuestra (1).

## 6. Primeras dos inserciones con base de peso común

Queda el caso de base de peso común y rango tres, con $r\ge3$.
Use AE, §5, para iniciar con dos centros de pesos $a=w_1$ y $a'=w_2$
en el orden indicado allí. Ponga $h_i$ igual al aporte del centro $i$
en la fila dos. Antes de agregar la escalera de esta fila basta cubrir
los puntos
$$
             X<a+D-h_2,\quad Z<D,\quad X+Z\le a+D-2 .
$$
Con masa $M=D+a+a'$ necesitamos un corte en $[X+1,M-Z-1]$.
Basta que en la fila dos los dos bloques de centro primero y último
entre ellos cumplan las condiciones siguientes.

- El primero termina a más tardar en $a+a'$.
- El último empieza a partir de $a+D-h_2$.

En efecto el intervalo contiene al menos $a'+1$ enteros y no puede
estar estrictamente dentro de un ordinario. Sus extremos impiden que
quede estrictamente dentro de cualquiera de los bloques indicados.

Si la fila dos es inicial, (2) con el alto a la izquierda da primero
el bloque de $a$, con final a lo sumo $U+p+A-1\le a+a'$ por (1).
El último bloque, de peso $a'+h_2$, está en el extremo derecho como se
requiere. El enlace y los pasos posteriores no cambian.

Si no es inicial, entonces $D<p+2d\le b$. Escriba todos los ordinarios
primero, con la reserva en el extremo. Escriba luego los dos bloques de
centro en orden no creciente de sus masas reales. El primero termina
a más tardar en $M-b\le a+a'$. El último empieza a partir de
$M-(a'+h_2)=a+D-h_2$, porque mide a lo sumo $a'+h_2$.
La propiedad (3) vale en este orden. En efecto, hasta el primer centro
las sumas positivas están entre $r_2$ y $D\le R$. Tras el primer centro
el corte es al menos $r_2+x_2$ pues el segundo bloque pesa a lo sumo
$x_2$, y el exceso es a lo sumo $x_2-b\le R$. Se sigue con la lectura
opuesta en la próxima fila. Esto prueba la segunda entrada. $\square$

## 7. Franjas sucesivas

Como en Dos cotas de masa, se puede insertar una franja tras otra,
admitiendo arbitrariamente muchas franjas. Para formular una condición
sencilla use $L$ como máximo de todos los grupos de $Q$ por cualquier
centro y $K$ como cota de las masas de $Q$ en rectas por dos centros.
Parta todos los centros salvo el último en listas consecutivas no vacías,
de pesos en $[b_j,b_j+\Delta_j]$. Sea $M_j$ el peso máximo entre los
centros de las listas anteriores, cero si no los hay. Basta
$$
                    b_j\ge2(L+M_j)+4\Delta_j+6K.
$$
Se requiere la entrada original para la primera lista. Con la segunda
entrada basta tener por lo menos dos centros en esa primera lista.

En efecto, a cada lista se le agrega como último libre el primer centro
de la siguiente o, al final, el último original. La palabra de ese
último libre queda como palabra de entrada para el paso posterior.
Se pide en ella la reserva indicada por los dos primeros centros del
paso posterior. Es ordinaria y solo contiene puntos de $Q$ por la
ausencia de tres centros colineales. El ideal previo a incorporar el
libre es la pieza que admite esa palabra de entrada y el libre se
incorpora una sola vez. Los centros ya incorporados pasan a la base.
Cada grupo de la base ampliada en una fila nueva tiene a lo sumo uno
de esos centros y los aportes a un bloque de centro no tienen ninguno.
Así $A=L+M_j$ y $K$ son cotas válidas.

## 8. Control

El [programa](control_media_y_finales.py) genera 4000 sistemas de filas
con orden de pesos libre. No se exige que las particiones de grupos
ordinarios en filas distintas se realicen en una geometría común.
Se comprueban (3), las ventanas, ambos casos de (4) y la entrada
por la sección del §6, con aritmética racional. El
[registro](media_y_finales.log) contiene 943 272 ventanas y
439 368 puntos de la sección. Se reproduce con

~~~sh
python3 control_media_y_finales.py | diff - media_y_finales.log
~~~
