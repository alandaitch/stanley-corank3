# Interior de las frecuencias de cada rectángulo en cuadrados finitos

30 de diciembre de 2026. Prueba candidata a mano.
No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Fijemos $2\le a\le b$, $L=a+b$, $D=L-2$, $[a]=1+z+\cdots+z^{a-1}$
y $R=[a][b]$. Usamos las marcaciones admisibles de
[Dos marcas](DOS_MARCAS_POR_BLOQUE.md), DMB, §1, con separación
$a$ y edad máxima $D$. Para las marcas, los triángulos de
predecesoras de distancia menor que $a$ deben quedar dentro de
la región y ser disjuntos. Un marco regular de espesor $c$ pide
que en las primeras y últimas $c$ filas y columnas se use el
patrón de cuadrados de lado $a$, con una marca en la esquina
superior derecha de cada uno. El lado del tablero y $c$ se
toman múltiplos de $a$. Se trabaja en
$$
 E_{a,D}=\{q\in\mathbb R^{D+1}:q_j=(j+1)q_0\ (0\le j<a)\}.
$$

**Teorema ICRF1.** Para un espesor fijo arbitrariamente grande
hay una lista finita de cuadrados admisibles con el mismo lado
y marco regular del espesor pedido, tales que $R$ está en el
interior del cono de sus histogramas relativamente a $E_{a,D}$.
Equivalentemente, dividiendo respectivamente por las áreas,
$R/(ab)$ está en el interior de la envolvente convexa de las
frecuencias en la sección de área uno.

Por [Cara cuadrada](CARA_CUADRADA_FINITA.md) se sabe para $a=b$.
Para $b>a$ extenderemos
[Períodos generales](PERIODOS_GENERALES.md), PG, mediante
[Diagramas en L](DIAGRAMAS_EN_L_FINITOS.md), TDRL1, y una
reparación local cuando $D$ es grande.

## 2. Criterio por funcionales

Elijamos el espesor múltiplo de $a$ y mayor que $2D$, aumentándolo
si hace falta. Un cuadrado con ese marco se puede repetir en una
cuadrícula sin cambiar las edades internas de sus copias. En
efecto, las celdas que pudieran usar marcas de la copia contigua
están a distancia a lo sumo $D$ de la unión. En la región que
consultan hasta esa distancia está la cuadrícula regular con
la misma fase, que ya da dentro de cada pieza el destino más
próximo. En particular una lista finita puede llevarse a un lado
común multiplicando cada histograma por un entero positivo.

Supongamos que $w$ es un funcional lineal no positivo en todos
los histogramas de cuadrados con ese marco y nulo en $R$.
Probaremos que se anula en $E_{a,D}$. Esto basta para ICRF1.
En efecto $R/(ab)$ es límite de frecuencias normalizadas,
pues se pueden tomar cuadrados de lado múltiplo de $a,b$ con
el patrón de $R$ y agregarles el marco. La alteración afecta a
lo sumo un área proporcional al lado. Todo funcional no nulo
en $E_{a,D}$, tomado sobre su esfera dual, es entonces positivo
en algún histograma si se anula en $R$, por la afirmación pendiente.
Si no se anula pero es no negativo en $R$, vale lo mismo por
la aproximación. Por compacidad del hemisferio cerrado basta
una lista finita de histogramas que dé esa positividad para
todos los funcionales indicados. Por separación para conos
finitamente generados se tiene la interioridad buscada.

El razonamiento del marco vale para cualquier sucesión de
cuadrados admisibles de lado múltiplo de $a$ que tienda a
infinito, sin exigir marco a priori. Se agrega por fuera y cambia
$O(P)$ cuentas en lado $P$. En particular el funcional es no
positivo sobre todos los límites de las respectivas frecuencias.
Por el mismo argumento de cuadrícula que para $R$, es no positivo
sobre todos los productos $[p][q]$ con $p,q\ge a$, $p+q\le L$.

## 3. Cuando $D\ge 3a-3$

En este caso basta aproximar cualquier patrón periódico de PG
con cuadrados finitos. Damos los detalles de la extensión de
[Parches con dobles](PARCHES_CON_DOBLES.md), §4.
Tomemos un cuadrado de lado múltiplo de $a$ y en él, desde el
borde hasta distancia $K$ inclusive en norma del máximo, mantengamos
las marcas regulares. A distancia mayor que $K+a$ usemos las
marcas del patrón. Dejemos vacío el espacio entre las dos zonas.
Tomemos $K$ mayor que el espesor pedido más $10(D+a)$.

Los triángulos de todas las marcas quedan dentro y disjuntos,
por la separación entre zonas y la propiedad inicial de PG en
el plano. Una celda que ya no alcance marca en hasta $D$ pasos
está a distancia del borde entre $K-D$ y $K+a+D$.
Para cada celda $x$ así, si sigue sin cubrir, pongamos una
marca en $x+(a-1,a-1)$. Las posibles marcas que impedirían la
inserción por intersección de triángulos difieren de ese sitio
en un vector $(i,j)$ que cumple
$$
              \max(|i|,|j|,|i+j|)\le a-1.
$$
Esto sale al restar los dos desplazamientos desde una predecesora
común. Por tanto serían alcanzables desde $x$ en a lo sumo
$3a-3\le D$ pasos. No existe ninguna y la marca nueva queda
dentro con su triángulo, sin tocar el marco. Esta regla no
deshace la cobertura de ninguna celda.

Solo cambia una cantidad de edades proporcional al lado respecto
del patrón del plano, por el espesor constante de la zona donde
intervienen las inserciones y de su entorno de radio $D$.
Así $w$ es no positivo en todos los histogramas de PG, y por
su teorema debe anularse en $E_{a,D}$.

## 4. Cuando $2a-1\le D<3a-3$

Usamos la lista de diagramas de PG, §3. En los exponentes
$p,q,r,s,t$ tales que
$$
 a\le p,q,r\le \min(s,t),\qquad s,t\le L,\qquad p+q+r=s+t,
$$
el funcional es no positivo en
$$
              H=\frac{1-z^p-z^q-z^r+z^s+z^t}{(1-z)^2}.
$$
Si se cancela algún exponente es un producto de los ya tratados.
Si no, usemos TDRL1 con relleno $R$ y lados múltiplos de $a$.
En el límite, al normalizar por área, queda un múltiplo positivo
de $H$ más un múltiplo no negativo de $R$. Como $w(R)=0$, se
obtiene $w(H)\le0$.

En particular $2R-[a]^2$ es uno de esos histogramas, con
exponentes $(2a,b,b\mid L,L)$. Por tanto $w([a]^2)\ge0$.
Como también tenemos la desigualdad contraria, $w([a]^2)=0$.
El teorema de Cara cuadrada, con el espesor del §2, implica
que la restricción de $w$ a $E_{a,2a-2}$ es cero.
Así $w_j=w(z^j)=0$ para $a\le j\le 2a-2$.

Pongamos
$$
                    F(k)=\sum_{j=k}^D (j+1-k)w_j,\qquad 0\le k\le L.
$$
Para evaluar un polinomio $q(z)$ de grado a lo sumo $D$ con
$w$, se puede aplicar $F$ linealmente a los exponentes de
$(1-z)^2 q(z)$, por la serie de $1/(1-z)^2$. Como
$w_j=F(j)-2F(j+1)+F(j+2)$, la función $F$ es afín en los
enteros de $a$ a $2a$. Restémosle en todo el dominio esa
función afín y llamemos $G$ a la diferencia. Esto no cambia
la evaluación, pues cada numerador y su derivada se anulan
en uno.

Ahora $G$ es cero desde $a$ hasta $2a$. Por $w([a]^2)=0$
tenemos $G(0)=0$. Por $w(R)=0$ y $b\le2a$ tenemos $G(L)=0$.
Para cada entero $2a<j<L$ vale $G(j)\le0$, pues se evalúa
$[a][j-a]$ y $a<j-a<b$. Por otro lado, tomemos
$$
             y=\lfloor (2L-j)/2\rfloor,\quad z'=\lceil (2L-j)/2\rceil.
$$
Ambos pertenecen a $[a,2a]$, ya que $L<2L-j<2b\le4a$.
El diagrama con exponentes $(j,y,z'\mid L,L)$ da
$-G(j)\le0$. Se concluye $G(j)=0$. Todas las segundas diferencias
desde $a$ son nulas y por tanto $w_j=0$ para $a\le j\le D$.
La parte de índices menores que $a$ ya se anula en la cara
por $w(R)=0$. Esto termina la prueba de ICRF1.

## 5. Control auxiliar

[Programa](control_interior_de_rectangulos_finitos.py) y
[registro](interior_de_rectangulos_finitos.log).
Se verifican por aritmética racional las condiciones de soporte
del §4 en parámetros pequeños. También se comprueba la reparación
del §3 en ejemplos con dos patrones de diferentes fases y períodos.
El control no interviene en la prueba.
