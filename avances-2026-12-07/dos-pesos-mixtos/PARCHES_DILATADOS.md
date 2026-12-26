# Parches dilatados para pesos uno y b

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Criterio

En una geometría de rango tres sin lazos distinga un punto $p$ de peso entero positivo libre.
Los otros puntos suman masa $D$ y tienen pesos uno y $b$, con $b\ge3$ y al menos uno de peso $b$.
Llame rayos a las rectas por $p$ quitando $p$ y exteriores a las rectas que evitan $p$.
Incluya las rectas de dos puntos.
Sea $K$ la mayor masa de una exterior.
Cada punto de peso $b$ tiene pareja en otro rayo, de modo que $K\ge b+1$.

Prepare dos listas, con repeticiones, recorriendo las exteriores.

- Si todos los puntos de la exterior pesan uno, agregue su cardinal $l$ a la lista simple.
- En otro caso, sean $q$ los puntos de peso $b$ y $u$ los de peso uno.
  Mientras $u>b$, reste $b$ a $u$, sume uno a $q$ y agregue $b$ a la lista simple.
  Al terminar, agregue $(q,u)$ a la lista de bloques y, si $u\ge2$, agregue $u$ a la lista simple.

Denote por $n_l$ la multiplicidad de $l$ en la lista simple.
En la de bloques, llame $m_q$ a la cantidad de entradas con primer componente $q$ y $N$ al número de entradas $(1,1)$.
Estas últimas corresponden exactamente a exteriores ordinarias de pesos uno y $b$.

Defina
$$
 T=\sum_{(q,u)}\left(b\binom q2+qu\right),\qquad
 S_b=\sum_{m_q\ \mathrm{impar}} b\binom q2,
$$
$$
 Q=\sum_l n_l\lfloor l/2\rfloor,\qquad
 S_1=\sum_{n_l\ \mathrm{impar}}\max\left(0,(l-2)^2-\left\lfloor\frac{(l-1)^2}{2}\right\rfloor\right).
$$

Ordene las masas $g_i$ de los rayos poniendo primero las menores que $b$.
Llame $h_0$ a la suma de esas masas pequeñas y $M=D-h_0$.
Ponga $W_i=D-\sum_{j\le i}g_j$, $R_i=W_i\bmod b$ y
$$
 C=h_0\lfloor M/b\rfloor+
 \sum_{g_i\ge b}\left(g_i\lfloor W_i/b\rfloor+R_i\lfloor g_i/b\rfloor\right).
$$

**Teorema candidato a mano.**
El dual de la expansión admite un certificado de Stanley para todo peso positivo de $p$ si
$$
 C\ge T,\qquad
 N\ge(2K/b+1)D+S_b,\qquad
 Q\ge(3K+b-3)D+K^2+S_1.                                         \tag{1}
$$
La primera condición es automática cuando ninguna exterior con puntos de peso $b$ tiene más de $b$ puntos unitarios.
En el §6 se da una familia donde $K$ puede crecer linealmente con $D$.

## 2. Perfiles

Si al quitar $p$ queda rango dos, basta el producto de la escalera de rango dos por la cadena del peso de $p$.
Suponga rango tres.
El tablero inferior $E$ de [Marcas](../../continuacion-ponderada/raiz/MARCAS.md) tiene, de abajo hacia arriba, bandas de $g_i$ filas de ancho $W_i$.
Omita la última banda, vacía.
Las coordenadas empiezan en cero y la edad de una celda es la menor cantidad de pasos arriba o a la derecha hasta una marca.

Por (2) de Marcas basta que el polinomio de edades sea la suma de los perfiles de las exteriores.
Si una de ellas tiene pesos $a_1,\ldots,a_n$ de suma $l$, su perfil es
$$
 A(a_1,\ldots,a_n)=\frac{n-1-\sum_i t^{a_i}+t^l}{(1-t)^2}.
$$
Esto resulta de invertir hasta grado $l-2$ la serie de la escalera de rango dos.
Use también la fórmula para un solo punto, con resultado cero.
Escriba $[j]=1+t+\cdots+t^{j-1}$ y $[0]=0$.
Al unir dos listas no vacías de pesos de masas $a,c$, se suman los perfiles y se agrega $[a][c]$.
En particular, sustituir un grupo de puntos por uno de su masa resta el perfil interno del grupo.

Sea $T_l(t)=\sum_{j=0}^{l-2}(l-1-j)t^j$ el perfil de $l$ puntos unitarios, vacío para $l=0,1$.
Cada entrada de la lista simple pide $T_l$.
Cada entrada $(q,u)$ de la otra lista pide
$$
                  [b]^2T_q(t^b)+[qb][u].                           \tag{2}
$$
En efecto, el primer sumando es el perfil de $q$ puntos de peso $b$.
El segundo une ese grupo con las $u$ unidades cuyo perfil se contó aparte.
Los grupos convertidos en puntos de peso $b$ también dejaron su perfil en la lista simple.
Al evaluar en uno se obtiene
$$
                 |E|=bT+\sum_l n_l\binom l2,
$$
pues ambos lados cuentan los pares de rayos distintos con el producto de los pesos.

## 3. Rectángulos de ancho múltiplo de b

Mida el ancho en columnas de $b$ celdas y la altura en filas ordinarias.
Una barra horizontal tiene dimensiones $1,1$ en estas medidas y una marca en su extremo derecho.
Su perfil $[b]$ satisface una entrada $(1,1)$.

Para cada $q\ge2$ empareje entradas de primer componente $q$.
Si sus segundos componentes son $u,v$, use un rectángulo de ancho $q$ y altura $(q-1)b+u+v$.
En la parte superior, de altura $(q-1)b$, forme una cuadrícula de $q$ por $q-1$ cuadrados de lado $b$.
En cada cuadrado de la fila superior o la columna derecha marque su esquina superior derecha.

En la cuadrícula auxiliar de cuadrados, la distancia a la fila superior o la columna derecha tiene polinomio $2T_q$.
En efecto, la cantidad a distancia al menos $j$ es $(q-j)(q-1-j)$ para $0\le j\le q-1$.
Al pasar a celdas, la distancia es $b$ veces la auxiliar más lo que falta para alcanzar la esquina superior derecha del cuadrado propio.
Las marcas alcanzables son exactamente las de cuadrados dominantes.
El perfil es por tanto $2[b]^2T_q(t^b)$.

En la parte inferior anexe dos bandas de ancho completo y alturas $u,v$, omitiendo las vacías.
Marque solo la esquina superior derecha de cada banda.
Dan $[qb][u]$ y $[qb][v]$.
Para verificarlo tome el origen en la parte superior cuadriculada.
Toda marca allí tiene suma de coordenadas al menos $qb-2$.
Esta es también la suma en la marca de la banda inmediatamente inferior.
La marca de la otra banda queda en una suma menor.
Así una marca más arriba nunca acorta el camino a la marca propia.

Si sobra una entrada de primer componente $q\ge2$, use la misma cuadrícula y su única banda.
En la cuadrícula conserve el triángulo de cuadrados $(i,j)$ con $i+j\le q-2$ y marque solo las esquinas superiores derechas de la diagonal $i+j=q-2$.
Esto da $[b]^2T_q(t^b)$ por el mismo argumento.
En los cuadrados restantes ponga barras horizontales, una por fila de cada cuadrado.
Sus marcas tienen suma de coordenadas al menos $qb-1$.
No acortan los caminos anteriores y cada barra tiene su propia marca a distancia mínima porque toda marca tiene abscisa congruente con $b-1$ módulo $b$.
Estas barras gastan $b\binom q2$ entradas $(1,1)$.

Finalmente, para $q=1$ y $u\ge2$ basta una banda de altura $u$ y ancho físico $b$, con la esquina superior derecha marcada.
No hay entradas $(1,0)$.
Reserve las demás barras para el §4.

En resumen, los rectángulos que se deben colocar tienen área total $T-N+S_b$ en las medidas elegidas.
Tienen ancho a lo sumo $\lfloor K/b\rfloor$ y altura a lo sumo $K$, pues $u,v\le b$ y $qb+\max(u,v)\le K$.
Con abscisa física local $x$ cumplen las siguientes condiciones.

- Cada marca tiene $x\equiv b-1\pmod b$.
- En el borde superior la edad es a lo sumo $b-1-(x\bmod b)$.
- En el borde derecho la edad es a lo sumo $b-1$.

Estas propiedades se leen en la cuadrícula y en las bandas, incluidas las barras del triángulo complementario.

## 4. Alineación y reserva

Ponga $B=b\lfloor M/b\rfloor$.
En cada fila $y$ de una banda pequeña use el ancho $B$ desde la izquierda.
Divídalo en $P_y=B/b$ intervalos de longitud $b$.
En cada fila de una banda grande use del mismo modo $P_y=\lfloor W_i/b\rfloor$ intervalos.
La sucesión $P_y$ no crece.
En las $R_i$ columnas restantes de cada banda grande reserve barras verticales de longitud $b$ a partir del fondo de la banda, tantas completas como entren en cada columna.
Llame $\eta_y$ a la cantidad de estas barras que empiezan en la fila $y$.
Se tiene $C=\sum_y(P_y+\eta_y)$.

Para justificar la condición automática sobre $C$, suponga que no hubo conversiones de unitarios en puntos de peso $b$.
Ahora $bT$ cuenta el peso de todos los pares de rayos distintos con al menos un punto de peso $b$.
En bandas pequeñas, la capacidad física $h_0B$ cubre los pares de estos rayos con dichos puntos, pues $B$ es al menos la masa de esos puntos.
En las grandes, el área total es $\sum_{i<j,\ g_i,g_j\ge b}g_i g_j$.
El área no aprovechada en la banda grande $i$ es
$$
 R_i(g_i\bmod b)\le u_i\sum_{j>i}u_j,
$$
donde $u_i$ es la cantidad de unitarios en el rayo $i$.
Basta reducir los pesos módulo $b$ para ver la cota.
El área perdida queda cubierta por pares de unitarios de rayos grandes distintos.
Esto da $C\ge T$.

Como $T\ge N>0$, hay una fila $y_0$ máxima con $\sum_{y\ge y_0}(P_y+\eta_y)\ge T$.
Conserve los intervalos y barras que empiezan en ese conjunto de filas.
Suprima el excedente sobre $T$ en la fila $y_0$, primero los intervalos horizontales más a la izquierda y luego, si hace falta, las barras verticales más a la izquierda que empiezan allí.
El excedente es menor que $P_{y_0}+\eta_{y_0}$.
Para toda barra vertical conservada marque su extremo superior.
Su perfil sigue siendo $[b]$ porque hasta su extremo solo tiene a la derecha barras con el mismo intervalo vertical, o el exterior del tablero.

En las bandas grandes de $y\ge y_0$, marque las celdas que quedan a la derecha del ancho $bP_y$ fuera de las barras verticales conservadas.
Marque también todas las celdas de los intervalos horizontales suprimidos en $y_0$.
Se marcan así a lo sumo $bD$ celdas sueltas, pues hay a lo sumo $b-1$ por fila en el primer paso y $D$ en el segundo.

Ponga barras horizontales en cada intervalo conservado de $y_0$ y en el último intervalo de cada fila $y>y_0$ con $P_y>0$.
Queda para los rectángulos del §3 un tablero inferior con filas de anchura $\max(0,P_y-1)$ para $y>y_0$, en las medidas del §3.
Su área es al menos $T-(2+1/b)D$.
En efecto, hay a lo sumo $D$ barras verticales ya que $R_i\lfloor g_i/b\rfloor\le g_i$.
Además se reservan a lo sumo $D/b$ barras horizontales al principio y una en cada fila siguiente.

Por el lema de estantes del [§4 de Parches para dos rectas](PARCHES_DE_DOS_RECTAS.md), la pérdida adicional de capacidad es a lo sumo
$$
                 (K-1)D/b+(K/b-1)D.
$$
La suma de las dos cotas es $(2K/b+1)D$.
Por (1) caben los rectángulos de área total $T-N+S_b$.
Cubra todo intervalo libre con una barra horizontal.
Las barras internas y externas a los rectángulos, incluidas las verticales, gastan exactamente las $N$ entradas $(1,1)$.

**Comprobación de los contactos.**
Las marcas en $x<bP_y$ tienen la misma congruencia horizontal para $y>y_0$.
En una misma fila, una barra horizontal llega a su marca antes de salir por la derecha.
Todo rectángulo del §3 tiene a la derecha al menos una barra de protección.
Desde su borde derecho hasta el primer punto fuera del ancho $bP_y$ hay al menos $b+1$ pasos horizontales.
Por tanto una marca exterior al ancho alineado en esa misma fila no acorta las edades.
Las celdas sueltas de $y_0$ tampoco, pues quedaron a la izquierda de toda barra horizontal de esa fila.

Considere un camino que sale de un rectángulo por arriba o por la derecha.
Desde la celda del borde, una marca alcanzada dentro de los anchos alineados requiere al menos $b-1-(x\bmod b)$ pasos si se sale por arriba.
Si se sale por la derecha requiere al menos $b$ pasos horizontales, porque la celda del borde derecho ya tiene abscisa congruente con $b-1$.
La misma verificación vale para las barras horizontales.
Una marca fuera de los anchos alineados, en una fila superior que conserve el mismo ancho alineado, tampoco acorta el camino.
Para la salida por arriba fuera de la última barra, o por la derecha de un rectángulo, rige la protección anterior.
Desde una barra, llegar más allá del ancho en cualquier fila de igual ancho requiere más pasos horizontales que alcanzar la marca de la misma barra.

Si el ancho alineado disminuye, la primera disminución inicia una banda grande.
En sus primeras $b$ filas no cambia el ancho y toda columna residual tiene una barra vertical completa desde abajo.
En efecto, empieza estrictamente por encima de $y_0$.
La primera marca residual queda a distancia vertical al menos $b$ desde la fila de partida.
Al llegar a otra banda se gastan aún más pasos.
Esto prueba que ninguna marca externa acorta las edades del §3 ni las de las barras horizontales.

## 5. Perfiles simples

Quedan dos tableros inferiores, después de trasladar sus orígenes.

- Las filas $y<y_0$ completas.
- Las porciones $x\ge B$ de las filas $y_0\le y<h_0$.

Se admiten tableros vacíos.
Sus anchos suman a lo sumo $2D$ y sus alturas a lo sumo $D$.
Entre ambos ofrecen al menos $\sum_l n_l\binom l2-bD$ celdas.

Aplique el [§3 de Parches para dos rectas](PARCHES_DE_DOS_RECTAS.md) a los $T_l$.
Para cada $l\ge3$ empareje los perfiles de masa $l$ y realice en rectángulos los perfiles mínimos de la referencia, dejando para marcas sueltas $\lfloor l/2\rfloor$ por perfil, menos el exceso si sobra uno.
Para $l=2$ basta una marca suelta.
Así la lista de rectángulos tiene lados a lo sumo $K$ y área total
$$
                    \sum_l n_l\binom l2-Q+S_1.
$$
Sus edades en los bordes de salida son a lo sumo uno, por lo que los contactos externos no las alteran.

En cada tablero de ancho $W$ y alto $H$ hay una capacidad garantizada
$\max(0,\text{área}-(K-1)(W+H))$ por el lema de estantes.
Elija un prefijo máximo de la lista que no exceda la primera capacidad.
Si queda lista, se desaprovechan menos de $K^2$ unidades de esa capacidad, porque el siguiente rectángulo tiene área a lo sumo $K^2$.
Por (1) el resto cabe en el segundo tablero, pues la pérdida conjunta por estantes es a lo sumo $3(K-1)D$.

Marque todas las demás celdas.
Junto con las celdas sueltas del §4 se tienen exactamente las $Q-S_1$ marcas adicionales necesarias.
Los perfiles coinciden por tanto con los del §2, lo que termina la prueba.

## 6. Ejemplo con K sin cota

Tome $m\ge92$ filas de $b+2$ puntos.
En cada fila elija dos puntos cualesquiera de peso $b$ y dé peso uno a los otros $b$.
Las rectas largas son las filas y las columnas, agregando a cada columna el mismo punto $p$ de peso libre.
Complete los demás pares con rectas ordinarias.
Son rectas de una geometría de rango tres, ya que las intersecciones tienen a lo sumo un punto.

Las filas son exteriores de masa $K=3b$ y $D=3mb$.
No hay conversiones y $S_b\le b$, pues solo $q=2$ puede contribuir.
Solo aparecen perfiles simples de tamaños dos y $b$, así que $S_1\le b^2/2$.
Cada par de filas da al menos $4(b-1)$ exteriores ordinarias de pesos uno y $b$, y al menos $b(b-1)$ de dos unitarios, descartando las parejas de la misma columna.
Por ello
$$
 N\ge 2m(m-1)(b-1)\ge (21m+1)b,
$$
$$
 Q\ge m(m-1)b(b-1)/2\ge m(m-1)b^2/3\ge(30m+9.5)b^2.
$$
Estas cotas bastan para (1) con cualquier elección de las columnas de los puntos pesados.

## 7. Control

El [programa](control_parches_dilatados.py) produjo el [registro](parches_dilatados.log).
Importa las piezas simples y el empaquetado de [este programa anterior](control_parches_de_dos_rectas.py).
Ejecute con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_parches_dilatados.py
~~~

Se probaron 1715 rectángulos del §3 para $3\le b\le9$, $1\le q\le5$ y todas las alturas de las bandas permitidas, incluidos los órdenes de las dos bandas en una pareja.
Se controlaron perfiles y condiciones de borde.
Después se construyeron once tableros completos.

- En ocho se usaron filas con dos puntos de peso $b$ y $u$ unitarios.
  Se tomaron $(b,m,u)$ iguales a $(3,92,3)$, $(4,93,4)$, $(5,72,5)$ y $(6,71,8)$.
  Se pusieron los dos puntos pesados siempre en las mismas columnas o recorriendo cíclicamente las columnas.
  El último grupo prueba también la conversión de unitarios.
- En dos se usó un rayo de 35 puntos de peso $b$ y 220 rayos unitarios, con $b=3,7$.
- En el último se tomaron ocho rayos para $b=3$ con un recorte que suprime una barra vertical.
  En estos tres últimos casos todas las exteriores son ordinarias.

En cada uno se comprobaron (1) y la igualdad del polinomio de edades real con la suma de los perfiles de las exteriores originales, calculados por la fórmula del §2.
La prueba no depende del control.
