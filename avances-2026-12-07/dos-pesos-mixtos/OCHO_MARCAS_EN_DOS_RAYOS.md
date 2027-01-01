# Ocho marcas para el contacto de los dos últimos rayos

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Rayos de pesos constantes y cruce libre

En un plano proyectivo de orden $q$ tome un punto $o$ y $b$ rectas
por él, $2\le b\le q+1$. Un rayo consiste en los $q$ puntos distintos
de $o$ de una de esas rectas. Conserve los $b$ rayos, con un peso
entero positivo constante $a_i$ en cada uno. El peso de $o$ es cualquier
entero no negativo. Si vale cero se suprime.

**Teorema candidato OMRX1.** Si $q=4$ el vector $h$ del complejo de
independientes del dual de la expansión es una O-sucesión pura para
todos estos pesos. La construcción con $o$ suprimido conserva la
proyección de la contracción en $o$, en el sentido de inclusión.

Sirve la misma prueba cuando hay $q^2$ transversales que toman un punto de
cada rayo y cubren cada pareja de puntos de rayos distintos exactamente una vez.
Las únicas rectas de la geometría son estas transversales y los rayos con
$o$ si está presente. En el plano las transversales son las rectas que evitan $o$.

**Criterio candidato OMRX2.** Para $q\ge2$ basta un orden de los rayos tal
que, en cada posición $2\le i<b$, con $a=a_i$ y $T=\sum_{j>i}a_j$,
se cumpla alguna de estas condiciones.

* $a$ divide a $T$ o $T$ divide a $a$.
* $T\ge(q-2)a$ o $a\ge(q-1)T$.
* $q=4$, $i=b-1$ y $a<T\le3a/2$.

El interés del tercer permiso es que se puede usar con cualquier franja anterior
que cumpla los otros permisos, sin fijar los pesos del primer rayo ni del cruce.
Para dos rayos no hay condiciones.

**Deducción de OMRX1.** Para $b\ge3$ elija dos de los tres pesos mayores
cuya razón, mayor sobre menor, esté en $[1,3/2]$ o en $[2,\infty)$.
Si las dos razones consecutivas superan $3/2$, la razón extrema supera
$9/4$. Coloque los elegidos al final, de menor a mayor, y el tercero
al principio. Ordene los demás de menor a mayor entre ellos.
Antes de la penúltima posición cada peso interior deja al menos dos
posteriores que lo alcanzan. Así $T\ge2a$. La última pareja satisface
alguno de los permisos, lo que basta por OMRX2.

## 2. Tablero de marcas

Use [Marcas](../../continuacion-ponderada/raiz/MARCAS.md), (2), en $o$,
añadiéndolo formalmente si hace falta. La eliminación conserva rango tres.
Escriba $[v]=1+z+\cdots+z^{v-1}$ para las longitudes positivas y $[0]=0$.
El tablero de la contracción tiene franjas consecutivas de izquierda a derecha
de anchos $qa_i$ y alturas $qT_i$, donde $T_i=\sum_{j>i} a_j$.
Se usa la traspuesta del tablero de la referencia.
Las coordenadas de las celdas empiezan en uno.

Se marcan ciertas celdas, incluyendo todas las esquinas maximales.
La edad es la menor cantidad de pasos hacia arriba o a la derecha
necesarios para alcanzar una marca. Buscamos un polinomio de edades
$$
                  q^2\sum_{i<b}[a_i][T_i].                         \tag{1}
$$
En efecto, cada transversal tiene esos pesos $a_i$.
Su serie de rango dos invertida es la suma sin el factor $q^2$.
En la escalera de esas masas, cada franja $a_i$ por $T_i$
tiene extremo superior derecho sobre la diagonal de suma $\sum_j a_j$.
La distancia a esa diagonal suma la distancia horizontal y vertical a dicho extremo
y da el producto escrito. Hay $q^2$ transversales.
Así (1) da exactamente la igualdad pedida por Marcas.
Su prueba construye el ideal puro sin $o$ con proyección contenida en
el tablero y permite reponer cualquier multiplicidad de $o$.

En cada franja de ancho $qa$ y altura $qT$ construiremos el polinomio
$q^2[a][T]$. La primera franja usa rectángulos $a$ por $T$ en una
cuadrícula regular, con marcas en los extremos superiores derechos.
Basta que las posteriores cumplan dos condiciones de contacto.

* La edad en la columna final de cada franja anterior a otra,
  en la altura $y$, vale $(-y)\bmod T$ con su propio $T$.
* Para cada marca de una franja distinta de la primera, en coordenadas
  locales $(x,y)$ contadas desde uno, se cumple
  $$
                         x\ge(-y)\bmod(a+T).                        \tag{2}
  $$

En efecto, para salir de la franja izquierda por su última columna
a altura $v$ y llegar a una marca en $(x,y)$ se requieren $x+y-v$ pasos
desde esa celda. Como el período de la izquierda es $a+T$ y $y\ge v$,
por (2) esto cuesta por lo menos $(-v)\bmod(a+T)$.
La unión se construye de derecha a izquierda.
Al incorporar una franja, la inmediatamente siguiente mantiene sus edades
locales aunque ya se hayan pegado las que están más a la derecha.
Por ello basta comparar con marcas de la inmediatamente siguiente.
Cualquier camino que salga de la nueva franja llega a la siguiente
y desde allí puede terminar óptimamente en una marca de esa misma franja.
No se acortan las edades de la nueva franja.

## 3. Contacto por fases

Sea $S=a+T$. Para $0\le t<q$ ponga $r_t=(ta)\bmod S$.
Bajo alguno de los dos primeros permisos de OMRX2
cada $r_t<T$ es múltiplo de $a$.
Esto es inmediato si $a$ divide a $T$, o si $T$ divide a $a$,
pues en el último caso solo cabe cero.
Si $T\ge(q-2)a$, se tiene $ta\le S$ y el resto es $ta$ o cero.
Si $a\ge(q-1)T$, para $1\le t<q$ se tiene
$r_t=S-tT\ge T$.

Divida la franja en $q$ subcolumnas de ancho $a$, numeradas por $j=1,\ldots,q$,
y en bloques de altura $T$ numerados por $t=0,\ldots,q-1$ desde abajo.
Defina
$$
 u_t=\begin{cases}
       r_t & r_t<T,\\
       0 & r_t\ge T,
     \end{cases}
 \qquad
 u_{tj}=\max(0,u_t-(j-1)a).
$$
Las fases están entre cero y $T-1$. La última vale cero porque $u_t\le ta$.
En la cara derecha de la subcolumna $j$, a altura $y=tT+s$,
$1\le s\le T$, asigne la edad
$$
                         (u_{tj}-s)\bmod T.
$$
En las demás celdas sume la distancia horizontal a esa cara.
Marque las celdas de edad cero. Cada baldosa da exactamente
$[a][T]$ porque las edades de su cara recorren de cero a $T-1$.

**Distancias.** Cada edad positiva tiene sucesor de edad una unidad menor,
y ningún paso admisible la disminuye en más de uno.
Hacia arriba en una baldosa se verifica directamente.
En una cara con fase positiva, la fase de la cara siguiente
es $u_{tj}-a$. Por ello la edad presente es a lo sumo
$a$ más la de la cara siguiente, con igualdad en el nivel $s=T$.
El paso a la derecha en ese nivel ofrece el sucesor requerido,
también en el bloque superior. Con fase cero la cara siguiente, si existe,
también tiene fase cero.

Si al pasar al bloque superior su fase es positiva, no es menor que la
del bloque actual. En efecto $r_{t+1}$ crece en $a$ salvo cuando se
cruza $S$, y en ese cruce $r_t\ge T$ fuerza $u_t=0$.
Si la nueva fase es cero, la edad al pie de la cara superior
es $T-1$. Esto verifica todas las desigualdades verticales entre bloques.
La esquina superior derecha de la franja es marca.

**Contacto.** La última cara cumple la primera condición del §2.
Para una marca en la cara $j$ con fase positiva, de altura $tT+u_{tj}$,
el resto de $-y$ módulo $S$ es $r_t-u_{tj}=(j-1)a$.
Si la fase es cero, la altura es $(t+1)T$.
Cuando $r_t\ge T$ el resto es $r_t-T<a$.
En otro caso $r_t\le(j-1)a$, así que el resto $r_t+a$
es a lo sumo $ja$. Esto verifica (2).

## 4. Ocho marcas al final cuando $q=4$

Queda el tercer permiso. Ponga $T=a+c$, $0<c\le a/2$ y $S=a+T$.
El rectángulo de la última franja no vacía tiene ancho $4a$ y altura $4T$.
En su mitad derecha use las ocho marcas regulares
$(3a,jT),(4a,jT)$, $1\le j\le4$.
En la mitad izquierda use estas ocho marcas.

| Marca | Abscisa | Altura |
|---|---:|---:|
| $P_1$ | $T$ | $a$ |
| $P_2$ | $2a$ | $T+c$ |
| $P_3$ | $a$ | $S$ |
| $P_4$ | $2a$ | $2T$ |
| $P_5$ | $T$ | $2T+a$ |
| $P_6$ | $2a$ | $3T+c$ |
| $P_7$ | $a$ | $2S$ |
| $P_8$ | $2a-c$ | $4T$ |

Todas cumplen (2). En efecto, los restos para $P_1,\ldots,P_8$ son
$T,a-c,0,2a,a,a-2c,0,2a-c$ y $3a\ge S$.
La mitad derecha aporta $8[a][T]$.

Para calcular la edad de una celda $(x,y)$ se minimiza la etiqueta
$X+Y$ entre las marcas $(X,Y)$ con $X\ge x$ e $Y\ge y$,
y se resta $x+y$. La siguiente tabla da, para cada franja vertical
$(l,r]$, las marcas que realizan ese mínimo, de abajo arriba.
Cada tramo termina a la altura de la marca indicada, incluida.
Se abrevia $P_i$ por $i$ y $(3a,4T)$ por $R$.

| $l$ | $r$ | Marcas |
|---:|---:|:---|
| $0$ | $a$ | $1,3,4,5,7,8$ |
| $a$ | $T$ | $1,2,4,5,6,8$ |
| $T$ | $2a-c$ | $2,4,6,8$ |
| $2a-c$ | $2a$ | $2,4,6,R$ |

La tabla se verifica filtrando por $X\ge r$, ordenando por etiqueta
y omitiendo alturas que no superen la última anotada.
Las etiquetas de las ocho marcas izquierdas en orden de sus índices son
$$
    S,\quad 3a+2c,\quad 3a+c,\quad 2S,\quad
    4a+3c,\quad 5a+4c,\quad 5a+2c,\quad 6a+3c .
$$
A la derecha basta comparar $3a+jT$.
Se permite omitir una franja de ancho cero.

Para verificar el polinomio escriba $A=z^a$, $C=z^c$,
$U=z^T$, $P=z^{a-c}$ y $V=z^{a-2c}$.
En cada fila de la tabla tome la suma de $z^{X-r}(1-z^h)$, donde
$h$ es la longitud del tramo y $X$ la abscisa de su marca.
En el orden de la tabla esas sumas son
$$
\begin{aligned}
 J&=2C(1-A)+(1-U)+A(1-C)+(1-A)+P(1-C^2),\\
 K&=2(1-A)+P(2(1-C^2)+(1-A))+V(1-A),\\
 L&=C(2(1-UC)+(1-A))+(1-A),\\
 N&=2(1-UC)+(1-A)+A(1-A).
\end{aligned}
$$
Falta multiplicar por $1-z^{r-l}$ en cada fila para obtener el polinomio
total de la mitad izquierda multiplicado por $(1-z)^2$.
Al expandir y usar $A=PC=VC^2$, $U=AC$, resulta
$$
       (1-A)J+(1-C)(K+N)+(1-V)L=8(1-A)(1-U).
$$
Por tanto la franja completa aporta $16[a][T]$.
Esto termina la prueba de OMRX2.

## 5. Controles

El [programa](ocho_marcas_en_dos_rayos.py) y el
[registro](ocho_marcas_en_dos_rayos.log) usan aritmética entera.
Se comprobaron 635 franjas de fases con $2\le q\le9$ y $1\le a,T\le12$
y las 100 franjas especiales con $2\le a\le20$.
Se calcularon las edades por distancia a las marcas, sin prescribir las fases
como edades. En las especiales se cotejó además la tabla de etiquetas mínimas.

En orden cuatro se ensayaron las 455 listas no decrecientes de dos a cinco
pesos entre uno y seis. Se reordenaron por el §1 y se verificó el polinomio
de edades de los tableros completos con 702 240 celdas en total.
En 120 de esos tableros se usó la franja especial.
Para cada tablero se comparó el numerador obtenido por las alturas de las
columnas del ideal con el calculado por puntos y rectas.
Se usaron pesos del cruce cero, uno y nueve, en total 1365 numeradores.
Los controles no intervienen en la prueba.

~~~sh
python3 -B ocho_marcas_en_dos_rayos.py | diff - ocho_marcas_en_dos_rayos.log
~~~
