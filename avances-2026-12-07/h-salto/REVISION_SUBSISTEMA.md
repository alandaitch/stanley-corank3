# Revisión del pegado sobre un subsistema cerrado

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen.** La construcción con perfil común pasa por lectura. La comprobación admite también perfiles diferentes bajo una condición local de inclusión. Para evitar depender del orden de borrado, calculo la serie por conjuntos generadores.

## Datos y variante de perfiles diferentes

Escribimos $N=T\sqcup Q$ y suponemos que toda recta de dos puntos distintos de T está contenida en T. Los puntos de T se ordenan $p_1,\ldots,p_m$ y sus pesos son $a_i>0$. Ponemos $s_0=0$, $s_i=\sum_{j=1}^i a_j$, $A=s_m$ y $W$ igual a la masa de Q. Tratamos los dos sistemas no vacíos. Usamos Q de rango tres y permitimos también rango dos cuando $Q\cup\{p_i\}$ tiene rango tres para todo i. Los ideales interiores $G_Q,G_T$ realizan la serie del dual respectivo en rango tres y se toman vacíos en rango menor.

Sea $J$ la escalera de la truncación de T a rango dos, con las clases individuales de masas $a_1,\ldots,a_m$ en ese orden. Su altura en $s_{i-1}\le z<s_i$ es $A-s_i$. Si T tiene un único punto usamos J vacío. La cara de $G_T$ en $x=0$ debe caber en J, con z como coordenada de los cortes e y como altura.

Sea $E_i$ una escalera de clases de la contracción de $p_i$ en $Q\cup\{p_i\}$. Sea $f_i(x)$ su altura en y para $0\le x<W$, prolongada por ceros. Basta que la cara $z=0$ de $G_Q$ quepa en $E_m$ y que
$$f_{i+1}(x)\le f_i(x)+a_{i+1}\qquad(1\le i<m,\ 0\le x<W).\tag{1}$$
En el caso de perfil común se elige la misma escalera para todos. También es suficiente que cada clase en $E_i$ mida a lo sumo $a_{i+1}+1$ para $i<m$. En efecto, si la clase mayor mide $g_i$, el siguiente extremo de clase estrictamente mayor que x está entre $x+1$ y $x+g_i$, incluyendo W como extremo final. Así $f_i(x)\ge W-x-g_i$ y $f_{i+1}(x)\le W-x-1$.

La zona central tiene $0\le x<W$, $s_{i-1}\le z<s_i$ y $0\le y<f_i(x)+A-s_i$. Agregamos $G_Q$ trasladado en z por A y $G_T$ trasladado en x por W.

## Cierre y pureza

La zona central es decreciente en x por la forma de cada escalera y en z por (1). En $z=A-1$ la altura es $f_m(x)$, así que recibe la cara de $G_Q$. En $x=W-1$ todos los $f_i$ son cero y queda la altura de J, que recibe la cara de $G_T$. Las dos zonas trasladadas no se solapan porque las coordenadas de sus ideales originales están acotadas por sus grados puros.

Los maximales que provienen de las zonas trasladadas tienen grado $W+A-3$. Para que una celda central sea maximal debe tener $z=s_i-1$ e $y=f_i(x)+A-s_i-1$. Si $f_i(x)>0$, debe estar en una caída de $f_i$, luego $x+f_i(x)=W-1$ por la pureza de la escalera. Si $f_i(x)=0$, el mismo valor nulo persiste hasta $x=W-1$, de modo que la maximalidad vuelve a exigir $x+f_i(x)=W-1$. Esto cubre también las esquinas que sobreviven en el borde sin entrar en el ideal de T. En todos los casos el grado es $W+A-3$.

## Serie por soportes

Sea Y la variable de la serie y $[a]=1+Y+\cdots+Y^{a-1}$. En el tramo i, la identidad
$$[f_i(x)+A-s_i]=[A-s_i]+Y^{A-s_i}[f_i(x)]$$
da, sumando sobre x y z, la serie central
$$[W]H_J+\sum_i Y^{A-a_i}[a_i]H_{E_i}.$$
En efecto, $z+A-s_i$ recorre $A-a_i,\ldots,A-1$. Se suman las series de las dos zonas trasladadas.

Para comprobarlo independientemente, clasificamos los conjuntos generadores del matroide expandido según su soporte en T. Usamos que en rango tres se multiplica la suma de $(Y^{-1}-1)^{|S|}$ sobre esos conjuntos por $Y^{A+W}/(1-Y)^3$.

- Sin puntos de T se obtiene $Y^A H_{G_Q}$. La contribución es cero si Q tiene rango menor que tres.
- Con un único punto $p_i$ de T en el soporte se obtiene $Y^{A-a_i}[a_i]H_{E_i}$. La elección no vacía de sus copias aporta el factor $Y^{-a_i}-1$.
- Con dos o más puntos de T y alguna copia de Q siempre se genera. Éste es el uso de la clausura por rectas. En T se elige exactamente un generador de su truncación a rango dos y en Q una selección no vacía, con factor $Y^{-W}-1$. Resulta $[W]H_J$. Si T tiene un solo punto esta familia es vacía.
- Con dos o más puntos de T y ninguna copia de Q se exige que la selección genere rango tres dentro de T. Esto aporta $Y^W H_{G_T}$, cero si T tiene rango menor que tres.

Los cuatro casos son disjuntos y agotan los generadores. La serie coincide con la de la construcción.

## Truncación y diseños uniformes

En la cara $x=0$, para $z<A$ la altura central es a lo sumo $W+A-s_i$. Ésta es la altura de la escalera de truncación de N en el orden de T seguido por el de Q. Para $z\ge A$ queda la cara correspondiente de $G_Q$ trasladada, que cabe si ya cabía en la truncación de Q. En particular la propiedad se hereda con el mismo eje.

Una pila que borra puntos enteros hasta dejar una recta satisface la inclusión de truncación poniendo esos puntos primero en el orden de borrado y completando con los de la recta. En el intervalo de espesor $a_i$ su masa residual es $A-s_i$, que domina toda altura de la cara en ese intervalo. El argumento vale en cualquiera de los dos extremos de las composiciones.

En un diseño $S(2,q+1,n)$, $q\ge2$, si T es un subsistema cerrado propio con dos o más puntos, entonces $|T|\ge q+1$. Fijando $x\in Q$, las rectas entre x y los puntos de T son distintas y aportan cada una $q-1$ puntos adicionales de Q. Por tanto $|Q|\ge1+(q-1)|T|\ge q^2>q+1$. Con un único punto en T, $|Q|\ge q(q+1)$ por los parámetros del diseño. En ambos casos Q tiene rango tres.

Cada recta que sale de T por un punto marcado contiene q puntos de Q. Así cada perfil sobre Q tiene clases de tamaño q para fondo unitario. Las rectas de Q tienen tamaño q o $q+1$. Al quitar una máxima de tamaño K quedan al menos $|Q|-1$ secundarias. Cada una aporta al menos uno a $R_i$ para $1\le i\le q-2$. La primera cadena de D′, colocada al extremo, da parte última de tamaño al menos $q-1$ en todos los pisos. Para $q=2$ basta la positividad. El siguiente múltiplo de q a partir del piso s difiere a lo sumo en $q-1$ y llega hasta $|Q|-q\ge |Q|-K$. La cara correspondiente entra en la escalera común. La otra inclusión, en la truncación, sigue de los espesores de uno. La dilatación uniforme por el peso del fondo conserva ambas inclusiones.

## Rayos de uno o dos puntos

Sea Q de rango tres, con n puntos de peso común w. Dilatamos por w un ideal unitario de Stanley de Q. Su cara cabe en cualquier escalera de rayos de uno o dos puntos. Antes de dilatar, $x+y\le n-3$ y la altura de la escalera es al menos $n-x-2$. La cara de truncación también cabe, incluso en otra dirección.

Ordenemos las clases de cada $E_i$ con las parejas primero. En la grilla de paso w se suprimen los primeros $m_i$ cortes impares, donde $m_i$ es el número de parejas. Al aumentar $m_i$ los cortes sólo desaparecen y la altura sólo disminuye. Dos alturas cualesquiera en el mismo x difieren a lo sumo en w, porque no se suprimen dos cortes consecutivos. Por (1) basta cualquiera de las siguientes condiciones.

- La cara de T cabe en J en un orden de $m_i$ no decreciente. Esto vale para T de rango menor que tres y para T con ideal de Stanley y pesos uno o dos, pues $y+z\le A-3$ y $s_i-z\le2$ en cada tramo.
- La cara de T cabe en J en un orden donde $a_{i+1}\ge w$ siempre que $m_{i+1}<m_i$. En particular alcanza que todos los pesos salvo el primero sean al menos w.

### Volver al orden pedido en un sufijo común

Si cada perfil tiene por lo menos un punto suelto, basta $\max_i a_i\le w+1$ y la inclusión de la cara de T en J en algún orden. Esto cubre todo n impar en ese intervalo. Si cada perfil tiene al menos una pareja, basta $\max_i a_i\le 2w+1$ y la misma inclusión, aunque haya emparejamientos perfectos.

En efecto, reservamos al final de cada perfil una clase de tamaño común d, con $d=w$ o $d=2w$, respectivamente. En el prefijo restante ponemos primero las parejas. Usamos el orden por cantidad creciente de parejas para T en $0\le x<C=W-d$, con escalera de puntos de altura $g'(z)$. Para $C\le x<W$ volvemos al orden exigido por la cara de T, con altura $g(z)$. La altura total en $x=C-1$ es $d+g'(z)$ y en $x=C$ es $g(z)$. La junta es decreciente porque
$$g(z)-g'(z)\le (A-z-1)-(A-z-\max_i a_i)\le d.$$
En el borde $z=A-1$ ambas alturas de las escaleras de T valen cero. La cara de Q sigue entrando en el último perfil del orden por parejas, cuya altura también se anula en toda la última franja. En el borde $x=W-1$ se recupera la cara requerida por T.

La serie de la franja cambiada es $Y^{W-d}[d]H_J$, independiente del orden de los pesos. Un maximal central nuevo en la junta tiene $x=C-1$ y altura de perfil d, de modo que $x+d=W-1$. Así se conserva el cálculo del grado. La cara resultante en $x=0$ cabe en la truncación con el orden por parejas seguido por Q.

Más generalmente se pueden reservar al final $\min_i m_i$ parejas y $n-2\max_i m_i$ clases sueltas en cualquier orden común. Si no queda prefijo, los perfiles ya son iguales. En otro caso, se puede cambiar el orden de T al entrar en cada una de las clases reservadas, hasta recuperar el de la cara de T. Al entrar en una clase de masa d se requiere $g_{\rm nueva}(z)\le g_{\rm anterior}(z)+d$ para todo z. Equivale a que cada corte positivo del orden nuevo tenga un corte del anterior entre ese valor y ese valor más d, contando A. Basta comprobarlo al final de cada tramo del orden nuevo, donde la diferencia de alturas es máxima dentro de ese tramo. La serie de cada franja sigue invariante porque, si el perfil común tiene altura h allí, la suma sobre z aporta $[A][h]+Y^h H_J$. Cada junta está en un corte de perfil y conserva el cálculo de pureza.
