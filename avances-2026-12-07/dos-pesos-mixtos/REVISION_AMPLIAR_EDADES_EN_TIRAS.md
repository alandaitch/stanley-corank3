# Revisión de Ampliar las edades en una tira

30 de diciembre de 2026. Dos lecturas independientes de
[AETE1 y AETE2](AMPLIAR_EDADES_EN_TIRAS.md) por otra instancia
de Codex, sin revisión humana. Sin objeciones pendientes.
La prueba conserva el carácter de candidata.

## Primera vuelta

Preparé el [control propio](revision_ampliar_edades_en_tiras/prueba.py)
con el certificado y el texto, antes de leer el programa y el
registro del autor. Calculé las edades por distancias directas a
las marcas, incluyendo la capa superior y la columna ordinaria
adicional cuando corresponde. Se comprueban retornos, triángulos
internos y disjuntos por los empates, edades máximas y áreas.
Las 24 familias abarcan 210 bandas con 223 922 celdas cambiables.

Usé determinantes por eliminación sobre fracciones exactas.
En cada familia se verificó el rango completo y se encontró
para cada cambio una relación positiva sobre un subconjunto
que lo incluye. Las relaciones se obtuvieron por cofactores,
comprobando todas las coordenadas al final. En consecuencia
cada opuesto está en el cono y éste es todo el espacio indicado.
No se necesita índice uno en estas sublistas.

Revisé la normalización en el ancho de los grandes. Es legítimo
conservar el resto por la protección horizontal de $c$ pasos.
La masa de la sublista excede el ancho $L$ de relleno, de modo
que la suma ponderada de las desigualdades sí anula el precio
por celda. En el paso por múltiplos de $c$, tanto $p=c+1$
como $h=s+2-c$ están dentro de los argumentos ya anulados de
$F$. Al recortar una celda en PLAR, (5), el mayor argumento
que queda es $s+2$. También funciona cuando $s=B$.

## Segunda vuelta

Verifiqué los contactos en el recorte. Las marcas del relleno
izquierdo alto no son alcanzables desde la región de cuentas
altas, y las del derecho tienen suma de coordenadas suficiente.
En cada paso de anulación se tiene $F(s+1)\le0$ en el intervalo
necesario. La desigualdad de la pieza implica el signo opuesto
si $F(s+2)=0$. Si el paso tiene longitud uno ya se cuenta con
el valor nulo en su extremo.

El cambio de orden de TCPC1 conserva la resta de una sola rampa
por capa, pues todos los anchos posteriores al mínimo exceden $c$.
Para el grupo entero las primeras diferencias, en las edades
desde $2c$, tienen diagonal uno. Después de ajustar la cantidad de
marcas solo hacen falta las transferencias. Revisé la protección
de las filas negativas por la marca de la fila $-1$. En la
fila cero la diferencia es $(z^{h-1}-z^c)[d]$ y al restar las
dos elecciones de $h$ se obtiene la transferencia anunciada.
Los rellenos laterales pueden acortar edades al unir las columnas
sin introducir diferencias ajenas en estas transferencias.

Como apoyo, el [registro propio](revision_ampliar_edades_en_tiras/prueba.log)
incluye 510 regiones altas y 153 transferencias hasta $c=18$.
Revisé el programa del autor y reproduje su registro sin
diferencias. El registro de esta revisión se reproduce desde
la carpeta de la nota con Python 3.10 o posterior, con
aserciones activas.

~~~sh
python3 -B revision_ampliar_edades_en_tiras/prueba.py | diff - revision_ampliar_edades_en_tiras/prueba.log
~~~
