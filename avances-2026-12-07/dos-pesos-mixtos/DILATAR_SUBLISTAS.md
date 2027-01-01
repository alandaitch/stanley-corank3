# Dilatar sublistas y conservar el precio de la franja residual

31 de diciembre de 2026. Prueba candidata con resultados asistidos por cómputo.
Codex (OpenAI), a pedido de Alan Daitch.
No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Un entero $c\ge2$ es el peso de los centros que se quieren reservar
en una recta de la simplificación del dual de rango tres. Hay al menos
seis puntos exteriores de masa total $K$. Son grandes los exteriores
de peso mayor que $c$. Elegimos al menos tres de esos grandes, de pesos
$p_1,\ldots,p_s$, y ponemos $t=\max p_i$, $W=\sum p_i$.

**Teorema candidato DILS1.** Supongamos $t\ge2c$. Tomemos un divisor
$D$ de $c$ y de todos los pesos elegidos, con $c_0=c/D\ge2$.
Si la lista $p_i/D$ de separación $c_0$ contiene una sublista de al
menos dos pesos con el cono completo de AETE1 a esa escala, entonces
con suficientes centros de peso $c$ el vector $h$ de independientes
del dual de la expansión de rango tres es una O-sucesión pura.
La cantidad suficiente depende de $K,c$.
No se exige divisibilidad por $D$ para los demás pesos.

Por ejemplo, sirven para todo $D\ge1$ los centros de peso $5D$ y tres
exteriores de pesos $6D,7D,11D$, sin condiciones sobre los otros
exteriores salvo la cantidad mínima. La pareja $6,7$ está en AETE2
con $c_0=5$. Las clases de los tres grandes respecto de $5D$ son
$D,2D,D$, así que ninguna sublista no vacía de ellos suma un múltiplo
de $5D$. También sirve $6D,6D,11D$ por la pareja $6,6$.

## 2. El cono después de ampliar una sublista

Usamos [Ampliar las edades](AMPLIAR_EDADES_EN_TIRAS.md), AETE, con sus símbolos
$[i]=1+\dots+z^{i-1}$, $R_i=[c][i]$ y
$$
 E_{c,B}=\{q\in\mathbb R^{B+1}:q_j=(j+1)q_0\ (0\le j<c)\},
 \qquad B=c+t-2.
$$

Los §§2 y 3 de AETE dan la siguiente consecuencia local. Si una
lista de al menos tres grandes contiene una sublista como en AETE1,
el cono de cambios de la lista de grandes completa en el orden allí
elegido es el subespacio de suma cero de $E_{c,B}$. En efecto, para
un funcional no positivo en los cambios se resta un múltiplo del área
que lo anule en $\sum_i R_{p_i}$. El §2, terminando con la sublista,
lo anula en $E_{c,2c-1}$ y en cada $R_{p_i}$. El §3 amplía la
anulación a $E_{c,B}$. Esos dos pasos trabajan en el ancho $W$ de
los grandes y solo usan $W\ge t+2c+2$. El §4, que involucra pesos
menores, cantidad total de exteriores y retículo, se necesita recién
al volver a aplicar AETE1 en la escala original. La anulación de
todos los funcionales de soporte da el cono completo por separación
en dimensión finita, como en RMEX §7.

Apliquemos la consecuencia en la escala dividida, con $t_0=t/D$,
$W_0=W/D$, $B_0=c_0+t_0-2$. Por hipótesis disponemos del cono completo
en esa escala para toda la lista elegida.

## 3. Qué se conserva al dilatar

Volvamos a la escala original y al ancho $W$ en el mismo orden.
Sea $w$ un funcional no positivo sobre los cambios interiores de
histograma, de separación $c$ y edad máxima $B$. Lo normalizamos por
el área para que $w(\sum_i R_{p_i})=0$.

Cada celda de una pila de la escala dividida se reemplaza por un
cuadrado $D$ por $D$. Una marca pasa a su esquina superior derecha.
Una celda del cuadrado alcanza exactamente las marcas cuyos cuadrados
eran alcanzables desde su celda original. Si la edad original era $j$,
la nueva edad es $Dj$ más las distancias horizontales y verticales
a la esquina del propio cuadrado. Así, para cualquier histograma $q$,
el de la dilatación es
$$
                        L_D(q)=[D]^2 q(z^D).
$$
La cota es $DB_0+2D-2=B$. Las primeras $c$ cuentas son las de
$q_0[D]^2/(1-z^D)^2=q_0/(1-z)^2$, por los empates de la escala
dividida. Por tanto se conserva la separación y las capas ordinarias
pasan a las ordinarias requeridas. Cada cambio interior se dilata
también en presencia de sus capas protectoras.

En consecuencia $w\circ L_D$ es no positivo sobre todo el cono de
cambios de la escala dividida y vale cero en la capa ordinaria.
Por el §2 se anula en $E_{c_0,B_0}$. En particular
$$
           w(R_i)=0\qquad(c\le i\le t,\quad D\mid i),               \tag{1}
$$
pues $L_D([c_0][i/D])=R_i$. Esto no afirma la anulación del funcional
en todos los histogramas de la escala original.

## 4. El residuo y las edades faltantes

Sea $L=c+(W\bmod c)$ y $M=(W-L)/c$. Se tiene
$$
        D\mid L,\qquad c\le L<2c\le t,\qquad
        M=\lfloor W/c\rfloor-1\ge\lfloor t/c\rfloor+1\ge3.
$$
En particular $w(R_L)=0$ por (1).

En el extremo derecho de la pila de ancho $W$ se puede repetir
cualquier bloque de PLAR de ancho $Mc$, separación $c$, edad
máxima $B$ y edad en la fila superior a lo sumo $c-1$. En el resto
izquierdo ponemos rectángulos de ancho $L$ y altura $c$ con marca
de esquina. Sus edades son a lo sumo $L+c-2\le B$. Desde su borde
derecho se llega a la marca ordinaria en a lo sumo $c-1$ pasos,
mientras que cruzar a una marca del bloque exige al menos $c$ pasos
horizontales. Así conservan su producto $R_L$, de precio cero.
Las copias verticales del bloque conservan sus cuentas por la cota
en la fila superior. Usando alturas múltiplos comunes y dejando
capas ordinarias en los extremos, los contactos externos afectan
solo una cantidad acotada de filas. Al dividir por la cantidad
de copias se concluye que $w$ es no positivo en todos esos bloques.

Por (1), $w(R_c)=w(R_{2c})=w(R_t)=0$. Aplicamos
[Tres cilindros](TRES_CILINDROS.md), TRCI1, con la mejora $t\ge2c$ de
[Tapas de los cilindros](TAPAS_DE_CILINDROS.md), TPCIL1, en el ancho $Mc$. La primera
conclusión de TRCI1 da la anulación en $E_{c,2c-1}$, y su segunda
conclusión, con $M\ge\lfloor t/c\rfloor+1$, la extiende a $E_{c,B}$.
Queda probado el cono completo para la lista elegida original.
AETE1 en esta escala, con el conjunto real de exteriores, demuestra
DILS1. $\square$

El argumento requiere un divisor común dentro de la sublista que
incluye $t$. Quedan fuera, por ejemplo, las ternas sin tal reducción
y máximo inferior a $2c$. El escalamiento de las celdas por sí solo
no da control de los cambios entre edades intermedias.

## 5. Apoyo

El [control auxiliar](control_dilatar_sublistas.py) comprueba en
bandas concretas la fórmula de dilatación, la cota, las cuentas
iniciales y la aritmética del ejemplo. El [registro](dilatar_sublistas.log)
se reproduce desde esta carpeta con

~~~sh
python3 -B control_dilatar_sublistas.py | diff - dilatar_sublistas.log
~~~

Véase la [revisión independiente](REVISION_DILATAR_SUBLISTAS.md).
