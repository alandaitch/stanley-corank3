# Cinco puntos en posición general fuera de L

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema (por cómputo).** Sea `N` un matroide simple de rango tres con una recta `L`. Si `R = N ∖ L` tiene cinco puntos y ninguna terna de `R` es colineal, entonces hay una pila anidada de un eje para todo vector de pesos enteros positivos. Es la Conjetura A literal en este caso. La cantidad de puntos libres de `L` y sus pesos son arbitrarios.

## El recuento completo

Los certificados de [L5, §§5 y 7](../../avances-2026-12-05/cubrimiento/RESULTADO.md) dan 12.350 cámaras de `gp5`. La [revisión de hoy](../revision/INFORME.md) volvió a enumerarlas. Una cámara fija las incidencias y un orden débil de pesos de `R`, salvo simetría.

| Origen de las pilas de un eje | Cámaras | Comprobación |
|---|---:|---|
| L5 con sólo recta fija | 12.049 | Verificación independiente de L5 |
| [Segunda ronda, §9.2](../../avances-2026-12-05/un-eje/RESULTADO.md), incluido `175 40123` | 299 | Revisión independiente de las 299. Hay 16.696 construcciones finales y 135.339 pilas explícitas |
| [175 01234](../libres/RESULTADO.md) | 1 | 228 construcciones extensibles y 3.639 pilas explícitas |
| [175 01243](cert_gp5_175_01243.json.gz) | 1 | 297 construcciones extensibles y 3.502 pilas explícitas |

Las últimas tres filas reemplazan las 301 cámaras donde el certificado de L5 usaba algún pelado de tres ejes. En esas filas [RL5g](../../avances-2026-12-05/recta-liviana/RESULTADO.md) cubre el caso donde todos los anfitriones pesan a lo sumo la mediana de los cinco pesos de `R`. En las 12.350 cámaras de ese teorema ya se había [repetido la consulta con otra fórmula](../../avances-2026-12-05/un-eje/revision_uneje_INFORME.md). En la región donde algún anfitrión pesa al menos la mediana se aplican los certificados de la tabla. Se incluyen las igualdades.

Todas las pilas usadas en la tabla borran sólo `R` o empiezan en `L`. El [Teorema E2, §2](../../avances-2026-11-30/herramientas/RESULTADO_2.md) agrega los puntos libres de a uno. En el primer caso agrega una clase suelta al principio de todas las filas. En el segundo antepone el punto libre a la pila y descompone los rayos de la primera fila en puntos sueltos. Esto prueba el enunciado. ∎

## Cómo cerró 01243

Los puntos de la configuración 175 son `r0,…,r4` y siete anfitriones. Los tres primeros hospedan `01|23`, `02|13` y `03|12`. Los cuatro siguientes hospedan `04`, `14`, `24` y `34`. En esta cámara los pesos satisfacen `x0 ≥ x1 ≥ x2 ≥ x4 ≥ x3`, con `xi = a(ri)`. La ventana de una transición es el peso del pivote siguiente.

El [parcial anterior](../../avances-2026-12-05/un-eje/largo/c175_01243.json.gz) acumulaba 254 pilas P1 distintas. Una [sola pila](rayos.py) cubre sus 254 muestras. Primero borra los cuatro anfitriones privados y mueve la ficha 4 hacia la derecha. Después borra los tres anfitriones de dos pares. El [control independiente](../libres/REVISION_RAYOS.md) da la prueba de sus 26 cortes con testigos uniformes. Esa coincidencia en las muestras motivó el cambio de búsqueda. La prueba de cobertura usa las regiones enteras.

La [búsqueda de cadenas](cadena.py) permite cualquier orden de los siete anfitriones y de sus rayos. La clase de puntos restantes de `L` va al final cuando existe. Para pasar de una fila a otra se toma, para cada corte pedido, el menor corte anterior que lo alcanza. Debe quedar a distancia a lo sumo la ventana. En la fila anterior el total de `R` siempre es un corte propio. Si la siguiente también lo pide, coincide. El estado de la búsqueda consta del último anfitrión, su orden de rayos y el conjunto de anfitriones pendientes.

Tras el último anfitrión se borra `r0`, de peso máximo. Se recorren los rayos de esa última fila en orden, quitando `r0` y abriendo los pares en puntos sueltos. Se sigue borrando en ese orden hasta dejar dos puntos. Para ver la transición a `r0`:

- Un corte al final de un rayo conserva el corte anterior o baja en `x0`.
- Si se parte un par antes del rayo de `r0`, el final del par da un testigo. La diferencia es el peso de su segundo punto, a lo sumo `x0`.
- Si se parte un par después del rayo de `r0`, sirve el comienzo del par. La diferencia es `x0` menos el peso del primer punto del par.
- En el rayo de `r0` queda a lo sumo un punto. Los demás pasos de la cola quitan la primera clase de la fila anterior.

En los dos casos de partición el testigo es interior. Antes de `r0` falta al menos su rayo y después de `r0` ya se recorrió al menos ese rayo.

Se conservaron 216 construcciones extensibles OM, LF e IR del parcial anterior. Se añadió la pila de rayos, 59 OM y LF de dos búsquedas auxiliares y 21 cadenas obtenidas en los huecos restantes. Cada una de las 22 cadenas de rayos se guarda como una pila explícita G1. El certificado final contiene 104 OM, 167 LF, 4 IR y 22 G1.

## Reproducción

Desde la raíz, con Python y z3, sin `-O`. En la Mac usá la cola. Los programas tienen tope. `COLA` identifica el programa de la cola.

```sh
python3 "$COLA" --gb 1 --nombre gp175 -- python3 -B avances-2026-12-07/gp5/verificar.py
python3 "$COLA" --gb 1 --nombre auditar175 -- python3 -B avances-2026-12-07/revision/verificar_sec9.py archivo avances-2026-12-07/gp5/cert_gp5_175_01243.json.gz avances-2026-12-07/libres/cert_gp5_175_01234.json.gz --extensible --tope-total 600
```

[El control propio](verificar.py) coteja las 216 semillas, regenera las 21 cadenas finales, comprueba clases y muestras y pide a z3 un punto fuera de todas las regiones. El [verificador independiente](../revision/verificar_sec9.py) reconstruye las clases por dependencia de ternas. Usa las dos dimensiones de cada caja y propaga las opciones hacia atrás. Ambos obtuvieron `unsat`. [Registro de las cámaras finales](../revision/gp5_nuevas.jsonl). Los dos dependen de z3, del criterio de anidamiento y del teorema de la pila. La verificación de L5 se reutiliza para las 12.049 cámaras originales.
