# Cuatro unitarios por perfiles de rectas

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

**Teorema candidato asistido por cómputo.** Sea $N$ de rango tres sin lazos.
Las clases paralelas son cuatro unitarios y $n$ dobles. Sea $h$ el vector de
independencia del dual, de rango $r=2n+1$. Con $h_i=0$ para $i<0$ basta
$$
                         h_{r-2}\ge h_{r-3}
$$
para que $h$ sea una O-sucesión pura.

Usamos [Cuatro unitarios sin terna](CUATRO_UNITARIOS_INSERTOS.md), abreviado CI,
[Cuatro unitarios con terna](CUATRO_UNITARIOS_TERNA.md), abreviado CT, y
[Conos en tres caras](CONOS_EN_TRES_CARAS.md), abreviado CC.
Los cuatro colineales están cubiertos por [Dos cadenas](CADENAS_DE_CENTROS_COLINEALES.md).
Si alguna recta deja a lo sumo cinco puntos de la simplificación fuera, aplicamos
[el resultado de cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores).
Si los dobles no tienen rango tres basta también esa reducción, tomando una
recta que los contenga. Para $n\ge32$ sirven CI y CT.

Queda $4\le n\le31$, con al menos seis exteriores en toda recta y cuatro
unitarios no todos colineales. En efecto, cualquier pareja pertenece a una recta,
por lo que debe haber al menos ocho puntos. Damos una comprobación con parámetros
necesarios que incluye perfiles posiblemente no realizables.

## 2. Perfiles

Llamamos tamaño al número de dobles de una recta. El tipo 0 no tiene terna
de unitarios y el tipo 1 tiene exactamente una terna. Llamamos compartidas
a las rectas con al menos dos unitarios. En el tipo 0 usamos sus seis tamaños
en orden creciente. En el tipo 1 usamos el tamaño $b$ de la recta de tres
unitarios y los tres tamaños de las parejas restantes en orden creciente.
Se admiten ceros. Escriba $X$ para la suma de **todos** los tamaños compartidos,
incluido $b$ en el tipo 1. Ponemos $b_0=b$ en ese tipo y $b_0=0$ en el tipo 0.

Las privadas tienen un solo unitario. El perfil contiene, además de los tamaños
compartidos y el tipo, la lista decreciente en sentido amplio de los tamaños
$k\ge3$ de privadas largas. Su suma es $H$ y la cantidad de impares es $q$.
Conserve $T,P$ de CI para las cantidades de privadas de tamaños uno y dos.
Las libres no contienen unitarios.

Se imponen las siguientes restricciones.

1. Por el mínimo de seis exteriores, las rectas con $j$ unitarios tienen tamaño
   a lo sumo $n-2-j$. Dos tamaños de rectas distintas suman a lo sumo $n+1$
   por intersección. Para los tamaños compartidos y privados largos se exige
   esta última cota aun si son iguales.
2. Para el tipo 0 se tiene $X\le n+3$. Las únicas intersecciones en dobles
   entre compartidas son las de parejas opuestas. Hay a lo sumo tres.
   Cada privada larga tiene tamaño a lo sumo $n$ menos los tres menores
   tamaños compartidos sumados, por las tres compartidas de su centro.
   En el tipo 1 los cuatro grupos compartidos son disjuntos, así $X\le n$.
   Una privada comparte centro con al menos una de esas rectas y corta cada
   otra en a lo sumo un doble. Luego $k\le n+3-X$.
3. Definimos las tres cantidades
$$
\begin{aligned}
 V &=4n-2X-b_0-H,\\
 C &=2n-\sum_{\rm compartidas}(2t+j-4)_+
                -\sum_{\rm privadas\ largas}(2k-3),\\
 Q &=\binom n2-\sum_{\rm compartidas}\binom t2
                -\sum_{\rm privadas\ largas}\binom k2 ,
\end{aligned}
$$
   donde $t$ es el tamaño compartido y $j$ la cantidad de unitarios de esa recta.
   Las tres son no negativas. Se tiene $2P+T=V$ por los cuatro haces.
   Por las diferencias de CI y CT se cumple
   $P+2\sum_{\rm libres}(k-2)\le C$. Por las parejas de dobles queda $P\le Q$.

Distribuimos las compartidas entre las parejas, conservando fija la terna si existe.
En el tipo 0 usamos los nombres de CI,
$t_{12}=a,t_{13}=b,t_{23}=d,t_{14}=e,t_{24}=f,t_{34}=c$.
En el tipo 1 la terna es $134$, y $t_{12}=a,t_{23}=d,t_{24}=f$.
La capacidad $f_i$ de una fila es $n$ menos la suma de tamaños de las compartidas
incidentes en el unitario $i$, cada una contada una vez. Solo nos sirven
asignaciones de capacidades no negativas.

Sea $o$ el mínimo número de capacidades impares entre **todas** estas asignaciones.
Si no hay asignación, el perfil es imposible. En la original cada capacidad
impar recibe una privada impar, luego $T+q\ge o$. Definimos
$$
          T_0=\max\{V-2\min(C,Q,\lfloor V/2\rfloor),\ o-q\}.
$$
Ambos números en el máximo tienen la paridad de $V$, pues las cuatro capacidades
suman $V+H$. Se descarta $T_0>V$. Todo $T$ posible está entre $T_0$ y $V$ y tiene
esa paridad.

## 3. Certificación de un perfil

Buscamos una asignación de compartidas como en el §2, ahora con $d\ge f$ y,
en el tipo 0, $b\ge e$. Usamos CI, §3 y CT, §2. Repartimos las privadas largas
en las tres primeras filas. Se permite alternativamente reservar dos de tamaño
tres, una en la tercera y otra en la cuarta fila, con la segunda como subdivisión
trivial de la primera. Escribimos $z=1$ si se usa esta reserva y $z=0$ si no.
Las tres primeras filas tienen que respetar sus capacidades. La cuarta admite
la reserva porque $f_4\ge f_3$.

Sean $l_i$ los espacios restantes en las tres primeras filas y $p_i=l_i\bmod2$.
En cada una ponemos $\lfloor l_i/2\rfloor$ doses y $p_i$ unos.
Subdividimos cada parte de la tercera lista privada, excepto la reserva,
en doses y a lo sumo un uno. Lo mismo hacemos con $d-f$ y, en el tipo 0,
con $b-e$. Estas subdivisiones y la reserva dan la cuarta lista de masa $f_4$.
Sea $w$ la suma de las paridades de las diferencias usadas, y $q_3$ la cantidad de
privadas largas impares en la tercera sin contar la reserva. El total de unos
y el número de doses en la cuarta lista son respectivamente
$$
 U=p_1+p_2+2p_3+q_3+w,\qquad
 E=(f_4-3z-p_3-q_3-w)/2 .
$$
Si $U\le T$ bastan $(T-U)/2$ sustituciones de doses por pares de unos.
Las hacemos primero en las dos primeras filas, luego en la cuarta y al final
en la tercera. Cuando se divide un dos en la tercera, la cuarta conserva la
subdivisión porque ya no tiene doses y el tres reservado se mantiene intacto.
Se puede llegar hasta $V$ unos. Quedan en la cuarta
$$
 E'=\max(0,E-\max(0,(T-U)/2-\lfloor l_1/2\rfloor-\lfloor l_2/2\rfloor)).
$$

Para las tres caras usamos las privadas de las tres primeras listas y, además,
$e,f,c$ en las caras $1,2,3$ en el tipo 0, o $f$ en la cara 2 en el tipo 1.
Las compartidas son $a,b,d$ en los vértices $3,2,1$ respectivamente.
Las libres largas incluyen la privada larga de la cuarta lista si la hay.
Sea $A_i$ el número de privadas largas en la cara $i$ después de esos cambios.
Definimos
$$
 S_0=z+\begin{cases}
 [e\ge2]+[f\ge2]+[c\ge2]&\text{tipo 0},\\
 [b>0]+[f\ge2]&\text{tipo 1}.
 \end{cases}
$$
El presupuesto $B$ de las tres caras de CC satisface $B\le2n-S$, donde
$$
 S=S_0+E'+((C-P)\bmod2).
$$
En efecto, el ahorro de las compartidas es el de CI, §6 y CT, §4.
Pasar la privada reservada de tamaño tres a libre ahorra una unidad.
Cada dos de la cuarta ahorra otra. La holgura de la desigualdad de cortes
original es al menos la paridad de $C-P$.

### Pruebas suficientes de colocación

Pedimos al menos una de las siguientes condiciones. En todas se preservan
los extremos de la cara 3 para el cuarto inserto.

- $S\ge3$, o $A_1,A_2,A_3$ son todos positivos.
- $\max(a,b,d)\ge3$ y, además, $S\ge1$ o a lo sumo una cara es activa.
- $A_3=0$ y $S\ge1$.
- $A_3=0$, $A_1,A_2\le1$ y $a,b\le1$.

Las dos primeras condiciones son los casos generales de CI, §6.
Para la tercera sirve CC, §§5–6. Los traslados de un bloque prescrito solo
ocurren en una cara activa. Para la cuarta, con $d\ge3$ se usa la colocación
de CI con el compartido largo en el vértice 1 y a lo sumo una privada larga
en cada otra cara. Con $d\le2$ se usa el final de CT, §4, que deja fijo el
bloque del vértice 1. Cuando no hay activas, el caso extremo de todos los
anchos uno y suma $n$ exige $3n\le\binom n2$ por parejas y por tanto $n\ge7$.
Esto justifica también ese caso de la construcción para los tamaños pequeños.
Las pruebas de colocación solo usan las capacidades, el presupuesto y las
intersecciones de dos rectas largas. Las últimas sobreviven a toda permutación
de los tamaños por conservar la lista de rectas largas del núcleo.

La identidad de series y las inclusiones de CI, §3 y CT, §2 se aplican a la
distribución obtenida. En el tipo 1 también admitimos el tres reservado.
La fórmula de CT permite cualquier subdivisión de una parte de la tercera
fila y el término de una privada es independiente de la fila. El cono del
tres de la cuarta está entre los libres, sin imponer condición a la cara 3.
Por tanto una asignación aceptada da el ideal puro buscado.

## 4. Verificación finita

El [programa principal](control_cuatro_perfiles.py) compila el
[recorrido en C++17](control_cuatro_perfiles.cpp) en un directorio temporal.
Para reproducir el [registro](cuatro_perfiles.log) basta ejecutar
`python3 -B control_cuatro_perfiles.py` con las aserciones activas y un compilador
`c++` que admita C++17. Los dos programas y la [tabla](cuatro_perfiles.txt)
deben estar en la misma carpeta.

Por cada tipo y valor de $n$ recorremos todas las listas de compartidas del §2.
En el tipo 1 el programa usa seis entradas, con dos ceros auxiliares después de
$b$. En la cuenta de la serie solo aportan masas dos que no intervienen.
Recorremos las privadas largas agregando al final de la lista otra entrada $k$
mientras queden capacidades para $H$, coste y parejas, con las cotas de tamaño
del §2. Se ensaya también cada lista antes de prolongarla.

Para cada perfil se prueba el §3 con $T_0$ y **solo** $S_0$ en lugar de $S$.
Si sirve, la misma colocación vale para todo $T$ admisible, pues podemos
seguir sustituyendo doses por unos y se mantiene $S\ge S_0$.
En los demás perfiles se recorre cada $T$ desde $T_0$ hasta $V$ de dos en dos,
usando el valor completo de $S$. Se prueban las permutaciones de los tamaños
permitidas, las dos opciones de reserva cuando hay dos treses y todas las
asignaciones de privadas largas a las tres primeras filas que caben, hasta
encontrar una que sirve.

| Tipo | Perfiles | Sirve uniformemente | Sirve para cada $T$ por separado | Pares de perfil y $T$ pendientes | Con libres |
|---|---:|---:|---:|---:|---:|
| 0 | 10 921 533 | 10 921 240 | 263 | 37 | 42 |
| 1 | 12 224 393 | 12 224 169 | 187 | 52 | 67 |

En las dos columnas finales se cuentan datos de distinta clase que en las tres
primeras. Para los 89 pares pendientes se agregan todas las listas de tamaños
libres $k\ge3$ con $k\le n-2$, $2\sum(k-2)\le C-P$ y
$\sum\binom k2\le Q-P$. Se mantiene la cota de intersección para las dos
mayores longitudes. Quedan 109 posibilidades. Las $Q-P-\sum\binom k2$
parejas de dobles no consumidas dan libres de tamaño dos.

Conocemos así la masa $w_L$ de cada recta. Los puntos pesan a lo sumo dos,
por lo que la serie hasta el grado final viene dada por
$$
 h_i=\binom{i+2}{2}-\sum_L\binom{(i-2n-2+w_L)_+}{2}
                  \quad(0\le i\le 2n+1).
$$
Hay 107 vectores distintos. En cada renglón de la tabla figuran el vector,
una barra vertical y las parejas de exponentes $x,y$ de los maximales.
El tercer exponente es $2n+1-x-y$. El programa comprueba no negatividad,
distinción y cada cantidad por grado al dividir sucesivamente por una variable
y eliminar las repeticiones. Los 1758 coeficientes coinciden y todo vector
pendiente aparece en la tabla.

Para encontrar los datos de la tabla se ensayaron cambios de un maximal por
otro del mismo grado, usando como coste la suma ponderada de las diferencias
absolutas de las cantidades por grado. La verificación solo usa los maximales
indicados y las fórmulas anteriores. No depende del éxito de una búsqueda
aleatoria. Esto completa la demostración. $\square$
