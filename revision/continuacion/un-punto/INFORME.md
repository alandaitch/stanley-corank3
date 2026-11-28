# Revisión: un punto de peso a, demás unitarios

## (a) Errores o huecos reales

No encontré errores matemáticos ni contraejemplos.
Ninguna geometría probada quedó sin ideal válido.

## (b) Pasos mal justificados

- `ESCALA_CRITICA.md`: sus constantes c, K, K₁, W₀ nunca se calculan.
  Los pasos O(M³) y O(MW) son esbozos.
  Además depende de `TERCER_RAYO_FIJO.md`.
  Es una reducción asintótica, no un enunciado verificable.
- Los universales dependen de archivos que no revisé a fondo.
  Para a=5: `SIETE_EXTERIORES`, `PROLONGAR_MAXIMA`, `EXCEPCION_CUATRO` y `TABLERO_RAYOS_DOS_RONDAS`.
  `UN_PESO` depende de `BANDA_DE_RAYOS` y `SEIS` de `EXTERIORES_CINCO`.
- No pude reejecutar el paso con Z3 de a=5, porque falta `z3`.
  La enumeración entera independiente sí reprodujo el resultado: 2.245 parámetros, 1.275.949 particiones y 2 histogramas.
- Reproducción: `rev_cuatro_entero.cpp` requiere C++20.
  El registro guardado sale sólo con un argumento (modo `withSix`).
  Sin argumento da 394.118 configuraciones y 13 histogramas.
- Detalle en a=5: la cota con t=1 en (i,δ)=(4,2) da 16>15. Es correcta, pero ajustada.

## (c) Verificación

**A mano.** Revisé paso por paso estas pruebas:
- a=3: presupuesto, prefijo q≤δ+1 y vida del nivel 2 (ramas p∈L₀ y p∉L₀).
- a=4 y a=5: desigualdades (C), (D), (E), cotas para J≥12 y J≥20, rangos de las enumeraciones.
- `UN_PESO`: (A), (B), vida con k≥11a y la rama W≥256a².
- `SEIS`: cotas normalizadas, identidad periódica, restricciones (c)–(f) y lógica del verificador.
- Lemas de apoyo: pared por grados, primera cadena, sombras, tablero de rayos y criterio firmado.

Todo cuadra.

**Por código propio** (`nucleo.py`):
- El vector h por definición coincide con fuerza bruta en 80 casos.
- Barridos sobre subconjuntos de PG(2,q), q≤7, incluidos planos afines y completos:
  - 2.250 geometrías y 9.977 posiciones de p, con a=3,4,5,6,9,30.
  - 450+300 geometrías densas y 5.185 posiciones, con a=3,4,5,6,11,40.
- Resultados de los barridos:
  - Más de 55.000 ideales verificados, con cero fallas del verificador.
  - Hubo cero casos sin constructor.
  - D″ funcionó en los 2.744 casos del régimen residual de a=3.
  - Hubo cero violaciones de vida en los regímenes de a=4 y a=5 (2.548 y 2.515 casos).
  - El tablero de rayos funcionó en todas las posiciones y pesos.
- Perfiles guardados: los 18 de a=4 y los 2 de a=5 verificaron con ideal completo.
- Adversario de perfiles:
  - a=3: 351.020 perfiles con sólo las desigualdades de la prueba; D″ nunca falló.
  - Vida: 159.000 perfiles de a=4, a=5 y a general; cero violaciones.
- `SEIS`:
  - El certificado cubrió 3.000 perfiles al azar con W en [43,400].
  - Hubo 1.017 ideales reales por sombras, con W hasta 34.
  - Reejecuté sus verificadores: 58 dominios, 10.913 franjas y 291.767 particiones.

## (d) Veredicto

| Resultado | Veredicto |
|---|---|
| a=3 | probado salvo detalles |
| a=4 | probado salvo detalles |
| a=5 | probado salvo detalles (mayor cadena de dependencias) |
| SEIS_EXTERIORES | probado salvo detalles |
| UN_PESO_Y_MUCHOS_PUNTOS | probado salvo detalles |
| SIETE_EXTERIORES | probado salvo detalles; no reejecuté sus 689 M perfiles |
| TABLERO_DE_RAYOS | construcción probada; corolario de 21 puntos no reejecutado |
| TERCER_RAYO_CINCO, RAYO_DE_TRES_SEPTIMOS | lectura parcial; el núcleo de 3/7 es correcto |
| ESCALA_CRITICA | no probado (esbozo con constantes implícitas) |

## (e) Idea faltante

Probar que el tablero de rayos, o el pegado sobre Q unitario, siempre termina.
Esa construcción no depende de a, así que cubriría cualquier peso.
