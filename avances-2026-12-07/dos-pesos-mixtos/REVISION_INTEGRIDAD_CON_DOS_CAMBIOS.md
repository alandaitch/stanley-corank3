# Revisión de Integridad con dos cambios de destino

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

Hice dos lecturas de [la nota](INTEGRIDAD_CON_DOS_CAMBIOS.md). Escribí el
[control independiente](revision_integridad_con_dos_cambios/prueba.py) antes
de consultar el programa del autor. No encontré brecha.

## Dependencia y repetición

Con el rango de la nota, Una altura adicional permite descartar la columna
exterior nula en la discusión del denominador dos. Si la hubiera, se
despejaría con coeficiente uno en la forma de $a_z$. En caso de partición
la masa previa $B$ vale la de $L$ y el camino de $L$ es vacío. Hay una
sola dependencia de las $m+1$ etiquetas porque sus formas recuperan todas
las coordenadas de los pesos. El uso de las sumas de fila es válido por
Haces, §2, también con rango completo. Para cada fila hasta $i$ las dos
entradas correspondientes a las partes del peso suman cero y ambas son no
negativas. Un paso repetido de $i$ contradice esta anulación. En el caso
2 cualquiera de los dos órdenes de signos obliga a esa repetición.

## Clase cero

En el caso 3 cada cambio de una recta por $z$ hacia un exterior tiene que
aprovechar la única recta por $z,x$. El destino es distinto de $x$. La única
repetición admisible es la de $j$, así que queda determinada la orientación
de la dependencia. Las entradas en $z$ de los residuos cuentan los cambios
en ambos sentidos y fuerzan un solo camino de cada signo. El negativo tiene
$j$ y carece de $i$ en la fuente, por lo que esta es una duración.

Al sumar los productos de las coordenadas $i,k$ desde el destino hasta la
fuente, la diferencia con la cuenta de incidencias es
$-N_+(k)+N_-(k)+\rho_k$. En una etiqueta anterior a $i$ esto obliga a que
el positivo no pueda tenerla como destino. En una intermedia, la no
negatividad de la entrada $N_-(k)+\rho_k$ ya implica $U_{kj}\le1$. Por
otro lado de los $f_x-1$ destinos $x$ solo $f_x-K$ pueden venir de rectas.
Las duraciones restantes atraviesan el índice intermedio y obligan a
$U_{kj}\ge K-1$. Al ser consecutivas las partes queda un destino posterior
al segundo paso, cuya columna de $U$ en la fila $j$ debe valer a la vez
a lo sumo uno y al menos dos. La contradicción concluye el caso.

Propuse y revisé la mejora del §1. En una columna de mínimo exterior
$c_x<0$, Una altura adicional, §4 exige una recta por $z,x$ con al menos
$K-2$ exteriores. Las $K-1$ anclas necesitan cada una otro exterior en su
recta por $x$ para compensar ese coeficiente. Estos exteriores adicionales
son distintos y la suma da $r\ge 2K-3$. Así basta $r\le 2K-4$.

## Pruebas locales

Desde revision_integridad_con_dos_cambios se reproduce el
[registro](revision_integridad_con_dos_cambios/prueba.log) con
~~~sh
python3 -B prueba.py | diff - prueba.log
~~~
En el caso 2 se verificaron los ocho patrones de signos e incidencias.
En el caso 3 enumeré palabras de pasos sobre las tres etiquetas de interés
y calculé las entradas de $U$ desde sus sufijos. Comprobé la cuenta de
productos en 33 pares de palabras con signo y 38 palabras neutras, además
de las restricciones para índices anteriores, intermedios y destinos
posteriores. Repetí el programa del autor y coincidió el registro.
Son controles locales de una prueba a mano.
