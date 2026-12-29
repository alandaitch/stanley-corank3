# Dos hexágonos y un límite del redondeo de sitios

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Un sitio entero es una terna positiva de suma $n$. Al restar uno a cada entrada
se obtienen los exponentes de un maximal. Para sitios semienteros de suma $n$
pedimos que sus dobles certifiquen el problema con todos los pesos duplicados.
Esto equivale a la identidad de numeradores con potencias semienteras,
como en [Lo que determina un solo eje](DESCENSO_POR_FRACCIONES.md).

En [Dos semienteros](DOS_SEMIENTEROS.md) se pudo redondear cada sitio hacia
un vecino. Aquí vecino significa un sitio entero de suma $n$ a distancia
estrictamente menor que uno en la norma del máximo. Se permite elegir por
separado para cada sitio, incluso cuando hay empates de altura.

**Teorema candidato a mano.** Para cada entero $k\ge0$ sean
$$
 n=7k+8,\qquad q=\binom{k+2}{2},\qquad T=\binom{n-1}{2}-4q.
$$
Existe una matroide simple de rango tres en $n$ puntos, con todos los pesos uno,
y un certificado semientero de $T$ sitios para el vector $h$ de su dual,
con las siguientes propiedades.

1. En toda biyección entre estos sitios y los de cualquier certificado entero
   para los mismos pesos, al menos $q$ sitios se mueven distancia al menos uno.
2. Hay un certificado entero y una biyección que mueve exactamente $q$ sitios
   distancia uno y todos los demás distancia a lo sumo un medio.

En particular, la cantidad mínima de movimientos de distancia al menos uno
puede crecer cuadráticamente. El cociente $q/T$ tiende a $1/45$.
La construcción también prueba la existencia del certificado entero en toda la familia.

## 2. El caso de ocho puntos

En el triángulo de ternas positivas de suma ocho fijamos seis sitios enteros
$$
 (1,1,6), (1,2,5), (1,5,2), (1,6,1), (3,1,4), (4,2,2).
$$
Tomamos en este orden los diez vértices
$$
\begin{array}{ccccc}
 v_1=(1,3,4)&v_2=(1,4,3)&v_3=(2,4,2)&v_4=(3,3,2)&v_5=(4,3,1)\\
 v_6=(5,2,1)&v_7=(5,1,2)&v_8=(4,1,3)&v_9=(3,2,3)&v_{10}=(2,2,4).
\end{array}
$$
Usamos los puntos medios de las diez aristas del ciclo y el de la cuerda $v_4v_9$.
La cuerda divide el ciclo en dos hexágonos. Cada arista cambia una coordenada
en uno, otra en menos uno y deja la restante fija. Por tanto los únicos vecinos
de cada punto medio son sus dos extremos. Los once sitios semienteros disponen
de solo diez destinos distintos. Al menos uno de ellos deberá salir de sus dos
opciones. Es la obstrucción de la condición de Hall en este conjunto de sitios.

Para reparar el defecto, enviamos cada punto medio del ciclo al vértice siguiente
en el recorrido. Enviamos el de la cuerda, $(3,5/2,5/2)$, al sitio $(2,3,3)$.
Este último traslado tiene distancia uno. Los diecisiete sitios resultantes son
distintos. Faltan en el triángulo completo exactamente
$$
 (2,1,5),\ (2,5,1),\ (3,4,1),\ (6,1,1).
$$
Todo monomio de grado cuatro tiene tres productos de grado cinco y la lista
omitida no contiene ningún trío de ese tipo. En efecto, la única pareja a
distancia uno está formada por los dos términos centrales y falta en la lista
el tercer producto correspondiente. Así el polinomio del ideal reparado es
$$
 B(t)=1+3t+6t^2+10t^3+15t^4+17t^5.
$$

Para el certificado inicial duplicamos las coordenadas de los diecisiete sitios.
La tabla da, en cada altura positiva $z$, las longitudes de las columnas
desde la abscisa positiva uno. En la columna $x$ se toma el máximo de las
segundas coordenadas entre los sitios duplicados de primera coordenada al
menos $x$ y tercera al menos $z$. Se omiten ceros finales.

| $z$ | Longitudes |
|---|---|
| 1, 2 | 12, 12, 8, 7, 7, 6, 6, 5, 5, 3 |
| 3 | 10, 10, 8, 7, 7, 6, 6, 4, 3, 3 |
| 4 | 10, 10, 8, 7, 7, 5, 4, 4, 2 |
| 5 | 8, 8, 8, 5, 5, 5, 3, 2, 2 |
| 6 | 7, 7, 5, 4, 4, 3, 3 |
| 7 | 7, 7, 5, 4, 4, 2 |
| 8 | 5, 5, 5, 2, 2, 2 |
| 9, 10 | 4, 4 |
| 11, 12 | 2, 2 |

Cada longitud $l$ aporta $t^{x+z-2}(1+\dots+t^{l-1})$. La suma da
$$
 (1,3,6,10,15,21,28,36,45,55,62,66,51,17)
$$
en orden de grados desde cero, precisamente los coeficientes de $(1+t)^3 B(t^2)$.

## 3. Sustituciones en un triángulo mayor

Trabajaremos con coordenadas positivas también para los divisores.
Para el triángulo entero completo de suma $n$, los divisores forman el conjunto
de ternas positivas $w$ con $|w|=\sum_i w_i\le n$.
Para cada terna $\alpha$ de enteros no negativos de suma $k$ tomamos $a=7\alpha$.
Definimos la región
$$
 R_a=\{w:\ |w|\le n,\quad w_i\ge a_i+1\text{ para }i=1,2,3\}.
$$
Al restar $a$ se obtiene el conjunto de divisores del triángulo completo de ocho.
Hay $q$ regiones. Para dos traslaciones distintas $a,a'$ se cumple
$|a\vee a'|\ge n-8+7=n-1$, con máximo coordenada a coordenada.
En particular, una terna que perteneciera a ambas regiones tendría suma al menos $n+2$.

Dejamos todos los sitios enteros de suma $n$ fuera de estas regiones.
Dentro de cada una sustituimos los 21 sitios originales por la lista trasladada
de 17 sitios del §2, bien en su versión semientera o bien en la reparada.

**Exterior.** Toda terna positiva $w$ exterior con $|w|<n$ puede aumentar
una coordenada y seguir fuera. En efecto, una región puede contener a lo sumo
uno de los tres sucesores, pues el mínimo de dos es $w$. Si dos sucesores
entraran en regiones distintas, su máximo tendría suma al menos $n+2$,
cuando vale $|w|+2\le n+1$. Por iteración, toda terna exterior sigue cubierta.

**Interior.** Un divisor de $R_a$ solo puede estar cubierto por un sitio de
esa región, porque toda coordenada del sitio es al menos la del divisor.
En la versión entera reparada, al restar $a$ la pérdida es exactamente
$4t^5$ en coordenadas locales por el §2. Por tanto en cada región la pérdida
es $4t^{n-3}$ en coordenadas globales.

**Duplicación.** Para comprobar la lista semientera multiplicamos todos los
sitios por dos. La dilatación del conjunto completo de divisores se obtiene
sustituyendo cada terna positiva $w$ por las ocho de coordenadas $2w_i-1,2w_i$.
Para la comparación con los puntos medios tomamos como ambiente común
las ternas positivas $w'$ con $|\lceil w'/2\rceil|\le n+1$, usando techos
coordenada a coordenada. Todo sitio duplicado y todo divisor suyo pertenecen
a ese ambiente, pues un sitio tiene cero o dos coordenadas semienteras no enteras.
Dentro del ambiente la región asociada a $a$ se define por $w'_i\ge2a_i+1$.
Las regiones todavía son disjuntas, pues en una intersección la suma de los
techos sería al menos $n+2$.

En el exterior de todas las regiones, si $|\lceil w'/2\rceil|\le n$, la cobertura
se mantiene por el argumento anterior aplicado a $\lceil w'/2\rceil$.
Si esa suma vale $n+1$, un sitio duplicado que cubriera $w'$ tendría que tener
los mismos techos que $w'$ en las tres coordenadas. Solo un punto medio
duplicado podría hacerlo y la igualdad de techos fuerza también $w'_i\ge2a_i+1$ para todo $i$, lo cual es imposible
en el exterior. Así los dos conjuntos de divisores coinciden fuera de las regiones.

Dentro de cada región, un divisor cubierto solo puede proceder de un sitio
duplicado de la misma región. Restamos $2a$ y aplicamos la tabla del §2.
Aquí comparamos las series, pues algunos divisores del nuevo conjunto tienen
suma de techos $n+1$ y no pertenecían al anterior. La pérdida neta en la serie es
$$
 4t^{2|a|+10}(1+t)^3=4t^{2(n-3)}(1+t)^3.
$$
En particular en ambas versiones los sitios tienen exactamente la serie requerida
por la sustitución, y el cálculo usa divisores sin repeticiones.

Dentro de cada una de las $q$ regiones los once puntos medios siguen teniendo
solo diez vecinos posibles, incluso si se consideran todos los sitios enteros
de suma $n$. Estos once sitios son distintos en regiones diferentes.
La obstrucción da por tanto al menos $q$ traslados de distancia al menos uno.
La reparación simultánea del §2 alcanza el mínimo.

## 4. Realización por matroides

Sean $m=2k+2$ y tres conjuntos disjuntos de $m$ puntos cada uno,
rotulados por los residuos módulo $m$. Se puede porque $3m\le n$.
Tomamos $4q$ ternas distintas de la forma $(i,j,i+j\bmod m)$, una entrada
de cada conjunto. Hay suficientes porque $m^2\ge4q$.
Dos de ellas comparten a lo sumo un punto. Las declaramos rectas de tres puntos
y completamos todas las parejas restantes con rectas de dos.
Resulta una matroide simple de rango tres. En efecto, las bases son las ternas
que no figuran en la lista. Tras retirar un punto de una base, a lo sumo un
candidato nuevo completa una terna prohibida con la pareja restante.
Con dos o más opciones se puede intercambiar y con una sola opción se obtiene
la otra base. Cada pareja se extiende, y las rectas son las prescritas.

En el numerador de rectas del dual hasta grado $n-3$ solo intervienen el
término uno y $-4q t^{n-3}$. Así
$$
 H(t)=\sum_{i=0}^{n-3}\binom{i+2}{2}t^i-4q t^{n-3}.
$$
Al duplicar los pesos el numerador sustituye $t$ por $t^2$, por lo que la serie
se convierte en $(1+t)^3H(t^2)$. Son las dos series del §3 y ambas tienen
coeficiente final $T$. Esto demuestra el teorema. $\square$

## 5. Control

El [programa](control_dos_hexagonos.py) reproduce la tabla local, los vecinos,
la corrección y la serie por divisores para $0\le k\le6$.
El [registro](dos_hexagonos.log) es auxiliar. Se encontró la configuración de
ocho puntos buscando dos hexágonos con una arista común y exigiendo que el
numerador de los sitios duplicados se anulara en todo grado impar. La prueba
del resultado para todo $k$ usa únicamente los cálculos expuestos.
