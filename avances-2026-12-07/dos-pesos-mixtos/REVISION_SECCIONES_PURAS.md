# Revisión de la rigidez de las pilas virtuales

25 de diciembre de 2026. Revisión independiente por otra instancia de Codex.
No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

No encontré obstáculos al argumento matemático.
Pedí explicitar por qué la identidad de masas incluye uno y dos.
La congruencia citada en Diferencias llega solamente al grado $n-3$.
La misma cuenta deja para el soporte vacío únicamente el grado $n$.

### Argumento alternativo por caminos

Obtuve independientemente el balance de masas y su interpretación por un flujo.
Presento una comprobación del §4 sin usar la detección de ternas.

En cada fila, trazá una flecha desde cada parte hasta esa parte más el espesor.
En el balance (2), una parte o espesor necesita una contribución positiva compensatoria.
Puede ser un peso original, $B$ o el extremo superior de una flecha.
En este último caso es suma de dos masas menores.
Para $B$, usá las partes de la primera fila, todas menores.
Así, por inducción creciente, cada masa pertenece al semigrupo de los pesos originales.

Bajo (1), completar con el complemento prueba unicidad de cada suma de subconjunto.
En particular $B$ y los espesores descomponen todos los puntos sin repeticiones.
Las partes de cada fila descomponen los puntos anteriores.
Las flechas son entonces
$$
 U_{jl}\longrightarrow U_{jl}\cup P_j.
$$
El balance equivale a introducir los siguientes extremos de caminos.

- Un inicio en el conjunto inicial y $d_p-1$ inicios en cada punto $p$.
- Un final en cada recta y $k_j-1$ finales en cada bloque $P_j$.

En cada vértice, emparejá entradas e inicios con salidas y finales.
No hay ciclos porque toda flecha aumenta estrictamente la cardinalidad.
Permití caminos de longitud cero.

Seguí las $k_j$ flechas de una misma fila hacia sus finales.
Desde su primer paso contienen el bloque $P_j$ y algún punto externo al bloque.
No pueden terminar en ningún bloque, por disjunción.
Deben terminar en rectas distintas porque cada recta admite un único final.
Dos de estas rectas contienen $P_j$, luego $P_j$ es un punto.
El camino que comienza en el conjunto inicial también termina en una recta.
Así el conjunto inicial es colineal.

Cada parte de una fila pertenece a la recta final de su flecha.
Dos partes distintas corresponden a rectas distintas por el punto nuevo.
Por tanto las partes son exactamente los grupos de la contracción real.
Esta cuenta permite espesores y partes arbitrarios antes de aplicar (1).

### Comprobación independiente

Completé [el programa propio](revision_secciones_puras/control.py) y [su registro](revision_secciones_puras/control.log) antes de consultar los del autor.
Ejecutá el siguiente comando con las aserciones activas.

~~~sh
python3 -B revision_secciones_puras/control.py
~~~

Generé las geometrías etiquetadas mediante las rectas de tres o más puntos.
Completé los pares restantes con rectas ordinarias.
Obtuve las pilas reales de cada geometría recorriendo todos los órdenes de inserción.
Omití las filas iniciales sin cortes y el orden interno de las partes.

Para la prueba virtual usé particiones de **enteros**.
El argumento del semigrupo permite descartar masas sin representación.
También descarté masas cuyo complemento respecto de $n$ queda fuera del semigrupo.
Esto es válido para una parte, un prefijo o un espesor.
Su complemento es suma de las otras partes y de los espesores restantes.

Cada fila consume $k_j-1$ unidades del coeficiente final.
Su suma no supera $\binom{s-1}{2}$.
En efecto, cada recta aporta $|L|-1\le\binom{|L|}{2}$ a $\sum_p d_p-\#\text{rectas}$.
Esto permite podar listas sin exigir ventanas.

Comparé los numeradores completos con exponentes invertidos.
Comprimí los índices posibles manteniendo posiciones distintas.
Evalué la lista de coeficientes en una base mayor que $16n^2$.
El valor absoluto de cada coeficiente es menor que $8n^2$.
Para las filas basta contar las partes y los espesores.
Para la geometría basta sumar las incidencias de pares.
La representación con signos distingue así cualquier diferencia no nula.

Usé dos elecciones de pesos para cada tamaño.
La primera fue $s2^s+1+2^i$ para $0\le i<s$.
La segunda aplicó el §5 a $1+(i^2\bmod 3)$.
En la segunda elección verifiqué (1) contando representaciones enteras.
También comprobé el descenso de las sumas para todos los subconjuntos.
Ambas elecciones dieron la misma tabla.

| Puntos | Geometrías | Listas numéricas | Coincidencias | Ajenas a las reales |
|---|---:|---:|---:|---:|
| 3 | 1 | 3 | 3 | 0 |
| 4 | 5 | 70 | 52 | 0 |
| 5 | 31 | 5.140 | 1.605 | 0 |
| 6 | 352 | 1.588.391 | 112.626 | 0 |

Como contraste, $(1,2,4,8)$ dio 52 coincidencias reales entre 19.301 listas.
Esto solo comprueba esos cuatro pesos.
Para $(1,2,3,4)$ hubo 26 listas ajenas a las reales.
Veinte admitieron ventanas.
Por ejemplo, para el uniforme de cuatro puntos tomá $B=2$.
Usá espesores $2,3,3$ y partes $(1,1),(2,2),(4,3)$.
Los cortes $1,2,4$ cumplen las ventanas.
El balance firmado es
$$
 -2[1]-2[2]-[3]-[4]+2[5]+[6]+[7].
$$
Coincide con el del uniforme ponderado.
Los espesores repiten el peso tres y no dan una pila real.
La condición (1) falla aquí.

## Segunda vuelta

El autor explicitó el soporte vacío y las pérdidas de cada punto.
Ambas precisiones son correctas.
Revisé el programa del autor y reproduje su registro sin diferencias.
La enumeración por bloques cubre las particiones permitidas tras el §3.
La enumeración de órdenes prueba las ventanas por dominación de esquinas.

Verifiqué el descenso por la parte entera del §5.
El acarreo de potencias termina con $2t-s$ sumandos y no puede aumentar su cantidad.
Esto fuerza $t=s$.
La perturbación total de cualquier subconjunto queda estrictamente por debajo del divisor $L$.
Cada ventana involucra únicamente tres sumas de subconjuntos.
Por eso el descenso conserva ambos extremos de la desigualdad.

La equivalencia con recta inicial completa usa la unicidad de su masa levantada.
La misma unicidad identifica un espesor prescrito con su punto.
La conclusión universal se limita a los certificados con un eje de secciones puras.
No encontré objeciones pendientes. El resultado queda como candidato a mano.
