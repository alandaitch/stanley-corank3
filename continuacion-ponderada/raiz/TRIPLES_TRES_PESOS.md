# Triples con un testigo de peso mínimo

Sea $H$ un conjunto de puntos de peso común $b$ en una simplificación de rango tres.
Los restantes puntos tienen pesos arbitrarios mayores o iguales que $b$.
Cada recta no ordinaria es una triple con un punto de $H$ y dos extremos exteriores.
Asociamos una arista entre sus extremos. Ningún par exterior se repite.

**Teorema.** Supongamos que $S$ contiene al menos un extremo de cada arista.
Si $|S|\le|H|$, el vector $h$ del dual ponderado admite un ideal puro.

**Prueba.** Ordenemos primero las parejas $(u,h_u)$, para $u\in S$, usando testigos distintos.
A continuación pongamos todos los puntos restantes.
En el modelo uniforme los cortes después de posiciones consecutivas delimitan las cajas.
Usamos posiciones numeradas desde cero.
Una caja $(i,j)$ representa los cortes después de $i,j$, donde $i<j$.
Para una arista tomemos sus posiciones $i<v$, con el extremo anterior en $S$.
Borramos la caja $(i,v-1)$. Existe porque el testigo de $i$ ocupa $i+1$.
Diferentes aristas borran diferentes cajas.

En la celda con extremos $i,v$, la altura perdida vale exactamente $b$.
Si $v=i+2$, solamente desaparece un intervalo de altura $b$.
Para $v>i+2$ se conserva $(i+1,v-1)$ porque su primera posición contiene un testigo.
Ese vecino pierde sólo $w_{i+1}=b$. Todo subintervalo propio pierde al menos $b$.
Así, el [lema de pérdidas por celda](../hall/PRIVADAS.md) da el producto invertido
$$[w_i]_T[b]_T[w_v]_T.$$
Las celdas de cajas conservadas tienen pérdida cero.

En la simplificación uniforme cada soporte de tres puntos distintos genera.
En la geometría descrita dejan de generar exactamente los soportes de esas triples.
Ningún soporte con más puntos deja de generar.
Las elecciones no vacías en las tres clases aportan tres factores $1-T^{w}$.
Tras dividir por $(1-T)^3$ e invertir respecto del grado superior, queda el producto anterior.
Esto también resulta directamente del conteo de subconjuntos generadores.
Por tanto borrar las cajas da exactamente el vector solicitado.
Los ápices conservados tienen grado común $\sum_i w_i-3$.
Al existir una base, el polinomio resultante es no nulo. $\square$

**Teorema de tres colores.** Sean $H,A,C$ tres conjuntos con pesos constantes $b,a,c$.
Supongamos $b\le a,c$ y que toda recta no ordinaria tiene un punto de cada conjunto.
Entonces el dual ponderado satisface la conjetura, sin restringir el número de rectas.

**Prueba.** Sean $k=\min(|A|,|H|)$ y $T$ la cantidad de triples.
Cada par entre $A,C$ ocurre en una sola recta. Lo mismo vale entre $H,C$.
Así $T\le k|C|$. Intercalemos $k$ puntos de $A$ con $k$ testigos distintos de $H$.
Siguen los sobrantes de ambos conjuntos y todos los puntos de $C$.
Hay $k|C|$ celdas con extremo inicial emparejado y extremo final en $C$.
Elijamos cualesquiera $T$.
Cada celda elegida pierde exactamente $[a]_T[b]_T[c]_T$ por el argumento precedente.
Todas las triples reales requieren ese mismo polinomio.
La suma coincide independientemente de las incidencias individuales.
La pureza viene de los restantes ápices uniformes. $\square$

**Controles.** Se verificaron los pares de cada espacio antes de calcular el histograma.
Se incluyeron restricciones de cuadrados latinos cíclicos con abundantes triples.
[Reconstrucción por columnas](testigos_minimos.py) · [Registro](testigos_minimos.log)
· [Control independiente](../hall/rev_minimo_triple.py)
