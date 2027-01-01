# Revisión de Mínimos de uno a tres para centros de peso cuatro

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [MUTR1](MINIMOS_DE_UNO_A_TRES.md) y su
[certificado](piezas_minimos_de_uno_a_tres.txt), usando en
la segunda alternativa del §3 el enunciado de
[CACR1](CILINDROS_DE_ANCHO_CORTO.md). La deducción de
MUTR1 se sostiene como candidata asistida por cómputo.

Se pueden elegir seis índices manteniendo las dos ternas y el
mínimo porque éste es uno de los tres no divisibles por cuatro.
Cada una de las alternativas del barrido persiste al restituir
los múltiplos de cuatro retirados. Para la segunda se mantiene
$K\ge21$ y son aplicables las hipótesis de CACR1. Para la primera,
al rotar los rectángulos ordinarios en el tramo elegido se conserva
el histograma sobre alturas comunes. Si el ancho elegido es ocho
quedan pesos suficientes para dar una columna protectora de
ancho cinco o más. Si es al menos doce, el último intervalo de
ancho cuatro a la izquierda de los períodos está protegido por
la separación $t$.

En el uso de RMEX, §4, el relleno de ancho $L$ entre $t$ y
$t+3$ es posible por la división en anchos cortos del §1.
Se tiene estrictamente $L<W$ incluso para $W=8$.
Así se logra la anulación de la valoración común por celda.
Al retomar el mínimo $a$, el relleno de la izquierda conserva
los empates hasta $t-1$ inclusive, pues las primeras marcas
exteriores distan horizontalmente cuatro o más, y sus edades
siguen dentro del intervalo donde ya se probó la anulación.

### Control independiente

Escribí y ejecuté [mi programa](revision_minimos_de_uno_a_tres/prueba.py)
antes de consultar el control y registro del autor.
Calculé las edades minimizando la suma de coordenadas sobre
todas las marcas alcanzables en cada celda. Apilé tres copias
de cada período entre dos bandas ordinarias y verifiqué
la coincidencia fila a fila, además de las edades en las dos
bandas y los empates. El control abarca las 2 336 celdas
de los períodos básicos.

Para cada uno de los dos grupos de seis vectores se obtiene
máximo común divisor uno de los determinantes y ambos signos
para cada par independiente, con 20 y 19 ternas no nulas
respectivamente. El rango completo y el criterio de signos
descartan un soporte no trivial del cono en las tres coordenadas
libres. La coordenada final se despeja por la condición de
área sin denominadores.

Verifiqué las 815 listas y obtuve la partición en 782 y 33.
Además apilé tres recortes de ancho once para cada entero
entre 7 y 240, con 1 092 663 celdas. Se comprobaron las
edades en el rectángulo alto salvo la marca aislada, los
límites en el resto y la igualdad de coeficientes por encima
de cinco. El [registro](revision_minimos_de_uno_a_tres/prueba.log)
se reproduce desde la carpeta de la nota con Python 3.10 o
posterior y aserciones activas.

~~~sh
python3 -B revision_minimos_de_uno_a_tres/prueba.py piezas_minimos_de_uno_a_tres.txt
~~~

## Segunda vuelta

Revisé las estimaciones de ancho para PET2, RPC2 y PTNA1.
En particular la aplicación a las ternas deja a la izquierda
al menos tres columnas de relleno y el número de ternas es
mayor que cuatro. En el recorte, la suma de coordenadas de
la primera marca superior alcanzable desde la abscisa siete
coincide con la de la esquina $(11,H)$. Para las edades
altas, quitar la celda $(7,4)$ elimina el término de grado
$b+3$. La diferencia con $2R_b-[3][b]$ queda dentro de
$E_{3,5}$ por los empates de separación tres. Esto da la
desigualdad faltante para el valor de $[3][b]$.

En el retículo, la columna protectora de ancho cinco conserva
las edades de los períodos y cabe junto con el relleno.
En las comparaciones para cada edad $j\ge a+3$ el rectángulo
derecho tiene una sola celda de edad $j$. Las demás partes del
relleno no afectan a las edades mayores que $a+2$. La eliminación
de las coordenadas altas procede así con entradas enteras.
Las sustituciones pueden mantenerse a distancia suficiente de
los extremos para el paso de grupo a monoide y para TOCX3.

Reproduje el registro del autor, incluidos los 194 recortes
dobles auxiliares. No encontré objeciones pendientes.
