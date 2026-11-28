# Una recta con pesos grandes y exteriores de pesos independientes

Sea $L$ una recta de la simplificación, y sea $U$ su conjunto exterior.
Supongamos que ninguna triple de $U$ es colineal.
Dentro de $L$ llamemos activas las clases que pertenecen a alguna secante de $U$.
Las restantes clases de $L$ tienen multiplicidades positivas completamente libres.
Escribamos $d=\gcd(w_u:u\in U)$.

Para una clase activa $p$, particionemos $U$ por las rectas incidentes en $p$.
Sus partes son individuales o parejas. Sea $m_p$ el mayor peso de sus partes.

**Teorema.** Supongamos que las clases activas admiten un orden $p_1,\ldots,p_s$ con
$$w_{p_{i+1}}\ge m_{p_i}-d\qquad(1\le i<s).$$
Entonces el vector $h$ del dual admite un ideal puro.
El peso del primer punto puede elegirse libremente.
En particular, basta que, salvo una, todas las clases activas pesen al menos $M+N-d$.
Aquí $M,N$ son los dos pesos exteriores mayores.
La cantidad de secantes con igual intersección en $L$ puede ser arbitraria.

**Prueba.** Comencemos solamente con las clases activas de $L$ y los exteriores.
Supongamos primero que hay al menos dos clases activas y tres exteriores.
Eliminemos las clases activas siguiendo su orden.
En la contracción de $p_i$, primero ponemos sus partes exteriores, en cualquier orden.
Ponemos al final todos los puntos posteriores de $L$ como un único grupo.
Este grupo existe hasta la penúltima fila inclusive.
Para la última fila omitimos el grupo vacío.
En todas las filas, las sumas parciales exteriores son múltiplos de $d$.
El total exterior $V$ es un corte propio en todas salvo la última.

La masa total disminuye en $w_{p_{i+1}}$ entre dos filas consecutivas.
Todo corte propio $b$ de la fila siguiente satisface $0<b\le V$.
La fila anterior tiene un primer corte $c\ge b$, pues contiene $V$.
Si $c>b$, su predecesor, admitiendo cero, es a lo sumo $b-d$.
El salto mide como máximo $m_{p_i}$. Así $b\le c\le b+w_{p_{i+1}}$.
Esto prueba la contención de escaleras para cada transición.
No necesitamos que las mismas secantes formen parte de dos particiones sucesivas.

Sólo resta ajustar el núcleo uniforme a la última escalera.
Elijamos cualquier orden de sus grupos. Concatenemos sus puntos dentro de cada grupo.
Sean $P_j$ las sumas parciales de esta lista y $V$ su total.
El núcleo uniforme admite las cajas $(P_i,P_j-P_i,V-P_j)$ con $1\le i<j<|U|$.
Se obtiene la fórmula clasificando soportes por sus dos extremos.
[Véase el conteo completo](../local/CICLOS_DE_DOS_CENTROS.md).
Proyectemos sobre las coordenadas primera y tercera.
Basta que algún corte de grupos pertenezca a $[P_i,P_j]$.
Los grupos tienen a lo sumo dos puntos. Dos fronteras sucesivas no pueden faltar.
Por tanto la inclusión vale para todas las cajas.
El [pegado por pisos](MARCAS.md) realiza la última clase y luego todas las anteriores.
Su proyección coincide con la primera escalera de la pila.

Los puntos restantes de $L$ son extensiones principales, con cualquier peso.
El primer centro pertenece a $L$, lo que permite agregarlos sucesivamente.
[Extensión de un certificado centrado](../geometry/CAMINOS.md).
Si sólo hay una clase activa, la construcción del núcleo proporciona directamente ese centro.
Al agregar la primera clase inactiva, ésta todavía es libre.
Después ambas determinan la recta principal requerida.
Si no hay clases activas, empezamos agregando libremente dos puntos de $L$.
Prolongamos después la recta entre ambos.
Con hasta dos exteriores, el soporte está contenido en dos rectas.
[Prueba directa para esa situación](../local/MARCO_SIN_INTERIOR.md). $\square$

**Variante.** Permitamos una geometría exterior arbitraria de rango tres.
Conservemos las cotas sobre las partes exteriores de cada $p_i$, ahora de cualquier tamaño.
Alcanza disponer en $U$ de un ideal compatible con la escalera del último punto.
Las ventanas anteriores solamente usaron sus masas y la cota de los saltos.
El mismo argumento completa las clases activas e inactivas.
