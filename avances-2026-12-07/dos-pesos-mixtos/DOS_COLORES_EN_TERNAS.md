# Parejas y ternas de dos colores con cualquier número de centros

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Sea $N$ simple de rango tres. Hay $m\ge2$ centros de peso común $a$ y
$n\ge1$ exteriores de peso común $w$. Los pesos son enteros positivos cualesquiera.
Suponga que ninguna recta que toque el exterior contiene dos centros.

**Teorema candidato.** Si cada recta contiene a lo sumo tres exteriores,
el vector $h$ del dual de la expansión es una O-sucesión pura.
No se exige la cota inferior de [Reparto global](REPARTO_GLOBAL_DE_INCREMENTOS.md) sobre el número de centros.
El conjunto de centros puede tener rango tres.

El §2 da a mano un intervalo exacto para el número de doses en una tabla con ancho fijado.
Los §§3–4 prueban el teorema a mano para $n\ge21$.
Para $3\le n\le20$ el §5 usa un control finito de sumas de subconjuntos.
Para uno o dos exteriores sirve directamente Reparto.

## 2. Interpolar el número de doses

Un estado es una lista de $n$ enteros, con índices $r=0,\ldots,n-1$,
que empieza en cero y cuyas diferencias consecutivas son cero o uno.
Fijemos estados $A\le B$ y escribamos $d_r=B_r-A_r$.
Una tabla de ancho $m$ entre esos estados consiste en
$$
               A=P_0\le P_1\le\cdots\le P_m=B,
$$
todos estados. Sus columnas son $P_j-P_{j-1}$.
Pedimos entradas cero, uno o dos. Las columnas nulas se admiten.

**Lema de interpolación.** Existe tal tabla con $q$ doses si y sólo si
$$
  \max_r d_r\le2m,\qquad
  \sum_r(d_r-m)^+\le q\le\sum_r\lfloor d_r/2\rfloor.                  \tag{1}
$$
El número de unos es entonces $\sum_r d_r-2q$.

Las cotas son necesarias por fila.
El extremo superior se consigue con $P_j=\min(B,A+2j)$,
como en [Capas del hueco](CAPAS_DEL_HUECO.md).
Para el inferior use
$$
            P_j=\left\lfloor (1-j/m)A+(j/m)B\right\rfloor.
$$
Es un estado porque la combinación convexa tiene diferencias en $[0,1]$.
En la fila $r$ los saltos entre columnas son los dos redondeos de $d_r/m$.
Esto da el mínimo de doses. La primera tabla domina a la segunda entrada a entrada
en las variables $P_j(r)$.

Se puede subir desde la segunda hasta la primera aumentando una variable por vez en uno.
En efecto, las restricciones son $0\le y-x\le c$ en cada par de vecinos
de la cuadrícula, en sentido creciente de cada índice.
Aquí $c=1$ para la fila siguiente y $c=2$ para la columna siguiente.
Elija una variable por debajo de su objetivo.
Si un vecino siguiente impide subirla, tiene el mismo valor y también debe subir.
Si un vecino anterior lo impide, tiene valor menor en $c$ y también debe subir.
En ambos casos esto se sigue de la factibilidad del objetivo.
Siga los impedimentos. Los valores no aumentan y en cada paso de igualdad
aumenta la suma de los índices. Por finitud se llega a una variable que puede subir.
Nunca se cambia un dato fijo. La diferencia total con el objetivo baja en uno.

Cada aumento cambia dos entradas contiguas de una fila de la tabla,
una en $+1$ y otra en $-1$. El número de doses cambia a lo sumo en uno.
El camino entre extremos alcanza todos los enteros intermedios.
Esto prueba (1).

## 3. Separar los colores por un estado

Considere las rectas de la restricción a los exteriores.
Son de color uno si en $N$ contienen un centro y de color cero en otro caso.
Denote por $p,q$ las cantidades de rectas y de ternas de color uno, respectivamente,
y por $p_0,q_0$ las de color cero.
Cada recta pide un uno y cada terna además un dos.
Ponga $C=p+2q$, $D=p_0+2q_0$.
Al contar pares y luego incidencias exteriores de las rectas de color uno se obtiene
$$
        C+D=\binom n2,\qquad 2p+q=2C-3q\le mn.                       \tag{2}
$$
En efecto, por un centro fijo sus grupos de exteriores son disjuntos.
En particular $C\le mn$ porque $p\ge q$.

Un subconjunto $S\subseteq\{1,\ldots,n-1\}$ de suma $C$ da el estado
$$
       V_r=\#\{s\in S:s\ge n-r\}.
$$
Para el complemento $T$ el estado es $r-V_r$.
Escriba $S$ en orden decreciente $s_1>\cdots>s_h$
y defina $o(S)=s_1-s_2+s_3-\cdots$.
Es la cantidad de filas en que $V_r$ es impar,
pues cada $s_i$ cuenta las filas de valor al menos $i$.
Para el conjunto vacío se obtiene cero.

Por (1) basta conseguir
$$
 |S|\le2m,\qquad \sum_{i>m}s_i\le q,\qquad o(S)\le p,\qquad o(T)\le p_0.   \tag{3}
$$
En efecto, desde cero hasta $V$ ponemos $m$ columnas de color uno
y desde $V$ hasta el estado final $r$ ponemos $n-1$ columnas de color cero.
El segundo tramo tiene el límite inferior de doses igual a cero, y el primero
lo tiene igual a $\sum_{i>m}s_i$ por conteo de niveles.
En ambos, la cota superior equivale a disponer de un uno por cada fila impar.
Los prefijos son estados, y la condición de serie sólo exige el multiconjunto
global de cada color. El §2 de Reparto completa la prueba a partir de la tabla.

## 4. Elección para $n\ge21$

Para cualquier suma $E$ entre tres y $2n-3$ se pueden usar dos longitudes
positivas distintas hasta $n-1$ con diferencia a lo sumo dos.
Para suma impar use enteros consecutivos. Para suma par use los vecinos de la mitad.
Para uno o dos se puede usar la propia longitud y para cero el conjunto vacío.
En particular $o$ es a lo sumo dos en estas elecciones.
Si el número de unos disponible es sólo uno, las sumas posibles son uno y tres,
y la elección da $o=1$.

No pueden cumplirse $p,p_0\le n-2$ simultáneamente, pues $C+D\le6(n-2)$
contradiría (2). Distinguimos tres casos.

### 4.1. Ambos tienen al menos $n-1$ unos

Para $S$ use las mayores longitudes consecutivas empezando en $n-1$ sin exceder $C$.
Agregue el resto si es positivo. Es menor que la siguiente longitud disponible.
Si $2m<n-1$, las mayores $2m$ longitudes suman
$m(2n-1-2m)\ge mn\ge C$, de modo que $|S|\le2m$.
Si $2m\ge n-1$, la misma conclusión es inmediata.

Si $|S|>m$ las primeras $m$ suman $mn-m(m+1)/2$.
Por (2), para acotar la cola por $q$ basta
$$
                       C\le2mn-3m(m+1)/2.
$$
Si $m\le(2n-3)/3$ basta $C\le mn$.
Si $m$ es mayor, tenemos $n/3\le m\le n-1$.
La diferencia entre el lado derecho y $\binom n2$ es $(n-1-m)(3m-n)/2\ge0$.
Las dos condiciones de paridad son automáticas.

### 4.2. El color uno tiene hasta $n-2$ unos

Si $C\le2n-3$ use la elección inicial para $S$. Sirve porque $m\ge2$.
De lo contrario tome $n-1,n-2$ y aplique la elección inicial al resto
$E=C-(2n-3)\le n-3$. No hay repeticiones.
Resulta $|S|\le4\le2m$, con $o(S)\le3\le p$ por $3p\ge C$.

Si $m=2$, entonces $C\le2n$, luego $E\le3$.
Además $q=(C-p)/2\ge n/2$. Si $m\ge3$ la cola contiene a lo sumo la menor
de las dos longitudes adicionales y pesa a lo sumo $E/2\le q$.
El color cero tiene suficientes unos para cualquier complemento.

### 4.3. El color cero tiene hasta $n-2$ unos

Aquí $D\le3(n-2)$. Elegimos $T$ de suma $D$ de modo que
$$
             |T|\ge 2D/n,\qquad o(T)\le p_0.                         \tag{4}
$$
Para $D\le n$ sirve la elección inicial.
Para $n<D\le2n$ use cuatro longitudes. Para $2n<D\le3(n-2)$ use seis.
En ambos casos, con $l=4$ o $6$, empiece con $l$ enteros consecutivos
de suma máxima hasta $D$. Sume uno a los mayores tantos de ellos como indique el resto.
Son positivos porque $D\ge l(l+1)/2$ y el máximo es a lo sumo
$D/l+(l-1)/2+1\le n-1$.
Sólo un salto puede medir dos. Así $o(T)\le l/2+1\le p_0$ por $3p_0\ge D$.
Esto da (4).

Con $s=|S|$ resulta $s\le 2C/n\le2m$.
Además $m\ge C/n\ge(n-1)/2-3+6/n\ge n/3$.
Si $s>m$, por ser longitudes enteras distintas la media de las últimas $s-m$
es a lo sumo $C/s-m/2$.
En efecto, restar la escalera $s-1,s-2,\ldots,0$ deja una lista no creciente
y en esa escalera las dos medias de los tramos difieren en $s/2$.

Por tanto basta
$$
             (s-m)(C/s-m/2)\le(2C-mn)/3 .
$$
El coeficiente de $C$ a la izquierda es a lo sumo $1/2$.
Basta probar la desigualdad en $C=ns/2$.
Allí se reduce a $(n-m)/2\le n/3$, ya probado.
Se cumple (3), pues $p\ge n-1$.

## 5. Prueba finita y otros controles

[Programa](control_dos_colores_en_ternas.py) y [registro](dos_colores_en_ternas.log).
Ejecute con Python 3.12 y aserciones activas.

~~~sh
python3 -B control_dos_colores_en_ternas.py
~~~

**Parte de la prueba.** Para $3\le n\le20$ recorra $0\le C\le\binom n2$
y $0\le q\le\lfloor C/3\rfloor$.
Calcule $p=C-2q$ y el menor $m$ permitido por (2) y $m\ge2$.
Tome $D=\binom n2-C$ y $q_0=\lfloor D/3\rfloor$.
Para $n=4$ exija además $q+q_0\le1$ porque dos ternas repetirían un par.
Se descarta $q>1$ en ese tamaño y se reduce $q_0$ si hace falta.
Ponga $p_0=D-2q_0$.

Basta controlar esos extremos.
Aumentar $m$ debilita las dos primeras cotas de (3).
Con $D$ fijo reducir $q_0$ aumenta $p_0$ y no cambia las demás cotas.
No se supone realizabilidad de todos los perfiles.

Para cada $n$ el programa guarda los pedidos separados por $C$.
Recorre los subconjuntos de $1,\ldots,n-1$ por máscaras de bits y calcula la suma.
Sólo retira un pedido del grupo de esa suma cuando se verifican las cuatro desigualdades de (3).
Termina con todos los grupos vacíos. Esto cubre 27 680 pedidos y termina la prueba.

**Datos adicionales.** Se verificó la elección del §4 en 20 000 perfiles numéricos
de ocho tamaños entre 21 y 240, con el mínimo de centros permitido por (2) y $m\ge2$.
También se recorrieron 500 caminos del §2 entre pares de estados, comprobando
la factibilidad de cada tabla y la igualdad del conjunto de cantidades de doses con (1).
Estas dos muestras no intervienen en la prueba.

[Revisión independiente](REVISION_DOS_COLORES_EN_TERNAS.md).
