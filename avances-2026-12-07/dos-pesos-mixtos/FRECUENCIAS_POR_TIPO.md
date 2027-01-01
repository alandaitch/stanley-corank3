# Frecuencias de parejas por tipo y duplicaciones con muchos pesos

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Cuándo se realizan los emparejamientos

Sea $Q$ una unión de clases disjuntas de tamaños positivos $n_1,\ldots,n_s$.
Un tipo $ij$ es una pareja no ordenada de clases, admitiendo $i=j$.
Tenemos centros $h$ en un conjunto finito $T$ disjunto de $Q$.
Cada centro pide $b_{h,ij}$ parejas del tipo $ij$, con cantidades enteras no negativas.
Escribamos $b_{h,ji}=b_{h,ij}$.
Las cantidades de tipos se cuentan una sola vez, con $i\le j$.

**Teorema candidato FPTX1.** Se pueden formar los emparejamientos pedidos,
sin compartir ninguna arista entre centros, exactamente cuando
$$
\begin{aligned}
 2b_{h,ii}+\sum_{j\ne i} b_{h,ij}&\le n_i
                           &&\text{para cada centro y clase},\\
 \sum_h b_{h,ij}&\le n_i n_j &&(i<j),\\
 \sum_h b_{h,ii}&\le \binom{n_i}2 &&\text{para cada clase}.
\end{aligned}                                                       \tag{1}
$$
Los emparejamientos pueden ser parciales.
La primera fila cuenta los extremos de cada centro.
Las demás cuentan las parejas disponibles.
Esto demuestra la necesidad.

### Redondeo

Una matriz finita con entradas entre cero y uno se puede redondear a ceros y unos.
Las entradas enteras no cambian.
Cada suma de fila o columna queda entre el piso y el techo de su valor inicial.

Para verlo, tomemos el grafo bipartito de entradas fraccionarias entre filas y columnas.
En un ciclo simple alternemos aumentos y disminuciones de igual magnitud.
Conservamos todas las sumas.
Elijamos el primer valor que vuelve entera una entrada del ciclo.
Si no hay ciclos pero quedan aristas, tomemos un camino entre hojas en una componente no trivial.
Alternemos otra vez los signos hasta volver entera alguna entrada.
Los vértices internos conservan sus sumas.
En cada extremo había una sola entrada fraccionaria.
La suma de ese extremo permanece entre sus dos enteros vecinos.
Estos están entre el piso y el techo iniciales por inducción.
Cada paso reduce el número de entradas fraccionarias.
Esto demuestra el redondeo.

### Separar un punto

Supongamos $n_i=d\ge2$.
Vamos a separar un punto $p$ de esa clase y dejar $d-1$ puntos en ella.
Usemos la matriz de filas $h$ y columnas $j$ con entradas
$$
        X_{h,j}=b_{h,ij}/d\quad(j\ne i),\qquad X_{h,i}=2b_{h,ii}/d.
$$
La suma de cada fila es a lo sumo uno por (1).
Apliquemos el redondeo anterior.

Cuando una entrada redondeada es uno, traslademos una pareja del tipo correspondiente.
Si $j\ne i$, el nuevo tipo une $p$ con la clase $j$.
Si $j=i$, une $p$ con el resto de la clase $i$.
Hay una pareja disponible porque las entradas nulas permanecen nulas.

Cada centro usa a $p$ a lo sumo una vez.
Lo usa necesariamente si antes tenía $d$ extremos en la clase $i$.
El resto de la clase pierde un extremo por cada traslado, incluso si la pareja era interna.
Así se conservan los límites de grado por centro.
Las demás clases mantienen sus grados.

Para $j\ne i$ sea $B=\sum_h b_{h,ij}$.
El número de traslados es el piso o el techo de $B/d$.
Está entre $B-(d-1)n_j$ y $n_j$, porque $B\le dn_j$ y ambos límites son enteros.
Para las internas sea $B=\sum_h b_{h,ii}$.
El número de traslados es el piso o el techo de $2B/d$.
Está entre $B-\binom{d-1}2$ y $d-1$, porque $B\le\binom d2$.
En ambos casos las capacidades se cumplen tanto para $p$ como para el resto.

Por tanto (1) sigue valiendo.
Repitamos hasta dejar todas las clases con un solo punto.
Entonces las cantidades son ya las aristas de emparejamientos sin repeticiones.
Al olvidar las subdivisiones se recuperan las frecuencias originales.
Esto prueba FPTX1. $\square$

## 2. Duplicación completa

Sea $r\ge3$ impar, con $r$ centros y $r+1$ puntos en $Q$.
Mantengamos los tamaños positivos $n_i$ de suma $r+1$.
Queremos que todos los emparejamientos sean perfectos y particionen las parejas de $Q$.
Pedimos además las mismas cantidades de cada tipo en cada centro.

**Corolario candidato FPTX2.** Tales emparejamientos existen exactamente cuando
$$
          r\mid n_i n_j\quad(i<j),\qquad r\mid\binom{n_i}2\quad(1\le i\le s).
                                                                        \tag{2}
$$
Demos a cada clase un peso entero positivo propio, sin relaciones entre ellos.
Los centros pueden tener pesos arbitrarios.
Usemos las parejas y sus centros como ternas mixtas.
No haya rectas largas dentro de $Q$.
Si los centros tienen un certificado con una lista individual,
la unión satisface Stanley y conserva una lista para repetir el paso.

En efecto, las cantidades de cada fila deben ser $n_i n_j/r$ y $\binom{n_i}2/r$.
Con (2) son enteras.
La cantidad de extremos de la clase $i$ en cada fila vale
$$
                      n_i\frac{n_i-1+\sum_{j\ne i}n_j}{r}=n_i .
$$
FPTX1 da los emparejamientos perfectos.
Las parejas se usan todas por las igualdades de capacidad.
Cualquier geometría interna de los centros es compatible.
Cada pareja entre partes aparece una vez porque los emparejamientos son perfectos.
Cada pareja de centros interviene solo en la parte interior.

Apliquemos [Parejas por tipos](PAREJAS_DE_PESO_COMUN.md), PPCX2.
Se pueden marcar en la palabra exterior las parejas de una sola fila.
En cada paso usemos todas esas posiciones marcadas.
Las cantidades por tipo son las reales en cada centro y no hay transiciones con caídas.
Si varios pesos coinciden, basta sumar los tipos coincidentes.
Esto da el certificado con lista.

También es suficiente para PPCX2 que los datos reales admitan redistribución a esas filas iguales.
Por ejemplo, en una duplicación con todos los centros de igual peso basta (2)
para redistribuir cualquier factorización completa.
Recíprocamente, las reservas estáticas disjuntas de PPCX2 en una duplicación completa
exigen filas virtuales iguales por tipo de peso.
En efecto, cada fila real usa $(r+1)/2$ parejas.
Ninguna virtual puede exceder esa cantidad y la suma se conserva.
Así todas agotan las reservas y sus cantidades coinciden.
Esta necesidad concierne solo a ese criterio. $\square$

## 3. Una cantidad no acotada de pesos nuevos

**Corolario candidato FPTX3.** Para cada $s\ge2$ hay infinitos tamaños impares $r$
que cumplen (2) con $s$ clases de tamaño al menos dos.
Se puede exigir $r\equiv1\pmod6$.

Tomemos $s-1$ primos distintos $d_1,\ldots,d_{s-1}$ mayores que $2s$ y que tres.
Escribamos $R=\prod_{i<s}d_i$.
Escojamos un entero positivo $d_s$ tal que
$$
             d_s (R/d_i)\equiv 1\pmod{d_i}\quad(i<s),\qquad
             d_s R\equiv1\pmod6 .
$$
Hay soluciones arbitrariamente grandes por el teorema chino del resto.
Los $d_i$ son coprimos dos a dos.
Pongamos
$$
                  r=Rd_s,\qquad n_i=r/d_i\ (i<s),\qquad
                  n_s=r+1-\sum_{i<s}n_i .
$$
Los tamaños son al menos dos tomando $d_s$ grande,
pues $\sum_{i<s}1/d_i<1/2$.
Módulo cada $d_j$, el único tamaño congruente con uno es $n_j$.
Todos los demás son congruentes con cero.
Así $n_i n_j$ para $i\ne j$ y $n_i(n_i-1)$ son múltiplos de $r$.
Como $r$ es impar vale (2). $\square$

Se puede usar, por ejemplo, el núcleo de [Mosaicos](MOSAICOS_DE_ROMBOS.md), MHRX2.
La lista de borde está justificada en PPCX3.
Las $r$ etiquetas iniciales pueden tener pesos independientes de los $s$ pesos nuevos.
Quedan solo $r-\gcd(r,3)$ parejas ordinarias entre $2r+1$ puntos.
No se afirma que toda factorización con esos tamaños tenga las frecuencias de FPTX2.

## 4. Duplicaciones de Steiner

La revisión propuso esta elección explícita de tamaños y el argumento sobre las geometrías binarias.

**Corolario candidato FPTX4.** Sean $a\ge1$, $u\ge\max(2,a)$ y $t=u2^a$ enteros.
En la duplicación de $r=2^t-1$ puntos se pueden elegir las parejas
con $a+1$ clases nuevas de tamaños al menos dos y frecuencias iguales por tipo.
En particular, existen sistemas de Steiner de $2^j-1$ puntos, para todo $j\ge3$,
donde se pueden dar
$$
       2j-1+\sum_{a\ge2}\max\left(0,\left\lfloor\frac{j-1}{2^a}\right\rfloor-a+1\right)
       =\frac52 j-O((\log j)^2)
$$
pesos independientes y vale Stanley.

En efecto, usemos la factorización
$$
    r=(2^u-1)\prod_{i=0}^{a-1}d_i,\qquad d_i=2^{u2^i}+1.
$$
El producto anterior a $d_i$ es $2^{u2^i}-1$.
Esto muestra que los factores son coprimos dos a dos.
Módulo $d_i$, los factores posteriores valen dos y el producto anterior vale $-2$.
Así $r/d_i\equiv -2^{a-i}\pmod{d_i}$.
Elijamos
$$
    n_i=(r/d_i)2^{u2^i-(a-i)}\quad(0\le i<a),\qquad
    n_a=r+1-\sum_{i<a}n_i.
$$
Los exponentes son no negativos porque $u\ge a$.
Cada $n_i$ con $i<a$ vale uno módulo $d_i$ y cero módulo los demás factores.
Por diferencia, $n_a$ vale uno módulo $2^u-1$ y cero módulo cada $d_i$.
Todas las clases tienen al menos dos puntos, pues $2^u-1\ge3$ y
$$
        \sum_{i<a}n_i/r<\sum_{i<a}2^{-(a-i)}=1-2^{-a}.
$$
Esto da (2) como en FPTX3.
Por ejemplo, $a=u=2$ da clases de tamaños $51,120,85$ con $r=255$.

Partamos de tres puntos colineales con pesos libres.
En cada paso $t=2,\ldots,j-1$ se pueden añadir dos pesos por PPCX3.
Si hay algún $a\ge2$ permitido, usemos el mayor de ellos y apliquemos FPTX2.
Tanto PPCX3 como FPTX2 conservan una lista para el paso siguiente.
En ambos casos la duplicación cubre cada pareja nueva una vez y conserva las ternas anteriores.
Así se mantiene la propiedad de Steiner.
Para un mismo $t$, si $a\ge2$ es admisible también lo son todos los enteros desde dos hasta $a$.
La ganancia sobre los dos pesos de base es el número de esos enteros.
Contando los $t$ para cada $a$ resulta la suma anunciada.
Hasta $a=\lfloor\log_2(j-1)\rfloor$, cada sumando difiere de $(j-1)2^{-a}$ en a lo sumo $a$.
El resto de la suma geométrica mide menos de dos.
Esto prueba FPTX4. $\square$

### Restricción en el sistema binario estándar

Si hay tres o más clases exteriores con frecuencias reales iguales por tipo,
la duplicación completa de FPTX4 no es isomorfa al sistema binario estándar.
En ese sistema los puntos son los vectores no nulos de $\mathbb F_2^{t+1}$.
Las ternas son las de suma cero.
Bajo un isomorfismo, los centros junto con cero formarían un hiperplano $H$.
En efecto, los centros están cerrados bajo suma de vectores distintos
y son $2^t-1$.
Los puntos exteriores se identifican por traslación con $H$.
Para todo $h\ne0$ de $H$, sus parejas unen $x$ con $x+h$.

Para cada par de clases $A,B$, la cantidad
$$
                C_{AB}(h)=\sum_{x\in H}1_A(x)1_B(x+h)
$$
sería constante para $h\ne0$.
Es la frecuencia de ese tipo, duplicada cuando $A=B$.
Sea $\chi$ un carácter real no trivial de $H$, con valores en $\{1,-1\}$.
Multipliquemos por $\chi(h)$ y sumemos sobre $h$, incluido cero.
Resulta
$$
        \left(\sum_{x\in A}\chi(x)\right)\left(\sum_{y\in B}\chi(y)\right)
          = |A\cap B|-C_{AB}(h_0)
$$
para cualquier $h_0\ne0$, porque $\sum_h\chi(h)=0$.
Por tanto los vectores $v_\chi$ de sumas por clase tienen la misma matriz $v_\chi v_\chi^{\mathsf T}$.
Cada vector es el anterior salvo signo, o todos son nulos.
Su rango es a lo sumo uno.
Al añadir la columna trivial el rango sigue siendo a lo sumo dos.
Pero los caracteres forman una base por ortogonalidad.
Así el rango debe igualar el de los indicadores de las clases disjuntas no vacías.
Con tres o más clases es imposible.
Esta restricción no alcanza a la redistribución virtual de frecuencias de PPCX2.

## 5. Programa y controles

El [programa](frecuencias_por_tipo.py) usa Python 3.12 con aserciones activas.
La función `separar(n,B)` recibe la lista de tamaños y un diccionario de frecuencias por centro.
Cada diccionario usa claves $(i,j)$ con $0\le i\le j<s$ y omite ceros si se desea.
Devuelve la clase original de cada punto y los emparejamientos.
La función `completa(n)` calcula las frecuencias de una fila de FPTX2 o indica que no existen.
La función `clases(a,u)` da los tamaños del §4.

El [registro](frecuencias_por_tipo.log) incluye 640 ensayos parciales con 20 542 parejas.
Se comprobaron las frecuencias reconstruidas y la disjunción de las aristas.
Se construyeron factorizaciones completas para $r=3,15,35,63$.
En 80 ejemplos de FPTX4 se verificaron las divisibilidades, sin construir las factorizaciones.
Los ensayos son auxiliares.
