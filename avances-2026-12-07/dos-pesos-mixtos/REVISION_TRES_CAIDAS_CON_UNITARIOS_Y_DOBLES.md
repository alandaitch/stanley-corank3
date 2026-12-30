# Revisión independiente de Tres caídas con unitarios y dobles

29 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones al argumento de
[Tres caídas con unitarios y dobles](TRES_CAIDAS_CON_UNITARIOS_Y_DOBLES.md)
en su alcance actual. En la primera lectura pedí distinguir el caso $k>0$
probado a mano del caso $k\le0$ cubierto por los resultados de dos caídas,
algunos asistidos por cómputo. La segunda lectura incluye esa aclaración.

## 1. Comprobaciones algebraicas

En (1), las segundas diferencias son las diferencias del número de rectas
que alcanzan cada umbral. Se llega hasta $z=2$ sin descontar puntos porque
ningún peso excede dos. En grado $r+2$, el coeficiente de $(1-t)^3H(t)$
para la serie completa es $3h_r-h_{r-1}=F$. El vacío no contribuye.
De aquí se recuperan todos los parámetros de (1). Para (2), en las rectas
sin unitarios que se descuentan al contar $m_{\ge5}$ la masa es al menos
seis. Cada una consume un corte positivo, y descontado un máximo la suma
restante no supera $K$. La cota mejora en uno si el máximo tiene unitarios.

El tablero del §2 tiene $W=r-2$ columnas iniciales, que es la cantidad
correcta para diferencias hasta grado $r-3$. Las tres sombras permiten
mantener cada celda en su sitio porque el exponente de la tercera variable
es al menos tres. En la regla de colores, si faltan $T'$ marcas y $J'$
edades uno, el promedio de marcas usadas sobre los tres colores no pasa
de $(T'+J'+D)/3\le T'+2/3$. El menor recuento es entero. Los extremos de
filas y columnas del complemento del ideal inicial son extremos del tablero.
Al completar por dominós se necesita exactamente $S'-a$ sueltas nuevas.
Su paridad y la disponibilidad de dobles vienen del área $2M'+S'$.

En el §4, las celdas que no sobreviven al traslado $(7,7)$ son a lo sumo
$7W+7K$, contando primero la pérdida horizontal y luego la vertical.
Para el término $\lceil k/12\rceil$ en $p$ queda margen al menos
$13H/45-7D-64\ge(23/45)D-64>0$. Si $C<19p$ y algún término distinto
de $\lceil k/12\rceil$ lo superara, se usarían $p\le\lceil D/6\rceil$ y
$F\le2D+k$, con la contradicción indicada. En la rama pequeña
$F\ge H/2-2C\ge13D-150$ supera también $2D+k$, dando $q>C$.

En (8) cada recta pesada distinta de la principal cobra al menos dos en
productos de parejas exteriores. Ninguna pareja se repite. Si $v\le3$,
$i\ge4d+7$ porque $K=2d-v$ y $i\ge2K+16-v$.
Incluso $3d^2-13d+9$ es cota inferior para el margen, usando
$v\ge1$ en el factor de $i$ y $v\le3$ en el término negativo.
Las franjas de altura máxima gastan una unidad de $C$ por cuadrado
ocupado. Un resto impar de al menos tres añade una fila de cuatro
marcas y aumenta la ocupación en un cuadrado sobre ese gasto.
Un resto uno tras una franja completa se paga con lo ahorrado en la
anterior. Para $k=1$ hay $S-a\ge8$ por $K\ge6$.

En el §6 el cómputo de $C$ usa $C=m_{\ge4}-1+k$, consecuencia de (1).
Al llegar a (9), $K\ge104$ y $l>53K$ dan
$lz-\binom d2>53K(K-1)/2-K^2/8>20K^2$. Para $j>0$ se tiene
$8j\le M'-F'+2a+7$. Multiplicando por tres,
$24j\le3M'+F'-2L$ gracias a $4F'\ge2L+6a+24$.
El caso $j=0$ usa en cambio el número de rectas de masa tres que
contienen al unitario exterior y a un doble de la recta máxima.
La cota para los emplazamientos y las tres desigualdades de (6)
se siguen en ambos casos.

## 2. Control independiente

Escribí el [control](revision_tres_caidas_con_unitarios_y_dobles/prueba.py)
antes de consultar el de la nota. Usé sombras de conjuntos, con y sin
la franja externa completamente marcada, para comprobar las trece
piezas y las auxiliares. Por convolución calculé el costo mínimo en $F$
de los 136 050 pares $(p,k)$ de (7) con $1\le p\le150$. También comprobé
163 franjas, incluida la de $j=2000$.

El programa calcula por masas de rectas los coeficientes de cinco
geometrías. En cada caso se completan por parejas ordinarias todas
las parejas aún no cubiertas por las rectas indicadas.

1. Cinco bloques disjuntos, cada uno un plano afín sobre el cuerpo de cinco
   elementos, con pesos unitarios.
2. Nueve rectas de veinte unitarios con todas sus intersecciones por
   parejas distintas y sin otro punto común.
3. Una recta con 80 unitarios y cuatro dobles, más un unitario y ocho
   dobles exteriores. Cada pareja de dobles exteriores está con un
   unitario de la principal, de índice suma de índices módulo ocho.
4. La misma regla, ahora con 223 unitarios y 20 000 dobles en la
   principal y 52 dobles exteriores, módulo 52.
5. Una recta con 223 unitarios y 200 000 dobles, más un unitario y
   cincuenta planos afines de orden tres disjuntos entre sí y de la
   principal. Cada punto de esos planos tiene peso dos.

Ningún par de puntos recibe dos rectas en estos sistemas, pues sumar
un índice fijo módulo la cantidad de dobles exteriores es una
permutación. Los interiores de los planos disjuntos tampoco ocasionan
repeticiones. Todos los sistemas tienen rango tres y satisfacen la
condición de seis puntos exteriores. Para los dos primeros se construyen
las marcas, en ambas ramas del §4, y se recupera la serie completa.
En el tercero se comprueban los márgenes y la ocupación del §5. En
los dos últimos se verifican los recuentos de cuadrados del §6,
respectivamente con $(p,j)=(136,0)$ y $(34,4)$. En particular el
supuesto $j>0$ ocurre en una geometría efectiva.

Ambos programas reproducen sus registros. El [registro independiente](revision_tres_caidas_con_unitarios_y_dobles/prueba.log)
se verifica con Python 3.10 o posterior y las aserciones activas.

~~~sh
cd revision_tres_caidas_con_unitarios_y_dobles
python3 -B prueba.py | diff - prueba.log
~~~
