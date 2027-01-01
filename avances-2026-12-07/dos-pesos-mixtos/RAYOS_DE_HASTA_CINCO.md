# Centros colineales con rayos de hasta cinco y un umbral cúbico

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ de rango tres sin lazos. En su simplificación cada punto
$p$ tiene un peso entero positivo $a_p$, su multiplicidad.
Supongamos que todos los puntos de peso mayor que uno, llamados
centros, están en una recta $A$. Sean $n$ la cantidad de puntos
exteriores a $A$, y $m$ la de todos los puntos de peso uno,
incluidos los $g=m-n$ de $A$. Los rayos ordinarios de un centro
son sus rectas distintas de $A$, quitándole el centro. Son grupos
de exteriores. Sea $h_p$ el máximo de sus tamaños y $h$ el máximo
entre centros.

**Teorema candidato.** Si hay centros y
$$
                         h_p\le a_p+2\quad\text{para cada centro},
$$
el vector $h$ del complejo de independencia de $N^*$ es una
O-sucesión pura bajo cualquiera de las condiciones siguientes.

* $h\le 4$, o bien $h=5$ y $m\ge22$.
* $h\ge 3$, $b=h-2$ y $m\ge (8b+1)b(b+1)+b+1$.

Aquí usamos $h$ sin subíndices solo como máximo numérico de tamaños
de rayos en la prueba. No hay restricciones de tamaño para las
rectas que evitan los centros, incluida la cantidad de unitarios que
pueden quedar en $A$. No se acota el número de caídas. En particular
si los rayos ordinarios tienen hasta cuatro puntos no se necesita
comprobar nada más. Si no hay centros el caso es simple en el dual
y basta [D′](../../continuacion-2026-11-27/informe.md).

La segunda condición tiene prueba a mano. Para la primera usamos
además una verificación finita. No se supone que las particiones de
los centros formen una cadena de refinamientos.

## 2. Una lista y una proyección

Pongamos $Q$ igual al conjunto de los $m$ unitarios. Una lista de
centros aplica el pegado de [Torneos de cortes](TORNEOS_DE_CORTES.md),
§2, con núcleo $Q$. Los $g$ puntos de $A$ ya están en $Q$. Para cada
centro sus rayos en $Q$ constan de los ordinarios y una última parte
común de tamaño $g$ que se omite si es cero. Toda pareja de centros
genera la recta que contiene esa parte. Por este motivo se debe
ajustar la fórmula de la serie del pegado al dejar esa parte en
el núcleo, como se detalla abajo.

Ordenamos los centros por $h_p$ creciente, desempatando por número
creciente de partes de tamaño $h_p$. En cada centro se ponen los
rayos ordinarios por tamaño decreciente y al final la parte común.
Si $e_i(x)$ es la primera suma parcial estrictamente mayor que $x$
en el centro $i$, para $0\le x<m$, se tiene
$$
                    e_i(x)\le e_{i+1}(x)+a_{i+1}.                    \tag{1}
$$
La parte común coincide. Si $h_i<h_{i+1}$ los saltos ordinarios de
salida son a lo sumo $h_{i+1}-1$ y los de llegada al menos uno.
En empate coincide todo el prefijo de partes máximas de la salida,
y luego se aplica la misma cuenta.

Necesitamos para el último centro un ideal puro de grado $m-3$ con
serie $H_3(Q)$ en la notación de Torneos, proyectado dentro del
tablero $E$ de alturas $m-e(x)$. Si el núcleo tiene rango menor
tomamos el ideal vacío. Para $m<3$ también es vacío. Hay una
precisión importante en este pegado. Cada tablero $E_i$ está en
$0\le x<n$, pues la parte común va al final. En la lista de
Torneos ponemos **solo ese ancho** $n$ aun cuando $g>0$.
En detalle, con sumas parciales de pesos $s_i$, $s_0=0$, total
$D$, se traslada el ideal del núcleo a partir de $z=D$ y se añaden
las partes
$$
 0\le x<n,\qquad s_{i-1}\le z<s_i,\qquad
                      0\le y<m-e_i(x)+D-s_i.
$$
Por (1) y la proyección queda un ideal. Los máximos de cada parte
siguen teniendo grado $m+D-3$, ya que $n$ es extremo de todas las
composiciones. Su serie total, denotando por $T$ el conjunto de los
centros, vale
$$
             t^D H_3(Q)+[n]H_2(T)+\sum_i t^{D-a_i}[a_i]H(E_i).
$$
Con dos o más centros para generar se requiere algún exterior y
los unitarios de $A$ son libres. Por ello aparece $[n]H_2(T)$.
Con un solo centro se requieren dos rayos de su composición contando
la parte común, lo que da el último término. Sin centros elegidos
se requiere generar en $Q$. Así se obtiene la serie buscada.

## 3. Cotas para la proyección

Podemos suponer que $Q$ tiene rango tres. Usamos
[Capas de rayos](CAPAS_RAYOS.md), CR, §1, en el centro final con
el orden ya fijado. Sean $L\ge H$ las dos mayores longitudes de
rectas en $Q$, contando empates, y $k=m-L$. Sea $B$ el número
de rectas menos uno. Ponemos
$$
      N_0=kL+\binom k2,\qquad T_0=\lfloor k/2\rfloor+\binom{H-1}2 .
$$
Llamamos secundarias a todas las rectas excepto una mayor.
Suman $N_0$ parejas. Por intersección $H\le k+1$.
Para $i\ge1$ sea $R_i$ la suma de $(u-1-i)_+$ sobre tamaños $u$
de las secundarias. Se cumplen
$$
 \begin{split}
 B&\ge\max\{(L-1)(H-1)+1,\ kL-\tbinom k2\},\\
 2N_0&\le i(i+1)B+(H+i)R_i.                                    \tag{2}
 \end{split}
$$
En efecto las parejas entre las dos rectas mayores, excluyendo
de ambas el posible punto común, producen rectas distintas entre sí
y de las dos elegidas. Además, al unir cada uno de los $k$ puntos
con todos los de la mayor, las repeticiones se pagan con pares de
los $k$ puntos, cada par a lo sumo una vez. La segunda desigualdad
sale de $u(u-1)\le i(i+1)+(H+i)(u-1-i)_+$.

Con recorte de $\ell$ capas en CR, $0\le\ell\le h-2$ si $h\ge3$,
se reemplazan los tamaños $u$ de los rayos, incluida la parte común,
por $\max(2,u-\ell)$ cuando $u\ge2$. El parámetro $k$ de CR no
aumenta, pues el máximo disminuye a lo sumo $\ell$. Tampoco aumenta
la segunda longitud. Sea $V$ la lista decreciente de los rayos
ordinarios de tamaño al menos tres. Para (M) de CR basta
$$
 B-\ell m+\binom{\ell+1}2+
 \sum_{u\in V}\left(\binom u2-\binom{\max(2,u-\ell)}2\right)
                            \ge T_0.                              \tag{3}
$$
En efecto, el margen antes del recorte es $B$, y omitimos el ahorro
de la parte común. No se pide (3) si $\ell=0$ o $H=2$.

La parte común empieza en $n\ge k$, así que no impone (R). Si
$h\le2$ basta recorte cero. En adelante sea $b=h-2\ge1$.
Con $\ell=b$ vale (R) automáticamente y así podemos suponer $H\ge3$.
Si falla (R) para $\ell=0$, entonces $R_b\le k-1$, pues el índice
de fallo es a lo sumo $b$ y $R_i$ no crece con $i$. Por (2),
$$
               B\ge \frac{k(m-b-1)}{b(b+1)} .                    \tag{4}
$$
Aquí se usó $2N_0=k(m+L-1)$ y $H\le L$.

## 4. Demostración del umbral cúbico

Si $4k\le m$ y $L>h$, alcanza un argumento directo. Al quedar
la mayor recta fuera de los rayos ordinarios, el primer rayo
ordinario de tamaño $h$ sigue siendo secundario tras todo recorte
si conserva tamaño al menos tres. Por lo tanto cumple (R) al
empezar en cero. Si no hay otro de tamaño al menos tres basta el
recorte cero. En otro caso sea $u$ el segundo tamaño ordinario y
tomemos $\ell=u-2$. Cada uno de los dos primeros rayos deja al menos
$u-1$ puntos fuera de la mayor recta, de modo que $k\ge 2(\ell+1)$.
Ya vale (R). Por (2) y $H\le k+1$,
$$
  B-\ell m-T_0\ge (k-\ell)m-2k^2\ge0 .
$$
Esto prueba (3).

Con la cota inferior sobre $m$ del enunciado, $4k\le m$ implica $L>h$. Si
$4k>m$ y falla (R) con recorte cero, promediamos (4) con
$B\ge (H-1)(H-2)$ de (2). Resulta
$$
 B\ge \binom{H-1}2+\frac{k(m-b-1)}{2b(b+1)}
   \ge \binom{H-1}2+\frac{k}2+4bk\ge T_0+bm .
$$
Se puede usar $\ell=b$. Esto da la segunda condición del teorema.

## 5. El caso $3\le h\le5$

Para $m\le10$ basta Torneos, pues $n\le10$ y todos los exteriores
son unitarios. Si $m\ge11$ y $4k\le m$ de nuevo $L>h$. Queda
un cálculo finito con
$$
 m_0\le m<(8b+1)b(b+1)+b+1,\quad h\le L<m,\quad
          4k>m,\quad 3\le H\le\min(L,k+1).
$$
Usamos $m_0=11$ si $h\le4$ y $m_0=22$ si $h=5$.
Sea $V$ cualquier lista decreciente en sentido amplio de enteros
entre tres y $h$, encabezada por $h$ y de suma a lo sumo $m$.
Si tiene al menos dos partes, la segunda no pasa de $H$. Además
$$
             \sum_{u\in V}(u-1)\le k+(h-1)\mathbf1_{L=h},
$$
pues solo se puede coincidir con la mayor si $L=h$. Si la segunda
parte es $u$, entonces $B\ge hu+1$ por las parejas entre los dos
rayos disjuntos, además de sus dos rectas.

Supongamos que todos los recortes fallan. Mantenemos una cota inferior
entera para $B$, iniciada por (2) y la cota de los rayos disjuntos.
Para $\ell=0,\ldots,b$, cuando $\ell=0$ o (3) está garantizada
por esa cota, debe fallar (R). Entonces para algún rayo ordinario
$r\in V$ con suma previa $c<k$ e índice $i=r-\ell-2\ge1$ se cumple
$$
 H-1-i\ \le R_i\ \le P=c+\ell+\sum_{u\in V}\min(\ell,(u-1-i)_+).
                                                                    \tag{5}
$$
En efecto, el fallo acota por $c$ la suma secundaria recortada,
y la pérdida en la suma total está acotada por lo que se añade
a $c$, contando a lo sumo $\ell$ por la parte común. Al excluir
el máximo, la pérdida no aumenta. La segunda recta da la cota de
la izquierda. Usamos entonces (2) para aumentar la cota de $B$
hasta el mínimo, entre los posibles fallos, de
$$
               \left\lceil \frac{2N_0-(H+i)P}{i(i+1)}\right\rceil .
$$
Si no hay candidatos a fallo, terminamos. En particular para
$\ell=b$ hace falta solo (3). Si no garantizamos (3) en una etapa
no es necesario mejorar la cota allí.

Para abreviar se puede anticipar la cota de recorte cero usando
$R_b\le k-1$, sin precisar el rayo que falla. Para $0<\ell<b$,
si (3) ya se cumple contando solo el ahorro del primer rayo, se
puede probar también cada índice $1\le i\le b-\ell$ con
$P=k-1+\ell\lfloor m/(i+2)\rfloor$. Hay a lo sumo esa cantidad
$\lfloor m/(i+2)\rfloor$ de rayos que pueden perder, contando la
parte común dentro de la partición. Si estas cotas previas aseguran
(3) para $\ell=b$ con el primer rayo, no hay que enumerar $V$.

## 6. Resultado del barrido

El [programa](control_rayos_de_hasta_cinco.py) y su
[registro](rayos_de_hasta_cinco.log) son parte de la prueba de la
primera condición. Se ejecuta con Python 3 y aserciones activas.

~~~sh
python3 -B control_rayos_de_hasta_cinco.py | diff - rayos_de_hasta_cinco.log
~~~

| $h$ | Ternas $(m,L,H)$ | Ternas que necesitan $V$ | Listas comprobadas |
|---:|---:|---:|---:|
| 3 | 301 | 0 | 0 |
| 4 | 76 275 | 14 | 72 |
| 5 | 1 978 714 | 185 | 8657 |

No quedó ningún fallo simultáneo para todos los recortes. Esto
completa la primera condición. El barrido no incluye el intervalo
$11\le m\le21$ para $h=5$. En la revisión apareció que si el
margen de una etapa intermedia no está garantizado hay que pasar
al recorte siguiente, sin dar por terminada la verificación.
La comprobación anterior ya incorpora esta precisión. $\square$
