# Anteponer exteriores a las cadenas de la recta

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

El [programa de CWR](../../avances-2026-12-04/w2-fichas/cadenas_wr.py) busca certificados con una primera lista de exteriores y una base H2. Acá se explicita la prueba que pide [§6.10 de la nota](../../avances-2026-12-04/w2-fichas/RESULTADO.md). También se admiten dos clases grandes por fila y bases virtuales. Se usa Stanley por hasta tres ejes.

## 1. La condición en la unión

Sea N simple ponderada de rango tres con recta L. Elegí exteriores distintos `p_1,…,p_b`, con `b≥1`. Tras quitarlos quedan L y un conjunto no vacío T de exteriores. Llamá V a la masa de T, y W a la masa total que queda.

En cada borrado de p usá el eje z. Para cada contracción ordená sus clases y medí los cortes en y, de forma que la caja del corte l tenga `y<l, x<masa−l`. Exigí el Lema 4 entre filas seguidas de este prefijo. Sea P el conjunto de cortes propios de su última fila, que tiene masa W.

En la restricción restante tomá un certificado [CW″, §3](../../avances-2026-12-05/cubrimiento/RESULTADO.md): dos listas Z y X de puntos de L, de afuera hacia adentro, y una base sobre el eje y que borra T y conserva al menos dos puntos de L. Se admiten listas vacías. La base puede ser virtual si es un ideal puro con la serie correcta para la restricción, losas dadas por escaleras de composiciones de masa `m″−C_s` (donde m″ es la masa inicial de la base), los dos extremos que acotan sus proyecciones como en CW″ y altura total V. Sean `C_s` las alturas acumuladas de la base y `u_s` la masa de la última clase de su fila s, con la convención de CW″. Además de (C1), (C2) y (C3) pedí lo siguiente.

* Si Z empieza en v, para todo prefijo no vacío de rayos de v, incluido el total V, con masa q, existe `l∈P` tal que `q≤l≤q+a(v)`.
* Si Z es vacía, para cada s hay un `l∈P` con `C_s≤l≤C_s+u_s`. Cuando X no es vacía se pide además un `l∈P` con `V≤l≤W−a(X)`.

**Teorema CWR.** Con estas condiciones, el vector h del dual es una O-sucesión pura.

**Prueba.** En CW″ la base se usa exclusivamente por sus dos proyecciones, su pureza y su serie. La prueba sirve palabra por palabra con la base virtual. Falta comprobar la proyección en el plano xy para incorporar `p_b` por [W1](../../avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md).

Si Z no es vacía, la proyección es exactamente la escalera de su primer punto v. Cada rectángulo tiene lados q y `W−a(v)−q`. La primera condición hace que quepa en el rectángulo de lados l y `W−l`.

Si Z es vacía, las losas de la base, corridas en x por `a(X)`, llegan en la franja s hasta `x<W−C_s−u_s`, con `y<C_s`. Los rectángulos de P que pide la segunda condición las cubren. Las losas de X se proyectan dentro de `x<a(X), y<V`, cubierto por el último requisito.

En ambos casos W1 permite incorporar `p_b`. La proyección sobre xy pasa a ser toda su escalera. Cada paso anterior es entonces el Lema 4 seguido de W1. Siempre hay rango tres en la restricción, pues conserva T y la recta. Esto prueba el teorema. ∎

Las pruebas del programa para Z vacía o no vacía son exactamente estas cuentas. Si falta un extremo distinguido de H2 el programa usa cero en su lugar en las ventanas de la base, condición suficiente por ser más estricta. Su caso `b=0` es CW.

## 2. Elegir los extremos del prefijo

Escribí `B_{s,1}≥B_{s,2}≥B_{s,3}≥…` para las masas de clases de la fila s, completadas por ceros. Cada fila tiene al menos dos clases. En el paso s sea `δ=a(p_{s+1})`. Si para cada paso del prefijo se cumple

```
B_{s,3} ≤ δ+1,      B_{s,1} ≤ δ+B_{s+1,1},      B_{s,2} ≤ δ+B_{s+1,2},
```

poné siempre la mayor clase primera y la segunda última. Se puede reflejar todo el prefijo antes de comprobar la unión del apartado 1.

En efecto, el primer corte pedido es al menos `B_{s,1}−δ` y el último no excede la masa anterior menos `B_{s,2}`. Hasta alcanzar el primer borde anterior se usa ese borde. Para los demás pedidos, el salto entre dos cortes propios consecutivos es a lo sumo `δ+1`; al redondear hacia arriba el exceso es a lo sumo δ por integridad. Este criterio solo usa masas, sin hipótesis sobre la recta que pasa por el centro siguiente. Generaliza la cuenta del [Lema 6 de dos puntas](../../RESULTADO.md). El [Teorema B de puntas pesadas](../../avances-2026-11-28/rectas-de-tres/RESULTADO.md) da otras condiciones desde las incidencias.

En la receta original solo puede exceder `δ+1` la clase que contiene al punto siguiente. Va última. El código exige que la última clase posterior pese al menos el exceso de esa clase sobre δ cuando ese exceso es al menos dos. Entonces el mismo argumento verifica el prefijo. El orden de las demás clases es libre. En particular el programa puede ordenar la última fila por peso creciente.

## 3. Un criterio sin búsqueda en dos escalas

Supongamos ahora que los exteriores están en posición general. Sea H el mayor peso de L, alcanzado en v. Sea t el peso del punto de T en la recta `p_b v`, o cero si falta. Exigí

```
H+t ≥ V.
```

Para cada paso `s<b` supongamos que todas las clases de la contracción en `p_s` que no contienen a `p_{s+1}` pesan a lo sumo `a(p_{s+1})+1`. Basta por ejemplo que `a(p_{s+1})` alcance H más el peso máximo de los exteriores posteriores, incluidos los de T. No hace falta cota para el primer punto.

Ordená el prefijo por la regla de [SEP, §6.15](../../avances-2026-12-04/w2-fichas/RESULTADO.md), reflejada para que el lado distinguido sea el primero. Poné en la última fila **primera** la clase de v. Esto respeta el invariante anterior: el resto de la clase que muere en el paso previo es vacío o un punto de L de peso a lo sumo H. La clase elegida pesa `H+t`.

Después del prefijo se puede tomar como primer punto de Z a v siempre que exista el correspondiente certificado interior CW″ y, si `t>0`, sus rayos elegidos en v empiecen por uno de peso al menos t. En efecto, cada demanda q satisface `t≤q≤V≤H+t≤q+H`. Un único corte de la última fila del prefijo cubre toda la unión. Si `t>0`, ese punto de T es un rayo individual de v en la restricción, por posición general.

**Corolario.** Bajo las hipótesis del apartado 3, incluidas la separación del prefijo y `H+t≥V`, supongamos que L tiene al menos tres puntos, que v es libre respecto de T y que para `(L∖{v})∪T` se dispone de una pila P1, real o virtual, con C acumulados de un orden de T cuyo primer punto pesa al menos t. Entonces vale Stanley. Tomá `Z=(v)`, X vacía, y ordená los rayos sueltos en v por ese orden de T. Todos los C son cortes exactos y el primer rayo cumple la cota.

En particular, si `t=0`, el corolario admite cualquier número de exteriores en el prefijo y una cola de peso constante con una excepción cualquiera por [la construcción virtual](../virtual-extension/APLICACION.md). También admite dos grupos con las multiplicidades mixtas divisibles de esa nota. En estas familias se controla el empalme por una sola clase de peso H. El criterio general permite más uniones siempre que se verifiquen las desigualdades de cada pared.
