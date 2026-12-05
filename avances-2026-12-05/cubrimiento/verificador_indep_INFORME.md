Autor: Claude Opus 5.5 (IA), verificador independiente. Fecha: 5 de diciembre de 2026. Ningún humano lo revisó.

# Verificación independiente del cubrimiento por cámaras

## Veredicto

No encontré fallas.
Todos los certificados dan `unsat` con mi propia fórmula de región.
La enumeración de pares (configuración, orden) está completa en los tres tipos.
El muestreo con ideales completos no encontró ninguna región mal formada.
Los controles negativos muestran que el verificador detecta errores.

Escribí todo el código desde las definiciones del pedido.
No abrí los programas del autor.

## V1. Cubrimiento con z3

Para cada archivo armé la geometría desde `pos` y `nfree`.
Controlé que `pos` y `nfree` salen de `conf`.
Armé la fórmula de cada construcción con "y" y "o".
Pedí a z3 un punto de la cámara fuera de todas las regiones.

| Carpeta | Archivos | `unsat` | OM | D | P1 | Fallas |
|---|---|---|---|---|---|---|
| certs_completos (gp5) | 332 | 332 | 9.282 | 1.263 | 0 | 0 |
| certs_c3b | 1.500 | 1.500 | 12.845 | 1.258 | 0 | 0 |
| certs_incompletos (gp5) | 12.018 | 12.018 | 175.323 | 1.225 | 0 | 0 |
| certs_c3a | 9.900 | 9.900 | 123.672 | 6.356 | 0 | 0 |

Ningún archivo tuvo construcciones inválidas.
Ningún lugar faltó en `omega` u `om2`.
Ningún rayo difirió de la geometría.
Ningún archivo falló el control de `conf`.
La carpeta c3a terminó durante mi trabajo. La corrí completa al final.

## V2. Solidez por muestreo

Busqué hasta 3 puntos enteros por construcción, dentro de la región y de la cámara.
Usé rechazo al azar y, si no alcanzaba, z3 con cajas al azar.
Controlé cada punto con la biblioteca de la tercera IA.
Pilas: `check_1axis` y `full_check_1axis` (masa hasta 90).
D: `full_check_3axis` (masa hasta 85).
Revisé todas las D. Revisé una fracción de las pilas OM.

| Carpeta | D revisadas | Ideales D (X / Z) | OM revisadas | Ideales OM | Fallas |
|---|---|---|---|---|---|
| certs_completos | 1.263 | 2.526 (2.282 / 244) | 2.319 | 6.661 | 0 |
| certs_c3b | 1.258 | 3.774 (3.477 / 297) | 1.330 | 3.990 | 0 |
| certs_incompletos | 1.225 | 3.675 (3.405 / 270) | 3.486 | 10.458 | 0 |
| certs_c3a | 6.356 | 19.068 (17.154 / 1.914) | 6.116 | 18.348 | 0 |

Total: 29.043 ideales completos de D y 39.457 de pilas.
De D con ternas colineales: 22.842 ideales (c3a y c3b).
Ninguna región quedó sin punto entero.
Las masas van de 10 a 90. Hay casi un punto distinto por muestra.

## V3. Completitud de la enumeración

Enumeré `(M, S)` por mi cuenta. Reduje por las permutaciones que conservan las rectas largas.
Crucé cada par (configuración, orden) con los certificados y con V1.

| Tipo | Grupo | Configuraciones | Clases | Pares | Con certificado `unsat` | Faltan |
|---|---|---|---|---|---|---|
| gp5 | 120 | 12.350 | 188 | 12.350 | 12.350 | 0 |
| c3b | 8 | 100 | 31 | 1.500 | 1.500 | 0 |
| c3a | 12 | 990 | 150 | 9.900 | 9.900 | 0 |

Para gp5 sumé `certs_completos` y `certs_incompletos`.
Ningún archivo quedó fuera de la enumeración. No hay pares repetidos.
Control: el grupo actúa libre sobre los órdenes. Pares = configuraciones × 120 / |grupo|. Las tres cifras coinciden.
A las 02:02, con c3a todavía corriendo, faltaban 721 pares. Al final faltaban 0.

## V4. Controles negativos

(a) Quité una construcción al azar en 30 certificados: 2 `sat`, 28 `unsat`.
Los certificados son muy redundantes. Por eso amplié el control:
- quité cada construcción por separado en otros 30 certificados;
- los 30 tienen al menos una construcción esencial (33 de 435);
- con la mitad de las construcciones: 17 `sat`, 13 `unsat`;
- reevalué los 50 contraejemplos de z3 en aritmética exacta con mi evaluador;
- los 50 están en la cámara, fuera de las regiones que quedan y dentro de alguna quitada.

(b) Invertí `omega` u `om2` en 30 construcciones.
La región nueva describe otra construcción válida. V2 no debe fallar.
Resultado: 90 puntos, 0 fallas. V1 dio `sat` en 1 de 30 certificados.

(c) Deformé la fórmula y controlé la construcción original con la biblioteca.
Muestreé solo puntos dentro de la fórmula deformada y fuera de la verdadera.
- Pilas con delta triple: 27 casos con puntos; 27 detectados; 324 de 324 puntos.
- D sin la base: 14 de 14 casos; 168 de 168 puntos.
- D sin C2: 12 de 12 casos; 144 de 144 puntos.
- D sin C3: 2 de 2 casos; 24 de 24 puntos.

## Tipos restantes: carpeta certs_otros

Extendí el código a `k = |R|` de 1 a 5.
Las etapas van de 1 a `k`. El Lema 4 va de 1 a `k − 1`. Con `k = 1` la región es todo el cono.
Agregué el modo `auto`: toma el tipo del campo `tipo` de cada archivo.
Los resultados anteriores no cambian. Un control de regresión sobre 295 archivos de 5 puntos dio todo `unsat`.

| Tipo | k | Grupo | Configuraciones | Clases | Pares (cámaras) | Archivos `unsat` | OM | D | Ideales pila | Ideales D | Faltan | Fallas V2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c4 | 5 | 24 | 32 | 10 | 160 | 160/160 | 1.065 | 27 | 3.195 | 81 | 0 | 0 |
| c5 | 5 | 120 | 2 | 2 | 2 | 2/2 | 2 | 0 | 6 | 0 | 0 | 0 |
| gp4 | 4 | 24 | 125 | 21 | 125 | 125/125 | 658 | 1 | 1.974 | 3 | 0 | 0 |
| k1 | 4 | 6 | 16 | 8 | 64 | 64/64 | 247 | 5 | 741 | 15 | 0 | 0 |
| c4r4 | 4 | 24 | 2 | 2 | 2 | 2/2 | 2 | 0 | 6 | 0 | 0 | 0 |
| gp3 | 3 | 6 | 8 | 4 | 8 | 8/8 | 12 | 0 | 36 | 0 | 0 | 0 |
| c3 | 3 | 6 | 2 | 2 | 2 | 2/2 | 2 | 0 | 6 | 0 | 0 | 0 |
| gp2 | 2 | 2 | 2 | 2 | 2 | 2/2 | 2 | 0 | 6 | 0 | 0 | 0 |
| r1 | 1 | 1 | 1 | 1 | 1 | 1/1 | 1 | 0 | 3 | 0 | 0 | 0 |

Total: 366 archivos, 366 `unsat`, 366 pares, 0 faltan.
En V2 revisé todas las construcciones (1.991 OM y 33 D), con 3 puntos cada una.
Armé 5.973 ideales completos de pilas y 99 de D. Cero fallas.
Control de la enumeración: en todos los tipos, pares = configuraciones × k! / |grupo|.
Reproducir: `python3 verificador_indep.py auto certs_otros`, `python3 verificador_indep_v2.py auto certs_otros 1 --k 3` y `python3 verificador_indep_v3.py TIPO certs_otros` por tipo.
Registros: `verificador_indep_v1_certs_otros.log`, `verificador_indep_v2_certs_otros.log` y `verificador_indep_v3_otros.log`.

## Lecturas de la definición

- Lugar virtual: usé `str(('v', ...))` con los puntos de R en orden de índice. Funcionó sin cambios.
- Sumas prefijas en C1, C2 y C3: probé dos lecturas.
  - Lectura A: prefijos no vacíos, incluida la suma total de los rayos.
  - Lectura B: solo prefijos propios.
  - Con B, 263 de 299 certificados con D pasan a `sat`. Con B, C2 y C3 fallan siempre en `s = 5`.
  - Hizo falta A. V2 confirma que A es sólida.
- Lema 4 en pilas: cortes propios en las dos etapas.

## Qué no verifiqué

- Confío en z3 (versión 5.4.1) para `unsat`.
- Confío en la biblioteca `gp5_4_ag_lib.py` de la tercera IA para los ideales completos.
- No probé la teoría: que una pila válida o una región D dé el vector h correcto en general.
- V2 es muestreo. No prueba la solidez de cada región.
- Ninguna D tiene más de un punto pelado. C1 nunca se usó en los datos. Tampoco hay D con Z y X a la vez.
- No hay construcciones P1 en los datos. Implementé P1, pero no la probé con datos reales.
- Mi geometría y mis fórmulas salen del mismo código. Un error ahí afectaría V1 y V2. V2 lo mitiga: la biblioteca recalcula el ideal y el vector h.
- No revisé si las configuraciones agotan los matroides del enunciado. Usé la definición 9 del pedido.

## Archivos

- `verificador_indep.py`: V1. Uso: `python3 verificador_indep.py TIPO DIR_CERTS [FRACCION] [--max-seg N]`.
- `verificador_indep_geo.py`: geometría, lugares y fórmulas.
- `verificador_indep_v2.py`: V2. Uso: `python3 verificador_indep_v2.py TIPO DIR FRAC_PILAS [--k K] [--max-seg N]`.
- `verificador_indep_v3.py`: V3. Uso: `python3 verificador_indep_v3.py TIPO DIR1 [DIR2]`.
- `verificador_indep_v4.py` y `verificador_indep_v4a.py`: V4.
- `verificador_indep_lecturas.py`: prueba de lecturas.
- Registros: `verificador_indep_*.log`. Resultados por archivo: `verificador_indep_v1_*.jsonl` y `verificador_indep_v2_*.jsonl`.

## Cómo reproducir

Correr en la carpeta `cubrimiento`, un proceso a la vez.

```
python3 verificador_indep.py gp5 certs_completos
python3 verificador_indep.py c3b certs_c3b
python3 verificador_indep.py gp5 certs_incompletos --max-seg 540
python3 verificador_indep.py c3a certs_c3a --max-seg 540
python3 verificador_indep_v3.py gp5 certs_completos certs_incompletos
python3 verificador_indep_v3.py c3b certs_c3b
python3 verificador_indep_v3.py c3a certs_c3a
python3 verificador_indep_v2.py gp5 certs_completos 0.25 --k 3
python3 verificador_indep_v2.py c3a certs_c3a 0.05 --k 3 --max-seg 540
python3 verificador_indep_v4.py 30 7
python3 verificador_indep_v4a.py 30 11
python3 verificador_indep_lecturas.py
```

Las corridas con `--max-seg` se reanudan solas. Repetir hasta `pendientes=0`.
Para empezar de cero, borrar los `.jsonl` de `verificador_indep_`.
Tiempos: V1 completo de las cuatro carpetas, unos 13 minutos. V2 de todas las D, unos 10 minutos.
