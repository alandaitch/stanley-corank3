# Parejas y letras sueltas por medias de las dos clases

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Resultados

En una simplificación de rango tres partimos de un núcleo uniforme $Q$ de $m\ge3$ puntos.
Agregamos un conjunto no vacío $T$ de centros.
Las únicas rectas largas son ternas con un centro y dos puntos de $Q$.
Por tanto cada centro $z$ da un emparejamiento parcial de $Q$ de cardinal $c_z$.
Los emparejamientos son disjuntos en aristas.
En el §5 admitiremos también ternas dentro de $T$.

Todos los puntos tienen pesos enteros positivos, multiplicidades paralelas en el dual.
Sea $\mu$ la media de los pesos de $Q$, $B$ el mayor de ellos y $\Delta$ su amplitud.
La conclusión buscada es una O-sucesión pura para el vector $h$ de independencia
del dual de la expansión.

**Teorema candidato PSMX1.** Basta cualquiera de estas condiciones.

* Para cierto entero $c$ con $1\le c<m/2$, todos los $c_z$ pertenecen a $\{0,c\}$
  y todos los centros pesan al menos $9\Delta$.
* Si $m$ es par, para cierto $c$ con $1\le c<m/2$ todos los $c_z$
  pertenecen a $\{0,c,m/2\}$ y todos los centros pesan al menos $10\Delta$.

**Teorema candidato PSMX2.** Permitamos cualquier combinación de cardinales.
Si cada centro pesa al menos $4\Delta$, basta que los puntos de $Q$
emparejados por cada centro tengan media $\mu$ cuando haya alguno.

Se trata de una mejora de la cota sobre los pesos de los centros
de [Centros alternados](CENTROS_ALTERNADOS.md) para las familias indicadas.
Con emparejamientos arbitrarios, esa nota pide $B+4\Delta$ o $B+5\Delta$
según la paridad. Para emparejamientos perfectos ya bastaba $4\Delta$.
Aquí admitimos centros de peso muy inferior al menor de $Q$ incluso
con todos los emparejamientos parciales y muchas letras sueltas.
Por ejemplo, si $m$ es par, se pueden truncar todos los emparejamientos
de una factorización del grafo completo a $c=m/2-1$ parejas,
dar a $Q$ pesos consecutivos desde $100m$ y a los $m-1$ centros
pesos consecutivos desde $9m$.
Todos esos pesos son distintos y basta la primera condición.

## 2. La regla de comparación

Cada lista exterior de un centro ordena sus parejas de $Q$ y sus puntos de $Q$ sueltos.
Un bloque de dos puntos lleva su masa total.
Los cortes de una lista son las masas de sus prefijos de bloques,
incluidos el vacío y el total.

Ordenemos los centros y elijamos sus listas exteriores.
Basta que para cada paso desde un centro de peso $a$ al siguiente
valga una de las dos condiciones.
El sentido se puede elegir para cada paso.

* Todo corte $x$ de la primera lista encuentra en la segunda un corte en $[x,x+a]$.
* Todo corte $x$ de la primera lista encuentra en la segunda un corte en $[x-a,x]$.

Es la construcción de [Centros alternados](CENTROS_ALTERNADOS.md), §3.
En la palabra de la fila se coloca la lista exterior entre dos palabras
de centros anteriores, al principio vacías.
En la fila siguiente se conservan las palabras laterales y se incorpora
el centro recién insertado junto a la lista exterior.
En el primer caso se lo añade a su derecha y en el segundo a su izquierda.
Así todos los cortes de la palabra completa avanzan entre cero y $a$.

En efecto, para cada corte propio $x$ y masa total previa $D$
se usa el rectángulo de anchuras $x,D-x$.
Los avances indicados garantizan que la sección siguiente contiene la anterior.
Cada sección se repite en una losa del espesor del centro.
La losa nueva se añade debajo, trasladando la construcción previa ese espesor.
Las esquinas al final de la losa tienen el grado requerido
y la serie resulta por borrado y contracción en cada paso.

Para la entrada, abramos las parejas de la primera lista en letras.
Si sus cortes individuales son $x_i$ y su masa total es $D$,
la construcción uniforme de [Reducción de pesos](REDUCCION_PESOS.md), §5,
usa las cajas de anchuras
$$
                 (x_i,D-x_j,x_j-x_i),\qquad 0<x_i<x_j<D .
$$
La proyección en las primeras dos coordenadas cabe en la primera sección
porque alguna frontera del intervalo cerrado $[x_i,x_j]$ o algún corte interior
sobrevive al cerrar las parejas.
No se pierden dos cortes consecutivos.

### Equilibrio de una lista

Llamaremos alta a una disposición de una lista de amplitud $d$ y media $v$
si la masa de sus primeros $j$ elementos está entre $jv$ y $jv+d$
para todo $j$.
Una disposición baja admite diferencias entre $-d$ y cero.
Siempre existen.
Al restar la media, mantenga la suma parcial en $[0,d]$.
Si quedan ambos signos y no cabe ningún término positivo,
cabe cualquier negativo porque la amplitud no supera $d$.
Si queda un signo, se llega al cero final de forma monótona.
Invierta para el orden bajo.

## 3. Igual número de parejas parciales

Fijemos las filas con $c$ parejas y $u=m-2c$ letras sueltas, donde $c,u>0$.
Usaremos un patrón común de posiciones para las parejas y las sueltas.
En cada prefijo con $p$ parejas y $s$ sueltas pongamos
$$
                       \alpha=p/c,\qquad \beta=s/u .
$$
Fijemos $\lambda=1$ o, si $u$ es par, $\lambda=2$.
Podemos exigir
$$
             0\le\alpha-\beta\le \frac1c+\frac{\lambda}{u}.             \tag{1}
$$
Además las sueltas se programan en tandas de $\lambda$ posiciones consecutivas.
En efecto, si $\alpha-\beta\ge\lambda/u$, coloque una tanda de sueltas.
Si no, coloque una pareja.
En el primer caso quedan suficientes sueltas, pues $\alpha\le1$.
En el segundo, mientras falten bloques, quedan parejas,
pues $\alpha=1$ y $s<u$ implicarían $\alpha-\beta\ge\lambda/u$.
El margen se verifica en cada paso, incluso dentro de las tandas.
Las sueltas siguen siendo bloques individuales.

Sea $P_z$ la masa de los $2c$ puntos emparejados por $z$.
Prepare filas altas y bajas usando el equilibrio del §2
independientemente en las dos listas de cada fila.
La masa de un prefijo de la fila alta está entre
$$
        R_z=\alpha P_z+\beta(m\mu-P_z)
        \quad\text{y}\quad R_z+3\Delta .
$$
Las amplitudes de las parejas y las sueltas son a lo sumo $2\Delta$ y $\Delta$.
Una fila baja tiene en el mismo patrón masas entre $R_z-3\Delta$ y $R_z$.

Ordene los centros alternando entre filas altas y bajas,
de forma que cada alta tenga $P_z$ al menos igual al de cada baja.
Se puede comenzar por una alta o por una baja, usando los mayores valores
en los puestos altos y los menores en los bajos.
Para una comparación de una alta $H$ y una baja $L$,
$$
 \begin{aligned}
 R_H-R_L
    &=(\alpha-\beta)(P_H-P_L),\\
 0\le P_H-P_L &\le \min(2c,u)\Delta .
 \end{aligned}
$$
La segunda cota usa alternativamente los puntos emparejados o sus complementos.
De (1) resulta
$$
                 0\le R_H-R_L\le(2+\lambda)\Delta .
$$
Por tanto, para cada prefijo, la masa alta menos la baja
está entre cero y $(8+\lambda)\Delta$.
Cada paso usa los cortes de igual índice.
Con $\lambda=1$ se obtiene $9\Delta$ sin restricción de paridad.

Dejemos al final los centros con emparejamiento vacío.
Al primero se le asigna la lista anterior abriendo las parejas.
Todas las demás listas vacías de parejas repiten esa palabra individual.
Si solo hay centros de ese tipo cualquier palabra común sirve.
Esto prueba la primera parte de PSMX1.

## 4. Perfectos y cambios de cardinal

En la segunda parte de PSMX1 usaremos primero los emparejamientos perfectos
y luego los de cardinal $c$ con $\lambda=2$.
Terminaremos con los vacíos como antes.
Las filas perfectas alternan entre altas y bajas sobre las parejas.
En cada corte de $j$ parejas, la diferencia con $2j\mu$
está entre cero y $2\Delta$ para las altas, y entre $-2\Delta$ y cero para las bajas.
Así basta $4\Delta$ entre ellas.

Si hay filas perfectas y de cardinal $c$, tomemos para primera de cardinal $c$
una fila que maximice $P_z$ si el máximo alcanza $2c\mu$.
En ese caso hagámosla alta.
En caso contrario usemos una que minimice $P_z$ y hagámosla baja.
La alternancia del §3 admite ambas elecciones.
La última fila perfecta tendrá el signo opuesto a esa primera fila parcial,
eligiendo el signo inicial de las perfectas como corresponda.

En la fila de cardinal $c$, para un prefijo de $j$ puntos contados individualmente,
$$
                  R_z-j\mu=(\alpha-\beta)(P_z-2c\mu).
$$
El segundo factor tiene valor absoluto a lo sumo $\min(2c,u)\Delta$.
Por (1) esta diferencia tiene valor absoluto a lo sumo $4\Delta$.
Tiene el signo querido y el error de equilibrio de la fila,
también del signo querido, es a lo sumo $3\Delta$.
Como las tandas de sueltas tienen dos posiciones,
todo prefijo de la fila perfecta encuentra en la parcial
un prefijo con igual número de puntos.
Sus masas se comparan en el sentido requerido con diferencia de a lo sumo $9\Delta$.
Entre filas de cardinal $c$ sirven los $10\Delta$ del §3.
Esto termina PSMX1. $\square$

### Media común con cardinales arbitrarios

Para PSMX2 ordene los centros por $c_z$ no creciente y alterne entre altos y bajos.
En cada fila ponga primero todas las parejas, luego todas las sueltas.
Los cortes medidos en cantidad de puntos sobreviven de una fila a la siguiente,
pues solo se van abriendo posiciones de parejas.
No se exige identidad de los puntos de esas posiciones entre filas.

Cada lista de parejas no vacía tiene media $2\mu$
y cada lista de sueltas no vacía tiene media $\mu$.
Equilibre ambas por separado, en el mismo sentido.
En cada prefijo de $j$ puntos el error respecto de $j\mu$
es de valor absoluto a lo sumo $2\Delta$, con el signo correspondiente.
Al terminar las parejas el error es cero, antes de empezar las sueltas.
De una fila a la siguiente hay entonces un avance o retroceso de a lo sumo $4\Delta$
y un mismo sentido para todos los cortes.
Esto demuestra PSMX2. $\square$

## 5. Centros de peso común

**Corolario candidato PSMX3.**
Supongamos que todos los centros tienen un mismo peso $a\ge9\Delta$
y que la cantidad de ternas mixtas es múltiplo de $|T|$.
No se piden cardinales iguales de los emparejamientos.
Entonces vale la conclusión.
Cuando $|T|\ge4$ también se admiten ternas internas en $T$,
sin rectas de cuatro o más puntos.

Para verlo, redistribuyamos las parejas de $Q$ entre los centros.
Si dos emparejamientos difieren en al menos dos aristas en cardinal,
su unión se descompone en caminos y ciclos alternantes.
Algún camino usa una arista más del mayor.
Al intercambiar los colores en ese camino, ambos siguen siendo emparejamientos,
y la suma de cuadrados de los cardinales baja estrictamente.
Al terminar, por divisibilidad todos tienen el mismo cardinal.

Esto no cambia la serie buscada.
Cada terna mixta de pesos $a,x,y$ resta respecto al caso de parejas ordinarias
$$
            t^{N-a-x-y}[a]_t[x]_t[y]_t,\qquad
            [v]_t=1+t+\cdots+t^{v-1},
$$
donde $N$ es la masa total.
Es el aporte del soporte de esos tres puntos que deja de generar rango tres.
La corrección no depende de cuál de los centros de peso $a$ intervino.
Las rectas internas se mantienen en la redistribución.
En el caso sin ternas internas basta PSMX1, o la alternancia de perfectas del §4.

Si hay ternas en $T$, use [Dos bandas](CENTROS_DOS_BANDAS.md), §§2–3.
En orden de inserción alterne las filas exteriores comenzando por una baja.
Al haber igualado cardinales, eso vale para las parciales, perfectas o vacías.
Con $j$ centros anteriores quedan $\lfloor j/2\rfloor$ letras de peso $a$
a la izquierda y $\lceil j/2\rceil$ a la derecha.
Estas cantidades crecen de a una en el lado requerido.
Podemos agrupar en cada palabra lateral parejas disjuntas de esas letras
porque cada corte antiguo, medido desde el extremo exterior,
encuentra uno nuevo en la misma posición o una unidad después.
Una unidad mide $a$.
Así se mantienen las ventanas, usando el extremo opuesto para la palabra derecha.

Es suficiente insertar tantas parejas laterales como ternas internas haya en $T$.
Cada pareja en una fila resta el mismo término de soporte con pesos $a,a,a$
y estas restas se suman porque los bloques son disjuntos en la fila.
Las parejas laterales se cuentan sin asignarlas a ternas reales.
Solo se reproduce la frecuencia global.
La capacidad total para esas parejas es
$$
 \sum_{j=0}^{|T|-1}\left(\lfloor j/4\rfloor+\lfloor (j+1)/4\rfloor\right).
$$
Para cuatro centros es uno y dos ternas internas compartirían una pareja.
Para cinco es tres y basta por la cuenta de parejas.
Para seis es cinco y alcanza $6\cdot5/6$.
Desde seis, al pasar de $m'$ a $m'+1$ centros la capacidad aumenta
en $\lfloor m'/4\rfloor+\lfloor(m'+1)/4\rfloor$.
Es al menos $m'/3$ para $m'\ge6$, por los cuatro restos módulo cuatro.
Así se alcanza la cota $|T|(|T|-1)/6$ desde seis.
Esto demuestra PSMX3. $\square$

## 6. Controles

El [programa](parejas_y_sueltas_por_medias.py) requiere Python 3.10
o posterior con aserciones activas.
Véase el [registro](parejas_y_sueltas_por_medias.log).

~~~sh
python3 -B parejas_y_sueltas_por_medias.py | diff - parejas_y_sueltas_por_medias.log
~~~

Se formaron las cajas del núcleo uniforme y se añadieron las losas de los centros.
El control verificó la proyección inicial y 72 016 ventanas entre losas.
Calculó el numerador de la unión de cajas por barrido en la tercera coordenada
y lo comparó con el de las rectas originales, antes de redistribuir parejas.
Se comprobaron 478 ideales con 102 624 maximales.
En 202 ejemplos todos los centros pesaban menos que cualquiera de los puntos del núcleo.

* Para PSMX1 se truncaron emparejamientos por el método del círculo,
  con $3\le m\le17$. Se probaron 256 ejemplos de la primera parte y 112 de la segunda.
  En estos últimos la primera parcial fue alta 97 veces y baja 15 veces.
* Para PSMX2 se probaron 60 sistemas de emparejamientos bipartitos de tamaños variables,
  con dos pesos simétricos alrededor de la media y un posible punto adicional de peso medio.
* Para PSMX3 se hicieron 180 intercambios en 50 ejemplos.
  Se usaron centros numerados de uno a $|T|$ con ternas internas dadas por la suma
  binaria nula de sus números, en total 539 ternas.
