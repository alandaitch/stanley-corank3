# Tres puntos dobles y subdivisión de las demandas

**Teorema.** Sea $N$ de rango tres, con tres clases dobles y las demás unitarias.
Sea $J+2$ la segunda mayor masa de recta, contando empates.
El dual satisface Stanley para $J=9,10$.
Junto con los [casos anteriores](CRONOLOGIA_DE_TRES_DOBLES.md), esto cubre toda segunda masa desde once.
También alcanza tener al menos 62 puntos unitarios, cualquiera sea la segunda masa.
La dilatación común preserva ambos resultados.

## De los puntos a intervalos enteros

Partimos de [las tablas de tres testigos](GRADOS_EN_TRES_RECTAS.md).
Usamos su notación $k,K,e,H,c,V$ y la [cronología previa](CRONOLOGIA_DE_TRES_DOBLES.md).
Todo posible fallo necesita $U$ prefijos regulares, con longitudes no crecientes $q_1,\ldots,q_U$.
Las cotas de oferta superior e inferior ya demostradas son $u^+_{ti},u^-_{ti}$.
En ellas se usan los extremos corrientes de los prefijos y el número de filas disponibles.
Para obligar al nivel $i$ en la ronda $t$, basta $R_i\ge\sum_{s\le t}u^+_{si}$.
Cada nivel anterior también puede pagar cuando el inferior puede.
En efecto, las necesidades positivas decrecen estrictamente y las ofertas decrecen hasta una unidad.
Se permite el empate entre ofertas máximas.
Si el nivel hubiera salido antes, su pago final habría sido menor que su oferta.
Eso contradiría la desigualdad acumulada. La recíproca necesaria para cobrar es
$R_i\ge\sum_{s\le t}u^-_{si}$ si $q_t\ge i$.

Acotamos simultáneamente $q_t$, las demandas, sus diferencias y el área exacta
$2R_1+R_2+\cdots+R_J=kK+\binom k2-e+1-c$.
Cada intervalo se estrecha aislando una variable en una igualdad o desigualdad necesaria.
Un prefijo ausente impone $R_i<\sum_{s\le t}u^+_{si}$.
Probamos cada posible segundo prefijo si quedan al menos dos rondas.
El primer prefijo impone $R_q\ge k$ y $R_{q+1}<k$ cuando $q<J$.
Una segunda relajación lineal puede usar las nuevas cotas sobre $R$.
Nunca se exige una ronda posterior al fallo buscado.
Este [cálculo](cronologia_acoplada.py) reduce 133 quíntuplas a 59 para $J=10$.
El [control independiente](../geometry/rev_cronologia_acoplada.py) reproduce las 59.
Contrastó además 6.614 trazas. [Registro](../geometry/rev_cronologia_acoplada.log)

Ahora fijamos las dobles de las dos primeras rectas testigo.
Agregamos como tercera una recta pura máxima cuando ambas son mixtas.
Enumeramos todo cruce unitario compatible de las testigo, incluyendo concurrencia y disjunción.
Los puntos se dividen en celdas por su pertenencia simultánea a esas rectas.
Cada doble forma otra celda individual.
Una recta restante toma hasta un punto de cada testigo.
Los unitarios fuera de las testigo pueden aportar varios puntos a la misma recta.
Enumeramos esos vectores $v$ de cardinalidades y acotamos sus multiplicidades $x_v$.
Para celdas distintas, el conteo exacto de parejas usa $v_i v_j$.
Para una misma celda, usa $\binom{v_i}2$.
Restamos las parejas ya cubiertas por testigos y fijamos la cantidad total de puras.

Si un unitario tiene grado puro $d$, aporta $\binom d2$ parejas de rectas puras.
Toda pareja se cuenta a lo sumo una vez.
En cada celda agregamos las cotas lineales $\binom d2\ge td-\binom{t+1}2$, para enteros $t$.
Las cotas inferiores de grado son las del [conteo geométrico](GRADOS_EN_TRES_RECTAS.md).
Con dos testigos de dos dobles se usan además
[las dos desigualdades de bloqueadores](../geometry/REVISION_BLOQUEADORES_Y_COBRO.md).
El [modelo de celdas](particion_por_testigos.py) certifica cotas duales con enteros.
Usa el mismo argumento multiplicativo de la cronología previa.
[Verificación directa en 287 espacios](particion_reales.log) · [Auditoría geométrica](../geometry/rev_bloqueadores_y_proyecciones.log)

Sea $n_m$ la cantidad de secundarias de masa $m$, para $3\le m\le J+2$.
Las testigo secundarias se suman al inventario de rectas variables.
Para cada $m$ conservamos cotas inferiores y superiores de seis cantidades.
Son $n_m$, la cantidad, el primer momento y el área hasta $m$,
la cantidad desde $m$, y $R_{m-2}$.
Los pesos del momento y del área son $s-2$ y $\binom s2-1$.
Esas [proyecciones](proyectar_histogramas.py) dejan siete cajas con $V\ge87$ y 47 con $V\le86$.
Cada espacio pendiente pertenece al menos a una caja.
Los intervalos pueden contener histogramas de incidencia inexistente.

## Cómo un testigo paga un rectángulo entero

Una cadena legal contiene enteros positivos decrecientes, con empates permitidos sólo en $k$.
La primera etiqueta usa dos filas del tablero. Las restantes usan una cada una.
Ninguna etiqueta puede exceder la capacidad asignada.
Fijada una cadena $c$, su última etiqueta puede bajar hasta cero.
Cada etiqueta interna $c_i$ puede bajar hasta $\min(k,c_{i+1}+1)$.
Todas esas elecciones son independientes si usamos las etiquetas originales en las cotas inferiores.
Incluso al aumentar una elección inferior hasta su valor original, el orden sigue siendo legal.
Un cero final se elimina; una cadena sin etiquetas se descarta.
Las mismas filas alcanzan porque ninguna etiqueta subió.

Sea $u_i$ el total original en cada posición.
Sea $s_i$ la suma de todas las disminuciones permitidas en esa posición.
Cualquier entero entre cero y $s_i$ es suma de disminuciones permitidas en las cadenas.
En efecto, una suma de intervalos enteros consecutivos vuelve a ser un intervalo consecutivo.
Por independencia entre posiciones, el testigo cubre todo el rectángulo $[u-s,u]$.

Para aplicar el lema escribimos $n_{i+2}=R_i-2R_{i+1}+R_{i+2}$.
Tomamos $R_{J+1}=R_{J+2}=0$. Las seis proyecciones son ahora desigualdades lineales enteras.
Agregamos el área exacta y $R_J\ge1$.
Aislamos cada coordenada con aritmética entera y repetimos hasta estabilizar los límites.
Se descartan cajas vacías. En las demás intentamos construir cadenas para su esquina superior.
El programa controla directamente el orden de etiquetas, sus sumas y las capacidades.
Al cubrir todas las anchuras con el lema anterior, acepta el rectángulo.
En otro caso parte un intervalo en dos intervalos enteros consecutivos, disjuntos y exhaustivos.
Al alcanzar un límite de búsqueda declara ese cálculo pendiente.
Una prueba completa requiere cero pendientes.

Para las siete cajas altas se cobraron directamente 49.734.598 perfiles.
Para las otras 47, la [subdivisión](subdividir_demandas.cpp) visitó 1.235.183 nodos, sin pendientes.
Un [conteo independiente](../geometry/rev_cajas_proyectadas.cpp) reunió 8.143.269.299 perfiles en estas últimas.
Las cajas pueden solaparse; los conteos expresan ocurrencias.
El segundo programa cobró una muestra de 4.071.660 de esos perfiles.
También cotejó las siete cajas altas.
Otro [control](../local/rev_subdividir_demandas.py) invirtió triangularmente el histograma.
Contrastó 7.944 proyecciones y conservó los 191 puntos admisibles de su enumeración.
[Registro alto](arriba_10_alta.log) · [Registro completo bajo](cobertura_r10_baja.log) · [Auditoría aritmética](../local/rev_subdividir_demandas.log)

Cada vector retenido admite entonces cadenas, convertibles en un ideal puro por la prueba original.
Esto cubre $J=10$.
Para $J=9$ la misma [cronología](acoplamiento_seguro_9.log) deja 202 quíntuplas.
Sus [proyecciones](proyeccion_9.dat) producen 239 cajas.
La primera pasada certifica 180. La segunda cubre las 59 restantes.
[Primer registro](cobertura_r9.log) · [Resolución de las 59](cobertura_r9_segunda.log)
Para $J=8$ la [cronología](acoplamiento_seguro_8.log) deja $V\le61$.
Para $J\le7$ las [tablas previas](rondas_con_grados.log) dan $V\le54$ en los casos abiertos.
El [caso $J\ge11$](CRONOLOGIA_DE_TRES_DOBLES.md) completa la afirmación sobre $V$. $\square$

La [receta de reproducción](reproducir_subdivision.py) vuelve a formar las proyecciones con la opción
`--proyecciones`. Sin esa opción, verifica directamente los dos barridos.
