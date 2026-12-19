# Tres brazos y un único recorte

13 de diciembre de 2026. Codex. Ningún humano revisó este texto.

**Intento fallido.** Tomemos tres puntos de pesos $0<A,B,C<w$ en la recta de [RECTA_PERFILES](RECTA_PERFILES.md). Cada lista tiene un punto. Sea $W=nw$. Usamos el cubo de lados $A,B,C$ y trasladamos la pieza de $Q$ por $(A,B,C)$. Añadimos tres brazos. El de $A$ es el producto de $[0,A)$ con una escalera de suma $W$ en las otras dos coordenadas, trasladada por $(0,B,C)$. Los otros dos se definen cíclicamente. Cada escalera tiene al menos dos partes. Las tres cajas de pares son de lados $A,B,W$ trasladada en $C$ y sus permutaciones.

**Obstrucción.** Manteniendo el cubo y la serie de la pieza de $Q$, no alcanza modificar una sola caja de par, aun si en los tres brazos se admiten composiciones arbitrarias de $W$. La modificación de la caja consiste en quitar un subconjunto de sus puntos. Esto no excluye recortar dos cajas ni variar una escalera entre capas de un brazo.

## 1. El único recorte posible con los brazos dados

Supongamos que se recorta la caja $AB$. El único punto de grado $W+A+B+C-3$ en ella es su esquina superior. Si queda, el cierre obliga a conservar toda la caja. Si se quita, todo punto conservado en la caja tiene que prolongarse hasta un brazo. Solo puede pasar por los brazos de $A$ o $B$. La proyección de cada uno sobre la caja exige una altura constante en todo el rectángulo $A\times B$, pues el brazo es un producto. Por tanto la altura conservada es exactamente $W-r$, donde $r$ es la menor de las dos partes extremas que determinan esas proyecciones. Supongamos que esa parte pertenece al brazo de $A$. Si no hay recorte ponemos $r=0$.

Escribimos $[a]=1+u+\dots+u^{a-1}$. Para las composiciones originales de los rayos, el exceso de serie de la figura sin recortar es $u^W[A][B][C]$. Se obtiene sumando las tres cajas y el cubo y restando $[W]$ por la serie de la escalera de $(A,B,C)$, como en RECTA_PERFILES, §3. El recorte quita $u^{W+C-r}[A][B][r]$. Con brazos originales haría falta $r=C$. Es imposible porque sus partes son múltiplos de $w$.

## 2. Incluso cambiando las composiciones

Sea $P_i$ la composición original y $Q_i$ la nueva para el peso $a_i\in\{A,B,C\}$, con listas indexadas por separado aunque los pesos coincidan. Pongamos $t=u^{-1}$, $f(P)=\sum_{p\in P}(t^p-1)$ e $I_a=1+t+\dots+t^{a-1}$. La fórmula de escaleras de [D′, §4](../../continuacion-2026-11-27/informe.md) da
$$
 (1-u)^2(H_{E(Q_i)}-H_{E(P_i)})=u^W(f(P_i)-f(Q_i)).
$$
Al multiplicar la identidad exigida de series por $(1-u)^3/u^{W+A+B+C}$ y dividir por $1-t$ resulta
$$
 \sum_i I_{a_i}\big(f(Q_i)-f(P_i)\big)
 =I_A(1-t^B)(t^r-t^C).
$$
Reducimos módulo $t^w-1$. Desaparecen los $f(P_i)$. La contribución de cada parte nueva de residuo $x$ es la diferencia de dos intervalos cíclicos, $I_{a_i}(t^x-1)$.

Para un polinomio reducido, tomamos la suma de sus coeficientes multiplicados por su índice entre cero y $w-1$. En un intervalo desplazado menos el original da
$$
 g_a(x)=ax-w\max(0,x+a-w)=\min(ax,(w-a)(w-x)).
$$
Es positivo para residuos no nulos. Es subaditivo en el ciclo. En efecto, es el menor costo de llegar a $x$ por pasos de costo $a$ hacia adelante y $w-a$ hacia atrás. Un camino mínimo usa un solo sentido, pues cancelar dos pasos opuestos ahorra $w$.

El momento del lado derecho es
$$
 g_A(r)-g_A(r+B)-g_A(C)+g_A(C+B)
 \le g_A(r)-g_A(r+B)+g_A(B)
 \le g_A(r)+g_A(-r).
$$
Si $r$ es cero módulo $w$, esto fuerza que todas las partes tengan residuo cero. Es imposible porque el lado derecho no se anula en una raíz primitiva de orden $w$.

En otro caso la parte extrema $r$ aporta $g_A(r)$. Las demás partes de ese brazo suman $-r$ módulo $w$, así que aportan al menos $g_A(-r)$. Se fuerza la igualdad en ambos pasos. Todas las partes de los otros brazos tienen residuo cero.

La primera igualdad exige que los caminos mínimos hacia $B$ y $C$ se concatenen en uno mínimo. Si ambos van hacia adelante, $A+B+C\le w$. Si ambos van hacia atrás, $A+B+C\ge2w$. El segundo caso se reduce al primero sustituyendo $t$ por $t^{-1}$ y cambiando cada peso $a$ por $w-a$ y cada residuo por su opuesto. En efecto $I_a(t^{-1})=t(I_w-I_{w-a})$ módulo $t^w-1$, y $I_w$ anula cada diferencia. Se cancela el factor común $-t$.

Así $B<w-A$. El único camino mínimo a $B$ va hacia adelante. Por la segunda igualdad se obtiene ese camino pasando por $B+r$ y sumando $-r$. En consecuencia el residuo positivo de $-r$ es a lo sumo $B$. Las demás partes del brazo de $A$ deben sumar ese residuo hacia adelante sin vueltas. Al menos una tiene residuo positivo y cada una tiene residuo a lo sumo $B<w-A$.

Restemos la contribución de la parte $r$ en la identidad cíclica. A la izquierda el coeficiente de índice cero es estrictamente negativo. Cada desplazamiento positivo restante pierde el cero y ninguno da la vuelta. A la derecha queda
$$
 I_A(1-t^{r+B}-t^C+t^{C+B}).
$$
Su coeficiente de índice cero es no negativo. El intervalo que empieza en $C$ no toca el cero porque $A+C<w$. La única otra resta se compensa con el intervalo inicial. Contradicción. $\square$
