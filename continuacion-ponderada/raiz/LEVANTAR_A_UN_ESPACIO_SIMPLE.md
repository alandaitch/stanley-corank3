# Sustituir una geometría ponderada por una simple

Sea $S$ un espacio lineal de rango tres con pesos positivos, de masa total $W$.
Para $m\ge3$, escribamos
$$
 v_m=\#\{L:w(L)=m\}-\sum_{p:w_p=m}(d_p-1),
$$
donde $d_p$ cuenta las rectas por $p$.

**Criterio.** Exijamos $v_m\ge0$. Formemos una lista con $v_m$ copias de $m$ para $m\ge4$.
Ordenemos los tamaños de mayor a menor.
Comencemos con $F=0$. Antes de cada tamaño $s$, exijamos $W^2>(s-1)(2F+W)$.
Después aumentemos $F$ en $\binom s2$.
Si $v_3>0$, exijamos al terminar
$$v_3+F\le\frac{W^2-3W+2\gcd(W,3)}6.$$
Entonces existe un espacio simple de rango tres sobre $W$ puntos con idéntico vector $h$ dual.
Por el [resultado para dual simple](../../continuacion-2026-11-27/informe.md), ese vector admite un ideal puro.

**Por qué bastan esos tamaños.** Para $j\ge3$ agrupamos subconjuntos de copias que no generan rango tres.
Cada uno de rango dos determina una sola recta.
Uno de rango uno aparece en las $d_p$ rectas de su punto.
Por tanto el número de generadores de tamaño $j$ es
$$\binom Wj-\sum_{m\ge3}v_m\binom mj.$$
Ningún subconjunto de tamaño menor que tres genera. Los complementos de los generadores son independientes del dual.
Se recuperan todos sus números de caras y, con ellos, su vector $h$.
En cualquier espacio simple los $v_m$ son exactamente las cantidades de rectas largas.

**Construcción del espacio auxiliar.** Pongamos un grafo sobre $W$ vértices.
Sus aristas son los pares ya consumidos por las rectas elegidas.
Un orden aleatorio de vértices selecciona los que preceden a todos sus vecinos.
Los seleccionados forman un conjunto independiente. Su tamaño esperado es $\sum_x1/(1+d_x)$.
Cauchy lo acota inferiormente por $W^2/(W+2F)$.
La desigualdad del criterio asegura un independiente de tamaño $s$.
Lo declaramos recta y ocupamos sus $\binom s2$ pares.
También se puede construir el independiente eligiendo un vértice de grado mínimo repetidamente.
En efecto, eliminarlo junto con sus vecinos descuenta a lo sumo uno del potencial anterior.
Los grados restantes sólo disminuyen.

Para las triples, identifiquemos los vértices con $\mathbb Z/W$.
Pongamos como candidatas las ternas distintas con suma cero, sin importar su orden.
Hay $W^2$ soluciones ordenadas si permitimos repeticiones.
Cada igualdad entre dos posiciones da $W$ soluciones.
Cuando coinciden las tres, hay $\gcd(W,3)$ soluciones.
Inclusión y exclusión da el cociente del enunciado después de dividir por seis.
Cada par ocupado invalida hasta una candidata. Tomamos cualesquiera $v_3$ que sobrevivan.
Completamos los pares restantes con rectas de dos puntos.
Cada pareja pertenece a exactamente una recta.
Toda longitud pedida es menor que $W$, pues $S$ tiene rango tres.
Con $W\ge3$, el resultado tiene rango tres. $\square$

El [constructor](levantar_a_simple.py) verificó el espectro numérico de cada reemplazo.
Incluyó 210 geometrías, 91 reemplazos y un caso adicional con una recta de masa ocho.
El [segundo constructor](../hall/rev_reemplazo_simple.py) reconstruyó 16.930 rectas.
Incluyó puntos racionales sobre una cúbica y una recta de masa doce.
[Primer registro](levantar_a_simple.log) · [Auditoría independiente](../hall/rev_reemplazo_simple.log)

**Límite.** Duplicar todos los puntos de Fano da $W=14$ y $v_6=7$.
Siete rectas simples de seis puntos requerirían 105 parejas, cuando sólo hay 91.
El espacio ponderado ya está cubierto por dilatación. El reemplazo simple falla aquí.

**Consecuencia para muchos puntos genéricos.** Sea $t_j$ la cantidad original de puntos de peso $j$.
Agreguemos $r$ puntos unitarios, con sólo rectas ordinarias fuera de las rectas antiguas.
Para $m\ge3$ resulta $v_m(r)=v_m(0)+r(t_{m-1}-t_m)$.
Cada par nuevo-antiguo aporta una recta de peso $w_p+1$.
El grado de cada punto antiguo aumenta en $r$, justificando la fórmula.
Si $t_{m-1}\ge t_m$ para todo $m\ge3$, todas las pendientes son no negativas.
Supongamos además $v_m(0)\ge0$ cuando la pendiente es cero.
Entonces todos los $v_m(r)$ son no negativos para $r$ suficientemente grande.
La mayor masa de recta permanece acotada. El gasto $F$ y $v_3(r)$ son $O(r)$.
Las disponibilidades del criterio crecen cuadráticamente en $W+r$.
Así toda ampliación de ese tamaño admite un reemplazo simple.
El umbral se calcula comprobando un número finito de desigualdades lineales y cuadráticas.

Para ponderaciones originales arbitrarias, otra construcción agrega varias grillas unitarias.
Permite conservar coordenadas reales o racionales, cuando las hay.
[Grillas, familia con rectas de masa doce y pruebas](../hall/AMPLIAR_CON_GRILLAS.md)
