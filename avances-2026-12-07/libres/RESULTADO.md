# La cámara 175 01234 con puntos libres

7 de diciembre de 2026. Autoría de Codex a pedido de Alan Daitch. Ningún humano revisó este texto.

**Resultado por cómputo.** Para la configuración 175 de `gp5`, con `a(r0) ≥ a(r1) ≥ a(r2) ≥ a(r3) ≥ a(r4)`, hay una pila anidada de un eje para todos los pesos enteros positivos y cualquier cantidad de puntos libres agregados en la recta `L`. Es la Conjetura A literal para esta cámara. La pila puede depender de los pesos.

El [informe previo, §9](../../avances-2026-12-05/un-eje/RESULTADO.md) cubría esta cámara sin agregar puntos libres. De sus 290 construcciones conservé las 220 que ya admitían extensión y agregué ocho. El resultado no requiere extender las 70 restantes.

## 1. Cobertura

Los puntos de `R` son `r0,…,r4`. En `L`, los anfitriones `u0,u1,u2` corresponden respectivamente a los pares de rectas `01 y 23`, `02 y 13`, `03 y 12`. Para `0 ≤ i ≤ 3`, el anfitrión `u(i+3)` corresponde a `i4`. Un punto libre de `L` no está en ninguna recta determinada por dos puntos de `R`.

Si todos los anfitriones pesan a lo sumo `a(r2)`, se aplica [RL5g](../../avances-2026-12-05/recta-liviana/RESULTADO.md). Para el resto se cubre la región, ligeramente más grande, donde algún anfitrión pesa al menos `a(r2)`.

[El certificado](cert_gp5_175_01234.json.gz) contiene 72 OM, 3 P1, 151 LF y 2 IR. Las dos últimas familias empiezan aquí por un punto de `L`. En OM y P1 se borran solamente puntos de `R`. Las definiciones y los órdenes de los rayos son los del [informe previo, §2](../../avances-2026-12-05/un-eje/RESULTADO.md).

Para verificar cada transición a un pivote `q`, sean `X` e `Y` las uniones de clases de sendos prefijos propios no vacíos de las dos filas. Para cada `Y` se exige algún `X` con

```
a(X) ≥ a(Y)    y    a(Y ∪ {q}) ≥ a(X).
```

Es el Lema 4, pues `q` no pertenece a `Y`. En las etapas de `L` se permiten las dos posiciones extremas de la clase de `L`. Para cada fila el programa calcula la disyunción sobre las filas anteriores de la conjunción de su alcanzabilidad y la validez de la transición. Así una misma fila sirve tanto al llegar como al salir.

[El programa](cubrir.py) simplifica cada comparación por signos. Si los coeficientes originales en `R` son `c0,…,c4`, los coeficientes en las diferencias sucesivas de pesos y el último peso son las sumas parciales de los `c_i`. Los cuatro primeros parámetros son no negativos, el último y los pesos de `L` son positivos. Si todos los coeficientes son no negativos la comparación vale. Si son no positivos y alguno de los parámetros estrictamente positivos tiene coeficiente negativo, falla. Las demás comparaciones pasan a z3. Esto incluye los empates.

La conjunción de la cámara restringida y las negaciones de las 228 regiones dio `unsat` sobre los reales. Cada construcción se extiende por el [Lema de puntos libres de OM y P1](../../avances-2026-12-05/cubrimiento/RESULTADO.md) o por el [Lema F](../../avances-2026-12-05/un-eje/RESULTADO.md). Con RL5g queda cubierta la cámara entera.

## 2. Controles y reproducción

- El programa validó las 3.639 pilas explícitas, el tipo de extensión y la muestra guardada en cada construcción.
- El verificador anterior `verificar_lote.py`, que expande todas las pilas y escribe directamente las desigualdades, repitió `unsat`. Dio 0 errores de clases, 0 construcciones sin extensión y 0 fallas en 400 puntos, incluidos 73 ideales completos. Esta comparación comparte la lectura de las filas con el programa de búsqueda. Por sí sola no constituye una auditoría independiente.
- Otra búsqueda desde la misma semilla cerró con 229 construcciones y 3.671 pilas. El presupuesto en segundos para buscar candidatos puede cambiar la selección. La verificación del certificado depositado no busca candidatos.

SHA-256 del certificado de 228 construcciones

```
8a53ef588d21bba81a587d60b57571ab32b66a43257e16e12d06d0dbfb90f510  cert_gp5_175_01234.json.gz
```

Desde esta carpeta, con Python 3 y z3, sin activar la optimización de Python, se pueden ejecutar estos comandos. En la Mac de trabajo deben pasar por la cola. Para la búsqueda elegí un archivo que todavía no exista.

```sh
python3 -B cubrir.py verificar
python3 -B cubrir.py buscar "$W/libres/otra.json.gz"
python3 -B cubrir.py verificar "$W/libres/otra.json.gz"
python3 -B control_extension.py
```

La [revisión de la pila de rayos](REVISION_RAYOS.md) es una comprobación separada para la otra cámara. La cobertura de `01234` no usa esa pila.

## 3. Dos variantes de extensión

Estas observaciones no hacen falta para el certificado. Supongamos que `L` contiene al menos dos puntos originales. Todas las pilas son de un eje.

**Primera etapa en la recta.** El [Teorema E2, caso P2](../../avances-2026-11-30/herramientas/RESULTADO_2.md) ya da el Lema F incluso con la clase de `L` en una posición interior. Si la primera etapa borra `u ∈ L`, agregá un punto libre `f` y borralo primero. Para ordenar su fila, abrí en puntos sueltos cada rayo de `u` y reemplazá la clase `L ∖ {u}` por `L` en el mismo lugar. Cada corte pedido por la etapa de `u` tiene un testigo igual antes de esa clase o aumentado en `a(u)` después de ella. La nueva pila empieza otra vez en la recta. Se puede iterar.

**Masa libre suficiente.** Sea una pila que borra primero uno o más puntos de `R` y después un primer punto `u` de `L`. En la etapa de `u`, la clase de `L` debe ser primera o última. Sea `S` el conjunto de puntos de `R` todavía presentes al borrar `u`. Si los puntos libres nuevos tienen masa total `F ≥ a(S)`, existe una pila extendida. No se requiere posición general en `R`.

*Prueba.* Podemos suponer que la clase de `L` está al final. Reflejar simultáneamente todas las filas conserva la condición del Lema 4, pues cambia la diferencia entre testigo y corte de `d` a `δ−d` en una ventana `δ`.

Poné los libres nuevos, en el mismo orden, al principio de cada fila anterior a `u`. Son clases unitarias en el sentido de que cada una tiene un solo punto. En las transiciones entre esas filas los prefijos nuevos tienen testigo idéntico, y los viejos se desplazan en `F` en ambas filas.

Justo antes de `u` borrá todos los libres nuevos. Empezá por uno de peso máximo `m`. En cada una de estas etapas abrí los rayos de `u` en puntos sueltos de `S`, siempre en el mismo orden, y dejá la clase de la recta al final. Los cortes pedidos por el primer libre llegan hasta `a(S)`. En la última fila anterior, las sumas prefijas de los libres llegan a `F` con saltos de a lo sumo `m`. Son cortes propios porque les siguen las clases originales. El primer prefijo que alcanza cada corte pedido da un testigo en su ventana. Entre libres los cortes coinciden. Al pasar al pivote `u`, todos los cortes pedidos ya figuran entre las sumas prefijas de los rayos abiertos. Desde ahí se sigue con la pila original. Esto prueba la extensión.

[El control](control_extension.py) usó una pila válida en la muestra propia de cada LF e IR del certificado anterior de 290 construcciones. Agregó 1, 2 y 4 puntos libres. Pasaron 447 extensiones con inicio en `L` y 210 con inicio en `R`. En estas últimas se probó el umbral de masa o una masa mayor si la cantidad de puntos lo exigía.

El coordinador revisó por separado los argumentos de masa suficiente y la obstrucción de la sección siguiente a partir de las ventanas de cortes. El [informe independiente](../revision/INFORME.md) incluye la revisión simbólica del certificado principal.

## 4. Un límite para la extensión que conserva el orden

Hay una obstrucción incluso si se permite reordenar todas las clases. Considerá la novena construcción del [certificado anterior](../../avances-2026-12-05/un-eje/largo/c175_01234.json.gz). Los pesos en orden de índice son `(38,36,25,13,9)` en `R` y `(1,5,1,19,1,51,1)` en `L`. La pila borra `r0,r1,u5,r2,r3,r4`. En la transición `u5 → r2` la clase de la recta pesa 28, la ventana es 25 y la mayor clase siguiente pesa 19.

Agregá un libre de peso entero `F ≥ 17`. Supongamos que se conserva esa transición con el libre vivo y con los mismos puntos originales presentes. La clase de la recta ahora pesa `28+F`. Por el [Lema de núcleos, §6.11](../../avances-2026-12-04/w2-fichas/RESULTADO.md), ningún corte siguiente puede caer en el intervalo abierto de longitud `28+F−25 = F+3` que empieza en el borde izquierdo de la clase. Ese intervalo está dentro de la masa de la fila siguiente. Una sola clase de esa fila debe abarcarlo. La mayor clase pesa `máx(19,F) < F+3`, imposible.

Esto descarta mantener vivo el libre en ese paso. Se puede cambiar el orden de borrado. Por ejemplo, para `F ≥ 47` sirve la segunda variante de la sección 3. Queda abierta la extensión de una IR arbitraria que empiece en `R` para toda masa libre, permitiendo cambiar el orden de borrado.
