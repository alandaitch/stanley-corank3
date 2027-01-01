# Diseños uniformes y un color de saltos concentrados

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres con $m\ge2$ centros de peso común $a$ y $n$ exteriores de peso común $w$.
Los pesos son enteros positivos arbitrarios.
Ninguna recta por un exterior contiene dos centros.
En la restricción $Q$ a los exteriores suponemos rango tres y todas las rectas de tamaño $q+1$.
Como en [Pulsos del plano](PULSOS_DEL_PLANO.md), una recta de $Q$ tiene color uno si en $N$ contiene un centro, y cero en otro caso.

**Teorema candidato a mano.**
El vector $h$ del dual de la expansión ponderada es una O-sucesión pura.
Se admite cualquier reparto de colores compatible con las hipótesis y no hay cota adicional sobre $m$.

Usamos [Suavizado por colores](SUAVIZADO_POR_COLORES.md) e [Interpolación general](INTERPOLACION_GENERAL.md).
El argumento del §2 permite también tamaños distintos de rectas bajo una condición explícita.

## 2. Un estado máximo por mayorización

Suponga dados colores de columnas como en el §1 de Suavizado, desde el estado inicial cero al estado final $r$ en las filas $0\le r<n$.
Suponga la condición de masa (1) de aquella nota.
Fije un color de ancho $h$ y altura $H$ con $c_v$ entradas de valor $v$.
Ponga
$$
       b_j=\sum_{v\ge j}c_v,\qquad
       X_j^*=\sum_{v>j}(v-j)c_v.
$$

**Construcción.**
Para $j=1,\ldots,H$ arme un bloque de $h$ longitudes de suma $b_j$.
Use el máximo $d\le h$ con $\binom{d+1}2\le b_j$.
Si $d=0$ el bloque es nulo.
En otro caso use $d$ enteros positivos consecutivos decrecientes de suma máxima sin exceder $b_j$.
Agregue uno a los mayores tantos como unidades falten y complete el bloque con ceros.

Suponga que al concatenar los bloques todas las longitudes son menores que $n$ y decrecen estrictamente hasta los ceros terminales.
Sea $x_1,\ldots,x_{hH}$ esa lista y
$$
                   A_r=\#\{i:x_i\ge n-r\}.
$$
Entonces $A$ es un estado.
Asigne a la columna $a$ el salto de longitud $x_{(j-1)h+a}$ en cada bloque $j$, omitiendo los ceros.
Un salto de longitud $x$ agrega uno en las últimas $x$ filas.
Todos los prefijos de columnas dan estados por la diferencia de longitudes positivas.
Cada columna es no decreciente por filas y la cantidad total de entradas al menos $j$ es $b_j$.
Se realiza así el histograma de ese color.

**Lema.**
Si se atiende este color primero, se conservan las condiciones de masa para todos los demás, usando el hueco $r-A_r$.

**Prueba.**
El §2 de Suavizado pone primero el color elegido a nivel de sumas de grupo.
Da un estado $A'$ para ese color y un reparto para los demás que satisface sus condiciones de masa con hueco $r-A'_r$.
En efecto, las desigualdades de exceso por color dan la cota por sus entradas recortadas en cada grupo, y la suma de esas cotas por fila está limitada por su masa y por la suma de los topes.

Para un entero $k\ge0$ defina
$$
       f(k)=\sum_r(A_r-k)^+=\sum_{i>k} x_i,\qquad
       g(k)=\sum_r(A'_r-k)^+ .
$$
Las sumas sobre longitudes se entienden con ceros añadidos.
En cada múltiplo de $h$ hasta $hH$ se cumple
$$
                      f(jh)=X_j^*\ge g(jh)
$$
por las sumas de los bloques y las desigualdades de exceso.
Ambas funciones se anulan desde $hH$.

Afirmamos $f(k)\ge g(k)$ en todos los enteros.
Si $g(k)>f(k)$ con $k>0$, el estado $A'$ alcanza al menos $k+1$.
Como empieza en cero con pasos cero o uno, hay una fila de valor $k$.
Entonces
$$
                  g(k-1)-2g(k)+g(k+1)\ge1.
$$
La misma diferencia para $f$ es $x_k-x_{k+1}$.
En el interior de cada bloque es a lo sumo uno, con a lo sumo una excepción de valor dos.
Esto incluye los bloques con ceros.
En efecto, si $0<d<h$ entonces $0\le b_j-\binom{d+1}2\le d$.
Cuando esa diferencia vale $d$, la menor positiva es dos y no hay salto doble entre las positivas.
En otro caso la menor es uno.

Si el máximo de $g-f$ fuera positivo, se encontraría entre dos múltiplos consecutivos de $h$.
En un índice no excepcional con ese máximo, ambos vecinos deben tener el mismo máximo.
En el índice excepcional al menos un vecino debe tenerlo, pues el descenso a ambos lados sumaría al menos dos por integridad y las diferencias anteriores permiten solo uno.
Así el máximo se propagaría hasta un extremo del bloque, imposible.

Para cada $v$, la suma de las últimas $v$ entradas de $A$ es
$\min_{k\ge0}(vk+f(k))$, tomando $k$ entero.
En efecto, cualquier $k$ da una cota superior y se alcanza la igualdad al cortar entre las entradas omitidas y las usadas.
Lo mismo ocurre para $A'$ con $g$.
Así $A$ mayoriza a $A'$, con iguales sumas totales.
Los dos huecos $r-A_r$ y $r-A'_r$ son no decrecientes.
Por diferencia de sus sumas en cada sufijo, $r-A'_r$ mayoriza a $r-A_r$.
Por ello, al pasar al segundo no baja la suma de las entradas recortadas en ningún tope común.
En detalle, la suma de excesos sobre un tope $z$ es el máximo sobre $v$ de la suma del sufijo de longitud $v$ menos $vz$.
Con totales iguales, el recorte cambia en sentido opuesto.
Esto conserva la condición de masa de Suavizado para los colores restantes. $\square$

## 3. Condición de masa en el diseño

Si $q=1$, todas las columnas son binarias y sirve directamente [Reparto global](REPARTO_GLOBAL_DE_INCREMENTOS.md), §2, con el lema binario de [Columnas de rayos](COLUMNAS_RAYOS.md), §3.
La tabla de un borrado real da los márgenes iniciales como en Suavizado, §4.
Para $q=2$ también bastaría [Parejas y ternas](DOS_COLORES_EN_TERNAS.md).
En lo que sigue damos un argumento sin cálculo finito para $q\ge2$.

Cada exterior pertenece a $R=(n-1)/q$ rectas de $Q$ y $R\ge q+1$.
Hay $b=nR/(q+1)$ rectas.
Si $R=q+1$, una recta corta otras $q(q+1)=b-1$ y se tiene un plano proyectivo.
Se aplica Pulsos del plano.
Suponga pues $R\ge q+2$.

Para cada color $e$ con $c_e>0$ rectas elija
$$
                        h_e=\lceil R c_e/b\rceil .
$$
Son anchos a lo sumo $R$.
Cuando el color uno está presente se cumple $h_1\le m$, pues las rectas de un mismo centro usan conjuntos disjuntos de $q+1$ puntos.
La cantidad pedida de cada valor $1,\ldots,q$ en el color $e$ es $c_e$.
Se completa con ceros, lo que es posible por $nh_e\ge(q+1)c_e$.

Verifiquemos la condición de masa global.
Para topes $0\le j_e\le q$ ponga $\bar j=\sum c_ej_e/b$.
Por concavidad,
$$
  \sum_e c_e\,j_e(2q+1-j_e)/2
  \ \le\ b\,\bar j(2q+1-\bar j)/2 .
$$
El lado izquierdo es el pedido recortado.
La capacidad en las filas es $\sum_{r=0}^{n-1}\min(r,\sum_e h_ej_e)$.
Como la suma de topes ponderados por anchos es entera y alcanza $R\bar j$, la capacidad es al menos
$$
                    R\bar j(2n-1-R\bar j)/2 .
$$
Aquí se recorta antes el tope entero en $n-1$, y se usa que $z(2n-1-z)/2$ crece en $[0,n-1]$ y coincide en enteros con la capacidad.
Esta última cota menos la del pedido vale
$$
               \frac{R(R-1)}{2(q+1)}\,\bar j(q-\bar j)\ge0.
$$
Se cumple la condición.

## 4. Reparto de las columnas

Cuando todos los colores presentes tienen $c_e\ge2q$, aplique el §3 de Suavizado.
En efecto, $h_e\le\lceil c_e/q\rceil$ porque $n/(q+1)\ge q$.
Para $c_e\ge2q$ se cumple $h_e+2q-2\le c_e$.
Hay a lo sumo dos colores de altura $q$, y los huecos de las filas iniciales son todos distintos.

Queda el caso de un color con $1\le c\le2q-1$ rectas.
No pueden ser ambos, pues $b\ge n\ge q(q+2)+1>4q-2$.
Para ese color $h=\lceil Rc/b\rceil$ vale uno o dos y los bloques del §2 tienen sumas
$$
                             qc,(q-1)c,\ldots,c .
$$
Con $h=1$ son longitudes distintas y $qc<n$ por $c\le n/(q+1)$.
Con $h=2$ se tiene $c>n/(q+1)\ge q+1$, luego $q\ge3$ y $c\ge5$.
Cada bloque usa dos enteros distintos que se separan en una o dos unidades de longitud.
Las medias de bloques vecinos distan $c/2>2$, de modo que no se tocan.
La mayor longitud es a lo sumo $qc/2+1\le q(2q-1)/2+1<n$.
Así se aplica el lema, y el otro color conserva la condición de masa.

Use Interpolación general para ese otro color, de ancho $h'$ y hueco $d_r=r-A_r$.
Hay $hq$ pasos de $d$ sin aumento.
Por tanto, en cualquier conjunto de $h'+q-2$ valores distintos de $d$, el número total de filas es a lo sumo
$$
                   h'+q-2+hq\le R+3q-2 .
$$
Para $q\ge4$ alcanza $b-c\ge n-2q+1\ge R+3q-2$, pues
$(q-1)R-5q+4\ge q^2-4q+2\ge0$.
Para $q=3$ se usa $b=R(3R+1)/4$ con $R\ge5$, que da $b-5\ge R+7$.
Para $q=2$ se tiene $h=1$ y basta $b-3\ge R+2$, que se sigue de $b=R(2R+1)/3$ y $R\ge4$.
La condición de masa para un solo color implica (2) de Interpolación general al escribir las sumas recortadas por diferencia con la masa.
Incluye la cota de altura por fila tomando tope $q$.
Se satisface también (1) de esa nota por la cuenta de repeticiones.

Con la tabla resultante se intercalan las columnas de incremento nulo necesarias para completar $m$ centros.
El criterio del §2 de Reparto global da la serie y la pureza.
Esto prueba el teorema. $\square$

## 5. Control numérico

El [programa](control_disenos_uniformes.py) produce el [registro](disenos_uniformes.log).
Para $n=10$ y $1\le h,H\le4$ se formaron los pedidos a partir de todos los estados de altura a lo sumo $hH$.
Siempre que la construcción del §2 fue aplicable se comparó su función $f$ con todas las $g$ del mismo total que obedecían las cotas en los múltiplos de $h$.
Resultaron 16.958 comparaciones.

Se tomaron también parámetros numéricos de diseño para $2\le q\le16$, $q+2\le R\le3q+3$ y $b$ entero.
Se incluyeron los repartos con minoría de hasta $2q$ y los equilibrados, además de todos los repartos salvo intercambio de colores cuando $q\le7$.
Se verificó la cota simultánea en 1.834 casos.
En otros 1.269 se armó una columna del color menor y en 147 se armaron dos.
En esos dos últimos grupos se verificaron directamente el histograma, las sumas del hueco restante y las condiciones de Interpolación general.
Para $n\le250$ se comprobó además la condición de masa global para cada elección de topes.
Estas verificaciones no intervienen en la demostración.
