# Períodos de los valores de intercambio sin coprimalidad

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata a mano. No hay prueba general.
Ningún humano revisó este texto.

## 1. Enunciado

Tomemos $c\ge2$, $p=c+1$ y $p<b\le t$.
Trabajamos con los ciclos de [Dos mínimos](DOS_MINIMOS.md), DMPX, §2,
para los tres anchos $b,p,t$ en cualquier orden.
Pongamos
$$
          k=t-c,\qquad d=\gcd(t,c)=\gcd(k,c).
$$

Las fases de las tres columnas se toman en $\mathbb Z/c$.
Escribimos $\bar r$ para el representante de cero a $c-1$.
Sea $w$ un funcional no positivo sobre los cambios de histograma
con separación $c$ y edad máxima a lo sumo $c+t-2$.
Sea $[i]=1+\cdots+z^{i-1}$ y $[0]=0$.
Pongamos
$$
 U_r=[\bar r]-(\bar r/c)[c],\qquad F_{LY}(r)=w\big(([Y]-[L])U_r\big).
$$
Estos valores no cambian al restar un múltiplo del área.
Abreviamos
$$
          f=F_{bp},\qquad g=F_{pt},\qquad h=F_{bt}=f+g .
$$

**Lema candidato PTFX1.** Las tres funciones $f,g,h$ tienen período $d$.
Se incluye el caso $d=c$, donde la afirmación es automática.

Por DMPX, §2, los errores de un ciclo que recupera las fases
tienen valor total no positivo. Se admiten fases iniciales arbitrarias.
En una pareja terminal $L,Y$ repetir un intercambio de alturas, IAL,
da $F_{LY}(r)+F_{LY}(-r)\le0$. Con el orden opuesto se invierte el signo.
Así todas las funciones son impares.
Cada paso de alturas o de etiquetas, IFC, es una involución de fases.
Su regreso, si se permite, tiene valor opuesto.
Todo circuito reversible tiene por tanto valor cero.

## 2. Dos traslaciones

Usemos el orden $b,p,t$. Para fases $(A,B,C)$ pongamos
$$
             r=A-B-1,\qquad y=C-B,\qquad
             H(u)=c-\overline{-u}.
$$
La función $H$ toma representantes de uno a $c$.

En la primera pareja se permite enviar el monto $v$ si
$$
                       H(y)\ge\bar v-k.                            \tag{1}
$$
En efecto, para $\bar v>0$ la cota de DMPX, (1), pide
$t+H(y)\ge p+\overline{v-p}=c+\bar v$. El monto cero es la identidad.

Sea $P$ la operación IFC seguida de IAL en esa pareja.
Los montos son $r,1-r$. La operación resta uno a $A$, suma uno a $B$
y deja $C$ fijo. Su valor es
$$
                  f(r)+f(1-r)=\Delta f(r),\qquad
                  \Delta f(r)=f(r)-f(r-1).
$$

**Contacto.** Para $P$ y su regreso bastan las cuatro desigualdades
$$
 \begin{aligned}
 H(y)&\ge\bar r-k, & H(y-r)&\ge\overline{-r}-k,\\
 H(y-r)&\ge\overline{1-r}-k, & H(y-1)&\ge\overline{r-1}-k.
 \end{aligned}
$$
En efecto $y$ pasa sucesivamente a $y-r$ y a $y-1$.
Se cumplen en cualquiera de estos dos casos, leídos módulo $c$.
$$
 \begin{array}{ll}
 {\rm I}.& y=r-e,\quad 0\le e\le k,\\
 {\rm II}.& y=-e,\quad 0\le e< k .
 \end{array}
$$
Usamos $H(u-e)\ge H(u)-e\ge\bar u-e$ para todo $e\ge0$.
En I, la altura intermedia es al menos $c-e$.
Las otras dos cumplen la cota por la misma regla.
En II, las alturas de ambos extremos son al menos $c-k$.
Para la intermedia usamos $y-r=-r-e=1-r-(e+1)$.

En la pareja terminal, IFC seguida de IAL resta $k$ a $B$ y suma $k$ a $C$.
Los montos son $-y-k$ e $y+2k$.
Denote esta traslación por $Q_k$, de valor
$$
                         K_k(y)=g(y+2k)-g(y+k).
$$
Repeticiones de $Q_k$ permiten cualquier traslación $Q_l$ con $d\mid l$,
restando $l$ a $B$ y sumándoselo a $C$. Fijemos una cantidad de
repeticiones para cada $l$, tomando una para $k$.
Su valor $K_l(y)$ depende solo de $y$. Siempre es reversible.

## 3. Comparar los dos órdenes

$P$ y $Q_l$ conmutan sobre las fases. El paso $P$ reduce $y$ en uno.
El paso $Q_l$ lleva $(r,y)$ a $(r+l,y+2l)$.
Cuando ambos usos de $P$ son reversibles, comparemos los dos órdenes
regresando por el opuesto. El circuito tiene valor cero, luego
$$
              \Delta f(r)-\Delta f(r+l)=\Delta K_l(y).              \tag{2}
$$
Podemos elegir libremente $r,y$ al inicio.

Para $l=k$ tomemos $y=r-k$. En ambas aplicaciones vale I, con
$e=k$ y $e=0$ respectivamente. Así
$$
      \Delta f(r)-\Delta f(r+k)=\Delta g(r+k)-\Delta g(r).
$$
Por tanto $\Delta h$ tiene período $k$.
La diferencia $h(r+k)-h(r)$ es constante, de suma cíclica cero.
Luego $h$ tiene período $k$ y también $d$.

Si $d<k$, usamos ahora $l=d$ con $y=r-d$ y con $y=r-d-1$.
En el segundo recorrido los parámetros de I son $d+1$ y uno,
también permitidos. La fórmula (2) da
$\Delta K_d(r-d)=\Delta K_d(r-d-1)$ para todo $r$.
Así $\Delta K_d=0$ por suma cíclica y $\Delta f$ tiene período $d$.
Como antes lo tiene $f$, y entonces también $g=h-f$.

## 4. Cuando $k$ divide a $c$

Falta $k=d<c$, así que $2\le k\le c/2$.
Ya sabemos que $h$ tiene período $k$.
Pongamos
$$
                   J(r)=\Delta f(r)-\Delta f(r+k).
$$
Para $2\le r\le k$ tomemos $l=k$ e $y=r-k-1$.
En el primer uso de $P$ vale II porque $1-k\le y\le-1$.
En el segundo vale I con $e=1$.
Por (2) obtenemos $J(r)=\Delta K_k(r-k-1)=J(r-1)$,
usando la comparación anterior para $r-1$.
En consecuencia
$$
                           J(1)=\cdots=J(k).                       \tag{3}
$$

Para $k\le r\le c-2k$ consideremos dos circuitos de alturas como en
[Dos anchos consecutivos](DOS_ANCHOS_CONSECUTIVOS_DE_LA_RESERVA.md), §4.
Con anchos $L,Y,t$ partimos de fases $(r+k,k,0)$.
Alternamos IAL en la primera y la segunda pareja, tres veces cada una.
Se permutan las fases y regresamos al inicio.
Los montos son $r,r+k,k,-r,-r-k,-k$.

En los pasos de la primera pareja las primeras alturas positivas
de la tercera columna son $c-k,r+k,c-r$.
Los montos respectivos tienen representantes $r,k,c-r-k$.
Para $Y=p$ o $Y=b$ todos estos representantes $v$ satisfacen
$Y-c\le k\le v<c$.
Por eso $Y+\overline{v-Y}=c+v$.
Cada altura indicada es al menos $v$. Se cumple el contacto de DMPX.

Escriba $D(u)=u(r)+u(k)-u(r+k)$.
El circuito tiene valor $D(F_{LY}-F_{Yt})$ por imparidad.
Con los órdenes $b,p,t$ y $p,b,t$ resulta
$$
                    D(2f-h)\le0,\qquad D(-f-h)\le0 .
$$
Como $D(h)=0$, se sigue $D(f)=0$.
En particular los múltiplos de $k$ hasta $c-k$ dan
$f(c-k)=(c/k-1)f(k)$, también si $c=2k$.
Si $c=2k$, directamente $f(k)=-f(k)$ sin usar los circuitos.
Por imparidad $f(k)=0$. Tenemos $f(2k)=0$, incluso cuando $2k=c$.

Ahora $\sum_{r=1}^k J(r)=2f(k)-f(2k)=0$.
Por (3) todos esos valores se anulan.
Sumando diferencias obtenemos $f(r+k)=f(r)$ para $0\le r\le k$.
Para $k\le r\le c-2k$ ya se obtuvo de $D(f)=0$.
La imparidad refleja los primeros índices en $c-2k\le r\le c-k$.
Para $c-k<r<c$ escribimos $r=c-k+j$ con $0<j<k$.
Desde $j$ ya podemos iterar la igualdad hasta $c-k+j$.
Esto da también $f(r)=f(j)=f(r+k)$.
Concluimos que $f$ y $g=h-f$ tienen período $k=d$. $\square$

El argumento da períodos de funciones de valoración.
Por sí solo no establece el cono completo para los tres anchos.

## 5. Control auxiliar

El [programa](control_periodo_de_las_fases.py) comprueba los montos,
los contactos exigidos y las fases finales de los dos órdenes.
Recorre $2\le c\le37$, $c+2\le t\le3c$ y todos los residuos iniciales $r$.
En los circuitos del §4 ensaya cada ancho intermedio desde $c+1$ hasta $t$.
El [registro](periodo_de_las_fases.log) se reproduce con Python 3.12
y aserciones activas.

~~~sh
python3 -B control_periodo_de_las_fases.py | diff - periodo_de_las_fases.log
~~~
