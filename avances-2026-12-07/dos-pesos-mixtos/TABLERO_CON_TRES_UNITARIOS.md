# Un límite del tablero con tres unitarios

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ de rango tres sin lazos, con $u\ge3$ puntos de peso uno y $d$ puntos de peso dos en la simplificación. Llamaremos dobles a los segundos. Sean $n=u+2d$, $r=n-3$ y $h$ el vector del complejo de independencia del dual. Suponemos $W=n-4\ge3$ y
$$
                     h_{r-3}\le h_{r-2}\ge h_{r-1}.
$$

Escribimos $w_L$ para el peso de una recta, $f_p$ para el número de rectas por un punto y
$$
 c_L=(w_L-4)_+,\qquad l=W-\sum_L c_L,\qquad
 F=\sum_{p\text{ unitario}}(f_p-1),\qquad c=\#\{L:w_L=5\}.
$$

**Teorema candidato.** Todo tablero de diferencias que resuelva las dos caídas por dos sombras debe satisfacer
$$
                            F+3l\ge c.                                  \tag{1}
$$
La violación de (1) equivale a las tres condiciones siguientes.

1. Hay exactamente tres unitarios. Están en una recta $A$ con un doble. Sea $s$ el número de dobles exteriores a $A$.
2. Cada recta por un unitario distinta de $A$ contiene exactamente dos dobles.
3. Sobre las rectas sin unitarios se cumple $\sum_L (|L|-2)=s/4$. Aquí $|L|$ cuenta los puntos de la simplificación.

Hay infinitos ejemplos. **Todos los que violan (1) tienen certificado puro de Stanley.** Ésta es una obstrucción al método de las dos sombras en un tablero de diferencias. No se afirma que (1) baste para ese método.

## 2. Tres diagonales

Con $h_{-1}=0$ y $0\le i\le r$ tenemos
$$
 h_i-h_{i-1}=i+1-\sum_L (i+1-n+w_L)_+,\qquad F=3h_r-h_{r-1}.
$$
En particular $l=h_{r-2}-h_{r-3}\ge0$. Para $D=h_{r-2}-h_{r-1}$ y $J=h_{r-1}-h_r$ valen
$$
                  g=J-2D=l+\#\{L:w_L=3\},\qquad
                  h_{r-2}-4D=(F+3g)/2 .                               \tag{2}
$$
Estas fórmulas se deducen del numerador matroidal. Ver [Dos caídas con unitarios](DOS_CAIDAS_UNITARIOS.md), §2.

Permitimos cualquier conjunto $E$ de celdas en $\mathbb N^2$ de grado $x+y\le W-1=r-2$ con $h_i-h_{i-1}$ celdas de cada grado $0\le i\le r-2$. Para $S\subseteq E$ escribimos
$$
 \partial S=(S\cup(S-(1,0))\cup(S-(0,1)))\cap\mathbb N^2.
$$
Se buscan marcas $S$ con
$$
              |S|=h_r,\qquad |\partial S|=h_{r-1},\qquad \partial^2 S=E.
$$
Si $E$ es un ideal de orden, esto produce el certificado de maximales $X^xY^yZ^{r-x-y}$ para $(x,y)\in S$. Para la condición necesaria admitimos incluso conjuntos $E$ sin cierre hacia abajo.

Sea $m=\#\{L:c_L>0\}$. En la diagonal $E_j$ de grado $W-1-j$ contamos
$$
 |E_j|=W-j-\sum_L(c_L-j)_+,\qquad
 |E_0|=l,\quad |E_1|=l+m-1,\quad |E_2|=l+2m-c-2 .
$$
Todas las celdas de $E_0$ son marcas. Una celda de $E_1$ sin marca solo puede recibir cobertura de una marca en $E_0$. Hay a lo sumo $2l$ celdas así. Por tanto el conjunto $U=S\cap(E_0\cup E_1)$ tiene al menos $|E_1|-l$ elementos. Como $\partial U\subseteq E_0\cup E_1\cup E_2$ y agregar una marca suma a lo sumo tres celdas a la sombra,
$$
 F=3|S|-|\partial S|\ge 3|U|-|\partial U|
 \ge 2|E_1|-|E_2|-4l=c-3l .
$$
Esto cubre todos los órdenes de intervalos y aun formas que no procedan de intervalos.

## 3. Clasificación de las violaciones

Sea $i_L$ el número de unitarios de $L$. Toda recta de masa cinco tiene un unitario. Contando incidencias,
$$
 F-c=\sum_{i_L\ge2}(i_L-\mathbf1_{w_L=5})
      +\#\{L:i_L=1,\ w_L\ne5\}-u .
$$
Si los unitarios no son colineales, la suma de $(i_L-1)_+$ es al menos $2u-3$. En efecto, se empieza con tres no colineales, que aportan tres. Cada nuevo unitario determina al menos dos rectas distintas hacia los anteriores y aumenta la suma en uno por cada tal recta. Así $F-c\ge u-3\ge0$.

Si son colineales en $A$, queda
$$
 F-c=\#\{L:i_L=1,\ w_L\ne5\}-\mathbf1_{w_A=5}.
$$
Luego la violación fuerza $l=0$, $w_A=5$ y masa cinco para todas las demás rectas que tocan un unitario. En particular $u$ vale tres o cinco. Los $s>0$ dobles exteriores se agrupan en pares desde cada unitario. Como $W=2s+1$, tenemos
$$
                    2s+1=\sum_L c_L\ge 1+us/2 .
$$
Queda $u=3$. La recta $A$ contiene un doble. Las rectas sin unitarios aportan $2(|L|-2)$ cada una a $\sum_L c_L$. Así
$$
                    2s+1=1+3s/2+2\sum_{i_L=0}(|L|-2).
$$
Esto da la tercera condición y $s$ es múltiplo positivo de cuatro.

Recíprocamente las tres condiciones dan $l=0$, $g=0$, $F=3s/2$ y $c=1+3s/2$. La violación es de una unidad. También las desigualdades de las caídas son automáticas. Para verlo, sumamos las diferencias iniciales y usamos (2). Con $b_L=|L|-2$ para $i_L=0$ obtenemos
$$
 h_{r-2}=\binom{2s+2}{2}-(1+3s/2)-\sum_{i_L=0}\binom{2b_L+1}{2},\qquad
 D=s^2/2-\sum_{i_L=0}\binom{b_L}{2}>0,\qquad J=2D .
$$
En la última desigualdad basta acotar la suma por $\binom{s/4}{2}$.

## 4. Certificado explícito para todas las violaciones

La primera condición del teorema de [Clases excepcionales sobre una recta](../../continuacion-ponderada/geometry/COLINEALES.md) ya da la conclusión. Damos el certificado directo para poder verificarlo sin las construcciones auxiliares de esa nota.

Para una matroide con pesos $a_p$ de masa total $v$ escribimos $H(t)$ para el polinomio $h$ de su dual. Usamos
$$
 (1-t)^3H(t)=1-\sum_L t^{v-w_L}
       +\sum_p(f_p-1)t^{v-a_p}-h_{v-3}t^v .                           \tag{3}
$$
En efecto, un conjunto es independiente en el dual si su complemento tiene rango tres. Para contar tales complementos se resta la contribución de las rectas, se corrige el recuento de los subconjuntos no vacíos de cada punto y se elimina el vacío. La sustitución que da $h$ produce (3), con $h_{v-3}=1-\#\{\text{puntos}\}+\sum_L(|L|-1)$.

### El núcleo

Omitimos los tres unitarios y asignamos transitoriamente peso uno a los $s+1$ puntos restantes. Las rectas de longitud al menos tres del núcleo $Q$ son exactamente las rectas sin unitarios de esa longitud en el original. Cada una tiene longitud a lo sumo $2+s/4<s+1$. En consecuencia $Q$ tiene rango tres.

En tres variables tomamos todos los monomios de grado a lo sumo $d_0=s-2$. Para cada recta de $Q$ de longitud $\ell\ge3$ reservamos un intervalo de abscisas enteras de longitud $b_L=\ell-2$ en $[0,d_0]$. Separamos intervalos consecutivos por una abscisa libre. Hay espacio pues la longitud total con separaciones es a lo sumo $2(s/4)-1\le s-1$. Si el intervalo comienza en $p_L$, quitamos todos los múltiplos de
$$
                       X^{p_L}Y^{s+1-\ell-p_L}.
$$
El exponente de $Y$ es no negativo ya que $p_L+b_L-1\le d_0$. Hasta grado $d_0$ la abscisa de cada múltiplo pertenece al intervalo reservado. Las sustracciones son disjuntas y dan exactamente la serie de (3) hasta grado $d_0$. Los términos de los puntos y de las rectas de dos puntos empiezan más tarde.

El ideal de orden es puro. Si un monomio permitido de grado menor que $d_0$ tuviera sus tres productos por $X,Y,Z$ excluidos, sus abscisas diferirían en a lo sumo uno. Las separaciones obligarían a que un mismo generador prohibido dividiera los tres productos. Dividiría su máximo común divisor, el monomio original.

Ahora reemplazamos cada exponente vectorial $\alpha$ por los ocho vectores $2\alpha+\epsilon$ con $\epsilon\in\{0,1\}^3$. Es un ideal de orden puro de grado $2s-1$. Su serie es $(1+t)^3 H_Q(t^2)$, que por (3) corresponde al núcleo con todos sus pesos duplicados.

### Tres inserciones

Sea $\nu=0,1,2$ la cantidad de unitarios ya insertados y $V=2s+2+\nu$ la masa antes del paso. Desde el nuevo unitario los grupos de puntos previos sobre las rectas tienen masas
$$
                        2+\nu,\quad \underbrace{4,\dots,4}_{s/2}.
$$
Tomamos el ideal de orden en dos variables $E_\nu$ generado por
$$
 X^{a-1}Y^{V-a-1},\qquad a=2+\nu+4j,\qquad 0\le j<s/2 .
$$
En el primer paso contiene la proyección en $X,Y$ del núcleo duplicado. Basta verlo en un maximal de exponentes $(2x+1,2y+1,2z+1)$ con $x+y+z=s-2$. El corte debe pertenecer a
$$
                         [\,2(x+1),\ 2(s-y)\,] .
$$
Sirve el extremo izquierdo si $x$ es par y dos unidades más si $x$ es impar. En ambos casos es congruente con dos módulo cuatro, no supera $2s-2$ porque $s$ es par y el extremo derecho es a lo sumo $2s$. El intervalo mide al menos dos.

En cada paso trasladamos el ideal anterior multiplicando por $Z$ y añadimos $E_\nu$ en el piso $Z^0$. La contención de la proyección garantiza el cierre. Los nuevos maximales tienen todos grado $V-2$. La nueva proyección es $E_\nu$ y está contenida en $E_{\nu+1}$ cuando queda otro paso, porque aumenta en uno cada corte y $V$ también aumenta en uno.

Para verificar la serie, sean $a_0=0<a_1<\dots<a_{b-1}<a_b=V$ los cortes con sus extremos y $q_j=a_j-a_{j-1}$. Sumando sobre las columnas de abscisas $a_{j-1},\ldots,a_j-1$ y altura $V-a_j$ se obtiene
$$
                (1-t)^2 H_{E_\nu}(t)=1-\sum_{j=1}^b t^{V-q_j}+(b-1)t^V .
$$
Por (3), la serie requerida después de insertar el unitario es $tH_{\rm previo}+H_{E_\nu}$. En detalle, al restar $t$ veces el numerador previo al nuevo, cada grupo que ya era recta aporta $-(1-t)t^{V-q_j}$. Si el grupo es un solo punto, la recta nueva junto con el aumento en uno de $f_p$ da el mismo término. Los puntos restantes conservan sus incidencias y el nuevo aporta $(b-1)t^V$. El último coeficiente de $h$ aumenta en $b-1$ por la fórmula tras (3). Junto con las constantes, esto produce $(1-t)^3H_{E_\nu}$. Así la construcción da todos los coeficientes buscados.

## 5. Todos los perfiles de violación

Para $s=4m$ con $m\ge2$ se realiza **toda partición de $m$** como lista de los valores positivos $b_L$ de rectas sin unitarios. El argumento de empaquetado que sigue fue propuesto por otra instancia de Codex durante la revisión.

Tomamos $A$ con los tres unitarios y un doble. Repartimos los $s$ dobles exteriores en dos grupos $H,H'$ de tamaño $2m$ y etiquetamos cada uno por los residuos módulo $2m$. Para el unitario $i=0,1,2$ declaramos rectas los triples formados por ese punto, el doble $x$ de $H$ y el doble $x+i$ de $H'$, para todo $x$.

Para la partición $\lambda$ de $m$ añadimos rectas disjuntas de tamaños $\lambda_i+2$, cada una dentro de uno de los dos grupos. La mayor tiene tamaño a lo sumo $m+2\le2m$. El total de tamaños es a lo sumo $3m$. Colocamos las rectas en tamaño decreciente, con empates arbitrarios, siempre en una mitad que tenga espacio. Si fallara una de tamaño $a$, ambas mitades contendrían ya una de tamaño al menos $a$. Entonces $3a\le3m$, luego $a\le m$. Pero el total incluyendo la fallida sería al menos $2(2m-a+1)+a\ge3m+2$, imposible.

Los pares restantes son rectas de dos puntos. Cada par pertenece a una única recta. Esto define una matroide simple de rango tres, tomando como bases los triples no colineales. En efecto, cualquier par se amplía con algún elemento de cualquier triple no colineal. Las rectas sin unitarios aportan $m=s/4$ a la tercera condición. Cada recta deja al menos ocho puntos fuera. Para $s=8$ y $\lambda=(1,1)$ obtenemos $n=21$, $r=18$, $l=0$, $F=12$, $c=13$, $D=32$, $J=64$ y $h_r=38$.

Para $s$ fijo hay exactamente tantos vectores $h$ en la clase como particiones de $m$. La cantidad de rectas ordinarias sin unitarios se obtiene descontando los pares de dobles ya usados en las demás rectas. Así $\lambda$ determina todas las masas de rectas y, por las diferencias del §2, el vector completo. A la inversa, para cada $j\ge1$ el coeficiente de $t^{n-4-2j}$ en (3) es el opuesto de la multiplicidad de $j$ en $\lambda$, considerando $1\le j\le m$. Ningún otro término interviene en esos grados.

Para $s=4$ los tres emparejamientos agotan los seis pares exteriores. Toda recta de al menos tres dobles usa algún par exterior porque solo un doble pertenece a $A$. Esto impide la tercera condición. El primer ejemplo tiene pues $s=8$.

## 6. Controles

El [programa](control_tablero_con_tres_unitarios.py) y su [registro](tablero_con_tres_unitarios.log) verifican la desigualdad de tres diagonales sobre los $33856$ subconjuntos de marcas en los triángulos de $W=3,4,5$. También construyen los $137$ ejemplos del §5 con $s\le40$ contando todas las particiones. Calculan el vector objetivo a partir de los complementos de rango tres y lo comparan en cada grado con los divisores de los maximales explícitos, tanto en el núcleo como después de duplicar y de cada inserción.

Estos controles finitos no intervienen en la prueba. Para reproducirlos basta ejecutar `python3 control_tablero_con_tres_unitarios.py` con Python 3.10 o posterior.
