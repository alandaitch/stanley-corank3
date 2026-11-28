# Decisión uniforme de una placa rectangular auténtica

Fijemos $r\ge1$ puntos nuevos sobre un rayo del centro.
Fijemos también un máximo $g\ge1$ sobre la cantidad de puntos ajenos en cada secante nueva.
Entonces es decidible si todas esas incidencias admiten su placa rectangular, para cualquier altura $k$.

**Incidencia.** Para cada punto nuevo se requiere una partición de los mismos $k$ puntos.
Cada par de puntos exteriores aparece junto en hasta una partición.
Esto es necesario, pues dos puntos determinan una recta.
También es suficiente para crear un espacio lineal genuino.
A cada bloque de una partición agregamos su punto nuevo, formando su recta.
Los puntos nuevos comparten una recta con el centro.
Cada recta restante se obtiene completando los pares descubiertos.
No hay dos rectas que compartan una pareja.
Se obtiene rango tres cuando $k\ge1$ y $r\ge1$, añadiendo otra clase sobre el rayo si hiciera falta.

Sea $a_{ij}$ el número de bloques de tamaño $j$ en la partición $i$.
Se exige $\sum_{j=1}^g j a_{ij}=k$ para cada $i$.
Sean $\Delta=(r-1)(g-1)$ y $K=g+(2g-1)\Delta$.
Para $k>K$, estas igualdades garantizan las particiones simultáneas requeridas.

En efecto, construyámoslas sucesivamente.
El grafo de parejas prohibidas por las particiones anteriores tiene grado máximo hasta $\Delta$.
Dividamos los vértices arbitrariamente en bloques con los tamaños nuevos requeridos.
Minimicemos la cantidad de aristas prohibidas internas.
Si hubiera una, tomemos un extremo $v$ y su bloque $U$.
Excluyamos todos los vértices de $U$, a lo sumo $g$.
Excluyamos los pertenecientes a bloques tocados por vecinos de $v$, a lo sumo $g\Delta$.
Excluyamos además los vecinos de $U\setminus\{v\}$, a lo sumo $(g-1)\Delta$.
Como excluimos hasta $K$ vértices, sobrevive alguno $w$.
Intercambiar $v,w$ retira la arista prohibida dentro de $U$, sin crear ninguna.
Esto contradice la elección mínima y concluye la inducción.
Para $k\le K$ enumeramos directamente las particiones y sus intersecciones.

**Placa.** Su ancho fijo es $r$. Su altura $k$ queda libre.
Leemos las filas desde arriba. En cada fila elegimos un subconjunto de marcas.
Si una casilla no está marcada, su distancia es uno más que el mínimo de dos vecinos.
Los vecinos están al norte y al este. Usamos distancia infinita fuera del dominio.
Transitamos entre vectores de $r$ distancias; basta aceptar valores entre cero y $g-1$.
En efecto, el histograma exigido no admite distancias mayores.
El estado inicial tiene todas las distancias infinitas. Ningún estado posterior retiene infinitos.
Cada transición registra una fila y sus frecuencias de distancias.
Las etiquetas son vectores enteros no negativos.
Se aceptan todas las caminatas de longitud $k\ge1$ desde el estado inicial.

Las sumas de etiquetas de estas caminatas forman un conjunto semilineal efectivo.
Para verlo, eliminemos estados sucesivamente hasta obtener una expresión regular de los caminos.
La unión de lenguajes induce unión de conjuntos y la concatenación suma de vectores.
Ambas operaciones preservan las uniones finitas de conjuntos lineales.
Para una estrella, escribamos la unión original como $\bigcup_i(a_i+M_i)$ con monoides finitamente generados.
Fijemos el subconjunto $S$ de tipos usados por lo menos una vez.
Las sumas correspondientes son
$$ \sum_{i\in S}a_i+\sum_{i\in S}\mathbb N a_i+\sum_{i\in S}M_i. $$
La primera copia de cada tipo admite todas sus contribuciones del monoide.
La fórmula incluye $S$ vacío y demuestra la afirmación.

Sea $h_d$ la coordenada que cuenta casillas de distancia $d$.
El perfil de las particiones exige $h_d=\sum_i\sum_{j>d}a_{ij}$.
Estas son condiciones lineales. La realizabilidad geométrica anterior también es semilineal efectiva.
Entonces la existencia de una incidencia cuyo perfil quede fuera del conjunto de caminatas
se expresa en aritmética de Presburger, que admite decisión.
Esto prueba la afirmación para todas las alturas simultáneamente.

El criterio concierne al marcado rectangular. Un rechazo puede admitir otros certificados puros.
