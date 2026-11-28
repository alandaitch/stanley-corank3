# Un umbral uniforme en la cantidad de clases múltiples

Sea $N$ un espacio lineal ponderado de rango tres.
Designemos $t$ puntos antiguos que generan rango tres.
Sus pesos son enteros positivos. Los $r$ puntos restantes tienen peso uno.
Sea $K\ge3$ un entero que domina todas las masas de recta finales.
No restringimos las incidencias entre puntos antiguos y nuevos.

**Teorema.** Si
$$r\ge 2^{20}(t+1)(t+K^2)K^3,$$
el vector $h$ del dual es una O-sucesión pura.
Tanto $t$ como $K$ pueden crecer.

Podemos elegir como antiguos todas las clases múltiples y hasta tres puntos unitarios.
Por tanto, con masas lineales acotadas basta que las clases múltiples crezcan como $o(\sqrt r)$.
Con una cantidad fija de clases múltiples basta $K=o(r^{1/5})$.
Ambas afirmaciones son asintóticas para familias con $r\to\infty$.

## El rectángulo disponible

Sea $n$ la suma de pesos finales.
Conservemos sólo las rectas no ordinarias disjuntas del núcleo entre las unidades nuevas.
Agreguemos puntos genéricos simples hasta alcanzar $n$ puntos.
Toda pareja todavía libre se completa con su recta ordinaria.
Las rectas conservadas ya cumplían unicidad por parejas.
El resultado es un espacio lineal simple de rango tres con longitud máxima hasta $K$.
Su numerador, hasta grado $d=n-3$, contiene exactamente las pérdidas de aquellas rectas conservadas.
Por el [lema de pisos intactos](../hall/PISOS_INTACTOS.md), hay un ideal puro con ese numerador.
En el plano de grado $d$ contiene un rectángulo de altura $D$ y ancho $A_0-D$, donde
$$A_0=(n-1)/(K(K-1))-2K-3,$$
si $1\le D\le n-K$. Los anchos se interpretan mediante abscisas enteras $0\le x<A_0-D$.

## Suministro para las componentes

Usamos los [panales con grupos mixtos](../geometry/PANALES_CON_RECTAS_MIXTAS.md).
Su construcción y su prueba local por mínimos comunes múltiplos permiten las siguientes elecciones.
Fijemos $q=32K^2$. A un antiguo $p$ le corresponden $f_p\le t-1$ rectas antiguas.
Las rectas finales por $p$ con otro antiguo contienen, en conjunto, hasta $K f_p$ unidades nuevas.
Las otras $r_p\ge r-K(t-1)$ se reparten en grupos entre uno y $K$.
Elijamos un tamaño $b$ cuyos grupos aporten la mayor masa total.
Disponemos de al menos $r_p/K$ vértices en grupos de ese tamaño.

Destinamos una componente con $f_p$ caras al primer grupo de panales.
Agregamos $q-1$ componentes con una cara cada una.
Así, aristas menos vértices suman $f_p-1$, aunque separamos físicamente las componentes.
En cada componente de $f$ caras elegimos el primer múltiplo $A$ de $b$ superior a $20K$.
Ponemos $B=A+1$ y escogemos el primer $L\ge40K$ congruente con $-1$ módulo $b$.
Entonces $A\le21K$, $B\le21K+1$ y $L\le41K-1$.
Los segmentos de $b$ vértices cubren toda la parte fija del panal.
Usan exactamente
$$(f+1)(L+1)+2f(A+B-1)\le (125f+42)K$$
vértices, por el conteo de lados y juntas de la construcción.
Por antiguo, el consumo fijo es hasta $(125t+167q)K$.
El umbral propuesto da $r_p/K\ge(r-Kt)/K>(125t+167q)K$.
Por ejemplo, $125t+167q\le5344(t+K^2)$ y $r/(2K)\ge5344(t+K^2)K$.
Reservamos todos esos grupos antes de distribuir los restantes.

Asignemos cada grupo restante a una componente de menor masa total.
Ninguna masa final supera $\max((125t+42)K,r_p/q+K)$.
En efecto, justo antes de su última asignación, una componente mínima no supera el promedio final.
Las componentes que no reciben nada adicional conservan su masa inicial.
Los grupos asignados se colocan consecutivamente en la cola exterior de su componente.

## Dimensiones y pureza

Un panal de $f$ caras tiene ancho fijo hasta $(41+22f)K$.
Su altura es $(A+B)f\le43fK$.
La cola horizontal requiere a lo sumo un sitio por vértice asignado.
Por tanto, cada ancho completo es hasta $r/q+200(t+1)K$.
Las masas y distancias para controlar los tres hijos de un monomio son hasta $K+1$.
Separamos las franjas en altura por $10K$ y dejamos ese mismo margen exterior.
Las rectas antiguas necesitan hasta $\binom t2$ franjas individuales.
La suma de caras es hasta $t(q+t)$ y hay $tq$ componentes.
Por consiguiente basta una altura entera
$$D=128(tq+t^2+1)K.$$
Queda incluido el margen en cada junta y a ambos extremos.

La hipótesis da $D\le4096(t+1)(t+K^2)K\le r/(256K^2)$.
También $220(t+1)K\le r/(256K^2)$ y $2K+4\le r/(256K^2)$.
Como $r/q=r/(32K^2)$, las tres cotas garantizan
$$D+r/q+200(t+1)K+20K < r/K^2-2K-4\le A_0.$$
También $D<n-K$. Todo el dibujo cabe en el rectángulo, con sus márgenes.
Podemos trasladar cada generador asignándole los exponentes restantes en la tercera coordenada.
La misma holgura asegura su no negatividad.

La [prueba por franjas](../geometry/PANALES_CON_RECTAS_MIXTAS.md) cuenta los conos de cada grupo.
En un antiguo unitario también funciona por truncación.
Un grupo individual de tamaño uno no afecta los grados considerados, y los mayores sí pueden afectarlos.
La contribución de cada componente al coeficiente de intersección es su cantidad de grupos más $f-1$.
Al sumar las componentes de $p$, queda su cantidad total de grupos más $f_p-1$.
Los generadores individuales pagan todas las rectas antiguas con su masa final.
Los generadores nuevos actúan dentro del rectángulo protegido.

En detalle, un padre que tenga un hijo bloqueado por estos generadores está a distancia hasta $K+1$.
Todas sus extensiones al grado final quedan en el rectángulo por el margen.
La prueba local de pureza garantiza allí un hijo permitido.
Un padre sin hijos recién bloqueados conserva alguno por la pureza del ideal auxiliar.
Así el ideal final es puro. La identidad por clausuras le da el vector requerido. $\square$

El [control numérico](umbral_uniforme_panales.py) verifica dimensiones y reparto de grupos.
La [auditoría independiente](../geometry/rev_umbral_panal.py) incluye enteros de hasta $10^{32}$.
[Registro](umbral_uniforme_panales.log) · [Registro independiente](../geometry/rev_umbral_panal.log)
