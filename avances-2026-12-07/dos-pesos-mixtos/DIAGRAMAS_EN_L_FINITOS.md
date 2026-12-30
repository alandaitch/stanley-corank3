# Diagramas en L dentro de cuadrados finitos

30 de diciembre de 2026. Prueba candidata a mano.
No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Usamos edades hacia arriba o a la derecha y llamamos admisibles
a las marcaciones de [Dos marcas](DOS_MARCAS_POR_BLOQUE.md), DMB.
Se fijan enteros $a\ge2$ y $D\ge 2a-1$. Se exige edad máxima a
lo sumo $D$ y que los triángulos iniciales de radio $a-1$ de las
marcas estén dentro de la pieza y sean disjuntos.

Consideremos los histogramas de
[Períodos con triples](PERIODOS_CON_TRIPLES.md), §2,
$$
 H=\frac{1-z^p-z^q-z^r+z^s+z^t}{(1-z)^2},\qquad
 p+q+r=s+t,\qquad
 a\le p,q,r<\min(s,t),\qquad s,t\le D+2 .
$$
Sea también $R=[b][c]$ con $b,c\ge a$, $b+c\le D+2$, donde
$[b]=1+z+\cdots+z^{b-1}$.

**Lema TDRL1.** Para todo lado $P$ suficientemente grande hay
una marcación admisible en el cuadrado de lado $P$ con histograma
$$
                    n^2 H + m R + O(P),                            \tag{1}
$$
donde $n$ crece en proporción a $P$, $m\ge0$ y el error se mide
coeficiente a coeficiente. Las constantes pueden depender de
todos los datos fijos.

En particular, si un funcional $w$ es no positivo sobre todos
los histogramas de cuadrados admisibles y $w(R)=0$, entonces
$w(H)\le0$. Lo mismo vale si el funcional solo es no positivo
en todos los límites de esos histogramas divididos por $P^2$
cuando $P\to\infty$. Basta dividir (1) por $P^2$ y tomar una
subsucesión. Esta observación permite dejar una parte grande
del cuadrado para el relleno con $R$.

## 2. Relleno de franjas

Con el paso adicional de edad sobre $2a-2$ se obtiene una
versión de DMB1 con un lado corto. Todo rectángulo de ancho
$g\ge a$ admite una marcación admisible si su alto es al menos
una constante $C(a)$. En efecto, dividamos $g$ en enteros de
$a$ a $2a-1$. Para un ancho $a$ se apilan bloques de alturas
$a,a+1$ con una marca. Para un ancho $a+u$ con $1\le u<a$ se
pueden apilar bloques de alturas consecutivas $2a-u,2a+1-u$.
Desde cero se marca $(a-1,a-1)$ y la esquina superior derecha.
Los triángulos están dentro y separados, pues la distancia entre
las marcas ordenadas es $a$ o $a+1$. Fuera del cuadrado inicial
de lado $a$ quedan dos franjas con suma de lados a lo sumo
$2a+1$, dirigidas a la segunda marca como en DMB1.
Las dos alturas consecutivas permiten toda altura suficientemente
grande.

Usaremos regiones de ancho y alto $O(P)$, formadas por columnas
con una base común y con alturas al menos $C(a)$. Los anchos
son un mismo entero fijo $g\ge a$, salvo a lo sumo una columna
de extremo de ancho acotado al menos $a$. La diferencia entre
alturas sucesivas es acotada. Se permiten las rotaciones y las
reflexiones de estas regiones. La división es geométrica y las
marcas se orientan después según los pasos requeridos.

Podemos cubrir la región con el patrón regular de $R$ salvo en
$O(P)$ celdas, manteniendo la admisibilidad. En efecto se agrupan
las columnas ordinarias de $b$ en $b$, de modo que cada grupo
tenga ancho múltiplo de $b$. En cada grupo se separa, a partir
de la base, la mayor altura múltiplo de $c$ que deje al menos
$C(a)$ en cada columna. Esta parte se llena con la cuadrícula
rectangular de $R$ en la misma fase para todos los grupos.
A cada resto de columna se aplica el párrafo anterior. El resto
tiene altura acotada. También se usa ese párrafo en las columnas
sobrantes, que son un número acotado. Si se intercambian los
ejes se intercambian los papeles de $b,c$.

El histograma de la región es el de las copias de $R$ más
$O(P)$, aun después de unirla con otras piezas admisibles.
En efecto, salvo en un entorno de radio $D$ de las excepciones
y del perímetro, la cuadrícula es regular sin cambio de fase,
por lo que la edad es la de su rectángulo. El perímetro es
$O(P)$ por la cota sobre los saltos.

## 3. El contorno de las copias de la L

Invirtamos ambos ejes para trabajar en coordenadas de
desplazamiento, con pasos hacia abajo y a la izquierda.
Sean
$$
   u=t-r,\quad v=s-p,\quad \alpha=p-u,\quad \beta=r-v.
$$
Los cuatro enteros son positivos y $u+v=q$. Escribamos
$$
 L=\{(x,y):0\le x<p,\ 0\le y<r,\ x<u\ \text{o}\ y<v\}
$$
con coordenadas enteras. En cada copia se marca el origen.
Su triángulo inicial está dentro pues $p,q,r\ge a$. El
histograma interno es $H$, contando por la suma de coordenadas,
y la edad máxima es $\max(s,t)-2$. Tomemos las copias con origen
$$
           i(p,-\beta)+j(-\alpha,r),\qquad 0\le i,j<n .
$$
Por Períodos con triples, §2, están disjuntas y cada celda usa
un destino de distancia mínima incluso en la retícula completa.
Por tanto las edades internas no cambian al juntarlas.

Pongamos $x_*=-(n-1)\alpha$, $y_*=-(n-1)\beta$.
Encerramos todo en un cuadrado
$[X_-,X_+)\times[Y_-,Y_+)$ de lado $P$ con margen suficiente
respecto de la caja $[x_*,np)\times[y_*,nr)$. Por ejemplo, usemos
$n=\lfloor P/(10(p+r))\rfloor$, borde izquierdo $x_*-C'$
y borde inferior $y_*-C'$, para una constante $C'$ mayor que
$C(a)+a$. Todos los intervalos se entienden semiabiertos.

El complemento de las $n^2$ copias se divide como sigue, con
todas las regiones restringidas al cuadrado.

* Dos esquinas rectangulares, $x<0,\ y<0$ y $x\ge nu,\ y\ge nv$.
* En la parte inferior, para $0\le i<n$, columnas
  $ip\le x<(i+1)p$, hasta $y<-i\beta$.
  En la parte izquierda, para $0\le j<n$, filas
  $jr\le y<(j+1)r$, hasta $x<-j\alpha$.
* En la parte superior, primero $x<u+x_*,\ y\ge nr$.
  Para $1\le i<n$ se toman columnas de ancho $p$ que empiezan
  en $x=x_*+u+(i-1)p$ y cubren desde $y=nr-i\beta$ hacia arriba.
  La última termina en $nu$.
* En la parte derecha, primero $y<v+y_*,\ x\ge np$.
  Para $1\le j<n$ se toman filas de alto $r$ que empiezan
  en $y=y_*+v+(j-1)r$ y cubren desde $x=np-j\alpha$ hacia la
  derecha. La última termina en $nv$.

Para verificar la partición basta contar las aristas horizontales
con signo, tomando positivas las bases y negativas las tapas.
Si las interiores se cancelan y queda el contorno horizontal
del cuadrado, la multiplicidad es uno en cada celda, sumando
en cada columna desde abajo.
La base de la copia $(i,j)$ tiene ancho $p$. Para $j>0$ su
parte derecha de ancho $u$ cancela la tapa alta de $(i,j-1)$.
Si además $i>0$, su parte izquierda de ancho $\alpha$ cancela
la tapa baja de $(i-1,j-1)$. Quedan las bases enteras con $j=0$
y los tramos de ancho $\alpha$ con $i=0,\ j>0$. Son los cortes
de la parte inferior y los saltos de la parte izquierda.
Del otro lado quedan las dos tapas de cada copia con $j=n-1$
y la tapa baja para $i=n-1,\ j<n-1$. En la fila $j=n-1$ la
tapa baja de una copia y la alta de la siguiente se concatenan
en longitud $p$, dando las columnas superiores de la lista.
En los extremos quedan la tapa de ancho $u$ a altura $nr$ y
las tapas de ancho $\alpha$ de los escalones derechos. Las dos
esquinas completan las uniones con los bordes exteriores.
Esto verifica las cancelaciones.

## 4. Conclusión

Las cuatro regiones escalonadas cumplen las condiciones del §2.
En la superior el ancho inicial es $C'+u$, en la derecha la
altura inicial es $C'+v$. Las dos esquinas también se cubren por
la misma regla, dividiéndolas en columnas de ancho $b$ y sumando
un posible resto a la primera. La cota inferior de altura se
cumple por el margen elegido. El perímetro total de estas seis
regiones es $O(P)$. Al unirlas a la familia de diagramas solo
pueden cambiar edades de esa familia a distancia a lo sumo $D$
del contorno, por lo que se obtiene (1). Los triángulos iniciales
de todas las marcas se mantienen en sus piezas. Volviendo a los
ejes originales concluimos la prueba.

## 5. Control

[Programa](control_diagramas_en_l_finitos.py) y
[registro](diagramas_en_l_finitos.log). Se comprueban las dos
alturas para el ancho fijo, la partición del cuadrado y las edades
en la unión de diagramas para parámetros pequeños. La prueba
de TDRL1 es a mano.
