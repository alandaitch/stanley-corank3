# Tres cilindros para la anulación inicial

30 de diciembre de 2026. Prueba candidata asistida por cómputo.
No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $c\ge2$, $b\ge4c$, $B=b+c-2$, $[i]=1+\cdots+z^{i-1}$,
$R_i=[c][i]$ y
$$
 E_{c,B}=\{q\in\mathbb R^{B+1}: q_j=(j+1)q_0\quad(0\le j<c)\}.
$$
Como en [Pulsos de ancho arbitrario](PULSOS_DE_ANCHO_ARBITRARIO.md),
PLAR, un bloque tiene ancho $Mc$ y edad máxima a lo sumo $B$.
Las edades son distancias mínimas a una marca subiendo o avanzando
a la derecha. Se exige edad a lo sumo $c-1$ en la fila superior
y separación $c$. Esto último significa que los triángulos de
predecesoras a distancia menor que $c$ son internos y disjuntos.
Equivale a que el histograma por edades esté en $E_{c,B}$.

**Lema candidato TRCI1.** Si $M\ge3$ y un funcional $w$ no
positivo en los histogramas de los bloques se anula en $R_c$
y $R_{2c}$, se anula en $E_{c,2c-1}$ incluido por ceros.

En particular, si $M\ge\lfloor b/c\rfloor+1$ y $w(R_c)=w(R_b)=0$,
se anula en $E_{c,B}$. En efecto PLAR, §2, da $w(R_{2c})=0$.
Después de TRCI1 basta [Ampliar las edades](AMPLIAR_EDADES_EN_TIRAS.md),
AETE, §3, en el ancho $Mc$. Para los recortes se apilan copias
en ese ancho, donde $Mc-2c\ge c$. Los rellenos pueden cerrarse
arriba con una capa de cuadrados de lado $c$, que da la cota en
la fila superior. Se deja más de $B$ filas de relleno encima de
la región recortada. Las edades que cambien en el relleno siguen
siendo a lo sumo $2c-1$ y se mantienen los empates. La prueba
por (1) de AETE usa solo $w(R_i)\le0$, $w(R_b)=0$ y la anulación
en los múltiplos, disponibles aquí por PLAR.

## 2. Tres períodos

Ponemos $1\le u\le c/2$ entero. En ancho $3c$ con abscisas
desde uno y filas periódicas de abajo arriba damos el período
$H$ y las marcas por abscisa y residuo de fila.

* I. $H=3c$. Marcas
  $(3c,0),(3c,c+u),(3c-u,2c+u),(2c+u,c),(2c,2c),(2c,u)$.
* II. $H=3c-u$. Marcas
  $(3c,0),(3c-u,c),(2c,c-u),(2c-u,2c-u),(c,c)$.
* III. $H=3c$. Marcas
  $(3c,0),(3c,c),(3c-u,2c),(2c,2c-u),(2c-u,3c-u),(c,c-u)$.

Escribimos $Z_i=z^i$. Con edad máxima a lo sumo $3c-2$, los
numeradores $(1-z)^2q$ por período son
$$
\begin{array}{ll}
 {\rm I}& 6-10Z_c+4Z_{3c}+Z_{c+u}+Z_{2c-u}-Z_{2c+u}-Z_{3c-u},\\
 {\rm II}&5-7Z_c-3Z_{2c}+2Z_{3c}+Z_{c+u}+Z_{2c-u}
                         +2Z_{3c-u}-Z_{2c-2u},\\
 {\rm III}&6-8Z_c-2Z_{2c}+Z_{3c}-Z_{2c-u}+3Z_{2c+u}
                         +2Z_{3c-u}-Z_{c+2u}.
\end{array}                                                        \tag{1}
$$
En particular hay separación $c$ por las primeras cuentas.

El [control](control_tres_cilindros.py) verifica (1) para todos
los parámetros por la siguiente reducción finita. Se corta
cada eje en las coordenadas de las marcas, añadiendo cero y
el extremo del período o del ancho. Para una caja de celdas
$(x_0,x]\times(y_0,y]$ la suma mínima de coordenadas de las
marcas alcanzables es constante e igual a
$$
 P=\min_{(i,j),\ i\ge x}
             \big(i+j+H\,\mathbf1_{j<y}\big).
$$
Se comprueba $P-x_0-y_0\le3c$ y se añade al numerador
$$
 Z_{P-x-y}-Z_{P-x_0-y}-Z_{P-x-y_0}+Z_{P-x_0-y_0}.
$$

Cada corte es lineal entero en $c,u$ con coeficiente de $u$
entre $-1$ y uno. Las sumas candidatas a $P$ tienen ese
coeficiente de valor absoluto a lo sumo tres. Cada exponente
lo tiene a lo sumo cinco. Por tanto el orden de los cortes,
las decisiones del mínimo, la cota y todas las coincidencias de
exponentes solo pueden cambiar en razones $u/c$ de denominador
reducido a lo sumo diez. Se comprueba cada una en $(0,1/2]$
y una razón interior en cada intervalo abierto, incluido el
primero desde cero. Como todas las comparaciones son homogéneas,
esto basta incluso para los empates.

## 3. Cierre y comparación

El valor de cada período es no positivo. En el extremo derecho
ponemos $n$ períodos consecutivos, precedidos por $c-1$ filas
vacías abajo, y añadimos arriba una capa de cuadrados de lado
$c$ con marcas en las esquinas superiores derechas.
Los triángulos se conservan. En las filas añadidas abajo la
edad es a lo sumo $c-1+3c-2$ si se continúa el cilindro hacia
arriba. Para $n$ grande las marcas que dan esta cota siguen
presentes. En la parte periódica, si se perdió el destino más
cercano al cortar arriba, desde la celda bastaban $3c-2$
pasos para llegar a la primera fila externa. Desde ella se
alcanza una marca de la capa en a lo sumo $2c-2$ pasos.
Por tanto basta $B\ge5c-2$.

En el ancho restante de la izquierda usamos intervalos de
ancho $c$ con alturas $c,c+1$ y marcas de esquina, con solo
una cantidad acotada de alturas $c+1$. Sus edades se conservan
pues el borde llega en a lo sumo $c$ pasos a su marca y para
cruzar necesita al menos $c$. La condición de la fila superior
se cumple en todo el bloque. Al dividir por $n$ y tomar límite
solo queda el valor de un período, pues $w(R_c)=0$.

También se tiene $w([c+u][2c-u])\le0$. En las mismas $3c$
columnas ponemos dos intervalos de anchos $c+u,2c-u$, con
alturas respectivas $2c-u,c+u$ y marcas de esquina, hasta una
altura múltiplo común arbitrariamente grande. El borde del
primero llega a su marca en menos pasos que el ancho del segundo.
Al cerrar arriba como antes solo cambian edades cerca del techo.
Esto da la desigualdad por el mismo límite.

## 4. Duplicación de residuos

Elegimos el representante de $w$ en $E_{c,B}$ con $w_j=0$
para $j<c-1$, posible por los empates iniciales. Sea
$$
             F(i)=\sum_{j=0}^{i-2}(i-1-j)w_j.
$$
Para evaluar un histograma basta sustituir $Z_i$ por $F(i)$
linealmente en su numerador. En efecto se recuperan los
coeficientes del histograma desarrollando desde los grados altos
la división por $(1-z)^2$. Así $F(i)=0$ hasta $c$, y también
$F(2c)=F(3c)=0$ por la hipótesis en los dos rectángulos.

Sea $G(j)=F(c+j)$ para $0\le j\le c$. Tenemos $G(0)=G(c)=0$.
Las bandas de altura $c+j$ en intervalos de ancho $c$ dan
$F(2c+j)\le F(c+j)$. Por I, para $j=u,c-u$ ambas desigualdades
son igualdades, pues la suma de sus holguras es no positiva.
Los rectángulos del cierre dan $G(u)+G(c-u)\ge0$.
Por II y III se tiene
$$
        G(c-2u)\ge G(u)+3G(c-u),\qquad
        G(2u)\ge3G(u)+G(c-u).
$$
Por tanto $G(2j\bmod c)\ge2G(j)$ para todo residuo.
La iteración en el grupo finito da $G\le0$, de donde $G=0$
por las sumas de pares opuestos. Resulta $F(i)=0$ hasta $3c$.
Por segundas diferencias $w_j=0$ hasta $3c-2$, lo que prueba
el lema. $\square$

## 5. Reproducción

La búsqueda usó programación lineal sobre cilindros.
Para la prueba solo se requiere la verificación de (1).
El [registro](tres_cilindros.log) se reproduce con Python
3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_tres_cilindros.py | diff - tres_cilindros.log
~~~
