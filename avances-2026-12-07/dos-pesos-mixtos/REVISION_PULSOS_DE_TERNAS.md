# Revisión de Pulsos de ternas con dos alturas disponibles

30 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones a
[Pulsos de ternas](PULSOS_DE_TERNAS.md), PTNA1.
La afirmación se refiere al ancho entero de la tira y no resuelve
un contacto lateral con otras piezas.

## 1. Períodos y funcionales

Los triángulos de radio dos internos y disjuntos fuerzan la
ausencia de marcas en las dos primeras filas, de modo que al
llegar a la fila superior de un bloque es al menos tan rápido
terminar allí como subir a otro bloque. En la entrada y la
salida de un período, los saltos de tres y cuatro pueden
cubrir toda distancia desde seis, suficiente para coordinar las
primeras y últimas marcas. El borde de edad tres se usa para
$b\ge4$. Si $b=3$ no se necesita período alguno.

En las listas del §3 la pareja de reinicios en cada signo
desplaza una copia de $R_3$ por tres posiciones, desde el
desplazamiento $3h-3$ al $3h$ en el caso positivo e inversamente
en el negativo. Sumando se obtienen los histogramas (2).
La igualdad de valores para todos esos desplazamientos
demuestra (3). Para $l$ de resto uno, el otro período tiene
valor $3W_{l-1}-(M-1)W_3=(l-M)W_3$. Es no positivo y su factor
$l-M$ es negativo, lo cual obliga a $W_3=0$.

## 2. Piezas y retículo

El control del §3 de esta revisión recalcula las diez piezas.
En la de ancho nueve del §5 de PTNA1, el rectángulo de ancho
cuatro y alto $J-1$ con esquina inferior izquierda en $(6,4)$
tendría máximos de multiplicidades $1,2,3,4$. La primera cambia
a edad cero por la marca de esa esquina.
El resto tiene edad a lo sumo seis y por ello no afecta los tres
índices desde $J-2\ge7$. En la inducción, las tres evaluaciones
de las bandas consecutivas son $A,U,-A+2U+w_J$. La pieza larga
de índice $J$ da $-U$ y la de índice $J-1$ da $-A$ tras anular
$U$. Los inicios en seis y siete usan las piezas pequeñas.
Esto cubre todos los índices. Por compacidad se extraen
finitos cambios que generan el espacio real como cono.

Las coordenadas cero y tres determinan los cambios enteros de
área cero hasta cuatro con ambos empates, sin condiciones
de divisibilidad. El máximo común divisor de los menores es uno.
Subiendo a cinco se dispone de los cambios dieciséis y tres,
coprimos. En cada índice mayor la última terna sola da uno en
ese índice, sin interferencia en las anteriores cuyos bordes
derechos tienen edad a lo sumo dos. Los cambios de igual altura
se completan por las mismas bandas para obtener múltiplos de
$l+b$. Dar el opuesto de cada generador en el monoide requiere
solo quitar denominadores en la solución racional del cono y
agregar las copias faltantes.

## 3. Control independiente

Antes de leer el programa de la nota escribí y ejecuté el
[control](revision_pulsos_de_ternas/prueba.py).
Calcula las distancias directamente a las marcas dominantes
en los rectángulos y mediante diferencias en el círculo en los
períodos. Comprueba los diez renglones del certificado completados
a ancho quince, las coordenadas de todos los cambios, los menores,
216 ejemplos de piezas largas, 2852 pulsos de ambos signos y
42 períodos de pérdida con $M=l+4$.

El [registro](revision_pulsos_de_ternas/prueba.log) se reproduce
con Python 3.12 y aserciones activas.

~~~sh
python3 -B revision_pulsos_de_ternas/prueba.py | diff - revision_pulsos_de_ternas/prueba.log
~~~

En la segunda lectura consulté el programa de la nota y reproduje
su registro sin diferencias.
