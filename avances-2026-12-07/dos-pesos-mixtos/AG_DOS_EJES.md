# Dos ejes en el plano afín de nueve puntos

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.** No hay prueba general.

## 1. Tres separaciones

En el plano afín de nueve puntos tomamos las ternas
$$
 012,036,048,057,138,147,156,237,246,258,345,678.
$$
El punto $f=4$ tiene peso entero positivo libre. Los otros ocho forman $Q$, de masa total $D$. Escribimos $a_i$ para sus pesos enteros positivos. Fijados $M\ge100$ entero y $T=M^2$, consideramos los valores de referencia
$$
 (A_0,A_1,A_2,A_3,A_5,A_6,A_7,A_8)=
 (2T+14M+1,2T+14M,2T+10M,2M+2,2M,2T+6M,2T,2T+2M).
$$
No se requiere que el peso de $f$ sea mayor que estos valores.

**Proposición.** Para $a_i=A_i$ se puede elegir de dos maneras una pila real de $Q$ cuyo ideal $G$ cumple las siguientes propiedades.

- Funciona la [inserción por dos ejes](INSERCION_DOS_EJES.md) para añadir $f$, con todo peso positivo de $f$.
- Ninguna de las tres proyecciones de ese mismo $G$ cabe en una escalera de la contracción por $f$, cualquiera que sea el orden de sus rayos.
- No existe pila real del plano que termine en $f$ en el sentido de inserción, incluso permitiendo otra pila distinta de partida.

La segunda construcción mantiene las tres afirmaciones en el cono abierto dado, para algún $L>0$, por
$$
 |a_i-LA_i|<L/8\qquad(i\ne4). \tag{1}
$$
Además daremos condiciones más amplias para la sola inserción por dos ejes. El objeto es comparar métodos con un último punto prescrito. Para el plano afín ya se conoce la existencia de pilas reales con otro orden, por [STS9](STS9_PRIMER_PUNTO.md).

En todo el texto, $[i_1\cdots i_k]$ es la suma de los pesos indicados, incluida $[\varnothing]=0$. En las tablas de palabras, las letras juntas son un bloque. En las tablas de cortes y de masas solo importa el conjunto de letras. Las coordenadas $x,y,z$ cuentan respectivamente los espesores, los prefijos y los sufijos. Si $p$ es un centro de la pila de $Q$, $X_p$ denota la masa de todos los centros desde $p$ inclusive hasta el último. Si $U,V$ son el prefijo y el sufijo de un corte de su fila, la pila contiene la caja
$$
 [0,X_p)\times[0,[U])\times[0,[V]).
$$
La sección en $x=X_p-a_p$ es exactamente la escalera de esa fila. Usaremos estas dos observaciones y los signos de las ventanas de [Tres bandas](TRES_BANDAS.md).

## 2. Primer testigo

El orden de inserción es $35087162$. Indicamos los cortes interiores viejos y sus testigos en la fila siguiente en el mismo orden. Los cortes extremos pasan siempre a los extremos.

| Centro | Palabra | Cortes | Testigos siguientes |
|---|---|---|---|
| 3 | vacía | | |
| 5 | 3 | | |
| 0 | 3 5 | 3 | 03 |
| 8 | 0 3 5 | 0, 03 | 05, 053 |
| 7 | 05 3 8 | 05, 053 | 05, 057 |
| 1 | 0 5 7 38 | 0, 05, 057 | 03, 03, 0315 |
| 6 | 03 15 78 | 03, 0315 | 3758, 37586 |
| 2 | 37 58 6 01 | | |

Las parejas se leen directamente de las ternas. Los avances para las filas con prueba son
$$
 \begin{array}{c|l}
 0&a_0\\
 8&a_5,\ a_5\\
 7&0,\ a_7-a_3\\
 1&a_3,\ a_3-a_5,\ a_1+a_3-a_7\\
 6&2T-10M-1,\ 2T-20M-1 .
 \end{array}
$$
En esta sección usamos $a_i=A_i$. Todos los avances están entre cero y el peso del centro. Los rayos y las partes de cada altura se eligen así.

| Rayo | $r_i$ | $q_i$ |
|---|---:|---:|
| 08 | $[162]$ | $[38]$ |
| 17 | $[3526]$ | 0 |
| 35 | $[26]$ | 0 |
| 26 | 0 | 0 |

Las partes suman la masa restante y no crecen. Se usa la igualdad $a_8=a_5+a_7$. Para $M=100$ los pares son $(63000,20402),(42002,0),(41600,0),(0,0)$.

Sea $s_i$ la suma de las masas de los primeros $i$ rayos, con $s_0=0$. Para la primera ausencia de [Inserción por dos ejes, §2](INSERCION_DOS_EJES.md), en $x=r_1$ estamos en la fila 7. Su mayor altura en $z$ es $[38]=q_1$. La pertenencia solicitada en $(r_1-1,s_1-1,q_1-1)$ se da en la fila 1 por el corte $057\mid38$, pues $[057]=[08]$. En $x=r_2,r_3$ estamos en la fila 1, ya que $r_3=[26]$ y $a_3+a_5<a_1$. Su mayor anchura en $y$ es $[057]=s_1\le s_2$. Por último en $x=0$ estamos en la fila 2, con anchura máxima $[37586]\le s_3$ porque $[67]\le[01]$. Esto da las cuatro ausencias y la única pertenencia requeridas.

## 3. Segundo testigo, sin igualdades especiales

Ahora permitimos cualquier vector de pesos positivos de $Q$ que cumpla
$$
 \begin{gathered}
 a_5+a_6\le a_1,\qquad a_7\le a_6,\qquad a_5\le a_6\le a_2,\\
 a_1\le a_6+a_7\le a_1+a_2\le a_6+a_7+a_8,\qquad
 a_7\le a_2\le a_7+a_8 . \tag{2}
 \end{gathered}
$$
Estas condiciones bastan para la construcción. No imponen ninguna comparación con $a_0,a_3$ ni con el peso de $f$. El orden es $75613280$.

| Centro | Palabra | Cortes | Testigos siguientes |
|---|---|---|---|
| 7 | vacía | | |
| 5 | 7 | | |
| 6 | 5 7 | 5 | 56 |
| 1 | 56 7 | 56 | 1 |
| 3 | 1 7 5 6 | 1, 17, 175 | 1, 137, 1375 |
| 2 | 1 37 5 6 | 1, 137, 1375 | 67, 6713, 6713 |
| 8 | 67 13 25 | 67, 6713 | 12, 1236 |
| 0 | 12 36 57 8 | | |

Las parejas son las reales. Los avances son
$$
 \begin{array}{c|l}
 6&a_6\\
 1&a_1-a_5-a_6\\
 3&0,\ a_3,\ a_3\\
 2&a_6+a_7-a_1,\ a_6,\ a_6-a_5\\
 8&a_1+a_2-a_6-a_7,\ a_2-a_7 .
 \end{array}
$$
Cumplen las ventanas por (2). Los rayos se ordenan de otra manera.

| Rayo | $r_i$ | $q_i$ |
|---|---:|---:|
| 17 | $[3280]$ | $[56]$ |
| 35 | $[280]$ | $[6]$ |
| 26 | $[08]$ | 0 |
| 08 | 0 | 0 |

Ahora las sumas son correctas y las sucesiones son no crecientes por inclusión de conjuntos. En $x=r_1$ estamos en la fila 1 y el mayor sufijo tiene masa $a_7\le[56]$. En $x=r_2$ estamos en la fila 3. El único corte interior de prefijo mayor que $[17]=s_1$ deja sufijo de masa $a_6=q_2$. En $x=r_3$ estamos en la fila 2 y el último corte interior tiene masa $[1375]=s_2$. En $x=0$ la fila 0 tiene como último prefijo propio de bloques $123657$, de masa $s_3$. Estas son las ausencias. Las dos pertenencias solicitadas en las caras finales de las bandas están en los cortes
$$
 17\mid56\quad\text{de la fila }3,\qquad
 1375\mid6\quad\text{de la fila }2 .
$$
Son igualdades entre sumas de exactamente las mismas letras. Esto prueba la inserción en toda la región (2). El valor de referencia cumple estrictamente cada una de esas desigualdades para $M\ge100$.

## 4. Fallas de los tres ejes

Sea $P=[08]$, $Q_1=[17]$, $R=[35]$, $S=[26]$. En referencia valen respectivamente
$$
 4T+16M+1,\quad 4T+14M,\quad 4M+2,\quad 4T+16M.
$$
Todo corte interior de una escalera de la contracción tiene masa suma de un subconjunto propio de esos cuatro números. Quedan tres intervalos abiertos que no contienen ningún corte posible.
$$
 I=(R,Q_1),\qquad II=(R+P,Q_1+S),\qquad
 III=(R+P+S,P+Q_1+S).
$$
En efecto $R$ es la parte pequeña y $Q_1\le S\le P$ son las grandes. Para cada cantidad de partes grandes tomada, el mayor valor incluye además $R$ y el menor la omite.

Para contener un rectángulo de anchuras $u,v$ en una escalera de masa $D$ se requiere un corte en $[u,D-v]$. La tabla da para cada cara un rectángulo de esa proyección y un intervalo prohibido que contiene el intervalo cerrado completo. Los ejes están en el orden de $u,v$.

| Pila | Ejes | Fila | $u$ | $v$ | Intervalo |
|---|---|---|---|---|---|
| Primera | $y,z$ | 2 | $[37]$ | $[58601]$ | $I$ |
| Primera | $y,x$ | 8 | $[0]$ | $[87162]$ | $I$ |
| Primera | $z,x$ | 2 | $[58601]$ | $[2]$ | $III$ |
| Segunda | $y,z$ | 0 | $[12]$ | $[36578]$ | $II$ |
| Segunda | $x,y$ | 1 | $[13280]$ | $[56]$ | $III$ |
| Segunda | $x,z$ | 6 | $[613280]$ | $[7]$ | $III$ |

Para la verificación por sustitución, los seis intervalos cerrados son
$$
 \begin{array}{ll}
 [2T+2M+2,4T+12M+2],&
 [2T+14M+1,2T+18M+3],\\
 [8T+38M+1,10T+40M+3],&
 [4T+24M,6T+38M+1],\\
 [8T+42M+3,10T+42M+3],&
 [10T+48M+3,10T+50M+3].
 \end{array}
$$
Cada extremo queda estrictamente entre los límites indicados para $M\ge100$. Invertir los ejes equivale a invertir el orden de los rayos y no evita la prueba. La afirmación se refiere a escaleras de esos cuatro rayos.

## 5. Imposibilidad del punto final y perturbaciones

La imposibilidad con el punto 4 al final para los pesos de referencia es [Tres bandas, §§1–3](TRES_BANDAS.md), aplicada a su variante de pesos distintos. Es independiente del peso del 4. Recordemos que la nota demuestra la incompatibilidad de las tres filas finales para el vector anterior a duplicar. Cada elección imposible de cortes conserva una desigualdad estrictamente violada tras duplicar y sumar una unidad al peso de la letra 0, pues su coeficiente en cada condición de ventana pertenece a $\{-1,0,1\}$.

Esto prueba también la estabilidad en (1). Cada comparación estricta de sumas de subconjuntos, con una unidad entera de margen como mínimo en referencia, conserva su signo. En efecto al multiplicar por $L$ el margen se hace al menos $L$ y al perturbar cambia en menos de $8L/8=L$, cancelando letras comunes. En la ventana superior el peso del centro se suma a un prefijo que aún no lo contiene. De aquí que la incompatibilidad de todas las pilas con el 4 al final persista. Se mantienen las desigualdades de (2), los testigos de la segunda construcción y las exclusiones de los ejes de §4 para esa construcción. Las demás igualdades usadas en §3 son identidades de conjuntos y no dependen de los valores. Queda probada la proposición. $\square$

## 6. Control adicional independiente

El [programa](control_ag_dos_ejes.py) y su [registro](control_ag_dos_ejes.log) permiten revisar los dos ejemplos sin depender de la demostración de la obstrucción de Tres bandas. Se comparan las sumas de los 256 subconjuntos de $Q$. Si una suma es mayor que otra para $M=100$, los coeficientes de la diferencia en $M-100$ son todos no negativos. Los empates dan polinomios iguales. Por tanto las comparaciones de sumas, incluidas las ventanas y las pertenencias en las cajas, son válidas para todo $M\ge100$ si lo son en 100.

El control recorre los posibles dos centros anteriores a $4$ y las permutaciones de bloques de las tres últimas filas. Se descartan primero las parejas de filas finales incompatibles. Al contar también sus posibles continuaciones hay 691 200 elecciones. Se comprueban además las ventanas de las dos pilas, las inclusiones y ausencias para la inserción y una caja que impide cada proyección frente a todos los cortes posibles. Es un control adicional de las cuentas manuales.
