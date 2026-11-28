# Cuatro rectas no ordinarias con todas las multiplicidades libres

**Teorema.** Sea $N$ una matroide sin lazos de rango tres.
Supongamos que su simplificación tiene hasta cuatro rectas con al menos tres puntos.
Todos los pesos de las clases paralelas pueden ser enteros positivos independientes.
El vector $h$ del dual de $N$ admite un ideal puro de monomios.

Usaremos la [extensión principal sobre tres rectas](../raiz/EXTENDER_TRES_RECTAS.md).
Esa extensión requiere tres proyecciones compatibles del ideal inicial.
Las construiremos directamente mediante losas, siguiendo [la construcción del marco](../local/MARCO_SIN_INTERIOR.md).

## Elección del triángulo

Hasta tres rectas ya están cubiertas por el resultado de extensiones principales.
Si cuatro rectas largas pasan por un punto, sirve el [haz ponderado](../raiz/EXTENDER_TRES_RECTAS.md).
En otro caso elegimos tres rectas sin punto común.
Existen porque las intersecciones de una pareja de rectas tienen como máximo un punto.
Si toda terna fuera concurrente, una misma intersección pertenecería a las cuatro.

Creamos un punto formal distinto para cada intersección ausente entre las tres elegidas.
Cada punto nuevo pertenece únicamente a sus dos lados, entre las rectas distinguidas.
Completamos por parejas las restantes incidencias.
La condición de una sola recta por pareja se conserva.
Estas tres intersecciones son distintas y forman una base.
En efecto, la recta por dos de ellas es un lado y excluye la tercera.

Numeremos los vértices $0,1,2$ cíclicamente.
Llamemos $L_i$ al lado por $i$ y $i+1$. Llamemos $K$ a la cuarta recta.
Ésta contiene a lo sumo un vértice, pues dos ya determinan un lado.
Incluimos inicialmente los tres vértices y todos los puntos de $K$.
Cada lado incluye así su intersección con $K$, cuando existe.
Agregaremos después sus demás puntos y finalmente los puntos fuera de las cuatro rectas.

Trabajamos inicialmente con pesos positivos para los vértices formales.
Sean $w_v$ los pesos, $W$ su suma actual y $a_i=w_i$.
Escribimos $w(A)=\sum_{v\in A}w_v$.
Las coordenadas de los monomios son enteras no negativas.

## Ideal inicial sobre las cuatro rectas

Para cada $i$ pongamos $r=i+2$ y $j=i+1$, módulo tres.
Contraigamos un representante de $i$, omitiendo sus copias restantes.
Sus grupos son los demás puntos ordenados por las rectas incidentes en $i$.
Coloquemos primero el grupo $L_r\setminus\{i\}$, que contiene $r$.
Coloquemos último el grupo $L_i\setminus\{i\}$, que contiene $j$.
Son distintos porque los tres vértices son independientes.
El resto puede ordenarse arbitrariamente.
Si $i\in K$, sus otros puntos forman un único grupo intermedio.
Esta posibilidad comprende las concurrencias triples con $K$.

Cada corte propio $c$ de la lista da el rectángulo de anchuras
$(c,W-a_i-c)$ en los ejes $(r,j)$.
Su unión $E_i$ es la escalera ponderada de rango dos.
Consideremos la losa $D_i$ formada por $E_i$ y el intervalo $0\le x_i<a_i$.
Sea $I=D_0\cup D_1\cup D_2$.

Todos los máximos de cada losa tienen grado $W-3$.
En efecto, las esquinas de $E_i$ tienen grado $W-a_i-2$.
Así $I$ es un ideal puro.

Justifiquemos su serie graduada. La losa $D_i$ representa los soportes generadores que contienen $i$.
En el numerador normalizado esos soportes aportan el factor $1-t^{a_i}$ y la contracción.
Esto da el intervalo de anchura $a_i$ multiplicado por su escalera.
Para $i\ne j$, la intersección $D_i\cap D_j$ tiene anchuras
$$a_i,\quad a_j,\quad W-w(L_{ij}),$$
en los ejes respectivos, donde $L_{ij}$ es la recta por $i,j$.
En efecto, el grupo de $j$ en $E_i$ es extremo.
En la franja $x_j<a_j$ la anchura disponible en el tercer eje es $W-w(L_{ij})$.
Simétricamente ocurre lo mismo en $E_j$.
Esta caja cuenta exactamente los soportes que contienen $i,j$.
Deben encontrar algún punto exterior a $L_{ij}$ para generar.
Los demás puntos de esa recta participan libremente.
La intersección triple tiene anchuras $a_0,a_1,a_2$, pues los vértices forman una base.
Cuenta los soportes que contienen la base.
Todos los soportes generadores tocan esa base, pues los restantes puntos pertenecen a $K$.
La inclusión y exclusión identifica así la serie de $I$ con el polinomio requerido.

En particular, no necesitamos que los puntos exteriores a los vértices tengan rango tres.
La misma igualdad vale cuando uno de los vértices pertenece a $K$.

## Las tres proyecciones para extender los lados

Fijemos el lado $L_i$ con extremos $i,j$ y opuesto $r$.
En la futura contracción por un punto principal de $L_i$, ordenemos así las partes.
Tomemos la lista de $E_i$, excepto su último grupo.
Refinemos cada grupo restante en puntos individuales, colocando primero a $r$.
Añadamos por último $L_i$ entero, incluyendo $i$.
Sea $F_i$ su escalera en ejes $(r,j)$.
Comprobemos la proyección de las tres losas.

- Para $D_i$, todos los cortes anteriores siguen presentes.
  Sus anchuras en $r$ permanecen iguales. Sus anchuras en $j$ crecen en $a_i$.
  La proyección está contenida en $F_i$.
- Para $D_r$, la coordenada $r$ es menor que $a_r$.
  La anchura en $j$ no supera $W-a_r$.
  El primer corte $a_r$ cubre esa proyección.
- Para $D_j$, la coordenada $j$ es menor que $a_j$.
  La anchura en $r$ no supera $W-w(L_i)$.
  En efecto, el grupo de $i$ en $E_j$ está primero y tiene masa $w(L_i)-a_j$.
  El último corte $W-w(L_i)$ cubre toda esa proyección.

Por tanto las tres proyecciones de $I$ satisfacen simultáneamente las inclusiones necesarias.
Cada punto restante de los lados es una extensión principal sobre su propio lado.
Su otra recta con dos puntos previos sería una quinta recta no ordinaria.
Tampoco puede pertenecer a otro lado designado ni a $K$, por la elección inicial.
El lema de extensiones principales permite agregarlos con sus pesos arbitrarios.
Conserva una escalera compatible por cada lado durante todo el proceso.

## Restauración de puntos genéricos y formales

Para el primer punto exterior a la unión, elija cualquier pared compatible superviviente.
En su misma orientación, refine la parte del lado en puntos individuales.
La escalera aumenta y ahora representa la contracción por ese punto genérico.
Apile su peso por eliminación y contracción.
La proyección del resultado es exactamente la escalera de individuales utilizada.
Para insertar otro genérico, añada el último como parte individual al final de esa lista.
Los cortes previos siguen incluidos. Así bastó una sola pared para todas las restauraciones.

Finalmente asignemos peso cero a los vértices formales.
Para justificarlo, multipliquemos los pesos verdaderos por $d$ y mantengamos los formales en uno.
Todas las cajas construidas tienen anchuras $du+v$ con $u,v$ enteros no negativos.
Conservemos las cajas de anchuras $u$, descartando aquellas con alguna anchura cero.
Cada caja no vacía tiene suma de anchuras igual al peso verdadero.
Por tanto generan un ideal puro del grado correcto.

En ambos numeradores normalizados evaluemos $t=s^{1/d}$ para $0<s<1$.
En la inclusión y exclusión de cajas, las anchuras de las intersecciones son mínimos.
Divididas por $d$, convergen a los mínimos de las anchuras $u$.
Queda el numerador de las cajas finales.
Un soporte generador que contenga un vértice formal aporta un factor $1-s^{1/d}$ y desaparece.
Los demás dan los soportes generadores de la restricción verdadera, que sigue teniendo rango tres.
Ambos numeradores finales coinciden para todo $s$ del intervalo, así que son idénticos. ∎

**Controles.** cuatro_rectas.py reconstruye las losas por incidencias y cada ideal por exponentes.
Comprueba todos los coeficientes, divisores y grados máximos.
Incluye concurrencias triples, intersecciones ausentes y restauraciones de genéricos.

racional_cuatro_rectas.py genera además dos configuraciones proyectivas sobre los racionales.
Verifica todas sus rectas por determinantes y reconstruye los ideales de 9.713 y 6.634 monomios.
Los registros guardan sus coordenadas homogéneas y sus multiplicidades.

Un segundo programa reconstruyó 200 núcleos y 1.600 incorporaciones.
[Verificador independiente](../raiz/rev_cuatro_rectas.py) · [Registro](../raiz/rev_cuatro_rectas.log)
