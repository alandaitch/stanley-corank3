# Tres pesos y todos los tipos de ternas, sin cotas de tamaño

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Teorema

Sea $N$ un matroide simple de rango tres. Damos a cada punto un peso entero positivo y lo sustituimos por esa cantidad de elementos paralelos. Llamemos $\widehat N$ al matroide obtenido.

**Teorema.** Si hay a lo sumo tres pesos distintos y toda recta de $N$ con cuatro o más puntos está contenida en la clase de peso mínimo, el vector $h$ de $\widehat N^*$ es una O-sucesión pura.

En particular, para rectas de a lo sumo tres puntos se admiten todas las incidencias entre los tres colores, todas las multiplicidades positivas y todas las razones de pesos. El número de puntos es arbitrario. La demostración es a mano. Para una franja pequeña de parámetros se da además una comprobación por ordenador.

El resultado con dos clases, los casos sin ternas arcoíris o sin máximo doble y el de clase superior suficientemente grande tienen antecedentes específicos. Véanse [Cubo de tres pesos](CUBO_TRES_PESOS.md), [Cinco tipos sin cota](CINCO_TIPOS_SIN_COTA.md) y [Dos primeras](DOS_PRIMERAS.md). El paso que completa aquí los tres pesos consiste en escoger el nivel inicial de las ternas arcoíris según el color que dispone de una pareja permanente.

## 2. Organización de la prueba

Con un solo peso sirve la dilatación de [D′](../../continuacion-2026-11-27/informe.md). Con dos pesos y un solo punto de peso mayor usamos la misma base monocroma. La fila de ese punto contiene las parejas de puntos inferiores en ternas por él y el resto en sueltas. Recibe el ideal de la base por [Extremos, argumento de la primera clase](EXTREMOS_TIPOS.md), incluso cuando la base tiene rango menor que tres. Con dos o más puntos de peso mayor repartimos esa clase en dos partes no vacías de igual peso. Así en todos los casos restantes hay tres clases no vacías $A,B,C$, con tamaños $a,b,c$ y pesos $\alpha\ge\beta\ge\gamma$.

Usamos los números de ternas
$$
 Z=\#ABC,\qquad U_i=\#Aii,\qquad P_i=\#AAi\quad(i=B,C),\qquad F=\#AAA.
$$
El mecanismo común es la pila virtual de [Todos los tipos, §2](TODOS_LOS_TIPOS.md). El orden de inserción de las clases es $C,B,A$. Las filas de $B$ pagan las ternas en $B\cup C$ que salen de $C$. En las filas de $A$ solo importa realizar, sumadas sobre ellas, las seis cantidades anteriores. Una pareja de letras de pesos $u,v$ en una fila de centro de peso $w$ resta el producto $[u]_x[v]_x[w]_x$ en $T(1,x)$, con $[u]_x=1+\cdots+x^{u-1}$. Las ventanas de cortes permiten encajar los ideales y mantienen la pureza. La [cuenta por último punto exterior](EXTREMOS_TIPOS.md) incluye la base de rango bajo y las rectas largas internas de $C$.

Escribamos
$$
 b_B=b,\quad b_C=c,\qquad P_i=aq_i+m_i,\quad 0\le m_i<a.
$$
La unicidad de la recta por un par da
$$
 2(U_i+P_i)+Z\le ab_i,\qquad P_B+P_C+3F\le\binom a2. \tag{1}
$$
Una pareja permanente de color $i$ aporta $a$ de los pagos $P_i$ mediante dos llegadas en tiempos complementarios. Algunas construcciones cambian esos tiempos y compensan los pagos en otras filas.

Tres reducciones iniciales son suficientes para pasar al caso central.

- Si $Z=0$, usamos [Mixtas constantes](MIXTAS_CONSTANTES.md) con $s=0$, pues cada centro aporta a lo sumo $\lfloor b_i/2\rfloor$ parejas de color $i$.
- Si $b,c$ tienen la misma paridad, aplicamos [Tres pesos de igual paridad](TRES_PESOS_IGUAL_PARIDAD.md).
- Si $q_B=q_C=0$, con $a=1$ aplicamos [Dos primeras, §1](DOS_PRIMERAS.md) al perfil de la única fila y con $a=2$ usamos [Dos arriba](DOS_ARRIBA.md). Para $a\ge3$ y paridades distintas se aplican [los dos repartos a mano](DESIGUAL_A_MANO.md).

## 3. Elección de la cantidad inicial de mixtas

Quedan $Z>0$, $b,c$ de paridades distintas y al menos un cociente positivo. Sea
$$
 r=\lceil Z/a\rceil.
$$
Tenemos $1\le r\le\min(b,c)$ por (1). Llamemos $T_0$ al color con $b_{T_0}-r$ par y $J_0$ al otro. Al subir $r$ en una unidad se intercambian esos papeles.

**Si $q_{T_0}>0$**, elegimos $s=r+1$. En efecto $P_{T_0}\ge a$ y $Z>a(r-1)$ dan
$$
 ab_{T_0}\ge 2P_{T_0}+Z>a(r+1),
$$
luego $b_{T_0}\ge r+2$. Además $b_{J_0}\ge r+1$ por paridad. La elección es admisible incluso si $r=1$.

**Si $q_{T_0}=0$**, necesariamente $q_{J_0}>0$. Con $r=1$ aplicamos [Una mixta y permanentes del color con suelta](UNA_MIXTA_J.md), pues $0<Z\le a$ y $P_{T_0}<a\le P_{J_0}$. Con $r\ge2$ elegimos $s=r$.

En las dos ramas pendientes se tiene $2\le s\le\min(b,c)$. Llamemos ahora $T$ al color con $b_T-s$ par y $J$ al de $b_J-s$ impar. Se cumple a la vez
$$
 q_J>0,\qquad 0\le\Delta=as-Z<2a.
$$
El nivel $s$ sirve para parametrizar la construcción. En el extremo $\Delta=2a-1$ se empieza realmente con $s-1$ mixtas.

Ponemos $R_i=b_i-s-2q_i$. De (1) resulta $2(U_i+m_i)\le aR_i+\Delta$, de donde $R_i>-2$. Por paridad $R_T\ge0$ y $R_J\ge-1$. La tabla agota los valores posibles.

| Condición | Construcción |
|---|---|
| $\Delta=2a-1$ | [Permanente impar, §4](PERMANENTE_IMPAR.md) |
| $\Delta\le2a-2$, $R_J\ge1$, $R_T\ge2$ | [Permanente impar, §§2 y 3](PERMANENTE_IMPAR.md) |
| $\Delta\le2a-2$, $R_J\ge1$, $R_T=0$ | [Ninguna pareja libre en el lado par](IMPAR_PERMANENTE_T_CERO.md) |
| $\Delta\le2a-2$, $R_J=-1$ | [Una letra todavía ocupada](RESIDUO_NEGATIVO.md) |

Cada fila de la tabla cubre todos los valores de $D=a-1-2(q_B+q_C)$, incluidos los extremos permitidos por (1). En cada fila se cumplen las hipótesis de la construcción indicada, manteniendo los colores y frecuencias elegidos. Esto concluye la prueba. $\square$

## 4. Dependencias y alcance

Los [dos repartos](DESIGUAL_A_MANO.md) y su [revisión independiente](REVISION_DESIGUAL_A_MANO.md) permiten completar el caso sin permanentes a mano, incluidas las correcciones de tamaño tres de [Desigual doce, §3](DESIGUAL_DOCE.md). Para el mismo caso con paridades distintas, la [prueba inicial asistida por cómputo](DESIGUAL_DOCE.md) examina $3\le a\le12$. Dos programas independientes verifican 38 804 calendarios y se resuelven dos casos por escrito. Desde $a=13$ hay una [prueba directa](DESIGUAL_SIN_PERMANENTES.md) y la [variante de la revisión](REVISION_DESIGUAL_SIN_PERMANENTES.md) sirve desde diez. Los cálculos enumeran parámetros de filas, sin cota en el tamaño del matroide ni en los pesos.

La prueba deja abiertos el caso de un número arbitrario de pesos con todas las ternas y el de rectas largas que mezclan las clases. El teorema trata la familia del §1 y no resuelve la conjetura general de corrango tres.

[Primera revisión del conjunto](REVISION_TRES_PESOS_TODAS_LAS_TERNAS.md) y [segunda revisión](REVISION_TRES_PESOS_TODAS_LAS_TERNAS_B.md). La segunda incluye una tercera comprobación independiente de la franja finita, con el mismo resultado. Cada componente tiene además las revisiones citadas en su nota.
