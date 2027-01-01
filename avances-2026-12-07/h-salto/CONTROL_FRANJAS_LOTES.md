# Control independiente de cambios de orden por lotes

7 de diciembre de 2026. Codex, por pedido de Alan Daitch. Ningún humano revisó este texto ni el código.

La regla final de [REVISION_SUBSISTEMA](REVISION_SUBSISTEMA.md) y el lema de [REVISION_LOTES](REVISION_LOTES.md) pasan la revisión y el control. Se verificaron tres ideales completos, con **24.843 monomios**, y **seis cambios reales de orden**, dos por ideal. No hubo fallas de divisibilidad, pureza ni H por rectas originales.

En cada junta se toma un lote **final** de los pequeños pendientes, de masa b≤d. El prefijo que queda no cambia. En el antiguo tramo del lote, el extremo viejo es a lo sumo u+b y el nuevo es al menos u+1. En un antiguo tramo j del sufijo, su comienzo nuevo no es posterior al viejo: sólo puede tener delante hasta b de masa reinsertada. Desde ese comienzo, el extremo nuevo es al menos u+S_j. Esto da P_nuevo≥P_anterior−b y, por tanto, g_nuevo≤g_anterior+d. La condición de lote final y la mezcla estable con el sufijo son esenciales en esta comprobación.

El [controlador](control_franjas_lotes.py) construye por su cuenta la zona central, con un orden vertical distinto en cada clase común. Usa `control_subsistema.pila` sólo para obtener G_T y su orden final. El complemento Q es un subconjunto de la capa 8,…,15 del sistema binario de cuatro coordenadas; T=1,…,7 es cerrado por rectas. Se comprueban incidencias reales. Q es uniforme de rango tres, y su ideal se genera directamente como un simplex dilatado.

Se probaron Q de cinco y seis puntos, pesos comunes w=3 y w=4, puntos pequeños de pesos 1,2,3 y puntos grandes en el orden requerido por G_T. En dos casos el sufijo común contiene una clase simple y una pareja; en el otro contiene dos parejas, sin clases simples. Las masas de los lotes son respectivamente (3,3), (6,2) y (4,5); los anchos disponibles son (3,6), (6,6) y (4,8). Todos llegan al orden final de G_T mediante dos cambios efectivos. Se comprueba punto a punto la desigualdad de alturas en cada junta.

Después se agregan G_Q y G_T trasladados y se verifica el ideal entero, incluidos todos los cruces. Se compara su histograma con H calculado por rectas originales mediante subconjuntos generadores. El control no usa la identidad de serie de las franjas como criterio de aceptación. Los tres ideales son puros en grado W+A−3.

Una primera prueba se detuvo porque la elección del orden inicial del núcleo producía menos de dos cambios efectivos. No falló un ideal ni una junta; se cambió el orden de búsqueda del núcleo para exigir cambios auténticos en ambos bloques. El registro final es completo.

El [resumen](resumen_franjas_lotes.json) guarda estadísticas, órdenes, lotes y huellas. El registro completo queda en `$W/h-salto/control_franjas_lotes_final.json`. Alcance finito: estos ejemplos no sustituyen la demostración del lema general.

Con R, W y COLA definidos fuera del repositorio:

```sh
cd "$R"
python3 "$COLA" --gb 1 --nombre ternas -- env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -B avances-2026-12-07/h-salto/control_franjas_lotes.py --salida "$W/h-salto/control_franjas_lotes_final.json" --tope-total 60 > "$W/h-salto/control_franjas_lotes_final.log" 2>&1
```

Un núcleo, 1 GB declarado, tope de 60 segundos y checkpoint por ideal. Sin commits ni cambios a las notas originales.
