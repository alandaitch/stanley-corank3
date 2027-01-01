# Revisión de Pesos exteriores menores que cinco

30 de diciembre de 2026. Dos lecturas de [PMQC1](PESOS_MENORES_QUE_CINCO.md)
por otra instancia de Codex, sin revisión humana. Sin objeciones
pendientes. La conclusión mantiene el carácter de prueba candidata.

## Primera vuelta

El [programa propio](revision_pesos_menores_que_cinco/prueba.py)
se escribió antes de leer el control original y su registro. Usa
distancias directas, añadiendo marcas externas ordinarias encima y
a la derecha, y copias verticales en los cilindros. Comprueba las
106 piezas, 28 365 celdas en total. Se verifican los retornos de
fila en los casos no cilíndricos. La separación usada en el tramo
tiene sus triángulos internos pues la salida hacia la fila siguiente
o la columna contigua cuesta al menos $t$.

Se usaron determinantes por eliminación sobre fracciones. En cada
uno de los quince grupos hay rango completo y cada cambio participa
en alguna relación de coeficientes estrictamente positivos sobre
un subconjunto de los cambios. Por tanto queda en el cono el
opuesto de cada uno y el cono es todo el espacio de cambios reales.
Los índices de los grupos en el retículo de suma cero son uno para
$g=0$. No hace falta imponerlo para $g>0$. Se comprobaron las
2 594 listas reducidas, de las que 116 requieren la segunda opción.

En el primer arranque con $W=10$ queda un vecino ordinario de
ancho suficiente. En particular si se eligió un cuatro, el máximo
de al menos ocho no pudo quedar en esa sublista. En el segundo,
PLAR, §2, con altura mayor entre $5d,5f$ implica que el valor
ajustado de $[5]^2$ es cero. Se puede reorganizar el orden en cada
ensayo, porque variar las columnas en una cantidad acotada de
contactos horizontales no cambia el límite por copia. La valoración
común se anula por la desigualdad de RMEX, §4, pues la masa de
esos índices supera al ancho izquierdo de relleno.

## Segunda vuelta

Revisé también los recortes y la continuación en las edades altas.
La contribución adicional de grado a lo sumo $a+3$ no altera
la valoración por los empates. En particular, para $a=4$ el punto
$(1,5)$ alcanza $(4,9)$ en siete pasos. Para $a=3$, PTNA con
altura inicial tres da la anulación hasta $b+1$. El rectángulo
y la pieza larga imponen signos opuestos al coeficiente en
$b+2$, usando la relación $2x+y=0$. Para $a=4$ basta CACR2 y
la última edad de $R_b$. En las alturas bajas el argumento
con PET2 permite repetir pulsos del mismo signo. El paso al
retículo usa la primera colección y un ancho contiguo siete,
suficiente por $a+3\le7$. El cambio de altura en el extremo
derecho tiene diagonal uno en cada índice que falta.

El [registro propio](revision_pesos_menores_que_cinco/prueba.log)
incluye como control auxiliar los dos recortes, en pilas de tres
copias, para $8\le b\le200$. Se recorrieron 1 944 282 celdas
mediante mínimos de sumas de coordenadas. Reproduje también el
registro del autor y revisé su programa sin discrepancias.
Desde la carpeta de la nota, con Python 3.10 o posterior y
aserciones activas, se reproduce el registro de revisión así.

~~~sh
python3 -B revision_pesos_menores_que_cinco/prueba.py | diff - revision_pesos_menores_que_cinco/prueba.log
~~~
