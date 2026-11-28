# Revisión: nueve y diez clases

## (a) Errores o huecos reales

No encontré errores ni contraejemplos.
Ningún certificado falló. Ningún ideal reconstruido falló.

## (b) Pasos mal justificados

- Afirmación 1: el corolario usa siete teoremas previos. Son CUATRO_EXTERIORES, MARCO_SIN_INTERIOR, OCHO_PESOS_Y_FONDO y los NUEVE_*. Solo los probé por muestras.
- Afirmación 3: la reducción usa cinco teoremas previos. Mi cómputo exhaustivo la vuelve innecesaria.
- Los registros `T` prolongables admiten semilla A0 sin centro final en A. El documento no lo dice. El verificador original sí lo acepta.
- No hay ciclos de enlaces entre documentos (`dependencias.log`). Los enlaces informales no son rastreables.

## (c) Qué verifiqué

A mano: identidad de borrado y contracción, contención de escaleras, pureza, conos por prefijos con empates, eje X, fórmula para pesos 1 y 2, partición del corolario.

Por código propio:
- Geometrías: 1, 2, 4, 9, 23, 68, 383 y 5.249 para n = 3..10. Coinciden con `catalog3_*.pkl`.
- Afirmación 1: reproduje los 12.338 representantes. Validé 12.023 pilas S. Cubrí 952.560 conos de los 315 restantes. Reconstruí 600 ideales correctos.
- Afirmación 2: reproduje los 6.303 representantes. Cubrí 30.240 órdenes en cada uno. Reconstruí 400 ideales, 510 ideales X y 120 ideales P, todos correctos. El catálogo de cuatro anclas cubre sus 3.024 órdenes. Sus 400 muestras de diez clases salieron correctas.
- Afirmación 3: recorrí 5.249 geometrías por 1.024 vectores de pesos. Hay 15.119 vectores h distintos. Los 4.979 casos restantes tienen certificado. Los 8.032 certificados son correctos. Hallé una pila propia para las 15.119 claves.
- Caja negra, sin fallas: todos los pesos en {1,2,3} para n ≤ 7 (58.023 casos). Además 3.000 casos con n = 8 y 3.000 con n = 9. También 1.500 con n = 10 y recta ≥ 5, y 1.500 con n = 10 cualquiera.

Registros: `*.log` en esta carpeta.

## (d) Teorema 2

- El material nuevo no cita el Teorema 2 ni depende de él.
- Ambos son consistentes.
- Busqué pilas por dominancia en 1.500 pares (geometría, orden) de nueve puntos. También en 1.890 órdenes de los 315 representantes difíciles. Todos tuvieron pila verificada.
- No detecté errores. No rehíce su enumeración completa.

## Veredicto

1. Nueve clases: **probado salvo detalles**. El caso nuevo está probado. Los teoremas previos solo los probé por muestras.
2. Diez clases con recta ≥ 5: **probado salvo detalles**. Los dos catálogos están probados. CUATRO_EXTERIORES (|A| ≥ 6) solo lo probé por muestras.
3. Diez clases con pesos 1 o 2: **probado**. Mi cómputo exhaustivo lo confirma sin las reducciones.
