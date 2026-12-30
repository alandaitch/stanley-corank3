# Revisión independiente de Tapas de los tres cilindros

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Examiné [TPCIL1](TAPAS_DE_CILINDROS.md) y preparé un
[control propio](revision_tapas_de_cilindros/prueba.py) antes
de leer el programa y el registro del autor. No encontré objeciones.

* En el arranque de I la cota en las dos partes es $2c-1$.
  En II la parte final alcanza $(2c-u)+(u-1)=2c-1$ y las
  anteriores llegan por la misma fila. En III el extremo derecho
  requiere a lo sumo $u+c+u-1$. Aun cuando $2u=c$ quedan las
  $c-1$ filas de margen hasta la edad máxima admisible.
* Al cerrar arriba solo interesa la primera copia de cada
  marca omitida, pues en las siguientes se suma al menos
  $3c-u$ y la abscisa es al menos $c$. Enumeré las marcas
  de suma menor que $3c$ y coinciden con las indicadas.
  En I y III las sustituciones tienen sumas $c$ y $2c-2u$.
  En II las dos sustituciones inferiores tienen sumas
  $c-u$ y $c$. En la última región de II la integridad da
  $x+y$ al menos dos, suficiente para la esquina $(3c,0)$.
  La capa superior respeta la separación y cierra con edad
  a lo sumo $c-1$ en su última fila.
* El número de filas donde puede afectar el corte es acotado
  independientemente de la cantidad de períodos. Tanto
  $R_{2c}$ como los productos de la comparación alcanzan
  como máximo $3c-2$. Los intervalos de altura $c+1$ tienen
  edad máxima $2c-1$. Las aplicaciones en TRCI1 y SCMU1
  admiten el límite anunciado incluso si $b=d=2c$.

Calculé las edades por el mínimo de las sumas de coordenadas
de todas las marcas alcanzables en cada fila. Comprobé 363
períodos para $2\le c\le22$ y todos los parámetros $u$.
En 726 bloques, con 5 754 111 celdas, se alcanzó la edad
$3c-2$ en 5 709 celdas. Al pasar de tres a cuatro repeticiones
la diferencia fue siempre el histograma exacto de un período.

## Segunda vuelta

Leí el programa del autor y comprobé sus cortes y la recurrencia
por sucesoras sobre cinco repeticiones. Reproduje ambos registros
sin diferencias. No encontré objeciones adicionales. El control
de tapas es auxiliar. Sigue interviniendo la comprobación de
numeradores de TRCI1.

El [registro independiente](revision_tapas_de_cilindros/prueba.log)
se reproduce en la carpeta del control con aserciones activas.

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~
