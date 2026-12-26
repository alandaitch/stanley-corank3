# Puente con herencia en el orden de los pesos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance

Ordene los puntos $0,\ldots,m-1$ de una geometría de rango tres por pesos enteros $0<a_0\le\cdots\le a_{m-1}$.
En cada fila $i\ge1$ se inserta el punto $i$.
Los rayos son los grupos de puntos anteriores que están en una misma recta con $i$.
En un sistema de ternas, cada recta tiene a lo sumo tres puntos y se habla de parejas y de sueltas en cada fila.

**Teorema candidato asistido por cómputo.**
En todo sistema de ternas sobre a lo sumo nueve puntos se obtiene un certificado del dual de la expansión ponderada en ese orden de inserción.
Bastan las secciones de [Secciones impuras](SECCIONES_IMPURAS.md), con estas precisiones.

- Para cada sistema etiquetado basta a lo sumo una comparación $a_i+a_j\ge a_k$, con $i<j<k$.
  En cada una de las dos partes cerradas hay una misma lista de fórmulas para todos los pesos de esa parte.
- En total se hereda a lo sumo una esquina.
  Si se hereda, la fila anterior tiene alguna pareja.
  En la parte $a_i+a_j\le a_k$ no hace falta heredar.
- En la frontera se permiten las degeneraciones del §2.
  Se conserva la serie y la pureza global.

El §4 admite una cantidad arbitraria de puntos y algunas rectas largas.
En particular repara en orden de peso la familia de contraejemplos del [modelo de dos núcleos](DOS_NUCLEOS.md), sin mover el punto final.

Ya se conocían resultados sobre nueve puntos con otro orden.
Véanse [Dominancia de un lado](DOMINANCIA_DE_UN_LADO.md), §2, y [Pegados y dominancia](PEGADOS_Y_DOMINANCIA.md), §9.
El enunciado aquí fija el orden entero, aun el último punto.
La posibilidad de heredar estaba planteada en [Subconjuntos y tramos](SECCIONES_SUBCONJUNTOS.md).
El control usa huecos de la masa de una edad, sin exigir que resulten de un orden de puntos dentro del piso.

## 2. Reglas con intervalos

Sea $M_i=\sum_{j<i} a_j$.
Una fila de masa $M=M_i$ usa intervalos
$$
         [x_0,q_0]=[0,0],\quad [x_1,q_1],\ldots,[x_{s-1},q_{s-1}],
         \quad [x_s,q_s]=[M,M].
$$
Se pide $x_j\le q_j$.
Ambas listas de extremos crecen estrictamente por separado.
Los intervalos interiores definen las esquinas $(x_j,M-q_j)$ con los exponentes aumentados en uno.
Se usa la unión de los rectángulos $[0,x_j)\times[0,M-q_j)$ en las alturas enteras de $[n-M-a_i,n-M)$, donde $n$ es la masa total.
Las alturas no usadas quedan vacías.
La edad es $q_j-x_j$ y el hueco es $q_j-x_{j-1}$ para $1\le j\le s$.

Pedimos estas condiciones.

1. Los huecos son las masas de los rayos, más una copia de cada edad positiva.
2. Cada intervalo interior de edad positiva proviene de un intervalo $[x,q]$ de la fila anterior.
   Se conserva $x$ y se sustituye $q$ por $q+a_{i-1}$.
3. Para cada intervalo interior $[x,q]$ de la fila $i$ algún intervalo interior de la siguiente está contenido en $[x,q+a_i]$, cuando existe fila siguiente.

Por la primera regla, si hay $r$ rayos se tienen $r-1$ esquinas de edad cero.
Admitimos filas iniciales con un solo rayo.
La primera de ellas carece de esquinas y no puede aparecer la primera herencia sin una esquina previa.
Por tanto las filas iniciales hasta tener rango tres son vacías.
A partir de entonces hay al menos dos rayos.
Así las tres condiciones bastan por [Secciones impuras](SECCIONES_IMPURAS.md), §§2–3.
La segunda y la tercera aseguran que las esquinas de edad positiva quedan cubiertas y que las secciones están anidadas.
Los huecos adicionales cancelan las contribuciones de sus edades.

**Paso a la frontera.**
Si los extremos solo crecen débilmente, basta que los huecos y las dos condiciones de intervalos se conserven y que las edades sean no negativas.
Para la cobertura de una esquina de edad positiva se conserva el mismo rectángulo en la altura siguiente.
Cada monomio de la unión puede subir en su fila y, si su esquina tiene edad positiva, seguir hasta una esquina de edad cero en una fila anterior.
El grado allí alcanzado es $n-3$.
Para la serie se mantiene la fórmula de la unión de rectángulos
$$
 (1-t)^2 E_i=1-\sum_{j=1}^s t^{M-(q_j-x_{j-1})}
       +\sum_{j=1}^{s-1} t^{M-(q_j-x_j)} .
$$
En efecto sume por franjas $[x_{j-1},x_j)$ de altura $M-q_j$.
Una franja de ancho cero contribuye cero.
El telescopaje del §3 de la referencia se conserva sin modificación.
La fórmula supone $s\ge1$.
En el §4 una lista auxiliar de masa cero se usa solo como un extremo formal $[0,0]$ de concatenación.
En ese caso se aplican la fórmula y el balance de la fila completa después de agregar su parte exterior.

En las construcciones del §3 la edad positiva, si existe, es siempre $a_{i-1}$.
En las aplicaciones por bloques del §4 lo mismo ocurre con el centro anterior en el orden completo.

## 3. Prueba finita

Se consideran nueve puntos.
Para menos puntos, agregue al final puntos de peso suficientemente grande que no formen ternas y tome el prefijo.
Las comparaciones que usen un punto agregado como índice máximo se pueden fijar en la rama $a_i+a_j\le a_k$ eligiendo pesos que crezcan más que la suma de los anteriores.
Todas las condiciones de filas se conservan en el prefijo.
Así sirve también una lista que solo tenga filas iniciales vacías.

**Comparaciones.**
Represente una suma por la máscara del subconjunto.
Para verificar $w(X)\le w(Y)$, use las diferencias de pesos $b_0=a_0$, $b_j=a_j-a_{j-1}$.
El coeficiente de $b_r$ en $w(Y)-w(X)$ es
$$
           t_r=|Y\cap[r,8]|-|X\cap[r,8]|.
$$
Sin corte basta que todos sean no negativos.
Para la parte que exige $\epsilon(a_i+a_j-a_k)\ge0$ forme
$$
           d_r=\epsilon(\mathbf1_{i\ge r}+\mathbf1_{j\ge r}-\mathbf1_{k\ge r}).
$$
Se admite la comparación si existe $\lambda\ge0$ con $t_r\ge\lambda d_r$ para todo $r$.
Esto basta al multiplicar por las diferencias no negativas y sumar.
Como $d_r$ vale $0,1$ o $-1$, se comprueba por cotas enteras de $\lambda$.
No se usan aproximaciones.
El índice ocho no interviene en los huecos de ningún paso ni en la lista de cortes.

**Enumeración.**
El [programa en C++17](control_puente_con_herencia.cpp) y el [registro](puente_con_herencia.log) dan la parte asistida.
Compile con optimización, con aserciones habilitadas y con un compilador que admita `__builtin_ctz`, por ejemplo Clang.

- La función `filas` genera los emparejamientos parciales sobre los puntos de cada fila, dejando suelto el primer punto libre o uniéndolo a cada otro libre.
  La función `barrer` acepta la fila si las tres parejas de cada terna están disponibles.
  Cada terna aparece en la fila de su mayor índice.
  La condición de no repetir ninguna pareja es exactamente la de un sistema de ternas.
  Se obtiene una vez cada sistema etiquetado.
- La búsqueda `pila` prueba órdenes de huecos reales con intervalos puntuales.
  La búsqueda `rec` va en orden inverso de centros.
  Desde el extremo izquierdo anterior de la misma fila, con máscara $X$, elige como hueco un grupo real o una copia adicional de $\{i-1\}$, disjunto de $X$.
  Así llega al extremo derecho $Q'$ por unión de máscaras.
  Para el nuevo extremo izquierdo prueba $Q'$ o $Q'\setminus\{i-1\}$ si hay herencia.
  Se limita a una herencia en toda la pila y se exige una pareja en la fila anterior.
  Las tablas de estados descartan ramas.
  No se usa ninguna conclusión negativa de estas búsquedas.
- La función `comprobar` recorre de nuevo cada respuesta aceptada, en orden creciente de centros.
  Reconstruye la lista de intervalos, comprueba el orden de los dos extremos y la identidad de multiconjuntos del punto 1 del §2.
  Verifica directamente la procedencia de cada herencia, el límite de una y las ventanas de todas las esquinas.
  En particular, para cada ventana se elige un testigo que sirve en toda la parte del cono considerada.
  Los extremos consecutivos en cada lista son máscaras distintas.
  Las comparaciones aceptadas son estrictas en el interior del cono, pues la diferencia de dos formas distintas que es no negativa en un abierto no puede anularse en un punto interior.
  En la frontera se usa el §2.

Sobre 21.286.940 sistemas se resolvieron 21.274.289 en la primera búsqueda sin dividir el cono.
En los otros 12.651 se aceptaron ambas partes de un mismo corte por sistema.
En 4.834 se usó una herencia en la parte con signo positivo.
Estos recuentos describen elecciones del programa, sin afirmar minimalidad.
Los once cortes, en el orden de ensayo, se indicaron en la revisión independiente.
La tabla da los primeros aceptados por el programa, con índices desde cero.

| $ijk$ | Sistemas | $ijk$ | Sistemas |
|---|---:|---|---:|
| 125 | 6.943 | 136 | 3.949 |
| 237 | 532 | 247 | 628 |
| 246 | 409 | 457 | 134 |
| 013 | 14 | 024 | 12 |
| 023 | 4 | 014 | 4 |
| 036 | 22 | | |

Esto concluye la parte finita.
La reducción a una sola herencia y la lista corta de cortes surgieron en el control independiente.

## 4. Bloques sin cota global del número de puntos

Parta las filas $1,\ldots,m-1$ en intervalos consecutivos $[r,s]$.
En cada uno elija un conjunto $B\subseteq\{0,\ldots,s\}$ de a lo sumo nueve puntos que contenga $r,\ldots,s$.
Puede incluir puntos anteriores a $r$.
Para cada fila $i$ de ese bloque pida lo siguiente.

1. Cada rayo está contenido en $B$ o es disjunto de $B$.
2. Los rayos contenidos en $B$ tienen a lo sumo dos puntos.
3. Cada rayo disjunto de $B$ tiene masa a lo sumo $a_{i-1}$.
4. En la primera fila $r$ del bloque, todos los rayos tienen masa a lo sumo $a_{r-1}$.

**Corolario candidato.**
Bajo estas condiciones hay certificado con a lo sumo una herencia por bloque.
El pegado se prueba a mano y usa el teorema asistido del §1.

En el orden inducido de $B$ use solo las ternas que se cierran dentro del bloque y proceden de rayos de dos puntos contenidos en $B$.
Estas ternas no repiten parejas.
En efecto, dos que compartiesen pareja estarían en una misma recta y la última exigiría tres puntos anteriores en su rayo.
En una misma fila los grupos son disjuntos.
El resto de las parejas de $B$ queda sin terna en el problema auxiliar.
Si hay menos de tres puntos o son todos colineales se usan filas vacías según el §2.
La construcción del §3 se aplica a este sistema auxiliar.
Todas las filas anteriores a $r$ del sistema auxiliar son de sueltas.
Por tanto su fila $r$ carece de herencias, incluso si hay parejas en esa fila.
Si $r$ es el primer punto de $B$, partimos del extremo único $[0,0]$.

En cada fila del bloque use primero los intervalos de la construcción auxiliar.
Sea $m_i$ su masa anterior.
Agregue desde $[m_i,m_i]$ los rayos exteriores a $B$ en cualquier orden, mediante huecos de sus masas con extremos puntuales.
Estos rayos cubren exactamente el mismo conjunto de puntos en todo el bloque, aunque cambie su partición.
Así la masa final es $M_i$.
El extremo común se cuenta una sola vez.
Se obtiene el balance correcto y cada herencia es real, pues dentro del bloque los centros consecutivos pertenecen a $B$.

Para dos filas consecutivas $i,i+1$ del mismo bloque se conservan las ventanas interiores de la primera parte por la construcción auxiliar.
Suponga que la parte exterior tiene masa positiva.
El corte de unión en $m_i$, si es interior, tiene testigo en $m_{i+1}=m_i+a_i$.
Todo corte interior exterior de la fila $i$ tiene la forma $x=m_i+d$ con $d>0$ menor que la masa exterior.
En la fila siguiente tome el último corte exterior, incluida la unión, de distancia $e\le d$ desde $m_{i+1}$.
Hay un corte posterior, admitiendo el extremo final.
El tamaño de su hueco es a lo sumo $a_i$, luego $d-e\le a_i$.
Por tanto $m_{i+1}+e$ es interior y pertenece a $[x,x+a_i]$.
Si la parte exterior tiene masa cero no hacen falta estas comparaciones.

Finalmente, la primera fila de cada bloque es puntual con huecos de tamaño a lo sumo $a_{r-1}$.
Para cualquier intervalo interior $[x,q]$ de la fila anterior, el primer corte nuevo de abscisa al menos $x$ está en $[x,x+a_{r-1}]$.
Es interior dado que $0<x<M_{r-1}$.
Esto sigue valiendo en la frontera, pues los extremos izquierdos interiores se obtienen de subconjuntos no vacíos y propios y los pesos son positivos.
Esto cubre también las ventanas de edad positiva.
Las tres reglas del §2 quedan verificadas. $\square$

**Ejemplo sin cota de tamaño.**
Concatenemos sistemas de ternas en grupos disjuntos de a lo sumo nueve puntos, sin ternas mixtas.
Supongamos que los grupos son consecutivos en el orden de pesos.
En cada bloque de centros tome como $B$ su grupo, incluyendo al punto cero cuando corresponde.
Los exteriores son sueltas y la primera fila de cada bloque solo tiene sueltas.
Quedan comprendidas todas las uniones ordenadas de copias del plano de Fano con las escalas del ejemplo de [Dos núcleos](DOS_NUCLEOS.md), §§4–5.
La geometría del ejemplo ya tenía una solución con otro orden.
Lo que se obtiene ahora es el propio orden por peso que falla allí para las secciones puras.

Las condiciones no cubren todos los sistemas de ternas.
Por ejemplo, con pesos uno, una fila con cinco parejas requiere diez puntos anteriores en $B$.
No queda resuelto el caso de una secuencia arbitraria de filas con muchas parejas.
