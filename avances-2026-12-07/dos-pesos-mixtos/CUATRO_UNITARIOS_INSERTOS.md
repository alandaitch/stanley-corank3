# Cuatro unitarios sin tres colineales por superposición de escaleras

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

**Teorema candidato a mano.** Sea $N$ de rango tres sin lazos, con cuatro clases de peso uno y $n\ge32$ clases de peso dos. Supongamos que no hay tres unitarios colineales y que los dobles tienen rango tres. Sea $h$ el vector de independencia de $N^*$, de rango $r=2n+1$. Si $h_{r-2}\ge h_{r-3}$, entonces $h$ es una O-sucesión pura.

Si los dobles tienen rango dos, su recta deja a lo sumo cuatro puntos fuera. Ese caso ya está cubierto por [el resultado para cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores) del proyecto.

La idea es colocar tres unitarios como en [Conos en tres caras](CONOS_EN_TRES_CARAS.md), en adelante CC, y superponer en un mismo eje la escalera de un cuarto unitario. Usamos una redistribución análoga a [Tres unitarios colineales](TRES_UNITARIOS_COLINEALES.md). En esta variante también **permutamos los tamaños de las seis rectas por dos unitarios**. No es necesario que la asignación final provenga de otra matroide.

## 2. Tamaños disponibles

Contamos puntos de la simplificación. Una recta por dos unitarios tiene $t$ dobles. Usamos los seis tamaños, incluidos ceros. Sean $X$ su suma y $g$ el número de tamaños positivos. Llamamos privadas a las rectas con un solo unitario. Su tamaño $k$ cuenta solo dobles. Las privadas largas son las de $k\ge3$. Definimos
$$
 H=\sum_{\rm privadas\ largas}k,\quad \delta=\sum_{\rm privadas\ largas}(k-3),\quad
 P=\#\{k=2\},\quad T=\#\{k=1\},
$$
donde las dos cuentas también son de privadas. Sobre las rectas sin unitarios y con $k\ge3$ dobles ponemos $R=\sum(k-2)$. Sea $s=n-X+g$. Entonces
$$
 H+2P+T=4n-2X,\qquad H+\delta+P+2R\le2s.                         \tag{1}
$$
En efecto, las particiones de los dobles desde los cuatro unitarios cuentan cada grupo compartido dos veces. La segunda relación expresa $\sum_L(w_L-4)_+\le2n$ por la fórmula de primeras diferencias, donde $w_L$ es la masa de la recta. Una privada larga cuesta $2k-3$ y una compartida cuesta $2(t-1)_+$. Así $s\ge0$ y
$$
 T\ge H+2\delta+2X-4g+4R.                                         \tag{2}
$$

Cada recta de al menos tres puntos del núcleo simple $Q$ de los dobles está registrada una vez, sea como compartida, privada o sin unitarios. En particular para cualesquiera dos tamaños largos distintos en la lista, aunque sus valores coincidan, se tiene
$$
                         k+k'\le n+1.                              \tag{3}
$$

## 3. Cuatro filas y una condición de refinamiento

Distribuyamos los seis tamaños compartidos de esta forma, con índices de unitarios de uno a cuatro,
$$
 t_{12}=a,\quad t_{13}=b,\quad t_{23}=d,\quad
 t_{14}=e,\quad t_{24}=f,\quad t_{34}=c.
$$
Pediremos $b\ge e$ y $d\ge f$. Repartamos las privadas en listas $V_i$ de suma
$$
                 f_i=n-\sum_{j\ne i}t_{ij}.
$$
La condición adicional es que $V_4$ se obtenga al subdividir cada parte de $V_3$ y los dos tamaños $b-e,d-f$ en partes positivas. Se omiten tamaños nulos.

Para las tres primeras caras usamos CC con los bloques compartidos $a,b,d$, en los vértices $3,2,1$ respectivamente. Las privadas de las caras $1,2,3$ son las de $V_1,V_2,V_3$ más los bloques $e,f,c$ respectivamente si son positivos. Las privadas largas de $V_4$ pasan a ser libres, junto a las que no tenían unitarios. Así se preserva la lista de conos del núcleo $Q$. En el §6 justificaremos la siguiente elección de diagramas.

- Se cumplen las inclusiones y las condiciones de extremos de CC para pegar las tres caras.
- En la cara 3 se dejan los bloques $b,d$ en sus extremos prescritos, si son positivos.

**Pegado y cuarto inserto.** Dilatamos por dos como en CC, §8. Sea $I$ el núcleo, $B_i$ las tres escaleras y $J$ el ideal pegado para los primeros tres unitarios, con exponentes en $x_1,x_2,x_3$. Por [Cubo](../h-salto/CUBO.md), $J$ es puro de grado $2n$. Solo se necesitan las inclusiones entre piezas, las condiciones de extremos y sus grados. Su serie es
$$
 H_J=y^3 H_I+y^2\sum_{i=1}^3 H_{B_i}
        +y\sum_{1\le i<j\le3}[2(n-t_{ij})]_y+1,
$$
con $[m]_y=1+y+\cdots+y^{m-1}$.

La proyección de $J$ sobre los ejes $1,2$ es la sección $x_3=0$. Es exactamente la escalera de peso total $2n+2$ con bloques
$$
     2b+1,\quad (2k:\ k\in V_3\ \text{o el bloque }c>0),\quad 2d+1.    \tag{4}
$$
Se usa aquí el orden interior elegido en la cara 3. En efecto, en ambas coordenadas positivas la sección es $B_3$ desplazada una unidad en cada eje. En los ejes queda una longitud de $2(n-b)$ o $2(n-d)$ a partir del exponente uno, por las aristas del cubo. Son exactamente los cortes inicial y final de (4), también cuando alguno de $b,d$ es cero. En esta escritura las listas cuentan ocurrencias.

Formemos $E$ de peso $2n+3$. En el primer bloque de (4) sustituimos $2b+1$ por $2e+1$ y las partes duplicadas asignadas a $b-e$. En el último hacemos lo mismo con $2f+1$ y $d-f$. Cada bloque de $V_3$ se subdivide según $V_4$, duplicando todas las partes. El bloque $2c$ se reemplaza por $2c+1$ o se inserta un uno si $c=0$. Cada corte interno de (4) reaparece igual o una unidad mayor. Por tanto cada esquina $(u-1,2n+1-u)$ de la escalera anterior queda dominada por una de $E$. Así
$$
                      x_3 J\ \cup\ E
$$
es un ideal de orden puro de grado $2n+1$, con $E$ en $x_3=0$. Aquí $x_3 J$ significa multiplicar cada monomio por la tercera variable.

**Serie.** Para la distribución geométrica original, $y H_J+H_E$ es el polinomio buscado. Se separan los complementos que generan rango tres según usen o no el cuarto unitario. Su ausencia aporta el factor $y$ y su presencia da la contracción de rango dos, con grupos $2e+1,2f+1,2c+1$ y los grupos duplicados de $V_4$. Para esta identidad solo se usan las series de las piezas.

La expresión es invariante por la redistribución. En una escalera de total $m$ la serie por $(1-y)^2$ es
$$
                1-y^m+\sum_{\rm bloques\ u}(y^m-y^{m-u}).
$$
Pongamos $D_k=y^{2n}-y^{2n-2k}$. En $(1-y)^2(yH_J+H_E)$ cada privada aporta $y^3D_k$, cualquiera sea su fila. Para las compartidas tomemos como base la contribución de tamaño cero. Una de las tres primeras parejas aporta de más $2y^3D_k+y^2(1-y)D_k$ por las dos caras y la arista. Una pareja que toca al cuarto aporta $y^3D_k+y^2D_k$ por la cara y la sustitución de un uno por $2k+1$ en $E$. Son iguales. El núcleo tampoco cambia. Esto prueba la identidad para los datos nuevos.

## 4. Reparto con suficientes privadas unitarias

Supongamos $T\ge\lfloor H/3\rfloor+6$. Escribamos los tamaños compartidos en orden creciente $t_1\le\cdots\le t_6$, contando repeticiones.

**Si $s\ge3$.** Tomamos
$$
                  (a,b,e,d,f,c)=(t_1,t_3,t_2,t_6,t_4,t_5).
$$
Si $t_6=2$, intercambiamos $d,c$ para que $c=2$. En ese caso $d=t_5\ge f$. Todas las capacidades $f_i$ son al menos $s-3$, porque la suma de los tres tamaños incidentes es a lo sumo $3+X-g$. La primera capacidad es al menos tan grande como cualquier capacidad original.

Si $3\le s\le8$, las tres menores suman a lo sumo $X/2$, de modo que
$$
                  f_1\ge(n-6+s)/2\ge2s\ge H.
$$
Ponemos todas las largas en la primera fila.

Si $s\ge9$, repartimos todas las privadas largas en las tres primeras filas en orden decreciente. La mayor cabe en la primera. Si hay segunda, de tamaño $k$, entonces $2s\ge2(2k-3)$, luego $k\le s-3$. Ponemos la segunda en la segunda fila y la tercera en la tercera si las hay. Desde la cuarta elegimos cualquier fila de esas tres con lugar. Si una parte $k$ no cupiera, cada fila $i$ contendría ya masa al menos $f_i-k+1$ y $\delta\ge4(k-3)$. Como $f_1+f_2+f_3\ge3n-2X\ge n-12+2s$, se sigue
$$
       2s\ge H+\delta\ge n-12+2s-3(k-1)+k+4(k-3)=n+2s-21+2k,
$$
imposible.

**Si $s<3$.** Tenemos $H\le4$ y $t_6\ge(n-2)/6\ge5$. Tomamos
$$
                 (a,b,e,d,f,c)=(t_6,t_4,t_1,t_3,t_2,t_5).
$$
La tercera fila tiene espacio suficiente para todas las largas. En efecto,
$$
 t_3+t_4+t_5\le3(t_3+t_4+t_5+t_6)/4\le3(n+4-s)/4
$$
porque $g-t_1-t_2\le4$. Por tanto $f_4\ge f_3\ge(n-12+3s)/4\ge2s\ge H$. Las mejoras de estas cuentas aportadas durante la revisión permiten usar el umbral 32.

Las primeras dos capacidades son no negativas. En efecto, en la geometría original los dos extremos de la pareja mayor reciben otras dos parejas cada uno, cuatro en total entre las cinco restantes. Al sustituirlas por las cuatro menores solo se pueden reducir las sumas. La menor suma máxima al formar dos parejas de estos cuatro tamaños es $\max(t_1+t_4,t_2+t_3)$, por emparejamiento de extremos. Por ello ambas sumas caben junto a $t_6$.

**Terminación común.** Llenemos la capacidad restante de cada una de las tres primeras listas con doses y a lo sumo un uno. Formemos $V_4$ dividiendo cada parte de $V_3$ y los dos tamaños $b-e,d-f$ en doses y a lo sumo un uno por parte. La suma es exactamente $f_4$. Los unos requeridos en total son a lo sumo $3+1+2+\lfloor H/3\rfloor$. Su cantidad tiene la paridad de $T$ por (1). Para alcanzar $T$ se sustituyen doses por pares de unos, primero en $V_4$, después en las dos primeras filas y por último en $V_3$ cuando la cuarta ya consta de unos. Se conserva la subdivisión y se puede llegar hasta el máximo $4n-2X-H$.

## 5. Cuando escasean las privadas unitarias

Supongamos $T\le\lfloor H/3\rfloor+5$. Por (2),
$$
              2H/3+2\delta+2(X-g)+4R\le 2g+5\le17.
$$
Así $H\le25$, $X\le14$ y $T\le13$. Además $X\le2g+5/2-H/3$, luego $H+X\le31$ y $T+X\le19$. Por tanto $f_i\ge n-X>H$. Podemos permutar libremente los seis tamaños y colocar las privadas largas donde indiquemos sin agotar ninguna fila.

Llamemos malo a un tamaño $t$ si difiere de $n$ en paridad, bueno en caso contrario. Escribamos $m$ para el número de malos y $q$ para el de privadas largas impares. La paridad de $f_i$ es la del número de malos incidentes. Siempre $T\equiv q\pmod2$. Además $T+q$ alcanza al menos el número de capacidades impares de la distribución original.

En general pondremos todas las largas en las filas 1 y 2. Si las capacidades de esas filas son pares, el mínimo de unos para ellas es $q\bmod2$, colocando todas las largas en una de las dos. Si ambas capacidades son impares se requieren dos unos cuando $q=0$ y $q\bmod2$ cuando $q\ge1$, distribuyendo las impares. Si una sola capacidad es impar y $q$ es impar, no se requieren unos allí. Las filas 3 y 4 consumen
$$
             2(f_3\bmod2)+((b-e)\bmod2)+((d-f)\bmod2)
$$
unos al proceder como en el §4. Siempre ordenamos las parejas $(b,e)$ y $(d,f)$ de mayor a menor.

- Con $m=0,3,4$ podemos hacer pares las cuatro capacidades con ambas parejas de paridades coincidentes. Para $m=3$ usamos $c$ malo y una pareja mala. Para $m=4$ hacemos malas ambas parejas.
- Con $m=1,5$ hacemos $a$ malo y $c$ bueno, y cada pareja de paridades coincidentes. Solo las filas 1 y 2 resultan impares. En la geometría original también hay dos capacidades impares, pues hay una única arista mala o una única buena. Por tanto alcanzan los unos.
- Con $m=2$ hacemos mala una pareja completa. Solo las capacidades 3 y 4 son impares. Si $T\ge2$, basta por paridad. Si $T=1$, $q$ es impar. Elegimos una pareja $(b,e)$ con uno bueno y uno malo. La pareja $(d,f)$ es buena. Si $b$ es malo, ponemos el otro malo en $c$, y si es bueno lo ponemos en $a$. Así $f_3$ es par y solo una de las primeras dos capacidades es impar. El único uno se usa en la subdivisión de $b-e$.
- Con $m=6$ todas las capacidades son impares y $T+q\ge4$. Si $T\ge2$, las dos últimas filas usan dos unos y la cuenta indicada para las dos primeras cabe en los restantes.

**Dos treses iguales.** Falta $m=2,T=0$ o $m=6,T\le1$. En el primer caso $q\ge2$ porque dos aristas malas distintas dan al menos dos grados impares. En el segundo $q\ge3$. En ambos hay por lo menos dos privadas de tamaño tres. En efecto, por (2),
$$
 H+2\delta\le T+4g-2X\le T+2\,\#\{t\text{ impar}\}.
$$
Con $m=2$ el lado derecho es a lo sumo ocho. Con $m=6$ es a lo sumo trece. Cada privada larga impar cuesta tres para esta cuenta si mide tres, y al menos nueve si es mayor.

Con $m=2$ usamos la pareja mala completa. Con $m=6$ usamos cualquier orden con $b\ge e,d\ge f$. En ambos casos $f_3,f_4$ son impares. Ponemos un tres en cada una de esas filas y conservamos ese tres entero en la subdivisión. Las demás partes de esas dos filas pueden ser doses. Con $m=2$ queda una cantidad par de largas impares en las primeras filas de capacidad par. Con $m=6$ queda al menos una larga impar y las dos capacidades son impares. En ambos casos alcanzan los unos. Terminamos en todos los casos como en el §4, conservando si corresponde los dos treses. No se llega a agotar los doses de la cuarta fila, pues $f_4-T-3\ge n-X-T-3\ge10$.

## 6. El núcleo y las tres caras

Comprobamos ahora que el §3 puede usar los diagramas de CC sin mover los extremos de la cara 3. En este apartado se emplean los símbolos de CC para las tres caras, con prima cuando pueden confundirse con los anteriores. Una cara es activa si tiene alguna privada larga, contando los grupos adicionales $e,f,c$ de las caras 1, 2 y 3. Usamos $a'$ para el número de caras activas, $t'_i$ para el tamaño compartido en el vértice $i$ y $R'$ para el ancho libre total. Escribimos $B$ para el coste del lado izquierdo de (2) de CC.

Por (1) se cumple
$$
 B\le 2n-\#\{v\in(e,f,c):v\ge2\}-\#\{k\in V_4:k\ge2\},                \tag{5}
$$
contando ocurrencias. En efecto, un tamaño compartido que pasa a privado ahorra uno si mide al menos dos, y lo mismo ocurre con una privada que pasa a libre. Las de tamaño dos dejan de costar al hacerse libres. Usamos los argumentos de CC en su versión puramente numérica. Para las separaciones estrictas entre vértice y lado opuesto basta (3). La cota de la suma de los tres tamaños compartidos por $n$ del §2 de CC puede perderse al permutar. No se usa en las demostraciones a mano de sus §§3–7. Se conservan las capacidades individuales no negativas, el presupuesto en los términos precisados abajo y las intersecciones entre rectas largas.

**Cuando $B\le 2n-3$.** Se aplica CC sin traslado alguno. En efecto en el caso sin libres con dos activos la suma de defectos del §6 de CC baja en al menos dos, hasta uno como máximo. Con un activo y libres no se alcanza la igualdad excepcional de ese apartado. El caso de ninguna cara activa tampoco requiere mover un bloque. En particular esto cubre todo el §5 presente, porque $V_4$ contiene más de tres doses.

**Cuando $B\le2n-1$ y hay algún $t'_i\ge3$.** Tampoco se necesita traslado. En la cota de los dos defectos de CC para lados activos $i,j$ con vértice común $v$ podemos retener el término de ese vértice. La cota resulta
$$
 1+t'_i-2(t'_i-1)_+ +t'_j-2(t'_j-1)_+ -2(t'_v-1)_+ .
$$
Es a lo sumo uno. Con libres, $\sum(t'_i-1)_+>0$ excluye el traslado excepcional.

Los siguientes dos argumentos servirán también con $B=2n$.

**Tres caras activas.** Se conserva la demostración de CC, §5. Con sus letras, ahora $2L\ge Y_1+Y_2+Y_3-3\ge2Y_2-1$ al ordenar $Y_1\le Y_2\le Y_3$. Por integridad sigue siendo $L\ge Y_2$. La prueba de pureza de CC, §7, permanece válida. Si la obstrucción usara tres privadas en tres lados gastaría al menos $2(n+5)-9=2n+1$. Con dos privadas y una libre gastaría al menos $2n$, pero faltaría contar la privada larga del tercer lado. Los demás argumentos de pureza de ese apartado no usan el presupuesto.

**Cero o una cara activa con algún $t'_i\ge3$.** Si no hay libres no se necesita separación entre privadas de lados distintos. Con libres, escribamos $S=\sum_v(t'_v-1)_+$. Con un activo $i$ sigue valiendo $R'\le n-r_i-1-S$ porque su coste es al menos $2r_i+1$ y $R'$ es entero. Para ningún activo tenemos $R'\le n-S$. En este último caso elegimos el lado receptor opuesto a un vértice con $t'_v\ge3$. En efecto, con esa elección
$$
 R'+2+\sum_{w\ne v}(t'_w-2)_+\le n
$$
ya que $(t'_v-1)_+\ge2$. Por ello siempre se obtiene la colocación de CC sin traslados.

### Aplicación al reparto del §4

Si $s<3$, hay un compartido $a=t_6\ge5$. Cuando $t_5\ge2$ vale $B\le2n-1$ por (5). Si $t_5\le1$ solo la tercera cara puede ser activa. Valen los casos anteriores.

Si $3\le s\le8$, entonces $t_6\ge(n-s)/6\ge4$. Para $t_5\ge2$ hay un compartido $d\ge3$ y $B\le2n-1$. Para $t_5\le1$ solo la cara 1 puede ser activa y se conserva $d\ge3$. En adelante sea $s\ge9$. Si hay al menos tres privadas largas originales se activaron las tres caras en el §4. Si $t_6\ge3$ y $t_5\ge2$, el compartido $d=t_6$ y la reducción de $c=t_5$ bastan por (5). En lo que sigue solo quedan a lo sumo dos privadas largas originales.

Si $t_6=2$, entonces $c=2$ da $B\le2n-1$. Las únicas caras que pueden ser activas son 1 y 2, con una privada larga cada una si ambas son activas. CC se aplica. Cada traslado de un bloque unitario de su §6 ocurre en una única cara activa, por lo que las dos posiciones prescritas de la cara 3 quedan intactas.

Si $t_6\ge3$ y $t_5\le1$, tenemos $t'_1=d\ge3$ y solo pueden ser activas 1 y 2. Basta el caso con ambas activas, cada una con una sola privada larga. Sin libres la cara 1 puede asumir la separación en el vértice 3. En efecto, si los tamaños privados son $k_1,k_2$, se tiene
$$
               n-t'_2-k_1\ge k_2-2
$$
por $t'_2\le1$ y (3). Con libres usamos la demostración de CC, §5, para dos activos. Con sus letras
$$
                 2L\ge Y_1+Y_2-2,\qquad L\ge1.
$$
El lado 3 recibe las libres y asume ambas separaciones. Hay lugar en (5) de CC, pues
$$
 R'+2+\sum_{v\ne3} d_v
 \le R'+2+r_1+r_2+S-1=n+1-L\le n .
$$
Aquí ahorramos al menos una unidad por $t'_1\ge3$. Para el vértice restante, si $L\ge\min(Y_1,Y_2)$ se usa el pagador de menor $Y_i$ como en CC. En otro caso $Y_1=Y_2=L+1$. La cara 1 se encarga de la separación, pues
$$
 F_1-\varepsilon_1-(r_2-t'_3)_+
 \ge L-Y_1+R'-1+(t'_1-1)_+\ge0.
$$
Es la misma cuenta de CC conservando el término del vértice 1. Para la pureza, si tres conos en tres lados gastaran los $2n$ completos, todavía faltaría contar la compartida de tamaño al menos tres. Todo lo demás en CC, §7, permanece igual.

### Todos los compartidos miden a lo sumo uno

Queda $t_6\le1$ con a lo sumo dos privadas largas, a lo sumo una en cada una de las caras 1 y 2. No hay cono compartido. Las siguientes colocaciones directas solo mueven bloques unitarios de las caras 1 y 2. Cuando movemos un bloque prescrito de un extremo, el otro lado incidente conserva el bloque, como requiere el pegado.

Con dos privadas largas ponemos la de la cara 1 en el vértice 2 y la de la cara 2 en el vértice 3. Si se desplazan bloques unitarios en esos extremos, se conservan en las caras 3 y 1 respectivamente. Las libres se ponen seguidas en la cara 2 junto al intervalo de su privada. Caben porque $R'+r_1+r_2\le n-1$, luego $R'+r_2\le n-2$. La del vértice 2 tiene separación estricta de todas las demás por (3). Con una única privada, en la cara 1, la ponemos en el vértice 2 y todas las libres en la cara 2. Se tiene $R'\le n-r_1-1\le n-2$. En ambos arreglos los conos de un solo lado no pueden obstruir todas las extensiones de un monomio, y la separación estricta excluye cualquier otra obstrucción por CC, §7.

Sin privadas largas $R'\le n$. Hasta $n-2$ ponemos las libres seguidas en un lado. Si $R'=n-1$, o si $R'=n$ y hay algún ancho al menos dos, aislamos una libre de ancho máximo en un vértice y colocamos las demás en el lado opuesto. Vale la misma prueba de pureza. Por último, si $R'=n$ y todos los anchos miden uno, los conos son puntos de grado $n-3$. Quitamos la arista completa de coordenada tercera nula, de $n-2$ puntos, y los puntos $(0,0,n-3)$ y $(2,0,n-5)$. Estos dos puntos tienen separación estricta entre sí y con la arista, dado $n\ge32$. Otra vez no puede haber una obstrucción.

Se obtienen en todos los casos el núcleo puro y las tres caras del §3, lo que completa la demostración. $\square$

## 7. Controles

El [programa](control_cuatro_unitarios_insertos.py) y su [registro](cuatro_unitarios_insertos.log) comprueban las paridades y 2948 casos de capacidades con un tamaño dominante. También reconstruyen cuatro ideales de ejemplos pequeños en que las mismas operaciones son posibles fuera del umbral. Uno usa las siete rectas de un plano de Fano como libres. Otro permuta los seis tamaños y redistribuye las privadas. Los otros dos conservan sendos treses en las caras superpuestas. Se comparan todos sus coeficientes contando los soportes que siguen generando cuando se borran elementos. Los controles no se usan para la demostración.
