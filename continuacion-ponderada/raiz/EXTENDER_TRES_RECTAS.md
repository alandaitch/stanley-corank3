# Extensiones principales sobre tres rectas, con pesos libres

Consideramos una matroide simplificada de rango tres, con multiplicidades positivas.
Una extensión principal en una recta agrega un punto nuevo sobre esa recta.
Cada línea que lo une con puntos exteriores es ordinaria.
Al incorporar varios puntos en la misma recta prolongamos su recta original.
Por consiguiente dos puntos de rectas distintas sólo forman una recta ordinaria, salvo incidencias iniciales.

**Teorema.** Sea $I$ un ideal puro que realiza el vector $h$ del dual inicial.
Elijamos hasta tres rectas distintas, asignándoles ejes coordenados distintos.
Para cada recta $L_i$ consideremos la partición siguiente.
Una parte contiene $L_i$. Cada punto ajeno forma una parte individual.
Ordenemos las partes para obtener una escalera $E_i$ en el plano perpendicular al eje $i$.
Supongamos que la proyección de $I$ en ese plano cabe en $E_i$.
Entonces podemos agregar cualquier cantidad de puntos principales en cada recta elegida.
Todas sus multiplicidades son enteros positivos independientes.

**Prueba.** Para una composición de peso $W$, cada corte propio $c$ aporta el rectángulo $(c,W-c)$.
Usamos anchuras, o sea, las cantidades de exponentes admitidos en cada dirección.
La unión de tales rectángulos realiza la contracción en el nuevo punto principal.
En efecto, las clases paralelas de esa contracción son exactamente las partes indicadas.

Añadamos $z$ de peso $a$ sobre $L_i$.
Traslademos $I$ por $a$ en el eje $i$ y coloquemos $a$ copias de $E_i$ debajo.
La inclusión de la proyección garantiza cierre por divisores.
Un máximo de la última copia inferior suma $W+a-3$ en exponentes.
Los máximos trasladados también alcanzan ese grado.
El polinomio vale $y^aH_I+[a]_yH_{E_i}$ por la partición en pisos.
Coincide con [la identidad ponderada de eliminación y contracción](MARCAS.md).

Falta preservar todas las hipótesis para la siguiente incorporación.
En la composición de $E_i$ aumentamos la parte de $L_i$ en $a$.
Cada rectángulo previo aumenta alguna anchura o mantiene ambas.
Toda la nueva proyección, igual a $E_i$ antes del aumento, sigue incluida.

En la composición de $E_j$, para $j\ne i$, el nuevo punto es individual.
Orientemos los cortes para que midan la coordenada $i$.
Para invertir la orientación se invierte la lista, conservando el mismo diagrama con esos ejes.
Insertemos primero la nueva parte $a$.
Los antiguos cortes se trasladan por $a$ en la coordenada $i$.
Sus rectángulos contienen la proyección trasladada de $I$.
El corte $a$ agrega un rectángulo de anchuras $(a,W)$.
Cubre toda la proyección de los pisos bajos, cuyas otras coordenadas miden a lo sumo $W$.
Cada antigua lista sigue definiendo una composición de la nueva partición.
Iterando se obtiene la conclusión. $\square$

## Los tres lados entre centros

Sean $0,1,2$ centros independientes, cuyas tres rectas mutuas inicialmente son ordinarias.
Supongamos que el núcleo exterior tiene peso total $W$ y un ideal puro.
Para cada centro, su contracción sobre el núcleo tiene una escalera que contiene la proyección correspondiente.
El [pegado cúbico](PAREDES_PONDERADAS.md) construye entonces el ideal con los tres centros.
Las tres rectas entre centros admiten extensiones principales simultáneas con todos sus pesos libres.

**Prueba.** Numeremos los centros cíclicamente y usemos el eje $i$ para la recta $(i,i+1)$.
Sea $r=i+2$ módulo tres.
En la futura contracción ordenemos primero $r$, después los puntos exteriores, finalmente el grupo $(i,i+1)$.
El orden exterior refina los grupos de la antigua pared $i$.
Orientemos esa pared para que la coordenada $r$ mida los prefijos.
Una antigua esquina $(c,W-c)$ trasladada necesita anchuras $(a_r+c,a_{i+1}+W-c)$.
El corte $a_r+c$ proporciona esas anchuras y agrega $a_i$ de margen vertical.
Si la coordenada $r$ queda por debajo de su umbral, usamos el primer corte $a_r$.
Su altura $W+a_i+a_{i+1}$ alcanza cualquier coordenada restante en el cubo.
Si la coordenada $i+1$ es baja, el corte $a_r+W$ cubre toda la anchura posible.
Las regiones altas de ambas coordenadas proyectan dentro de la pared $i$ trasladada.
Esto usa precisamente la inclusión de la proyección del núcleo.
Así cada lado cumple la hipótesis anterior. $\square$

## Hasta tres rectas no ordinarias

**Corolario.** Si hay a lo sumo tres rectas no ordinarias, todos los pesos son libres.
Puede haber cualquier cantidad de puntos en cada recta o fuera de ellas.

**Prueba para un triángulo.** Primero supongamos que hay tres rectas sin punto común a las tres.
Completemos cada intersección ausente con un punto formal nuevo.
Las tres intersecciones son distintas y forman una base.
Los puntos fuera de las tres rectas se dejan como núcleo uniforme.
Incluimos temporalmente tres puntos genéricos auxiliares para que el núcleo tenga rango tres.
El resto se obtiene por extensiones principales en los lados.
En efecto, las únicas rectas no ordinarias permitidas son precisamente esos lados.

Con pesos positivos temporales, el uniforme exterior tiene cajas $(P_i,P_j-P_i,W-P_j)$.
Aquí los $P_i$ son las sumas parciales propias en cualquier orden.
Todas las paredes de los tres centros tienen grupos individuales.
Las tres proyecciones caben en esas paredes usando el corte $P_i$ o $P_j$.
Por ejemplo, para $YZ$ se usa el corte $P_j$ en la coordenada $Y$.
El corolario precedente admite todos los puntos restantes.

Eliminemos ahora los auxiliares. La siguiente especialización justifica poner sus pesos en cero.
Multipliquemos los pesos verdaderos por un entero $t$ y demos peso uno a cada auxiliar.
El orden y las operaciones de la construcción anterior son independientes de $t$.
Las anchuras de todas las cajas finales son sumas de pesos.
Cada anchura tiene así forma $ut+v$, con $u,v$ enteros no negativos.
Tomemos las cajas de anchuras $u$ y descartemos las vacías.
Las no vacías tienen suma de anchuras igual al peso verdadero total.

Para verificar el polinomio, multipliquemos ambas series por $(1-y)^3$.
La inclusión y exclusión de cajas usa intersecciones con las mínimas anchuras por coordenada.
Para $t$ suficientemente grande, estos mínimos usan orden lexicográfico de pares $(u,v)$.
El numerador geométrico es una suma finita de monomios $y^{kt+e}$ con coeficientes enteros.
Lo mismo vale en el numerador matroidal
$$\sum_{D\text{ generador}} y^{w(E\setminus D)}\prod_{x\in D}(1-y^{w_x}),$$
sumando soportes de clases simplificadas.
La identidad para todo $t$ suficientemente grande iguala los coeficientes de cada par $(k,e)$.
En efecto, pares distintos sólo pueden colisionar en finitos enteros $t$.
Reemplacemos entonces $y^{kt+e}$ por $y^k$.
A la izquierda queda el numerador de las cajas de anchuras $u$.
A la derecha desaparecen los soportes que usan algún auxiliar.
Los demás son exactamente los generadores de la restricción verdadera, que conserva rango tres.
Esto prueba el resultado con todas las intersecciones originales, incluidas las ausentes.

Si hay menos de tres rectas no ordinarias, se agregan rectas distinguidas ficticias.
Para cada recta faltante tómense dos puntos nuevos, distintos de todos los anteriores.
Se completan las intersecciones mediante puntos nuevos como antes.
Se asigna peso temporal uno a todos ellos y se aplica la misma especialización.

**Prueba para rectas concurrentes.** Vale para cualquier cantidad de rectas largas concurrentes en $p$.
Ordenemos los demás puntos en bloques consecutivos por sus rectas con $p$.
El núcleo tiene únicamente las rectas largas interiores a esos bloques.
El [pegado por bloques](BLOQUES.md) usa las cajas uniformes salvo las internas a cada bloque.
Precisamente se omiten los pares de cortes ambos estrictamente internos al mismo bloque.
Cada caja restante tiene lados primero y tercero $P_i,W-P_j$.
Entre $P_i$ y $P_j$, incluyendo los extremos, aparece una frontera propia entre bloques.
Esa frontera cubre su proyección sobre los ejes primero y tercero.
La escalera de esas fronteras es la contracción por $p$.
Apilar el peso libre de $p$ realiza el polinomio completo.
Con resto colineal basta el producto de su escalera por el intervalo del centro.
Esto cubre la posibilidad restante. $\square$

[Reconstrucción por incidencias, incluyendo intersecciones ausentes](tres_rectas_libres.py) · [Registro](tres_rectas_libres.log)

[Revisión independiente de las tres extensiones](../hall/rev_tres_designadas.py) · [Registro](../hall/rev_tres_designadas.log)
