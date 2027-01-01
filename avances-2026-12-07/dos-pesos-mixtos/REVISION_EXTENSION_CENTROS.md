# Revisión de la extensión a centros de rango tres

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [EXTENSION_CENTROS](EXTENSION_CENTROS.md), en especial el uso de la construcción de H y la proyección. Tomo como antecedentes las pruebas citadas. No repetí la comprobación finita de H.

## 1. Cambio de geometría y proyección

Borrar las rectas internas de $T$ y poner la recta completa preserva la unicidad de la recta por par. Para los pares internos se usa que ninguna recta que toque $Q$ contiene dos centros. El rango de la nueva geometría es tres porque quedan dos centros y un exterior. Un soporte que toque $Q$ y tenga al menos dos centros genera en ambas geometrías. Con hasta un centro, la colinealidad de ese soporte solo depende de las rectas conservadas.

Los soportes que se agregan como generadores son exactamente los internos que generan en la restricción a $T$. En rango tres dan el sumando con factor $u^{kw}$ por la diferencia de masas. En rango dos no se agrega ninguno. En la pila del modelo colineal el último piso tiene exactamente las masas propias. La inclusión en la escalera de ese orden basta para cerrar el ideal trasladado al bajar por el eje de la pila. Todo maximal de la unión tiene el grado indicado por ser maximal en alguna de las dos piezas.

Para una proyección de masa de referencia $D$ con $x+y\le D-B-1$, la primera suma parcial mayor que $x$ es a lo sumo $x+B\le D-y-1$. Así es propia y cubre el punto. Este argumento es simultáneo para todos los órdenes. En el resultado de la unión basta aplicarlo a masa $D+kw$ y peso máximo $w$ cuando $w\ge B$.

## 2. La excepción en la base

Se necesita la forma concreta de la construcción de H. Para $T-p$ de rango tres, el lema de [PARED_H, §1](PARED_H.md) da las dos piezas unitarias $B_p$ y $G$. La proyección de $G$ cabe en $B_p$ y contiene todo maximal de $B_p$ de grado inferior al esperado. La [revisión de esa pared](REVISION_PARED_H.md) detalla las salidas de [CIERRE_H](CIERRE_H.md), incluidos el tablero ordinario, el tablero de exterior final con la fila duplicada y el pegado de rayos. En el tablero ordinario se repone la cadena forzada para obtener explícitamente $G$. Esto evita inferir la proyección a partir del solo enunciado numérico de H.

Por [ASINTOTICO, §2](../h-salto/ASINTOTICO.md) se puede elegir el ideal
$$
 ([0,a)\times (B_p)_b)\ \cup\ (G_b+a e_1).
$$
La dilatación por $b$ conserva ambas inclusiones. Si $T-p$ es colineal solo está la primera pieza y la pared unitaria es triangular. En la franja todo maximal de la unión debe llegar al extremo de su bloque de anchos $(a,b,b)$. En la pieza trasladada llega al de un bloque de anchos $(b,b,b)$ que empieza en primera coordenada al menos $a$. En ambas situaciones las tres coordenadas son al menos $a-1,b-1,b-1$, respectivamente. Por tanto se puede proyectar perpendicularmente a un eje con cota inferior $\max(a,b)-1$. La pureza da la cota $D-\max(a,b)-2$ para la suma de los dos exponentes restantes. Esto incluye $a<b$.

## 3. Otras bases y repetición

Con peso común la dilatación de la base unitaria da en dos coordenadas suma a lo sumo $b(r-3)+2(b-1)$. Si hay como máximo una recta de tamaño mayor que dos, cada pivote elegido fuera de la recta final tiene grupos unitarios. Al conservar el orden inducido, cada corte de la nueva lista coincide con uno anterior o se aparta a la izquierda por el peso borrado. Esto da tanto el anidamiento como la inclusión en la lista inicial prescrita.

Para repetir la operación, el peso de cada clase que no sea la última debe garantizar la proyección que utilizará el siguiente paso. También debe existir la pila del modelo colineal en ese paso. La prueba no proporciona esas pilas para todas las geometrías ni elimina la hipótesis sobre las rectas mixtas.

## 4. Agregado de dos excepciones

Revisé también el agregado sobre [CUBO](../h-salto/CUBO.md). En cada uno de los dos ejes especiales, un maximal ya supera el umbral o llega al final del intervalo bajo por la definición de la pieza. En el tercer eje, el núcleo y las paredes dilatadas usan bloques completos de lado $b$. La arista tiene longitud múltiplo de $b$, pues cuenta los ordinarios fuera de la recta común con ese factor. Así todo maximal satisface las tres cotas inferiores incluso si el núcleo es vacío. Con el resto colineal y ambos centros fuera se usan las dos paredes y la arista de CUBO. Si alguno está en esa recta y el total tiene rango tres, queda un único punto fuera y se aplica la base de una sola recta larga. Las construcciones citadas de [CUATRO_BORDES](CUATRO_BORDES.md) y [DOS_ASINTOTICO](DOS_ASINTOTICO.md) admiten este argumento. El dictamen sigue siendo favorable.
