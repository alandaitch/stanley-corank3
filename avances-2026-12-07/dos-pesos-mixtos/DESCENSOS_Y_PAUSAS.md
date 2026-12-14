# Descensos unitarios con pausas y pesos de residuos arbitrarios

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea un matroide simple de rango tres con rectas de hasta tres puntos. Hay $n$ ordinarios de peso común $w$ y $r\ge2$ marcas. Los pesos son enteros positivos. Medimos los pesos de las marcas en unidades de $w$ y las numeramos en orden
$$
 M=a_1\ge\ldots\ge a_r=B,\qquad D=M-B.
$$
Después de la marca $i$ quedan $m_i=r-i$ marcas. Las parejas de marcas posteriores que forman una terna con $i$ constituyen un emparejamiento $F_i$. Escribimos $k_i=|F_i|$. Una racha es un intervalo maximal de filas con $k_i>0$. Dentro de ella una pausa es un paso $k_i=k_{i+1}$.

**Teorema.** Supongamos
$$
 B\ge D+2r+5,\qquad n\ge\max(22,r(3D+4r+8)).
$$
Dentro de cada racha pedimos las dos condiciones siguientes.

1. Cada descenso tiene tamaño uno.
2. En cualquier intervalo de pasos sin subidas, la cantidad de descensos supera a la de pausas en a lo sumo dos.

Entonces el vector $h$ del dual de la expansión es una O-sucesión pura.

No hay tope sobre la amplitud de una racha. Se permiten, por ejemplo, dos descensos seguidos de dos pausas, repitiendo ese patrón cuantas veces se quiera mientras las cantidades sigan positivas. Una subida de cualquier tamaño interrumpe el conteo. No se pide nada en un salto a cero.

Extendemos [AMPLITUD_PAREJAS](AMPLITUD_PAREJAS.md), abreviado AP, usando un desplazamiento parcial. En AP se retiraba una posición inicial ocupada por una individual. Ahora también se puede abrir una pareja inicial sin exigir que la pareja siguiente empiece dos posiciones después de la individual. La prueba es a mano.

## 2. Palabras de partes marcadas

Representamos una fila por una palabra en $I,F$. Una letra $I$ ocupa una posición y representa una individual, con su posible unidad ordinaria adherida. Una letra $F$ ocupa dos posiciones consecutivas y representa una pareja fusionada. Se omiten los intervalos de partes ordinarias. La fila $i$ tiene $k_i$ letras $F$ y $m_i-2k_i$ letras $I$.

**Lema.** Bajo las cotas numéricas de §1 basta poder elegir una palabra por fila de cada racha con los pasos siguientes. $P$ es la palabra anterior, $R$ la nueva y $U$ es una palabra cualquiera, incluso vacía.

| Paso | $P$ | $R$ |
|---|---|---|
| A | $U I$ | $U$ con cero o más reemplazos disjuntos de $I I$ por $F$ |
| B | $I U$ | $U$ |
| C | $U F$ | $U I$ |
| D | $F U$ | $I U$ |
| E | $F U F$ | $I I U I$ |

La regla E da una opción de descenso doble para el lema. El teorema solo usa A a D.

### 2.1. Identidades de las marcas

En C elegimos una pareja anterior que deje al menos un miembro como individual en la fila nueva. Le damos el último lugar en $P$ y a ese miembro el último lugar en $R$. En D hacemos lo mismo al principio. Hay tal miembro porque se pierde una marca y las parejas nuevas usan dos marcas menos. En E quedan al menos tres miembros de parejas anteriores como individuales. Elegimos dos de parejas distintas para las aperturas a izquierda y derecha, respectivamente. Las parejas restantes y las individuales libres se completan respetando las palabras.

Cada paso exige solo las identidades de algunas parejas anteriores y de algunas individuales nuevas. La entrada nunca fija las identidades de las parejas de llegada. Al saltar a cero copiamos el orden anterior sin la marca que se borra, abriendo todas las parejas. Desde una fila sin parejas se puede entrar en la siguiente racha con cualquier orden. Estas dos reglas son las de AP, §2.

### 2.2. Inicios

Usamos los inicios auxiliares $t_{i,j}$ de AP, §2, incluidos los ficticios en la segunda posición de cada pareja. Recordemos que $t_{i,1}=r$ y
$$
 M+2\le t_{i,j+1}-t_{i,j}< M+2r+3,\qquad
 t_{i+1,j}=t_{i,j}-\{p_j-q_j\}.
$$
Aquí $p_j,q_j$ son las sumas de pesos de las marcas anteriores a la posición $j$ en las dos listas. No se incluyen unidades ordinarias. Las llaves denotan parte fraccionaria.

Ponemos $C_0=\lceil2D+2r+5\rceil$. Empezamos con $E_1=0$. Aumentamos $E$ en $C_0$ solo en los pasos B y D. También ponemos $u_i=C_0$ si la fila $i$ se obtuvo por el paso D, y $u_i=0$ en cualquier otro caso. Los inicios son
$$
 s_{i,j}=t_{i,j}+E_i-u_i\mathbf1_{j=1}.
$$
Así el paso D traslada todos los inicios de llegada menos el primero. En la fila obtenida por ese paso hay una individual en la primera posición. Si $u_i>0$ el primer inicio sigue siendo no negativo porque $E_i\ge C_0$. La distancia al segundo solo aumenta. Los residuos se conservan porque todos los desplazamientos adicionales son enteros. El coste hasta la última parte de una fila no supera el de AP, §5, pues solo se adelantó un inicio respecto de aquella cuenta.

### 2.3. Cómo tratar la primera posición adelantada

Si $u_i>0$, comparamos la fila anterior con los inicios que habría tenido con $u_i=0$. Solo la primera individual cambió de lugar. Su prohibición mide a lo sumo uno y comienza en un entero. El inicio de la primera parte marcada de la nueva fila está a su derecha, a distancia al menos $C_0$. En efecto, desde una individual inicial no se puede salir por D. Los cortes anteriores a la primera parte marcada nueva son enteros. Por tanto la prohibición de esa primera individual no contiene cortes nuevos. Si no quedan marcas, todos los cortes nuevos son enteros. Para las demás partes anteriores no cambió ningún inicio ni ningún residuo de prefijo. Basta hacer su verificación con $u_i=0$.

### 2.4. Ventanas de los pasos

Sea $b=a_{i+1}$ el peso de la marca que se borra. Una parte anterior de masa $h$ con inicio $s$ solo prohíbe cortes en $(s,s+h-b)$ si $h>b$.

En A, C y E no cambia $E_i$. Las parejas que se conservan en sus posiciones quedan cubiertas por nuevas parejas del mismo índice. En C y E las aperturas de los extremos sirven por la elección de §2.1. En efecto, al principio ambos prefijos son nulos. Al final, si la individual elegida tiene peso de marca $x$ y la pareja anterior pesa $h$, la diferencia de prefijos es $x-(h-b)\ge0$. La parte fraccionaria no supera esa diferencia. Las individuales anteriores se tratan como en AP, §2, y [PERFIL_BLOQUES](PERFIL_BLOQUES.md), §5. La misma verificación vale al entrar en una fila de cero parejas o al salir de ella.

En B y D, para $j\ge1$ en B y $j\ge2$ en D, la posición nueva $j$ se enfrenta a la anterior $j+1$. Su inicio retrocede la distancia
$$
 d=t_{i,j+1}-t_{i,j}+\{p_j-q_j\}-C_0,\qquad 1<d<B-D-1
$$
por AP, §3. En esta comparación la palabra $U$ se conserva, con el mismo tipo de parte en cada lugar comparado. Por $2B-d>M$ y $B-d>1$, cada pareja nueva cubre la prohibición de la pareja correspondiente y cada individual nueva la de la individual correspondiente.

Falta el comienzo. En B la primera individual anterior tiene inicio entero y antes de la primera parte marcada nueva solo hay cortes enteros. En D la primera pareja anterior se abre sobre su miembro elegido como primera individual nueva. Los inicios primeros coinciden porque $u_i=0$, $E_{i+1}=E_i+C_0$ y $u_{i+1}=C_0$. El miembro elegido pesa al menos $h-b$. Esto termina la verificación.

El prefijo de $r+2$ ordinarios, la cantidad de huecos, el presupuesto total y el sufijo se mantienen por AP, §5. En particular solo hay que añadir a la cuenta sin desplazamientos a lo sumo $rC_0$ unidades por fila. El caso de §2.3 no exige otro hueco. Se cumplen todas las ventanas. La serie y la pureza siguen de la misma pila de AP. Esto prueba el lema. $\square$

## 3. Construir las palabras hacia atrás

En la última fila $v$ de la racha elegimos una palabra que tenga $I$ en tantos extremos como sea posible. Si $e_i=m_i-2k_i$ es el número de individuales, hay $c_v=\min(2,e_v)$ extremos con $I$. Las dos posiciones de los extremos son distintas porque $k_v>0$. Reconstruimos los pasos en orden inverso.

- En una subida de tamaño $d>0$ deshacemos $d$ parejas de la palabra nueva, convirtiendo cada $F$ elegida en $I I$. Si la palabra empezaba por $F$ deshacemos esa en primer lugar. Agregamos $I$ al final. Es la regla A. Obtenemos $c_i=2$.
- En una pausa agregamos $I$ en un extremo que carece de esa letra, si existe, o en cualquiera si ambos la tienen. Son las reglas A y B. Así $c_i=\min(2,c_{i+1}+1)$.
- En un descenso unitario sustituimos una $I$ de un extremo por una $F$. Son las reglas C y D. Hace falta $c_{i+1}\ge1$ y queda $c_i=c_{i+1}-1$.

Comprobamos que nunca se exige gastar un extremo inexistente. En un tramo maximal de pasos sin subidas, desde $a$ hasta $b$, escribimos $\sigma_i=1$ en pausa y $\sigma_i=-1$ en descenso. Al final $c_{b+1}=\min(2,e_{b+1})$, porque acaba la racha o sigue una subida. En el segundo caso $e_{b+1}\ge3$. Se tiene $e_i=e_{i+1}+\sigma_i$.

Calculamos las cantidades $c_i$ formalmente antes de elegir los extremos. La regla $c_i=\min(2,c_{i+1}+\sigma_i)$ se despliega como
$$
 c_i=\min\left(e_i,\ 2,\ \min_{i\le t\le b}
              \left(2+\sum_{j=i}^{t}\sigma_j\right)\right).
$$
Todos los términos son no negativos. Para $e_i$ vale por ser $F_i$ un emparejamiento. Para los demás vale por la segunda hipótesis de §1. En particular si $i$ es un descenso hay al menos un extremo disponible en $i+1$. Se construyen todas las palabras y se aplica el lema. $\square$

## 4. Obstrucción de estas reglas

Tres descensos unitarios consecutivos no se reconstruyen por A a E. En el sentido inverso cada uno exige reemplazar una individual de un extremo por una pareja. No se libera ningún extremo en esos tres pasos. Al tercero no queda ninguno.

El perfil $4,3,2,1$ es realizable. Tomamos cuatro pivotes seguidos por veinte marcas. Cada pivote determina respectivamente cuatro, tres, dos y una ternas con parejas disjuntas de esas veinte marcas, sin usar ninguna dos veces. Completamos las demás rectas por pares. Las ternas no se cortan en más de un punto. Agregamos ordinarios sin otras ternas y elegimos los pesos de las marcas iguales y suficientemente grandes para respetar la cota de §1. Se trata de una obstrucción de las reglas, aunque otras construcciones sí permiten este ejemplo.

[Revisión independiente](REVISION_DESCENSOS_Y_PAUSAS.md).
