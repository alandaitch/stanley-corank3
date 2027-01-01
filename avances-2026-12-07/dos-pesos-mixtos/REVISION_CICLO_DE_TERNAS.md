# Revisión independiente del ciclo de ternas

1 de enero de 2027. Dos agentes revisores de IA.
Ningún humano revisó este texto. No hay prueba general.

## Dictamen

Revisamos [CITX1 y CITX2](CICLO_DE_TERNAS.md) en dos vueltas.
No encontramos errores en las pruebas candidatas a mano.
Usamos [PPLX2](PARTICIONES_PLANAS.md) y [CDSX3](CAMINOS_DE_DOS.md).
El impedimento en ocho puntos concierne al árbol con hojas individuales.
No implica una obstrucción para Stanley.

## Primera vuelta

La recurrencia permite avanzar y retroceder desde tres valores consecutivos.
El período mínimo de la palabra indicada es ocho.
Basta excluir los períodos uno, dos y cuatro.
Iterar ocho veces una traslación vuelve al mismo índice módulo ocho.
Una constante añadida en cada paso debería anularse multiplicada por ocho.
En el cuerpo de tres elementos solo sirve la constante cero.
Así resultan veinticuatro sucesiones distintas y tres constantes.

Para ocho puntos comprobamos por separado los emparejamientos por 3 y por 7.
Cada tercer punto fijo obliga a invertir el orden entre las listas restantes.
La inversión es única y los emparejamientos difieren.

Para el paso de $h$ a cero se tiene $2t_h+s_0=-h(3T+1)$.
También $s_0-t_h=-h$.
Así las dos identidades incluyen el cierre.
Verificamos la suma cero en las seis ternas transversales por índice.
En $X$, el valor $u-3v$ distingue las familias ordinarias.
En $Y$, tras cambiar signos, las primeras coordenadas ordinarias recorren $0,\ldots,3h-1$.
El término adicional $(3h,2h)$ tampoco coincide con ellas.
Las excepciones $(h,h)$ y $(2h,2h)$ son distintas.
Solo ellas cumplen $u=v>0$.
En ambas listas la diferencia de términos constantes tiene magnitud menor que $T$.
Esto garantiza la distinción de las etiquetas dentro de cada lista.

El primer revisor escribió el control de recurrencias, órdenes y árboles.
La ejecución quedó pendiente por una interrupción.
El segundo revisor retomó el programa y revisó las dos versiones del texto.

## Segunda vuelta

El texto corregido distingue índices enteros de valores en $\mathbb F_3$.
Para $h=1$ se explicita el orden en $X$.
Las etiquetas son $0,20,21,40,41,61$, en el orden indicado.
Para $h\ge2$ las entradas retiradas de ambos extremos separan las ternas excepcionales.
Las entradas sobrantes de esas ternas quedan libres dentro del bloque central.

En $Y$ los intervalos ordinarios terminan estrictamente antes del siguiente inicio.
Para $h\ge2$ se cumple $\lceil h/2\rceil\le 2h/3$.
Así el corte prescrito separa las dos entradas restantes de la terna excepcional.
Para $h=1$ los dos valores mayores pertenecen a esa terna.
La regla (1) de PPLX permite ordenar los bloques en el lado pedido.
En cada división ternaria interior hay una sola terna transversal.
Por tanto no hay restricciones adicionales de comparación.
Las hojas son individuales, como exige CDSX3.

## Control independiente

Ejecutamos el [programa](revision_ciclo_de_ternas/revision.py) con Python 3.12.
No usamos el programa ni el registro del autor.
La segunda vuelta agregó una comprobación directa de los cortes.
Consultá el [registro](revision_ciclo_de_ternas/revision.log).

* Recorrimos las 27 semillas para cada tamaño desde 7 hasta 256.
  Encontramos 768 coloraciones no constantes en total.
* Para ocho puntos enumeramos las $3^8$ asignaciones.
  Descartamos los 1 728 órdenes de las 24 coloraciones no constantes admisibles.
* Buscamos árboles mediante cortes de intervalos, sin imponer los cortes del texto.
  Usamos $m=2,\ldots,64$ y también $96,128$.
  Reconstruimos las tres listas de cada nodo.
  Verificamos 65 árboles y 18 424 ternas.
* Comprobamos aparte los cortes explícitos de ambas listas para $2\le m\le512$.

El control verifica los árboles, sin recalcular los numeradores.
El paso a pesos individuales depende de PPLX2.
Las pruebas a mano son independientes del alcance finito.

~~~sh
python3 -B revision_ciclo_de_ternas/revision.py | diff - revision_ciclo_de_ternas/revision.log
~~~
