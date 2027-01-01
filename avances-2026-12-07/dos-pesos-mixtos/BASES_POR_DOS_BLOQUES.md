# Bases monomiales puras en reducciones lineales por dos bloques

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultados y distinción

Trabajamos sobre los complejos.
Damos condiciones para que un certificado de Stanley en corrango tres sea, además, una base monomial del cociente por parámetros lineales genéricos del anillo de Stanley–Reisner de los independientes.
Se pide una base del espacio vectorial graduado.
No se impone un orden de eliminación que haga iniciales a todos los monomios ajenos al certificado.

**Resultados candidatos a mano.**

- En dos variables, para cualquier lista binaria de productos coprimos por parejas, un cambio genérico de coordenadas permite usar simultáneamente como bases todas las escaleras de sus pesos.
  Damos una prueba general por matrices de Pascal y una construcción explícita para potencias.
- En tres variables se conserva la propiedad de ser base al reponer una clase paralela por el pelado real sobre cualquier eje.
  En particular, todos los certificados de ese tipo obtenidos desde una base binaria son bases monomiales para parámetros genéricos.
- En el pegado de [Dos caras sobre una intersección](DOS_CARAS_ARBOL.md), la propiedad se transmite bajo las hipótesis locales del §5.
  Para intersección vacía, basta que los certificados de ambos bloques sean bases para parámetros genéricos y que se cumplan las condiciones de caras y ventanas del pegado.

Así se admite una recta de pesos arbitrarios y cualquier cantidad de puntos exteriores de pesos arbitrarios cuando las otras rectas son ordinarias.
Se admiten además dos rectas disjuntas de pesos arbitrarios con todos los pares mixtos ordinarios.
Esto incluye el ejemplo de [Dos puntos externos](DOS_PUNTOS_EXTERNOS.md), aunque allí se excluyen todas las iniciales puras bajo las hipótesis de esa nota.

## 2. Sustituciones, series y conjuntos abiertos

Sea $N$ el matroide de rango tres.
Los puntos son sus clases paralelas, de peso el número de elementos de la clase.
Por cada elemento elija una forma lineal en $R=\mathbb C[x,y,z]$.
Los productos sobre una clase y sobre todas las clases de un conjunto $T$ se denotarán por $f_i$ y $F_T$, respectivamente.
Sea $J_T$ el ideal generado por los productos sobre complementos en $T$ de conjuntos de puntos de rango menor que tres.
Se permite el conjunto vacío.
Si $T$ tiene rango menor que tres, $J_T=(1)$.
En rango tres basta tomar complementos de rectas.

Como en [Dos puntos externos](DOS_PUNTOS_EXTERNOS.md), las sustituciones que dan parámetros lineales para el anillo de independientes de $N^*$ son exactamente las que llevan cada base de $N$ a tres formas linealmente independientes.
En efecto, se pide que cada subespacio coordenado de una base del dual tenga intersección trivial con el espacio lineal de la sustitución.
Las no caras mínimas del dual son los complementos de hiperplanos, de modo que el anillo reducido es $R/J_N$.

Recordemos por qué para cada sustitución admisible su serie de Hilbert es el polinomio $h$ del complejo.
Ordene lexicográficamente las bases del dual.
Para una base $B$ ponga $D_B=\{b\in B:B\setminus\{b\}\text{ cabe en una base anterior}\}$.
Las caras cuya primera base es $B$ son exactamente las que contienen a $D_B$ y están contenidas en $B$.
En efecto, si una cara de $B$ cabe en una base anterior $C$, el menor elemento de la diferencia simétrica pertenece a $C$.
Al insertarlo en $B$ se puede retirar un elemento de $B\setminus C$ por intercambio de bases.
Este elemento queda en $D_B$ y fuera de la cara.

Filtre el anillo antes de imponer parámetros por los monomios cuyo soporte no está en las bases anteriores a cada posición.
Son submódulos porque al multiplicar, el soporte solo aumenta o el producto se anula.
El cociente sucesivo de $B$ es el anillo polinómico en las variables de $B$ multiplicado por el monomio cuadrado libre de soporte $D_B$.
Los parámetros restringidos a $B$ son coordenadas lineales independientes.
Así cada cociente es libre de rango uno sobre el anillo polinómico en los parámetros, con desplazamiento $|D_B|$.
La filtración se escinde como módulos graduados sobre ese anillo.
Al imponer los parámetros queda justamente el numerador de la serie con denominador $(1-t)^{|B|}$, es decir, el polinomio $h$.

Para un conjunto de monomios que ya tiene ese histograma, ser base equivale a que en cada grado relevante esos monomios junto con las relaciones del ideal generen todo el espacio.
Esta condición se comprueba por menores y es abierta de Zariski.
Solo hay una cantidad finita de grados relevantes.
Basta entonces una elección que funcione para obtener la propiedad genérica.
Lo mismo vale para condiciones simultáneas en una cantidad finita de conjuntos, si cada una define un abierto no vacío en el mismo espacio de coeficientes libres.
Esto usa que el producto de una cantidad finita de polinomios no nulos es no nulo.

## 3. Bases binarias

### Un cambio genérico

En dos variables, en grado $d$, sea $V$ cualquier subespacio de dimensión $h$.
Después de un cambio genérico de coordenadas, la proyección de $V$ a cualesquiera $h$ coordenadas monomiales es invertible.
Esta observación por matrices de Pascal se debe al agente coordinador de Codex.

Use las coordenadas $x^i z^{d-i}$ en orden creciente de $i$.
Tome una base en escalera de $V$ con pivotes distintos y aplique $x\mapsto t x$.
Dividiendo cada fila por $t$ elevado a su índice pivote, en $t=0$ queda una base de monomios.
Basta pues un cambio lineal invertible cuya acción en grado $d$ tenga todos los menores estrictamente positivos.
Con ese cambio aplicado después del anterior, los menores requeridos siguen siendo no nulos para algún $t\ne0$.

Use primero $x\mapsto x+z$ y después $z\mapsto z+x$.
Las dos matrices, actuando sobre filas, son
$$
            P_{ij}=\binom i j,\qquad Q_{ij}=\binom{d-i}{d-j},
            \qquad 0\le i,j\le d .
$$
Todo menor de $P$ es no negativo.
Se obtiene $P$ desde la identidad en $d$ pasadas, en la pasada $k$ sumando a cada fila de índice $i=d,d-1,\ldots,k$ la fila $i-1$, en ese orden.
La fórmula resulta por la recurrencia de Pascal.
Las operaciones preservan la no negatividad por multilinealidad y adyacencia de filas.
Invertir ambos órdenes da el mismo resultado para $Q$.

En el producto $PQ$, para un menor de tamaño $h$, use los índices intermedios $0,\ldots,h-1$.
El menor de $P$ es positivo por el determinante de Vandermonde aplicado a los polinomios $\binom X j$, de grados sucesivos y coeficientes principales positivos.
En $Q$ el menor de esas filas y columnas $j_1<\cdots<j_h$ es igualmente positivo porque
$$
            Q_{ij}=\binom d j\binom j i\big/\binom d i.
$$
Los otros sumandos de Cauchy–Binet son no negativos.
Esto demuestra la afirmación.

Por tanto, para cualquier ideal binario homogéneo de colongitud finita, después de un cambio genérico sirve cualquier lista de monomios con el número correcto en cada grado.
En particular, para
$$
               I=(F/f_i),\quad F=\prod_i f_i,
$$
con $f_i$ formas binarias coprimas por parejas y de grados $g_i$, sirven simultáneamente las escaleras de todas las permutaciones de los $g_i$.
Los pesos pueden repetirse.
En efecto, por la cuenta de relaciones del [§3 de Dos puntos externos](DOS_PUNTOS_EXTERNOS.md) su serie es la de esas escaleras, aun con un solo punto y cociente cero.

La afirmación para subespacios arbitrarios no se traslada a tres variables.
Por ejemplo, $x R_1$ en grado dos, tras cualquier cambio lineal, tiene rango a lo sumo dos al proyectar sobre $x^2,xy,y^2$.
Basta restringir a $z=0$.

### Una elección explícita para potencias

Fije ahora un orden de los pesos y escriba $s_i=\sum_{j\le i}g_j$, $G=s_r$.
La escalera elegida tiene esquinas de exponentes $(s_i-1,G-s_i-1)$ para $1\le i<r$.
Para esta construcción use $f_j=(x-c_j z)^{g_j}$ con $c_j=t^{2(r-j)}$.
Se puede tomar $t$ complejo no nulo suficientemente pequeño.

Para verlo trabaje primero con series de Laurent formales.
En grado $d\le G-2$, a cada monomio $x^kz^{d-k}$ de la escalera asigne el primer corte $s_i$ cuya esquina lo domina.
Los índices $i=i(k)$ son no decrecientes porque basta usar el primer corte de valor mayor que $k$.
Ponga $m=s_i-1-k$.
Se tiene $0\le m\le G-2-d$.

Para una forma $h$ de grado $d$ considere el coeficiente de $X^{-1}$ en
$$
                 \frac{X^m h(X,1)}{F(X,1)}
$$
después de expandir en la zona de $X=t^{a_i}U$, con $a_i=2(r-i)-1$.
Precisamente, se sustituye y se toma el coeficiente de $U^{-1}$ multiplicado por $t^{a_i}$.
Para $j\le i$ se expande el factor inverso en potencias de $c_j/X$ y para $j>i$ en potencias de $X/c_j$.
Ambos cocientes tienen orden positivo en $t$, lo que define los coeficientes sin problemas de convergencia.

El funcional anula $I_d$.
En un múltiplo de $F/f_j$ se reduce al cociente de un numerador de grado a lo sumo $g_j-2$ por $(X-c_j)^{g_j}$.
Si $j\le i$, solo aparecen potencias de $X$ de exponente a lo sumo $-2$.
Si $j>i$, solo aparecen exponentes no negativos.

Divida el funcional por $\prod_{j>i}(-c_j)^{-g_j}$.
Al evaluarlo en $x^l z^{d-l}$ se obtiene
$$
         t^{a_i(l-k)}\big(\mathbf 1_{l=k}+O(t)\big).
$$
En efecto, el término principal del producto inverso, tras la normalización, es $X^{-s_i}$ y todas las correcciones tienen orden positivo después de sustituir $X=t^{a_i}U$.
En el determinante sobre los monomios de la escalera, la suma de exponentes $\sum_k a_{i(k)}(l(k)-k)$ es no negativa para cualquier permutación $l(k)$.
Esto se sigue porque los $a_{i(k)}$ no crecen y los $k$ sí crecen.
Todo producto no diagonal gana además al menos un factor de orden positivo.
El determinante tiene término constante uno.
Así hay independencia sobre el cuerpo de series.
La condición de rango en las relaciones y los monomios se expresa por polinomios en $t$, por lo que también hay independencia para $t$ complejo no nulo suficientemente pequeño.

## 4. Reponer una clase paralela

**Proposición candidata a mano.**
Sea $v$ un punto de peso $a$ y suponga que al borrar su clase queda un matroide $Q$ de rango tres.
Sea $\Gamma_Q$ un certificado puro que es base para parámetros genéricos.
Sean $g_i$ las masas de las clases no vacías de la contracción en $v$ sobre $Q$.
Tome una escalera $E(y,z)$ de esos pesos, en cualquier orden.

El conjunto
$$
          \{x^i u(y,z):0\le i<a,\ u\in E\}\ \cup\ x^a\Gamma_Q           \tag{1}
$$
es base monomial para parámetros genéricos.
Si la proyección de $\Gamma_Q$ en $yz$ cabe en $E$, es además un ideal de orden puro.
Se puede intercambiar cualquier par de variables.
Si $Q$ tiene rango dos, vale lo mismo con $\Gamma_Q$ vacío.

**Prueba.**
Ponga $x$ en todas las copias de $v$.
Tome formas genéricas en $Q$.
El ideal $J_N$ contiene $x^aJ_Q$.
Para cada clase de la contracción contiene el producto sobre todos los elementos de $Q$ fuera de esa clase, por la recta correspondiente de $v$.
En $x=0$ esos productos dan el ideal binario del §3 con grados $g_i$.
Los productos de clases distintas son coprimos para formas genéricas.
Se puede pedir simultáneamente la base $\Gamma_Q$ en $Q$ y la base $E$ para el cociente binario.
Ambas condiciones son abiertas no vacías en las formas de $Q$.
La segunda usa que sus restricciones a $x=0$ recorren todas las listas de formas lineales binarias.

Reduzca primero los términos sin $x$ con esas relaciones binarias levantadas.
La diferencia contiene el factor $x$.
Repita hasta llegar a $x^a$.
El resto se reduce por $x^aJ_Q$.
Esto demuestra generación por (1).
Las cantidades por grado coinciden por borrado y contracción,
$$
                   H_N(t)=t^a H_Q(t)+[a]H_E(t).
$$
Aquí $H$ denota las series del dual correspondiente, con $H_Q=0$ si queda rango dos.
Véase [Marcas](../../continuacion-ponderada/raiz/MARCAS.md).
Así hay una base, también para parámetros genéricos por el §2.
La pureza bajo la condición de proyección es la del pegado por una losa.

Por inducción, toda pila de borrados reales que use estas escaleras y termine en una restricción de rango dos da una base para parámetros genéricos.
Se permiten cambios de eje entre pasos.
Una cantidad finita de esos certificados puede usarse simultáneamente.

## 5. Dos bloques con una intersección común

Usamos [Dos caras sobre una intersección](DOS_CARAS_ARBOL.md), §§1–3, incluidas las rectas mixtas largas.
Cambiamos los nombres de los ejes y de los conjuntos.

Divida los puntos en $A,B,S$ de masas respectivas $G,H,c$, con $G,H>0$.
Toda recta que toca $A$ y $B$ evita $S$ y tiene un único punto en $A$.
El conjunto $S$ puede ser vacío.
Ordene los puntos de $A$ desde $1$ hasta $r$ y escriba $g_m$ para sus pesos, $s_m$ para las sumas de prefijo, con $s_0=0$.
Para cada $m$ agrupe los puntos de $B$ según la recta que forman con $m$.
Ordene esos grupos y escriba $V_m$ para la palabra de sus masas.
Para cada corte $l$ de $V_{m+1}$, es decir, cada suma de prefijo, debe haber uno de $V_m$ en $[l,l+g_{m+1}]$.
Esta es la condición de ventanas de la referencia.

Para $0\le i<G$ escriba $m(i)$ para el único $m$ con $s_{m-1}\le i<s_m$.
Sea $\lambda_i=G-s_{m(i)}$.
Para $0\le j<H$ defina $\mu_{m,j}$ como $H$ menos el primer corte de $V_m$ estrictamente mayor que $j$.
Son las alturas en $x$ de las escaleras en $xz$ e $xy$ respectivamente.

Sean $\Gamma_A,\Gamma_B,\Gamma_S$ certificados puros para $A\cup S$, $B\cup S$ y $S$ respectivamente.
El certificado de un conjunto de rango menor que tres es vacío.
Pida las condiciones de cara siguientes.

- En $\Gamma_A$, la parte con exponente de $z$ al menos $G$ es $z^G\Gamma_S$.
  En el resto, llamado $L_A$, para exponente $i$ de $z$ el exponente de $x$ es menor que $c+\lambda_i$.
- En $\Gamma_B$, la parte con exponente de $y$ al menos $H$ es $y^H\Gamma_S$.
  En el resto $L_B$, para exponente $j$ de $y$ el exponente de $x$ es menor que $c+\mu_{r,j}$.

La referencia prueba que el siguiente conjunto es un certificado puro para $N$.
Escribimos sus cuatro partes disjuntas.
$$
\begin{split}
 \Gamma={}&\{x^k y^j z^i :0\le i<G,\ 0\le j<H,\ 0\le k<c+\lambda_i+\mu_{m(i),j}\}\\
          &{}\cup z^G L_B\ \cup\ y^H L_A\ \cup\ z^G y^H\Gamma_S.          \tag{2}
\end{split}
$$

**Teorema candidato a mano.**
El conjunto (2) es base monomial para parámetros lineales genéricos de $N$ bajo las siguientes hipótesis.
Para cada elemento $s$ de las clases de $S$ elija números $a_s,b_s$.

1. Con las formas $x+a_s z+b_s y$ en $S$, el conjunto $\Gamma_S$ es base de $R/J_S$.
2. Con las formas $x+b_s y$ en $S$ y formas genéricas en $A$, el conjunto $L_A$ es base de
   $R/(J_{A\cup S},F_A)$.
3. Con las formas $x+a_s z$ en $S$ y formas genéricas en $B$, el conjunto $L_B$ es base de
   $R/(J_{B\cup S},F_B)$.

Las últimas dos hipótesis involucran cocientes auxiliares.
Las formas indicadas en ellos pueden ser dependientes, incluso cuando $S$ tiene rango tres.
En rango menor que tres de la pieza, el ideal de la pieza ya es el anillo.

**Casos inmediatos.**
Si $S$ es vacío, $F_A\in J_A$ y $F_B\in J_B$.
Basta entonces la propiedad ordinaria de base para cada certificado local.
Si $S$ es un punto de peso $c$, se puede poner $a_s=b_s=0$ en todas sus copias.
También en este caso $F_A\in J_{A\cup S}$ y $F_B\in J_{B\cup S}$, tomando el complemento de $S$.
Basta que las bases locales se puedan realizar con esas copias en $x$ y las demás formas genéricas.
La especificación de la variable importa.
Por ejemplo, en una pieza formada por un punto exterior de peso dos y una recta de pesos $2,1,2$, al poner $x$ en ese punto se tiene $x^2$ en el ideal.
Una losa de espesor dos en $y$ con la escalera de esos pesos en $xz$ contiene $x^2$, luego no es base con esa prescripción.
La losa con espesor en $x$ sí lo es por el §4.

## 6. Prueba por cuatro regiones

Es suficiente que las relaciones de $J_N$ junto con (2) generen cada grado $d\le G+H+c-3$ para formas genéricas.
El §2 y la serie del certificado dan entonces independencia.
Solo usaremos las siguientes inclusiones.
Sea $I_{B,m}$ el ideal generado por los $F_{B\setminus P}$ para los grupos $P$ de $B$ correspondientes al punto $m$.
El ideal $J_N$ contiene
$$
         F_S (F_A/f_m) I_{B,m}\quad (1\le m\le r),\qquad
         F_A J_{B\cup S},\qquad F_B J_{A\cup S},\qquad F_A F_B J_S.    \tag{3}
$$
El primer grupo corresponde a las rectas mixtas.
Los otros tres toman complementos de conjuntos de rango menor que tres.
Las inclusiones valen para sustituciones cualesquiera.

Parta de formas genéricas en $A,B$, normalizadas con coeficiente de $z$ igual a uno en $A$ y de $y$ igual a uno en $B$.
Esta normalización solo cambia factores escalares.
Use una variable auxiliar $t$ y haga las sustituciones
$$
 A:\ (x,y,z)\mapsto(x,ty,z),\qquad
 B:\ (x,y,z)\mapsto(x,y,tz),\qquad
 s\in S:\ x+t a_s z+t b_s y .
$$
Escriba $F_A(t),F_B(t),F_S(t)$ para los productos resultantes.
Buscaremos un menor no nulo de la matriz de coeficientes de relaciones y monomios.
No hace falta que las sustituciones auxiliares sean parámetros admisibles.
Un menor no nulo en ellas implica que el mismo menor es no nulo para formas genéricas libres y, por tanto, en un abierto de parámetros admisibles.

Use columnas para los monomios $x^k y^j z^i$ de grado $d$.
Divídalas en cuatro regiones según sean bajos o altos los índices $i,j$.
Son bajos cuando $i<G,j<H$, respectivamente.
Divida cada columna por
$$
                     t^{(i-G)^++(j-H)^+}.
$$
Construiremos una matriz cuadrada de filas que provienen de (2), permitiendo factores escalares, o de (3).
Tras dividir las columnas no aparecerán potencias negativas.
Al poner $t=0$ quedará una matriz triangular por bloques con diagonal invertible.

### Ambos índices bajos

Ponga $d_i=i+\lambda_i\le G-1$ y $e_{m,j}=j+\mu_{m,j}\le H-1$.
En $t=0$ la escalera de alturas $\mu_{m,j}$ es base binaria del cociente por $I_{B,m}(0)$ por el §3.
Esta condición abierta se puede imponer para todos los $m$ a la vez y junto a las hipótesis del §5.
Por tanto en $I_{B,m}(0)$ hay una relación homogénea de grado $e_{m,j}$ con término $x^{\mu_{m,j}} y^j$ de coeficiente uno y los restantes términos solamente en exponentes $j'$ de $y$ con $e_{m,j'}>e_{m,j}$.
En efecto, se expresa el monomio indicado en la base binaria de ese grado.
Levante la relación a $U_{m,j}(t)\in I_{B,m}(t)$ usando la misma combinación de generadores.
El exponente de $y$ es menor que $H$ y cada término de exponente $l$ en $z$ lleva un factor $t^l$.

Para $m=m(i)$ use la forma
$$
             T_i(t)=z^{i-s_{m-1}} F_A(t)/f_m(t)
$$
de grado $d_i$.
El exponente de $z$ es menor que $G$ y cada potencia de $y$ lleva un factor $t$.
Para cada pareja de índices bajos con $i+j\le d$ use el monomio de (2) si $d<c+d_i+e_{m,j}$.
En otro caso use
$$
             x^{d-c-d_i-e_{m,j}} F_S(t) T_i(t) U_{m,j}(t).
$$
En una columna de índice $i'\ge G$ hay al menos $i'-G+1$ factores $t$ por el exponente de $z$ que debe venir de $U_{m,j}(t)$ o de $F_S(t)$.
Lo mismo vale si $j'\ge H$.
Cuando ambos son altos se suman las dos ganancias porque en $F_S(t)$ tanto $y$ como $z$ llevan su propio factor.
Por ello las entradas con algún índice alto se anulan en el límite.

**Determinante del bloque bajo.**
Queda por ver que las columnas bajas en $t=0$ dan un bloque invertible.
A diferencia de una eliminación binaria libre, en la fila de $i$ debemos mantener el factor $F_A/f_{m(i)}$ por la dependencia de los grupos de $B$ respecto de $m(i)$.
Fije las formas de $B$ y sus relaciones anteriores.
Basta una especialización de las formas de $A$ para demostrar que el determinante del bloque no es idénticamente nulo.
Por apertura se podrá imponer después también la hipótesis 2 del §5.

Use una segunda variable $u$ y tome
$$
            f_m(0)=(z-u^{\alpha_m}x)^{g_m},\qquad \alpha_m=2(r-m).
$$
Escriba $\beta_p=\alpha_{m(p)}$ para $0\le p<G$.
Defina $\Phi(0)=0$ y
$$
            \Phi(p+1)-\Phi(p)=(\beta_p+\beta_{p+1})/2\qquad (0\le p<G-1).
$$
Multiplique cada columna de índice $p$ en $z$ por $u^{\Phi(p)}$.

En $T_i(0)$ el término de exponente $i$ en $z$ procede en orden mínimo de tomar $z$ en todos los factores de puntos anteriores a $m=m(i)$, y el término en $x$ en todos los posteriores.
Esta elección es única en ese orden porque los $\alpha_m$ decrecen estrictamente y faltan los factores del propio punto.
Tras la multiplicación de columnas, ese término tiene orden en $u$ estrictamente menor que los de cualquier otro exponente de $z$.
En efecto, para subir el exponente de $i$ a $i+h$ se pueden ahorrar a lo sumo
$$
                    \sum_{k=0}^{h-1} \beta_{s_m+k}
$$
unidades de orden, tomando $z$ en los primeros $h$ factores posteriores.
El aumento de $\Phi$ es estrictamente mayor.
Cada incremento desde $i+k$ hasta $i+k+1$ es al menos $\beta_{s_m+k}$ porque $i+1\le s_m$ y los $\beta_p$ no crecen.
El primer incremento es estrictamente mayor porque $\beta_i=\alpha_m>\beta_{s_m}$.
Para bajar de $i$ a $i-h$ se deben pagar al menos
$$
                    \sum_{k=0}^{h-1} \beta_{s_{m-1}-1-k}
$$
unidades, tomando el término en $x$ en los últimos $h$ factores anteriores.
La caída de $\Phi$ es estrictamente menor por la misma comparación, ahora con $i\ge s_{m-1}$ y $\beta_i<\beta_{s_{m-1}-1}$.
Las comparaciones solo se necesitan para exponentes presentes.

Divida cada fila por la potencia de $u$ de su orden mínimo y ajuste el signo.
Al poner $u=0$ quedan las filas monomiales en sus propias columnas y las otras filas solo en el índice $i$ de $z$ indicado.
En ese índice se ordenan por $e_{m,j}$.
Los términos adicionales de $U_{m,j}(0)$ aumentan estrictamente dicho valor, por lo cual el bloque normalizado es triangular con diagonal uno.
El determinante del bloque bajo es no nulo para formas genéricas de $A$.

### Solo el índice de z alto

Suponga $d\ge G$ y use $D=d-G$.
Sea $V_B$ el espacio de grado $D$ con exponente de $y$ menor que $H$.
Representa el cociente por $F_B$, antes de sustituir $z\mapsto tz$, porque $F_B$ es mónico en $y$.
La hipótesis 3 del §5 da una base de $V_B$ formada por los monomios de $L_B$ de ese grado y una base de relaciones de $J_{B\cup S}$ reducidas módulo $F_B$.
Aquí se usan las formas $x+a_s z$ en $S$.

Para levantar una de esas relaciones $M$, escriba cada sumando antes de la reducción como
$$
           F_{S\setminus L}\, q F_{B\setminus L},
$$
donde $L$ es de rango menor que tres y $q$ es un polinomio.
El primer factor no depende de $y$.
Reduzca solo $q F_{B\setminus L}$ módulo $F_B$.
El resto sigue siendo múltiplo de $F_{B\setminus L}$ porque este producto divide $F_B$.
Conserve ese resto y cambie las formas de $S$ a $x+a_s z+t b_s y$.
Al sumar se obtiene $M_t$ en el ideal correspondiente y $M_0=M$.
Cada término con exponente $j$ de $y$ lleva al menos $\max(0,j-H+1)$ factores $t$, pues el resto tenía grado en $y$ menor que $H$.
Este procedimiento evita suponer que $F_B$ pertenece a $J_{B\cup S}$.

Use las filas
$$
              F_A(t) M_t(x,y,tz),\qquad z^G u(x,y,tz)\quad (u\in L_B,\ |u|=D).
$$
Las primeras provienen de (3), las segundas son múltiplos escalares de monomios de (2).
En una columna de índices $i,j$ hay al menos $(i-G)^+$ factores $t$ por las potencias de $z$ aportadas fuera de $F_A(t)$.
Además hay al menos $\max(0,j-H+1)$ por las de $y$, entre los factores de $F_A(t)$ y el levantamiento anterior.
Las columnas con índice de $y$ alto desaparecen en el límite.

Si $i\ge G$ y $j<H$, tras dividir y poner $t=0$ solo sobrevive la contribución del término $z^G$ de $F_A(t)$.
Al quitar ese factor de las etiquetas de las columnas queda exactamente la matriz de la base de $V_B$ elegida arriba.
Este bloque es cuadrado e invertible.

### Solo el índice de y alto

Intercambie $A,B$, $G,H$ e $y,z$ en la construcción anterior y use la hipótesis 2.
Se obtiene el otro bloque invertible.
Todas sus entradas con índice de $z$ alto se anulan en el límite.

### Ambos índices altos

Si $d\ge G+H$, tome una base del espacio de grado $d-G-H$ formada por relaciones de $J_S$ y los monomios correspondientes de $\Gamma_S$, usando la hipótesis 1.
Para cada relación $M$ use la fila
$$
                   F_A(t)F_B(t) M(x,ty,tz).
$$
Para cada monomio $u$ de la base use $z^G y^H u(x,ty,tz)$.
Nuevamente se cubren los factores pedidos por la división de columnas.
En efecto, solo $F_A(t)$ aporta potencias de $z$ sin un factor $t$, hasta $G$, y solo $F_B(t)$ aporta potencias de $y$ sin ese factor, hasta $H$.
Cuando ambos índices son altos, solo contribuyen en el límite los términos $z^G$ de $F_A(t)$ e $y^H$ de $F_B(t)$.
Queda la matriz de la base elegida en $S$.

Esto prueba que el determinante normalizado en $t=0$ es no nulo, y por tanto también lo es el determinante original como polinomio.
El argumento del comienzo del §6 concluye la prueba.

## 7. Ejemplos

**Dos rectas.**
Tome dos rectas disjuntas en la simplificación, con pesos cualesquiera y pares mixtos ordinarios.
Use $S$ vacío.
Use la misma palabra en todos los $V_m$ y escriba $\mu_j$ para la altura común. Los certificados locales son vacíos porque cada recta tiene rango dos.
La parte de alturas $\lambda_i+\mu_j$ es por sí sola una base monomial pura para parámetros genéricos.

**Una recta y puntos exteriores.**
Mantenga una recta con al menos dos puntos y añada cualquier cantidad positiva de puntos externos, todos los pesos arbitrarios.
Suponga ordinarias todas las otras rectas.
Sea $A$ la recta y $B$ el conjunto de externos.
Use $S$ vacío.
En $B$ elija un orden de los puntos y emplee la escalera de esa palabra en $xy$, con alturas comunes $\mu_j$ en $x$ para todos los $V_m$.
Si hay al menos tres externos, borre primero el último de la palabra y continúe quitando siempre el último hasta dejar dos puntos.
Las escaleras sobre las palabras restantes de pesos individuales se anidan, porque al agregar un peso al final todo corte propio anterior se conserva y aumenta la masa total.
El §4 da una base pura $\Gamma_B$ y su proyección cabe en la escalera de la palabra completa.
Con uno o dos externos tome el certificado vacío.
Se aplican los §§5–6.

**Rectas mixtas.**
Por ejemplo, tome tres puntos de $A$ colineales y cuatro puntos de $B$ uniformes, todos de peso uno.
Haga que las rectas mixtas largas tengan como centros de $A$ respectivamente los tres puntos en orden, y como pares de $B$ los pares $12,23,34$ en ese orden, uno por punto.
En la palabra $1234$ cierre en cada paso su par, sin cambiar el orden.
Las ventanas se cumplen porque cada corte propio que se pierde tiene a distancia uno por arriba el extremo del par.
Para la última palabra $V_3=(1,1,2)$ la altura mínima sobre las dos primeras posiciones es dos y la proyección del certificado uniforme de cuatro puntos, que consta de todos los monomios de grado a lo sumo uno en tres variables, cabe en ella.
Se obtiene una base pura con las tres particiones distintas.

**Dos pilas reales sobre un núcleo.**
Suponga que $S$ tiene rango tres y que $\Gamma_S$ es base para parámetros genéricos.
Parta de ese certificado y agregue las clases de $A$ por una pila real del §4 con los espesores en $z$.
Haga lo mismo en otra copia con $B$ por $y$.
Si las caras y las ventanas del §5 se cumplen, las condiciones de base del mismo apartado son automáticas.
En ausencia de rectas mixtas largas se puede tomar el orden inverso de inserción de cada rama para las caras, como en el §4 de [Dos caras sobre una intersección](DOS_CARAS_ARBOL.md).

Para verlo, tome todos los $a_s,b_s$ genéricos.
Se cumple la hipótesis 1 por normalización de los coeficientes de $x$.
Demos la prueba de la hipótesis 2.
En $S$ use las formas binarias $x+b_s y$.
Por inducción sobre los puntos de $A$, los monomios de $L_A$ generan el cociente por $(J_{A\cup S},F_A)$ para esas formas y formas genéricas de $A$.
Si $A$ es vacío se tiene $F_A=1$ y no hay monomios.
Si el último punto agregado tiene peso $a$, escriba $A'$ para $A$ sin ese punto y especialice todas sus copias a $z$.
El ideal contiene
$$
                 z^a (J_{A'\cup S},F_{A'}).
$$
Módulo $z$ contiene las relaciones binarias de los grupos por el punto agregado.
Sus formas son genéricas en las dos variables, con las de $S$ normalizadas en $x$, de modo que sirven las escaleras prescritas.
Como en el §4, se reduce primero la losa nueva y después se usa la hipótesis inductiva.
La generación para formas genéricas se sigue por apertura.

Falta ver la independencia.
El número por grado de esos monomios es el coeficiente de
$$
                     H_{A\cup S}-t^G H_S
$$
por la cara de $\Gamma_A$.
Para formas ternarias genéricas en todo $A\cup S$, la dimensión por grado del cociente auxiliar es al menos ese número.
En efecto, la imagen de $F_A$ en $R/J_{A\cup S}$ genera un ideal que es imagen del módulo $R/J_S$ desplazado en $G$, pues $F_A J_S\subseteq J_{A\cup S}$.
Al especializar las formas la dimensión del cociente auxiliar solo puede aumentar, por los menores de la matriz de relaciones en cada grado.
La cota inferior y la generación dan la base deseada.
La hipótesis 3 se prueba intercambiando las dos ramas.

**Límite.**
Faltan las bases locales, las condiciones de cara, las ventanas y el tipo de incidencias requerido en una descomposición de cualquier matroide.

## 8. Control finito

El [programa](control_bases_por_dos_bloques.py) en Python 3 produce el [registro](bases_por_dos_bloques.log).
Las cuentas siguientes son datos.
No se necesitan para los argumentos a mano.

- Para las palabras $(1,2,1)$, $(2,1,3,4)$, $(7,6,5,4)$ y $(12,11,10,9,8)$ se comprueban las bases binarias explícitas tomando $t=2$ módulo $1\,000\,003$.
  En una segunda elección de formas por palabra se comprueban simultáneamente todas las permutaciones distintas de los pesos, en total 171 escaleras.
- Para todas las palabras de una a cinco partes en $\{1,2,3\}$ se calculan los órdenes mínimos de los coeficientes de $T_i(0)$ por multiplicación sucesiva, tomando el mínimo entre las dos opciones de cada factor.
  En las 3282 filas, tras aplicar $\Phi$, el mínimo se logra solo en la columna de $z$ indicada.
- En rango tres se comprueban 80 casos.
  Hay 15 de una recta con exteriores, 12 de dos rectas, 16 con un punto común, 24 con un núcleo uniforme de rango tres y una clase en cada rama, 8 con dos pilas de varias clases sobre tal núcleo y 5 con particiones variables.
  Se verifican las caras, las ventanas, la pureza y el histograma por el numerador de puntos y rectas.
  Se comprueban los tres cocientes locales del §5 con las especializaciones indicadas y el cociente completo con formas ternarias.

Las pruebas de base usan eliminación modular sobre los múltiplos de los generadores originales y las listas de monomios.
Se revisan los grados hasta el primero posterior al máximo previsto, incluido.
Se exige en cada grado que la dimensión del cociente sea el largo de la lista y que las relaciones más la lista generen todo el espacio.
La semilla se fija en el programa.

## 9. Intervalos de un solo lado

**Ampliación candidata a mano.**
Conserve la partición $A,B,S$ del §5 y permita que cada recta mixta $L$, es decir, cada recta que toca $A$ y $B$, tenga varios puntos de ambos lados.
Se sigue exigiendo que evite $S$.
Escriba $A_L=L\cap A$, $B_L=L\cap B$ y $a_L,b_L$ para sus masas.
Fije un orden de los puntos de $A$ en el que cada $A_L$ sea un intervalo de puntos consecutivos.
En la palabra de pesos correspondiente sea $[r_L,s_L)$ el tramo de $A_L$.
Suponga que hay una partición del rectángulo $[0,G)\times[0,H)$ con una pieza
$$
          [r_L,s_L)\times[u_L,v_L),\qquad v_L-u_L=b_L
$$
por cada recta mixta.
Todos los extremos son enteros.
No se pide un orden común en $B$.
Con órdenes comunes de ambos lados la construcción de alturas tiene como antecedente [Dos listas por alturas](../../continuacion-ponderada/hall/DOS_LISTAS_POR_ALTURAS.md).

Tome las mismas piezas locales $\Gamma_A,\Gamma_B,\Gamma_S$ del §5.
Se siguen pidiendo las partes finales $z^G\Gamma_S$ e $y^H\Gamma_S$ y las tres hipótesis de base de ese apartado.
En (2) sustituya solamente la altura del primer término por
$$
            h(i,j)=G+H+c-s_L-v_L,\qquad (i,j)\text{ en la pieza de }L.
$$
Entonces el conjunto resultante es una base monomial para parámetros genéricos.
Si además las alturas son no crecientes en cada índice y las proyecciones en los dos bordes caben bajo ellas, es un certificado puro.
Concretamente, se pide $k<h(i,H-1)$ para $x^k y^j z^i\in L_A$ y $k<h(G-1,j)$ para $x^k y^j z^i\in L_B$.
Estas cotas reemplazan las desigualdades de cara del §5 y la monotonía reemplaza las ventanas.

**Histograma y pureza.**
Escriba $n=G+H+c$ y $[a]=(1-t^a)/(1-t)$.
En la región de índices bajos la serie es
$$
 \sum_L t^{r_L+u_L}[a_L][b_L][n-s_L-v_L]
 =
 \frac{(1-t^G)(1-t^H)
  -\sum_L t^{n-a_L-b_L}(1-t^{a_L})(1-t^{b_L})}{(1-t)^3}.
$$
En efecto, las piezas particionan el rectángulo y $s_L-r_L=a_L$.
El primer término de la derecha cuenta todos los soportes que tocan $A$ y $B$ por la fórmula del §3 de [Dos caras sobre una intersección](DOS_CARAS_ARBOL.md).
Se restan los que quedan en cada recta mixta.
Cada soporte no generador que toca ambos lados pertenece a una única recta mixta.
El resto de la serie proviene de las piezas altas como en esa referencia.
Se obtiene el histograma pedido.

Bajo las condiciones adicionales, el conjunto es un ideal de orden.
Las dos piezas altas coinciden donde se solapan, por la copia común de $\Gamma_S$.
Los maximales procedentes de una pieza alta tienen grado $n-3$ por la pureza local.
Los demás solo pueden hallarse en esquinas de piezas de altura positiva, con exponentes de $z,y,x$ iguales a $s_L-1,v_L-1,n-s_L-v_L-1$.
También tienen grado $n-3$.

**Prueba de la base.**
En (3) reemplace el primer grupo de relaciones por los productos
$$
               F_S(F_A/F_{A_L})(F_B/F_{B_L}).
$$
Corresponden exactamente a las rectas mixtas.
Use el mismo parámetro $t$ del §6 y la misma división de columnas.
Los tres bloques de índices altos no cambian.

Para el bloque bajo, en cada pareja $i,j$ de la pieza de $L$ use los factores
$$
       T_{i,L}(t)=z^{i-r_L}F_A(t)/F_{A_L}(t),\qquad
       U_{j,L}(t)=y^{j-u_L}F_B(t)/F_{B_L}(t).
$$
Sus grados son $i+G-s_L<G$ y $j+H-v_L<H$.
Si $d<i+j+h(i,j)$ y $i+j\le d$, use el monomio correspondiente del conjunto.
Si $d\ge i+j+h(i,j)$ use el producto de esos dos factores por $F_S(t)$ y por la potencia de $x$ que complete el grado.
Como en el §6, tras dividir columnas las entradas con algún índice alto se anulan en $t=0$.

En el bloque bajo a $t=0$ especialice las formas de $A$ como en la prueba con $\Phi$ del §6.
El mínimo estricto usado allí vale también cuando en $T_{i,L}(0)$ se quitan varias clases consecutivas.
En las dos comparaciones de sumas se utilizan ahora $s_L$ en lugar de $s_m$ y $r_L$ en lugar de $s_{m-1}$.
El primer incremento sigue siendo estricto porque el exponente asociado a $i$ es mayor que los de las clases posteriores al intervalo y menor que los de las anteriores.
Al normalizar por filas y pasar al límite queda un bloque por cada $i$.

Fijado $i$, sea $p$ el punto de $A$ en cuya franja cae ese índice.
Las piezas que intersectan la fila $i$ corresponden exactamente a las rectas mixtas por $p$.
Los conjuntos $B_L$ de tales rectas particionan $B$, pues cada punto de $B$ determina con $p$ una recta única.
Por ello se pueden ordenar los puntos de $B$ de modo que cada $B_L$ tenga por intervalo de masas precisamente $[u_L,v_L)$ en esa fila.
Use ese orden para repetir la especialización y la prueba de mínimo estricto en la variable $y$ para los $U_{j,L}(0)$.
Cada fila de relaciones queda solo en su propia columna $j$ al normalizar, al igual que cada fila monomial.
Así el determinante para ese $i$ es no nulo para formas genéricas de $B$.

Es importante que solo se especializa $B$ por separado para demostrar que cada determinante es un polinomio no nulo.
Se intersectan luego los abiertos en $B$ para todos los $i$.
Por tanto el determinante del bloque bajo es no nulo para formas genéricas de ambas ramas.
Se pueden imponer las hipótesis locales como en el §6.
La prueba se completa con los otros tres bloques y el histograma.

**Ejemplo y control finito.**
Tome seis puntos $a_0,\ldots,a_5$ de $A$ y cuatro $b_0,\ldots,b_3$ de $B$.
Las únicas rectas de más de dos puntos son
$$
            \{a_{2i},a_{2i+1}, b_0,b_{i+1}\}\qquad (i=0,1,2).
$$
Cada dos se cortan solo en $b_0$.
Los pares indicados en $B$ no pueden ser simultáneamente intervalos de un orden porque $b_0$ tendría tres vecinos.

Use pesos uno y $S$ vacío.
Cada recta larga ocupa en $A$ las dos posiciones indicadas.
En $B$ se puede comenzar su intervalo de dos unidades en cualquiera de las posiciones $0,1,2$.
Las demás piezas se completan con los pares ordinarios.
Las alturas no aumentan.
En el interior de una pieza se conservan.
Al salir de ella por un eje se pierde una unidad del avance y se recupera a lo sumo una por el otro eje.
En cada borde las alturas son como mínimo las de la escalera de pesos uno menos una unidad.
Alcanzan para las dos piezas uniformes, de grados máximos tres y uno respectivamente.
Sus bases se obtienen por el §4.

El [control adicional](control_bases_intervalos.py) importa las operaciones del [control anterior](control_bases_por_dos_bloques.py).
Prueba las 27 elecciones independientes de los tres intervalos en $B$.
Repite la cuenta con tres puntos unitarios libres en $S$ y, en otra variante, con $S$ vacío y pesos $(2,1,2,1,2,1)$ en $A$.
Usa pilas de las piezas uniformes, con espesores en $z$ para $A$ y en $y$ para $B$.
Comprueba la partición, la pureza y la base por el rango de las relaciones originales en los 81 ejemplos.
Estos datos constan en el [registro](bases_intervalos.log).
