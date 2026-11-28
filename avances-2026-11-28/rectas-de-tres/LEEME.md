# Rectas de tres puntos

Abrí primero `RESULTADO.md`. Después `INTENTOS.md`.
Los programas importan `geom.py` y `pilas.py` de `../estrategia`.

| Archivo | Qué hace |
|---|---|
| `RESULTADO.md` | Enunciados, pruebas completas, evidencia y contraejemplos. |
| `INTENTOS.md` | Lo que falló y por qué. |
| `nucleo.py` | Geometrías (Fano, AG(2,3), STS 13, 15 y 19, azar), modos de pesos y buscador completo de R1. |
| `bloques.py` | Buscador por bloques de puntos con restricciones de forma. |
| `cadenas.py` | Reglas con pocos órdenes candidatos por piso. |
| `puntas.py` | Construcción sin búsqueda del Teorema B y control de su hipótesis. |
| `transicion.py` | Construcción del Lema T y su control. |
| `exp_r1.py` | Exp. 1: contraejemplos a R1 en cuatro familias. |
| `exp_formas.py` | Exp. 2: formas de orden que admiten solución. |
| `exp_primero.py` | Exp. 3: primeros centros que sirven, por rango de peso. |
| `exp_tercero.py` | Exp. 4: regla Pa en sistemas de Steiner, con formas. |
| `exp_tipos.py` | Exp. 5: tipos de pila válidos en todo el cono de pesos. |
| `exp_colinas.py` | Exp. 6: ascenso de colinas contra R1. |
| `exp_gprimero.py` | Exp. 7: forma "G primero" según el compañero del punto más pesado. |
| `exp_puntas.py` | Exp. 8: Teorema B y corolarios B1 y B2. |
| `exp_pa.py` | Exp. 9: regla Pa con primer centro determinado. |
| `exp_puntas_gen.py` | Exp. 10: Teorema B con rectas de 4 y 5 puntos. |
| `exp_cobertura.py` | Exp. 11: frecuencia de la hipótesis del Teorema B. |
| `testigos_cono.py` | Dos vectores de pesos sin tipo común en Fano. |
| `confirmar_cuatro.py`, `confirmar_cuatro2.py` | Falla de R1 con rectas de 4 puntos, por dos programas. |
| `cruce.py` | Cruce de los dos buscadores de R1. |
| `control_N.py` | Identidad (N) para todo `μ ≥ 1` en pilas reales. |
| `voraz.py` | Regla voraz sin retroceso para los órdenes de bloques. |
| `control_H5.py` | Control de la receta del hecho H5 en transiciones aisladas. |
| `exp_grandes.py`, `exp_grandes2.py` | Exp. 12: R1 y Pa en sistemas de Steiner de 21, 25 y 27 puntos. |
| `azar_dfs.py`, `caso_sts25.py` | Búsqueda aleatoria con reinicios y estudio del caso lento de STS(25). |
| `correr_*.sh` | Lanzadores. La variable `COLA` puede traer el prefijo de la cola de la Mac. |
| `registros/` | Salidas JSON y registros de cada corrida. Los archivos `cola_*.txt` son mensajes de la cola. |

Requisitos: Python 3.9 o posterior. No hace falta ningún paquete externo.
