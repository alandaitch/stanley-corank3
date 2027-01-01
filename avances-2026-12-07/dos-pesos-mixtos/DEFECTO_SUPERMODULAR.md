# Supermodularidad del defecto de una familia compatible

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Dos cotas por pares

Se usan los datos de [Fibras de tipos](FIBRAS_DE_TIPOS.md), §1.
Sea $N$ una matroide simple de rango tres en $E$ con $n=|E|$.
La familia $\mathcal F$ consta de coloraciones sobreyectivas distintas
de $E$ en tres colores.
Dos coloraciones son compatibles si sus cambios de color
no dan ciclos dirigidos, omitiendo los puntos sin cambio.
Pedimos compatibilidad por parejas y que ninguna recta use los tres colores.
Se admite la familia vacía.

Para $S\subseteq E$ escriba $b(S)$ para la cantidad de coloraciones
restringidas a $S$ que siguen usando los tres colores,
sin repetir listas y conservando los nombres de los colores.
Ponga $h(S)=1-|S|+\sum_L(|L|-1)$ con las rectas de $N|S$
y tome cero en rango menor que tres.
El defecto es
$$
                           \Delta(S)=h(S)-b(S).
$$

**Teorema candidato DSUPX1.**
El defecto es supermodular, es decir,
$$
          \Delta(A\cup B)+\Delta(A\cap B)\ \ge\ \Delta(A)+\Delta(B).
$$
En particular recuperamos FTUPX1.
Además, si $|A\cap B|\le2$, los dos defectos se suman como cota inferior
del defecto de la unión.

Una terna está cubierta si alguna coloración le da los tres colores.
Toda terna cubierta es base de $N$.
Para cada pareja $p,q$ sea $m_{pq}$ el tamaño de su recta.
Sea $r_{pq}$ el número de puntos $i$ tales que $pqi$ es una base no cubierta.

**Teorema candidato DSUPX2.**
Se tiene la cota
$$
        \Delta(E)\ \ge\
         \sum_{\{p,q\}\subset E}
             \left(\frac{2}{m_{pq}}-\frac{2}{m_{pq}+r_{pq}}\right).   \tag{1}
$$
Si $N$ es uniforme y $u$ es el número de bases sin cubrir,
esto implica $\Delta(E)\ge 3u/n$.

Para $\mathcal F$ no vacía hay igualdad en (1) si y solo si
las ternas cubiertas son las bases de alguna geometría simple de rango tres
sobre $E$ y $\mathcal F$ es un tipo universal para esa geometría.
También hay igualdad para la familia vacía.

## 2. Segunda diferencia de las coloraciones

Para $p,q$ distintos fuera de $S$ y una función $g$ de conjuntos, escriba
$$
 D_{pq}g(S)=g(S\cup\{p,q\})-g(S\cup\{p\})-g(S\cup\{q\})+g(S).
$$
Afirmamos que si $S$ es no vacío,
$$
      D_{pq}b(S)\ \le\
      {\bf 1}\{pqi\text{ está cubierta para todo }i\in S\}.           \tag{2}
$$

Para probarlo, tome las coloraciones sobre $S\cup\{p,q\}$
que conservan los tres colores y elimine las repeticiones.
Agrúpelas por su lista $U$ sobre $S$.
Se conserva cada restricción sobreyectiva que se necesita contar
en cualquiera de los tres subconjuntos menores.

Para cada lista $U$ dibuje las distintas parejas ordenadas $(a,b)$
de colores que se ponen en $p,q$.
Ponga $e$ igual a su cantidad.
No puede haber dos parejas opuestas $(a,b),(b,a)$ con $a\ne b$,
por compatibilidad.
La contribución de $U$ a la segunda diferencia es
$$
        w=e-l-r+{\bf 1}\{U\text{ usa los tres colores}\},
$$
donde $l$ cuenta las primeras coordenadas distintas que completan los tres colores
junto con $U$, y $r$ cuenta las segundas con la misma propiedad.

En todos los casos $w\le1$.
Si $w=1$, para cada color de $U$ hay una pareja con los otros dos colores.

* Si $U$ usa un solo color, hay una única pareja y usa los otros dos.
* Si usa dos, sea $x$ el ausente.
  Toda pareja contiene $x$.
  Con $a$ igual al indicador de que aparece $(x,x)$, se tiene $e\le2+a$
  y $l+r\ge1+a$.
  Alcanzar uno exige las dos parejas de colores distintos, una por cada color presente.
  Puede aparecer además $(x,x)$.
* Si usa tres, sea $t$ la cantidad de parejas diagonales
  y $k$ el número de colores distintos entre todos los extremos de las parejas.
  Las primeras y segundas coordenadas tienen al menos $t$ colores comunes.
  Luego $l+r\ge k+t$ y $e\le t+\binom{k}{2}$.
  Por tanto $w\le1+\binom{k}{2}-k\le1$.
  La igualdad exige $k=3$ y los tres pares de colores distintos.

No puede haber dos listas con $w=1$.
En un punto $i\in S$ donde difieran, ambas permitirían completar $pqi$
con los tres colores, pero en órdenes distintos.
La permutación no idéntica produciría un ciclo dirigido.
Así (2) resulta al sumar las contribuciones.

## 3. Segunda diferencia de la geometría

Para todo conjunto no vacío se tiene
$$
           h(S)=1-|S|+\sum_L \max(|L\cap S|-1,0),
$$
con las rectas del suelo original.
Esto sigue siendo cierto si el conjunto está contenido en una recta.
Al tomar la segunda diferencia en $p,q$, solo importa la recta que los une.
El resultado es uno si esa recta no toca $S$ y cero en otro caso.
Esta cantidad domina el segundo miembro de (2).
Para $S$ vacío se anulan ambas segundas diferencias.

En consecuencia $D_{pq}\Delta(S)\ge0$ siempre.
La ganancia al agregar un punto no disminuye al ampliar el conjunto inicial,
por suma de estas segundas diferencias.
Agregar en el mismo orden los puntos de $A\setminus B$
a $A\cap B$ y a $B$ prueba DSUPX1.
Como el defecto se anula en el vacío y en cada punto, nunca disminuye al agregar.
Así se obtiene también FTUPX1. $\square$

## 4. Promedio sobre los órdenes

Para cualquier orden $p_1,\ldots,p_n$, sea $S_i$ el conjunto anterior a $p_i$.
Se tiene
$$
               \Delta(E)=\sum_{i<j}D_{p_i p_j}\Delta(S_i).
$$
En efecto, para cada $j$ se suman los aumentos sucesivos
de la ganancia de agregar $p_j$ hasta llegar a su posición.
La ganancia inicial es cero.

Por (2), cada sumando es al menos uno si $S_i$ evita
la recta del par y contiene un tercero de una base no cubierta con ese par.
Ponga $m=m_{pq}$, $r=r_{pq}$.
En un orden al azar el primero entre los $m$ puntos de la recta
es $p$ o $q$ con probabilidad $2/m$.
Si además se exige que ninguno de los $r$ terceros aparezca antes,
la probabilidad se reduce a $2/(m+r)$.
La diferencia es la probabilidad del suceso anterior.
Promediar prueba (1).
En la uniforme $m=2$, por lo que cada término es $r/(2+r)\ge r/n$.
Toda base no cubierta se cuenta en tres pares.

## 5. Igualdad

Si se alcanza (1), para cada orden todos los sumandos alcanzan sus cotas.
Cualquier $S$ disjunto del par puede preceder a su primer punto,
así que hay igualdad en (2) para todo $S$ no vacío.

Tome una cuaterna $T$ con $t$ ternas cubiertas.
Para cada pareja $p,q$ en $T$ aplique lo anterior a $S=T\setminus\{p,q\}$.
Una terna cubierta admite una única lista sobreyectiva por compatibilidad.
Las dos ternas que no contienen la pareja contribuyen sus indicadores a $b(T)$.
Las dos que sí la contienen contribuyen uno en total si ambas están cubiertas,
y cero en otro caso, por la igualdad en (2).
De aquí
$$
             b(T)=t-{\bf 1}\{\text{alguna terna cubierta de }T
                                  \text{ contiene }p,q\}.
$$
El indicador debe ser independiente de la pareja.
Por eso $t$ vale cero, tres o cuatro.

Suponga $\mathcal F$ no vacía.
Al menos una terna está cubierta.
Declare recta de cada pareja la formada por ella y todos sus terceros sin cubrir.
Dos ternas no cubiertas con una pareja común obligan
a que las cuatro ternas de su unión estén sin cubrir.
Luego cualesquiera dos puntos de una de las rectas declaradas
determinan esa misma recta.
En efecto, en una terna sin cubrir cualquiera de sus tres parejas
tiene los mismos terceros exteriores sin cubrir, por la propiedad de las cuaternas.
Se pasa de la pareja inicial a cualquiera de la recta cambiando un punto cada vez.
Se obtiene así una geometría simple $N'$ de rango tres con las bases anunciadas.

El tamaño de cada recta de $N'$ es $m_{pq}+r_{pq}$ para cualquier pareja suya.
En una geometría simple la suma $\sum_L(|L|-1)$
se escribe como suma de $2/|L_{pq}|$ sobre todas las parejas.
Por tanto la igualdad en (1) dice $b(E)=h(N')$.
La familia es admisible para $N'$ y
[FTUPX2](FIBRAS_DE_TIPOS.md) da la universalidad.
Recíprocamente, tal universalidad da el cardinal y la igualdad por la misma cuenta.
Con la familia vacía se tiene $m_{pq}+r_{pq}=n$ para toda pareja,
lo que da también igualdad. Esto prueba DSUPX2. $\square$

## 6. Las familias maximales del plano de Fano

La [Proposición 4.2 de Pilas tropicales](../../avances-2026-11-29/general/RESULTADO.md)
ya excluye tipos universales en Fano.
Su control registra que las coloraciones tienen tamaños uno, dos y cuatro.
Aquí determinamos las familias admisibles maximales por inclusión.

**Teorema candidato DSUPX3.**
Identifique el plano de Fano con los siete vectores no nulos de $\mathbb F_2^3$.
Elija una base ordenada cuyos índices sean los colores.
Para cada orden de prioridad de los tres colores,
dé a cada punto el primer color de coordenada no nula en esa base.
Las familias así obtenidas, con las seis prioridades, son exactamente
las 168 familias admisibles maximales.
Cada una deja tres bases sin cubrir y da $13/10$ en el lado derecho de (1).

### Las clases y las banderas

En una coloración admisible, cada producto de tamaños de dos clases es par.
Las parejas de esos colores se agrupan de dos en dos en sus rectas.
La suma de los tres productos es a lo sumo catorce, por las siete rectas.
Con tamaños positivos de suma siete solo queda la posibilidad $1,2,4$.
En efecto, los productos pares exigen un solo tamaño impar
y la alternativa $2,2,3$ da suma dieciséis.

Sean $p$ la clase unitaria y $L$ la recta que forman $p$ y la clase de dos.
Esa recta existe porque desde $p$ los otros dos puntos de cada recta
deben tener el mismo color.
La coloración queda descrita por la bandera $p\in L$
y los colores de $\{p\},L\setminus\{p\},E\setminus L$.

Dos banderas $p\in L$ y $u\in M$ siempre admiten una terna
que usa los tres colores en ambas.
Si coinciden las rectas, se toman dos puntos en ellas
que incluyan a $p,u$ y uno exterior.
Con rectas distintas sea $v$ su intersección.
Si $p=u=v$, tome ese punto y uno más de cada recta.
Si $p,u,v$ son distintos, ellos mismos sirven.
Si $v=p\ne u$, tome $p,u$ y otro punto de $L$.
El caso $v=u\ne p$ es simétrico.
Por compatibilidad se conserva el color de cada punto de esa terna.
Así para cada color las dos clases correspondientes se intersectan.

### Una base con colores fijos

Dos coloraciones distintas de la familia no pueden tener iguales tamaños por color,
pues el grafo no vacío de sus cambios estaría equilibrado y tendría un ciclo.
Hay a lo sumo seis coloraciones.

En una familia no vacía llamemos fijos a los colores que alguna vez
tienen clase unitaria.
El punto de esa clase pertenece a todas las clases del mismo color,
por la intersección anterior.
Con los tres colores fijos queda una terna común.
Con un solo color fijo hay a lo sumo dos coloraciones por el orden de los tamaños.
Entonces sirve una terna común de las dos banderas, o cualquiera de la única bandera.

Con dos colores fijos sean $a,b$ sus puntos y $K$ la recta que los une.
Cuando el tercer color tiene tamaño cuatro, su clase es $E\setminus K$.
Cuando tiene tamaño dos, su clase es disjunta de $K$,
pues está en una recta distinta por uno de $a,b$ y no contiene ese punto.
Hay a lo sumo dos de esas parejas por los tamaños.
Si hay dos se intersectan.
Por tanto siempre se puede elegir un tercer punto exterior a $K$
con el tercer color en toda la familia.

Ordene la terna común por colores.
Es una base porque ninguna recta usa tres colores.
En estas coordenadas cada coloración de la familia da prioridad
a los colores por tamaños decrecientes.
En efecto, la clase unitaria es el último vector de la base según esa prioridad.
La clase de dos consiste en el penúltimo y su suma con el último.
La de cuatro es el complemento de la recta de ambos.

Recíprocamente, las seis prioridades sobre una base ordenada son admisibles.
Las clases tienen la descripción por bandera.
Al cambiar de prioridad, cada flecha va de un color anterior a uno posterior
en el orden de partida, así que no hay ciclo.
Las seis prioridades son distintas y alcanzan el máximo posible.
Se recupera la base ordenada por los puntos de las tres clases unitarias.
Esto da $7\cdot6\cdot4=168$ familias maximales.

### Bases sin cubrir

Ponga como filas de una matriz las coordenadas de una base cualquiera.
Se pueden obtener tres colores distintos si alguna columna tiene una sola unidad.
En efecto, dele prioridad y elimine su fila y columna.
La matriz restante es invertible de tamaño dos
y tiene de nuevo una columna de una sola unidad.
Recíprocamente, el primer color debe aparecer en una sola fila.

Sin una columna así, las tres columnas distintas tienen peso dos o tres.
Las tres de peso dos suman cero.
Se requiere entonces la columna de tres unidades y dos de las de peso dos.
Cada una de esas elecciones da una matriz invertible.
Sus filas son el vector de tres unidades y dos vectores de peso dos,
con las tres posibilidades para la pareja de filas.
Se pierden exactamente esas tres bases.

En las tres parejas del vector de tres unidades con uno de peso dos
se tiene $r_{pq}=2$.
En las tres parejas entre vectores de peso dos se tiene $r_{pq}=1$.
Con $m_{pq}=3$ esto da
$3(2/3-2/5)+3(2/3-2/4)=13/10$ en (1).
Por integridad se recupera el defecto mínimo dos de Fano. $\square$

## 7. Controles

El [programa](defecto_supermodular.py) reutiliza el grafo de
[FTUPX](fibras_de_tipos.py) y las reglas de
[TUPX](tipos_por_restriccion.py).
Verifica ambas segundas diferencias para cada par y cada conjunto disjunto.
También compara la igualdad en (1) con la caracterización del §5.

El [registro](defecto_supermodular.log) incluye 1098 subfamilias
de los tipos uniformes por tres intervalos en tres a seis puntos.
Se prueba la igualdad en 30 de ellas.
En Fano se enumeran todas las familias admisibles maximales
y se cotejan con las 168 obtenidas por prioridades.

Como dato adicional se relaja una recta de Fano.
Se obtienen 1224 familias admisibles maximales, de tamaño seis o siete.
La menor cota en (1) vuelve a ser $13/10$.
Las fracciones del registro usan denominador 420 en ambos sistemas de siete puntos.
Los controles no intervienen en las pruebas.

~~~sh
python3 -B defecto_supermodular.py | diff - defecto_supermodular.log
~~~
