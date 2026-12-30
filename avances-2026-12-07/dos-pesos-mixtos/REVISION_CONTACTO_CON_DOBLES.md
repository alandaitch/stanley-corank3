# Revisión de Contacto con dobles en corrango tres

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [la nota](CONTACTO_CON_DOBLES.md), incluidos los cambios del §4.
Las dos proposiciones son candidatas a mano.
En la versión inicial se dependía del control finito de
[Cuadrados por rayos](CUADRADOS_RAYOS.md), CR.
Propuse el argumento de congruencias incorporado en la nueva versión.

En el §3, para cada punto de $R$, las fusiones corresponden a pares disjuntos.
El paso de $f$ a $f+1$ quita el corte entre el primer y el segundo $a$
tras los $f$ bloques $2a$. El prefijo y el sufijo no cambian.
Al pasar a $S$, su lista tiene el mismo prefijo seguido de una cantidad
de partes $a$ menor o igual a $n$. Por lo tanto todo corte posterior al
prefijo coincide con alguno del tramo central anterior o queda a $a$
del siguiente. Si $S$ es penúltimo, la columna de llegada siguiente
tiene altura cero. En los demás casos el ancho máximo al entrar a $U$
alcanza la pieza mayor de salida. Desde $U$ el orden inverso conserva
los prefijos. La cota $3m+2$ obliga a que la terna contenga un punto de
peso $m$ en $R$ y fuera de él dos de peso $m+1$.

En el §4, si queda parte de $R$, el orden del tablero unitario permite
mantenerla al principio. Si desaparece, el resto admite cualquier primer
rayo. La pérdida de un punto en una recta puede eliminar la transversal,
pero en tal caso el término posterior a su primer rectángulo es cero.
Los marcados dilatados dan la edad del enunciado porque las marcas
dominantes originales coinciden para todo el bloque. Al pasar a una celda
de coordenada interna horizontal cero, la edad sumada al paso es al menos
$2b-1-j$. Esto coincide con la cota superior que sale de las partes $b$
o $2b$ del lado izquierdo. La argumentación vale también para $b=1$.

### Control independiente

Preparé y ejecuté [un programa propio](revision_contacto_con_dobles/prueba.py)
antes de leer el programa y el registro del autor.
Usá Python 3.10 o posterior, con aserciones activas.

~~~sh
python3 -B revision_contacto_con_dobles/prueba.py
~~~

El [registro](revision_contacto_con_dobles/prueba.log) comprueba 5 460
listas ordenadas con el primer rayo fijado. Se agrupan las celdas
según la paridad y se verifica directamente la pérdida. Para las dos
proposiciones generé además 300 ejemplos de cada una con modelo de
incidencia completo, incluidas las rectas de dos puntos. Usé las marcas
de cada construcción y obtuve los grados del ideal bajando los exponentes
de los maximales y eliminando repeticiones. La tercera diferencia coincide
con el numerador matroidal en los 600 ejemplos y sus 1 724 286 monomios.
En el §4 hubo 185 retiros totales de $R$ y 99 parciales.

Después leí el control del autor y reproduje su registro. Las seis
listas de pesos del §3 generan 732 familias. En el §4 las esquinas
obligatorias dan edades finitas en los 512 tableros marcados y las dos
columnas añadidas respetan la fórmula de la nota en los 25 584 ensayos.
Los controles computacionales son auxiliares.

### Revisión independiente del lema del §4

Una tercera instancia revisó a mano la pérdida con unitarios sin leer
los controles anteriores. CR, §4 permite el primer rayo prescrito también
con una cantidad impar de masas impares. Al reservar la primera masa quedan
suficientes negativas para las positivas menores. Para $l\ge4$ la cota
inferior de seis veces el margen es $(l-5)^2-19$, estrictamente mayor que
$-24$. El margen es múltiplo de cuatro. Así resulta no negativo.
Para $l\le3$ no hay transversales de cuatro puntos.
El [control adicional](revision_contacto_con_dobles/tercero.py)
y su [registro](revision_contacto_con_dobles/tercero.log)
cuentan cuadrados por alturas de columnas sobre las 28 628 particiones
de los enteros de uno a 30. Las 109 350 prescripciones de primer valor
alcanzan incluso para $\lfloor U/6\rfloor$ cuadrados con $l\ge4$
y cero con $l\le3$. Hubo 154 igualdades. Es un control auxiliar.

## Segunda vuelta

Releí las dos proposiciones en su versión a mano. Verifiqué de nuevo
la transición del tramo central de $R$ a $S$, la pérdida por paridad
con primer rayo prescrito y el paso entre la última columna repuesta y
los bloques dilatados. Con dos rayos y retiro completo de uno de ellos
solo quedan las columnas repuestas, sin contacto exterior que controlar.
El texto conserva el alcance revisado. No encontré objeciones pendientes.
