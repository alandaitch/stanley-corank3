# Pesos arbitrarios sobre varios rayos

Sea $N$ una matroide ponderada de rango tres. Fijemos un centro $p$.
Llamemos rayos a los grupos determinados por las rectas que contienen $p$.
Escribamos $G_1,\ldots,G_r$ para ciertos rayos, llamados portadores.
Su unión es $A$. El resto de los puntos exteriores forma $M$.
El centro y los portadores tienen pesos arbitrarios, enteros positivos.
El núcleo $M$ también puede tener pesos positivos.
Escribamos $w$ para el peso total de $M$.

Fijemos un orden de los rayos portadores y otro dentro de cada uno.
Concatenemos los órdenes internos en una lista $v_1,\ldots,v_h$.
Denotemos por $a_v$ el peso de un punto.
Para cada $v_i$ pongamos
$$
d_i=\max_{L\ni v_i,\,p\notin L}\sum_{x\in L\cap M} a_x .
$$
Un máximo vacío vale cero.

Suponemos que la restricción a $M\cup\{p\}$ admite marcas para cierto orden residual.
Esto significa que su escalera $E_0$ tiene marcas $U_0$ realizando el histograma de sus rectas exteriores.
Si quedan menos de dos rayos, la escalera residual es vacía.
En ese caso ninguna recta exterior contiene dos puntos de $M$.
Por tanto, el objetivo residual también es vacío.

**Teorema.** Supongamos que toda recta exterior que toca dos rayos portadores es ordinaria.
Es decir, contiene exactamente esos dos puntos.
Supongamos además
$$d_i\le a_{v_{i+1}}+1\quad(1\le i<h),\qquad d_h\le2.$$
Entonces existe un certificado puro para el dual de $N$, cualquiera sea el peso del centro.
Cuando las rectas por portadores contienen hasta dos unidades del núcleo, cualquier orden sirve.

**Prueba.** Para $h=0$ ya disponemos de la pared residual.
Caso contrario, ordenemos primero los rayos portadores. A continuación coloquemos los residuales.
La parte inferior de la escalera consta de bandas horizontales correspondientes a los portadores.
La banda de $v_i\in G_k$ tiene altura $a_{v_i}$ y anchura
$$w+\sum_{j>k}\sum_{v\in G_j} a_v.$$
Una banda de anchura cero simplemente no aporta celdas.

En la región $0\le x<w$, dividamos la banda por las rectas exteriores que contienen $v_i$.
Cada una aporta un bloque de anchura $b_L=\sum_{x\in L\cap M}a_x$ cuando $b_L>0$.
Podemos ordenarlos arbitrariamente.
Los bloques cubren las primeras $w$ columnas.
En efecto, cada punto del núcleo forma con $v_i$ una única recta exterior.
Cada anchura es a lo sumo $d_i$.

En la región $x\ge w$, ordenemos los rayos posteriores como $G_r,\ldots,G_{k+1}$.
Dentro de cada uno usemos siempre un mismo orden.
Cada punto $u$ posterior aporta un solo bloque de anchura $a_u$.
Marquemos el rincón superior derecho de todos los bloques de la banda.
Sobre los portadores coloquemos las marcas $U_0$, trasladadas verticalmente por la altura total.
Cada esquina exterior de la escalera pertenece a las marcas.
En una banda corresponde al extremo del último bloque existente.

Consideremos una celda de la banda $i$.
En su propia banda, el rincón rectangular más cercano es el de su bloque.
Las marcas de bandas inferiores no dominan la celda.
Si $x<w$, faltan a lo sumo $d_i-1$ pasos horizontales hasta su rincón.
Desde la fila superior propia, alcanzar una marca superior cuesta al menos $a_{v_{i+1}}$ pasos verticales.
Si esa banda no tiene celdas, todas las posteriores también están vacías.
Para la banda final, cualquier marca superior exige al menos un paso vertical.
Las desigualdades del enunciado impiden una distancia menor mediante marcas superiores.
Si $x\ge w$, los cortes superiores siguen siendo cortes de la banda actual.
En efecto, sólo se suprimen los rayos agotados, desde el extremo derecho.
Las marcas residuales tienen abscisa menor que $w$.
Por tanto, cualquier marca superior que domine la celda alcanza al menos su propio borde derecho.
Esto tampoco mejora la distancia.
Dentro de la parte residual se recuperan exactamente sus distancias previas.

Queda identificar el histograma.
Cada rectángulo de altura $a$, anchura $b$ y marca propia aporta $[a]_t[b]_t$.
Las rectas exteriores se reparten así:

- Una recta que evita $A$ conserva todo su perfil residual.
- Una recta que toca dos rayos portadores consta solamente de sus puntos $v,u$.
  Su bloque ancho realiza exactamente $[a_v]_t[a_u]_t$, una sola vez.
- Una recta que toca un solo rayo portador contiene un único punto portador $v$.
  De contener dos puntos del mismo rayo, también contendría $p$.
  En la escalera de esa recta ordenemos primero $v$.
  Su banda inicial contribuye $[a_v]_t[b_L]_t$ en profundidad.
  El resto es la escalera asociada a $L\cap M$, trasladada por $a_v$.
  Su profundidad propia se conserva, porque el grado maximal también creció $a_v$.
  El perfil restante es cero cuando queda un solo punto.
  Si quedan al menos dos, su único perfil residual ya fue incluido por $U_0$.

Por tanto la suma es el histograma de todas las rectas que evitan $p$.
El criterio de marcas produce el ideal puro si borrar $p$ conserva rango tres.
Si baja el rango a dos, la clase del centro forma un sumando directo.
Su columna por la escalera exterior da directamente el ideal puro. $\square$

**Una hipótesis concreta para el núcleo.** Si $M$ es simple y sus rayos tienen hasta dos puntos,
la pared residual existe aunque sus demás rectas puedan ser largas.
En efecto, el caso simple proporciona un ideal puro en tres variables hasta grado $|M|-3$.
La escalera de cualquier orden residual cubre todo ese triángulo en su plano.
Entre cortes sólo se omite a lo sumo un entero consecutivo.
Por tanto contiene la proyección de aquel ideal.
La equivalencia del criterio de marcas proporciona $U_0$.
Si $M$ tiene rango dos en una recta exterior, sus rayos son unitarios.
Basta marcar las esquinas del triángulo. Su histograma es el de aquella recta.

## Ejemplo racional y controles

El ejemplo tiene 21 puntos afines y diez pesos excepcionales distintos.
Tomamos el origen como centro.
Tres portadores por cada eje y la diagonal conforman los tres grupos.
Las otras once clases son unitarias y tienen pendientes distintas desde el origen.
El primer portador pertenece a una recta con cinco puntos del núcleo.
La siguiente banda tiene altura once.
Las coordenadas y todos los pesos aparecen en rayos_portadores.log.

rayos_portadores.py reconstruye todas las rectas mediante ecuaciones enteras normalizadas.
Verifica las marcas, las distancias y el numerador matroidal hasta el grado maximal.
El ejemplo tiene 269.091 monomios. Se controlan además 250 espacios abstractos válidos.
El control independiente rev_portadores.py verifica otros 75 espacios.

## Extensión con rectas transversales entre portadores

Conservemos los rayos, los órdenes y las cotas sobre los $d_i$.
Supongamos que toda recta exterior que toca dos rayos portadores evita $M$.
Ahora puede tocar incluso tres o más rayos portadores.
Para $v_i\in G_k$, escribamos la lista futura $G_r,\ldots,G_{k+1}$.
Dentro de cada grupo preservamos el orden fijo elegido.
Supongamos que para cada recta $L$ por $v_i$ sus puntos futuros son consecutivos.
Para cada intervalo futuro no vacío, consideremos los pesos de sus puntos.
La suma de todos salvo el primero debe ser a lo sumo $a_{v_{i+1}}$.
En la banda final no existen puntos portadores futuros.

Entonces sigue existiendo el mismo pegado para cualquier peso del centro.

**Prueba.** Dejemos intacto el procedimiento para $x<w$ y para el núcleo.
Para $x\ge w$ fusionemos los bloques elementales de cada intervalo de una recta.
Marquemos únicamente los rincones de los bloques fusionados.
Todos los cortes de las bandas superiores siguen siendo cortes elementales en la banda actual.
En efecto, los extremos fusionados pertenecen al listado elemental.
Los rayos futuros desaparecen solamente desde la derecha.
Si una marca superior domina una celda del bloque, alcanza al menos su primer extremo elemental.
Por tanto, su adelanto horizontal respecto del rincón propio es a lo sumo la suma restante.
La altura de la siguiente banda compensa ese adelanto.
Nuevamente se realiza el histograma rectangular de cada bloque.

Para una recta exterior con varios portadores no hay puntos en $M$.
Ordenemos esos portadores según sus rayos en el orden original $G_1,\ldots,G_r$.
La banda de cada uno aporta $[a_v]_t[\sum_{u\text{ posterior}}a_u]_t$.
El último no aporta banda.
Sumar esas contribuciones da exactamente el perfil bidimensional de la recta.
Los demás perfiles siguen la prueba anterior. $\square$

En el ejemplo afín multipliquemos todas las coordenadas por cinco.
Reemplacemos entonces el punto nueve por $(6,6)$.
La recta $\{1,4,9\}$ contiene tres puntos de pesos $2,7,29$, respectivamente.
La lista futura de la banda uno coloca al nueve inmediatamente antes del cuatro.
La suma posterior al primero vale siete, frente a la siguiente altura once.
Los demás intervalos tienen un solo punto.
El control reconstruye y verifica el ideal completo de 268.685 monomios.
