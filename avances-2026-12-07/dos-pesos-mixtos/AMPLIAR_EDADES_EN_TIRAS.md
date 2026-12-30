# Ampliar las edades en una tira

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

En la simplificación de un matroide $N$ de rango tres sin lazos
los pesos son las multiplicidades. Los centros son los puntos de
una recta $A$. Los $e\ge6$ exteriores tienen pesos $b_i$ de
suma $K$, mínimo $u$ y máximo $b$. Fijemos $c\ge2$ y llamemos
grandes a los pesos mayores que $c$. Suponemos que al menos tres
exteriores son grandes. Sean
$$
 a=\min(c,u),\qquad S=\sum_{b_i>c}b_i,\qquad B=c+b-2.
$$
Así $S\ge b+2c+2$. Escribimos $[t]=1+\cdots+z^{t-1}$,
$R_t=[c][t]$ y
$$
 E_{s,D}=\{q\in\mathbb R^{D+1}:q_j=(j+1)q_0\quad(0\le j<s)\}.
$$
Usamos inclusiones por ceros al aumentar $D$.

Las edades son distancias mínimas a una marca por pasos arriba
o a la derecha. El histograma las cuenta por coeficientes.
Una marcación de separación $s$ tiene los triángulos de
predecesoras a distancia menor que $s$ internos y disjuntos.
Esto equivale a los empates de $E_{s,D}$.
Una capa ordinaria tiene altura $c$ y los anchos exteriores
colocados de izquierda a derecha. Se marca la esquina superior
derecha de cada parte. Usamos coordenadas desde uno.

**Teorema candidato AETE1, a mano.** Elijamos una sublista de
al menos dos grandes de máximo $t$. En una pila ordinaria de esa sublista
admitamos cambios que mantengan la separación $c$ y la edad
máxima a lo sumo $c+t-2$, dejando tantas capas ordinarias
intactas como se quiera en ambos extremos. Supongamos que el
cono de los cambios de histograma es todo el subespacio de suma
cero de $E_{c,c+t-2}$ para algún orden fijo de la sublista.

Entonces basta que haya suficientes centros de peso $c$ en función
de $K,c$ para que el vector $h$ del complejo de independencia
de $N^*$ sea una O-sucesión pura. Los demás pesos de centros son
arbitrarios.

En particular la hipótesis es sobre el cono real.
No se exige comprobar el retículo en la sublista.
Los pesos ajenos a ella pueden superar $t$ sin cota prefijada.

**Teorema candidato AETE2, asistido por cómputo.** Se cumple la
conclusión en cada fila de la tabla si hay dos pesos grandes,
con repeticiones, en el intervalo indicado. Cuando ambos tienen
el valor excepcional de la fila, se pide un tercero de ese valor.
Basta una elección que cumpla la regla.

| $c$ | Intervalo | Valor excepcional |
|---|---|---|
| 5 | 6 a 9 | ninguno |
| 6 | 7 a 10 | 8 |
| 7 | 8 a 9 | 9 |
| 8 | 9 | ninguno |

## 2. De la sublista a la primera anulación

Para [Tiras hasta ocho caídas](TIRAS_HASTA_OCHO_CAIDAS.md),
TOCX3, basta realizar cualquier cambio fijo del retículo entero
de suma cero en $E_{a,B}$ dentro de la pila de la lista completa.
Exigimos separación $a$, edad a lo sumo $B$ y más de $B$ capas
ordinarias intactas arriba y abajo. Se pueden concatenar los
cambios por [Reserva con muchos exteriores](RESERVA_CON_MUCHOS_EXTERIORES.md),
RMEX, §2. Al final se dejan tantas capas ordinarias como se quiera.

Ponemos los grandes al final, terminando con la sublista elegida.
Si $u<c$ ponemos un mínimo inmediatamente antes de los grandes.
Sea $w$ un funcional no positivo en los cambios. Restándole un
múltiplo del área lo normalizamos para que
$$
                     w\left(\sum_{b_i>c} R_{b_i}\right)=0.
$$
Podemos trabajar en el ancho $S$ con separación $c$.
El borde derecho de la parte que queda a su izquierda alcanza
una marca ordinaria en a lo sumo $c-1$ pasos. Para cruzar desde
él a una marca del sufijo hacen falta al menos $c$.
Por la misma razón podemos hacer dentro del sufijo los cambios
de la sublista sin alterar las edades de las otras columnas.
La hipótesis da un valor constante $\mu$ por celda sobre
$E_{c,c+t-2}$, o sea $w(q)=\mu q(1)$ en ese espacio.

En adelante usamos el relleno de TOCX, §2, con separación $c$
y edad máxima $2c-1$, para cualquier ancho desde $c$ y altura
suficientemente grande. La regla de inserción de RMEX, §2,
vale en el ancho $S$ con este relleno porque $2c-1\le c+t-2$.
Si en alturas crecientes tenemos histogramas $nQ+O(1)$, entonces
$w(Q)\le0$. En efecto se completa a una altura múltiplo de $c$
con un relleno de altura acotada y se añaden los extremos
ordinarios. Solo las últimas $B$ filas de cada contacto pueden
alterarse. Se divide por $n$ y se pasa al límite.
Vale lo mismo para una estimación del valor de los histogramas.

El relleno da $\mu\le0$. Elijamos $c\le L<2c$ con $c\mid S-L$.
Para cualquier grande $d$ llenamos el ancho $S-L$ a la derecha
con rectángulos de ancho $c$ y altura $d$ con marca de esquina,
y el resto con el relleno. Este conserva el valor por celda
$\mu$ porque las marcas de la derecha están a distancia al
menos $c$ desde su borde. La edad en el relleno solo puede
bajar. La inserción da
$$
             (S-L)\frac{w(R_d)}{cd}+L\mu\le0.
$$
La sublista tiene masa $P\ge2c+2>L$. Sumando como en RMEX, §4,
se obtiene $0\le\mu S(P-L)/(S-L)$ y por tanto $\mu=0$.
La desigualdad para cada grande y la normalización implican
$$
        w|_{E_{c,2c-1}}=0,\qquad w(R_d)=0\quad(d>c\text{ de la lista}).
$$

## 3. Completar las edades altas

Sea $M=\lfloor S/c\rfloor-1$. Tenemos $M\ge\lfloor b/c\rfloor+1$.
Todo bloque de [Pulsos de ancho arbitrario](PULSOS_DE_ANCHO_ARBITRARIO.md),
PLAR, de ancho $Mc$, separación $c$, edad máxima a lo sumo $B$
y edad en la fila superior a lo sumo $c-1$ tiene valor no positivo.
Basta apilarlo a la derecha con el relleno a la izquierda y usar
inserción. Poniendo $W_i=w(R_i)$, las bandas ordinarias de PLAR
y la identidad (1) de su §2 dan
$$
 W_i\le0\ (c\le i\le b),\qquad W_b=0,\qquad W_{jc}=jW_c=0\ (jc\le b).
$$
Cuando $b=c+1$ ya terminamos la ampliación.

Representamos $w$ en $E_{c,B}$ por coeficientes $w_j$ con
$w_j=0$ para $j\le2c-1$. Definimos
$$
 F(x)=\sum_{j=0}^{x-2}(x-1-j)w_j\quad(0\le x\le B+2).
$$
Partimos de $l=c+1$. En cada paso suponemos la anulación hasta
$J_0=c+l-2$. Sea $l'$ el mínimo de $b$ y el primer múltiplo
de $c$ estrictamente mayor que $l$. Ponemos $J=c+l'-2$.
Para $J_0<s\le J$ se cumple
$$
       F(s+2)=W_{s+2-c}\le0,\qquad F(J+2)=0,                       \tag{1}
$$
pues $s+2-c\le l+c=J_0+2$ y $W_i=F(i+c)-F(i)-F(c)$.

### Un recorte que admite relleno por encima y por debajo

Para $J_0+2\le s\le J$ ponemos $H=s+2$. En el extremo derecho
del ancho $S$ tomamos $2c$ columnas. En coordenadas de estas
columnas marcamos
$$
                  (c,c+1),\quad(2c,c),\quad(2c,H).
$$
Los triángulos son internos y disjuntos. La región que interesa es
$$
                 \{c,\ldots,2c\}\times\{c+1,\ldots,H\}
                    \ \setminus\ \{(c,c+1)\}.
$$
Se completa el ancho $S$ como sigue, tomando una base común
suficientemente por debajo de la fila uno y un techo común
suficientemente por encima de la fila $H$.

* Hasta la fila cero se rellena desde la base en las $2c$
  columnas de la derecha. En las $S-2c$ restantes se rellena
  desde la base hasta la fila $c+1$.
* En el ancho $S-c-1$ de la izquierda se rellena desde la fila
  $c+2$ al techo. En las últimas $c+1$ columnas se rellena desde
  la fila $H+1$ al techo.

Todos los rellenos son de TOCX con separación $c$.
En la primera pieza, las $c$ primeras columnas hasta altura $c+1$
y las últimas $c$ hasta altura $c$ tienen edades a lo sumo $2c-1$
por las dos primeras marcas. Esas regiones y los rellenos
conservan la cota en la unión. En la región indicada se usa
$(2c,H)$. Las marcas del relleno superior derecho tienen suma
de coordenadas al menos $2c-1+H+c$. Las del relleno superior
izquierdo son inalcanzables. La cuenta se mantiene al apilar
copias por la altura libre que dejamos encima.

Así, salvo edades a lo sumo $2c-1$, por copia queda el producto
$[p][h]$ con $p=c+1$, $h=s+2-c$, menos la celda de edad $s+1$.
La edad máxima es $s$. La inserción y PLAR, (5), dan
$$
            2F(s+2)-F(s+1)-F(p)-F(h)\le0.
$$
Los dos últimos términos son cero por $p,h\le J_0+2$.
Desde $s=J$ hasta $J_0+2$ se deduce $F(s+1)=0$ por (1).
Por segundas diferencias se anulan los coeficientes hasta $J$.
Al repetir con $l=l'$ se llega a $B$ y resulta $w|_{E_{c,B}}=0$.

## 4. Los déficits y el retículo

Para $a<c$ usamos [Tiras con centros de peso cinco](TIRAS_CON_CENTROS_DE_PESO_CINCO.md),
TCPC1, con este pequeño cambio de orden. En vez de $v,u,g,b$
usamos como sufijo $u$ seguido de todos los grandes.
Para los signos positivos se usa la última columna, de ancho
mayor que $c$ y a lo sumo $b$. Para el primer signo negativo
se rellena el sufijo completo. El único déficit que se resta
por capa es $r_u$, en la notación de TCPC1. En las dos piezas
inductivas el ancho necesario es a lo sumo $2c-1$ y quedan
al menos $c$ columnas para relleno. Se conserva la prueba de
contactos y se pueden variar en ambos sentidos todos los
déficits desde la edad $a$ hasta $c-1$.

El núcleo de esos déficits en $E_{a,B}$ es $E_{c,B}$.
Por la no positividad en los cambios se anula $w$ en todo
$E_{a,B}$. Esto prueba que el cono de los cambios es todo el
subespacio de suma cero por RMEX, §7, incluido el argumento
de compacidad para obtener un conjunto finito.

Para el grupo entero los mismos ajustes de déficits reducen
el problema a $E_{c,B}$ de suma cero. Trabajamos ahora en
**todo** el ancho $K$, conservando separación $a$ en ambas
opciones de cada diferencia. Se puede rodear cada par por
bandas idénticas de altura mayor que $B$ con el relleno de
TOCX de separación $c$, y completar hasta un múltiplo de $c$.
Se añaden arriba y abajo las capas ordinarias exigidas.
Las modificaciones interiores no pueden afectar a las capas
ordinarias a través de esas bandas.

### Edades desde $2c$

Para $2c\le j\le B$ usamos en el ancho $c$ del extremo derecho
rectángulos de altura $c$ frente a una altura $j-c+2$ y las
necesarias de alturas $c,c+1$ para completar una misma altura
grande múltiplo de $c$. Cada esquina superior derecha se marca.
Se rellena la izquierda con separación $c$ y edades hasta $2c-1$.
Las edades en el ancho derecho se conservan por la cota $c-1$
en cada fila superior y la separación de lo añadido encima.
Las variaciones en los rellenos solo afectan a edades hasta
$2c-1$. La diferencia tiene uno en $j$ y cero por encima.

### Cantidad de marcas

El mismo método en altura $c(c+1)$, con alturas $c$ en una
opción y $c+1$ en la otra, da una marca de diferencia.
Se puede añadir la misma cantidad de bandas de altura $c$
en ambas opciones para que la altura total permita el relleno
lateral. La diferencia se anula desde la edad $2c$.

### Transferencias de una celda

Para $1\le d\le c-1$ construiremos la diferencia
$\mathbf e_{2c-1}-\mathbf e_{2c-d-1}$ de vectores unitarios.
En el extremo derecho usamos dos columnas de anchos $c+d,c$.
En la primera ponemos un bloque de altura $h=2c-d+\delta$, $\delta=0,1$, con base
en la fila cero, con marcas en $(c,c-1)$ y $(c+d,h-1)$.
Es la pieza de TOCX con una de sus dos alturas.
Rellenamos debajo y encima con separación $c$, con marca en
la última abscisa de la fila $-1$ por ser esquina superior derecha.
En la columna de ancho $c$ solo marcamos su extremo derecho.
Tres alturas de marca consecutivas son
$$
                     -c-1,\quad\epsilon,\quad c
                     \qquad(\epsilon=0\text{ o }-1).
$$
Los otros saltos se toman de $c,c+1$ para llegar a la misma
base y techo que en la primera columna. Se deja distancia
mayor que $2B$ desde esos cambios a ambos extremos.
El resto izquierdo tiene ancho $K-2c-d\ge a$ y se rellena con
separación $a$. La marca que cambia queda a distancia horizontal
mayor que $2a-1$ desde ese resto.

En la columna derecha se intercambian dos alturas $c,c+1$,
sin cambiar el histograma. En la anterior no hay cambio por
encima de la fila cero. Por debajo, la marca de la fila $-1$
en la última abscisa ofrece una ruta más corta que las que usan
la marca desplazada. En la fila cero, las primeras $c$ celdas
de la columna izquierda llegan antes a su marca de altura $c-1$.
Para las otras $d$ celdas sea $k=0,\ldots,d-1$ la distancia
al borde derecho de esa columna. Con $\epsilon=0$ la edad es
$c+k$, pues $h-1\ge c$. Con $\epsilon=-1$ es $h-1+k$ por la esquina superior
del bloque. La marca de altura $c$ de la derecha queda a
$2c+k$ pasos y el relleno superior no mejora el camino.

La diferencia de los histogramas de las opciones $-1$ y cero
es por tanto $(z^{h-1}-z^c)[d]$. Al restar la diferencia de
$\delta=0$ de la de $\delta=1$ queda $z^{2c-1}-z^{2c-d-1}$.
No es necesario que las dos parejas tengan la misma altura.

Por eliminación descendente desde las edades altas, seguida del
ajuste de la cantidad de marcas y las transferencias, se obtiene
el grupo entero. El paso del cono y el grupo al monoide se hace
como en RMEX, §7. A los generadores del cono se añaden los de
las diferencias. El opuesto de cada generador se escribe como
combinación racional no negativa de los generadores. Al quitar
denominadores y volver a sumar copias del generador se obtiene
su opuesto en el monoide. TOCX3 da AETE1. $\square$

## 5. Certificado de las sublistas

Para AETE2 usamos el [certificado](piezas_ampliar_edades_en_tiras.txt).
Cada línea comienza por $c,g,t,v$. Los dos anchos cambiados son
$g,t$ con $g\le t$. Para $v=0$ no hay otra columna en la sublista.
En los dos pares excepcionales se añade a la derecha una
columna de ancho $v=t$ que se mantiene ordinaria.
Los demás campos son las máscaras hexadecimales de las filas
cambiadas de abajo arriba, con el bit de unidades a la izquierda.

Se verifica como en TCPC, §3, que la altura de la banda es
múltiplo de $c$, que las primeras $c-1$ abscisas no llevan
marcas y que se recuperan en la fila inferior las edades de la
fila inferior de una capa ordinaria situada encima.
Si $v>0$, a la derecha de la zona cambiada hay en cada fila
una celda de edad $v-1$ más la distancia vertical al techo de
la capa ordinaria de esa fila. Se usa esa edad al calcular
la banda por la recurrencia del mínimo. La columna de ancho
$v$ no consulta las de la izquierda. El retorno deja intacta la
parte inferior. Se comprueba la cota de edad y que el cambio
de histograma pertenece a $E_{c,c+t-2}$ con suma cero.

Las coordenadas libres se toman en $0,c,\ldots,c+t-3$.
Hay $t-1$ coordenadas. Para cada sublista los vectores tienen
rango completo. Para cada elección de $t-2$ de ellos, los
determinantes obtenidos al añadir otro son todos cero o tienen
ambos signos. Así ningún hiperplano que contenga $t-2$ vectores
independientes deja todos los vectores a un lado. Un cono propio
de dimensión completa generado por una lista finita tendría
una faceta de ese tipo. Se obtiene la hipótesis de AETE1.
Esto prueba AETE2. $\square$

## 6. Reproducción

La búsqueda se hizo por retornos de filas con costes lineales.
El [programa](control_ampliar_edades_en_tiras.py) verifica el
certificado por enteros. Cubre 24 sublistas, 210 bandas y
223 922 celdas de las dos columnas que cambian.
Los ensayos de recortes y transferencias son auxiliares.
Para reproducir el [registro](ampliar_edades_en_tiras.log)
se usa Python 3.10 o posterior con aserciones activas.

~~~sh
python3 -B control_ampliar_edades_en_tiras.py | diff - ampliar_edades_en_tiras.log
~~~
