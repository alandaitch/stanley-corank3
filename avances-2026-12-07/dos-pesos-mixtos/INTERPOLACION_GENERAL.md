# Interpolación de histogramas de cualquier altura entre dos estados

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Teorema

Un estado es una lista de $n$ enteros que empieza en cero y tiene diferencias consecutivas cero o uno.
Sean $A\le B$ dos estados, $d_r=B_r-A_r$ para $r=0,\ldots,n-1$, y $m,H$ enteros positivos.
Buscamos estados
$$
                  A=P_0\le P_1\le\cdots\le P_m=B .
$$
Las columnas $P_a-P_{a-1}$ deben tener entradas entre cero y $H$ y en conjunto dar exactamente $c_j$ entradas de valor $j$, para $0\le j\le H$.
Suponemos los $c_j$ enteros no negativos y
$$
             \sum_{j=0}^H c_j=mn,\qquad
             \sum_{j=0}^H j c_j=\sum_r d_r.
$$

Para $1\le l<mH$ sea $w_l$ el número de filas de hueco $d_r=l$.
Sea $W$ la suma de las $m+H-2$ mayores cantidades $w_l$, completando con ceros.

**Teorema candidato a mano.**
Suponga
$$
                  c_j\ge W\qquad(1\le j<H).                                   \tag{1}
$$
Entonces existe la tabla si y solo si
$$
             \max_r d_r\le mH,\qquad
             X_j^*:=\sum_{v=0}^H(v-j)^+c_v\ \ge\
                    \sum_r(d_r-jm)^+\qquad(1\le j<H).                           \tag{2}
$$
En particular basta pedir en (1) la cantidad de filas $0<d_r<mH$, o bien $n-1$.
Para $H=1$ no hay condiciones internas.
Para $H=2$ se conoce el criterio exacto sin (1) en [Parejas y ternas, §2](DOS_COLORES_EN_TERNAS.md).

La necesidad de (2) vale sin (1).
Una fila puede recibir a lo sumo $mH$, y la suma de los excesos positivos sobre $j$ en ella alcanza al menos $(d_r-jm)^+$.
Para la suficiencia supongamos (1) y (2).
Con $H=1$ basta el §2 siguiente, usando una única permutación de las $m$ letras y sus prefijos.
De aquí en adelante tomamos $H\ge2$.

## 2. Palabras y precios

Considere las $H$ copias de cada letra $a=1,\ldots,m$, distinguidas como $(a,k)$ con $1\le k\le H$.
En cada palabra se ordenan todas las copias, con las de una misma letra en orden de $k$.
En la fila $r$ se toman las primeras $d_r$ copias de la palabra.
La entrada de la columna $a$ es el número de copias tomadas de la letra $a$.

Cada palabra da estados válidos.
Para un prefijo de columnas, en la fila $r$ el estado es $A_r+f(d_r)$, donde $f$ cuenta las copias de esas columnas en el prefijo correspondiente de la palabra.
Si $d$ sube en uno, $A$ no sube.
Si $d$ baja en uno, $A$ sube en uno.
Si $d$ no cambia, cuenta solo el salto de $A$.
Como $f$ tiene pasos cero o uno, en los tres casos se cumple la condición.

Para una palabra $\pi$ denote por $X_j(\pi)$ la suma de $(v-j)^+$ sobre todas sus entradas $v$.
Usamos $X_0=X_0^*=\sum_r d_r$ y $X_H=X_H^*=0$.
Si $c_j(\pi)$ cuenta las entradas de valor $j$, se tiene
$$
               c_j(\pi)=X_{j-1}(\pi)-2X_j(\pi)+X_{j+1}(\pi)
               \qquad(1\le j<H).                                               \tag{3}
$$
Dados $X_0,\ldots,X_H$, las cantidades de entradas de valor **al menos** $k$ son $X_{k-1}-X_k$.
La misma cuenta se aplica a los objetivos.

Elija
$$
 u_a=2ma^2+a,\qquad M=u_m+1,\qquad
 \delta=(\delta_1,\ldots,\delta_{H-1})\in[1/2,M]^{H-1}.
$$
Las diferencias $u_a-u_b$ con $a\ne b$ son enteras y distintas entre pares ordenados.
En efecto, módulo $2m$ se recupera $a-b$ porque $|a-b|<m$.
Después se recupera $a+b$.

El precio de la copia $(a,k)$ es
$$
                     u_a+\sum_{i<k}\delta_i .
$$
Una palabra compatible ordena los precios de menor a mayor, con cualquier desempate.
Como los precios crecen estrictamente en cada letra, sus copias ya están en el orden requerido.

## 3. Las caras de la caja

Fijemos $1\le j<H$.

**Cara $\delta_j=M$.**
Cada copia $j$ precede a todas las copias $j+1$ por la cota sobre las diferencias entre los $u_a$.
Así el exceso sobre $j$ en la fila $r$ vale $(d_r-jm)^+$.
Para toda palabra compatible se obtiene
$$
                        X_j(\pi)\le X_j^*                                      \tag{4}
$$
por (2).

**Cara $\delta_j=1/2$.**
Para cada letra $a$ el intervalo de precios de su copia $j$ a su copia $j+1$ tiene longitud $1/2$.
Estos $m$ intervalos cerrados son disjuntos.
Un prefijo que deja una letra con exactamente $j$ copias termina entre las dos copias de uno de estos pares, incluyendo la posición de la primera y excluyendo la de la segunda.
Ningún prefijo deja dos letras con esa multiplicidad.

Contemos cuántas copias pueden ubicarse entre ambos miembros de los pares, para cualquier desempate.
Una copia de índice $k\notin\{j,j+1\}$ de la letra $b$ solo puede entrar en el intervalo de la letra $a$ si $b\ne a$ y
$$
    u_b-u_a\ \in\
    \left[\sum_{i<j}\delta_i-\sum_{i<k}\delta_i,\
           \sum_{i<j}\delta_i-\sum_{i<k}\delta_i+1/2\right].
$$
Para cada $k$ fijo hay a lo sumo un par ordenado así.
Las copias de índices $j,j+1$ de otras letras tampoco pueden intercalarse.
En total hay a lo sumo $H-2$ copias intercaladas.
Por ello a lo sumo $m+H-2$ longitudes de prefijo dejan alguna letra con multiplicidad $j$.
Estas longitudes son interiores.
Contando ahora las filas que las usan se obtiene
$$
                        c_j(\pi)\le W\le c_j .                                 \tag{5}
$$

## 4. Interpolación convexa

A cada palabra $\pi$ asocie el coste total de las copias tomadas en todas las filas, restando al final $\sum_{j=1}^{H-1}\delta_j X_j^*$.
Es una función afín de $\delta$, con vector de pendientes
$$
               F_j(\pi)=X_j(\pi)-X_j^*,\qquad 1\le j<H .
$$
En efecto, el coeficiente de $\delta_j$ de una entrada $v$ cuenta sus copias de índice mayor que $j$.

Maximice en la caja el mínimo de estas funciones afines.
Hay un máximo por continuidad y compacidad.
Fijemos $\delta$ en un máximo.
Las palabras compatibles minimizan simultáneamente el coste de cada prefijo usado.
Cualquier palabra que dé el mínimo tiene ese mismo coste en cada prefijo usado y se puede reemplazar por una compatible sin alterar esos prefijos como conjuntos de copias.
En efecto, a cada corte usado todos los precios a la izquierda son menores o iguales que todos los de la derecha, pues se alcanza la suma de los precios más bajos.
Basta ordenar dentro de cada tramo entre cortes, incluyendo el tramo final.
Se preservan en particular las pendientes.

Hay una combinación convexa $F$ de pendientes de palabras compatibles tal que
$$
 F_j=0\text{ en el interior de la coordenada},\qquad
 F_j\le0\text{ si }\delta_j=1/2,\qquad
 F_j\ge0\text{ si }\delta_j=M .                                                \tag{6}
$$
Para verlo, sea $C$ la envolvente convexa de las pendientes activas y sea $D$ el cono cerrado de (6).
Si fueran disjuntos, tome $x\in C,y\in D$ a distancia mínima, que existe por compacidad de $C$ y cierre de $D$.
Con $v=x-y$ se tiene $v\cdot z\ge v\cdot x$ en $C$ y $v\cdot z\le v\cdot y$ en $D$, por variación sobre los segmentos desde los dos puntos.
Como $D$ es cono, $v\cdot y=0$ y entonces $v\cdot x=\|v\|^2>0$.
La desigualdad en $D$ permite avanzar desde $\delta$ una distancia pequeña en dirección $v$ sin salir de la caja.
La desigualdad en $C$ aumenta todas las funciones activas.
Por finitud las demás siguen por encima del mínimo anterior para un paso suficientemente pequeño, contradicción.

En realidad $F=0$.
Por (4) y (6) ya vale cero en las caras superiores y en las coordenadas interiores.
Ponga $F_0=F_H=0$.
En los demás índices, (3) y (5) implican
$$
                         2F_j\ge F_{j-1}+F_{j+1}.
$$
Si hubiera un mínimo negativo, ambos vecinos deberían tomar el mismo valor mínimo, lo que propaga el mínimo hasta un extremo de valor cero.
Queda probado que el objetivo $X^*$ es una combinación convexa de vectores de palabras compatibles para un único sistema de precios.

## 5. De la combinación a una tabla entera

Particione las copias en clases de igual precio.
Para una clase $E$ sea $z=|E|$ y sea $l$ la cantidad de copias de precio estrictamente menor.
Toda palabra compatible toma de esa clase en la fila $r$ exactamente
$$
                   p_r^E=\min(d_r,l+z)-\min(d_r,l)
$$
copias.
Una clase contiene a lo sumo una copia de cada letra.

Pedimos seleccionar esas cantidades enteras por clase y fila, con un total global de $X^*_{k-1}-X^*_k$ copias de índice $k$ para cada $k$.
Hay una selección fraccionaria por el §4 y la fórmula tras (3).
Hay también una entera por flujo.
Se envían $p_r^E$ unidades desde la fuente a cada par $(E,r)$.
Por cada copia $(a,k)\in E$ se da una arista de capacidad uno de $(E,r)$ al nodo $k$.
De cada nodo $k$ salen al destino $X^*_{k-1}-X^*_k$ unidades.
El flujo fraccionario satura las capacidades de la fuente y el destino.
Con capacidades enteras se alcanza el mismo valor por flujo entero.

Así en cada clase se obtiene una matriz binaria de filas $r$ y columnas las copias de la clase, con sumas de fila $p_r^E$.
Se conservan sus sumas de columna y se ordenan sus columnas según las letras.
Aplique el [lema del tramo binario](COLUMNAS_RAYOS.md) del §3 con estados
$$
                  A'_r=A_r+\min(d_r,l),\qquad
                  B'_r=A_r+\min(d_r,l+z).
$$
Son estados, pues son los mínimos respectivos de $B$ con $A+l$ y $A+l+z$ y empiezan en cero.
Su diferencia es $p_r^E$.
El lema permite ajustar esa matriz binaria conservando los márgenes, de modo que cada prefijo de sus columnas, añadido a $A'$, dé un estado.

Finalmente reúna en una misma columna todas las copias de cada letra.
En cada fila se siguen tomando todas las clases iniciales llenas, a lo sumo una parcial y las restantes vacías.
Como el precio crece estrictamente en cada letra, las copias elegidas en esa letra son un segmento inicial.
Así las cantidades globales de copias de cada índice dan exactamente el histograma pedido, incluidos los ceros por el total $mn$.

Queda verificar los prefijos de columnas tras reunir las letras.
Entre dos filas consecutivas, $d$ cambia a lo sumo en uno.
Por eso a lo sumo una clase puede cambiar su selección entre ambas, incluso al tener en cuenta el ajuste binario.
Las otras clases están llenas en ambas filas o vacías en ambas.
Si una clase cambia, los dos valores de $d$ están en $[l,l+z]$, de modo que el salto de $A'$ entre esas filas es el de $A$.
Para cada prefijo global de letras solo varían entonces $A$ y el prefijo correspondiente de la clase que cambia, donde ya se verificó la condición binaria.
Si ninguna clase cambia, basta el salto de $A$.
Esto termina la prueba. $\square$

## 6. Verificaciones y segunda demostración

El [programa de enumeración](control_interpolacion_general.py) genera el [registro](interpolacion_general.log).
Para $1\le n\le7$, $1\le m\le4$ y $1\le H\le6$ se guardan los histogramas realizables por estados sucesivos.
Se contrasta la pertenencia con (2) para todos los pedidos de masa correcta que cumplen (1).
Se obtienen 23.158 pedidos realizables y 3.951 rechazados por (2).
En alturas desde cuatro la primera muestra solo tiene pedidos triviales admisibles por ambas condiciones.
Para tratar también esas alturas se hizo una segunda enumeración, esta vez avanzando por filas de la tabla con estado inicial nulo y final $0,1,\ldots,mH$.
Con $m=3$ se verificaron 76 pedidos que cumplen ambas condiciones en altura cuatro y 198 en altura cinco.

La [revisión independiente](REVISION_INTERPOLACION_GENERAL.md) da en su §2 otra prueba de los pasos de interpolación y selección, mediante flujo de coste mínimo.
Verifiqué los cortes de esa red, las distancias residuales y el principio del mínimo.
La cuenta del §3 en la cara inferior sigue valiendo aun con un desempate por fila.
En efecto, se puede considerar en cada letra el intervalo de posiciones desde el primer lugar posible de su copia $j$ hasta el último posible de su copia $j+1$, excluido este último.
La cota ya contaba todas las copias intercalables en el intervalo cerrado de precios.

Como comprobación de esa variante programé un [control con caminos aumentantes](control_flujo_de_interpolacion.py) independiente del código de la revisión.
Su [registro](flujo_de_interpolacion.log) incluye 14 casos con alturas de tres a siete.
El hueco recorre $0,\ldots,mH$ y en la mitad de los casos incluye también el recorrido inverso.
Todas las cantidades interiores pedidas son exactamente $W$.
Se comprueban el flujo en los arcos auxiliares, los precios, las clases de empates, el ajuste binario, los estados de cada prefijo y el histograma final.
Reproduje asimismo el registro del revisor.

Ambos programas de esta nota se ejecutan con Python 3.10 o posterior y aserciones activas, en la misma carpeta.
Los cálculos no intervienen en la prueba.
