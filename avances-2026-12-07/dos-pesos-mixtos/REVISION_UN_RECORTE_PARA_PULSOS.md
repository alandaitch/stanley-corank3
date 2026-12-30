# Revisión de Un recorte para los pulsos con dos alturas grandes

30 de diciembre de 2026. Revisión por Codex.
No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Leí la [prueba](UN_RECORTE_PARA_PULSOS.md) y escribí el
[control independiente](revision_un_recorte_para_pulsos/prueba.py)
antes de consultar el código del autor. En las dos primeras
columnas de ancho $a$ las celdas de las primeras $2a$ filas
hasta la abscisa $a+r$ usan la marca de recorte. Su suma
$3a+r$ es estrictamente menor que $4a$, la menor suma
posible de una marca de relleno. En la segunda columna
las demás celdas no pueden usar una marca a su izquierda.
Conservan la esquina de altura $l$. Los intervalos posteriores
y el relleno de la izquierda mantienen las esquinas propias.
Los triángulos de la marca de recorte tienen sus coordenadas
dentro de la región que usa esa marca.

Comprobé la cuenta de la segunda columna por la identidad
$$
           Q+[a][l-a]=[a][qa]+[a][(q-1)a].
$$
En efecto las dos colas de longitud $r$ en los productos de
alturas $l,l-a$ suman exactamente el rectángulo que se quita.
Esto da el término $-2q+1-W_{l-a}$. El primer intervalo
aporta $-q+O_a(1)$ sobre el recorte. El resto de la cuenta
es acotado en función de $a$ por el §3 de PLAR.
Al combinar la cota inferior de $W_{l-a}$ con la superior
del período se obtiene $M\le3q+O_a(1)$, contradicción para
la constante de (1) suficientemente grande.

En la consecuencia del §5 la suma elegida aporta al menos
$4l$ y al menos $d+c$. La diferencia entre $K$ y el máximo
exterior es grande incluso si ese máximo no pertenece a la
selección. Por ello se pueden fijar de antemano los umbrales
que exige RMEX para los anchos de relleno y el retículo.

El control ensayó para cada $2\le a\le15$ todos los restos
positivos, dos cocientes y dos órdenes opuestos de los bloques
de relleno en ancho $4a$. Calculó las edades y el histograma
del rectángulo recortado. Se revisaron 420 bloques con
26 857 600 celdas. Los ensayos no intervienen en la prueba.

## Segunda vuelta

Comprobé la inclusión de la identidad directa en la nota y en
el control de la prueba. Leí el programa del autor, que apila
dos copias y usa otro orden de las alturas, y reproduje su
registro. No encontré objeciones pendientes.
El [registro propio](revision_un_recorte_para_pulsos/prueba.log)
se reproduce en su carpeta con Python 3.12 y aserciones activas.

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~
