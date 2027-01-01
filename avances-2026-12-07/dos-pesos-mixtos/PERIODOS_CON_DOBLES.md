# Períodos con dobles

30 de diciembre de 2026. Prueba candidata a mano. No hay prueba general.
Ningún humano revisó este texto.

## 1. Enunciado

En el plano entero se avanza un paso a la derecha o hacia arriba.
Se marca un conjunto periódico en los dos ejes. La edad de cada
celda es la distancia a la primera marca alcanzable, contando el
cero en las propias marcas. Un histograma $q$ cuenta las edades
en un período. El área es $\sum_j q_j$. También se puede contar
en un dominio fundamental de una retícula de períodos. Pasar a un
período rectangular común multiplica todas las cuentas por un
mismo entero positivo.

Llamamos compatibles a las marcas si ninguna diferencia entre ellas
es uno de los seis vectores
$\pm(1,0),\pm(0,1),\pm(1,-1)$. Equivale a la igualdad $q_1=2q_0$.
En efecto, cada marca cubre a sus dos predecesoras inmediatas y la
igualdad pide que no haya ni marcas ni repeticiones en esa lista.
Se puede contar en un período rectangular con lados mayores que dos.

**Teorema PCD1.** Para cada entero $b\ge2$ hay una lista finita de
patrones periódicos compatibles, de edad máxima a lo sumo $b$,
tal que
$$
                      R_b=[2][b],\qquad [l]=1+t+\cdots+t^{l-1}
$$
es interior al cono de sus histogramas relativamente al espacio
$E_b=\{q\in\mathbb R^{b+1}:q_1=2q_0\}$. Identificamos el
coeficiente de $t^j$ con la coordenada $j$. Al normalizar por
área queda la misma afirmación para la envolvente convexa en la
sección de área uno.

La dificultad es que los patrones de [Edades](EDADES_SIN_COTA.md),
§3, con muchas marcas contiguas no sirven en esta igualdad. Aquí
espaciamos las marcas de un triángulo y añadimos una segunda marca
en su última fila. Para $b$ impar usaremos dos versiones.

## 2. Reducción al crecimiento de las cuentas

Sea $w$ un funcional no positivo en todos los patrones que vamos
a usar y nulo en $R_b$. Podemos suponer $w_1=0$ sumándole un
múltiplo de la ecuación de $E_b$. Probaremos que $w=0$.
Esto basta por separación en dimensión finita. En efecto, el cono
que usaremos contiene $R_b$ y es cerrado por tener una lista
finita de generadores.

Para $1\le i\le b$, marcar $x-y=0$ módulo $2i+1$ da
$C_i=(1,2,\ldots,2,0,\ldots,0)$, con último dos en $i$.
Los pasos cambian el residuo en uno en ambos sentidos. Como
$2R_b=C_{b-1}+C_b$, se anulan ambos productos, con lo cual
$w_b=0$. Además $C_1$ da $w_0\le0$. Para $b=2$ ya está probado.

Para $b\ge3$ borramos una marca de $C_{b-1}$ y repetimos
el borrado con período $(2b-1)(2b+1)$ en ambos ejes.
Una predecesora con ambos desplazamientos positivos ya tenía
otra marca más próxima en la misma diagonal. Solo cambian la
marca y las dos semirrectas axiales hasta distancia $b-1$.
A distancia anterior $d$ la nueva edad es
$\min(d+2,2b-1-d)$. La primera opción va a la marca siguiente
en la misma diagonal. La otra llega a la diagonal vecina.
Los borrados están suficientemente separados para que las
zonas de radio $b$ no se toquen. Sumando una vez el origen y
dos veces las distancias positivas, el cambio del histograma es
$$
                       -e_0-2e_1-e_2+4e_b .
$$
Aquí $e_i$ es el vector unitario de índice $i$. El borrado
mantiene la compatibilidad. Se sigue que $w_0+w_2\ge0$.
Por $C_2$ tenemos $w_0+2w_2\le0$. Por tanto $w_0=w_2=0$.

Para $3\le i\le b-1$ queda
$$
                 P_i=\sum_{j=3}^i w_j\le0,\qquad P_{b-1}=0
$$
cuando el intervalo no es vacío. Para $b\le4$ esto termina.
Para $b\ge5$, por suma por partes,
$$
                 w\cdot q=\sum_{i=3}^{b-2}P_i(q_i-q_{i+1}).          \tag{1}
$$
Basta una combinación no negativa de patrones compatibles cuyas
cuentas crezcan estrictamente desde la edad tres hasta $b-1$.
Entonces todos los $P_i$ han de ser cero.

## 3. Los triángulos de marcas espaciadas

Se usa el tiempo $u=-x-y$ módulo $h+b$ y la posición $x$ módulo
$2b$. Cada paso reduce el tiempo en uno y suma cero o uno a la
posición. Todas las parejas de residuos tienen la misma frecuencia.

En todos los patrones se marca en tiempo cero cada posición par.
En tiempo $h$ se marcan las posiciones $0,b$. Las filas intermedias
marcadas serán las siguientes.

* **Primer patrón.** Tomar $h=2\lfloor b/2\rfloor$. En cada tiempo
  par $s$ con $2\le s\le h-2$, marcar $0,2,\ldots,h-s$.
* **Segundo patrón, solo para $b$ impar.** Tomar $h=b$. En cada
  tiempo par $s$ con $2\le s\le b-3$, marcar $0,3,5,\ldots,b-s$.
  En tiempo $b-2$ marcar la posición $1$.

No hay otras marcas. Las posiciones de una misma fila no son
consecutivas. Solo en el segundo patrón hay dos tiempos marcados
consecutivos. La marca de posición $1$ tiene sucesoras en $1,2$
y las marcas del tiempo anterior están en $0,3$. Hay compatibilidad.

Para contar, una marca en posición $p$ y tiempo $s$ cubre en
tiempo $s+j$ el intervalo de posiciones $[p-j,p]$, leído módulo
$2b$. Cuando hay marcas de varios tiempos que cubren la misma
posición se usa la más reciente.

**Cota de edad.** Hasta el tiempo $b$ basta la fila cero, que
cubre todo después de un paso. En un tiempo $b<u<h+b$ elijamos
el primer tiempo marcado $s\ge u-b$. Entonces $j=u-s$ es $b-1$
o $b$, pues no hay separaciones mayores que dos hasta $h$.
En $s=h$ los dos intervalos de las marcas cubren todo.
En una fila intermedia ordinaria el intervalo cubierto es
$[-j,h-s]$, pues los huecos entre marcas miden a lo sumo tres
entre posiciones. Junto con $[b+h-u,b]$ de la segunda marca
del tiempo $h$ cubre todo el ciclo. En efecto
$b+h-u\le h-s+1$ y $2b-j\le b+1$.
En el segundo patrón queda la posibilidad $s=b-2$. Entonces
$j=b$, pues $s-1$ también estaba marcado. Los intervalos
$[1-b,1]$ y $[2,b]$ cubren todo. Esto prueba la cota.

## 4. Recuento por tiempo de la marca

Contemos la contribución a la edad $j$ de cada fila marcada $s$
en tiempo $s+j$. No hay vuelta de período para los índices en
estudio. Consideremos $3\le j\le b-1$ para el primer patrón y
$4\le j\le b-1$ para el segundo.

* La fila $h$ aporta $2(j+1)$ por dos intervalos disjuntos.
* La fila cero aporta $2b-h+3-j-\mathbf1_{j=h}$. En efecto, de
  las $2b$ posiciones hay que quitar $[2-j,h-2]$ cubierto por
  la fila dos. Todas las filas posteriores hasta $j$ quedan
  dentro de ese intervalo salvo la marca de posición $b$ si
  $j=h$. Esta última sí queda fuera.
* Cada fila par intermedia $s$ aporta cuatro. Cubre $[-j,h-s]$
  y la siguiente fila marcada cubre $[2-j,h-s-2]$. En el caso
  $s=b-3$ del segundo patrón esta última fórmula proviene de
  la marca en posición $1$ a distancia $j-1$. En los otros
  casos la distancia $j-2$ alcanza para unir los intervalos de
  las posiciones desde cero hasta $h-s-2$. Si la siguiente fila
  es $h$, se toma solo la posición cero para esta cuenta.
  Las demás filas hasta $s+j$ quedan dentro del intervalo
  menor, salvo la posición $b$ de la fila $h$ cuando corresponde.
  Esa posición cubre $[b+h-s-j,b]$. No toca el intervalo mayor,
  pues $b+h-s-j>h-s$ y $2b-j>b$.
* La fila intermedia $s=b-2$ del segundo patrón aporta dos.
  De $[1-j,1]$ se quita $[2-j,0]$. El intervalo de la otra
  marca del tiempo $h$ empieza en $b+2-j>1$ y termina en $b$.

Las inclusiones usadas aquí también se leen en los extremos.
Para una fila ordinaria posterior $s'$ el intervalo a restar
empieza en $s'-s-j$ y termina en $h-s'$, de modo que queda
anidado al aumentar $s'$. Si la proyección todavía tiene huecos,
se usa la misma inclusión. La posición adicional $1$ del segundo
patrón queda dentro de esos extremos para su fila.

En ambos patrones las filas intermedias aportan en total $2h-4$.
Resulta
$$
                    q_j=2b+h+1+j-\mathbf1_{j=h}.                     \tag{2}
$$
Para $b$ par el primer patrón da todo el crecimiento requerido.
Para $b$ impar da crecimiento estricto hasta $b-2$ e igualdad
en el último paso. El segundo da crecimiento estricto desde
cuatro hasta $b-1$. Si $b\ge7$ basta añadirle suficientes copias
del primero para que también crezca en el paso de tres a cuatro.

Para $b=5$ basta el segundo patrón. Las filas marcadas de tiempos
$0,2,3,5$ aportan respectivamente $5,4,2,8$ a la edad tres.
En la primera cuenta hay que comprobar los huecos. La fila dos alcanza las posiciones
$-1,0,2,3$ y la fila tres añade $1$. Por tanto la primera cuenta
es $10-5=5$. Las demás se leen por los mismos intervalos
anteriores. Así $q_3=19<20=q_4$. Por (1) esto prueba PCD1.

## 5. Alcance y control

La interioridad es una afirmación sobre vectores reales en el
plano periódico. Faltan el borde del tablero y los cambios enteros
de frecuencias para aplicar esta vía a un ideal de monomios.

[Control auxiliar](control_periodos_con_dobles.py) y
[registro](periodos_con_dobles.log). Para $2\le b\le100$ se
verifican los patrones usados, las cuentas en sus rangos y las
diferencias por borrado. El programa no interviene en la prueba.
