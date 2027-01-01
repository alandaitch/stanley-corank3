# La cara cuadrada en piezas finitas

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

En el plano entero damos pasos a la derecha o hacia arriba.
La edad es la distancia mínima a una marca. Para un tablero
rectangular y un entero $a\ge2$ llamamos admisible a una marcación
si las edades son a lo sumo $D=2a-2$ y los triángulos
$$
            m-\{(i,j):i,j\ge0,\ i+j<a\}
$$
de las marcas $m$ son disjuntos y están contenidos en el tablero.
Su histograma $q$ cumple los empates
$q_j=(j+1)q_0$ para $0\le j<a$.
En efecto, al contar celdas a esas distancias cada marca aporta
un triángulo completo sin pérdidas ni repeticiones. Al juntar
piezas admisibles se mantiene la admisibilidad, aunque algunas
edades pueden disminuir.

Escribamos $q(z)=\sum q_jz^j$ y $[a]=1+z+\cdots+z^{a-1}$.
La marcación regular pone una marca en la esquina superior
derecha de cada cuadrado de lado $a$ de una cuadrícula.
Por cuadrado aporta $R=[a]^2$.

**Teorema candidato a mano.** Para cualquier $a\ge2$ y cualquier
espesor fijo existe un entero $P$ múltiplo de $a$ y una lista
finita de marcaciones admisibles de un cuadrado de lado $P$.
Todas coinciden con la regular cerca del borde, en un marco
de al menos ese espesor. El vector $R/a^2$ está en el interior
de la envolvente convexa de sus histogramas divididos por $P^2$,
relativamente al espacio afín
$$
 \left\{q\in\mathbb R^{D+1}:q(1)=1,\qquad
       q_j=(j+1)q_0\quad(0\le j<a)\right\}.
$$

Usamos [Dos marcas por bloque](DOS_MARCAS_POR_BLOQUE.md), DMB,
y [Períodos generales](PERIODOS_GENERALES.md), PG.
La conclusión da holgura real en la cara de los empates.
La cuestión aritmética de los cambios unitarios es distinta.

## 2. Tres direcciones por parámetro

Para $1\le u\le a/2$ entero consideremos los polinomios
$$
 \begin{aligned}
  S_u&=2R+z^a[u][a-u],\\
  Q_u&=4R-z^a[u]^2,\\
  V_u&=R-z^{2a-2u}[u]^2 .
 \end{aligned}                                                     \tag{1}
$$
Mostraremos que se pueden aproximar, después de normalizar por
área, con piezas cuadradas como las del teorema. Para $V_u$ se
permitirá una mezcla fija con $R$ con peso positivo en $V_u$.

Veamos por qué alcanzan. Sea un funcional lineal nulo en $R$ y
no positivo en las tres familias. Escribamos $w_j$ para su
coeficiente en la posición $a+j$, $0\le j\le a-2$. Pongamos
$$
 F(i)=\sum_{j=0}^{i-2}(i-1-j)w_j,\qquad
 G(i)=F(i)-iF(a)/a\qquad(0\le i\le a).
$$
Así $G(0)=G(a)=0$. El valor del funcional en
$z^{a+d}[p][q]$, con $p+q+d\le a$ y $d\ge0$, es
$$
             G(d+p+q)-G(d+p)-G(d+q)+G(d).
$$
Basta desarrollar el producto con denominador $(1-z)^2$.
El término lineal se cancela. Por las tres familias se tiene
$$
 G(u)+G(a-u)\ge0,\qquad G(2u)\ge2G(u),\qquad
 G(a-2u)\ge2G(a-u).
$$
Las dos últimas desigualdades dan
$G(2i\bmod a)\ge2G(i)$ para cada residuo $i$.
Como los valores son acotados, iterando se obtiene $G\le0$.
La primera obliga entonces a $G=0$, de donde $w_j=0$ para todo
$j$ por segundas diferencias. El funcional ya se anula en el
espacio de los empates porque se anula en $R$.

Por separación esto da interioridad para la lista de (1)
normalizada por áreas. En efecto, un funcional de soporte en
$R/a^2$ se ajusta a valor cero restando un múltiplo del área.
La misma prueba sirve con las mezclas indicadas para $V_u$.
El resultado persiste para aproximaciones suficientemente
buenas dentro del mismo espacio afín. De lo contrario una
subsucesión de funcionales separadores o de soporte de norma uno
sobre el espacio de direcciones daría en el límite un funcional
no nulo prohibido por el argumento anterior.

## 3. Del rectángulo al cuadrado

Usaremos rectángulos admisibles con ambos lados tendiendo a
infinito. Si la normalización de su histograma se acerca a un
vector dado, también lo hace una cuadrícula de copias de ese
rectángulo. La variación en cualquier coordenada normalizada
es a lo sumo la fracción de celdas a distancia $D$ o menor del
borde de las copias. En las demás, toda marca alcanzable en
$D$ pasos está en la propia copia. Esta fracción tiende a cero
uniformemente en la cantidad de copias.

Tomadas aproximaciones para toda la lista del §2, se elige un
lado común grande múltiplo de todas las dimensiones y de $a$.
Se cubre ese cuadrado con copias del rectángulo respectivo.
Por fuera se agrega un marco regular de ancho fijo múltiplo de
$a$ tan grande como se pida. El área relativa del marco y la
de las celdas próximas al contacto tienden a cero al aumentar
el lado común. Por tanto basta construir las aproximaciones en
rectángulos.

Para $S_u$ se toman los bloques de DMB, §2, de lados $a+u$ y
$2a-u$. Usamos coordenadas desde uno. Las marcas son $(a,a)$
y la esquina superior derecha. Las copias en cuadrícula dan
exactamente el histograma indicado por bloque. Una marca
alcanzable de otro bloque tiene suma de coordenadas locales al
menos $2a+\min(a+u,2a-u)$, mayor o igual a la de la esquina
del propio bloque. Queda tratar las dos familias con signo menos.

### Una regla para las escaleras laterales

Fijemos $N\ge a$ múltiplo de $a$ suficientemente grande para
DMB1 y $T$ múltiplo común de $a,a+1,\ldots,2a-1$.
Todo rectángulo de ancho $g\ge a$ y altura múltiplo positivo de
$T$ se puede marcar. Se divide el ancho en sumandos entre $a$
y $2a-1$, y para cada uno se aplican el cuadrado regular o los
bloques de dos marcas de DMB.

Consideremos columnas rectangulares consecutivas con la misma
base y alturas $H_0,\ldots,H_t$. Basta que su primer ancho sea
al menos $N$, los otros al menos $a$, y que todas las alturas
sean al menos $N+t(N+T)$. En efecto, repitamos la absorción de
DMB, §4. Con $Y_0=H_0$, en el paso $i$ elijamos el mínimo múltiplo
no negativo $b_i$ de $T$ con $Y_i=H_i-b_i\le Y_{i-1}-N$.
Se tiene $Y_i\ge N+(t-i)(N+T)$. La franja superior nueva de
alto $b_i$ se llena por la regla de $T$, salvo si es vacía.
El rectángulo anterior entre alturas $Y_i$ y $Y_{i-1}$ se llena
por DMB1. Queda pendiente un rectángulo de altura $Y_i$.
El último se llena por DMB1.

La regla es válida también tras trasponer o reflejar el dominio.
Se hace esa operación sobre la partición en rectángulos y se
marcan después los rectángulos en la orientación requerida.

## 4. El cuadrado que se resta al final

Para $V_u$ pongamos
$$
              w=a+u,\qquad h=a-u .
$$
Consideremos en el plano las marcas de las filas de ordenadas
$kh$, con abscisas $jw-ka$ para $j,k\in\mathbb Z$.
La fila siguiente está desplazada $u$ a la derecha módulo $w$.
Hay separación al menos $a$ en la norma
$\nu(x,y)=\max(|x|,|y|,|x+y|)$. En una fila es inmediato.
Entre filas consecutivas los desplazamientos horizontales son
al menos $u$ o a lo sumo $-a$. Entre filas más lejanas la
separación vertical es al menos $2h\ge a$. Así los triángulos
iniciales son disjuntos, pues las diferencias de sus vectores
de desplazamiento tienen norma menor que $a$.

Para una celda tomemos la siguiente fila a su altura o más arriba
y la primera marca en ella a su derecha o en su columna. Sean
$i,j$ las distancias horizontal y vertical, con $0\le i<w$ y
$0\le j<h$. Si $i\ge a$, en la fila inmediata superior se llega
a una marca a distancia horizontal $i-a$ y vertical $j+h$,
ahorrando $u$. Si $i<a$ la fila inmediata superior no mejora.
No hace falta avanzar dos filas porque la parte de la distancia
además de $j$ ya es a lo sumo $a-1<2h$. El histograma es
$$
       [a][h]+z^h[u][h]=[a]^2-z^{2h}[u]^2=V_u.
$$
Cada par $i,j$ aparece una vez por rectángulo de ancho $w$
y alto $h$ dirigido a una marca de su fila.

### Una banda finita

En lo sucesivo $K$ tiende a infinito y $M=aK^2$.
Tomemos $K$ franjas sucesivas de abajo arriba, cada una de
ancho $Mw$, con la siguiente desplazada $a$ a la izquierda.
La primera tiene altura $a$ y las demás altura $h$.
En cada una partamos el ancho en $M$ intervalos de longitud
$w$ y marquemos el extremo superior derecho de cada rectángulo.
Es una porción del patrón anterior, salvo traslación.

El triángulo de una marca queda en su franja salvo, desde
la segunda, por un posible saliente de profundidad $u$ hacia
la anterior. Ese saliente usa las últimas $u$ columnas del
rectángulo. En el primer rectángulo estas van de $a+1$ a
$a+u$ desde el borde izquierdo de la franja, justo dentro de
la anterior. Todos los salientes caben. Se tiene la cota de edad
porque $w+h-2=2a-2$, salvo que hay que comprobar las $u$ filas
inferiores de la primera franja. Si en ellas el desplazamiento
horizontal $i$ hasta la marca propia es menor que $a$, alcanza
esa marca. En otro caso la marca de la franja inmediata superior
del mismo índice está $a$ columnas a la izquierda y ahorra $u$.
La cota se mantiene también allí.

### Completar el rectángulo

Al rectángulo mínimo que contiene la banda agreguemos $N$ columnas
a cada lado y $B=K(N+T)$ filas arriba y otras tantas abajo.
En las filas de abajo, desde la primera columna de la primera
franja hasta el borde derecho exterior, tenemos un rectángulo de
ancho $Mw+N$ y alto $B$. Análogamente en las de arriba desde el
borde izquierdo exterior hasta la última columna de la última
franja. Ambos tienen dimensiones múltiplos de $a$ y se llenan con
el patrón regular.

A la izquierda de la banda queda una escalera de columnas de
ancho $N,a,\ldots,a$, leídas desde la izquierda, con base común
en la fila inferior exterior. Hay $K$ columnas y cada altura es
al menos $B$. A la derecha queda la disposición análoga con base
arriba. Se aplica la regla del §3 y ambas escaleras juntas ocupan
$O(K^2)$ celdas.

En la banda, salvo $O(M+K)$ celdas, se tienen las edades del
patrón periódico. Basta excluir las $u$ filas adicionales de abajo
y una vecindad de radio constante del contorno cuyo perímetro es
$O(M+K)$. Los dos rectángulos regulares tienen el mismo orden de
error. Por tanto el límite normalizado es la mezcla de
$V_u/(wh)$ y $R/a^2$ con pesos proporcionales a $h$ y $2(N+T)$.
Esto se ve dividiendo todas las áreas por $KMw$.

## 5. El cuadrado que se resta al principio

Para $Q_u$ usemos las cuatro marcas de PG, §2,
$$
        A=(0,0),\quad B=(-a,u),\quad C=(u,a-u),\quad J=(u-a,a),
$$
con los períodos
$$
              (w,0),\quad(-c,h),\qquad
              w=2a+u,\quad h=2a-u,\quad c=a-2u .
$$
Sabemos por PG que los triángulos iniciales son disjuntos y el
histograma de un período es $Q_u$. Aquí importa conservar los
triángulos y la cobertura en el recorte finito.

Para cada $0\le k<K$ y $0\le j<M$ tomemos la copia trasladada
por $(jw-kc,kh)$. En coordenadas locales le asignamos las
celdas de la tabla. Usamos intervalos de enteros abiertos a la
izquierda y cerrados a la derecha.

| Parte | Abscisas | Ordenadas |
|---|---|---|
| Inferior | $(-u,u]$ | $(-a,-a+u]$ |
| Media | $(-2a,u]$ | $(-a+u,a-u]$ |
| Superior | $(-2a-c,u-a]$ | $(a-u,a]$ |

Solo se hacen dos cambios.

* En $k=0$ la parte inferior se ensancha a $(-a,u]$.
* En $k=K-1$ la superior se estrecha a $(-2a,u-a]$.

Los triángulos quedan dentro de sus piezas. El de $A$ alcanza
la parte inferior solo en abscisas mayores que $-u$.
El de $B$ queda entre ordenadas $-a+u+1$ y $u$, y el de $C$
entre $1-u$ y $a-u$. Ambos intervalos están en la parte media
porque $2u\le a$. El de $J$ tiene abscisas mayores que $-2a$
y a lo sumo $u-a$, entre ordenadas uno y $a$.

Para verificar la cobertura, en la inferior se va a $A$ si
$x\le0$ y a $C$ si $x>0$. En la superior se va a $J$. En la media
se aplican estas reglas.

* Si $x\le-a$, se va a $B$ cuando $y\le u$ y a $J$ en otro caso.
* Si $-a<x\le0$ y $y\le0$, se va a $A$.
* Si $-a<x\le u$ e $y>0$, se va a $J$ cuando $x\le u-a$ y a $C$
  en otro caso.
* Si $x>0$ e $y\le0$, se va a $C$.

En cada caso las dos distancias son no negativas y su suma es
a lo sumo $2a-2$. Por ejemplo en la superior sus cotas son
$2a-u-1,u-1$. En la inferior para $x>0$ se invierten esas cotas.

### Las uniones entre franjas

La parte superior de una copia de índice $k$ y la inferior de
la de índice $k+1$ con el mismo $j$ tienen las mismas ordenadas
en la banda de contacto. Las abscisas relativas a la primera son
$$
              (-2a-c,u-a],\qquad(-u-c,u-c].
$$
Como $-u-c=u-a$, juntas dan $(-2a-c,u-c]$, el intervalo
horizontal de la parte media siguiente. Así las piezas son
disjuntas y en cada unión se cierra todo el ancho.

Falta completar la parte de abajo de la primera franja y la de
arriba de la última. Elijamos $b>0$ múltiplo de $2a-u$ tal que
$b+u$ sea múltiplo de $a$. Existe porque $\gcd(2a-u,a)$ divide
a $u$. En cada intervalo de ancho $w$ de la primera franja,
agreguemos por debajo de la parte inferior un rectángulo de
ancho $a+u$ y altura $b$. En el ancho $a$ que queda a la
izquierda agreguemos bajo la media un rectángulo de altura
$b+u$. Así quedan alineados por abajo. En la última franja se
procede por arriba con las dimensiones respectivas $a+u,b$ sobre
la parte superior y $a,b+u$ a su derecha. Se usan copias de
$S_u$ para el primer tamaño y del cuadrado regular para el otro.

### Completar el rectángulo

Quedan $K$ franjas de ancho $Mw$, con la siguiente desplazada
$c$ a la izquierda. La primera mide $h+b$ de alto, la última
$h+u+b$ y las otras $h$. En efecto, desde la segunda franja
se cuenta la banda de contacto como parte de la franja que
comienza. Todas las alturas son al menos $a$.

Agreguemos una franja más abajo y otra arriba, de altura $N$,
con las mismas abscisas que su vecina. Se llenan por DMB1.
Ampliemos el rectángulo mínimo en $N+(K+1)(N+T)$ columnas a
cada lado. En los dos costados la regla del §3 se aplica con
los ejes intercambiados. Desde abajo, los anchos en esa regla
son las alturas de las franjas, empezando en $N$, y las alturas
son los anchos libres desde el borde correspondiente. El coste
de estas dos escaleras es $O(K^2)$ celdas.

El rectángulo resultante difiere de la banda de $K$ franjas de
ancho $Mw$ y alto individual $h$ en $O(M+K^2)$ celdas, contando
también las vecindades de radio $D$ de las orillas exteriores de
la banda. Fuera de esa zona las edades se calculan con las marcas
del plano periódico. En cada franja original el rectángulo de
ancho $Mw$ y alto $h$ tiene exactamente $M$ veces las frecuencias
del período, pues $(w,0),(-c,h)$ son períodos. Así el histograma
normalizado converge a $Q_u/(wh)$, dado que $M=aK^2$.

Con los §§2–4 se concluye la prueba. $\square$

## 6. Controles auxiliares

La prueba es a mano. En el [programa](control_cara_cuadrada_finita.py)
se verifican la cobertura, la separación, la integridad de los
triángulos y las frecuencias de (1) en una cuadrícula de bloques
$S_u$ y en las bandas para $V_u,Q_u$ con $M=K=5$. Para estas
últimas se comparan las frecuencias en un período interior. En
$Q_u$ se comprueba además la igualdad de dominios después de
completar las franjas extremas. Se usaron los 64 pares
$(a,u)$ con $2\le a\le16$ y $1\le u\le a/2$. Para $2\le a\le40$
se descartaron por aritmética racional exacta los funcionales no
nulos del §2.

El [registro](cara_cuadrada_finita.log) se reproduce con Python
3.12, z3-solver y aserciones activas.

~~~sh
python3 -B control_cara_cuadrada_finita.py | diff - cara_cuadrada_finita.log
~~~
