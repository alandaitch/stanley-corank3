# Dos parejas en un extremo para soportar cardinalidades arbitrarias

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Resultado

En una geometría simple de rango tres sean $T,Q$ dos conjuntos disjuntos
que particionan los puntos.
En $T$ hay $n\ge2$ puntos de peso común $a$ y se permiten rectas arbitrarias.
En $Q$ hay uno o más puntos de pesos en $[M,M+\Delta]$.
Los pesos son enteros positivos.
Toda recta de al menos tres puntos que toca $Q$ debe ser una terna
con dos puntos de $Q$ y uno de $T$.
Así cada punto de $T$ da un emparejamiento parcial de $Q$.
No pedimos ningún patrón en las cardinalidades de estos emparejamientos.

**Teorema candidato DPUEX1.** Si
$$
                       a\ge 4\Delta,\qquad M\ge4a+8\Delta ,             \tag{1}
$$
el vector $h$ de independencia del dual de la expansión es una O-sucesión pura.
Puede exceptuarse de la condición de pesos un punto cualquiera de $Q$.

Se invierte el orden de los conjuntos respecto de
[Parejas y letras sueltas](PAREJAS_Y_SUELTAS_POR_MEDIAS.md).
Aquí serán los puntos de $Q$ los que se inserten sobre $T$.
En esa orientación [Dos órdenes](DOS_ORDENES_CENTROS.md) trata también
ternas con dos puntos de $T$ y exige, entre otras cosas,
que las sumas de pesos de igual cantidad de letras de $Q$ difieran en
a lo sumo $a$ si se usan a lo sumo $n$ letras y se excluye la última.
La nueva cota de amplitud para nuestra clase de incidencias no depende de $n$.

Por ejemplo, tome $n\ge9$, $2n+1$ puntos de $Q$ de pesos consecutivos
desde $M=48n$, y $a=8n$.
Tras excluir el último punto en orden de peso,
la diferencia entre las sumas de los $n$ mayores y de los $n$ menores
es $n^2$, que supera $a$ desde $n=9$.
Se cumple (1) con $\Delta=2n$.
Se pueden elegir emparejamientos de los $n$ cardinales de uno a $n$
truncando $n$ rondas distintas del método del círculo.

## 2. Filas y zonas

Inserte primero el conjunto $T$ y luego los puntos de $Q$
por peso no decreciente, dejando al final el posible punto exceptuado.
En la fila $m$ se inserta el punto siguiente de $Q$ sobre los $m$ ya insertados.
La fila lleva las $n$ letras de $T$ y las $m$ de $Q$.
Cada terna que se completa obliga a agrupar una letra de $Q$ con una de $T$.
Es una pareja real. Las demás letras quedan sueltas.

Los cortes de una palabra ordenada de bloques son las masas de los prefijos,
incluidos cero y total. Para pasar a la fila siguiente,
sea $w$ el peso del punto insertado por la fila anterior.
Cada corte anterior $x$ debe encontrar un corte nuevo en $[x,x+w]$.
Como las masas totales aumentan en $w$, podemos leer ambas filas al revés.
El criterio de [zonas](G2_CON_PESOS.md) es inmediato.
Una ventana que falla debe quedar estrictamente dentro de un bloque nuevo.
Las letras sueltas pesan a lo sumo $w$.
Una pareja real de peso $u+a$, formada con una letra de $Q$ de peso $u\le w$,
que empieza en $s$, exige que ningún corte viejo esté en
$$
                  (s,s+u+a-w)\subseteq(s,s+a).                         \tag{2}
$$
Por tanto basta verificar la zona de la derecha.
En un extremo de la fila la pareja real siempre es segura,
leyendo desde ese extremo, pues toda letra pesa al menos $a$.

En las filas con $m\ge n+1$ usaremos a veces parejas ficticias.
Consisten en agrupar una letra de $T$ y una de $Q$ que estaban sueltas.
En la palabra real se abren esas parejas y aparecen sus cortes interiores.
Se comprobará expresamente que no caen en las zonas prohibidas de la fila siguiente.

### Equilibrio

Una lista de amplitud a lo sumo $d$ y media $v$ se puede ordenar
de manera que las masas de los primeros $i$ términos menos $iv$
queden en cualquier intervalo cerrado de longitud $d$ que contenga cero.
Basta restar la media. Si quedan términos de ambos signos y no cabe
ningún positivo sin salir del intervalo por arriba, cabe cualquier negativo.
De otro modo la diferencia entre un positivo y un negativo excedería $d$.
Cuando queda un solo signo se llega monótonamente al cero final.
En las fórmulas para una lista vacía se entiende que su único prefijo pesa cero.

## 3. Los primeros sitios

Hasta $m=n+1$ inclusive aplique los sitios fijos de
[Dos órdenes](DOS_ORDENES_CENTROS.md), §3.
Hay $n+1$ posiciones, una para cada letra de $Q$ que pueda aparecer en esas filas.
Una letra ocupa su posición desde su llegada.
Las posiciones correspondientes a letras que no lleguen pueden quedar vacías.
En cada fila se pone una letra de $T$ en cada posición salvo una,
elegida entre las que no requieren pareja real.
Se realizan las parejas reales y el resto de las letras quedan sueltas
en su posición. Las identidades de las letras de $T$ libres son irrelevantes.

Al pasar de fila, para una pareja real nueva lea desde el extremo
que no deja antes de su posición la letra de $Q$ recién llegada.
El corte de entrada a esa posición en la palabra vieja difiere del nuevo
en cero o en $\pm a$, por la única omisión.
Ningún corte viejo cae en la zona abierta de longitud $a$ desde la entrada nueva.
En efecto las separaciones sucesivas entre cortes viejos son $a$
o al menos $M\ge2a$.
Esta verificación permite elegir de antemano cualquier orden de las posiciones,
así como la omisión y el orden dentro de cada posición para $m=n+1$.

## 4. Dos formas alternadas

En toda fila con $m\ge n+1$ complete a $n$ parejas, entre reales y ficticias.
Esto es posible porque las parejas reales son disjuntas y $m\ge n$.
Habrá $m$ bloques antes de abrir las ficticias,
cada uno con una letra de $Q$.
Denote por $P$ una pareja y por $U$ una letra de $Q$ sola.
Dentro de las parejas ficticias de una fila H se escribe primero
la letra de $T$ y luego la de $Q$.
En las filas L se usa el orden contrario.

Para $m=n+1$ se usa H especial, con $n$ parejas y después un $U$.
El equilibrio de esta fila se calcula antes de fijar los sitios de §3.
Desde $m=n+2$ alterne empezando por L las siguientes formas.
$$
                \mathrm L=UU\ R\ PP,\qquad
                \mathrm H=PP\ R\ UU .
$$
El tramo $R$ consta de $m-4$ bloques de los que $n-2$ son parejas.
Los extremos se eligen arbitrariamente con los tipos dados entre los bloques disponibles.
Para las dos formas ordinarias equilibre las masas completas de $R$
como en §2, con los respectivos intervalos de error
$$
 \begin{aligned}
 I_{\mathrm H}&=[-a/2+3\Delta/2,\ a/2+5\Delta/2],\\
 I_{\mathrm L}&=[-a/2-5\Delta/2,\ a/2-3\Delta/2] .
 \end{aligned}                                                       \tag{3}
$$
Son de longitud $a+\Delta$ y contienen cero.
En la primera L el tramo $R$ solo lleva parejas.
Usamos allí el intervalo más estrecho $[-\Delta/2,\Delta/2]$,
contenido en el suyo por (1).
En la H especial dejamos dos parejas al principio en cualquier orden
y equilibramos las $n-2$ siguientes también en ese intervalo estrecho.
No se alteran las posiciones que elegimos de antemano en §3.

### Diferencias suficientes

Para cada pareja real nueva compare su inicio en la fila nueva
con el corte en la vieja dado por el mismo número $i$ de bloques previos,
antes de abrir las ficticias.
En todas las fórmulas siguientes $g$ será la masa del prefijo H
menos la masa del prefijo L, para ese $i$.

* De H a L basta $a\le g\le M$.
  El corte viejo queda al menos $a$ después del nuevo.
  El corte viejo inmediatamente anterior está a distancia al menos $M$
  del viejo considerado, incluso tras abrir las ficticias de H.
* De L a H basta $0\le g\le M-a$.
  El corte viejo no pasa del inicio nuevo.
  El siguiente corte viejo está a distancia al menos $M$
  del considerado, aun tras abrir las ficticias de L.

En ambos casos queda libre la zona (2).

### Transición desde la H especial

Para $2\le i\le n$, compare los prefijos con $i$ bloques.
Hay exactamente dos letras más de $T$ en H que en L.
Al reemplazar las $n-2$ parejas equilibradas de cada fila por la media de su tramo,
la diferencia de las contribuciones de $Q$ es afín en $i$.
En $i=2$ vale en valor absoluto a lo sumo $2\Delta$.
En $i=n$ se comparan todos los puntos anteriores salvo el último de H
con los de la fila siguiente salvo los dos últimos de L.
La diferencia compara dos sumas de dos pesos, incluyendo el punto recién añadido.
De nuevo su valor absoluto es a lo sumo $2\Delta$.
Sumando los errores de los dos tramos obtenemos $|g-2a|\le3\Delta$.
Por (1) esto basta.
La última pareja en L está en un extremo y las dos primeras posiciones son $U$.

## 5. Transiciones ordinarias

Sean $m$ y $m+1$ los números de bloques de la fila vieja y la nueva.
Para $2\le i\le m-2$ escriba $k=i-2$, $p=m-4$.
Al sustituir el interior de cada fila por su media,
las contribuciones de $Q$ a los dos prefijos difieren en valor absoluto
en a lo sumo $3\Delta$.

En efecto, la diferencia es afín en $k$.
En $k=0$ se comparan dos sumas de dos pesos.
Para $p>0$ en $k=p$ se comparan todos los puntos de $Q$ de la primera fila
salvo sus dos últimos, con los de la segunda salvo sus dos últimos
y una copia de la media de los pesos de $Q$ de su interior.
Al pasar a complementos y contar también la letra recién llegada
la diferencia compara dos sumas de tres cantidades de $[M,M+\Delta]$.
Para $p=0$ solo se requiere $k=0$.

Antes de contar errores, la contribución de $T$ es $2a$ a favor de H
en los dos primeros bloques.
En los interiores se compara la misma cantidad $n-2$ de parejas,
a lo largo de $p$ o $p+1$ bloques.
En el prefijo de $k$ bloques la fila vieja lleva una ventaja de entre cero y $a$,
porque si $p>0$ esa diferencia tras promediar es
$$
                 \frac{k(n-2)a}{p(p+1)} .
$$
El error de equilibrio de H menos el de L está en
$[-a+3\Delta,a+5\Delta]$ por (3).
Así resulta
$$
 \begin{array}{ll}
    a\le g\le4a+8\Delta\le M         & (\mathrm H\text{ a }\mathrm L),\\
    0\le g\le3a+8\Delta\le M-a       & (\mathrm L\text{ a }\mathrm H).
 \end{array}
$$

En el paso de H a L solo queda verificar $i=m-1$ y el extremo final.
Para $i=m-1$, la fila vieja omite el último $U$ y la nueva sus dos últimas parejas.
Se obtiene $|g-2a|\le2\Delta$ por complementos.
El extremo final es seguro.
Para el paso de L a H solo falta el extremo inicial y $i=1$.
En este último, $|g-a|\le\Delta$ basta.
Esto cubre todas las parejas reales.

### Entrada y cierre

La primera fila tiene las $n$ letras individuales de $T$.
La restricción monocroma tiene un ideal puro por el resultado de corrango tres
para simplificaciones, seguido de la dilatación por $a$,
como en [Marcas por discrepancia](MARCAS_POR_DISCREPANCIA.md), §5.
Si no genera rango tres se usa el vacío.
Antes de dilatar, cualquier caja maximal tiene anchuras positivas
de suma $n$ y proyecta en la escalera de $n$ unidades.
Por tanto la primera fila recibe la proyección de ese ideal.
A partir de cada palabra real se toma su escalera en dos variables
en una losa del espesor del punto insertado, por debajo del ideal anterior.
Las ventanas verificadas garantizan la inclusión de las proyecciones.
Las esquinas al final de cada espesor tienen el grado requerido.
Borrado y contracción dan la serie por cada inserción.
Esto demuestra DPUEX1. $\square$

## 6. Dos intervalos de pesos

Volvemos a las incidencias del §1 y permitimos que los pesos de $T$
varíen en $[a,b]$, con $b=a+\eta$.
Pedimos ahora que para cualquier orden de sus letras individuales
la restricción a $T$ tenga un certificado
cuya proyección entre en la escalera de esa palabra.
En rango menor que tres se admite el vacío.
En particular basta que $T$ sea uniforme, por la construcción de
[Reducción de pesos](REDUCCION_PESOS.md), §5.

**Teorema candidato DPUEX2.** Para pesos enteros positivos basta que
$$
              \eta\le a/10,\qquad \Delta\le a/10,\qquad M\ge25a.        \tag{4}
$$
Se admite de nuevo un punto exceptuado en $Q$, que irá al final.
Las cardinalidades de los emparejamientos siguen siendo libres.

Usaremos el orden de inserción de §2.
Si se llega a la fila $m=1$, elija la palabra de la fila cero
borrando la única letra de $Q$ en la palabra de esa fila uno.
Si estaba en pareja real queda la letra de $T$.
Así cada corte inicial encuentra un corte al mismo nivel
o incrementado en el peso de la letra recién añadida de $Q$.
Si solo hay un punto de $Q$ no hace falta transición alguna.

### Convenios comunes

En la fila $m\ge1$ complete a $\min(m,n)$ parejas,
emparejando ficticiamente letras libres.
Cada bloque principal contiene exactamente una letra de $Q$.
Podrá tener también su compañera en $T$ y en §9 hasta dos letras adicionales de $T$.
Los sobrantes de $T$ serán tramos al principio o al final de la palabra.
Las parejas reales no se desarman nunca y las ficticias siempre se abren.

Las filas son H si $|m-n|$ es impar, L en caso contrario.
En H las letras de $T$ de cada bloque principal se ponen delante de la de $Q$,
en L detrás. La compañera de la pareja queda junto a $Q$.
Por tanto en H el último bloque efectivo de cada bloque principal
tiene masa al menos $M$, y en L lo mismo vale para el primero.

Se verifica la zona (2) con $b$ en lugar de $a$.
Antes de la pareja real nueva correspondiente al bloque principal de índice $i+1$,
sea $s$ su posición de inicio exacta.
El corte viejo comparado es el dado por los primeros $i$ bloques principales
más el tramo inicial de letras de $T$ si lo hay.
Denote su masa por $t$.

* Al pasar de H a L, para $i\ge1$ basta $b\le t-s\le M$.
* Al pasar de L a H, para $i<m$ basta $0\le s-t\le M-b$.

Son las mismas comprobaciones de §4, por la masa de los bloques efectivos
adyacentes al corte viejo. En una H nueva, hasta dos letras adicionales
pueden elevar $s$ por encima de la suma hasta el bloque de índice $i$.
Lo tendremos en cuenta en §9.

### Extremos cuando $1\le m<n$

En una fila con $m<n$ coloque una de las letras de $T$ libres de mayor peso
en el extremo inicial en H o final en L, antes de la posible cola común de §9.
Aquí se llama libre a una letra de $T$ no incluida en las $m$ parejas
reales o ficticias, antes de repartir las adicionales.
En cada fila con $1\le m\le n$, elija una pareja de masa mínima
antes de poner letras adicionales.
Ubique su bloque principal al final en H o al inicio en L
dentro de los bloques principales.

Considere el paso a la fila con $m+1$ letras de $Q$.
La masa de la pareja mínima nueva es a lo sumo $w$ más el peso de la
mayor libre vieja. En efecto, entre las $m+1$ compañeras nuevas en $T$
hay al menos una de las $n-m$ libres viejas.
En H a L la pareja inicial nueva es por tanto segura.
Si es real, su zona exacta de §2 empieza en cero y termina
antes del primer corte positivo viejo o en él.
En L a H la pareja final nueva es segura por el mismo motivo
leyendo desde el otro extremo.
Si hay una cola común al final de ambas palabras,
se aplica el argumento después de leer esa cola.
Las letras adicionales del bloque extremo quedan al otro lado de su pareja.
Para $m\ge n$ los extremos inicial en H nueva y final en L nueva
son igualmente seguros, porque en la lectura correspondiente el primer
bloque efectivo viejo pesa al menos $M$.

En las filas donde se equilibran parejas de una letra de cada conjunto,
la amplitud está acotada por $e=\Delta+\eta$.
Para el equilibrio centrado usaremos errores en $[-e/2,e/2]$.
El equilibrio alto usa $[0,e]$ y el bajo $[-e,0]$.
Si se pone un bloque mínimo al final y se equilibra el resto en bajo,
el error total respecto de la media de todos queda en $[-e,e]$.
En efecto al promediar el resto, antes del bloque final
hay una ventaja no negativa a lo sumo igual a la media menos el mínimo.
Lo mismo vale poniendo el mínimo al principio y equilibrando el resto en alto.

## 7. Las tres filas junto a la igualdad

Con $m=n-1$ use una letra libre de $T$ al principio
y luego las $n-1$ parejas con una mínima al final y las demás en alto.
Con $m=n$ tome la pareja de menor masa primero y equilibre en bajo
las demás. Con $m=n+1$ use las $n$ parejas en alto y luego un $U$.
Por la cuenta de §6 las parejas de $m=n-1$ tienen error en $[0,2e]$.
Análogamente el error de las de $m=n$ está en $[-2e,0]$.

De $n-1$ a $n$ lea ambas filas al revés.
El corte de $i$ parejas viejas se compara con el de $i$ nuevas, $0\le i<n-1$.
Las primeras $n-1$ nuevas en esa lectura tienen masa total al menos
la de las $n-1$ viejas. La pareja mínima excluida pesa a lo sumo
la letra de $Q$ recién llegada más la de $T$ que estaba libre.
La diferencia de totales está entre cero y $e$.
Como las nuevas están en alto y las viejas tienen error entre $-2e$ y cero
en la lectura inversa, el avance está entre cero y $4e$.
La fila vieja invertida deja primero la letra de $Q$ dentro de cada pareja ficticia,
así que basta $4e\le M-b$.
La pareja restante es la extrema verificada en §6.

De $n$ a $n+1$ compare desde el principio.
El total de las $n$ parejas nuevas excede al de las viejas
en la diferencia entre la letra de $Q$ añadida y la que queda suelta.
Está en $[0,\Delta]$. Por los errores anteriores el avance de los prefijos
está en $[0,\Delta+3e]$, también suficiente.

## 8. Al subir hacia la igualdad

Para $m=n-d$ con $1\le d\le13$ y $m\ge1$ hay $m$ parejas
y $d$ letras libres de $T$.
Ponga las libres al inicio en H y al final en L.
En H ponga el mínimo al final de las parejas y el resto en bajo,
salvo el caso de §7. En L ponga el mínimo al principio y el resto en alto.

Considere la transición de $d$ a $d-1$ con $2\le d\le13$.
Para $0\le i\le m$ los prefijos de $i$ parejas sin las letras libres
difieren en valor absoluto en a lo sumo
$$
                     E_d=\Delta+d\eta+3e\le(0.7+0.1d)a .
$$
En efecto, al promediar las parejas basta comparar en $i=m$ por linealidad.
En $Q$ se compara el peso recién añadido con la media de los $m+1$ pesos,
con diferencia a lo sumo $\Delta$.
En $T$ se comparan los $d$ pesos libres viejos
con los $d-1$ libres nuevos más la media de los emparejados nuevos,
de donde sale $d\eta$.
Se añade la cota $3e$ por los dos equilibrios.

De H a L se agregan al prefijo viejo $d\ge3$ letras libres al principio.
Luego $t-s$ está entre $da-E_d$ y $db+E_d$.
De L a H el prefijo nuevo cuenta $d-1\ge1$ libres al principio.
Entonces $s-t$ está entre $(d-1)a-E_d$ y $(d-1)b+E_d$.
Para $d=2$ se usa $E_2\le0.9a$.
Ambos intervalos bastan, aparte de los extremos ya verificados.

## 9. Muchas letras libres de la clase menor

Con $d=n-m$ par, $d\ge14$, agrupamos las filas de $m$ y $m+1$,
en el orden L a H. Se pueden planear aunque falte la última fila
por agotarse los puntos de $Q$. En tal caso basta inventar
un emparejamiento vacío para la fila que falta.
El posible peso exceptuado del último punto de $Q$ puede reemplazarse
en la fila ficticia por un peso de $[M,M+\Delta]$.
Cuando $m=0$ estas reglas solo preparan la fila H.
La fila cero efectiva sigue el §6.

### Cola común

Sean $J=\min(n,2m+14)$ y $V_J$ la suma de los $J$ mayores pesos de $T$.
Elija un conjunto activo común $S$ de letras de $T$ con estas condiciones.

1. Incluye las letras de $T$ emparejadas en cualquiera de las dos filas,
   y en cada fila una de las de mayor peso entre las libres.
2. $V_J-b\le w(S)\le V_J$.
3. $m+14\le |S|\le 3m+13$ si $m\ge1$.
   Para $m=0$ use $|S|=14$.

En efecto, empiece con las letras exigidas en 1, a lo sumo $2m+3$.
Para $m\le2$ complete a $J$ con las mayores posibles.
Se pierde a lo sumo $(2m+3)\eta\le b$ y se cumplen las cotas.
Para $m\ge3$ agregue letras mientras no se exceda $V_J$.
Se llega al menos a $J$ letras, pues cualquier conjunto de hasta $J$ letras
tiene masa a lo sumo $V_J$. Si quedan letras fuera, el déficit final es a lo sumo $b$.
El número de letras es a lo sumo
$Jb/a\le1.1(2m+14)\le3m+13$.

Use la misma cola de todas las letras no activas al final de ambas filas,
en cualquier orden fijo.
De las activas reserve trece libres, incluida una libre máxima.
Van al principio en H o al final en L, antes de la cola,
con la máxima en el extremo exterior.
Distribuya todas las libres activas restantes como adicionales
en los bloques principales de su fila.
En L hay a lo sumo $2m$ adicionales y en H a lo sumo $2(m+1)$.
Ponga cero, una o dos en cada bloque,
con cantidades que difieran a lo sumo en uno.
La pareja mínima recibe la cantidad menor y las letras más livianas entre
las adicionales. Su bloque sigue siendo mínimo.

Ponga ese bloque al final de los principales en H y al inicio en L.
Equilibre los demás en bajo en H y en alto en L.
La amplitud de los bloques principales es a lo sumo
$A=2a+3\eta+\Delta$, usando los extremos $M+a$ y $M+\Delta+3b$.
Por §6 las masas de sus prefijos tienen error de valor absoluto a lo sumo $A$
al sustituir los bloques de cada fila por su media.
Con $d=14$ se tiene $J=n$ y todas las letras son activas.
La segunda fila es exactamente la de $d=13$ de §8,
sin adicionales. Allí se usa el equilibrio de amplitud $e$.

### Comparación con y sin cambio de cola

En cualquier transición de este apartado con fila vieja de $m\ge1$ letras de $Q$,
sea $X$ la masa de $T$ en los $m$ bloques principales viejos y $X'$ la correspondiente
a los $m+1$ bloques nuevos.
No contamos las trece reservadas ni la cola.
Para $0\le i\le m$, la diferencia de las contribuciones medias de $Q$
en los dos prefijos de $i$ bloques principales es a lo sumo $\Delta$
como en §8.
Para $T$ la diferencia vieja menos nueva es
$$
               \frac{i}{m}\left(X-X'+\frac{X'}{m+1}\right),\qquad
                           a\le \frac{X'}{m+1}\le3b.                    \tag{5}
$$

De H a L se pasa de una agrupación a la siguiente.
El valor de $J$ aumenta entre cero y cuatro.
Las masas activas pueden por tanto aumentar a lo sumo $5b$
o disminuir a lo sumo $b$.
Las masas de las trece reservadas difieren a lo sumo en $13\eta$.
En consecuencia (5) está entre $a-5b-13\eta$ y $4b+13\eta$.
La pareja real de la L nueva empieza al principio de su bloque principal.
Sumando el tramo inicial de la H vieja y los errores se obtiene
$$
      14a-5b-13\eta-\Delta-2A
        \le t-s\le 17b+13\eta+\Delta+2A .
$$
El extremo izquierdo alcanza al menos $2.3a$ y el derecho es a lo sumo $24.9a$.

De L a H las letras activas son las mismas.
Entonces $|X-X'|\le13\eta$.
La pareja nueva puede tener delante hasta dos letras adicionales
en su mismo bloque principal.
Con (5), el tramo inicial de H y los errores se obtiene
$$
       13a-3b-13\eta-\Delta-2A
         \le s-t\le 15b+13\eta+\Delta+2A .
$$
El intervalo está contenido en $[0,M-b]$.
Los dos pasos cumplen §6, incluyendo la comprobación aparte de los extremos.

## 10. Después de la igualdad

Escriba $d=m-n\ge1$.
Si $d\le5$ o $n<5$, en H ponga las $n$ parejas primero
y los $d$ individuales de $Q$ al final. En L haga lo inverso.
Dé a las parejas equilibrio centrado salvo el alto de §7 para $d=1$.

Considere primero las transiciones en que ambas filas tienen esta forma.
De H a L la nueva pareja real va después de $i\ge d+1$ bloques.

* Si $i>n$, compare por complementos. La fila nueva deja $r=m+1-i$ parejas
  desde el inicio considerado y la vieja deja $r-1$ letras de $Q$ sueltas.
  Aquí $r\le\min(d+1,n)\le5$.
  Para $r=1$ la pareja está en el extremo.
  Para $r\ge2$ resulta $t-s\in[ra-r\Delta,rb+r\Delta]$
  contando el peso del nuevo punto en el complemento.
* Si $i\le n$, las primeras $i$ parejas de H se comparan
  con $d+1$ individuales y $i-d-1$ parejas de L.
  Las medias de las dos listas de $n$ parejas difieren a lo sumo
  en $(d+1)\Delta/n$. En efecto se usan todas las letras de $T$
  y se comparan dos subconjuntos de $n$ letras de $Q$ en $n+d+1$.
  Salvo los errores de equilibrio, basta comparar $d+1$ parejas de masa media
  con $d+1$ individuales, añadiendo el error de comparar las medias.
  Así $t-s$ queda en
  $$
       [(d+1)a-F,(d+1)b+F],\qquad F=2(d+1)\Delta+2e .
  $$
  Aquí $2\le d+1\le5$, luego la cota inferior vale al menos $1.2a$
  y la superior a lo sumo $6.9a$.

De L a H, si $i\le d$ se comparan $i$ parejas con $i$ individuales.
Para $i=0$ sirve el extremo, y en otro caso
$s-t\in[ia-i\Delta,ib+i\Delta]$ con $i\le5$.
Si $i>d$, se comparan las $i$ parejas nuevas con $d$ individuales
y $i-d$ parejas viejas.
El mismo cálculo de medias da $s-t\in[da-F,db+F]$ con el mismo $F$,
y $2\le d\le4$. Las cotas alcanzan para (4).

## 11. Muchas letras libres de la clase mayor

Solo queda tratar $n\ge5$, $d\ge5$.
Las formas de §4 se usan ahora con cinco parejas en un extremo
y cinco individuales de $Q$ en el otro.
En H empiezan las parejas y en L los individuales.
En las $p=m-10$ posiciones interiores hay $n-5$ parejas.
Equilibre los bloques interiores con errores en
$[-(b+\Delta)/2,(b+\Delta)/2]$.
Para $d=5$ use el orden de §10.
En ese caso los bloques interiores son una sublista final o inicial
de las parejas equilibradas en conjunto.
Sus errores al promediar la sublista son a lo sumo $e$ en valor absoluto,
pues se resta de cada error de prefijo una interpolación entre los errores en los extremos.
Así también se cumple la cota de este párrafo.

Para $5\le i\le m-5$ compare los prefijos de $i$ bloques.
Sustituya los interiores por sus respectivas medias.
La diferencia de las contribuciones de $Q$ tiene valor absoluto
a lo sumo $6\Delta$ por interpolación como en §5,
con cinco letras extremas en vez de dos.
Para $T$, al pasar de H a L, la ventaja de H en $i=5$
es la masa de sus cinco parejas iniciales descontando las letras de $Q$.
En $i=m-5$ la ventaja viene de las cinco letras de $T$ al final de L
más el aporte medio de una posición interior nueva.
Dicho aporte se mide contando cero en cada $U$, luego está en $[0,b]$.
El intervalo por interpolación es $[5a,6b]$.
De L a H la ventaja de H en $i=5$ se mide igual
y en $i=m-5$ se resta el aporte medio de una posición interior nueva
de la masa de las cinco letras de $T$ al final de L.
El intervalo es $[5a-b,5b]$.
Cuando $p=0$ solo se requiere $i=5$.

Al sumar los errores se obtiene
$$
 \begin{array}{ll}
 5a-b-7\Delta\le t-s\le7b+7\Delta & (\mathrm H\text{ a }\mathrm L),\\
 5a-2b-7\Delta\le s-t\le6b+7\Delta & (\mathrm L\text{ a }\mathrm H).
 \end{array}
$$
Al pasar de H a L, los inicios $i>m-5$ se tratan por complementos
con $r=m+1-i\le5$ como en §10.
De L a H, para $i<5$ se aplica la misma comparación inicial de §10.
No hay corte viejo en las zonas prohibidas.
La construcción por losas del final de §5 prueba DPUEX2. $\square$

## 12. Controles

Véanse el [programa](dos_parejas_en_un_extremo.py)
y el [registro](dos_parejas_en_un_extremo.log).
Se requiere Python 3.10 o posterior con aserciones activas.

~~~sh
python3 -B dos_parejas_en_un_extremo.py | diff - dos_parejas_en_un_extremo.log
~~~

Se verificó directamente la condición de ventanas de §2
tras abrir todas las parejas ficticias.
El control no necesita deducirla de cotas de error
ni decidir en qué sentido leer la pareja de cada extremo.
Se generaron emparejamientos por el método del círculo,
completos o truncados y sin aristas repetidas.
La base $T$ fue uniforme o, en parte de los ensayos de DPUEX1, colineal.

En 72 geometrías de DPUEX1 y 93 de DPUEX2 se comprobaron
46 900 ventanas y 52 048 sitios maximales.
Se incluyeron 28 bloques con dos letras adicionales en §9.
Se formaron las cajas del certificado y se barrió en la tercera coordenada
para calcular su serie, contrastando el numerador con las líneas reales.

En otras cuatro sucesiones de particiones con hasta 80 letras de $T$
se ensayaron las ventanas y el manejo de las letras adicionales.
Para esas pruebas auxiliares no se exige que las distintas filas
provengan de una misma geometría ni se cuentan como ideales verificados.

En el desarrollo de DPUEX2 se intentó colocar letras de $T$
sobrantes en colas distintas de las dos filas al pasar de L a H.
La apertura de cortes viejos en la cola puede invalidar la última zona.
También puede fallar el uso de una palabra inicial arbitraria ya fijada.
Los controles motivaron la elección inicial de §6 y las colas comunes de §9.
