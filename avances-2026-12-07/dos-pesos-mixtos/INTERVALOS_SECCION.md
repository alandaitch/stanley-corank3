# Intervalos de centros para la sección con aristas

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.** No hay prueba general.

## 1. Resultado

Usamos las notaciones de [Aristas en la sección, §2](ARISTAS_EN_LA_SECCION.md), en particular el orden $T=(t_1,\ldots,t_n)$ de pesos $a_1,\ldots,a_n$ y el conjunto $I$ de las aristas consecutivas marcadas. El criterio completo requiere las condiciones sobre $Q$ y sobre sus listas locales de la referencia. Aquí se trata exclusivamente la hipótesis sobre $T$.

**Teorema.** Se cumplen (1) y (2) de esa nota si $T$ se puede separar en intervalos consecutivos con estas propiedades.

- Toda recta de al menos tres puntos en la restricción a $T$ está contenida en un intervalo.
- Dentro de cada intervalo los pesos son iguales, o bien los puntos son colineales, o bien la restricción es uniforme.

En particular se admiten dos pesos en intervalos sucesivos con geometría interna arbitraria en cada uno. Los caminos pueden pasar de un intervalo a otro. No hay límite de intervalos ni de pesos. Para intervalos monocromos de rango tres se usa el resultado asistido por cómputo de [Cara completa](CARA_COMPLETA.md).

### Propiedades a conservar

Para una lista de masa $A$ usamos $P_i=\sum_{j<i}a_j$, $S_i=\sum_{j\ge i}a_j$, $P_0=S_{n+1}=0$. Un ideal de la restricción a esa lista deberá satisfacer las tres propiedades siguientes, en coordenadas $x,y,z$.

1. Se tiene $x<A$ y en la franja $S_{i+1}\le x<S_i$ se pide $y<P_{i-1}$, incluso si no hay arista marcada.
2. Si $i-1,i\in I$ dentro de la lista, se contiene la caja de anchuras $(S_i,P_{i-1},a_{i-1})$.
3. La proyección en $(y,z)$ cabe en la escalera de la lista directa y la de $(x,z)$ en la escalera de la lista inversa, siempre con anchura de prefijo en el primer eje indicado.

Reindexamos las aristas localmente al restringir una lista y omitimos las que cruzan su borde. La primera propiedad implica (1), pues $P_{i-1}=P_i-a_{i-1}$ para $i\ge2$. La segunda es (2).

En rango inferior a tres sirve el vacío. Si hubiera dos aristas consecutivas en una lista de ese rango, sus tres centros serían colineales y un par de ellos ya estaría en una recta mixta de dos centros, imposible. En un intervalo monocromo de rango tres la primera y segunda propiedades siguen de la dilatación de Cara completa como en Aristas en la sección, §4. La tercera se cumple porque, al dividir enteramente los exponentes por el peso común, su suma es a lo sumo $n-3$. En efecto, en la franja individual número $j$ contando desde uno, la otra coordenada antes de dilatar vale a lo sumo $n-2-j$, inferior a la altura $n-j$ de la escalera. El intervalo uniforme admite las tres propiedades por las cajas de tres segmentos consecutivos de [Reducción de pesos, §5](REDUCCION_PESOS.md), tomando el primer segmento sobre $y$, el último sobre $x$ y el intermedio sobre $z$. Para las dos proyecciones se usan los cortes que delimitan los segmentos extremos.

## 2. Pegado de dos intervalos

Sea la lista $U,V$ en ese orden, de masas $u,v$. Supongamos que ninguna recta interna no ordinaria cruza la separación y que se dispone de ideales $G_U,G_V$ con las propiedades anteriores. Sean $e_U(y)$ y $e_V(x)$ los primeros cortes estrictamente mayores que sus argumentos en $U$ directo y $V$ inverso, respectivamente, admitiendo el total. Tomamos las piezas

$$
 G_U+v\,\mathbf e_x,\qquad G_V+u\,\mathbf e_y,
$$

y la región

$$
 0\le x<v,\qquad 0\le y<u,\qquad
 0\le z<u+v-e_U(y)-e_V(x).
 \tag{3}
$$

Las dos primeras piezas no se solapan porque $G_U$ tiene $y<u$ y $G_V$ tiene $x<v$. Para cruzar desde la primera a (3) la altura en $x=v-1$ es $u-e_U(y)$, que recibe su proyección por la tercera propiedad. Para la segunda usamos la altura $v-e_V(x)$ en $y=u-1$. La región (3) es un ideal por la monotonía de ambos cortes. Cada punto suyo alcanza la esquina de anchuras

$$(e_V(x),e_U(y),u+v-e_U(y)-e_V(x)).$$

Las tres suman $u+v$. Las piezas trasladadas conservan también el grado de pureza $u+v-3$ si son no vacías.

### Serie

La cuenta de los soportes internos a $U$ o internos a $V$ es justamente la de las dos piezas trasladadas. Los soportes que tocan ambos intervalos generan si y solo si tienen al menos tres puntos distintos, por la ausencia de rectas no ordinarias entre intervalos. Su contribución es la misma que en el uniforme de esos pesos.

En el uniforme la caja de tres segmentos se define por dos cortes propios distintos $p<q$ en la palabra de masa total $u+v$. Sus anchuras en $(x,y,z)$ son $(u+v-q,p,q-p)$. Si $x\ge v$ se obliga $q<u$ y queda exactamente el uniforme de $U$ trasladado en $v$. Si $y\ge u$ queda el uniforme de $V$ trasladado en $u$. Para $x<v$ e $y<u$ se maximiza $q-p$ tomando $p=e_U(y)$ y $q=u+v-e_V(x)$. Cuando coinciden no hay altura positiva. Se obtiene precisamente (3). Por tanto (3) cuenta el aporte de los soportes mixtos. La misma descripción de cajas vale con listas de menos de tres letras usando el vacío. Esto prueba la serie.

### Conservación de las propiedades

Para la primera, en la zona $x\ge v$ se lee la condición de $U$. Para $x<v$ y $y\ge u$ se usa la de $V$ trasladada en $y$. En la primera franja de $V$ contada en orden de la lista, es decir, junto a $x=v$, la primera propiedad local de $V$ prohíbe puntos de $G_V$. En (3), salvo en esa franja, $y<u$ basta pues el prefijo hasta antes del centro anterior ya contiene a todo $U$. En esa franja $e_V(x)=v$ y la altura positiva exige $e_U(y)<u$, de modo que $y$ está por debajo de la masa de $U$ sin su última letra, como se pide.

Las esquinas de la segunda propiedad que corresponden a tres centros de un mismo lado se trasladan con su pieza. Para una terna de posiciones consecutivas que cruza la separación, el centro intermedio es el último de $U$ o el primero de $V$. Si el último de $U$ pesa $a$, la esquina pedida tiene anchuras $(v,u-a,a)$ y aparece en (3) al llegar a $x=v-1$, $y=u-a-1$. Si el primero de $V$ pesa $b$, la esquina tiene anchuras $(v-b,u,b)$ y se obtiene en $x=v-b-1$, $y=u-1$. Las coordenadas son no negativas cuando existe la correspondiente terna de posiciones.

En la tercera propiedad, el corte de $U$ usado para $(y,z)$ sigue disponible en la lista concatenada y los de $V$ aumentan en $u$, compensando el traslado en $y$. En (3) basta el corte $e_U(y)$ porque $z<u+v-e_U(y)$. Para $(x,z)$ se razona con la lista inversa, primero $V$ invertido y después $U$ invertido. Con esto se puede iterar el pegado y queda probado el teorema. $\square$

## 3. Otra aplicación con dos pesos y un emparejamiento

Si las aristas mixtas de dos centros son disjuntas no se pide (2). En las hipótesis de [Aristas en la sección, §1](ARISTAS_EN_LA_SECCION.md), se puede sustituir la condición sobre la geometría de $T$ por tener dos pesos, permitiendo ternas arbitrarias en $T$ y rectas internas de cuatro o más puntos solo en la clase mínima. Aquí la primera lista sobre $Q$ y el orden de las parejas fusionadas se eligen como en §3 de aquella nota. No se prescribe de antemano el orden de los centros.

En efecto, el perfil de las aristas sobre las dos clases de $T$ es un emparejamiento parcial. [Dos primeras, §1](DOS_PRIMERAS.md) construye una pila virtual en las filas de la clase superior de $T$, que recibe a la clase inferior y entrega su última fila a ese perfil, en algún orden de sus bloques. La hipótesis de presupuestos de parejas de esa referencia se satisface por los recuentos reales en la restricción a $T$. La clase inferior usa la construcción monocroma indicada en Dos primeras. La pila realiza la serie de $T$ por la cuenta virtual de [Exteriores con pesos propios, §5](EXTERIORES_PESOS.md). La proyección en el plano de sus listas queda en la escalera del perfil por la ventana de entrega. En caso de clases de igual peso dentro de un mismo tipo de bloque se asignan las parejas reales de ese tipo en cualquier orden.

Al abrir las parejas y leer la palabra en sentido inverso obtenemos el orden de los centros para (1). La última proyección demostrada es precisamente la requerida por las parejas fusionadas. En rango menor que tres se usa el vacío. Esta aplicación admite ternas internas que crucen las dos clases y no depende de la descomposición de §§1 y 2.


[Revisión independiente](REVISION_INTERVALOS_SECCION.md).

La sustitución de los uniformes por intervalos se usa ya en [Reducción de pesos, §6](REDUCCION_PESOS.md). Aquí se conservan además las esquinas requeridas en la sección con aristas. La aplicación del §3 usa el lema de Dos primeras, con la tabla finita de Cinco tipos sin cota.
