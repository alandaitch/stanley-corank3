# Revisión de Dos parejas en un extremo

1 de enero de 2027. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas. Ningún humano revisó este texto.

Revisé [Dos parejas en un extremo](DOS_PAREJAS_EN_UN_EXTREMO.md),
DPUEX1 y DPUEX2. La versión definitiva resultó favorable en dos vueltas.
Ambos controles propios se completaron antes de consultar el programa
y el registro del autor.

## Primera lectura y cambios

En DPUEX1, las posiciones iniciales se pueden elegir una vez armado el orden
de la H especial. El orden de inserción de los puntos ya da las parejas reales
de esa fila. La diferencia de aportes medios del interior en §5 está acotada
por $a$ porque $k\le p$ y $n-2\le p$. Los errores de los intervalos desplazados
pagan los dos signos de la diferencia de contribuciones de $Q$.
El argumento incluye $n=2$, el tramo vacío de la primera L y los dos
casos de extremos tratados por separado.

En DPUEX2 la palabra de la fila cero y los tramos sobrantes de $T$
necesitan atención. Por ejemplo, para $n=8$ y pesos $10,\ldots,10,11$,
una primera pareja real con el peso 11 después de cinco letras de 10
puede dejar el corte viejo 60 en la zona prohibida $(50,61)$ si se
usa al principio el orden de pesos indicado. La versión definitiva induce
la fila cero desde la primera y pide la entrada para cualquier orden.
En las transiciones posteriores la pareja mínima y la mayor libre controlan
la zona exacta de cada extremo. La intersección de los dos conjuntos de
compañeras posibles está garantizada por la suma de sus cardinales.
Cuando hay cola común se la puede retirar en la lectura inversa.
Las letras adicionales del bloque extremo se sitúan más allá de la pareja
en la lectura elegida y no perjudican su comparación.

En §9, $1.1(2m+14)\le3m+13$ desde $m=3$. Para los menores se usa
la elección por cardinalidad y se pierde a lo sumo $7\eta$.
La condición de masa al formar el conjunto activo da dos errores en
$[0,b]$ cuya diferencia tiene valor absoluto a lo sumo $b$.
En la comparación H a L se suman además hasta cuatro pesos por la
variación de $J$. Las dos cotas numéricas de ese paso dan los extremos
$2.3a$ y $24.9a$ en el peor caso.
Para $d=14$ la segunda fila tiene trece libres y todas van al principio,
sin diferencia con §8. En el otro sentido de la igualdad, para $d=5$
el error de un prefijo de la sublista se obtiene restando la interpolación
de los errores de sus extremos. Así también concuerdan §§10 y 11.

## Programas independientes

Para DPUEX1 usé [este control](revision_dos_parejas_en_un_extremo/revision.py)
con su [registro](revision_dos_parejas_en_un_extremo/revision.log).
En 480 geometrías de base uniforme o colineal, con emparejamientos por suma
modular, se probaron 8220 filas, 515 065 ventanas y 54 970 zonas.
En 2082 de esas zonas hizo falta leer desde la derecha para usar la
longitud suficiente $a$. La zona exacta sí está libre en cada lectura.
Se verificaron también 288 192 comparaciones interiores.

Para DPUEX2 el [otro control](revision_dos_parejas_en_un_extremo/variable.py)
y su [registro](revision_dos_parejas_en_un_extremo/variable.log)
usan 144 geometrías con $2\le n\le80$, $M=25a$, variaciones de los dos
intervalos y último peso de $Q$ igual a uno o a diez mil.
Se probaron 6064 filas, 341 319 ventanas y 61 334 zonas.
Aparecieron 224 colas comunes no vacías y 10 956 letras adicionales.

Ambos programas comparan los numeradores calculados por las listas de cortes
y los obtenidos por las rectas de la geometría, en todas las instancias.

## Segunda lectura

La versión definitiva conserva los argumentos corregidos de entrada
y de extremos y distingue correctamente las sucesiones auxiliares de
las geometrías. Los totales del §12 son los del registro del autor.
Su barrido de cajas complementa la comprobación propia por secciones.
No quedaron objeciones.
