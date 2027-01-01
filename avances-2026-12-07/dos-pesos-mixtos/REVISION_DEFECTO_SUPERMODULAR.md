# Revisión de Supermodularidad del defecto de una familia compatible

1 de enero de 2027. Revisión por otro agente de IA.
Ningún humano revisó este texto. No hay prueba general.

## Dictamen

Revisé [DSUPX1 a DSUPX3](DEFECTO_SUPERMODULAR.md) en dos vueltas.
No encontré objeciones matemáticas pendientes.
Completé el control propio antes de consultar el registro del autor.

## Primera vuelta

En §2 el agrupamiento conserva exactamente las proyecciones
que usan tres colores sobre cada subconjunto de interés.
Para una lista de un color solo hay una pareja ordenada posible
entre las dos orientaciones, y el peso de la lista es uno.
Para dos colores, a lo sumo hay dos parejas de extremos distintos,
cada una con el ausente y un color presente.
Si aparece la diagonal del ausente se cuentan las dos proyecciones,
y en otro caso se cuenta al menos una.
Por ello el peso es a lo sumo uno y la igualdad requiere ambas parejas.
Pedí aclarar que en el primer caso puede estar también la diagonal.
Para tres colores, los valores posibles de
$1+\binom{k}{2}-k$ con $1\le k\le3$ son cero, cero y uno.
La igualdad exige las tres parejas de extremos distintos.
Dos listas distintas de peso uno permitirían dos permutaciones distintas
en una misma terna cubierta. La descomposición en ciclos de una permutación
no idéntica contradice la compatibilidad, como se afirma.

Comprobé la segunda diferencia de $h$ por la recta de $p,q$.
La segunda diferencia del término $\max(0,|L\cap S|-1)$ es uno
si $S$ no toca la recta y cero en los demás casos.
En el vacío se requiere y se usa la convención de rango menor que tres.
La suma sobre un orden del suelo telescopa para cada segundo índice.
Cada pareja recibe su sumando en la posición del primero de sus puntos.
El primer punto entre los de su recta es uno de los dos distinguidos
con probabilidad $2/m$. Añadir al sorteo los $r$ terceros sin cubrir
da la probabilidad $2/(m+r)$ del suceso que hay que restar.

## Segunda vuelta

El texto precisa el caso de las parejas de color ausente.
La igualdad del promedio fuerza igualdad término a término para cada conjunto disjunto.
En una cuaterna, $t=1$ o $2$ dejaría alguna pareja sin terna cubierta
y otra en una terna cubierta. Esto contradice que el indicador del §5 sea constante.
Así una terna no cubierta puede compartir pareja con otra no cubierta
solo si su unión entera carece de ternas cubiertas.
Esta es precisamente la clausura que hace consistentes las rectas de $N'$.
La caracterización por [FTUPX2](FIBRAS_DE_TIPOS.md) es aplicable
porque ahora se conoce el número de coloraciones y todas sus restricciones son admisibles.

En DSUPX3 comprobé que las únicas opciones positivas de suma siete
con un solo impar son $1,2,4$ y $2,2,3$ salvo permutaciones.
El recuento de pares excluye la segunda.
La terna común de dos banderas conserva sus tres colores por compatibilidad.
Con dos puntos de color fijo, una clase de tamaño dos del tercer color
no puede tocar su recta, pues está en otra recta por el punto de clase unitaria.
En las dos asignaciones posibles de tamaño dos las clases se intersectan.
Por tanto existe una terna común también en este caso.
Las seis prioridades en una base ordenada agotan las asignaciones de tamaños,
y se recupera la base ordenada leyendo las tres clases de tamaño uno.
Finalmente, las tres columnas de peso dos son dependientes,
mientras que sustituir cualquiera por la columna de peso tres
da una matriz invertible. Se obtienen tres bases sin cubrir
y los seis valores no nulos de $r_{pq}$ indicados en §6.

## Control independiente

El [programa](revision_defecto_supermodular/revision_v2.py) requiere
Python 3.10 o posterior con aserciones activas.
Véase el [registro](revision_defecto_supermodular/revision_v2.log).

~~~sh
python3 -B revision_defecto_supermodular/revision_v2.py
~~~

* Probé 205 940 segundas diferencias y 469 familias,
  con 137 igualdades y 332 desigualdades estrictas.
  En cada caso comparé la igualdad con la existencia de las rectas por pares
  y la saturación en todas las restricciones, además del criterio local de §2.
* La muestra incluye todas las familias no vacías sobre la geometría uniforme
  de tres y cuatro puntos hasta renombrar colores, y ensayos hasta ocho puntos.
* En Fano enumeré por separado las familias maximales con los colores rotulados.
  Hubo 126 vértices y 168 cliques maximales.
  Para todas comprobé tamaño seis, tres bases no cubiertas,
  valores positivos de $r_{pq}$ iguales a $1,1,1,2,2,2$
  y cota $13/10$. No se usaron los datos de la relajación para el control.
