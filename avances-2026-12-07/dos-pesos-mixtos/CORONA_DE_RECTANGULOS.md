# Una corona teselada por rectángulos

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. La pregunta

Para $q\ge2$, escriba $P(q,D)$ para la unión de rectángulos de origen
y lados $(iD,(q-i)D)$, $1\le i<q$.
Use intervalos semiabiertos por la derecha.
Para pesos enteros positivos $D,C$ ponga $S=D+C$.
El problema es teselar la corona
$$
                     P(q,S)\setminus P(q,D)
$$
por rectángulos de lados enteros positivos paralelos a los ejes.

La etiqueta de un rectángulo es la suma de las coordenadas de su esquina noreste.
En cada contacto por un segmento de longitud positiva se pide que la etiqueta
no decrezca hacia arriba ni hacia la derecha.
Se escribe $[a]=1+t+\cdots+t^{a-1}$.
El perfil requerido de las baldosas de lados $a,b$ es
$$
        \sum_{\text{baldosas}}[a][b]
          =q(q-1)[D][C]+\sum_{j=1}^{q-1}[jC][C].                 \tag{1}
$$
No se fija el número de baldosas ni la lista de dimensiones.

Este modelo proviene de [Marcas](../../continuacion-ponderada/raiz/MARCAS.md).
Un rectángulo marcado en su esquina noreste contribuye $[a][b]$
al polinomio de distancias dentro de él.
La altura correspondiente es $qS$ menos su etiqueta.
El incremento (1) usa $q(q-1)$ aportes mixtos y la escalera de $q$ partes $C$.
Se exige aquí que las regiones asignadas a las marcas sean rectángulos
y que cumplan la monotonía indicada.

**Teorema candidato OCREX1.**
Sea $d=D/C>1$ no entero, con numerador reducido mayor que $q$.
Si existe una teselación de la corona con monotonía y perfil (1), entonces
$$
                       q\le 2\lfloor d\rfloor+3 .                    \tag{2}
$$

Esto obstruye solo esta representación del incremento.
En particular [DMREX1](DOS_MITADES_DE_RAYOS.md) admite $q=8$, $D=9$, $C=4$,
pues $D\ge2C$. Aquí (2) falla para esos datos.
DMREX1 construye las secciones en la tercera coordenada
y no exige una partición de la corona en rectángulos monótonos.

## 2. Los lados y los cortes

Escriba $d=p/r$ en fracción irreducible, $p>q$, $r>1$.
Desde ahora mida los lados en unidades de $C$ y ponga $s=d+1$.
Al multiplicar (1) por $(1-t)^2$ y comparar los términos constantes
resultan $q^2-1$ baldosas.
En símbolos de masas positivas, los demás términos dan
$$
 \sum_{\text{baldosas}}(e_{a+b}-e_a-e_b)
       = q(q-1)(e_{d+1}-e_d-e_1)+e_q-qe_1,                       \tag{3}
$$
donde $a,b$ designan ya los lados divididos por $C$.
La segunda suma de (1) se telescopa.

Cada baldosa da un nodo de masa $a+b$ con dos lugares de masas $a,b$.
La igualdad (3) permite completar un bosque.
Agregue $q(q-1)$ lugares de raíz de masa $d+1$ y uno de masa $q$.
Agregue además $q(q-1)$ hojas de masa $d$ y $q^2$ de masa uno.
Para cada masa, empareje los nodos y las hojas con los lugares disponibles.
No hay ciclos porque las masas disminuyen hacia los hijos.

Cada raíz de masa $d+1$ usa una hoja $d$ y una hoja uno.
En efecto $1<d$, y $d+1$ no es entero.
La raíz restante usa $q$ hojas uno.
Así hay $q(q-1)$ baldosas mixtas de lados $d,1$
y $q-1$ baldosas de lados enteros, que llamaremos enteras.
Este bosque solo identifica las dimensiones.

En una horizontal de altura $y$ que evita los bordes,
la anchura exterior es $is$ y la interior es $jd$ para ciertos $0\le i,j<q$.
Se toma anchura cero fuera de la escalera correspondiente.
Sea $A$ el número de baldosas de anchura $d$ cortadas.
Por adición de las anchuras,
$$
                   (j+A)d+b=id+i
$$
para un entero $b\ge0$.
Se tiene $j+A\equiv i\pmod r$.
Si $j+A>i$, se tendría $i-b\ge p>q$, imposible.
Por tanto $A\le i-j$.

Cada baldosa de anchura $d$ tiene altura uno.
Al integrar $A$ se obtiene su número total, a lo sumo
$$
     \int_0^\infty(i-j)\,dy
       = (s-d)\sum_{h=1}^{q-1}h=q(q-1)/2.
$$
Lo mismo vale para las baldosas de altura $d$.
Como suman $q(q-1)$, ambas cotas son igualdades.
Por constancia en cada intervalo entre bordes, $j+A=i$ y $b=i$
en toda horizontal considerada.

En consecuencia cada coordenada de borde de una baldosa
tiene expresión $\alpha d+h$ con $\alpha,h$ enteros entre cero y $q-1$.
Para las abscisas se suman las longitudes desde el extremo interior de la horizontal.
Para las ordenadas se usa el resultado vertical.
La expresión es única porque dos posibles valores de $h$ serían congruentes módulo $p$.
En una misma horizontal, pasar un lado de longitud $d$ aumenta solo $\alpha$.
Pasar un lado entero aumenta solo $h$.

## 3. La escalera que queda al quitar las partes de longitud $d$

Sustituya cada coordenada $\alpha d+h$ por $h$.
Las baldosas mixtas colapsan y las enteras conservan sus dimensiones.
Estas últimas teselan $P(q,1)$ después del cambio.

Para verlo, represente cualquier rectángulo por la suma con signos de sus vértices.
Los signos son positivos en suroeste y noreste, negativos en los otros dos.
Las sumas son aditivas al teselar, por subdivisión en una cuadrícula común.
También recuperan el indicador del rectángulo sumando en cada punto
los coeficientes de los vértices débiles a su izquierda y debajo.
La sustitución anterior en la igualdad de sumas con signos transforma
$P(q,s)$ en $P(q,1)$ y anula $P(q,d)$ y las baldosas mixtas.
Esto da la igualdad de indicadores.
Llamaremos virtuales a las coordenadas resultantes.

Hay $q-1$ baldosas enteras y $q-1$ esquinas maximales en $P(q,1)$.
Cada una de esas esquinas exige una baldosa que la tenga como noreste,
pues se debe cubrir la celda unitaria que termina en ella.
Por tanto toda baldosa entera tiene noreste virtual de suma $q$.

La que contiene el origen virtual tiene lados $k,l$ con $k+l=q$.
La llamaremos raíz.
El resto se divide en las escaleras de tamaños $k$ y $l$
trasladadas por $(0,l)$ y $(k,0)$, respectivamente.
Cada baldosa restante está en una de ellas.
En cada escalera se repite la descripción, con el caso de tamaño uno vacío.
Así aparece el árbol binario geométrico.
En particular en la escalera superior la suma de los lados
de cualquier baldosa es a lo sumo $k$.
Solo la baldosa de su origen puede alcanzar $k$.

## 4. La etiqueta de la raíz

Sea $(\alpha d,\beta d)$ el suroeste físico de la raíz.
Por estar fuera de $P(q,d)$ y dentro de $P(q,s)$ se tiene
$$
                       q-1\le\alpha+\beta\le q.
$$
La primera desigualdad resulta de mirar una vecindad interior del suroeste.
Para la segunda, la etiqueta es $(\alpha+\beta)d+q$.

Si $\alpha+\beta=q$, el noreste es un máximo de la frontera exterior.
En este caso $k,l\le s$.
En efecto, si $k>s$, una parte del borde superior de la raíz
tendría encima otra baldosa, pues la franja superior expuesta mide solo $s$.
Por monotonía esa otra baldosa también tendría etiqueta $qs$.
Su altura sería un múltiplo positivo de $s$,
por diferencia de ordenadas de dos máximos de $P(q,s)$.
No puede ser mixta, pues $s>d$.
Tampoco entera, pues todo múltiplo entero positivo de $s$ es al menos
$r s=p+r>q$, y los lados enteros miden a lo sumo $q-1$.
La reflexión trata el otro lado.
Esto da (2) en este caso.

Queda $\alpha+\beta=q-1$ y la etiqueta de la raíz vale $qs-d$.
Considere cualquier baldosa entera con esa etiqueta y con traslación
$(\alpha d,\beta d)$ respecto de su posición virtual.
Su noreste pertenece al rectángulo de un único máximo $(is,(q-i)s)$
de la escalera exterior, porque la etiqueta supera $(q-1)s$.
Los espacios horizontal y vertical hasta ese máximo suman $d$.
Cada uno es combinación entera no negativa de $d$ y uno.
Esto se ve sumando los anchos a la derecha en una horizontal
inmediatamente inferior al noreste y las alturas encima en la vertical análoga.
Como $d$ no es entero, uno de los espacios es cero y el otro es $d$.
Por unicidad de las coordenadas, la abscisa virtual del noreste solo puede ser
$$
                            \alpha\quad\text{o}\quad\alpha+1 .       \tag{4}
$$

## 5. Las baldosas vecinas obligadas

Suponga $k>s$.
Hay una baldosa inmediatamente encima de la raíz que toca
su borde superior desde el extremo izquierdo.
En efecto, la altura exterior justo a la derecha de $\alpha d$ es
$$
   (q-\lfloor\alpha d/s\rfloor-1)s
      =\beta d+\beta+\lceil\alpha/s\rceil s
      \ \ge\ \beta d+q-1.
$$
Supera la altura de ese borde, $\beta d+l$.
Además, por ser la escalera interior un ideal,
el espacio encima de la raíz está fuera de ella.

La baldosa vecina tiene base $\beta d+l$ y empieza a la izquierda
de $\alpha d$ o exactamente allí.
Si sus lados son $a,b$, su etiqueta es a lo sumo
$\alpha d+\beta d+l+a+b$.
La monotonía exige $a+b\ge k$.
Por ello no es mixta.
Al ser entera tiene base virtual $l$ y pertenece a la escalera superior del §3.
Resulta $a+b=k$.
Es la raíz de esa escalera y empieza exactamente en $\alpha d$.
Ambas etiquetas y ambas traslaciones coinciden.

Por (4), las dos abscisas virtuales de los respectivos norestes
son enteros distintos que difieren en uno.
La vecina tiene, pues, lados $k-1,1$.
El argumento reflejado vale para $l>s$.
No pueden darse a la vez $k>s$ y $l>s$,
pues se tendrían tres abscisas distintas en (4).

Tampoco se puede tener $k-1>s$.
En tal caso se repite el argumento sobre la vecina,
en el borde de ordenada $\beta d+l+1$.
Sigue habiendo espacio arriba y la baldosa que lo ocupa
tiene base virtual $l+1$.
Pertenece a la escalera de tamaño $k-1$ que queda sobre la vecina,
pues la escalera lateral de tamaño uno está vacía.
Al exigir suma de lados al menos $k-1$ se obtiene de nuevo igualdad,
la misma traslación y una tercera abscisa en (4).
Por reflexión tampoco $l-1>s$.

Con $f=\lfloor d\rfloor$ resulta $\max(k,l)\le f+2$ y $\min(k,l)\le f+1$.
Esto prueba (2). $\square$

## 6. Construcción recíproca

**Teorema candidato OCREX2.**
Para cualquier $d>0$ racional con $d\ge\lfloor q/2\rfloor-1$
existe una teselación con las propiedades del §1.
Así, bajo las hipótesis aritméticas de OCREX1, el criterio (2) es exacto.

Escriba $m=\lfloor q/2\rfloor$ y mantenga la unidad $C$.
Construya las siguientes regiones y sus reflejos por la diagonal.

* Para $1\le j\le m$, ponga una columna
  $[(j-1)d,jd)\times[(q-j)d,(q-j)s)$.
  Divídala en $q-j$ baldosas de lados $d,1$.
* Para $1\le j<m$, encima de la columna siguiente ponga
  $[jd,js)\times[(q-j-1)s,(q-j)s)$.
  Desde abajo use $j$ baldosas de lados $1,d$ una junto a otra
  y encima una de lados $j,1$.

En el centro, use coordenadas locales con origen $(md,md)$.

* Si $q=2m$, ponga un cuadrado de lado $m$.
* Si $q=2m+1$, ponga un rectángulo de lados $m,m+1$
  y a su derecha otro de lados $1,m$, ambos con base en cero.
  Encima del primero ponga $m$ piezas de lados $1,d$.
  A la derecha del segundo ponga $m$ piezas de lados $d,1$.

### Cobertura

En $0\le x<md$ y $y\ge md$, la columna de índice $j$
cubre desde la frontera interior hasta $(q-j)s$.
Como $(j-1)s\le jd$, solo en la parte $x<(j-1)s$
se necesita el tramo superior hasta $(q-j+1)s$,
y lo aporta la segunda regla de índice $j-1$.
Para $j=1$ esa parte es vacía.
La región reflejada queda cubierta de la misma forma.
El cuadrado $0\le x,y<md$ está en la escalera interior.
Para $x,y\ge md$ queda solo la región central.
En las coordenadas locales es el cuadrado indicado si $q$ es par.
Si es impar, es la unión de los rectángulos de origen
de lados $m,m+s$ y $m+s,m$.
Esto verifica la partición.

Hay $2m(q-1)$ baldosas mixtas antes del centro.
En orden impar el centro agrega $2m$, de modo que siempre hay $q(q-1)$.
Las demás tienen el perfil del segundo término de (1).
En efecto, forman por sus dimensiones la partición de $P(q,1)$
con raíz de lados $m,q-m$ y dos escaleras laterales.
Las laterales se dividen en franjas de grosor uno,
de longitudes sucesivas desde uno hasta $m-1$ o $q-m-1$.
Esto se lee en las piezas de la segunda regla y, en orden impar,
en la pieza central de lados $1,m$.

### Monotonía

En cada columna las etiquetas crecen hacia arriba.
Al pasar de la columna $j$ a la siguiente,
un contacto a altura $y$ tiene etiquetas a la izquierda y a la derecha
$$
             qd+\lceil y-(q-j)d\rceil,\qquad
             qd+\lceil y-(q-j-1)d\rceil .
$$
Se pueden tomar alturas interiores a los segmentos de contacto.
Las etiquetas de la segunda regla crecen a la derecha en la parte inferior
y la baldosa superior alcanza $qs$.
En la base de esta región, la primera etiqueta inferior
supera en uno la de la columna que tiene debajo.
En su costado izquierdo, a altura $y$ de la parte inferior,
la etiqueta de la columna vecina no supera $jd+(q-j)s$.
La primera pieza inferior tiene etiqueta
$jd+1+(q-j-1)s+d=jd+(q-j)s$.
La comparación vale en toda la altura.
No hay contacto lateral con la columna siguiente por la derecha,
pues esta se encuentra debajo.

En el centro par la etiqueta alcanza $qs$.
En el centro impar las dos primeras piezas tienen etiqueta $2md+q$.
Las demás empiezan en $2md+m+2+d$ y aumentan hacia afuera.
La primera comparación vale porque $d\ge m-1$.
En el contacto a la izquierda con la última columna,
mida la altura $z$ desde el origen local.
Si $z<m+1$, la etiqueta de la columna es
$2md+d+\lceil z-d\rceil<2md+m+2\le 2md+q$.
Si $z>m+1$, su etiqueta es a lo sumo $2md+d+m+1$,
que tampoco excede la del centro en ese contacto.
Las dos primeras piezas tienen igual etiqueta, aunque su partición no sea simétrica.
Las comparaciones reflejadas verifican el otro lado.

Para $d=m-1>0$ pueden coincidir bordes adicionales.
También se obtiene la monotonía por límite desde $d>m-1$.
En efecto, para un contacto nuevo tome una horizontal o vertical transversal
por su interior y dos puntos interiores próximos en las dos baldosas.
Con una perturbación pequeña permanecen en esas baldosas
y el tramo entre ellos sigue en la corona.
Las comparaciones sucesivas dan el orden de sus etiquetas,
que se conserva al pasar al límite.
Multiplicar por $C$ devuelve dimensiones enteras. $\square$

## 7. Controles

El [programa](corona_de_rectangulos.py) usa Python 3.12 con aserciones activas.
Para OCREX1 se generan baldosas candidatas mediante los límites de los §§2–3.
Se consultan las etiquetas disponibles sobre un segmento desde la izquierda
y junto a un segmento desde abajo, tanto en la raíz como un paso más allá.
Se comprueban las incompatibilidades locales del §5.
El [registro](corona_de_rectangulos.log) cubre 236 ternas $(q,D,C)$
con $2\le q\le11$, $q<D\le q+5$, $2\le C<D$ y $\gcd(D,C)=1$.
Se examinan 3058 raíces de etiqueta $qs-d$.
No se decide por enumeración la existencia de teselaciones.

Para OCREX2 se construyen 285 teselaciones con $2\le q\le20$,
68 en la igualdad $d=\lfloor q/2\rfloor-1$.
Se controlan áreas, inclusión en la corona, disjunción de interiores,
el perfil por su numerador y la monotonía en cada contacto.
Se cuentan 42 750 baldosas y 86 687 contactos.
Los controles no intervienen en las pruebas.

~~~sh
python3 -B corona_de_rectangulos.py | diff - corona_de_rectangulos.log
~~~
