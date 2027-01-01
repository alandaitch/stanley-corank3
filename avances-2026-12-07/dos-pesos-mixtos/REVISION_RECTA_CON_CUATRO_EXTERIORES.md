# Revisión de cambios de marcas de una recta

1 de enero de 2027. Segunda comprobación por otro agente de Codex (OpenAI).
No es revisión humana. Dictamen favorable a R4EX1–2 de
[Recta con cuatro exteriores](RECTA_CON_CUATRO_EXTERIORES.md).

## 1. Tipos iniciales

En la primera lectura comprobé la conexión local de ORDBX1 para la tabla
completa. Para la extensión a tablas parciales se puede conservar ese argumento.
En una base de dos exteriores $i<j$ y una letra de la recta de índice $s$,
la letra va primera si $s<\theta_{ij}$ y última si $s>\theta_{ij}$.
En caso de igualdad falta la base correspondiente.
Con tres exteriores $i<j<h$ las parejas $ij,ih,jh$ tienen umbrales
no decrecientes. Las que dan letra última son un prefijo,
conectado por $ij$ a la base de los tres exteriores si no es vacío.
Las de letra primera son un sufijo que se conecta por $jh$.
Con dos exteriores, las dos bases que usan ambos puntos de la recta
son adyacentes y cada otra base se conecta a ellas directamente
o mediante su pareja que usa los mismos dos exteriores.
Con un solo exterior o cuatro, la conexión se obtiene por el camino
que intercambia vecinos en los índices ordenados.

Verifiqué también la prueba por cortes en la última versión.
La elección de los umbrales admite igualdad entre parejas comparables
distintas solamente en un semientero no entero.
Para contar las opciones de (2) se puede fijar la longitud $b=j-i$
del tramo medio de exteriores. Al sumar sobre $i=0,\ldots,m-b$
queda $n+1$ más una unidad por cada pareja sin marca de esa diagonal,
por la diferencia entre techo y piso.
Se descartan dos extremos por diagonal.
El argumento de compatibilidad es válido, pues para llegar de uno a tres
se requiere que ambos índices de corte bajen estrictamente.
Si el corte de la recta subiese, (2) impediría esa bajada.
Todas las transversales evitan tanto la recta como las ternas marcadas.
El cardinal coincide con el requerido, también si hay un único exterior.

## 2. Cambios de marcas

Al comparar soportes generadores, las únicas diferencias son las ternas
que cambian entre generadoras y dependientes. Los cuatro o más puntos
con al menos uno exterior siempre generan.
La cancelación de la pareja $13$ y la extracción de $X^K$
dejan exactamente el polinomio $D$ del texto.
Para comprobar la identidad con $d$ libre usé
$A=X^a$, $B=X^b$ y $E=X^d$.
Tras dividir por $F_b$ y agrupar se obtiene
$$
 A\big((A-1)E(B-1)+(E-B)(AE-1)-(E-1)(AE-B)\big)=0.
$$
La igualdad vale por separado para cada grupo.

Las seis parejas de los cuatro exteriores quedan repartidas en tres
emparejamientos perfectos distintos con marcas $2,3,5$.
Junto con la terna colineal de esas marcas se obtiene Fano.
Una familia universal se restringiría a Fano, contradiciendo TPLNX1.
Esto no afecta el uso del tipo inicial para los pesos fijados.

En la familia del §3, para un grupo de índice $g$,
una pareja que cruza su frontera tiene marca a lo sumo
$(6g+4)+(6g-2)-2=12g$ si el otro extremo está antes,
o al menos $(6g+1)+(6g+7)-2=12g+6$ si está después.
No se repiten marcas incidentes por los cambios locales.
Las cinco marcas de cada grupo son disjuntas de las de los demás.
Con $a<b<a+b<d<K$ las cuatro masas exteriores están por debajo de $K$
y las cinco de la recta son distintas entre sí.

## 3. Control independiente

Preparé el [programa](revision_recta_con_cuatro_exteriores/revision.py)
y su [registro](revision_recta_con_cuatro_exteriores/revision.log)
antes de consultar el código del autor.
Se reproduce con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B revision_recta_con_cuatro_exteriores/revision.py | diff - revision_recta_con_cuatro_exteriores/revision.log
~~~

Recorrí 31 tablas completas pequeñas y 158 parciales con al menos una
omisión. Agregué las tablas completas del §3 con uno, dos y tres grupos.
Para 95 978 grafos locales comprobé conexión y para 2674 coloraciones
verifiqué las transversales, la cobertura de las bases y la compatibilidad.
Para las tablas pequeñas se cotejó la serie de la unión mediante barrido
con la obtenida por las masas de puntos y rectas.

Expandí los 96 sumandos formales con signo de la diferencia de productos
en las cuatro variables de pesos. Se anularon todos los coeficientes.
En los tres tamaños del §3 verifiqué las seis restricciones de Fano
y contrasté en total quince veces el numerador de la unión de cajas
con los de las dos geometrías, incluyendo empates y pesos todos distintos.
En la segunda vuelta reproduje el registro del autor.
