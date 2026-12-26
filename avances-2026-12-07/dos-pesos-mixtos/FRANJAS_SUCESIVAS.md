# Franjas sucesivas con pesos propios y ternas entre ellas

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

Sea $N$ simple de rango tres con pesos enteros positivos. Lo particionamos en una base no vacía $Q$ sin tres puntos colineales y franjas no vacías $T_1,\ldots,T_s$, con $s\ge1$. Permitimos cualquier número de puntos y de pesos en cada conjunto. Por ahora todas las rectas de $N$ tienen a lo sumo tres puntos.

En cada franja fijamos un orden de pesos no decreciente. Sea $f_i$ su primer punto. En la última franja podemos reservar un último punto libre de peso y ordenar solo los demás. Llamemos $Q_i$ a la unión de $Q$ con las franjas anteriores a $T_i$. Denotemos por $B_i,\Delta_i$ el mínimo y la diferencia máximo menos mínimo de los pesos en $T_i$, sin contar el último libre si se reservó uno.

**Teorema.** El vector $h$ del dual de la expansión de $N$ es una O-sucesión pura bajo las siguientes condiciones para cada $i$.

1. No hay terna dentro de $T_i$. Si $i<s$ tampoco hay terna con dos puntos de $T_i$ y $f_{i+1}$.
2. Se tiene
$$
 B_i\ge28\Delta_i+168\max_{q\in Q_i}w(q).
$$
En una última franja de un solo punto se omite la cota.

Se admiten, por ejemplo, todas las ternas con puntos en tres franjas distintas, sin restricciones adicionales en sus frecuencias. También se admiten ternas con dos puntos de la franja superior y uno inferior. La restricción sobre el primer punto de la franja siguiente solo afecta a esa posición concreta en el orden.

Usaremos [Masa media por centro](MEDIA_POR_CENTRO.md), en adelante MC. Aquí la separación se mide contra el peso máximo ya usado. Dentro de cada franja no se requiere que los pesos consecutivos crezcan deprisa. Para otros pasos de inducción por clases véanse [Reducción de pesos](REDUCCION_PESOS.md) y [Todos los tipos](TODOS_LOS_TIPOS.md).

## 2. Una salida con extremo prescrito

En MC consideremos una última fila de $m\ge1$ letras de centro, en las unidades de esa nota. Queremos poner en uno de los extremos de su palabra un bloque determinado. Es posible si el bloque es ordinario o si es un bloque de centro de masa a lo sumo $W$, donde $W$ es el peso de la última letra de centro que se incorpora a la palabra. No pedimos elegir cuál de los dos extremos.

**Bloque ordinario.** Basta declararlo reserva $r_m$ en la fila final. En MC, §§3–5, solo se usa que el bloque reservado es un bloque ordinario real de masa a lo sumo uno, distinto del bloque de la letra que entra. Las comparaciones con la fila precedente siguen valiendo. El bloque reservado ocupa un borde.

**Bloque de centro de masa $u\le W$.** En la parte inicial de MC, §3, usamos el bloque prescrito como primero del sector bajo. No tiene zona abierta. Todos los demás bloques de centro, incluido el de la letra que entra cuando sea distinto, se tratan como allí. No se usa la reserva $r_{m-1}$ para cubrir un bloque inicial y sigue sin hacer falta cambiar la fila anterior. Si $m=1$ basta poner el único bloque de centro en el extremo.

Si $m>m_0$ y $m\ge2$, ponemos el prescrito al final en el sentido de lectura nuevo. Sobre los restantes elegimos como pendiente
$$
 \lambda=\frac{S_m-u}{m-1}
 =x_{m-1}+\frac{W+r_{m-1}-u}{m-1}.
$$
De cada bloque restante restamos $\lambda$ por letra de centro. Los valores suman cero. La regla de acumulados de MC, §4, da en cada inicio de una mixta restante, con $k$ centros antes, la cota
$$
 k\lambda\le s\le k\lambda+(\lambda-b)+(\sigma+1).
$$
En efecto $b\le u\le W$ y $b\le\lambda\le b+\sigma+D/(m-1)$ al promediar las letras de centro que quedaron y la masa ordinaria no retirada. En consecuencia
$$
 0\le s-kx_{m-1}
 \le \frac{m-2}{m-1}(\sigma+1)+2\sigma+1+D/(m-1)
 \le 3d-1 .
$$
Usamos $k\le m-2$ porque el último bloque se dejó aparte. Para $m=2$ el primer término es cero y $D<2d+p\le5d/2$. Para $m\ge3$ se tiene $D/(m-1)<(3d+p)/2\le7d/4$. En ambos casos basta $d=4\sigma+12$. Es la condición (4) de MC. El bloque final no prohíbe cortes. Como aquí termina el paso de inducción, no necesitamos garantizar (3) para esa fila.

## 3. Iteración

Para $i<s$ aplicamos MC con base $Q_i$ y centros $T_i$ seguidos por $f_{i+1}$ como último centro libre. La primera condición de §1 permite hacerlo. El parámetro $K$ de esa aplicación es a lo sumo dos veces el peso máximo en $Q_i$. La primera vez, la entrada existe en todo orden por MC, §2.

Al cerrar una etapa conservamos el ideal **antes** de insertar $f_{i+1}$ y la palabra elegida para esa inserción, con su proyección. Esta palabra es justamente la primera de la próxima etapa, pues las letras presentes forman $Q_{i+1}$. El ideal antes de la inserción es puro de la serie correspondiente, o vacío si todavía no hay rango tres. Es el mismo argumento de las losas en cada prefijo.

Cuando se necesite la reserva de entrada de la etapa siguiente, la recta por $f_{i+1}$ y el segundo centro de esa etapa tiene a lo sumo un punto en $Q_{i+1}$. Si existe, el bloque que lo representa en la palabra de $f_{i+1}$ es individual. Si procede de $Q_i$ es ordinario y si procede de $T_i$ pesa a lo sumo el último peso de $T_i$. Por §2 podemos ponerlo en un extremo. Si $T_{i+1}$ es unitaria y le sigue otra franja, su segundo centro en la aplicación es $f_{i+2}$. En caso de necesitar invertir la lista de entrada, se intercambian los dos ejes de su proyección en todo el ideal construido.

Llegamos así a la última etapa, en que se aplican las mismas reglas solo a los centros de $T_s$. Ningún centro se ha insertado dos veces. Se obtiene la serie y la pureza por MC. $\square$

## 4. Variante con rectas largas

En general basta sustituir la primera condición por la ausencia de tres centros colineales en cada aplicación concreta de MC, y la segunda por $B_i\ge28\Delta_i+84K_i$, donde $K_i$ se calcula sobre $Q_i$ para los centros de esa aplicación. Se pide la entrada en el primer paso como en MC, §2. En cada enlace el grupo por los dos primeros centros de la próxima etapa, si no es vacío, debe ser ordinario en la última palabra de la etapa actual o tener masa a lo sumo el último peso de $T_i$. Es un solo bloque de la palabra porque reúne exactamente los puntos anteriores de esa recta. Estas son las hipótesis empleadas en §§2 y 3.

[Revisión independiente](REVISION_FRANJAS_SUCESIVAS.md). La ronda 4 amplía la cota de masa del bloque final a $W+R$, donde $R$ es el máximo peso ordinario disponible en la fila anterior, con la regla allí indicada si solo entra un centro.
