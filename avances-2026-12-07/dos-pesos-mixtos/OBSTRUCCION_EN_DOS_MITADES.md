# Obstrucción a la propagación por secciones de espesor fijo

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Modelo

Se consideran los datos de [Dos mitades de rayos](DOS_MITADES_DE_RAYOS.md),
§1, con $q\ge2$ y masas enteras positivas $D,C$.
Aquí se investiga solamente la ampliación por $q$ secciones de espesor $C$,
con la primera sección igual a $P(q,D)$, la serie prescrita en cada sección
y la proyección requerida en ese teorema.
Se permiten secciones posteriores impuras y cualquier orden de sus esquinas.
No se presupone la construcción por dos mitades.

Divida las longitudes por $C$ y escriba $d=D/C$, $s=d+1$.
La fila $t$ tiene masa previa $M_t=qd+t$, para $0\le t<q$.
Sus esquinas son pares de lados $(x,y)$ estrictamente crecientes en $x$
y estrictamente decrecientes en $y$.
Use los extremos auxiliares $(0,M_t)$ y $(M_t,0)$.
La edad de una esquina es $a=M_t-x-y$ y el hueco entre
$(x,y),(x',y')$ consecutivas es $M_t-x-y'$.
Las edades de los extremos son cero.
Los huecos son estrictamente mayores que ambas edades adyacentes.

Se imponen las siguientes condiciones.

1. Las edades son no negativas.
   Toda esquina de edad positiva se conserva de la fila anterior con idénticos lados.
   En la fila cero todas tienen edad cero.
   Por tanto las edades son enteras.
2. Los huecos son $q$ copias de $d$, una de $t$ si $t>0$,
   y una copia de cada edad positiva, con multiplicidades.
3. Las esquinas caben en la escalera $P(q,s)$.
   Cada una satisface $x\le is$, $y\le(q-i)s$ para algún $1\le i<q$.

Estas condiciones son necesarias para la construcción por secciones indicada.
En efecto, en un ideal puro una esquina de grado inferior al máximo
tiene que continuar en la losa superior.
Como las secciones crecen por inclusión, continúa como esquina.
La condición inicial asegura que las edades se midan en unidades enteras.
No consideramos una primera fila impura con herencias del núcleo.
La condición de huecos expresa la igualdad de numeradores,
por [Secciones impuras](SECCIONES_IMPURAS.md), §§2–3.
Se exige esa igualdad en cada fila, además de la pureza global.

**Teorema candidato ODMX1.**
Suponga $d>2$ y $2d$ no entero.
Si existen filas que cumplen 1–3, entonces
$$
                         q\le 2\lfloor d\rfloor+4 .                  \tag{1}
$$
En este régimen, la cota de DMREX1 es exacta para el modelo.
En efecto, (1) equivale a $d\ge\lceil q/2\rceil-2$,
y DMREX1 da la suficiencia con inclusión entre filas.

**Teorema candidato ODMX2.**
Si $d$ es entero positivo, se obtiene la conclusión de DMREX1
para todo $q$ sin la cota sobre $d$.

Por ejemplo, con $q=9$ se excluye la ampliación en este modelo para $D=7,C=3$.
Se admite para $D=6,C=3$ por ODMX2 y para $D=9,C=3$ por DMREX1.
ODMX1 no excluye otras representaciones del mismo vector.
No se decide aquí el caso general de cocientes semienteros no enteros.

## 2. Distancias entre esquinas heredadas

Para probar ODMX1 escriba $d=f+\varepsilon$ con $f=\lfloor d\rfloor\ge2$,
$0<\varepsilon<1$ y $2\varepsilon\ne1$.
Suponga $q\ge2f+5$.
Trabajaremos en la última fila, $t=q-1>d$, y usaremos la anterior.

En cualquier fila la mayor edad es estrictamente menor que $d$.
En efecto, si fuera al menos $d$, necesitaría dos huecos mayores.
Solo el hueco especial de masa $t$ podría servir.
Por tanto toda edad es a lo sumo $f$.

Para dos esquinas de edades positivas de una misma fila $t$, en el orden de lectura,
considere $L=M_t-x-y'$, aunque no sean consecutivas.
En la fila anterior conservan los mismos lados.
Allí $L-1$ es la suma de los huecos entre ambas, menos las edades interiores.
Cada uno de esos huecos es a lo sumo $L-1$, por monotonía de los lados.
Si $L-1<d$, todos ellos son enteros.
Concluimos que
$$
               L-1<d\quad\Longrightarrow\quad L\text{ es entero}.   \tag{2}
$$
En particular, dos esquinas de edad positiva no pueden compartir un hueco $d$.

## 3. Recorrido desde los extremos

Corte la última fila por su único hueco de masa $q-1$.
Lea cada lado desde su extremo auxiliar hasta el corte.
Para el lado derecho invierta la lista e intercambie las coordenadas.
Los huecos que se recorren son $d$ o enteros $u$ entre uno y $f$.

En un lado ponga $r=s\lceil x/s\rceil-x$.
Se inicia en $x=r=0$.
Para una esquina de edad $a$, la condición de proyección equivale a
$$
                           0\le r\le 1+a,
$$
pues $y=qs-1-x-a$ en la última fila.
Si se avanza por un hueco $g$ hasta una esquina de edad $b$,
la abscisa crece $g-b$.

* Para un hueco entero $u$ se tiene $r'=r-u+b$.
  En efecto, $0<u-b<s$ y, si se sumara $s$ para evitar un valor negativo,
  se obtendría $r'\ge s-u+b>1+b$.
* Para el hueco $d$ se tiene $r'=r+1+b$ o $r'=r+1+b-s$.
  Por (2), $a=0$ o $b=0$, luego $r+1+b\le f+2<2s$.

Hasta la primera resta de $s$ el valor de $r$ es entero.
Para que ocurra esa primera resta se necesita $r+1+b=f+2$.
Quedan exactamente dos posibilidades para el paso.

* $a=0$, $r=1$ y $b=f$.
* $a=f$, $r=f+1$ y $b=0$.

En ambos casos resulta $r'=1-\varepsilon$.
Afirmamos que este paso siempre termina el lado.
No puede seguir un hueco entero $u$ hacia edad $c$, porque $u-c\ge1>r'$.
En el primer caso, un hueco $d$ exigiría $c=0$ por (2).
Entonces $1<r'+1<2<s$, fuera de la proyección.
En el segundo caso, si sigue un hueco $d$ se requiere $c=f$,
pues con $c<f$ se tendría $1+c<r'+1+c<s$.
Con $c=f$ se necesita $r'+1+f\ge s$, es decir, $\varepsilon\le 1/2$.
De este modo dos esquinas de edad $f$ estarían separadas
por dos huecos $d$ y una esquina de edad cero.

Para excluir la última posibilidad, esas dos esquinas tendrían distancia $2d-1$
en la fila anterior y allí sus edades serían $f-1>0$.
Entre ambas se necesitan por lo menos dos huecos $d$,
porque $2d-1$ y $2d-1-d$ no son enteros.
Una esquina de edad cero separa cualquier distancia en dos que suman la original.
Si hubiera una de ellas entre el primer y el último hueco $d$,
cada distancia parcial sería al menos $d$ y sumarían al menos $2d$.
Por tanto esos huecos solo tienen esquinas interiores de edad positiva entre ellos.
Por (2), el primero sale de una esquina de edad cero y el último llega a otra.
Desde cada una de las dos esquinas originales hasta la correspondiente de edad cero
la distancia es mayor que $f-1$.
La parte central mide al menos $d$.
La distancia total supera $2(f-1)+d$.
Como $d<f+1\le2f-1$, resulta mayor que $2d-1$, imposible.

En el recorrido de un lado, escriba $x=md+h$ después de $m$ pasos de hueco $d$.
Las reglas muestran que $h$ es entero y $m-h=r$ hasta la primera resta de $s$.
Si la hay, es terminal y $m-h=r+s=f+2$.
Sin resta se tiene $m-h\le f+1$.
En cualquier caso $h\ge m-f-2$.

Al juntar ambos lados, las abscisas finales medidas desde sus respectivos extremos
suman $M_{q-1}-(q-1)=qd$.
Los dos valores de $m$ suman $q$, así que los de $h$ suman cero.
Resulta $0\ge q-2f-4$, contradicción. Esto prueba ODMX1. $\square$

## 4. Cuando el cociente es entero

Pruebo ODMX2. Para $d$ entero positivo y $1\le j<q$, escriba
$$
          \ell_j=\lceil jd/s\rceil,\qquad
          \rho_j=\ell_j s-jd,\qquad
          u_j=\max(0,t-q+\rho_j).
$$
Así $\rho_j$ es el resto de $j$ al dividir por $s=d+1$.
Se tiene $0\le\rho_j\le\min(j,d)$ y $u_j<d$.
Cuando $u_j>0$ valen $\rho_j\ge2$ y $u_{j-1}=u_j-1$.

En cada fila, ordene los índices $j$ de menor a mayor.
Para cada uno use la esquina principal
$$
                (jd,(q-j)d+t-u_j).
$$
Si $u_j>0$ inserte justo antes la auxiliar
$$
                ((j-1)d+u_j,(q-j+1)d+t-u_j).
$$
Al final, si $t>0$ agregue $((q-1)d+t,d)$.
Para $t=0$ se obtiene $P(q,d)$.

La principal cabe bajo el corte $\ell_j s$,
pues $t-u_j\le q-\rho_j$.
Para la auxiliar se tiene $\ell_j\ge2$,
ya que $j\ge2$ y $\rho_j\ge2$ implican $d\ge2$.
La abscisa de la auxiliar es a lo sumo
$(j-1)d+\rho_j-1=(\ell_j-1)s$.
Su ordenada es $(q-\ell_j)s+d$, así que sirve ese corte anterior.
La esquina final cabe bajo $(q-1)s$.

La lista es estricta.
Desde la principal anterior hasta la auxiliar los lados varían en $(u_j,-1)$.
De la auxiliar a su principal varían en $(d-u_j,-d)$.
Sin auxiliar, el avance es $d$ y el descenso $d-u_{j-1}>0$,
con $u_0=0$ en el extremo inicial.
El paso final tiene avance $t$ y descenso $t-u_{q-1}>0$.

El hueco antes de una auxiliar vale $u_j$, igual a la edad de su principal.
El hueco antes de cada principal vale $d$.
Al final se agregan $t$ si es positivo y siempre $d$.
Esto verifica el balance por fila.
Las principales crecen en ordenada y se mantienen fijas cuando su edad es positiva.
Las auxiliares crecen en abscisa desde su aparición y mantienen la ordenada.
La última esquina también crece y las de edad positiva son siempre heredadas.
Se obtienen inclusión, pureza y la serie, como en DMREX1.
Multiplicar las longitudes por $C$ devuelve coordenadas enteras.
Esto prueba ODMX2. $\square$

En DMREX2, por tanto, se puede exigir la cota de inserción
solo en los pasos donde el peso nuevo no divide la suma de los anteriores.

## 5. Controles

El [programa](obstruccion_en_dos_mitades.py) usa Python 3.12 y aserciones activas.
En ODMX1 se comprueban las condiciones locales para los 396 cocientes
de parte entera entre dos y diez y denominador reducido entre tres y doce.
Para la distancia $2d-1$ en la fila anterior se permiten todos los huecos enteros
y los huecos $d$ que no unan dos esquinas viejas.
Se comprueba la imposibilidad de enlazar las dos edades $f-1$.
En los nueve semienteros de las mismas partes enteras el enlace local sí existe.
Esto no decide la existencia de filas completas en esos casos.

Se recorren las transiciones permitidas de un lado de la última fila.
Se guarda la edad, el residuo y si se acaba de pasar
desde una esquina de edad $f$ por un hueco $d$.
En cada estado solo interesa el mayor $m-h$ alcanzado,
pues al prolongar el recorrido se suma una cantidad independiente de su valor.
No se exige balance global entre las edades y los huecos.
Se comprueba la cota $f+2$ en los 13 200 estados visitados.

Para ODMX2 se usa [el programa de PRYX](propagar_en_rayos.py)
en la entrada de dos rayos y la verificación global por barrido de cajas.
El [registro](obstruccion_en_dos_mitades.log) cubre 262 ampliaciones,
75 de ellas fuera de la cota de DMREX1.
Se comprobaron las inclusiones, el balance, la proyección y la serie completa.
Se contaron 119 095 sitios entre todos los sistemas de órdenes dos a veinte.
Son identidades numéricas sin exigir planos en cada orden ensayado.
Los controles no intervienen en las pruebas.

~~~sh
python3 -B obstruccion_en_dos_mitades.py | diff - obstruccion_en_dos_mitades.log
~~~
