# Rectas de hasta cuatro puntos fuera de un centro

**Teorema.** Sea $N$ una matroide ponderada de rango tres, sin lazos.
Fijemos un punto $p$ de la simplificación.
Supongamos que cada recta que evita $p$ contiene a lo sumo cuatro puntos.
Supongamos también que los pesos exteriores tienen un valor común $q\ge1$.
El peso del centro puede ser cualquier entero positivo.
Entonces el vector $h$ de $N^*$ es una O-sucesión pura.
Las rectas por el centro pueden tener cualquier longitud.

Denotaremos por $P$ la contracción del centro, suprimiendo sus restantes copias.
Sus grupos son las rectas por $p$, quitando el propio $p$.
Supongamos primero $q=1$ y escribamos $W$ para el número de puntos exteriores.
En cualquier orden de grupos, sus tamaños son $g_1,\ldots,g_s$.
Escribamos $l_i=g_1+\cdots+g_i$.
La escalera $E$ es la unión de los rectángulos
$[0,W-l_i)\times[0,l_i)$ sobre los cortes $i<s$.
Todas las coordenadas son enteras. Sus esquinas tienen grado $D=W-2$.
La profundidad de $v$ será $D-|v|$, donde $|v|$ suma ambas coordenadas.

Si el exterior tiene rango dos, $N$ es suma directa con la clase del centro.
Multiplicar su escalera por la columna del centro certifica el resultado.
Desde ahora suponemos que el exterior conserva rango tres.

## Cantidades de sitios disponibles

Sea $f_j$ el número de sitios de profundidad exactamente $j$.
Para $i=0,1,2$, sea $C_i$ la clase de profundidades congruentes con $i$ módulo tres.
Pongamos $B=|E|$. Entonces
$$
 |C_1|\ge\lfloor B/3\rfloor,\qquad |C_2|\ge\lfloor B/6\rfloor. \tag{1}
$$

**Prueba.** La banda del grupo $i<s$ tiene altura $g_i$ y anchura $W-l_i$.
Su rincón superior derecho tiene profundidad cero.
Por tanto su contribución por profundidades es $[g_i]_t[W-l_i]_t$.
Aquí $[g]_t=1+\cdots+t^{g-1}$.
Multiplicar por $(1-t)^2$ y telescopar da
$$
 (1-t)^2\sum_{j\ge0}f_jt^j=(s-1)-\sum_{i=1}^s t^{g_i}+t^W. \tag{2}
$$
En efecto, cada sumando de la izquierda aporta $(1-t^{g_i})(1-t^{W-l_i})$.
Los términos $t^{g_i+W-l_i}=t^{W-l_{i-1}}$ cancelan los interiores.
Sumemos los coeficientes del lado derecho en exponentes congruentes con dos.
De la izquierda obtenemos $\sum_r(f_{3r}-2f_{3r+1}+f_{3r+2})$.
Concluimos
$$
 B-3|C_1|=\mathbf1_{W\equiv2\pmod3}-\#\{i:g_i\equiv2\pmod3\}\le1.
$$
Esto da la primera desigualdad.

Para $1\le k<W$, dividir (2) por $1-t$ muestra
$f_k-f_{k-1}=s-1-\#\{i:g_i\le k\}\ge-1$.
Para $k\ge W$ la diferencia es cero.
Luego
$$ f_{3r}+f_{3r+1}+f_{3r+2}\le3f_{3r+2}+3. $$
Si $f_{3r+2}$ es positivo, la derecha no excede $6f_{3r+2}$.
Los niveles no vacíos son consecutivos desde cero hasta $D$.
Puede quedar una sola terna final parcialmente vacía, de masa hasta tres.
Por tanto $B\le6|C_2|+3$. Esto prueba (1). $\square$

## Construcción de las marcas

Sea $e_j$ la cantidad de rectas con $j$ puntos que evitan $p$.
Cada par de puntos de grupos distintos determina exactamente una recta exterior.
Los pares de grupos distintos se cuentan mediante las bandas de $E$.
De ahí
$$ B=e_2+3e_3+6e_4. $$
El histograma objetivo tiene cantidades
$$
 F_0=e_2+2e_3+3e_4,\qquad F_1=e_3+2e_4,\qquad F_2=e_4.
$$
En efecto, una recta simple de $j$ puntos aporta $j-1,j-2,\ldots,1$.
Su escalera bidimensional es un triángulo de celdas hasta grado $j-2$.
Por (1) se tiene $F_2\le |C_2|$ y $F_1\le |C_1|$.

Elijamos $F_2$ sitios de $C_2$.
Reunamos todos sus sucesores inmediatos pertenecientes a $E$.
Cada sucesor está en $C_1$ y hay a lo sumo $2F_2$.
Como $2F_2\le F_1$, completemos esos sucesores hasta $F_1$ sitios de $C_1$.
Dejemos todos los sitios elegidos sin marcar. Marquemos los demás.
Las esquinas tienen profundidad cero y están marcadas.

Todo sitio elegido de $C_1$ tiene al menos un sucesor.
Todos sus sucesores pertenecen a $C_0$ y están marcados.
Su distancia noreste a una marca vale uno.
Todo sitio elegido de $C_2$ tiene sucesores, todos elegidos en $C_1$.
Así, su distancia a una marca vale dos.
Las otras distancias valen cero. Esto da las cantidades $F_0,F_1,F_2$.
El criterio de pegado por marcas en MARCAS.md prueba el resultado para $q=1$.

## Multiplicidad exterior común

Ahora cada punto exterior tiene peso $q$.
La escalera exterior se obtiene reemplazando cada celda por un cuadrado de lado $q$.
Marquemos solamente el rincón superior derecho de cada cuadrado correspondiente a una marca original.
Consideremos el sitio fino $(qx+i,qy+j)$, con $0\le i,j<q$.
Una marca fina lo domina exactamente cuando la marca gruesa domina $(x,y)$.
La distancia fina vale
$$
 qd(x,y)+(q-1-i)+(q-1-j).
$$
Luego el nuevo histograma vale $[q]_t^2 F(t^q)$, escribiendo $F(t)=\sum_jF_jt^j$.
Esta transformación también vale para el histograma de cada recta exterior.
En efecto, su escalera sufre la misma sustitución por cuadrados.
Sus profundidades sufren exactamente la transformación de grados anterior.
El criterio de pegado vuelve a aplicarse, para cualquier peso del centro. $\square$

## Controles

cuatro_exteriores.py enumera las marcas y comprueba los histogramas recta por recta.
En 284 configuraciones recalcula el vector matroidal completo por subconjuntos etiquetados.
El registro incluye dos ejemplos adicionales, entre ellos $PG(2,3)$.
El control independiente rev_marcado4.py también prueba las capacidades de las clases residuales.
