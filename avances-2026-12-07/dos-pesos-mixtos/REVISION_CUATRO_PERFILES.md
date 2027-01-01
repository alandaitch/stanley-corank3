# Revisión de Cuatro unitarios por perfiles de rectas

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

Hice dos lecturas de [la nota](CUATRO_PERFILES.md). Preparé el
[control independiente](revision_cuatro_perfiles/prueba.cpp) a partir de los
criterios y de la tabla, antes de consultar los programas originales. Después
comparé los programas, repetí las dos verificaciones y añadí al registro un
desglose de los perfiles resueltos para cada $T$ por separado. No encontré brecha.

## Hipótesis y cotas

Las referencias de los casos iniciales dejan precisamente los dos tipos del §2.
En particular el tipo 1 con $n=4$ no aparece porque una terna ya tendría menos
de seis exteriores. En el tipo 0 cada doble de las compartidas se cuenta a lo
sumo dos veces y cada repetición consume una de las tres parejas de compartidas
opuestas. En el tipo 1 incluso la recta de la terna corta las otras tres en
unitarios. Estos hechos dan las dos cotas de $X$. La privada larga no se cruza en
dobles con ninguna compartida incidente, lo que da ambas cotas de su tamaño.

La suma de capacidades es $4n-2X-b_0=V+H$. La paridad de $H$ es la de $q$,
así que $o-q$ tiene la de $V$, y cada capacidad impar obliga a un impar privado.
La cuenta de las parejas y la hipótesis sobre la diferencia de $h$ dan las demás
restricciones sobre $T$. Las permutaciones posteriores conservan las longitudes
que cuentan para la condición de separación entre vértice y lado opuesto.

## Cuarto inserto y colocación

Las masas $f_4-f_3$ valen $b-e+d-f$ o $d-f$. La copia de una parte tres
en las dos últimas listas ocupa dos entradas reales del perfil. Al refinar la
tercera y las diferencias, las paridades de las partes distintas de la reserva
cuentan exactamente $p_3+q_3+w$ unos en la cuarta. Sumando las primeras filas
se recupera $U$. Al sustituir doses por unos, la única dependencia entre listas
se da al cambiar la tercera. En ese momento la cuarta ya tiene subdividido todo
salvo la reserva. En orden inverso se retienen primero los doses de la tercera
y luego los de la cuarta, lo que da
$E'=\min(E,(P-\lfloor l_3/2\rfloor)_+)$. Mi control usa esta fórmula.

El ahorro $S$ se obtiene restando los costes antes y después de quitar el
cuarto centro. Un tres privado de la cuarta pasa de coste tres a coste dos,
y los doses desaparecen. La paridad descontada es válida porque el coste de
todas las libres originales es par. En la prueba uniforme el ahorro de la
reserva y de las compartidas es independiente de $T$. La construcción de las
escaleras y la identidad de series admiten la reserva también en el tipo 1.

Comprobé las cuatro condiciones suficientes contra los argumentos de CI, CT y
CC, incluidos los casos de igualdad del presupuesto. En la última condición
con $d\le2$, si la única activa fuera la 2, su privada se coloca en el vértice
3 y todas las libres en el lado 3. El bloque que puede desplazarse tiene
tamaño $a\le1$ en la cara 2 y se conserva en la cara 1. La separación estricta
se sigue de la cota sobre la suma de dos tamaños. El bloque de tamaño dos en
el vértice 1 no da cono y puede conservarse. Con dos activas se desplazan a lo
sumo los bloques de tamaños $a,b$ en una cara cada uno. Sin activas, el único
caso que requiere cota inferior adicional para $n$ es la suma de anchos $n$
con todos los anchos uno. Se consumen al menos $3n$ parejas, de modo que $n\ge7$.
La distancia entre los dos puntos aislados de CI es dos en la regla y ambos
quedan separados estrictamente de la arista porque $n-5\ge2$.

## Reproducción

Desde la carpeta revision_cuatro_perfiles, con las aserciones activas,
compilar y ejecutar

~~~sh
c++ -std=c++17 -O3 prueba.cpp -o prueba
./prueba ../cuatro_perfiles.txt | diff - prueba.log
~~~

El [registro](revision_cuatro_perfiles/prueba.log) reproduce las dos filas del
§4. De 23 145 926 perfiles, 293 del tipo 0 y 224 del tipo 1 requieren el
barrido individual. Se resuelven respectivamente 263 y 187 de esos perfiles
para todos los $T$. Quedan 37 y 52 pares de perfil y $T$, que dan 42 y 67
posibilidades al incorporar las libres.

Calculé cada serie residual por tres sumas parciales del numerador truncado,
con una resta por recta de masa $w$ en grado $2n+4-w$. Para verificar la tabla
tomé, para cada pareja fija de exponentes, el máximo exponente permitido en
la tercera coordenada entre las cajas de los maximales. Conté por grados las
columnas así obtenidas. El conjunto de vectores requeridos coincide con el de
la tabla y coinciden los 1758 coeficientes de sus 107 vectores. El control
original también reprodujo su registro.
