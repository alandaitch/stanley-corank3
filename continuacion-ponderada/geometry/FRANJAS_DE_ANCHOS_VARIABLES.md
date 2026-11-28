# Recortes binarios con tamaños de rayo arbitrarios

Un centro tiene cualquier multiplicidad positiva. Los puntos exteriores tienen un mismo peso positivo.
Escribimos $g_i$ para las cardinalidades de sus rayos, en un orden elegido.
Las rectas exteriores son aquellas que evitan el centro.
El mayor tamaño exterior es $H$.
Fijamos una potencia de dos $D\ge H-1$ y ponemos $T_k=k(k+1)/2$.

Para cada potencia de dos $r$ entre dos y $D$, definimos
$$
 A_{<r}=\sum_{i<j}g_i(g_j\bmod r).
$$
Para un entero $a\ge1$ ponemos $h=a\bmod r$ y $u=\min(h,r-1-h)$.
Definimos $F_r(a)=T_u+((T_a-T_u)\bmod r)$, usando el resto no negativo.

**Teorema.** Supongamos que para cada ancho $r$ se cumple
$$
 A_{<r}\ \le\ \sum_{L\ {
m exterior}} F_r(|L|-1). \tag{1}
$$
Entonces el vector dual ponderado es una O-sucesión pura.
Para el algoritmo de franjas siguiente, esas condiciones también son necesarias.

**Algoritmo.** Trabajamos primero con peso unitario exterior.
La franja del rayo $j$ tiene ancho $g_j$ y altura $S_j=\sum_{i<j}g_i$.
Se lee desde la derecha de la escalera hacia su izquierda.
Separamos $\lfloor g_j/D\rfloor$ franjas de ancho $D$.
Repartimos el resto según su escritura binaria.
Las nuevas franjas conservan la altura $S_j$.
Estas piezas son los rectángulos iniciales; descartamos las alturas nulas.

Procesamos los anchos $r=D,D/2,\dots,1$.
Al comienzo necesitamos un tramo de cada ancho hasta $|L|-1$, por cada exterior $L$.
En cada ancho concatenamos verticalmente los rectángulos disponibles.
Se incluyen los iniciales de ese ancho y los recibidos de anchos mayores.

Con $r\ge2$, sean $b_i$ las demandas pendientes.
Estas decrecen hasta $r-1$; la demanda $b_r$ puede ser cualquiera.
Ponemos primero $b_r$ filas de una parte $r$.
Luego ponemos $b_{r-i}$ filas de partes $(i,r-i)$, para $1\le i<r/2$, en ese orden.
La monotonía garantiza $b_i\ge b_{r-i}$.
Si faltan filas, el algoritmo falla.
De lo contrario, bisecamos verticalmente todo el rectángulo restante.
Sus mitades entran a la etapa siguiente.
Allí estarán también las franjas iniciales de ancho $r/2$.
Con ancho uno sólo se colocan unidades.
Finalmente invertimos las concatenaciones, respetando cada intervalo de alturas.

La [prueba de las costuras](FRANJAS_POR_MITADES.md) sigue siendo válida.
En detalle, entre dos filas del prefijo cada corte interno avanza a lo sumo uno.
Si existe algún corte interno, el último está en $r/2-1$.
Debajo, ambas mitades marcan su extremo derecho en todas sus filas.
La marca $r/2$ cubre ese último corte, también al usar intervalos recortados.
La columna derecha completa impide atajos entre franjas distintas de la escalera.
Así se conserva exactamente la distancia horizontal desde cada sitio hasta la próxima marca.
El [criterio de marcas](../raiz/MARCAS.md) da la pureza.
La dilatación exterior permite cualquier peso común exterior.

**Cálculo de las condiciones.** Seguimos por separado una exterior y llamamos $a=|L|-1$.
En cada etapa se pueden emparejar sus longitudes $r-i$ con sus propios $i$.
Tras la etapa $r$, queda el prefijo $1,\dots,u$ y eventualmente una longitud $r/2$.
En efecto, para $r=D$, antes de procesar había sólo el prefijo hasta $a\le D$.
El trámite retira $D$ si estaba presente.
Para cada longitud por encima del medio, retira también su complemento respecto de $D$.
Queda el prefijo anunciado y se conserva el medio cuando estaba presente.
Esto también funciona para $a=D$, cuando sólo sobrevive el medio.

Si venimos de $2r$, el prefijo que llega mide $v=\min(a\bmod 2r,2r-1-(a\bmod 2r))$.
Cumple $0\le v\le r-1$, y puede acompañarlo una longitud $r$.
La etapa elimina esta última y pliega el prefijo en el medio.
Su nuevo largo es $\min(v,r-1-v)=u$.
La longitud $r/2$ queda exactamente cuando $v\ge r/2$.
En particular la demanda agregada para la próxima etapa decrece hasta su penúltimo ancho.
Como se retiraron filas enteras de ancho múltiplo de $r$, el área restante es congruente a $T_a$.
Esto identifica la longitud opcional por el resto y prueba que dicha área es $F_r(a)$.
En particular el resto usado en su definición vale cero o $r/2$.

Las franjas iniciales menores que $r$ todavía no están disponibles.
Su área es $A_{<r}$, por la escritura binaria de cada $g_j$.
El área total del tablero es $\sum_L T_{|L|-1}$, contando pares en rayos distintos.
Antes de procesar $r$, ya se ocuparon las filas atendidas en etapas anteriores.
Entre lo disponible en $r$ y lo gastado en ese ancho, queda área
$$
 \sum_L F_r(|L|-1)-A_{<r}.
$$
Ambos conteos disponibles y gastados son múltiplos de $r$.
Por tanto el signo de esa diferencia decide exactamente la disponibilidad requerida.
En el ancho uno la igualdad del área agota simultáneamente todas las filas y demandas. □

**Dos rayos sin divisibilidad.**
Supongamos que todos los rayos desde el tercero tienen tamaños múltiplos de $D$.
Sea $2^v$ la mayor potencia de dos que divide $g_2$.
Para cada exterior que cruza los dos primeros rayos, supongamos
$2^{v+1}\nmid\binom{|L|}2$.
Entonces vale el teorema anterior.
En efecto, para $r\le2^v$ se tiene $A_{<r}=0$.
Para los anchos restantes se tiene $A_{<r}=g_1(g_2\bmod r)\le g_1g_2$.
Hay exactamente $g_1g_2$ rectas cruzadas, una por cada pareja entre ambos rayos.
Cada una deja $F_r(|L|-1)\ge1$ por la congruencia anterior.
Esto demuestra todas las condiciones (1).
En particular basta que cada exterior cruzada tenga cardinal congruente a dos o tres módulo cuatro.
Si solamente el primer rayo incumple la divisibilidad, todas las áreas $A_{<r}$ se anulan.

**Ensayos y límite.**
El [programa](franjas_de_anchos_variables.py) construye incidencias por parejas y recorre cada sitio.
También compara los signos de (1) con la ejecución, incluyendo los rechazos.
En 140 espacios obtuvo 139 mosaicos y comprobó 939.914 distancias.
Hubo 70 casos del corolario de dos rayos.
En $PG(2,3)$, el ancho dos exige 18 unidades de área restante y dispone de cero.
Ese ejemplo impide afirmar que esta división binaria resuelve todas las geometrías. [Registro](franjas_de_anchos_variables.log)

## Última etapa con dominós verticales

En el ancho dos se puede reemplazar la condición (1) por
$$
 \big\lfloor\#\{i:g_i\text{ impar}\}/2\big\rfloor
 \le\sum_L F_2(|L|-1).
$$
Se mantienen las pruebas de los anchos cuatro en adelante.
Sean $a_1,a_2$ las cantidades de unidades y doses disponibles antes del ancho dos.
Así, $a_1=\sum_L F_2(|L|-1)$.
Las columnas iniciales de ancho uno tienen área $V$ en total.
Hay una por cada rayo impar con prefijo de altura positiva.
Enumeremos los rayos impares. Sólo los de índice par tienen prefijo de altura impar.
Su número es el lado izquierdo de la desigualdad.

Pongamos $u=\min(a_1,V)$. Las unidades disponibles y $V$ tienen igual paridad.
Esto resulta porque los demás rectángulos pendientes tienen ancho dos.
Podemos distribuir $u$ unidades en las columnas, completando sus alturas con dominós verticales.
En efecto, necesitan hasta una unidad obligatoria por columna de altura impar.
Las unidades restantes pueden reemplazar dominós por parejas.
Los dominós usados tampoco exceden $a_2$, por el área total.
Cada dominó lleva su marca en su sitio superior.
Desde el inferior, ningún camino puede mejorar el costo uno.
Las franjas horizontales conservan su borde derecho completo o terminan en el borde físico.
Quienes entraran lateralmente a una columna vertical ya habrían alcanzado ese borde marcado.
También se conservan las costuras desde los anchos mayores.
Las columnas verticales eran iniciales y nunca pertenecieron a una bisección superior.
Los tramos restantes llenan los rectángulos de ancho dos mediante el algoritmo anterior. □

En Fano con un centro genérico adicional, todas las siete exteriores tienen tamaño tres.
La división horizontal pide 21 unidades de área residual y dispone de siete.
Con dominós verticales bastan tres. El programa verifica sus 21 casillas.

El [segundo programa](../local/rev_franjas_binarias.py) comprobó 115.247 distancias físicas. [Registro](../local/rev_franjas_binarias.log)
La [tercera implementación](../hall/rev_anchos_variables.py) probó 2.101 disponibilidades en 600 espacios. [Registro](../hall/rev_anchos_variables.log)
