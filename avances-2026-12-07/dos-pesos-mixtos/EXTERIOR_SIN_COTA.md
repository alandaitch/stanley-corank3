# Muchos unitarios y muchos puntos fuera de cada recta

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado y recta larga

Usamos la notación de [Incidencias sin cota](INCIDENCIAS_SIN_COTA.md),
IS, y [Edades sin cota](EDADES_SIN_COTA.md), ES. Después de quitar
los colazos de un matroide de corrango tres, llamamos $h$ al vector
de su complejo de independencia. El dual tiene una simplificación
de rango tres con $m$ puntos de pesos iguales a sus multiplicidades.
Sean $u$ el número de puntos de peso uno y $e$ el menor número de
puntos fuera de una recta. Aquí $e$ cuenta puntos, sin sus pesos.

**Teorema candidato a mano.** Para cada entero $k\ge1$ existe
$B(k)$ tal que, si $h$ tiene a lo sumo $k$ caídas estrictas y
$$
                         \min(u,e)\ge B(k),
$$
entonces $h$ es una O-sucesión pura. No se obtiene un valor de
$B(k)$. No se imponen cotas a los pesos.

Supongamos que hay una sucesión de contraejemplos con número fijo
de caídas a lo sumo $k$ y con $u,e\to\infty$. Hacemos las elecciones
del §1 de IS, incluido el cambio al tablero de un punto si procede.
Para esas elecciones bastan la divergencia de $m$ y el número fijo
de caídas. Las caídas son al menos una, pues el caso de cero ya
está resuelto. Por IS podemos suponer $F=O(m)$. En el tablero de
un punto $p$ podemos también suponer que la suma de incidencias
de unitarios en rectas buenas es $O(m)$, pues no supera $F$.

En el tablero ordinario, por la cota de IS, §3, para dos unitarios
$x,y$ se tiene $f_x+f_y-2\ge e/(s+1)$. En el del punto, cada
unitario distinto de $p$ pertenece al menos a $e/(s+1)$ rectas
buenas. Por $u\to\infty$ se tiene $e=o(m)$ en ambos casos.
Fijamos una recta $A$ con $m-e$ puntos. En el segundo caso contiene
a $p$, pues las rectas que lo evitan tienen masa acotada.

Llamaremos centros a los puntos de $A$ excluyendo a $p$ si se usa
su tablero. Denotamos por $Q$ los $e$ puntos exteriores y por $K$
su masa. Tenemos $e\le K\le (s+1)e$, $K\to\infty$ y $K=o(m)$.
Sean $B=w_A-s-1$ en el ordinario y $B=w_A-a_p$ en el segundo.
En ambos casos $B$ es la masa de los centros menos una constante
no negativa y $B$ es de orden $m$. Además, cada unitario
exterior está en $m-e$ rectas distintas con puntos de $A$, por
lo que $F=O(m)$ solo permite $O(1)$ unitarios exteriores. Así la
cantidad de centros unitarios tiende a infinito.

## 2. El rectángulo grande y la cuenta exacta

Tomaremos el tablero con un rectángulo inferior de ancho $K$ y
alto $B$ más una parte superior de ancho y alto a lo sumo $K$.

* En el tablero de $p$ basta poner el rayo $A$ sin $p$ al final
  en [Contacto](CONTACTO_Y_TRES_CAIDAS.md), §2.
* En el ordinario ponemos $W=n-s-1=B+K$ y usamos el triángulo
  $x,y\ge0$, $x+y<W$. Para cada recta de masa mayor que $s+1$
  se toma un intervalo de $c=w_L-s-1$ columnas consecutivas
  $[a,a+c)$ y se dejan a altura $W-a-c$. Los intervalos son
  disjuntos, pues $\sum c\le W$, y ponemos el de $A$ al final.
  En grado $i<W$ cada intervalo quita
  $(i+1-W+c)_+$ celdas. Así se tienen las diferencias requeridas
  por [Diferencias](DIFERENCIAS.md), (1), ya que $W-1=r-s+1$ y
  todos los pesos son a lo sumo $s$. Se aplica ES, §2.

Las buenas son en el primer caso de la lista las transversales
que evitan $p$. En el ordinario son las rectas de masa a lo sumo
$s+1$. Salvo $A$, los bloques no buenos suman $O(K)$ incidencias.
En el tablero de $p$ los otros rayos están en $Q$. En el ordinario
la suma de excesos fuera de $A$ es a lo sumo $K$.

Sea $q$ el objetivo del tablero, de longitud $s$ como en IS.
Tenemos con $V$ la suma de $T_L$ de las buenas
$$
                      \|q-V\|_\infty=O(K).                          \tag{1}
$$
En el tablero de un punto es igualdad de vectores. En el ordinario,
al separar $T_A$ en ES, (3), la corrección a la suma sobre todas
las demás rectas es $\sum_{x\in Q}(a_x-j-1)_+-K$ en coordenada
$j$. Las no buenas restantes cuestan $O(K)$.

Si una buena contiene al centro $x$, descomponemos su $T_L$
empezando por él. Con $a=a_x$ y $b$ la masa de $L\cap Q$, sale
$[a][b]$ más $T_{L\cap Q}$, este último cero para un solo punto.
Las buenas sin centro dan solo el término exterior.

## 3. Escoger centros y comprimir las demás filas

Tomamos subsucesiones para que cada $q_j/K$ tenga límite finito
o infinito. Sea $d$ el tamaño del prefijo con límite infinito.
Es un prefijo por (1) y los rectángulos, y no es vacío pues la
suma de las cuentas es al menos $BK$. Si $d<s$, hay $O(K)$
rectángulos de $V$ de longitud mayor que $d$.

Elegimos un entero $L$ que tiende a infinito lo bastante despacio
para que, con $M=LK$, se cumplan
$$
 M=o(m),\qquad q_j/M\to\infty\ (j<d).
$$
Pedimos también que el cociente entre el número de centros
unitarios y $L$ tienda a infinito.

Retenemos los siguientes centros.

1. Los incidentes a un bloque no bueno distinto de $A$, si ese
   bloque contiene algún exterior. En el tablero de $p$ los
   otros rayos no contienen centros.
2. Los que dan algún $[a][b]$ de longitud mayor que $d$.
3. Para cada $j<d$, elegimos $M$ rectángulos de $V$ que aporten
   en $j$, reteniendo el centro cuando sea el de un término
   $[a][b]$. Es posible por (1) y la cota uniforme de coeficientes.
4. Retenemos hasta $M$ centros unitarios, o todos si son menos. Completamos hasta tener
   por lo menos $M$ centros retenidos.

En total son entre $M$ y $O(M)$ centros. Sea $V'$ el vector
que queda al retirar de $V$ los términos $[a][b]$ de los centros
no retenidos, dejando siempre los términos exteriores. Es la
suma de $T$ de las buenas restringidas a los centros retenidos
y $Q$, con las intersecciones de tamaño menor que dos descartadas.
Dos puntos conservados comparten un único bloque. Los bloques no
buenos tienen ahora en total $O(M)$ incidencias, contando también
los centros retenidos como un bloque. Se tiene $V'_j\ge M$ para
$j<d$.

Para un centro no retenido sus buenas particionan $Q$ y el
perfil retirado es
$$
                 P_x=[a_x]\sum_i[b_i],\qquad \sum_i b_i=K .
$$
Un rectángulo de alto $a_x$ y ancho $K$ realiza este perfil con
subrectángulos de anchos $b_i$ marcados en sus esquinas superiores
derechas. En la misma fila cruzar una división no acorta el camino
a una marca. Podemos apilar copias idénticas, pues cruzar hacia
arriba tampoco lo acorta al coincidir las divisiones.

Expresamos la suma de los $P_x$ retirados por una combinación
no negativa real de a lo sumo $s$ de ellos. En efecto en una
dependencia lineal podemos restar un múltiplo hasta anular un
coeficiente, conservando los demás no negativos. La suma de
áreas preserva la altura total porque cada área es $K a_x$.
Redondeamos hacia abajo los coeficientes. Apilamos al pie del
tablero las bandas de copias idénticas resultantes. Su altura no
supera $B$, pues los centros retenidos tienen masa al menos $M$.
Marcamos además toda la fila superior de cada banda para
aislarla. Solo se acortan edades hasta una distancia acotada de
esa fila. En efecto todo camino interno hasta una marca requería
a lo sumo $s-1$ pasos y para salir por arriba se cruza la nueva
fila de marcas. Así el error total, incluido el redondeo, es
$O(K)$ por coordenada. No aparece ninguna edad de índice al menos
$d$.

Queda arriba un tablero de ancho $K$, de altura $O(M)$ y con un
rectángulo de base de altura al menos $M-O(1)$. El histograma
que falta $q'$ satisface
$$
       q'_j=q_j\ (j\ge d),\qquad \|q'-V'\|_\infty=O(K).              \tag{2}
$$
Tiene suma igual al área restante y es no negativo desde cierto
término por $V'_j\ge M$ para $j<d$. Las bandas inferiores ya son
independientes de las marcas que hagamos arriba.

## 4. Frecuencias tras separar las bandas

Ahora $D_1(V')/M\to\infty$. En efecto, los centros unitarios retenidos son $v$ con
$v/L\to\infty$, y dan $ve$ pares con $Q$. Salvo $O(K)$ pares son
buenos, pues cada bloque no bueno distinto de $A$ usa a lo sumo
un centro. Cada incidencia en una buena interviene en una cantidad
acotada de esos pares.

En una subsucesión sea $d'$ el tamaño del prefijo con
$q'_j/M\to\infty$, siendo las demás cuentas $O(M)$. Por (2) y
los rectángulos es un prefijo no vacío y $d'\le d$. El argumento
de pares de IS, §2, da
$$
                D_j(V')/M\to\infty\quad(1\le j<d').
$$
Se aplica literalmente con el tamaño del conjunto retenido junto
con $Q$, que está entre $M$ y $O(M)$. Los bloques buenos tienen
tamaño acotado y los demás suman $O(M)$ incidencias.

Para $d'\le j<d$ se tiene
$$
                         q'_{j+1}\le q'_j+o(M)                      \tag{3}
$$
si $j+1<s$. Para probarlo tomemos los puntos conservados de peso
al menos $j+2$. En las buenas restringidas, la suma de sus
incidencias no supera $V'_j=O(M)$, pues cada una de esas rectas
con $t>0$ puntos así contribuye al menos $t$ en $j$. Hay $O(1)$
de esos puntos en $Q$, porque cada uno forma al menos $M$ pares
con centros y en total se pierden $O(K)$ pares no buenos.
Hay $O(L)$ de esos puntos entre los centros conservados, pues
cada uno forma $e$ pares con $Q$. Por tanto los pares de tales
puntos en rectas buenas son $O(L)$, ya que dos centros no forman
un par bueno. Como en IS, §3, cada pérdida al pasar de $V'_j$ a
$V'_{j+1}$ en la desigualdad deseada se acota por esos pares.
Así (2) da (3), pues $K+L=o(M)$. Nótese que para esos índices
$q'_j\ge M-O(K)$.

Para $j\ge d$ se mantienen las cuentas originales $q_j=O(K)$.
Justificamos a esta escala lo usado en IS, §3. En el ordinario,
si hay al menos dos puntos de peso al menos $j+2$, la suma de
$f_x-1$ sobre ellos es a lo sumo $2q_j$. Para cualquier pareja
de puntos, la suma de sus dos $f_x-1$ es al menos
$e/(s+1)$ por ese mismo apartado. Por ello hay solo $O(1)$ de
esos puntos y si $q_j=o(K)$ hay a lo sumo uno. En el tablero
de un punto cada uno de los pesados considerados tiene al menos
$e/(s+1)$ incidencias buenas y la suma es a lo sumo $q_j$.
En ambos casos, por las fórmulas de diferencias de IS, §3, para
$j+1<s$ se obtiene
$$
 q_{j+1}\le q_j+O(1),\qquad
 q_j=o(K)\ \Longrightarrow\ q_{j+1}\le q_j
 \text{ desde cierto término}.
$$
La cola acotada sigue siendo convexa por la elección de tablero
de IS, §1, y el final de su §3.

## 5. Conclusión

Así valen las condiciones de IS, §§4 y 5, para $q'$ con parámetro
$M$. En detalle, las edades de $d'$ a $d-1$, de existir, tienen
escala $M$ con límites positivos no crecientes por (3) tras tomar
subsucesiones. Desde $d$ hay escalas a lo sumo de orden $K=o(M)$
con las mismas propiedades del §4 de IS y un posible grupo acotado
convexo. Por el lema de los cuadrados de esa nota se realizan todas
las edades desde $d'$ mediante $O(M)$ cuadrados de lados acotados.
Hay espacio para ellos, pues las dimensiones son $O(M)$ y el área
dividida por $M$ tiende a infinito por el rectángulo que quedó.

Descontando la franja de los cuadrados y descartando de $V'$ los
rectángulos de longitud mayor que $d'$ se incurre en errores de
orden a lo sumo $M$. Quedan las hipótesis del §5 de IS para la
parte inicial, pues se conservan los cocientes que tienden a
infinito, incluido el de la última frecuencia inicial. Eso da
las edades exactas en el tablero restante. Junto con las bandas
del §3 se obtiene $q$ sobre el tablero original, contradicción.

En particular, para una cantidad acotada de caídas, en toda
sucesión de contraejemplos se podría pasar a una subsucesión
donde el número de unitarios o el número de puntos exteriores a
alguna recta estuviera acotado. No se ha excluido ninguna de esas
dos posibilidades en general.

## 6. Controles

El [programa auxiliar](control_exterior_sin_cota.py) se ejecuta
con Python 3 y aserciones activas. El [registro](exterior_sin_cota.log)
recorre 154 pilas de perfiles, con 252 195 celdas y 1058 coeficientes
no enteros antes del redondeo. Comprueba la compresión por eliminación
racional, el cambio en las edades en las uniones y la altura perdida.
También verifica la separación de las contribuciones de $A$ y de
cada centro en 186 expansiones. Son controles de los §§2 y 3.
Las deducciones asintóticas son a mano.
