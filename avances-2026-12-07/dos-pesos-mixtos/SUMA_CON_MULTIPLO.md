# Una sublista de grandes con suma múltiplo

30 de diciembre de 2026. Prueba candidata con un resultado
asistido por cómputo. No hay prueba general.
Ningún humano revisó este texto.

## 1. Resultado

Tomemos la situación de [Ampliar las edades](AMPLIAR_EDADES_EN_TIRAS.md),
AETE. En la simplificación de $N$ de rango tres sin lazos usamos
las multiplicidades como pesos. Hay una recta $A$ de centros,
$e\ge6$ exteriores, de masa total $K$, y al menos tres exteriores
grandes, de peso mayor que $c\ge2$. El máximo exterior es $b$.

**Teorema candidato SCMU1.** Supongamos $b\ge4c$.
Elijamos al menos dos grandes de suma $Mc$ múltiplo de $c$,
con máximo elegido $d\ge2c$. Pedimos una de estas condiciones.

1. Hay un peso elegido múltiplo de $c$.
2. Para algún peso elegido $p$ no divisible por $c$, sean
   $r=p\bmod c$ y $n=c/\gcd(c,p)$. Se tiene $np<Mc$ y además
   $r\mid c$ o $p+c-r\le d$.

Entonces bastan suficientes centros de peso $c$ en función de
$K,c$ para que el vector $h$ de independientes de $N^*$ sea una
O-sucesión pura. No se restringen los otros pesos de centros.

Por ejemplo sirven dos grandes divisibles por $c$, aun si hay
muchos exteriores no divisibles. También sirve una elección de
al menos $c+1$ grandes de suma múltiplo de $c$ con diferencia
entre el mayor y el menor de al menos $c$. En efecto se puede
usar el menor para la condición 2 si no se aplica la primera.

## 2. Un pulso para cualquier residuo

Trabajamos con los bloques de
[Pulsos de ancho arbitrario](PULSOS_DE_ANCHO_ARBITRARIO.md),
PLAR, en ancho $Mc$, separación $c$, edad máxima $b+c-2$ y
edad en la fila superior hasta $c-1$. Escribimos
$R_i=[c][i]$, donde $[t]=1+\cdots+z^{t-1}$.
Sea $f$ un funcional no positivo en sus histogramas,
nulo en cada $R_i$ para los pesos elegidos $i$.
Escribimos $W_i=f(R_i)$. Se tiene $W_i\le0$ para $c\le i\le b$.
Como $Mc\ge d+c+1$, por PLAR, §2,
$$
                       W_{jc}=jW_c\qquad(jc\le d).
$$
En la primera condición resulta $W_c=0$ y $d\ge2c$.

En la segunda generalizamos el período de
[Centros de peso cinco](CENTROS_CINCO_EXTERIOR_GRANDE.md),
CCEG, §3. Sean $D_0=0$, $D_j=jr\bmod c$ para $1\le j<n$
y $D_n=c$. Definimos $q_j=p+D_{j-1}-D_j$ para $1\le j\le n$.
Así $q_j$ es $p-r$ o $p+c-r$. Si $r\mid c$ se usa solo $p-r$.
Por la condición 2 son múltiplos de $c$ entre $c$ y $d$.
Se tiene
$$
 T=\sum q_j=np-c,\qquad
            0\le jp-\sum_{i=1}^j q_i=D_j\le c.
$$

Dividimos el ancho en $M$ intervalos de ancho $c$. En cada uno
solo se marca en su extremo derecho. Leemos las filas de arriba
abajo. En el último intervalo se marcan el instante cero y los
siguientes por los saltos cíclicos $q_j$ con período $T$.
En el penúltimo usamos las edades de borde
$$
           (c,\ldots,p-1),\quad
           (0,\ldots,p-1)\ \text{repetida }n-1\text{ veces},
$$
marcando los ceros. La primera edad usa la derecha.
El reinicio derecho tras $j<n$ saltos está a $c-D_j$ filas
del comienzo $jp-c$ de la parte siguiente, de modo que
la edad indicada allí es a lo sumo $c$.
Así no se acortan las edades listadas.

En cada intervalo siguiente hacia la izquierda retrasamos
esa lista anterior $p-c$ posiciones cíclicas. Su primer tramo
empieza en el primer cero anterior. Cada tramo largo de la nueva
lista empieza $c$ posiciones antes de un inicio de tramo de la
lista anterior, en orden cíclico. Por tanto en esos inicios
se lee $c$ en la nueva lista. La recurrencia de PLAR, §2,
vale en todos los reinicios y entre ellos, pues las edades
aumentan de uno en uno mientras no hay reinicios. Los saltos
propios son al menos $c$, incluso entre la última y la primera
marca. Las edades de borde son menores que $d$.

La entrada y salida de PLAR, §2, dan para el valor por período
$$
  0\ge\sum_j W_{q_j}+(M-1)(nW_p-W_c)
             = (np/c-M)W_c.
$$
Resulta $W_c=0$ también en la segunda condición.

## 3. Ampliación

En ambos casos se tiene $W_{2c}=0$ y $M\ge3$.
Por [Tres cilindros](TRES_CILINDROS.md), TRCI1, se anula $f$
en $E_{c,2c-1}$, con los empates de AETE.

Para aplicar esto tomemos $w$ normalizado como en AETE, §2,
sobre el ancho $S$ de todos los grandes, dejando los elegidos
a la derecha. Sea $\mu$ el máximo de $w(R_i)/(ci)$ sobre todos
los grandes. En el ancho $Mc$ se pueden sustituir los elegidos
por bandas de cualquier altura grande de la lista, con intervalos
de ancho $c$, o por copias apiladas de cualquier bloque del §2.
En efecto las marcas distan al menos $c$ pasos desde la izquierda
y las capas restantes conservan sus cuentas. Se usa la inserción
de AETE en alturas múltiplos comunes. Por tanto el valor por
celda de cada sustitución es a lo sumo la media ponderada de
los valores por celda de los elegidos. Al usar la altura que
alcanza $\mu$ se ve que todos los elegidos tienen ese precio.
Así $f(q)=w(q)-\mu q(1)$ cumple las hipótesis del §2.

Por la anulación anterior el relleno de TOCX de separación $c$
y edad máxima $2c-1$ tiene valor por celda $\mu$ en todo el
ancho $S$. Por inserción $\mu\le0$, mientras que por la
normalización $\mu\ge0$. Se obtiene entonces $w|_{E_{c,2c-1}}=0$
y $w(R_i)=0$ para todo grande. Es la conclusión necesaria al
final de AETE, §2. Sus §§3 y 4 completan la prueba. $\square$

## 4. Apoyo

El [programa](control_suma_con_multiplo.py) verifica ejemplos
de los períodos del §2. No interviene en la prueba.
Para reproducir el [registro](suma_con_multiplo.log) se usan
aserciones activas.

~~~sh
python3 -B control_suma_con_multiplo.py | diff - suma_con_multiplo.log
~~~
