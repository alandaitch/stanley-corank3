# Dos pilas de saltos para la tabla de rayos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Usamos [Columnas de rayos](COLUMNAS_RAYOS.md).
Sea $N$ simple de rango tres, con pesos enteros positivos arbitrarios en una recta completa $T$ y un peso común entero positivo en los $n$ puntos exteriores $Q$.
Para cada punto de $T$ se forma una columna con los tamaños de sus rayos en $Q$.
Cada recta enteramente en $Q$ da otra columna de base cero.
Se permite reunir varias de estas últimas rectas en una única columna si sus tamaños suman a lo sumo $n$.
Se completa cada columna con grupos unitarios hasta que los tamaños sumen $n$.
Un grupo de tamaño $b$ aporta las entradas $0,\ldots,b-1$.
La suma de todas las entradas en todas las columnas es $\binom n2$.

La altura $h$ de una columna es su entrada máxima.
Una columna de altura a lo sumo uno se llama binaria.
Para cada columna no binaria definimos las longitudes
$$
               a_t=\sum_b(b-t)^+,\qquad 0\le t\le h+1 ,
$$
sumando sobre sus grupos con multiplicidades.
Las longitudes positivas $a_1,\ldots,a_h$ son los saltos.
La sucesión que empieza en $a_0=n$ y termina en $a_{h+1}=0$ decrece estrictamente y es convexa.
En efecto, $a_t-a_{t+1}$ cuenta los grupos de tamaño mayor que $t$.
La suma de los saltos es el coste de la columna, es decir, la suma de sus entradas.
No se exige que los saltos de columnas diferentes sean distintos.

**Teorema candidato a mano.**
Disponga las columnas no binarias en dos listas, permitiendo listas vacías.
En cada columna de altura $h\ge2$ pida
$$
     \#\{\text{grupos de tamaño al menos }h\}
                  \ \ge\ 1+\sum_{\text{columnas anteriores de su lista}}h_i .          \tag{1}
$$
Si además
$$
                  \sum_{\text{no binarias}}(h_i+1)\le n ,                            \tag{2}
$$
existe una tabla con las columnas dadas que cumple (P) de Columnas de rayos.
En particular, el vector $h$ del dual de la expansión ponderada es una O-sucesión pura.
El §2 permite reemplazar (2) por dos cotas calculadas directamente sobre los saltos.

**Corolario de altura dos.**
Suponga que toda columna no binaria consta de $y_i\ge1$ grupos de tres, $x_i-y_i$ grupos de dos y los restantes grupos unitarios.
Sean $m$ estas columnas, sin contar las binarias.
Basta cualquiera de las condiciones siguientes.

- Los $x_i$ son distintos.
- Los $y_i$ son distintos.
- $3m\le n$ y, al ordenar los $x_i$ de menor a mayor, se tiene $x_i\ge 2\lfloor(i-1)/2\rfloor+1$ para $1\le i\le m$.

En efecto, ordenamos por $x_i$ creciente y distribuimos alternadamente entre las dos listas.
La tercera condición da (1) y (2).
Si los $y_i$ son distintos, se tiene $3m\le n$ porque $y_i\le n/3$.
También $x_i\ge i$ en el orden elegido, pues $y_i\le x_i$ y las primeras $i$ posiciones usan $i$ valores distintos de $y$.
Si los $x_i$ son distintos, se tiene $x_i\ge i$ pero puede fallar (2).
El §4 resuelve ese caso.

## 2. Las cotas y el tramo binario

La tabla buscada dispone las entradas de cada columna en las filas $0,\ldots,n-1$.
La fila $r$ debe sumar $r$.
En cada prefijo de columnas, la suma de la fila $r$ menos la de la fila $r-1$ debe ser cero o uno.
Esta es la condición (P).
Como en [Tabla general, §2](TABLA_GENERAL.md), el estado de un prefijo se representa por el conjunto $S$ de longitudes $l$ tales que hay incremento uno al pasar a la fila $n-l$.
La suma parcial en la fila $n-l$ es
$$
                           \#\{u\in S:u\ge l\},\qquad 1\le l\le n.
$$
Se empieza con el vacío y se termina con $\{1,\ldots,n-1\}$.

Sea $W$ la suma de los costes de las no binarias y $A$ el multiconjunto de todos sus saltos, contando repeticiones.
Como alternativa a (2) usaremos
$$
       \frac{2W}{n}\ \le\ \Phi_A(j):=j+\#\{a\in A:a>j\}
                 \ \le\ n-1\qquad(0\le j\le n-1).                                  \tag{3}
$$
La condición (2) implica (3).
En efecto, sea $q$ el número de saltos mayores que $j$ en una columna de altura $h$.
La cuerda desde $a_0=n$ hasta $a_{h+1}=0$ da $a_q\le n(1-q/(h+1))$ y también $a_q\ge j+1$.
Así $q\le(h+1)(n-1-j)/n$.
Sumando se obtiene la cota superior.
Por otra parte, $a_{q+1}\le j$.
Las cuerdas hasta esa posición y desde ella hasta la última dan
$$
            2\sum_{t=1}^h a_t\le q(n+j)+(h-q+1)j=qn+(h+1)j .
$$
Cuando $q=h$ basta la primera cuerda.
Se obtiene la cota inferior sumando.

En cada lista construiremos una pila desde el vacío, según el §3.
Si los estados finales son $S_1,S_2$, las cotas (3) se conservarán para $A'=S_1\uplus S_2$ en lugar de $A$, con el mismo peso total $W$.
Usaremos la primera pila a la izquierda y la segunda en orden inverso a la derecha.
Entre ellas solo quedan las columnas binarias.
Deben llevar el estado $S_1$ al complemento de $S_2$.
Desde ese complemento se recorre la segunda pila hacia atrás tomando complementos.
En efecto las sumas por fila de un complemento son $r$ menos las del estado correspondiente, así que cada columna invertida en orden conserva todas sus entradas.

Las demandas del tramo intermedio son
$$
                   d_{n-1-j}=n-1-\Phi_{A'}(j).
$$
Por (3) son no negativas y su máximo $D$ satisface
$$
              \sum_r d_r=\binom n2-W\ge nD/2 .
$$
Cada carga binaria es a lo sumo $n/2$.
Para $1\le t\le D$, se tiene
$$
                  \sum_r\min(t,d_r)\ge (t/D)\sum_r d_r\ge tn/2 ,
$$
y para $t>D$ basta la igualdad de totales, incluso cuando $D=0$.
Esto prueba todas las desigualdades de [Columnas de rayos, §3](COLUMNAS_RAYOS.md).
El lema del tramo binario completa la tabla en cualquier orden de las binarias.
La conclusión de Stanley se deduce de la regla de las ventanas del §2 de esa referencia.
Las reagrupaciones de base cero conservan el multiconjunto de partes positivas y el balance de la serie.

## 3. Insertar una columna en su pila

Consideremos una longitud $a$ y un conjunto $S$ de posiciones ocupadas dentro de $1,\ldots,n-1$.
Busque la posición libre $L$ más próxima por debajo o en $a$, y la libre $R$ más próxima por encima o en $a$.
El cero siempre está libre y se omite al agregarlo.
Garantizaremos que $R\le n-1$.

Si $a$ está libre, $L=R=a$ y simplemente se agrega.
En caso contrario quite de $S$ la posición $b=L+R-a$ y agregue $L,R$ salvo el cero.
La diferencia entre las nuevas sumas por fila y las anteriores vale uno exactamente para
$$
                        1\le l\le L\quad\text{o}\quad b<l\le R
$$
en la coordenada $l=n-r$.
Esto incluye el caso libre usando $b=a$.
Así se inserta una columna binaria de carga $a$ cuyo soporte contiene $[1,L]$ y está contenido en $[1,R]$.

El cambio se obtiene agregando la ficha $a$ y haciendo únicamente las operaciones
$$
                             u,u\longmapsto u-1,u+1
$$
de [Bandas de saltos, §2](BANDAS_SALTOS.md).
Para verlo en el caso ocupado, haga una operación en $a$, luego en $a-1,\ldots,L+1$ y después en $a+1,\ldots,R-1$.
Todas tienen dos fichas disponibles.
Se ha hecho una operación en cada posición interior.
El efecto neto agrega los extremos y quita una ficha de $L+1$ y otra de $R-1$, contando dos si coinciden.
Si $a$ es uno de esos dos sitios ya queda la posición vacía requerida $L+R-a$.
En otro caso se repite en el intervalo interior de extremos $L+1,R-1$, que conserva la misma suma de extremos.
Esto demuestra la descripción por inducción.

Para construir la pila, trate ahora todas las longitudes de la siguiente columna a la vez.
Antes del paso, $|S|$ no supera la suma de alturas anteriores de su lista.
Por (1), entre dos saltos consecutivos su diferencia es al menos $|S|+1$.
También $n-a_1\ge |S|+1$.
Por tanto todos los $R$ existen en el rango indicado y en cada intervalo cerrado $[a_{t+1},a_t]$, $1\le t<h$, hay al menos dos posiciones libres.
Los intervalos $[L,R]$ para esas inserciones son disjuntos.
Para el salto menor, su $R$ es estrictamente menor que el $L$ del mayor.

En consecuencia los soportes binarios se anidan.
Al sumar sus vectores se obtiene una sola columna con exactamente $a_t$ entradas de valor al menos $t$ para cada $t$.
Es la columna prescrita.
Las diferencias entre las sumas de filas consecutivas en el nuevo prefijo son cero o uno porque el resultado de las inserciones es de nuevo un conjunto.
Se añadió a lo sumo una posición por salto.

Finalmente se puede partir del multiconjunto global $A$, dejando aparte las fichas aún no tratadas y realizando en cada pila sus propias operaciones.
Nunca se necesita una longitud igual a $n$.
En una operación en $u$ el valor de $\Phi(u-1)$ baja en uno y el de $\Phi(u)$ sube en uno.
Antes de la operación el primero superaba al segundo en al menos uno, porque había dos fichas en $u$.
Los demás valores no cambian y la suma de las longitudes se conserva.
Así el mínimo no baja y el máximo no sube.
Al acabar, el multiconjunto es $S_1\uplus S_2$ y satisface (3).
Con el §2 se concluye la prueba del teorema. $\square$

## 4. Cuando son distintas las cantidades de grupos no unitarios

Suponga válida la primera condición del corolario.
Para una columna use $x=x_i,y=y_i$.
Sus saltos son $u=x+y$ y $v=y$, con
$$
                      1\le y\le x,\qquad 2x+y\le n .
$$
Sea $M=\lfloor(n-1)/2\rfloor$.
Cada $x\in[1,M]$ se usa a lo sumo una vez.

Para la cota superior de (3), si ningún $v$ supera $j$, basta que $u>j$ implique $x\le n-j-1$.
Si algún $v$ supera $j$, las columnas con $u>j$ son a lo sumo $M$.
Las de $v>j$ tienen $j<x\le M$ y son a lo sumo $M-j$.
En total hay hasta $2M-j\le n-1-j$ saltos mayores que $j$.

Para la cota inferior defina $D_x=0$ cuando no hay columna para $x$, y en otro caso
$$
            D_x=2(x+2y)-n\big(\mathbf 1_{u>j}+\mathbf 1_{v>j}\big).
$$
Queremos $\sum_{x=1}^M D_x\le nj$.
Siempre vale $D_x\le6x$.
Además se tienen las siguientes cotas para una columna presente.

| Condición | Cota superior de $D_x$ |
|---|---:|
| $u\le j$ | $4j-2x$ |
| $v\le j<u$ | $\min(2x+4j-n,3n-6x)$ |
| $j<v$ | $0$ |

En la primera usamos $y\le j-x$, en la segunda $y\le\min(j,n-2x)$ y en la última $x+2y\le n$.

### Si $4j<n$

Ponga $f(t)=\min(3t-2j,2j-t)$ en $[0,2j]$ y cero fuera.
Entonces
$$
                         D_x\le2j+f(2x)+f(n-2x) .                                     \tag{4}
$$
Para $x\le j$ basta $\min(6x,4j-2x)$ porque $4x<n$.
Para $n/2-x\le j$ se tiene $x>j$ y basta la misma cota con $n/2-x$ en lugar de $x$, por la segunda fila de la tabla.
En el intervalo central $j<x<n/2-j$, esa segunda fila da $D_x\le2j$.
Las cotas son no negativas y sirven también para posiciones sin columna.

Por sumas de progresiones aritméticas antes y después de $t=j$,
$$
                \sum_{t=1}^{2j} f(t)=j,\qquad
                \sum_{t=1}^j f(2t)=j-\mathbf 1_{\{j\ {\rm impar}\}} .
$$
Si $n$ es impar las dos listas $2x,n-2x$ en (4) recorren conjuntamente todos los enteros de $1$ a $n-1$.
Si $n$ es par recorren los pares del mismo intervalo dos veces.
En ambos casos la suma de (4) no supera $nj$.

### Si $4j\ge n$

En este caso $4j-2x\ge0$.
La tabla da
$$
 D_x\le \min(6x,4j-2x)+
             \big(n-2j-2|2x-(n-j)|\big)^+ .                                          \tag{5}
$$
En efecto, el exceso en la segunda fila de la tabla sobre $4j-2x$ es a lo sumo $\min(4x-n,3n-4j-4x)$.

Sea $L=n/2-j$ y $\epsilon=\mathbf 1_{\{j\ {\rm impar}\}}$.
Para la primera parte de (5), sumando $4j-2x$ y restando el exceso para $x\le b=\lfloor j/2\rfloor$, se obtiene
$$
 \begin{aligned}
  \sum_{x=1}^M\min(6x,4j-2x)
   &=4jM-M(M+1)-4b(j-b-1)\\
   &=nj-L^2-\epsilon+
       \begin{cases}1/4 & n\ \text{impar},\\ n/2-2j & n\ \text{par}.\end{cases}
 \end{aligned}
$$
Si $L<0$ desaparece la segunda parte de (5).
En ese caso $L^2\ge1/4$ cuando $n$ es impar, y ya se cumple la cota.

Si $L\ge0$, extendemos la suma de la segunda parte a todos los enteros $x$.
Se obtiene
$$
                 2\sum_{\substack{t\in\mathbb Z\\t\equiv n-j\pmod2}}
                          (L-|t|)^+ .
$$
Para $n$ impar esta suma vale $L^2-1/4+\epsilon$.
Para $n$ par vale $L^2$ cuando $L$ es par, y $L^2+(-1)^{n-j}$ cuando $L$ es impar.
En efecto, para paridad par se suma $2L+4\sum_{a\ge1}(L-2a)^+$ y para paridad impar se suma $4\sum_{a\ge1}(L+1-2a)^+$.
En el caso par de $n$ la unidad adicional solo es posible si $4j>n$, porque para $4j=n$ tenemos $L=j$.
Así queda cubierta por $2j-n/2$.
Sumando ambas partes de (5) se obtiene de nuevo la cota $nj$.
Esto completa el corolario. $\square$

## 5. Control

El [programa](control_dos_pilas_de_saltos.py) generó el [registro](dos_pilas_de_saltos.log).
Ejecute con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_dos_pilas_de_saltos.py
~~~

Para $3\le n\le14$ se enumeraron las 3.476 listas de columnas no binarias de altura dos con los $x_i$ distintos, permitiendo también la lista vacía.
En 1.202 se tuvo $3m>n$.
El coste restante se cubrió con cargas binarias de tamaño $\lfloor n/2\rfloor$ y un resto si hacía falta.
En otras 615 tablas se permitieron alturas hasta ocho, $10\le n\le50$ y cargas binarias variadas bajo (1) y (2).
En las dos muestras se ensamblaron las tablas completas, incluyendo el suavizado del tramo binario.
Se comprobaron las cargas, las multiplicidades de las entradas, las diferencias de cada prefijo y la suma de cada fila.
Los perfiles son numéricos y no se exige que provengan de geometrías.

Por separado se comprobaron las cotas de (3) para todos los $x_i$ distintos en los 2.847 pares $(n,j)$ con $3\le n\le75$ y $0\le j<n$.
Para cada $x$ se toma por separado el peor aporte posible.
Para la cota inferior basta probar la omisión de la columna y el mayor $y$ de cada tramo con igual cantidad de saltos superiores a $j$.
La cota superior usa el mayor $y$ permitido.
Los controles no intervienen en la prueba.
