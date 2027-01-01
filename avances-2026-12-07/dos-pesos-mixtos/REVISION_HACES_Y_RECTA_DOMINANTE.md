# Revisión de los haces con una altura adicional

29 de diciembre de 2026. Segunda instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura

Revisé [Haces y recta dominante](HACES_Y_RECTA_DOMINANTE.md).
Se mantienen la separación aritmética, $K\ge5$ y $d=m-K+1$.
El reparto en dos espesores del §5 requiere la hipótesis de rayos unitarios indicada allí.

Una fila de la suma de huecos tiene a lo sumo $h+1$ sumandos.
Leídos desde los destinos, los términos de pasos dan a lo sumo $(h+1)^2$ por coeficiente.
Las apariciones de $B$, el término $M_j$ y las edades caben en el resto de la cota del §2.
Al eliminar por determinantes solo una fila tiene esa cota mayor.
Los $d$ factores restantes tienen módulo a lo sumo $h+1$.
La estimación permite interpretar la igualdad en todo el espacio lineal de datos compatibles.

## 2. Rango completo

En el caso 4 los coeficientes de la suma exterior son enteros no negativos.
La nota de destinos da que el cero solo puede aparecer en una columna exterior enteramente nula.
Las formas de los $r$ exteriores y la de $A$ dan una base.
Así hay a lo sumo una columna de ese tipo.
Para cada columna con suma exterior positiva, el camino hasta $B$ obliga a que el coeficiente de $A$ no supere el de la fuente después de descontar el punto común cuando corresponde.
La columna nula permite hasta una unidad más.
Esto prueba (2), incluso con duración como fuente.

Si hay columna nula, en la evaluación propuesta todos los destinos y pasos son no negativos.
En cada fila anterior a la columna, los haces anclados contribuyen por lo menos $Q_j\gamma_i$.
En el caso con un punto no anclado ese punto recibe peso auxiliar cero.
La cota superior $\gamma_i-1$ obliga a que la columna sea la primera.
Una duración inicial que terminara en la propia fila valdría $b_1$.
Si su camino descuenta $b_1$ no le quedaría un destino positivo.
En el caso excepcional $\gamma_1=2$ la masa $B$ supera $b_1$ por los dos pasos del camino de $L$.
También queda excluida esa duración inicial.
La cota estricta por $w_2$ se aplica así a $b_1+b_2$.

## 3. Rango menor

Si las formas de los espesores no dependen de $L$, los únicos términos de cada punto de $L$ en los huecos se leen en su haz y en el camino de $L$.
La primera fila no puede incluir un hueco de masa al menos $B$.
Los haces aportan entonces al menos $w_L$, dando $B=w_L$ por el destino de $L$.
La igualdad excluye tanto los pasos de ese camino como los huecos adicionales en la primera fila.

En la hipótesis de rayos unitarios las ecuaciones de $T$ tienen rango $r$ porque componer con las formas de los espesores da la identidad exterior.
Una columna libre deja exactamente la dependencia (5), salvo escala.
Por comparación en esa columna, cada rayo que la usa cubre todas las parejas repetidas.
Dos parejas disjuntas o un triángulo no admiten cinco coberturas con intersecciones de tamaño a lo sumo uno.
Basta elegir dentro de cada cubierta una pareja transversal de las dos aristas disjuntas o una arista del triángulo.
Por tanto hay una estrella y la sustitución central da la partición.
En la separación de dos partes por dos haces distintos, la coincidencia de los coeficientes excluye todos los términos negativos y deja un solo término positivo.
Se recuperan así los grupos como masas salvo la posible excepción de un haz.

## 4. Controles y segunda lectura

Preparé [un control independiente](revision_haces_y_recta_dominante/prueba.py) antes de leer el del autor.
Para dos a cuatro exteriores examina colecciones de $r$ columnas no nulas distintas.
Impone que cada punto esté cubierto, que alguna columna tenga varias incidencias y que haya cinco rayos admisibles con intersecciones de tamaño a lo sumo uno.
Se permiten repeticiones de rayos de un solo elemento.
No exige rango completo en ese ensayo.
Se verifican la forma de estrella y la partición posterior en $81$ colecciones.

El control examina además $992$ certificados del §7, con $5\le K\le9$.
Forma la unión de divisores y multiplica su serie por $(1-t)^3$.
Compara todos los coeficientes y verifica la igualdad de la primera diferencia con $w_L-w_2$.
Consulte [el registro](revision_haces_y_recta_dominante/prueba.log).

En segunda lectura verifiqué en particular las abscisas $P+S_i$ de la familia del §7.
Dan masas de huecos $P+b,u_1,\ldots,u_{K-1}$ en la segunda fila y la única edad $b$.
El programa original reprodujo su registro.
No encontré objeciones.
