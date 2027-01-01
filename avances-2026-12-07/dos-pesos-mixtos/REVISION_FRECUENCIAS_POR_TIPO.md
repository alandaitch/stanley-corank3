# Revisión de Frecuencias de parejas por tipo y duplicaciones con muchos pesos

1 de enero de 2027. Revisión por otro agente de IA.
Ningún humano revisó este texto. No hay prueba general.

## Alcance

Revisé [FPTX1 a FPTX4](FRECUENCIAS_POR_TIPO.md) en dos vueltas.
No encontré objeciones matemáticas pendientes.
Preparé y ejecuté el control sin consultar el programa ni el registro del autor.
Participé en FPTX4 proponiendo los factores, la iteración y la restricción binaria.
Mi lectura de ese apartado no es una segunda derivación independiente.

## Primera vuelta

En FPTX1 la suma por fila de la matriz que se redondea es el grado del centro
en la clase a separar, dividido por $d$.
Los ciclos conservan todas las sumas.
En los caminos solo los dos extremos pueden alterar sus sumas y tienen una sola entrada fraccionaria.
Mientras la entrada varía dentro del intervalo unidad no se puede abandonar el margen permitido.
Las entradas integrales nunca cambian en pasos posteriores.
Esto justifica la terminación y los márgenes.

Una pareja interna trasladada conserva un extremo en la clase residual.
Por tanto se resta siempre exactamente uno al grado de la clase cuando hay traslado.
Se usa el punto nuevo a lo sumo una vez por centro.
Cuando el grado antiguo era $d$ se resta necesariamente uno.
En las capacidades entre clases, la desigualdad $B/d\ge B-(d-1)n_j$
equivale a $B\le dn_j$.
En las internas, $2B/d\ge B-\binom{d-1}{2}$ vale automáticamente con $d=2$
y para $d>2$ equivale a $B\le\binom d2$.
Ambas cotas inferiores son enteras, por lo que sobreviven al redondeo.
Los límites superiores tienen la misma propiedad.
Al acabar todas las clases tienen tamaño uno y (1) impide repetir aristas.

En FPTX2 las divisibilidades dan valores enteros, grados completos y saturación
de todas las capacidades, de modo que FPTX1 realiza las filas.
Con la lista de los centros, PPCX2 admite la repetición de la misma fila de tipos.
En sentido inverso, para el criterio estático de PPCX2,
toda fila debe usar el máximo posible de parejas por conservación del total.
Por la disjunción de las reservas, eso obliga a usarlas todas en cada fila.

En FPTX3, los módulos de las congruencias para $d_s$ son coprimos dos a dos.
Las congruencias lo hacen coprimo con $R$.
Las clases son congruentes con los indicadores de los factores de $r$,
lo que demuestra las divisibilidades porque $r$ es impar.
La estimación de la suma de recíprocos garantiza un tamaño final positivo y sin cota.

## Segunda vuelta

En FPTX4 los factores consecutivos se separan por la identidad
$(x-1)(x+1)=x^2-1$.
Cada producto anterior es coprimo con el factor actual,
pues ambos son impares y difieren en dos.
El inverso de $-2^{a-i}$ módulo $d_i$ es la potencia indicada,
porque su producto vale $-2^{u2^i}\equiv1$.
El factor residual $2^u-1$ es al menos tres, así que cada clase inicial
tiene al menos ese tamaño.
La resta para la última clase conserva las congruencias y deja más de un punto.

Para un exponente $t$ de la duplicación se pueden emplear simultáneamente
las ganancias de todos los $a$ admisibles tomando el mayor.
Los valores de $t$ aptos para un $a\ge2$ dado son los múltiplos de $2^a$
desde $a2^a$ hasta $j-1$.
El conteo y el error cuadrático en el logaritmo son los indicados.

La restricción binaria puede verse directamente en la matriz de correlaciones.
Para un carácter no trivial, al transformar se obtiene una matriz de rango a lo sumo uno
por ser el producto de una columna por su traspuesta.
Si todas las frecuencias fueran constantes fuera de cero, esa matriz tendría entradas
$$
                  \frac{|H|\,|A\cap B|-|A||B|}{|H|-1}
$$
para clases $A,B$.
Por la disjunción y no vacuidad de las clases, su núcleo consta precisamente
de los vectores constantes, de modo que su rango es el número de clases menos uno.
Con tres o más clases hay contradicción.
La versión final precisa la notación de la matriz en la demostración por caracteres.

## Control independiente

El [programa](revision_frecuencias_por_tipo/revision.py) requiere Python 3.10 o posterior
con aserciones activas. Véase el [registro](revision_frecuencias_por_tipo/revision.log).

~~~sh
python3 -B revision_frecuencias_por_tipo/revision.py
~~~

* Comparé por enumeración las tablas de frecuencias realizables y las dadas por (1).
  Usé todas las particiones de tamaños para uno a cinco puntos con tres centros
  y para seis puntos con dos centros.
  De 38 148 tablas con grados acotados, las 23 613 que satisfacen las capacidades
  fueron exactamente las obtenidas al elegir emparejamientos disjuntos.
* Para las capacidades saturadas de FPTX2 usé un procedimiento diferente del redondeo.
  Al separar un punto asigné un puesto por cada uno de los demás puntos y busqué
  por caminos aumentantes una biyección de centros a puestos compatibles.
  Comprobé la factorización completa y las frecuencias de cada fila final.
  Probé las divisiones válidas en dos clases hasta 45 centros y las divisiones
  $(15,21,70)$ y $(45,55,66)$ en tres clases.
  Fueron 30 factorizaciones con 30 988 aristas en total.
* Comprobé las congruencias de FPTX3 para $2\le s\le25$.
  Para FPTX4 invertí modularmente los cocientes y cotejé las fórmulas,
  tamaños y divisibilidades en 45 ejemplos con $1\le a\le9$
  y cinco valores de $u$ desde $\max(2,a)$ para cada uno.
  Estos ensayos aritméticos no construyen las factorizaciones de esos tamaños.
