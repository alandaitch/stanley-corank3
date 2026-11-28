# Decidir todo un régimen con masa exterior y peso puntual acotados

Fijemos enteros positivos $k$ y $M$.
Consideremos un dual simplificado de rango tres, con una recta distinguida $A$.
Fuera de $A$ hay masa total $k$. Cada clase sobre $A$ pesa hasta $M$.
La cantidad de clases sobre $A$ es arbitraria.

**Teorema.** Existe un algoritmo que decide la afirmación de Stanley para toda esa familia.
Fijadas las incidencias especiales, los vectores de cantidades válidas forman un conjunto efectivamente semilineal.
Un conjunto semilineal es una unión finita de conjuntos dados por una base y generadores aditivos.

El algoritmo considera todos los ideales puros posibles.
No se presupone un orden de borrado, un tablero particular ni una cota del número de maximales.
El teorema no afirma que el algoritmo devuelva una respuesta afirmativa.

## Qué datos varían

Hay hasta $k$ puntos exteriores.
Llamemos especiales a las clases sobre $A$ incidentes con alguna recta por dos exteriores.
Hay a lo sumo $\binom{k}{2}$ especiales.
Guardemos los exteriores, los especiales, sus incidencias y sus pesos.
Hay finitas opciones, enumerables por familias de subconjuntos y verificación del axioma de parejas.
Podemos además guardar dos clases de $A$ como anclas para mantenerla como recta.
Cada clase restante sobre $A$ se une individualmente a cada exterior.
Para $1≤i≤M$, sea $g_i$ la cantidad de tales clases de peso $i$.
Todo vector no negativo produce incidencias genuinas desde una semilla genuina.
El peso total $n$ crece de forma afín con $g$. Escribamos $D=n-3$.

## Los primeros grados y los últimos conteos

Tomemos $C=k+M$.
Toda recta distinta de $A$ pesa hasta $C$.
Los pesos individuales también quedan acotados por $C$.
Usamos el [numerador por rectas](../geometry/SEMILINEAL.md),
$$
 (1-z)^3H(z)=1-\sum_Lz^{n-w(L)}+\sum_p(d_p-1)z^{n-w_p}-Tz^n .
$$
Se obtiene contando soportes generadores por inclusión y exclusión en rectas y puntos.
Aquí $d_p$ cuenta las rectas por $p$.
El grado maximal es $D$, con coeficiente positivo en rango tres sin lazos.
En efecto, ese coeficiente es $T=1-|S|+\sum_L(|L|-1)$.
Al fijar un punto, sus rectas aportan exactamente $|S|-1$ a esa suma.
Queda al menos una recta que evita ese punto.

Podemos comprobar separadamente cualquier intervalo acotado de $D$.
Tiene finitas entradas $g$, pues cada peso es positivo.
En cada entrada enumeramos subconjuntos del grado $D$ en tres variables.
Tres variables alcanzan porque el coeficiente de grado uno es a lo sumo tres.
Suprimimos los monomios redundantes al tomar sus divisores.

En adelante $D$ será grande en función de $k,C$.
Para $0≤d≤D-C$ tenemos
$$
 h_d=\binom{d+2}2-\binom{d-k+2}2 ,
$$
con la segunda contribución cero si $d<k$.
En efecto, sólo actúan el término inicial y la resta correspondiente a $A$.
Por eso en grado $k$ falta exactamente un monomio $x^\alpha$, con $|\alpha|=k$.
Elegimos cada uno de esos finitos monomios.
Ningún múltiplo suyo puede pertenecer a un ideal de orden candidato.
Hasta grado $D-C$, las cantidades fuerzan admitir todos los restantes.

Para cada $0≤j≤C$, el valor $h_{D-j}$ es una función afín computable de $g$.
En el par inicial de binomiales se cancelan los términos cuadráticos en $n$.
Cada otra recta contribuye según su peso, mediante un número independiente de $n$.
Las nuevas rectas por un exterior y una clase genérica de peso $i$ aparecen $g_i$ veces.
Los grados de los puntos exteriores aumentan en $\sum_i g_i$.
Los nuevos puntos tienen todos el mismo número de rectas incidentes.
Los grados de los antiguos puntos sobre $A$ permanecen fijos.
Esto demuestra la afirmación para cada término del numerador.

## Codificación de las capas

Llamemos permitidos a los monomios que no son múltiplos de $x^\alpha$.
Su menor exponente es inferior a $k$.
Tomamos sólo las capas $D,D-1,\ldots,D-C$.
En cada capa agrupamos los monomios por la mediana $t$ de sus tres exponentes.
Para una permutación $\sigma$ y $0≤m<k$, la casilla correspondiente tiene coordenadas ordenadas
$$
 m,\quad t,\quad D-j-m-t .
$$
Retenemos solamente coordenadas no negativas, ordenadas y permitidas.
Desempatamos por índice de variable para que cada monomio tenga una sola casilla.
Existen hasta $6k(C+1)$ casillas por posición $t$ sumando todas las capas.
Una letra indica cuáles casillas pertenecen al ideal.
La palabra recorre $t=0,\ldots,\lfloor D/2\rfloor$.

Exigimos para cada monomio permitido de la capa $D-j$, con $1≤j≤C$,
$$
 b(u)=1\quad\Longleftrightarrow\quad
 b(u+e_i)=1\text{ para algún }i\in\{1,2,3\}.
$$
Las casillas ausentes tienen valor cero.
Al sumar un vector unitario, la mediana se conserva o aumenta en uno.
Esto sigue de la monotonía de cada estadístico de orden bajo aumento coordenado.
Por tanto la condición sólo relaciona la letra actual con la siguiente.
Exigimos además todos los permitidos en la última capa, de grado $D-C$.

Estas condiciones caracterizan exactamente las sombras sucesivas de los maximales seleccionados.
Al tomar sus divisores se obtienen también todos los permitidos de grados inferiores.
En efecto, un monomio permitido tiene alguna coordenada estrictamente menor que la de $\alpha$.
Aumentar otra coordenada lo prolonga, conservando esa desigualdad, hasta la última capa.
Los conteos bajos resultan siempre correctos.

## Por qué se obtiene un autómata finito

Fijemos $B=2(k+C+3)$ y supongamos $D≥6B$.
En $B≤t≤\lfloor D/2\rfloor-B$ las tres coordenadas están estrictamente separadas.
Los dos intervalos entre coordenadas superan uno, incluso en capas vecinas.
En efecto $m<k$, y $D-j-m-2t≥2B-C-k$.
La coordenada media y la grande superan todos los exponentes de $\alpha$.
Así basta $m<\alpha_{\sigma(1)}$ para permitir la casilla, usando $\sigma(1)$ como primer índice.
El efecto de multiplicar por cada variable ya no depende de $D$ ni de $t$.
Aumenta el mínimo, la mediana o el máximo, manteniendo su orden.

Las primeras $B$ posiciones tienen $t$ acotado.
En ellas la mayor coordenada supera $k$ y está separada de las otras.
Todas las comparaciones se pueden calcular usando cualquier $D≥6B$.
En las últimas $B$ posiciones escribimos $D=2s+\epsilon$, $t=s-v$.
Aquí $v$ está acotado y $\epsilon$ es cero o uno.
La diferencia entre las dos coordenadas superiores es $2v+\epsilon-j-m$.
La menor queda separada. Las comparaciones dependen sólo de $v$ y $\epsilon$.
Estas observaciones también cubren las transiciones a posiciones adyacentes.
Se puede calcular cada plantilla directamente a partir de un $D$ representativo por paridad.
La comprobación al final utiliza una letra adicional vacía, fuera de la palabra.

En consecuencia, para cada paridad hay un grafo finito de transiciones.
Primero lee el tramo inicial, luego repite la regla interior y finalmente lee el tramo final.
Puede guardar la letra anterior para comprobar la equivalencia entre casillas.
Registra en cada transición cuántos bits de cada grado valen uno, además de la longitud.
La letra auxiliar final no añade longitud.

## De recorridos a cantidades enteras

Sea $l$ la longitud registrada y $z_j$ el conteo de bits en cada grado.
Los vectores $(l,z_0,\dots,z_C)$ de recorridos aceptados tienen descripción efectiva en aritmética de Presburger.
Para verlo, fijemos los estados inicial y final, y el conjunto de aristas utilizadas.
Asignemos a cada una una multiplicidad entera positiva.
Exijamos que los grados de salida menos entrada coincidan con los de un camino entre ambos estados.
Exijamos conexidad del soporte al olvidar las orientaciones, incluyendo los extremos.
Estas condiciones son suficientes por el criterio del recorrido euleriano dirigido.
En efecto, cerrar el camino mediante una arista convierte los balances en cero.
Unir circuitos sucesivos en vértices compartidos recorre todas las aristas del soporte conexo.
También se admite el recorrido vacío cuando corresponda.
Los contadores son sumas lineales de las multiplicidades por las etiquetas de cada arista.
Sólo hay finitas elecciones de soporte.

Finalmente imponemos $2(l-1)+\epsilon=D$, el límite inferior para $D$ y $z_j=h_{D-j}$.
Todas son condiciones enteras lineales en los contadores y en $g$.
La unión sobre $\alpha$ y paridades sigue siendo efectiva.
La aritmética de Presburger decide tales fórmulas.
La conversión efectiva a conjuntos semilineales es el teorema 1.3 de Ginsburg y Spanier.
[Publicación original, Pacific Journal of Mathematics, 1966](https://msp.org/pjm/1966/16-2/pjm-v16-n2-p09-p.pdf)
El complemento describe exactamente las multiplicidades donde no existe ideal.
Se puede decidir si está vacío para cada semilla, y luego para toda la familia. □

**Corolario.** Para cada $t$ fijo se puede decidir Stanley para todos los duales con $t$ clases dobles.
Las demás clases deben ser unitarias. Las incidencias son arbitrarias.
Por los [rangos para varias clases dobles](REGIMENES_PARA_CLASES_DOBLES.md), basta considerar finitos $J,k$.
Dentro de cada uno aplicamos el teorema con peso puntual máximo dos sobre la recta principal.
Podemos imponer el número solicitado de dobles por una ecuación lineal en las cantidades genéricas.
Para restringir la elección de recta principal basta su comparación con las restantes.
Equivalentemente, los casos grandes del teorema ya garantizan que sea principal.
Los tamaños restantes permiten enumeración directa.
Esta reducción proporciona un procedimiento de decisión. Su evaluación general sigue pendiente.

El [constructor](sombras_mediana.py) contrastó sombras por divisibilidad y transiciones por mediana.
Verificó 179.424 monomios de sombra y 80 semillas geométricas. [Registro](sombras_mediana.log)
El [control independiente](../geometry/rev_automata_mediana.py) recorrió 76.203 posiciones con sombras directas.
Incluyó 2.721 maximales. [Registro](../geometry/rev_automata_mediana.log)
