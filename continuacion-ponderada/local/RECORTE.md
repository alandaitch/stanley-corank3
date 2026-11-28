# Acortar una caja por su eje elegido

Sea $M$ un espacio lineal simple, con un punto distinguido $p$.
Supongamos que eliminar $p$ conserva el rango tres.
Fijemos un ideal puro $\Gamma$ para el dual de $M$.
En cada maximal $m$ de $\Gamma$ elegimos un eje $d(m)$ entre los tres.

Para enteros $1\le a\le b$, queremos peso $a$ en $p$ y peso $b$ afuera.
Dilatemos primero las cajas maximales uniformemente por $b$.
A la caja de $m$ le restamos $b-a$ unidades en su eje elegido.
Sus tres lados resultan
$$b(m_i+1)-(b-a)\mathbf1_{i=d(m)}.$$
Son positivos y su suma no depende del maximal.
Por tanto su unión es un ideal puro.

**Lema.** Si esta unión tiene el polinomio buscado para $(a,b)=(1,2)$,
la misma elección de ejes sirve para todos los enteros $1\le a\le b$.

**Prueba.** Escribamos $T_p=H_M-H_{M-p}$, usando siempre el polinomio del dual.
Para los pesos exteriores unitarios, el incremento al aumentar el peso central de $j$ a $j+1$
vale $t^jT_p(t)$, según MARCAS.
Con multiplicidad exterior $b$, el incremento pasa a $t^j[b]_t^2T_p(t^b)$.
En efecto, su fórmula suma $t^{W-w_L}H_{M|L}(t)$ sobre las rectas exteriores.
Cada escalera lineal se dilata por cuadrados de lado $b$.
Así, la pérdida buscada frente al peso uniforme $b$ es
$$t^a[b-a]_t[b]_t^2T_p(t^b).$$

Consideremos el cubo asociado a $u\in\Gamma$ dentro de la dilatación.
Sus monomios tienen exponentes $bu+s$ con $0\le s_i<b$.
Sus posibles cajas dominantes corresponden exactamente a los maximales $m\ge u$.
Si alguna satisface $m_{d(m)}>u_{d(m)}$, conserva todo el cubo.
En otro caso, cada caja toca el cubo por su cara recortada.
Sea $J(u)$ el conjunto de ejes elegidos por esas cajas.
Un sitio desaparece precisamente si $s_j\ge a$ para cada $j\in J(u)$.
Los demás residuos son libres.

Para $(a,b)=(1,2)$, una celda parcialmente perdida aporta
$$t^{2|u|+|J|}(1+t)^{3-|J|}.$$
La suma buscada tiene el factor $(1+t)^2$.
Al evaluar en $-1$, cada sumando con $|J|=3$ aporta $-1$.
Todos los demás se anulan.
Luego no hay ningún $J$ de tamaño tres.
Ahora derivemos y evaluemos nuevamente en $-1$.
Cada sumando con $|J|=2$ aporta $+1$ y los restantes se anulan.
Por tanto cada pérdida parcial usa un único eje.
Cancelando $t(1+t)^2$, resulta
$$\sum_{u\text{ con pérdida}} z^{|u|}=T_p(z).$$

Para cualquier $1\le a<b$, pierden celdas exactamente los mismos $u$.
Cada uno pierde la franja $t^{b|u|+a}[b-a]_t[b]_t^2$.
Sumando, se obtiene precisamente la pérdida matroidal requerida.
Para $a=b$ basta la dilatación uniforme. ∎

## Un testigo que no admite el recorte

Tomemos seis puntos y cuatro triples
$\{1,4,5\},\{2,3,5\},\{0,1,2\},\{0,3,4\}$.
Forman la configuración de Pasch.
Añadamos el punto genérico $p=6$. Completemos todos los pares ordinarios.
El certificado canónico de D tiene cuatro filas de partes
$$(2,1,1,1,1),\quad(2,1,1,1),\quad(2,1,1),\quad(1,1,1).$$
Sus once maximales son
$$(3,1,0),(2,2,0),(1,3,0),(0,4,0),(2,1,1),(1,2,1),
 (0,3,1),(1,1,2),(0,2,2),(1,0,3),(0,1,3).$$
Para $p$ de peso uno y los demás de peso dos, el objetivo es
$$(1,3,6,10,15,21,28,32,33,28,11).$$
Puede obtenerse contando subconjuntos generadores por soporte en el espacio ponderado.

recorte_pasch.cpp enumera directamente las $3^{11}=177147$ asignaciones de ejes.
Construye cada unión de cajas y cuenta todos sus grados.
Exactamente 8.452 asignaciones dan el volumen correcto. Ninguna da el vector objetivo.
Esta obstrucción afecta al certificado canónico elegido.
El propio caso admite un certificado por DOS_NIVELES, pues todos sus soportes lineales tienen tamaño tres o menor.

recorte_ejes.py implementa una búsqueda por el lema de las caras.
En 271 ejemplos certificados, comprobó después los ideales para tres pares $(a,b)$.
También detectó otro fallo en once puntos.
busca_recorte.py encontró el testigo menor de siete puntos.
