# El orden por peso en el plano de Fano con puntos aislados

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Criterio a mano

Tomamos una de las tres filas de [Fano y cortes](FANO_CORTES.md), con o sin la terna $\{l,x,3\}$ de esa nota. Antes de los siete puntos insertamos una lista de puntos aislados, es decir, fuera de toda terna. El orden es por peso no decreciente salvo el último, de peso libre. Todos los pesos son positivos. Para pesos reales definimos la compatibilidad por las ventanas del [Lema 4 de la raíz](../../RESULTADO.md). Para pesos enteros equivalen al anidamiento de las escaleras en el retículo. Los aislados pueden tener cualquier cantidad de pesos distintos.

Escribimos $l,x,d,r,s,g$ para los **pesos** de las letras que en la fila se llaman $l,x,d,3,4,5$. Mantenemos las letras distintas en los empates. Tenemos $l\le x\le r\le s\le g$ y $d\le r$. Usamos

$$
 B=l+d,\quad C=x+d,\quad H=r+s,\quad S=l+C,\quad T=l+g.
$$

Las otras dos parejas de la última palabra pesan $P,R$. Cada una toma una letra de $\{x,d\}$ y otra de $\{r,s\}$. Así $P+R=C+H$. Sea $q=\max(T,P,R)$.

Sean $u_1,\dots,u_k$ los pesos aislados, $U$ su suma. Cada $u_i\le\min(l,d)$. Sea

$$
 \Delta=\left\{\sum_i\epsilon_i u_i:\ \epsilon_i\in\{-1,0,1\}\right\}.
$$

**Teorema.** En el orden indicado hay pila anidada si y solo si se cumple alguna de estas condiciones.

1. $q+U\ge H$.
2. $q\ge S$.
3. $x=l$.
4. $d+U\ge r$.
5. $\Delta\cap[x-l,C-r]\ne\emptyset$.

Con $k=0$ se obtiene el criterio anterior. Con un aislado antepuesto se recupera el caso de [ocho puntos](OCHO_CORTES.md) en esas seis filas. Si fallan las cuatro primeras condiciones, $r<l+d$ como veremos en §2. La quinta queda entonces en $x-l\le u_1\le C-r$. La condición 5 depende de cómo se reparte la masa entre las letras. No basta saber la masa total.

**Ejemplo.** En la segunda fila tomamos pesos $(l,d,x,r,s,g)=(20,21,24,39,40,41)$ y último peso 42. Con $U=9$ tenemos $q=64$, $H=79$, $S=65$ y $d+U=30$. Solo puede servir el intervalo $[4,6]$. Con pesos aislados 1 y 8 las diferencias no negativas son $0,1,7,8,9$. No hay pila en el orden indicado. Con 2 y 7 sirve $7-2=5$, y ninguna suma sin signos sirve.

## 2. Necesidad

Ignorando las letras aisladas, las tres últimas palabras tienen bloques de masas $(B,r,x)$, $(C,H,l)$ y $(T,P,R)$. Las ventanas tienen anchos $s$ y $g$. Los aislados son sueltos en todas ellas.

Supongamos que fallan las condiciones 1 a 4. De $T<S$ sale $g<C$. Como $P+R=C+H$ y $q+U<H$, ambas parejas pesan más que $C+U$. También pesan menos que $S$, así que $l>U$. De $T+U<H$ sale $l+U<r$. Una pareja pesa por lo menos $x+r$ y menos que $S$, luego $r<l+d$ y $d>U$.

En la segunda palabra, $H$ no puede preceder a los dos bloques $C,l$. En efecto, si antes de $H$ solo hay letras aisladas de masa $w$, el corte $w$ necesita en la tercera palabra un corte de masa al menos $w$ formado solo por aislados. Esto vale también para $w=0$. Ninguna pareja cabe en $w+g$ porque $P,R>C+U$ y $T=l+g>U+g$. Al servir $w+H$, un corte con a lo sumo una pareja pesa a lo sumo $q+U<H$. Uno con al menos dos pesa al menos $w+S+H+g-q>w+H+g$. Es imposible. Por inversión tampoco puede ir $H$ después de ambos.

Invertimos si hace falta para tener $C,H,l$ en ese orden. Escribimos $G=C+w$ para la masa anterior a $H$, con $w$ la masa de los aislados antes de ese bloque. Ningún corte de la primera palabra puede caer en $(G,G+r)$, pues la ventana no alcanzaría $G+H$. La masa total de la primera es $S+r+U>G+r$. Un bloque salta desde a lo sumo $G$ hasta al menos $G+r$.

- Si salta $r$ (podemos intercambiar las dos sueltas si $r=x$), debe empezar en $G$. Solo puede tener delante $B$ y aislados de masa $v$. En efecto, $x+U<C$ y $B+x>C+U$. Así $v-w=x-l$. Además $x-l<C-r$ por $r<l+d$.
- Si salta $B$, delante tiene a $r$ porque $B+x+U<C+r$. No tiene también a $x$ porque $r+x>C+U$, por la falla de 4. Si las letras aisladas anteriores pesan $v$, se requiere $r+v\le C+w$ y $B+v\ge C+w$. Es decir $x-l\le v-w\le C-r$.

No hay otro bloque capaz de ese salto. La diferencia $v-w$ pertenece a $\Delta$ aunque los conjuntos que la producen se solapen. Esto prueba 5.

## 3. Suficiencia

En 2 o 3 usamos la pila de Fano y cortes y anteponemos los aislados en el mismo orden a todas sus palabras. Los cortes iniciales se conservan y los demás se trasladan por igual. Hasta llegar a esas palabras insertamos las letras sueltas en ese mismo orden. También podemos dejar de lado de esta forma cualquier subconjunto de los aislados. Las disposiciones se prescriben sobre el alfabeto disponible en cada paso.

Usaremos listas $Y,Z$ de letras aisladas con masas $v,w$ respectivamente. Concatenar no fusiona bloques. Cada corte interior de una lista corresponde a un prefijo de ella, de masa $p$ entre cero y el total.

**Caso 1.** Si $q\ge H$ basta la pila sin aislados. Si no, tomamos en $Y$ letras hasta llegar por primera vez a $v\ge H-q$. Como la pareja con $s$ pesa al menos $s+\min(l,d)$, tenemos $v\le r$. Dejamos aparte el resto. Sea $M$ una pareja máxima. Elegimos una de las otras, $F$, con $l+v\le F\le T$. Si $M$ no es el bloque $T$, tomamos $T$. Si lo es, tomamos la pareja que contiene a $x$, que pesa al menos $x+r$. Sea $E$ la restante. Ordenamos

$$
 r\ x\ B\ Y,\qquad H\ C\ Y\ l,\qquad Y\ M\ E\ F.
$$

El corte $H$ sirve a $r$ y $r+x$. A $r+x+B+p$ lo sirve $H+C+p$ con diferencia $s-l$. En la segunda transición, $v+q$ sirve a $H$ pues $q\le r+g$ y $v\le s$. A $H+C+p$ lo sirve $v+q+E$ con diferencia $v-p+T-F$ entre cero y $g$.

**Caso 4, si 1 a 3 fallan.** Tomamos $Y$ con todos los aislados. Ya vimos que $U<\min(l,d)$ con las solas fallas de 1 y 2. Ordenamos

$$
 r\ x\ B\ Y,\qquad C\ Y\ H\ l,\qquad Y\ P\ R\ T.
$$

A $r$ lo sirve $C$, pues $x\ge U$, $d+U\ge r$ y $C\le H$. A $r+x$ lo sirve $C+U$ con diferencia $d+U-r\in[0,s]$. A $r+x+B+p$ lo sirve $C+U+H$ con diferencia $s+U-l-p\in[0,s]$. En el segundo paso, $U+P$ sirve a $C+p$ porque $C\le P\le C+g-U$. El corte $C+U+H$ se conserva.

**Caso 5, si 1 a 4 fallan.** Elegimos listas disjuntas $Y,Z$ según los signos positivo y negativo en 5. Dejamos aparte los términos de signo cero. Así $x-l\le v-w\le C-r$. Ordenamos

$$
 r\ Y\ B\ x\ Z,\qquad C\ Z\ H\ Y\ l,\qquad P\ R\ Z\ Y\ T.
$$

A $r+p$, con $p$ de $Y$, lo sirve $C+w$. En efecto $r+v\le C+w$ y $C+w\le r+s$ porque $C<r+s-U$, como se deduce de $C+U<P\le q<H$. A $r+v+B$ lo sirve $C+w+H$ con diferencia $s+x-l-(v-w)$ entre cero y $s$. A $r+v+B+x+p$, con $p$ de $Z$, lo sirve el mismo corte, pues la diferencia es $s-l-v+w-p$ y $v+w\le U<l$, $l+U<r$. En la segunda transición, $P$ sirve a $C+p$ para todo prefijo de $Z$ por $C+U<P\le C+g$. Los cortes desde $C+w+H$ hasta $C+w+H+v$ se conservan.

**Inicio de las tres construcciones.** Para las filas completas, en los casos 1 y 4 usamos la disposición $d\ [l\,x]\ Y$ en la palabra anterior. Los cortes $d$ y $S+p$ se sirven con $r$ y $r+S+p$ en la ventana de ancho $r$. En el caso 5 usamos $d\ Y\ [l\,x]\ Z$. Los cortes $d+p$ y $S+v+p'$ se sirven respectivamente con $r+p$ y $r+S+v+p'$. Para la fila sin la terna por $l,x,3$ abrimos los bloques de la primera palabra exhibida y borramos $r$ para formar su predecesora. Las palabras anteriores, en ambos casos, se obtienen abriendo y borrando la mayor letra en cada paso. Es la cuenta de [Fano y cortes, §3](FANO_CORTES.md). $\square$

## 4. Complejidad de decidir si sirve el orden por peso

**Corolario.** Con los pesos enteros positivos en binario, decidir si el orden de inserción por peso admite una pila anidada es NP-completo. Vale incluso para pesos todos distintos y una geometría que consiste en el plano de Fano más puntos aislados más livianos.

Se da la geometría por su lista de ternas y el peso de cada punto, sin expandir sus copias paralelas. El orden está fijado. Una disposición por centro se escribe en espacio polinómico y sus cortes y ventanas se comprueban en tiempo polinómico. Esto da la pertenencia a NP.

Partimos del problema [Subset Sum](https://www.cs.cornell.edu/courses/cs4820/2018fa/lectures/subset_sum.pdf), cuya NP-completitud usamos. Dados enteros positivos $b_1,\ldots,b_m$ y un objetivo positivo $t$, se pide si hay un subconjunto con suma $t$. Eliminar ceros y resolver directamente un objetivo cero permite esta restricción.

Sea $K=1+t+\sum b_i$. Por cada índice $1\le i\le m$ ponemos dos puntos aislados con pesos

$$
 4K\,5^i,\qquad 4(K\,5^i+b_i).
$$

Sea $J=4(t+K\sum_{i=1}^m5^i)$. Entonces $J\in\Delta$ si y solo si la instancia tiene solución. En efecto, dividimos por cuatro. Si los coeficientes del par $i$ son $\alpha_i,\beta_i\in\{-1,0,1\}$, al reducir módulo $K$ resulta $\sum\beta_i b_i=t$, pues la diferencia absoluta es menor que $K$. Al cancelar queda $\sum(\alpha_i+\beta_i-1)5^i=0$. Cada coeficiente tiene valor absoluto a lo sumo tres. Dividiendo por la menor potencia y reduciendo módulo cinco, uno tras otro deben ser cero. Por lo tanto en cada par se toma una letra con signo positivo y se omite la otra. La vuelta toma la segunda letra exactamente para los índices del subconjunto.

Usamos la segunda fila completa, donde el orden relativo es $l,d,x,r,s,g$ y las parejas finales pesan $l+g,d+r,x+s$. Con $U$ suma de las letras aisladas, tomamos

$$
 l=U+J+10,\quad d=l+1,\quad x=l+J,\quad r=l+d-3,\quad s=r+1,\quad g=s+1.
$$

El último punto pesa $g+1$. Los pesos de los aislados son distintos porque $0<b_i<K$, y el orden descrito es estricto. Se tiene $q=x+s$, $H-q=r-x=U+8$, $S-q=2$, $r-d=l-3>U$ y $x>l$. Fallan 1 a 4. La condición 5 pide una suma de $\Delta$ en $[J,J+3]$. Todos los términos y $J$ son múltiplos de cuatro, de modo que exige exactamente $J$. La cantidad de puntos es $2m+7$ y cada entero se escribe con $O(m+\log K)$ bits. Esto da la reducción. $\square$

La dificultad se refiere a las pilas del orden prescrito sobre la entrada comprimida. En esta familia existe una pila con orden libre, por [la Proposición F de Pegados](PEGADOS_Y_DOMINANCIA.md) y la inserción de puntos aislados al principio. El resultado no establece dificultad alguna para decidir la conjetura de Stanley.


## 5. Revisión y controles

La [primera revisión](REVISION_FANO_AISLADOS.md) y la [segunda](REVISION_FANO_AISLADOS_B.md) son de dos instancias independientes de IA. Se precisó la convención para pesos reales, se comprobó el destino del enlace a la clasificación de ocho puntos y se incorporó el ejemplo de masa fija.

El [control](control_fano_aislados.py) compara el criterio y las ventanas en 372 ejemplos con hasta dos aislados. El [registro](control_fano_aislados.log) incluye las cinco condiciones y 85 casos sin pila en el orden dado. Se reproduce con `python3 -B control_fano_aislados.py`. Las pruebas a mano no dependen de estos controles.
