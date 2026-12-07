# Posición general con dos pesos exteriores separados. Reserva de las últimas columnas

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

Sea L una recta con pesos $g_i$ enteros positivos. Fuera de L hay n puntos de peso A y m puntos de peso B en posición general, con $A>B$ y $n,m\ge1$. Las secantes pueden carecer de anfitrión. Para cada punto i de L sean $h_i,t_i,b_i$ las cantidades de parejas AA, AB, BB que aloja. En particular
$$2h_i+t_i\le n,\qquad 2b_i+t_i\le m,\qquad \sum_i t_i\le nm.$$

**Teorema.** Poné $p=\lfloor(n-1)/2\rfloor$ y $u=n-2p$. Por tanto u vale uno o dos. Si se cumplen
$$
g_i+B\le A+1,\qquad h_i\le p,\qquad
\sum_i\max\{0,t_i-2(p-h_i)\}\le mu,\tag{1}
$$
vale Stanley. Basta la primera cota para los anfitriones, y para los que tienen $t_i=0$ puede sustituirse por $g_i\le A+1$. Los puntos libres admiten cualquier peso.

Para n **impar** la condición en las parejas sólo pide que a lo sumo m anfitriones saturen $2h_i+t_i=n$. Para n **par** se excluye un emparejamiento completo de AA en un anfitrión, y en la suma cada anfitrión aporta cero, uno o dos según $2h_i+t_i$ sea a lo sumo $n-2$, igual a $n-1$ o igual a n. Las cargas BB sólo están sujetas a la geometría inicial.

La prueba es virtual en tres ejes. Usa las alturas de [la cuadrícula](RESULTADO.md), con un orden propio en cada columna, y [la tabla de primera fila prescrita](../virtual-extension/RESULTADO.md).

## 1. Reparto cíclico

Usá n columnas numeradas desde cero. Agrupá las primeras $2p$ por pares consecutivos y reservá las últimas u. Cada anfitrión i necesita $t_i$ marcas verticales V en columnas distintas. Cada columna admite hasta m marcas V. Además i necesita $h_i$ pares de columnas sin ninguna V propia, para poner una marca horizontal H en la columna izquierda de cada uno.

Elegí las cantidades $s_i$ de V reservadas al final en el intervalo entero
$$\max(0,t_i-2(p-h_i))\le s_i\le\min(t_i,u),$$
de modo que $\sum s_i\le mu$ y $\sum(t_i-s_i)\le2pm$. Los extremos son compatibles por $2h_i+t_i\le n$ y $h_i\le p$. La suma mínima cabe por (1). La suma máxima alcanza $\sum t_i-2pm$ porque $\min(t_i,u)\ge ut_i/n$ y $\sum t_i\le nm$. También $mu\ge\sum t_i-2pm$. Por tanto se obtiene el total adecuado incrementando de a una unidad los mínimos.

Distribuí las $s_i$ marcas consecutivamente en la sucesión cíclica de las u columnas finales, sin reiniciar entre anfitriones. No hay repeticiones de anfitrión en una columna y cada columna recibe a lo sumo m marcas.

Hacé lo mismo en las primeras $2p$ columnas con las cantidades $r_i=t_i-s_i$, poniendo primero todos los $r_i$ pares. Si $p=0$ todas son cero. En otro caso cada cantidad par empieza al principio de un par de columnas y consume $r_i/2$ pares. Una impar consume a lo sumo $\lceil r_i/2\rceil$ pares aunque empiece en la derecha o cruce el origen. Como $r_i\le2(p-h_i)$, quedan al menos $h_i$ pares sin V del anfitrión. Elegí los necesarios de manera independiente para cada i. Varias H pueden usar el mismo par de columnas.

## 2. Cómo construir el ideal

Escribí Q para los n puntos A y T para L junto con los m puntos B. Sus masas son $W=nA$ y $D=\sum_i g_i+mB$. Primero suponemos que todos los puntos de L satisfacen las cotas de peso indicadas.

La columna j abarca $jA\le x<(j+1)A$. En z recorremos una lista de masa D con un lugar por cada punto de L y m fichas B. Cada V de esa columna fusiona su anfitrión y una ficha en una sola parte de masa $g_i+B$. Se usan fichas distintas y las sobrantes quedan sueltas. Para un par de columnas, poné en ambas como **sufijo idéntico** los anfitriones que tienen H en ese par, en el mismo orden. Se puede porque ninguno tiene V en esas columnas. El prefijo se ordena libremente. Las columnas reservadas carecen de sufijo prescrito.

Si z pertenece al tramo de la lista de la columna j con extremo derecho P, la altura en y es
$$
(n-1-j)A+D-P
$$
menos A cuando j es la izquierda del par y el tramo está en el sufijo de H. Ésta es la pieza central, para $0\le x<W,\ 0\le z<D$.

Añadí dos piezas:

1. En $z\ge D$, un ideal de Q dilatado por A y desplazado D en z. Es vacío para $n<3$.
2. En $x\ge W$, un ideal de T desplazado W en x. Para fabricarlo, en la última columna elegí las marcas de la tabla prescrita en los anfitriones con V, y completá las m marcas con columnas nulas nuevas. Las cargas BB son los $b_i$ originales. Cada pareja BB libre recibe una columna nula propia de carga uno. Se tiene $b_i\le \lfloor m/2\rfloor$. La fila prescrita es exactamente la lista de la última columna, con su orden elegido por el lema. Las m filas siguientes de la tabla, incluyendo al final la fila sin fichas, forman las escaleras de T en pisos de espesor B sobre x. Cada fila conserva todos los puntos de L y tiene al menos dos partes positivas. El entrelazado asegura que la primera escalera cabe en la prescrita. Las cargas BB correctas dan la serie de T por [la identidad por pareja](../virtual-extension/APLICACION.md).

## 3. Cierre y pureza

En cada columna las alturas descienden al crecer z. La rebaja en el sufijo sólo acentúa el descenso en su comienzo. Para comparar columnas contiguas en un mismo z, todos los extremos P pertenecen a $[z+1,z+A+1]$ porque toda parte pesa a lo sumo $A+1$. La posible ganancia de altura al cambiar la lista está cubierta por la pérdida de A en el término de columna. Si la columna de partida ya tenía la rebaja A en ese z, la siguiente tiene el mismo sufijo con los mismos extremos. Así la altura final coincide en ambos lados.

La pieza de Q entra al cruzar $z=D$ porque la última altura de la columna j es al menos $(n-2-j)A$, suficiente por el grado antes de dilatar. La pieza de T entra al cruzar $x=W$ por la fila prescrita. Una celda de altura rebajada puede avanzar en x hasta la columna siguiente. En las demás, una esquina maximal sólo es posible en el final de columna y el final de tramo. Su grado es
$$((j+1)A-1)+(P-1)+((n-1-j)A+D-P-1)=W+D-3.$$
Las otras piezas ya tienen el grado correcto.

## 4. Serie

Sin las H y V y con escaleras de puntos en todas las columnas, la serie es la del sistema que conserva T y Q y separa las ternas AA con anfitrión y AB con anfitrión. Esto se ve por [los cuatro tipos de soportes](../h-salto/REVISION_SUBSISTEMA.md). El orden de cada escalera de puntos se puede elegir por separado porque su serie sólo depende de sus partes.

Una V en la columna j fusiona g con B. Ordená antes del cambio esas partes como g seguido de B. Se pierde una caja de lados $A,g,B$ trasladada en grado $W+D-A-g-B$. Una H pierde una caja de lados $A,g,A$ trasladada en grado $W+D-2A-g$. Son las contribuciones exactas de los soportes de las ternas repuestas. Las cuentas por anfitrión coinciden. La prueba cubre también las secantes sin anfitrión porque no exigen pérdida alguna.

Si hay puntos libres de peso mayor que $A+1$, se pueden dejar como **prefijo común** de todas las listas. En la última columna no tienen carga BB ni V, por lo que se insertan al principio de todas las filas de la tabla. En el prefijo común los extremos P coinciden y no hay rebajas. La comparación posterior se hace con el mismo desplazamiento en z. Así la prueba admite todos esos pesos, incluso cuando son los únicos puntos de la recta. $\square$

## 5. Un lugar adicional y control

La [revisión independiente](REVISION_GP.md) extiende la cota de la suma a $mu+1$. Una fusión puede ocupar el primer anfitrión del sufijo en la columna derecha si la ficha B se coloca inmediatamente antes. El mismo informe da condiciones suficientes para varios lugares extra.

El [control de la construcción inicial](control_gp.py) genera geometrías por emparejamientos, ejecuta la [tabla](../virtual-extension/tabla.py) y compara el ideal completo con el numerador calculado sobre las rectas originales. Con semilla fija pasaron 168 ideales y 2.392.472 monomios. En 90 casos un mismo anfitrión reúne los tres tipos. En 73 hay más de m anfitriones con parejas mixtas. De las 216 entradas generadas, 48 quedan fuera de la prueba inicial y se omiten. El control no usa la mejora de la revisión.

Se reproduce desde la raíz con un tope interno de 75 segundos.

```sh
python3 ~/skills-compartidos/compartido/cola.py --gb 1 --nombre stanley-cuadricula-gp -- python3 -B avances-2026-12-07/dos-pesos-mixtos/control_gp.py
```
