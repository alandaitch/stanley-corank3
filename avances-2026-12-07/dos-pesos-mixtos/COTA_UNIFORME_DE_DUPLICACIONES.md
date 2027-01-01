# Una cota independiente de la cantidad de duplicaciones

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Resultado

Use las hipótesis geométricas
de [Duplicaciones anidadas](DUPLICACIONES_ANIDADAS.md), DANX1.
Se reemplazan sus condiciones sobre los pesos enteros positivos por las de este apartado.
Se parte de un uniforme o de una terna $T$.
Cada capa $A_i$ tiene $4s_i$ puntos.
Cada punto de una parte anterior da un emparejamiento perfecto en la capa.
No se requieren condiciones de orden en esos emparejamientos.

En $A_i$ escriba $l_i$ para el menor peso y $D_i$ para la diferencia entre
el mayor y el menor.
Defina
$$
          E_i=\max_{j>i}D_j,\qquad D=E_0 ,
$$
con máximo vacío cero.

**Teorema candidato CUDX1.** El vector $h$ del dual de la expansión
es una O-sucesión pura si
$$
                       l_i\ge5E_i \qquad (1\le i\le d)
$$
y los pesos de $T$ salvo a lo sumo uno alcanzan $5D$.

**Corolario candidato CUDX2.**
Para toda sucesión de duplicaciones de Steiner desde una terna
basta que la razón entre el mayor y el menor peso sea a lo sumo $6/5$.
No se limita el número de duplicaciones.
En efecto, si el menor pesa $C$, toda amplitud es a lo sumo $C/5$.
La condición vale para todas las asignaciones en ese intervalo.
Además, en esta aplicación del teorema se puede liberar por completo
un peso de la terna inicial.

La suma de amplitudes de DANX1 todavía puede convenir, por ejemplo,
cuando solo una capa tiene amplitud no nula.

## 2. Llevar el mismo error de una capa a otra

En cada emparejamiento reste la media de sus masas de pareja.
La media es la misma en toda la capa.
La suma de estos desvíos es cero y su amplitud es a lo sumo $2D_j$ en la capa $A_j$.
En la lista intercalada de DANX1, §3, llame altura a la suma de los desvíos
de todas las parejas ya escritas.
Comparar dos cortes de igual índice equivale a comparar alturas
porque se toma la misma cantidad de parejas de cada capa.

**Equilibrio.**
Para una lista de números de amplitud a lo sumo $K$, suponga
que el nivel inicial y el nivel final, obtenido al sumar todos los números,
están en $[0,K]$.
Podemos ordenar la lista sin salir del intervalo.
En efecto, mientras queden ambos signos, si no cabe un positivo
cabe cualquier negativo, pues la diferencia entre los dos es a lo sumo $K$.
Si queda un solo signo, se llega al nivel final monótonamente.
Los ceros pueden colocarse en cualquier posición.

**Fila ordinaria alta de nivel $i$.**
Se puede conservar la altura en $[0,2E_i]$ para todas las capas exteriores juntas.
Ordene los desvíos de $A_{i+1}$ mediante el equilibrio desde cero.
Después de la primera mitad use la altura alcanzada como nivel inicial
para ordenar los de $A_{i+2}$.
También es su nivel final pues la suma de cada capa es cero.
Proceda por recursión con la misma banda.
La lista de cada capa se intercala en el punto medio de la anterior.
Al regresar se alcanza exactamente el nivel donde se interrumpió la lista anterior.
Para una fila baja invierta toda la lista. La banda es $[-2E_i,0]$.
En la fila alta se puede empezar con una pareja de masa máxima de $A_{i+1}$,
pues su desvío está en la banda y el equilibrio ordena el resto.

**Primera fila de cada parte.**
Esta fila será baja. En la primera unión de dos capas de su lista necesitamos
que el tramo interior por sí solo también sea bajo.
Para explicarlo construya primero la lista alta inversa.

Se puede ordenar la primera capa exterior $A_{i+1}$ con alturas en $[0,2D_{i+1}]$
y con altura en el punto medio entre cero y $D_{i+1}$.
Ordene las $2s_{i+1}$ masas de pareja de menor a mayor.
Agrúpelas de dos en dos consecutivamente.
Tome para la primera mitad la mayor de cada par de masas.
El desvío total de esa mitad es la mitad de la suma de las diferencias
de las masas agrupadas.
Está entre cero y $D_{i+1}$ porque la suma de diferencias no supera la amplitud.
Use el equilibrio para ordenar por separado las dos mitades, conservando la altura
deseada al final de la primera y volviendo a cero al final de la segunda.

En el punto medio **reinicie** el cálculo de altura en cero para las capas restantes
y use allí una fila ordinaria alta de nivel $i+1$.
Al contar también lo acumulado, la altura en todo momento está entre cero y
$\max(2D_{i+1},D_{i+1}+2E_{i+1})\le3E_i$.
Al invertir queda una fila baja con banda $[-3E_i,0]$ que tiene en medio
una fila ordinaria baja, medida desde su propio comienzo.
El nivel $d$ usa siempre la lista vacía.

## 3. Todas las transiciones salvo el último cierre

Siga el orden de inserción y la alternancia de DANX1, §§2–5.
El nivel de $T$ es cero y el nivel de $A_i$ es $i$.
Cada parte empieza con la fila especial del §2.
Las demás son ordinarias, salvo el ajuste del §4 si $T$ es una recta.

En el interior de una parte, entre dos listas exteriores, el corte alto menos
el bajo está entre cero y $5E_i$.
Solo la primera fila puede aportar $3E_i$.
La ventana la paga el punto anterior. Basta $l_i\ge5E_i$
o bien el correspondiente peso de $T$.
El punto exceptuado de $T$ se deja al final.

En la transición de $A_i$ a la parte siguiente, la última fila de $A_i$
es alta ordinaria de nivel $i$.
Al retirar las dos mitades de $A_i$ de la primera fila siguiente
queda precisamente una baja ordinaria de nivel $i$.
En la lectura invertida de DANX1, §5, el adelanto de los cortes
de ese tramo está entre cero y $4E_i$.
Esto es a lo sumo el peso de cada punto de $A_i$,
incluso de la letra trasladada si la hay.
Las comparaciones de los tramos de letras individuales no cambian.
Así se verifican todas las ventanas anteriores al cierre.
Para $T$ uniforme la prueba termina aquí.

## 4. La terna inicial

Use $a,b,c$ en el orden de DANX1, §6, con $a,b\ge5D$.
Escriba $P=E_1$, de modo que $l_1\ge5P$.
Use otra vez las listas exteriores $F,G$ de las dos últimas filas,
con sumas parciales $F_j,G_j$.
Llamemos $p,q$ a la menor y mayor masa de pareja de la capa $A_1$ en $G$.
La elección de orden de las parejas en $F$ se puede fijar conociendo esos
dos números. No se cambia la identidad de ninguno de los tres centros.
En todos los casos $F$ es alta con alturas en $[0,2D]$,
como requiere la transición desde la primera fila de $T$.

**Si $q>b$**, use $F$ alta ordinaria y $G$ baja ordinaria
con una pareja de masa $q$ al final.
Se tiene $0\le F_j-G_j\le4D\le b$.
Se aplica exactamente la rama de herencia de DANX1, §6.

**Si $q\le b$ y $p>2D+4P$**, use $F$ alta ordinaria.
Para $G$ equilibre la capa $A_1$ en banda de anchura $q-p$,
con una pareja máxima al final de la lista baja.
Intercale en el punto medio una baja ordinaria para las restantes capas,
reiniciando su altura en cero.
La altura global de $G$ está entre $-(q-p)-2P$ y cero.
Por tanto
$$
                       0\le F_j-G_j\le2D+q-p+2P\le q .
$$
Rote la última pareja al principio y agregue al final el bloque $a+b$.
Los cortes $q+G_j$ y el total de parejas sirven como en DANX1, §6.

**Si $q\le b$ y $p\le2D+4P$**, se tiene
$$
                 10P\le2l_1\le p\le2D+4P,\qquad P\le D/3.
$$
Para $F$ use la construcción alta con reinicio del §2.
Es válida en la banda de anchura $2D$ porque $D_1+2P\le 5D/3$.
Sea $H$ la masa de su primera mitad de parejas de $A_1$.
Los saltos entre masas de subconjuntos de las parejas de $A_1$ en $G$
son a lo sumo $2D+4P$. En efecto, basta acotar $p$ y $q-p$,
como en la última rama de DANX1, §6.
La masa disponible después de $H$ es al menos $2s_1 l_1\ge4P$.
Así hay un subconjunto que pesa $H+e$ con
$$
                  4P\le e\le 2D+8P\le 14D/3\le b .
$$
Comience con él, use después una baja ordinaria de las capas restantes
y siga con las demás parejas de $A_1$ y el bloque $a+b$.
Los cortes del tramo central usan adelantos entre $e-4P$ y $e$
porque ambas listas centrales se midieron desde cero.
Fuera de ese tramo se aplican las mismas comparaciones de DANX1, §6,
con saltos a lo sumo $q$ en las zonas de $A_1$.
Esto termina la prueba.


## 5. Controles

El [programa](cota_uniforme_de_duplicaciones.py) adapta el de DANX1
y usa la comprobación de series de [Tres rayos](asignar_tres_rayos.py).
Para las alturas utiliza fracciones exactas.
El [registro](cota_uniforme_de_duplicaciones.log) sigue las convenciones de DANX1, §7.
Hubo 234 ensayos y 84 276 sitios.
Se verificaron los emparejamientos, los cortes y las cuentas de sitios.
En 192 ensayos se verificó además la serie por barrido de columnas.
Hubo 81 cierres por herencia, veinte por rotación y uno por subconjunto.
El grupo de 42 ensayos de pesos distintos usa todos los pesos de
$5(m-1)$ a $6(m-1)$ una vez cada uno sobre $m$ puntos, en orden permutado.
En ese grupo se omitió el barrido por la masa total.
Los ensayos son auxiliares y no se necesitan para las pruebas.
