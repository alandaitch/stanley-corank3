# Tres rotulados del plano de Fano con pesos arbitrarios

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado a mano

Consideramos el orden de inserción $0,1,2,3,4,5,6$, con pesos reales $0<a_0\le\cdots\le a_5$. El último peso es libre. Damos un criterio exacto de pila anidada en ese orden para los tres rotulados de Fano que fallan en el orden puro con la pila D. Los tres están en [Dominancia de un lado, §§5–6](DOMINANCIA_DE_UN_LADO.md). La cuenta de tres ya estaba en [Rectas de tres, segunda nota, §13](../../avances-2026-11-28/rectas-de-tres-2/RESULTADO.md).

| Rectas | $l$ | $x$ | $d$ | $W_6$ |
|---|---:|---:|---:|---|
| $013,024,056,125,146,236,345$ | 0 | 1 | 2 | $[05],[14],[23]$ |
| $014,023,056,125,136,246,345$ | 0 | 2 | 1 | $[05],[13],[24]$ |
| $014,025,036,123,156,246,345$ | 1 | 2 | 0 | $[15],[24],[03]$ |

En cada fila llamamos $q$ a la masa máxima entre las tres parejas de $W_6$. Escribimos

$$
 H=a_3+a_4,\qquad S=a_0+a_1+a_2.
$$

**Proposición.** El orden admite pila anidada si y solo si

$$
 q\ge\min(H,S)\quad\text{o}\quad a_x=a_l\quad\text{o}\quad a_3=a_d. \tag{1}
$$

El resultado trata una pila con orden prescrito. La existencia de una pila para el plano de Fano con orden libre y pesos arbitrarios ya era conocida. Véase [Pegados y dominancia, Proposición F](PEGADOS_Y_DOMINANCIA.md).

**Consecuencia para pesos casi iguales.** Si $a_i=N+e_i$, $0\le e_0<\cdots<e_5$ y $N>\sum_{i=0}^5 e_i$, entonces $H<3N\le S$. Las parejas de $W_6$ que no tocan a $5$ pesan menos que $H$. Por (1) hay pila exactamente cuando

$$
 e_3+e_4\le e_l+e_5.
$$

Las dos primeras filas resuelven la pregunta [C7 de la concordancia](CONCORDANCIA_NOV_DIC.md). El dato estaba en [G2, §6](G2_CON_PESOS.md) para la primera y en [Criterio sin pesos, §5](CRITERIO_SIN_PESOS.md) para la segunda. La tercera es la del Hecho F3. Los empates importan. En la segunda fila con $e=(0,1,2,2,8,9)$, ejemplo de la revisión del criterio, $e_0+e_5<e_3+e_4$ pero $[24]$ pesa $H$.

## 2. Prueba

Una transición de $D_i$ a $D_{i+1}$ pide para cada corte propio de masa $u$ de $D_i$ un corte de $D_{i+1}$ en $[u,u+a_i]$. Los extremos se sirven solos. Se puede invertir todo por complementos.

Las palabras de los tres rotulados tienen la misma forma. Llamamos $B=[l\,d]$, $C=[x\,d]$, $J=[3\,4]$ y $b=a_l+a_d$, $c=a_x+a_d$. Entonces

$$
 W_3:\ d,[l\,x],\qquad W_4:\ B,3,x,\qquad W_5:\ C,J,l.
$$

La palabra $W_6$ tiene $[l\,5]$ y otras dos parejas que unen a $x,d$ con $3,4$, una letra de cada lado. Cada una de esas dos parejas pesa entre $c$ y $c+a_5$. También $a_l+a_5\le c+a_5$ pues $a_l\le a_x$. En particular $q\le c+a_5$.

**Necesidad.** Supongamos $q<H$ y $q<S$. Si $J$ va en una punta de $D_5$, por inversión podemos ponerla primera. Ningún primer corte de $D_6$ llega a $H$. Todo segundo corte pesa al menos $S+H+a_5-q>H+a_5$. Falla la ventana de $H$. Así que $J$ está en el medio. Por inversión queda $D_5=C\ J\ l$, con cortes propios $c,c+H$.

Si $D_4$ termina en una letra suelta $y\in\{3,x\}$, su último corte propio tiene masa $u=S+a_3-a_y=c+a_l+a_3-a_y>c$. Se necesita $u+a_4\ge c+H$, o sea $a_l\ge a_y$. Como $a_l\le a_x\le a_y$, resulta $a_x=a_l$.

Si $D_4$ termina en $B$, su último corte propio pesa $u=a_3+a_x$. Se tiene $u+a_4<c+H$ por $a_d>0$. Luego $u\le c$, que obliga a $a_3=a_d$.

**Suficiencia.** Empezamos siempre con $D_2=0\ 1$ y $D_3=d\ [l\,x]$. El corte $a_d$ sirve al de $a_0$. En $D_4$ usaremos $3\ x\ B$ o $B\ 3\ x$. En la primera, $a_3$ sirve a $a_d$. En la segunda sirve $b=a_d+a_l$.

- Si $q\ge H$ o $q\ge S$, tomamos $D_4=3\ x\ B$ y $D_5=J\ l\ C$. El corte $H$ sirve tanto a $a_3$ como a $a_3+a_x$. Si $q\ge H$, ponemos en $D_6$ una pareja máxima primero y una de las parejas que no tocan a $5$ al final. El corte $q$ sirve a $H$ porque $q\le c+a_5\le H+a_5$. El segundo corte sirve a $H+a_l$. En efecto, aumenta desde $q$ en al menos $a_l$ y deja un sufijo de masa al menos $c$.
- Si $q\ge S$, con los mismos $D_4,D_5$ también se puede poner una pareja máxima al final de $D_6$. El segundo corte $S+H+a_5-q$ está entre $H+a_l$ y $H+a_5$, pues $S\le q\le c+a_5$ y $S=c+a_l$. Sirve a los dos cortes de $D_5$.
- Si $a_x=a_l$ o $a_3=a_d$, tomamos $D_5=C\ J\ l$ y ponemos $[l\,5]$ al final de $D_6$. El primer corte de $D_6$ cae en $[c,c+a_5]$ y el segundo es $c+H$. Con $a_x=a_l$ tomamos $D_4=B\ 3\ x$. Sus cortes son $c$ y $c+a_3$, servidos por $c$ y $c+H$. Con $a_3=a_d$ tomamos $D_4=3\ x\ B$. Sus cortes son $a_3$ y $c$, ambos servidos por $c$.

Esto prueba (1). $\square$

En pesos generales la segunda posibilidad del primer término de (1) tiene efecto propio. En la primera fila con pesos de las letras $(1,2,3,4,5,6)$ se tiene $q=7<H=9$, pero $q\ge S=6$. La segunda frontera de la última disposición puede servir a los dos cortes previos.

## 3. Clasificación con hasta siete puntos

**Extensión a mano.** El criterio (1) vale también para las tres filas sin la recta $\{l,x,3\}$. Las palabras desde $W_4$ no cambian. La necesidad solo usó esas palabras. Para la suficiencia tomamos $D_4$ como antes. Para $D_3$ abrimos los bloques de $D_4$ y borramos $3$. Para $D_2$ borramos también $2$. Todas las letras en esas dos palabras son sueltas. Al agregar $2$ cada corte se conserva o aumenta en $a_2$. En la transición a $D_4$ los cortes en bordes se conservan o aumentan en $a_3$. Un corte interior de $B$ se sirve completando la pareja si está antes de $3$. Si está después, usamos el corte anterior a $B$ en $D_4$, que sustituye la primera letra de la pareja por $3$. La diferencia está en $[0,a_3]$ en ambos casos.

**Resultado asistido por cómputo.** Para cualquier sistema rotulado de hasta siete puntos y pesos positivos no decrecientes salvo el último, hay pila anidada en el orden prescrito salvo exactamente cuando hay siete puntos, el sistema es una de esas seis filas y falla (1) en ella.

El argumento solo necesita comprobar los sistemas donde la dominancia falla en el orden puro. Para los demás se aplica el Lema 5 de la raíz. Para cada sistema restante, con variables reales positivas ordenadas, formamos una disyunción por las disposiciones de cada palabra. Una disposición es alcanzable si alguna disposición alcanzable anterior tiene, para cada corte propio, un corte nuevo en la ventana. La palabra de una letra es siempre alcanzable. Por inducción, la disyunción final equivale a que exista pila en el orden dado. Basta verificar que la diferencia lógica con el criterio anunciado es insatisfacible. Los tamaños de uno y dos puntos son inmediatos.

El [control](control_fano_cortes.py) genera las ternas sin catálogo. En cada tamaño de 3 a 7 recorre los subconjuntos de ternas en orden fijo y descarta una inclusión cuando se repite un par. Ejecuta la búsqueda de [dominancia](control_dominancia_ternas.py) en el orden puro. Como en [Pegados, §9](PEGADOS_Y_DOMINANCIA.md), hasta seis puntos no hay fallas y con siete hay 14 entre 5596 sistemas. El [registro](control_fano_cortes.log) muestra las 14 respuestas de z3 con aritmética lineal real exacta. Cada una es `unsat` para la discrepancia. Se reproduce con `python3 -B control_fano_cortes.py`.

La [revisión independiente por IA](REVISION_FANO_CORTES.md) repitió el recorrido con otro método y da construcciones a mano para los ocho casos universales entre los 14. Así se puede prescindir de z3 en la deducción a partir de la lista. El uso del cómputo para obtener la lista se mantiene.

La clasificación se refiere al orden fijado. No descarta pilas con otros órdenes. El [Teorema 2 de la raíz](../../RESULTADO.md) ya daba existencia con orden libre para cualquier geometría de hasta nueve puntos.
