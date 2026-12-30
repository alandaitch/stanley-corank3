# Revisión de bloques de pesos consecutivos

30 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones a BPCX1 y BPCX2 de
[Bloques de pesos consecutivos](BLOQUES_DE_PESOS_CONSECUTIVOS.md)
bajo las hipótesis respectivas.

## Primera lectura

Verifiqué que UPED cubre una multiplicidad igual a uno en
BPCX1 y que la hipótesis de IAL sobre la clase común de las
etiquetas se cumple por separado en cada bloque. El origen
horizontal del bloque suma una constante a las etiquetas, sin
efecto sobre los ajustes. Las operaciones auxiliares en un
sufijo preservan las sumas requeridas y quedan a distancia de
las realizadas antes y después de ellas gracias a las filas
ordinarias de DBCO.

Con el origen del §2, en IFC la suma máxima de coordenadas es
a lo sumo $p+v$ y en IAL es $p+s$. Las diferencias de etiquetas
son múltiplos de $g$ en el bloque que usa protección exterior.
En BPCX1 se puede elegir $t=c-((H-D_0)\bmod h)$, siendo $H$
la altura de la base derecha. El resto es múltiplo de $g$,
por lo que $t\ge c-h+g$. Así $q+t\ge p+c$ en BPCX1. En
BPCX2 el caso de igualdad $q+c=p+c-g$ también protege el
contacto. El ajuste de la columna protectora está compensado
en su bloque, de modo que permite después el siguiente ajuste.

Para BPCX1 revisé que una secuencia que ocupa todo el bloque
permite pedir $D_0$ en cada columna. En el primer bloque se
usa la prioridad de la lista que contiene juntos a todos sus
puntos. En el segundo, las listas previas tenían incrementos
nulos en todo el bloque. Para BPCX2, si se entra en un bloque
con un descenso no se entra en una pareja interior, porque
el incremento precedente es a lo sumo el ancho del bloque
al que se llega. La compensación por una pareja cuando faltan
columnas libres utiliza que $c/g$ es impar, consecuencia de que
dos consecutivos son coprimos con él. El residuo final que se
lleva al siguiente bloque está en la clase requerida.

## Control y segunda lectura

Adapté [mi programa de DBCO](revision_bloques_de_pesos_consecutivos/prueba.py)
y obtuve [el registro](revision_bloques_de_pesos_consecutivos/prueba.log)
antes de consultar los de la autora. Construí los tableros de
principio a fin, calculando edades por filas y comprobando las
segundas diferencias del histograma. En 63 tableros de BPCX1 se
usaron 430 ajustes con $t<c$. En cuatro de BPCX2 hasta cuatro
bloques se exigieron 24 igualdades de frontera y 12 ajustes en
parejas interiores sin columnas libres. Se verificaron en total
20 096 101 celdas. En las pruebas de contacto también se usaron
particiones abstractas de varias parejas con base cero.

Releí las dos demostraciones, revisé el argumento final de áreas
por bloque, cotejé las operaciones de los dos programas y reproduje
el registro de la autora. Para reproducir el control propio con
Python 3.12 y aserciones activas desde el directorio de la nota
se usa el comando siguiente.

~~~sh
python3 -B revision_bloques_de_pesos_consecutivos/prueba.py | diff - revision_bloques_de_pesos_consecutivos/prueba.log
~~~
