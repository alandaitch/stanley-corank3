# Tres excepciones exteriores de pesos arbitrarios

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

Sea N simple de rango tres, L una recta y R su complemento en posición general. Tres exteriores son excepcionales y los otros m pesan B. Un anfitrión mixto aloja una pareja entre un excepcional y un ordinario. La carga de un anfitrión cuenta sus parejas BB.

**Proposición.** Si los tres pesos excepcionales son al menos B y hay a lo sumo m anfitriones mixtos, el vector h del dual ponderado es una O-sucesión pura. En particular los tres pesos pueden ser distintos. Más abajo se precisan condiciones que admiten pesos livianos o más anfitriones.

## Orden de los pivotes y de las columnas

Con `m=0` los tres exteriores son uniformes con hasta dos excepciones, y vale [GENERAL](../virtual-extension/GENERAL.md). Para `m≥1`, poné una columna por cada punto de L y marcá las mixtas. Completá a m marcas con columnas nulas. Para las parejas entre excepcionales que no tienen anfitrión usá tres lugares distintos contando sus anfitriones reales. Cada BB sin anfitrión tiene también un lugar nulo propio. El [lema de la tabla](../virtual-extension/RESULTADO.md) da un orden de columnas con filas BB a partir de las m marcas. Agregá en ese orden las columnas de carga cero si se omitieron.

La pareja excepcional de la columna mediana fija los nombres Y y Z, ordenados por `y≥z`. La tercera excepción es X. Las columnas de XY, YZ, XZ tienen entonces uno de los órdenes `XY,YZ,XZ` o `XZ,YZ,XY`. Borrá X, Y, Z y después los ordinarios. Cada una de las primeras tres filas lleva una ficha B en cada marca. En un anfitrión real se fusiona exactamente si ese pivote tiene una pareja mixta allí. En los demás lugares se abre como dos clases, B y la base, en el orden que se precisa abajo. En los lugares nulos queda B solo. Las parejas excepcionales XY y XZ aportan sus fichas y,z en la fila de X. YZ aporta z en la fila de Y. Una pareja excepcional ocupa dos de los tres excepcionales, así que solo puede compartir columna con la pareja mixta del tercero. No se fusionan ambas fichas en la misma fila.

## Testigos en las primeras tres filas

En los bordes de columna, la fila de X menos la de Y tiene diferencias `0,y,y−z,y` o `0,z,0,y`, según el orden de los dos extremos. La fila de Y menos la de Z tiene diferencia cero o z. Así cada borde tiene un testigo dentro de la ventana del pivote siguiente. Quedan los cortes interiores de clases abiertas.

* Si dos filas consecutivas abren la misma marca, usá la misma orientación en las dos. Con B primero el corte interior conserva la diferencia del borde anterior. Con B segundo conserva la del posterior. Si la fila inferior fusiona la marca, solo pide bordes.
* Si la fila anterior fusiona y la siguiente abre, y la base mide g en ambas, sea D la diferencia en el borde anterior y δ el peso del pivote siguiente. Poner B primero permite usar el borde anterior con exceso `D−B` o el posterior con exceso `D+g`. Poner B segundo permite usar el anterior con exceso `D−g` o el posterior con exceso `D+B`. Alguno pertenece a `[0,δ]` si y solo si `min(B,g)≤max(D,δ−D)`. Para X→Y con `y,z≥B`, cada D de la lista de diferencias satisface `D≥B` o `y−D≥B`. Para Y→Z se usa `D=0` o `D=z`, con `z≥B`.
* En el paso X→Y solo hay una base que pueda cambiar de masa al pasar de fusión a apertura: la anfitriona de YZ si también aloja la pareja mixta de X. En XY y XZ la fila de X ya está abierta; en YZ la fila de Y abre porque no aloja su pareja mixta. La diferencia al entrar es y o z, ambas al menos B, y sirve el borde anterior con B primero. En el paso Y→Z, ambas filas abren en YZ, por lo que se conserva su orientación.

Elegí las orientaciones de arriba hacia abajo, copiándolas cuando ambas filas abren. Se conservan los bordes y todo testigo de un corte propio es propio porque la diferencia de los totales es el peso de la ventana. La fila de Z refina la fila de todas las marcas fusionadas que entregó la tabla BB. Sus aperturas conservan los testigos para la primera B. Las otras filas ordinarias se anidan por el entrelazado binario.

La construcción cuenta por separado las parejas de cada excepcional con los ordinarios, los tres tipos de parejas entre excepcionales y las BB. Por la [identidad por pareja](../virtual-extension/APLICACION.md), la pila de escaleras tiene la serie requerida. Esto prueba la proposición. ∎

## Pesos livianos

El mismo argumento funciona para todo x positivo si se cumplen estas condiciones para el orden de columnas obtenido:

1. En cada paso X→Y de fusión a apertura con base g constante, `min(B,g)≤max(D,y−D)`, donde D es la diferencia de borde indicada arriba. Si el paso ocurre en YZ y la fila superior fusiona, alcanza `min(B,g+z)≤y`. En efecto, la base inferior es `g+z`; al entrar se tiene D=y o z y al salir `D−z`. Si `y<B`, en el primer caso usá B segundo y el borde anterior, y en el segundo usá B primero y el borde posterior.
2. En cada anfitrión mixto de Y que carezca de mezcla de Z, `min(B,g)≤z`. La diferencia en ese bloque es cero o z y vale la comparación de base constante.

Por ejemplo, si `y≥2B`, la primera condición se cumple para toda base, y si y es menor que B basta exigir `g≤max(z,y−z)` en los bloques regulares y `g+z≤y` en YZ cuando esté fusionada en X. Si solo una excepción pesa menos que B y una pareja excepcional no tiene anfitrión, elegí como mediana la pareja de las dos pesadas: el lugar nulo móvil permite hacer mediana cualquiera de las tres. Lo mismo vale si se puede mover una columna real porque no tiene pareja mixta ni BB. Si fallan las condiciones locales, queda abierta la búsqueda de un testigo en otra columna o de otro orden de pivotes.

## Compactación por pesos repetidos

No hace falta conservar la incidencia dentro de cada peso positivo g. Sean `n_g` la cantidad de anfitriones de peso g, `m_i(g)` la cantidad de parejas mixtas de la excepción i con base g y `k_g` la cantidad de parejas entre excepciones con esa base. Para proponer `r_g` marcas de peso g, reservá `a=max(0,k_g−(n_g−r_g))` de las posiciones AA dentro de las marcas y las demás fuera. Cada posición AA activa puede llevar solo la mezcla del tercer excepcional. Es posible si se puede elegir el conjunto S de esas a parejas tal que, para cada excepcional i,

```
m_i(g) ≤ r_g − |{par ∈ S : i ∈ par}|.
```

La desigualdad permite ubicar las mezclas de cada i en las marcas disponibles para i, sin prohibir compartir una columna entre excepciones distintas. Una marca sin mezcla en ninguna fila puede usarse como marca auxiliar. Las cargas BB originales de cada columna se mantienen y se siguen contando aparte. La serie de Tutte depende solo de las cuotas por peso de base y por tipo de pareja. Por tanto basta que se puedan elegir `r_g≤n_g` con suma a lo sumo m y que las orientaciones anteriores valgan para el nuevo reparto. En el caso `x,y,z≥B` las orientaciones siempre valen. Cuando no hay parejas AA de base g, basta `r_g=max_i m_i(g)`.

## Retirar una familia con un excepcional común

Supongamos `y,z≥B`, que la pareja YZ no tiene anfitrión y que a lo sumo `m−1` anfitriones mixtos alojan una mezcla de Y o de Z. El peso x puede ser cualquier positivo. Con un solo ordinario basta [GP5](../gp5/RESULTADO.md) y su [restricción](../restricciones.md). Si hay a lo sumo m mixtos, hacé mediana la pareja libre YZ y usá la construcción sin paredes. Si quedan más de m mixtos, de la familia que aloja mezcla solo de X conservá un máximo h por carga y quitá los demás. Sea b la carga de h, g su peso y P la máxima carga quitada. No había parejas AA en la lista quitada. Sus rayos se ordenan `x+B,y,z`, seguidos por los pares BB, los ordinarios sueltos y la clase residual de L. Al subir la carga, los cortes se anidan. En la base quedan a lo sumo m anfitriones mixtos.

Usá el [lema de la primera columna](../virtual-extension/GENERAL.md) con h al principio. Si `g≥B` su masa basta en las filas ordinarias. Si `g<B`, pedí carga `q=max(b,2P)≤m−1` en h. Hay al menos P parejas BB que pasaron a estar sin anfitrión y alcanza porque `b≥P`. Recuperá los usos prestados abriendo el extremo en `B,g` como en GENERAL. Entre las otras dos columnas AA insertá el lugar nulo de YZ, sin afectar la tabla. Así se puede borrar X, Y, Z con `y≥z` y h queda antes de las tres AA. En h las filas de Y y Z abren. Si `g<B`, poné B primero: el borde después de `g+B` de la fila de X cubre B con exceso `g≤y`. Si `g≥B`, poné B segundo, con exceso B desde el final de la clase superior. Ambos órdenes dan una clase extrema de masa al menos B. Las demás columnas siguen las reglas anteriores.

La pared interna cubre `x,x+y,x+y+z` con exceso B. Entre las alturas `x+y+z+jB` solo faltan los índices pares de 2 a `2P`, que usan el índice siguiente con exceso B. Esos son los tramos cubiertos por la masa de h o por su ficha. El total exterior es un corte propio ya que queda h. W1 pega la lista. Cuando h queda como único punto de recta de la base se usa la convención de filas vacías de [PELADO](../virtual-extension/PELADO.md). ∎

## Dos familias con extremos pesados

Supongamos `x,y,z≥B`, que las parejas XZ e YZ no tienen anfitrión, y que en las familias exclusivamente mixtas de X y de Y se puede preservar un anfitrión de peso al menos B por familia. Si al quitar el resto de ambas familias quedan a lo sumo m anfitriones mixtos, vale Stanley.

Si quedan dos mixtos preservados y a lo sumo m mixtos en total, necesariamente `m≥2`. Usá los preservados como primero y último en el [lema de los dos extremos](../virtual-tres/EXTREMOS.md). Ambas cargas están a lo sumo `⌊m/2⌋`, la suma cumple la cota y hay al menos `m−1` columnas positivas por la suma total de parejas BB. Las AA están entre los extremos. Colocá el lugar nulo de YZ en la posición mediana de las AA y borrá X primero, seguido del mayor y del menor entre Y y Z. Abrí de la forma indicada arriba. Ambas clases extremas pesan al menos B tanto en las tres primeras filas como en las ordinarias.

Cada lista se ordena por carga creciente. En cada pared se recorren los excepcionales según el orden de pivotes, fusionando con B el propio de la lista. Los otros dos están sueltos: las dos parejas no alojadas impiden una AA en las familias correspondientes. Los primeros tres pedidos tienen exceso cero o B. Entre las alturas posteriores, los únicos índices perdidos son los pares hasta el doble de la carga máxima de la lista. Ambas paredes se pegan como en [CW″](../../avances-2026-12-05/cubrimiento/RESULTADO.md). ∎

## Control de ideales completos

[control.py](control.py) genera incidencias originales por emparejamientos, obtiene las tablas con Z3 y comprueba explícitamente las inclusiones entre escaleras y el pegado de las paredes. Compara cada ideal, grado por grado, con el vector de Tutte de las incidencias originales. Los ensayos de compactación construyen primero otro reparto virtual dentro de cada peso y lo contrastan con la geometría original.

Pasaron 80 ideales y 1.469.276 monomios, con 16 casos por régimen: excepciones pesadas, excepciones livianas, compactación, una pared y dos paredes. Hubo ocho casos con a lo sumo dos ordinarios, 156 paredes pegadas y tres aperturas para devolver fichas prestadas. Los dos órdenes de las parejas externas se ejercitaron 35 y 45 veces. Se usó la cuenta exacta por rectas en 50 casos y la enumeración de soportes en 30.

Para reproducir desde esta carpeta mediante la cola: `python3 -B control.py --casos 80 --consulta-ms 3000 --tope 100`. El resumen quedó en [control.log](control.log).
