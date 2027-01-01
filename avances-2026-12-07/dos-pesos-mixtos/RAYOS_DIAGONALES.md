# Una diagonal para tres rayos con pesos individuales

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Tres rectas por un punto

Sean $A,B,C$ conjuntos disjuntos de puntos, de tamaños $q,r,q$,
donde $q\ge2$ y $1\le r\le q$.
En cada conjunto los puntos son colineales.
Se permite un punto adicional $o$ que pertenece a las tres rectas.
Su peso es libre. Si vale cero se suprime.

Cada punto de $B$ tiene un emparejamiento perfecto entre $A$ y $C$.
Los emparejamientos son disjuntos en aristas.
Cada pareja y su centro de $B$ forman una terna colineal.
Son las únicas rectas largas aparte de las tres ya descritas.
Las parejas sin cubrir son rectas ordinarias.
Definen una geometría de rango tres porque cada pareja tiene una única recta
y hay ternas no colineales. Se pueden omitir las rectas con menos de dos puntos.
Por ejemplo, al conservar en un plano proyectivo de orden $q$
tres rectas por $o$ se obtiene el caso $r=q$.

Usamos pesos enteros positivos para las multiplicidades paralelas,
salvo la supresión opcional indicada.
Numere $A$ y $C$ desde cero hasta $q-1$ en sendos órdenes elegidos.
Llame $a_i,c_j$ a los pesos respectivos.
Sea $b_{ij}$ el peso del punto de $B$ que completa la pareja $i,j$,
o cero cuando no exista.
Interesan la serie de los independientes del dual de la expansión
y su realización por un ideal de orden puro.

**Teorema candidato RADIAX1.** Suponga $r=q$ y $q\ge3$. Escriba $b$ para el mínimo
de los pesos de $B$ y $D$ para su amplitud.
Ponga $h=\lfloor(q-1)/2\rfloor$. Bastan las condiciones
$$
       b\ge hD,\qquad
       a_i,c_i\ge b+(h+1)D\qquad (1\le i<q).                              \tag{1}
$$
Se puede exceptuar un punto cualquiera de cada uno de $A,C$.
En particular, si $B$ tiene peso común $b$, basta que los puntos
no exceptuados alcancen $b$.
Con $D>0$ también se admiten todos los pesos distintos.

**Teorema candidato RADIAX2.** Permita cualquier $r$.
Suponga que $b_{ij}=f(j-i\bmod q)$ para una lista $f$ no negativa.
Basta que se cumpla
$$
               f(0)\le f(q-1),\qquad
               a_i,c_i\ge\max f\qquad (1\le i<q).                    \tag{2}
$$
No hay restricción sobre la razón de los pesos de $B$.
Para una tabla cíclica se puede elegir como $f(0)$ un mínimo
desplazando uno de los dos órdenes. Los índices exceptuados se entienden
en los órdenes que satisfacen (2).

El [giro de dos rectas](GIRO_DOS_RECTAS.md) admite tres clases de pesos
constantes sin comparación de sus valores y sin exigir la tabla completa.
Aquí se conserva además la proyección que permite agregar el punto común
y se varían los pesos de los puntos dentro de cada rayo.

## 2. El tablero y sus rectángulos

Aplique [Marcas](../../continuacion-ponderada/raiz/MARCAS.md) al punto $o$.
Se puede agregar formalmente si estaba suprimido.
La restricción sin $o$ conserva rango tres.
Escriba
$$
        X_i=\sum_{k<i}a_k,\quad Y_j=\sum_{k<j}c_k,\quad
        J=\sum_{p\in B}w_p,\qquad W=X_q+J+Y_q .
$$
La contracción tiene partes de masas $X_q,J,Y_q$.
En coordenadas desde cero, con intervalos semiabiertos, su tablero es
$$
 [0,X_q)\times[0,Y_q+J)\quad\cup\quad
 [0,X_q+J)\times[0,Y_q).
$$
En el rectángulo común, separe las celdas de bloques $i,j$ con $i\le j$
de las que tienen $i>j$.
El primer lado de esta diagonal se cubre por columnas y el otro por filas.

* La columna $i$ ocupa $[X_i,X_{i+1})$ y empieza a altura $Y_i$.
  Coloque rectángulos de alturas $c_j+b_{ij}$ para $j=i,\ldots,q-1$,
  y luego de alturas $b_{ij}$ para $j=0,\ldots,i-1$.
* La fila $j$ ocupa $[Y_j,Y_{j+1})$ y empieza en $X_{j+1}$.
  Coloque rectángulos de anchos $a_i+b_{ij}$ para $i=j+1,\ldots,q-1$,
  y luego de anchos $b_{ij}$ para $i=0,\ldots,j$.

Las partes de tamaño cero se omiten. Cada fila y cada columna de la tabla
de $b_{ij}$ suma $J$, pues cada emparejamiento es perfecto.
Se llega a los bordes indicados y se cubre el tablero exactamente.

La etiqueta de un rectángulo con extremo superior derecho $(x,y)$ es $x+y$.
Marque la celda $(x-1,y-1)$.
Si las etiquetas no disminuyen hacia la derecha ni hacia arriba,
la distancia mínima a una marca dominante es la distancia a la propia marca.
Por tanto una pieza de ancho $u$ y alto $v$ da el polinomio de edades
$[u][v]$, donde $[u]=1+t+\cdots+t^{u-1}$ y $[0]=0$.

Cada pareja $i,j$ con $i\le j$ aporta
$$
             [a_i][c_j+b_{ij}]+[b_{ij}][c_j].
$$
Para $i>j$ aporta $[c_j][a_i+b_{ij}]+[a_i][b_{ij}]$.
Ambas expresiones coinciden y son el perfil exigido en Marcas
para la recta exterior correspondiente.
Para pesos $a,b,c$, multiplicando por $(1-t)^2$ resulta en ambos casos
$$
                           2-t^a-t^b-t^c+t^{a+b+c}.
$$
Es el numerador de la serie invertida del rango dos por la fórmula de Marcas,
también si $b=0$, en cuyo caso queda una pareja.
Por ello basta la monotonía.
La marca de etiqueta $x+y<W$ da la terna de anchuras $(x,y,W-x-y)$ sin $o$.
Todas las esquinas del tablero están marcadas y tienen etiqueta $W$.
Si $o$ pesa $w>0$, sume $w$ a la tercera anchura e incluya también
las dos esquinas con tercera anchura $w$.
Los exponentes efectivos se obtienen restando uno a cada anchura.

## 3. Un criterio de contactos para cualquier tabla

Para $0\le t\le q$ defina las sumas cíclicas de los pesos auxiliares
$$
 V_i(t)=\sum_{h=0}^{t-1} b_{i,(i+h)\bmod q},\qquad
 H_j(t)=\sum_{h=1}^{t} b_{(j+h)\bmod q,j}.
$$
Los extremos verticales en $i$ son $Y_{\min(i+t,q)}+V_i(t)$
y los horizontales en $j$ son $X_{\min(j+1+t,q)}+H_j(t)$.

**Criterio candidato RADIAX3.** Para cada $0\le i<q-1$ y $1\le t<q$ pida
$$
\begin{aligned}
 0&\le V_i(t+1)-V_{i+1}(t)\le a_{i+1},\\
 0&\le H_i(t+1)-H_{i+1}(t)\le c_{i+1}.
\end{aligned}                                                       \tag{3}
$$
Para $0\le i<q$ pida además, con $a_q=0$ y subíndices de $b$ módulo $q$,
$$
                  b_{ii}\le a_{i+1}+b_{i+1,i},                         \tag{4}
$$
y, si $i<q-1$,
$$
                  b_{i+1,i}\le c_{i+1}+b_{i+1,i+1}.                   \tag{5}
$$
Entonces vale la conclusión de Stanley.

**Prueba.** Dentro de una columna o de una fila las etiquetas crecen.
Al pasar a la columna de la derecha, en el tramo donde las dos existen,
cada extremo vertical derecho de índice $t$ con $1\le t<q$
encuentra a la izquierda el de índice $t+1$.
Las sumas de los pesos de $C$ coinciden.
Por (3) el extremo de la izquierda alcanza al de la derecha
y no lo supera en más que el ancho de la columna derecha.
Esto verifica el orden de etiquetas para todas las celdas de esa pieza,
porque la pieza izquierda que cubre la misma altura termina a más tardar allí.
Un extremo de parte nula repite el anterior. Si se usa como testigo,
alcanza una posición estrictamente posterior al inicio de la columna
de la izquierda, de modo que existe un extremo positivo en esa posición.
Los extremos de índice $q$ están en el mismo borde.
El argumento traspuesto verifica el paso de una fila a la superior.

Solo quedan los contactos a lo largo de la diagonal.
Entre la columna $i$ y la fila $i$ a su derecha se comparan la primera
altura $c_i+b_{ii}$ y el primer ancho $a_{i+1}+b_{i+1,i}$.
Basta (4), pues el primer rectángulo de la columna cubre todo el contacto.
Si se omiten anchos nulos el primer ancho real solo puede aumentar.
Análogamente, entre la fila $i$ y la columna $i+1$ que tiene encima
se comparan el primer ancho $a_{i+1}+b_{i+1,i}$ y la primera altura
$c_{i+1}+b_{i+1,i+1}$. Basta (5).
Los rectángulos con etiquetas iguales no causan ningún problema para las marcas.
Esto demuestra RADIAX3. $\square$

## 4. Las dos aplicaciones

En RADIAX1 conserve los dos puntos exceptuados en los puestos cero.
Ubique una pareja con $b_{ij}=b$ en el último lugar de ambas listas.
Se puede hacer porque en un emparejamiento de un centro de peso mínimo
quedan al menos $q-2$ parejas que no tocan a los dos puntos exceptuados.
Esto garantiza la última (4). Las restantes (4) y (5) son inmediatas.
En (3) se resta de una suma de $t+1$ pesos otra de $t$ pesos.
Por complementar respecto de $J$ también se resta de una suma de $q-t$
pesos otra de $q-t-1$. Como $\min(t,q-t-1)\le h$, las dos diferencias
están entre $b-hD$ y $b+(h+1)D$. Por (1) basta.
La misma cuenta sirve para $q=2$ si se toma $D=0$.

En RADIAX2 las dos diferencias de (3) valen $f(t)$ y $f(q-1-t)$.
La última condición (4) es $f(0)\le f(q-1)$.
Las demás se siguen del tamaño de los pesos no exceptuados.
Esto termina la prueba. $\square$

## 5. Controles

El [programa](rayos_diagonales.py) comprueba (3)–(5), construye las marcas
y los sitios y verifica los numeradores por el barrido de
[Tres rayos](asignar_tres_rayos.py).
Se usaron 180 sistemas de RADIAX1, incluyendo el caso de peso común para $q=2$,
y 180 de RADIAX2. Entre los de RADIAX2 hay 134 con $r<q$.
En total se comprobaron 32 518 maximales, con y sin el punto $o$.

El ejemplo adicional usa $q=13$ y pesos distintos de uno a cuarenta.
Las tres rectas por $o$ y las 169 transversales dan 338 maximales.
La serie tiene 818 coeficientes y suma 67 180 737.
Los ensayos del [registro](rayos_diagonales.log) no intervienen en las demostraciones.

~~~sh
python3 -B rayos_diagonales.py | diff - rayos_diagonales.log
python3 -B rayos_diagonales.py --ejemplo
~~~
