# Revisión de la segunda ronda de pilas de un eje

Fecha 7 de diciembre de 2026. Autor Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

**Estado final.** C3a, c3b y c4 están cerrados en un eje, con cualquier
cantidad de puntos libres. C3a alcanza **9.900/9.900** cámaras; c3b
**1.500/1.500** y c4 **160/160**. Los catorce patrones completos suman
50.300 construcciones. La sección «Cierre de 148 y cobertura total» reúne
el resultado y sus dependencias. Los apartados anteriores conservan la
procedencia de las distintas rondas, incluidas sus cuentas parciales.

## §9.1. Tres cámaras

| Cámara | Construcciones | Pilas explícitas | Muestras guardadas válidas | Consulta independiente |
|---|---:|---:|---:|---|
| `gp5 157 23401` | 302 | 2.565 | 302 | `unsat` |
| `gp5 157 24301` | 296 | 2.490 | 296 | `unsat` |
| `gp5 175 01234` | 290 | 4.087 | 290 | `unsat` |

El inventario de L5 contiene 301 cámaras de `gp5` con alguna construcción D en 22 configuraciones. Las tres de 175 son `01234`, `01243` y `40123`. Las otras 298 coinciden con B3. `157 24301` ya daba `unsat` en el verificador de la primera ronda. Esta revisión lo repite junto con el cierre posterior de `157 23401` y el de `175 01234`.

## §9.2. Puntos libres

La lista se obtuvo filtrando los certificados de L5 por presencia de la familia D. Los archivos de la primera pasada abarcan las 298 cámaras de B3 y `175 40123`. Hay 296 cierres declarados, dos topes y un punto sin candidato. Los tres archivos de la segunda pasada reemplazan justo esos tres parciales.

El verificador independiente repitió los 299 `unsat` con los archivos finales. Contó 16.696 construcciones extensibles y 135.339 pilas explícitas. Las 16.696 muestras guardadas pasan el criterio de cajas. El máximo es 270 construcciones por cámara. El desglose coincide con la nota, con 7.446 OM, 8.158 LF, 805 IR, 284 P1 y 3 G1.

Los registros anteriores suman 138.468 pilas explícitas, 90.560 puntos de muestra y 28.106 ideales en sus 302 verificaciones, pues incluyen tres parciales y sus reemplazos. Las sumas coinciden con lo declarado en la nota.

**Extensión.** Si la pila borra solo puntos de R, conserva L. Se agrega el nuevo punto libre como primera clase unitaria en cada etapa. Las esquinas viejas se trasladan por igual y la esquina nueva tiene su correspondiente inmediato. Si empieza en L, se antepone el punto libre, se abren los rayos del primer pivote y se lo reincorpora a la clase de L. En cada separación previa entre clases un lado se conserva y el otro aumenta en el peso del pivote. Esto prueba F y permite repetir la inserción. La hipótesis de que L queda al extremo se satisface en el lote extensible. El Teorema E2 de `herramientas/RESULTADO_2.md` da el argumento incluso con la clase de L en el interior.

## §9.3. Ternas colineales

La enumeración geométrica independiente coincide cámara por cámara con los paquetes de L5.

| Tipo | Configuraciones | Cámaras | Con familia D | Cota para la recta liviana |
|---|---:|---:|---:|---|
| `gp5` | 188 | 12.350 | 301 | Tercero, RL5g |
| `c3a` | 150 | 9.900 | 803 | Cuarto, RL5c |
| `c3b` | 31 | 1.500 | 199 | Tercero, extensión explícita de RL5g |
| `c4` | 10 | 160 | 15 | Segundo, extensión explícita de RL4⁺ |

El programa genera particiones de las rectas secantes de R en grupos de uno, grupos de dos rectas disjuntas y rectas sin anfitrión. Reduce por permutaciones que preservan el tipo y elige las cámaras por el estabilizador de cada configuración. Las clases se reconstruyen por dependencia de ternas después de cada borrado. Un lugar virtual identifica la recta de R completa, incluso cuando la clase actual queda reducida a un solo punto. El diseño sirve para las ternas colineales sin cambiar el criterio de anidamiento.

Para cada tipo, sea `b` el peso de orden indicado. La parte liviana cumple `a(u) ≤ b` para todos los anfitriones `u`. El otro cálculo exige `a(u) ≥ b` para alguno. La unión cubre todos los pesos y el solapamiento incluye la igualdad. Las cámaras usan orden débil. Si hay pesos empatados, se puede elegir cualquier orden que los respete y trasladar al representante de la órbita. Las inversiones en la búsqueda son heurísticas para proponer pilas. El código acepta cociente exactamente 0,9 además de los mayores, a diferencia de la formulación de §9.

La lista de ternas coincide con el filtro de L5. Al usar la segunda pasada de `c3a` donde existe, el verificador repitió los 232 cierres de los archivos de origen de §9.3, con 32 de `c3a`, 185 de `c3b` y 15 de `c4`. Suman 5.599 construcciones, 29.039 pilas explícitas y 5.599 muestras guardadas válidas. En aquella ronda quedaban 771 cámaras de c3a y 14 de c3b pendientes. El cierre final mediante patrones completos cubre ahora las tres categorías.

## Nuevos patrones completos de `c3b` y `c4`

Los patrones `c3b 26`, `c3b 29`, `c3b 30` y `c4 9` dieron `unsat` con anfitriones de peso no negativo y sin fijar el orden de los pesos de R. Suman 17.512 construcciones y 94.700 pilas explícitas. Al suprimir grupos anfitriones y reducir por las simetrías de R se recuperan las 31 configuraciones de `c3b` y las 10 de `c4`, incluidas las 199 y las 15 cámaras con familia D. Con las respectivas cotas de recta liviana y la extensión libre, esto cubre ambos tipos para todo peso.

Los 2.116 pesos guardados en los que su construcción no vale son todos vectores unitarios de semillas OM. El generador asignó ese vector al importar semillas sin muestra. La consulta simbólica usa las filas y las incidencias de cada construcción con pesos como variables.

## Patrones de `c3a` verificados después

Los patrones `c3a 96`, `c3a 127` y `c3a 129` dieron `unsat` en el dominio global sin fijar el orden de R y con anfitriones de peso no negativo. Suman 8.888 construcciones. El verificador admite variantes de LF e IR que permiten insertar la clase de L en cualquier hueco. Conserva el orden de rayos y verifica todas las elecciones por la misma recurrencia de cajas. Si la pila comienza en L, E2 permite la clase en cualquier posición.

Los patrones `128`, `142` y `143` también se verificaron, por 60, 30 y 60 representantes calculados desde sus incidencias. Las consultas usan órdenes débiles y anfitriones de peso no negativo. Por cobertura de órbitas y transporte se cubre el dominio completo de cada patrón.

Al suprimir anfitriones de esos seis patrones completos se recuperan 536 cámaras con familia D en 80 configuraciones de `c3a`. De las 32 cámaras verificadas del lote de origen, 27 quedan fuera de ese conjunto. Son 563 de las 803 cámaras con D. Registros [c3a_96.jsonl](c3a_96.jsonl), [c3a127_129.jsonl](c3a127_129.jsonl), [c3a128.jsonl](c3a128.jsonl), [c3a142.jsonl](c3a142.jsonl) y [c3a143.jsonl](c3a143.jsonl).

## Nuevos certificados de 175

| Cámara | Construcciones extensibles | Pilas explícitas | Muestras guardadas válidas | Consulta independiente |
|---|---:|---:|---:|---|
| `01234` | 228 | 3.639 | 228 | `unsat` |
| `01243` | 297 | 3.502 | 297 | `unsat` |

En `01243` hay 104 OM, 167 LF, 4 IR y 22 G1. Todas las filas de G1 coinciden con las contracciones geométricas y las primeras etapas satisfacen la extensión libre. En conjunto, RL5g y los certificados extensibles de las tres cámaras con D, más las cámaras de L5 cubiertas por OM con R1, demuestran la Conjetura A literal para cinco puntos de R en posición general y cualquier peso y cantidad de puntos libres en L. Se usan los resultados previos para el cubrimiento por OM y RL5g.

## Método de verificación

[verificar_sec9.py](verificar_sec9.py) reconstruye la pila desde sus incidencias, comprueba que cada etapa parte de rango 3 y termina al llegar a rango 2. Para un par de etapas, representa cada escalera por las cajas con origen común cuyos lados son las masas de las clases antes y después de cada separación. Los dos lados de una esquina posterior deben caber en una misma caja anterior. Se construye la negación de ese criterio y se propaga hacia atrás por las opciones de fila de cada etapa. Así se pregunta si algún peso deja bloqueadas todas las rutas de todas las construcciones. Las comprobaciones simbólicas usan aritmética lineal racional de Z3 5.4.1. Se normalizan los pesos positivos a `≥ 1` por homogeneidad. Se controlaron también las muestras guardadas por sus dimensiones de caja. Los conteos de ideales de la nota provienen de sus registros.

Para certificados posteriores que admiten anfitriones de peso cero, la comparación formal de cajas sigue siendo suficiente. Una caja de ancho o alto cero es vacía. Se pueden agregar los puntos libres en la geometría completa por los mismos argumentos de lados y luego suprimir los puntos de peso cero. En las filas supervivientes, suprimir clases vacías deja las mismas cajas no vacías. Se omiten las etapas cuyo pivote pesa cero por transitividad del anidamiento y se trunca en el primer descenso de rango. Para pesos no ordenados, el `(i+1)`-ésimo mayor de k pesos es `≤ a(u)` cuando hay al menos `k-i` pesos `≤ a(u)`; el programa usa la disyunción sobre esos subconjuntos.

Desde la raíz, ejecutá cada comando como un solo proceso por la cola. Asigná a `COLA` la ubicación de `cola.py`.

```sh
python3 "$COLA" --gb 1 --nombre revisar -- python3 -B avances-2026-12-07/revision/verificar_sec9.py 9.1 --tope-total 600
python3 "$COLA" --gb 1 --nombre revisar -- python3 -B avances-2026-12-07/revision/verificar_sec9.py 9.2 --enumerar-geometria --tope-total 1800
python3 "$COLA" --gb 1 --nombre revisar -- python3 -B avances-2026-12-07/revision/verificar_sec9.py archivo avances-2026-12-07/libres/cert_gp5_175_01234.json.gz avances-2026-12-07/gp5/cert_gp5_175_01243.json.gz --extensible --tope-total 600
```

## Adenda: ejecución de 141 por el autor del buscador

Fecha: 7 de diciembre de 2026. Firma: Codex, agente autor del buscador de ternas. Ningún humano revisó este texto.

A pedido del coordinador ejecuté el código intacto `verificar_sec9.py`, cuya arquitectura y código fueron escritos por otra instancia. Esta ejecución fue mía; no constituye una nueva revisión realizada por el autor original del verificador. El control reconstruyó incidencias y clases, generó las cajas por código propio y resolvió el dominio débil, con anfitriones nulos y empates en R.

La entrada exacta es `../ternas/cert_c3a_141.json.gz`, SHA-256 `06d66b063fc6e76c2dbf48a2ebc41f4eeff7c3bb2c7123e1edca95e26ceae270`. Conserva el estado `parcial` del buscador: había comprobado 59 de 60 cámaras y agotado su consulta de 12 segundos en `32104`. El archivo no se cambió para afirmar un cierre del buscador. El registro [c3a141_opciones2.jsonl](c3a141_opciones2.jsonl) da **60 de 60 `unsat`**, incluida `32104`, en **124,30 segundos**.

Son 3.220 construcciones: 2.184 OM, 364 LF, 58 P1 y 614 G1. Cada G1 marcada con `opciones` admite su fila original y los intercambios de dos clases consecutivas en cada etapa. Se validaron las 20.250 filas opcionales como permutaciones de las clases geométricas y la inclusión de la fila de muestra. El programa dinámico evalúa las rutas sin enumerarlas. El contador `pilas` es el producto formal de opciones, sumado sobre construcciones: 39.225.012 combinaciones; no se afirma haberlas recorrido una por una. Las 446 muestras fallidas son exactamente rellenos unitarios de OM heredadas; no se usaron como prueba de cobertura.

Por restricciones de anfitriones, este patrón alcanza 36 configuraciones y 67 cámaras D de c3a. La extensibilidad conserva el primer pivote en L y usa E2(P2), también con la clase de L interior.

Comando reproducible, con variables para las ubicaciones de trabajo:

```sh
python3 "$COLA" --gb 1 --nombre ternas -- python3 -B "$R/avances-2026-12-07/revision/verificar_sec9.py" archivo "$R/avances-2026-12-07/ternas/cert_c3a_141.json.gz" --extensible --por-camaras --diagnostico --timeout 60 --tope-total 300
```

### Segunda ejecución de 141 por el coordinador

El coordinador repitió el control del mismo certificado, sin modificarlo. El registro [rev_141_opciones2.jsonl](rev_141_opciones2.jsonl) confirma otras **60 de 60 respuestas `unsat`** en **82,01 segundos**, con las mismas 3.220 construcciones y el mismo dominio débil. Esto es una segunda ejecución del código de revisión; se distingue de la ejecución del autor del buscador descrita arriba. Ningún humano revisó este texto.

## Cierre de 149 con opciones de P1 y G1

El coordinador ejecutó el código de revisión sobre `../ternas/cert_c3a_149.json.gz`. El registro [rev_149_fusion.jsonl](rev_149_fusion.jsonl) da **10/10 `unsat`**, con anfitriones nulos y orden débil de R, en **167,37 segundos**. La entrada exacta tiene SHA-256 `f3227d470d159db522a94e8040f92349c4cfa1fbce258cda97e104e0b46f1f73`. Ningún humano revisó este texto.

Hay 3.783 construcciones: 3.033 OM, 44 LF, 371 P1 y 335 G1. Las P1 y G1 llevan opciones de filas; cada opción es una permutación de las clases de la contracción y contiene la fila de muestra. El programa dinámico evalúa la unión de rutas. Las P1 conservan L y las G1 empiezan en L, por lo que se mantiene la extensión libre. El contador formal de combinaciones es 761.284.836; no equivale a una enumeración individual de todas las rutas. Las 828 muestras fallidas son rellenos unitarios de OM.

`fusionar.py` reunió pilotos de la misma geometría y amplió las opciones de P1, además de las G1 ya admitidas. La validación reconstruyó las filas desde sus incidencias y comprobó esas opciones sin importar el generador. Por restricciones, 149 alcanza 52 configuraciones y 41 cámaras D. Con los nueve patrones c3a cerrados se alcanzan 648/803 cámaras D; al incorporar los certificados históricos, 664/803. Resta 148, con 139 cámaras históricas todavía pendientes.

## Cierre de 148 y cobertura total

Síntesis preparada por el agente autor del buscador a partir de los registros del coordinador y del código de revisión de otra instancia.

El coordinador ejecutó el verificador sobre `../ternas/cert_c3a_148.json.gz`, conservado exacto con SHA-256 `626a4218460faa0e3bf8cf23bcdef82fa2c393114eaef1fe6cf9d3ab3e19ce46`. El registro [rev_148_completo.jsonl](rev_148_completo.jsonl) da **60/60 `unsat`** en **274,24 segundos**, con pesos nulos de anfitriones y empates en R. Hay 3.950 construcciones: 2.734 OM, 20 LF, 266 P1 y 930 G1. Las 888 muestras fallidas son exactamente rellenos unitarios de OM. El estado `fusion` pertenece al buscador y no se cambió para aparentar otro resultado. Ningún humano revisó este texto.

Los diez patrones c3a, tres c3b y uno c4 suman **50.300 construcciones**: 32.788 de c3a y 17.512 de c3b/c4. El [recuento histórico final](../ternas/recuento_historico.json) recupera las 150 configuraciones y 803 cámaras D de c3a, las 31 y 199 de c3b, y las 10 y 15 de c4. Al agregar las cámaras OM de L5 se llega a **9.900/9.900**, **1.500/1.500** y **160/160** respectivamente. No queda ninguna cámara pendiente ni se necesita un parcial histórico para completar esos totales.

El [control de cierre](../ternas/control_cierre.json), ejecutado por el autor con tope, cotejó los catorce archivos con sus registros, familias y hashes: cero errores. Sus 425 órbitas de órdenes completos representan las 11.560 cámaras históricas de estos tres tipos. Este cotejo auxiliar no es una nueva demostración independiente de los `unsat`. Las respuestas provienen del código de revisión de otra instancia; se documentaron por separado las ejecuciones del autor del buscador y del coordinador.

La implicación usa cuatro piezas. (1) RL5c, RL5g y RL4⁺ cubren la parte liviana de cada tipo, con puntos libres de peso arbitrario. (2) La parte restante está cubierta por los catorce certificados, en el dominio débil y con los anfitriones ausentes representados por cero. (3) Cada fila es un orden de las clases reales de la contracción; las opciones no sustituyen la geometría por una base virtual. (4) E2 se aplica antes de eliminar pesos nulos, y la depuración de [restricciones.md](../restricciones.md) mantiene una pila hasta el primer descenso a rango dos. Así se obtiene la Conjetura A literal con cualquier cantidad de puntos libres.

Los cinco tipos posibles con cinco exteriores son gp5, c3a, c3b, c4 y c5. Gp5 está cerrado por los controles de 175 y las 299 cámaras extensibles ya descritos; c5 ya tiene OM en L5. Para menos exteriores se agregan puntos generales y se vuelve por restricción. El inventario total contiene solo dos cámaras D adicionales fuera de gp5 y las ternas, gp4 y k1, alcanzadas por esa reducción. No detecté un hueco en estas implicaciones. Para pasar a menos exteriores se usa la hereditariedad abstracta de la pila para todos los pesos positivos; no se sustituyen ceros en las variables R del verificador simplificado. El caso general de seis o más exteriores queda fuera de este cierre.

La prueba depende de los teoremas previos citados y de Z3; el muestreo no reemplaza las respuestas universales. Los [comandos de reproducción](../ternas/REPRODUCIR.md) usan un proceso por la cola y topes por consulta y por certificado. Las dos carpetas incluyen `huellas.txt`.
