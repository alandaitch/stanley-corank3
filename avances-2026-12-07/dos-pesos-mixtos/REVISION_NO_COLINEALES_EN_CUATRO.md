# Revisión de unitarios no colineales en cuatro caídas

30 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones a NC35 de
[Unitarios no colineales en cuatro caídas](NO_COLINEALES_EN_CUATRO.md)
en la versión que trata por separado $l=11$ en el §4.
La afirmación depende del barrido finito, de las notas
anteriores y de las hipótesis de pesos y caídas.

## Primera lectura

Con tres unitarios cada doble sobre un lado contribuye una
sola incidencia impar. Los demás contribuyen tres. El producto
de los dos menores recuentos de rectas por unitario acota por
arriba el número de dobles fuera de los lados. Si $Y=4$ en
el caso completo, los valores de $x$ para $k=1,3,5,7$ serían
$-1,2,5,8$, incompatibles con esa cuenta. Para cinco unitarios
verifiqué las tres posibilidades de $U$ y el filtro de terna.

En (4), las $p$ rectas por el único unitario exterior y por
dobles de la recta dada aportan al menos $2p$ dobles exteriores
distintos. Para cada unitario interior, dos de esos dobles en
una misma recta de corte impar requieren líneas distintas. Las
líneas obtenidas tienen masa impar, pues no contienen un segundo
unitario, y se distinguen también entre unitarios interiores.
Si $a=2$ y $p\ge3$, el producto de los tamaños de los dos haces
es al menos seis, por lo que su suma es al menos cinco.
Verifiqué asimismo (5), (6) y los filtros de suma de cortes.

En el caso completo, los dos finales consumen dos unidades de
$S$ y dejan libres todas las cantidades requeridas de $\alpha$.
La variante con una copia de $\beta$ consume cuatro columnas más,
compensando las dos plazas de cuadrados que corresponden a las
ocho celdas retiradas. La comprobación de (7) conserva por ello
el $\beta$ original. Revisé los cambios de pies en el caso
completo y el aumento de 96 a 98 en el doble del costo.

En la primera versión la cota para $11\le l<w/4$ no bastaba en
$l=11$, $w=701$. Informé a la autora. Con la corrección se usa
$\max(w,27l)=w$ para $l=11$ y queda margen desde $w=701$.
Para $l\ge13$ basta el extremo 13. En $l=7$ la existencia
del prefijo se sigue de $W-c\ge8$, y la pérdida con signo de
su última pareja compensa el costo de las siete excepciones.
Revisé también las cotas de $D,q$ y las diez excepciones para
$l=9$.

## Control y segunda lectura

Adapté [mi control de SIETU](revision_no_colineales_en_cuatro/prueba.cpp)
y completé la primera ejecución antes de ver el control o el
registro de la autora. Calculé las edades por mínimo directo en
1 762 celdas de las 25 piezas. Comprobé 757 cotas de incidencia,
5 809 562 perfiles y 63 629 627 ternas tras el descarte individual
por área. Para $D\le0$ se usa el control previo de NOVU y SIETU.

Releí el argumento corregido, cotejé ambos recorridos y reproduje
el registro de la autora. Coinciden las frecuencias de uso de
las doce alternativas. Para el [registro propio](revision_no_colineales_en_cuatro/prueba.log)
adelanté el conteo a antes de probar la cabida, lo que incluye
un intento descartado y da los mismos 40 389 516 controles de
posiciones. Se reproduce desde el directorio de la nota con las
aserciones activas.

~~~sh
c++ -O3 -std=c++17 revision_no_colineales_en_cuatro/prueba.cpp -o revision_no_colineales_en_cuatro/prueba
revision_no_colineales_en_cuatro/prueba | diff - revision_no_colineales_en_cuatro/prueba.log
~~~
