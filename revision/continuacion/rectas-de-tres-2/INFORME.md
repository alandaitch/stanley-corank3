# Revisión adversarial: rectas de tres puntos, segunda parte

Fecha: 28 de noviembre de 2026.
Material: `avances-2026-11-28/rectas-de-tres-2/RESULTADO.md`. Marco: `avances-2026-11-28/rectas-de-tres/RESULTADO.md`, secciones 1 a 6.
Las rutas de programas son relativas a esta carpeta. Los programas no importan código del autor.
`comun.py` de `revision/continuacion/rectas-de-tres` da `h`, `Γ`, la verificación y un segundo buscador.

## 1. Veredictos

| Resultado | Veredicto |
|---|---|
| Contraejemplo a T3a (9 puntos) | Confirmado. T3a es falsa. |
| Contraejemplo a la variante A (8 puntos) | Confirmado. |
| Falla de A y B a la vez (9 puntos) | Confirmado por dos programas. Deja de ser evidencia de un programa. |
| Variante B, falla en 10 puntos | Confirmado con un testigo numérico nuevo. El autor solo tenía la falla por dominancia. |
| Lema S | Probado. |
| Lema R | Probado. |
| Lema D | Probado salvo detalles (observación 9). |
| Corolario R1 | Probado. |
| Idea J1 | Probado salvo detalles (observación 11). |
| Teorema D | Probado por cómputo exhaustivo. Reproduje las cuatro familias con un programa propio (observación 13). |
| Corolario D1 | Probado, con el mismo alcance del Teorema D. |
| Conjetura D | Falso. Lo implica el contraejemplo a T3a. |

No encontré ningún enunciado positivo falso.

## 2. Programas

| Archivo | Qué hace |
|---|---|
| `geo2.py` | Geometría, Pa, R1, pisos, buscador exacto por órdenes vivos y control de anidamiento. |
| `contraejemplos.py` | Casos `t3a`, `A` y `AB`: Pa, todos los primeros centros, pesos reducidos e ideal contra `h`. |
| `segundo.py` | Segundo programa sobre las fallas `AB` y `b10`. |
| `fano_base.py` | Muestra que la falla de 9 puntos vive en el plano de Fano. |
| `muestras.py` | Pesos al azar del cono de rangos con (CI). Casos `t3a9` y `b10`. |
| `lema_r.py` | Compara el anidamiento real con el criterio (a), (b), (c). Controla el Lema D. |
| `teo_d.py` | Catálogo propio de geometrías y Teorema D por dominancia. |

El buscador `geo2.buscar_pila` recorre todas las permutaciones de cada piso, de arriba hacia abajo.
Un orden está vivo si algún orden vivo del piso siguiente anida en él. Hay pila si el piso 1 tiene un vivo.
Cada pila hallada pasa un control aparte: bloques reales, partición y ventanas.
`teo_d.py` mide la dominancia con conteos `|X ∩ Top_r|` sobre máscaras de bits. El autor compara rangos ordenados.

Registros: `*.log` y `*.json` de esta carpeta.

## 3. Cómputo

**Contraejemplo T3a (`contraejemplo_t3a.log`).**

- Pesos distintos. `w_0 = 113 > 7 · 16 = 112`. Cumple (CI).
- `h_1 = 1`, `h_2 = 8`, tercer punto 0. Orden de Pa: 0, 1, 8, 4, 2, 7, 3. Coincide con el autor.
- Buscador propio: sin pila. Vivos por piso: 0, 0, 0, 4, 6, 2, 2. Segundo programa: sin pila.
- Primeros centros 1 a 8: los ocho tienen pila R1. El control aparte la acepta.
- Ideal: pilas con primer centro 1 y 2. Pesos reducidos `(2, 9, 6, 4, 7, 3, 1, 5, 8)`.
  Tienen el mismo orden de rangos, el mismo orden de borrado y la misma pila anidada.
  `|Γ| = 8.590 = Σ h_i`. Cierre, pureza y conteo por grado dieron bien.
  No verifiqué el ideal con los pesos originales. Tiene unos `2 · 10^8` monomios.

**Contraejemplo A (`contraejemplo_A.log`).** Cumple (CI): `43 > 6 · 7`. Orden 0, 4, 5, 6, 1, 2.
Sin pila con los dos programas. Vivos por piso: 0, 0, 4, 6, 6, 2. Primeros centros 1 a 7 con pila.
La variante B (centro 4) tiene pila. Ideales con pesos reducidos: `|Γ| = 4.171` y `4.493`, los dos bien.

**Falla de A y B (`contraejemplo_AB.log`, `segundo.log`).** Cumple (CI): `6.259 > 7 · 894`.
Primer centro 0: orden 0, 1, 2, 4, 3, 6, 5. Primer centro 1: orden 1, 0, 2, 4, 3, 6, 5.
Los dos programas dan "sin pila" en los dos casos. Vivos por piso, en los dos: 0, 0, 0, 4, 6, 2, 2.
No barrí los otros primeros centros con el buscador propio: es lento con pisos de 8 bloques.

**Variante B en 10 puntos (`muestras_b10.log`, `segundo.log`).** Geometría y rangos de `registros/cat_azar_10_1.json`.
Pesos `(90, 88, 81, 85, 84, 89, 87, 83, 91, 86)`. Cumple (CI): `81 > 8 · 10`.
`h_1 = 8`, `h_2 = 0`. El punto 0 no está en rectas de 3 puntos. B empieza en 0.
Sin pila con los dos programas. Los otros nueve primeros centros tienen pila. A (centro 8) también.
Muestras del cono con (CI): 10 de 30 sin pila con B. La falla depende de las masas.

**Muestras de T3a (`muestras_t3a9.log`).** Mismo orden de rangos, pesos al azar con (CI): 27 de 30 sin pila con Pa.

**Lema R (`lema_r_1.log`).** 20.000 casos al azar de 5 a 13 puntos, 417.895 cortes superiores.
Pesos con (CI), muchos con empates. Primer centro y órdenes de bloques al azar.

| Dato | Cantidad |
|---|---:|
| Cortes por (a) | 286.131 |
| Cortes por (b) | 50.705 |
| Cortes por (c) | 51.035 |
| Cortes sin ventana | 30.024 |
| Desacuerdos entre criterio y anidamiento real | 0 |
| Cortes con `l ∉ U` y `l + 1 ∉ U` | 0 |

Con `w_0 = (m − 2) D`, fuera de (CI), tampoco hubo desacuerdos en 417.989 cortes. La cota de (CI) tiene holgura.
Lema D: 20.000 pares contra 30 vectores del cono y los vectores extremos. 0 contradicciones.

**Teorema D (`teo_d_*.log`).**

| Familia | Órdenes | Con tercer punto, sin pila | A sin pila | B sin pila | A y B sin pila |
|---|---:|---:|---:|---:|---:|
| Catálogo de 5 a 7 puntos (23 geometrías) | 75.240 | 0 de 37.116 | 0 de 38.124 | 0 de 38.124 | 0 |
| Fano | 5.040 | 0 de 5.040 | — | — | — |
| AG(2,3), un orden por órbita | 840 | 0 de 840 | — | — | — |
| AG(2,3), todos los órdenes | 362.880 | 0 de 362.880 | — | — | — |
| Catálogo de 8 puntos (32 geometrías) | 1.290.240 | 0 de 639.360 | 648 de 650.880 | 648 de 650.880 | 0 |

Los conteos de 5 a 8 puntos coinciden con los registros `exh_cat_*` del autor.
Mi catálogo propio da 3, 6, 14 y 32 clases para 5, 6, 7 y 8 puntos. Coincide con el autor.
El programa detecta fallas: da "sin pila" en las tres fallas de 9 y 10 puntos del autor.

## 4. Observaciones

1. **T3a, certificado a mano.** El piso 3 tiene centro 8 y bloques `{2,3}`, `{4,5}`, `{6,7}`, de masas 241, 240 y 234.
   Sus cortes caen en `{234, 240, 241}` y en `{474, 475, 481}`. El centro siguiente pesa 124.
   Los órdenes vivos del piso 4 tienen cortes `(231, 347)`, `(116, 347)`, `(244, 475)` y `(244, 360)`.
   El corte 347 pide un corte en `[347, 471]`. El corte 244 pide uno en `[244, 368]`. Ninguno existe.
   Entonces el piso 3 no tiene vivos. Los vivos del piso 4 salen de pisos con 2 o 3 bloques. Se controlan a mano.

2. **Mecanismo de los contraejemplos de 9 puntos.** Los pisos 3 a 7 solo usan el plano de Fano en 2 a 8.
   Fano con esos pesos y primer centro de peso máximo no tiene pila R1 (`fano_base.log`).
   Esto vale en T3a (centro 8) y en el caso A y B (centro 2). Los puntos 0 y 1 solo fuerzan los dos primeros borrados.
   Lectura: una falla de "primer centro de peso máximo" en Fano se levanta a una falla de Pa.
   El Teorema D no la ve en Fano: ahí Pa empieza en el tercer punto de `h_1 h_2`, no en `h_1`.

3. **Caso A y B: decisión.** El autor lo marcó como evidencia de un programa. Dos programas propios lo deciden.
   La falla está en el piso 3. Los dos órdenes de borrado comparten los pisos 3 a 7. Entonces A y B fallan por la misma causa.

4. **Variante B en 10 puntos.** La tabla del autor decía "falla numérica" sin pesos. Solo existía la falla por dominancia.
   Hallé el testigo numérico del veredicto. En el cono la falla depende de las masas: hay muestras con pila.

5. **La falla depende de las masas.** En T3a una muestra del cono tuvo pila: `(65, 73, 69, 67, 71, 66, 64, 68, 72)`.
   Esto concuerda con el autor: 4 de 6 muestras sin pila en `registros/caso9_2.json`.

6. **Lema S.** La inversión manda cada corte `u` a `W_s − u` y cada corte superior `l′` a `W′ − l′`.
   La equivalencia de ventanas es exacta. Vale en todas las transiciones a la vez. Probado.

7. **Lema R, línea por línea.**
   - `1 ≤ l ≤ n − 2` vale: un prefijo superior es propio en `Q_(s+2)`, de `n − 1` puntos.
   - "`l ∈ U` o `l + 1 ∈ U`" vale: los prefijos crecen de a 1 o 2 puntos.
   - La cota `ε(X) ≤ (m − 2) D` usa `n ≤ m − 1`. Vale porque `p_1` ya no está en `Q_(s+1)`.
   - Caso `|T| = l`: `a(T) − a(S) ≤ ε(T) < w_0 ≤ τ`. La cota superior de la ventana es automática.
   - Caso `|T| = l + 1`: `a(T) − a(S) > 0` porque `ε(S) < w_0`. La equivalencia con (c) es exacta.
   - Caso `|T| ≤ l − 1`: el término `−j w_0 + (l − j) D` es máximo en `j = 1`. Es negativo.
   - Caso `|T| ≥ l + 2`: usa `l + 1 ≤ n − 1 ≤ m − 2`. Correcto.
   - Caso (a): `z ∈ Q_(s+1)` y `q` tiene peso máximo ahí. Entonces `ε_z ≤ ε_q`. Correcto, también si `z = q`.
   Probado. El cómputo de la sección 3 lo confirma.

8. **Lectura de J2.** La traducción "antes de `G`" y "después de `G`" es correcta. El ejemplo numérico es ilustrativo. No pide una geometría.

9. **Lema D.** La suma de Abel es correcta. El recíproco usa el vector `D` en `Top_r` y 0 fuera. Ese vector está en el cono.
   Detalle: el recíproco pide `D > 0`. Con `D = 0` el cono es `{0}` y toda comparación vale.
   El Corolario R1 usa solo la ida. Corregí el texto.

10. **Corolario R1.** El orden de borrado por rangos es un orden de Pa y de R1 para `a`. Los desempates por número son compatibles.
    (b′) da (b). (c′) da (c) porque `q ∉ S`. Probado.

11. **Idea J1.** Las tres reglas de cubrimiento son correctas con pesos generales. J1 no usa (CI).
    Detalle de notación: en J1, `T_i` es la unión de los primeros `i` bloques inferiores. En la sección 2, `T_t` es el prefijo de tamaño `t`.
    Detalle: hace falta `i ≥ 1`. El primer bloque es `G`, entonces `i ≥ 1` es natural. Corregí el texto.

12. **Corolario D1.** Sigue del Corolario R1: la pila por dominancia sirve para todo `ε` del cono. Mismo alcance que el Teorema D.

13. **Teorema D: alcance.** La prueba depende del cómputo. Reproduje las cuatro familias. Ver la tabla de la sección 3.
    El catálogo de 8 puntos también coincide con el autor: 648 fallas de A, 648 de B y ninguna de las dos a la vez.
    El catálogo es completo: mis clases salen de un generador propio con forma canónica.
    Detalle: AG(2,3) por órbitas usa que AGL(2,3) es simplemente transitivo sobre ternas ordenadas no colineales.
    La regla y la dominancia solo dependen de los rangos. Entonces cada órbita tiene un mismo resultado.

14. **Tabla del resumen.** Las filas de la variante B y de la elección libre entre A y B daban un estado más débil que el real. Corregí las dos.

## 5. Correcciones aplicadas al texto revisado

Cada cambio lleva la marca "Corrección de la revisión" en `avances-2026-11-28/rectas-de-tres-2/RESULTADO.md`.

1. Resumen: filas de la variante B y de la elección libre entre A y B (observaciones 3, 4 y 14).
2. Lema D: el recíproco pide `D > 0` (observación 9).
3. Idea J1: notación de `T_i` y cota `i ≥ 1` (observación 11).
4. Contraejemplo T3a: la falla vive en Fano; ideal verificado con pesos reducidos (observaciones 1 y 2).
5. Falla de A y B: decidida por dos programas; testigo numérico de B en 10 puntos (observaciones 3 y 4).

No cambié otras partes del archivo.

## 6. Reproducción

```
python3 contraejemplos.py t3a
python3 contraejemplos.py A
python3 contraejemplos.py AB        # tarda unos 10 minutos
python3 segundo.py
python3 fano_base.py
python3 muestras.py b10 30 1
python3 muestras.py t3a9 30 1
python3 lema_r.py 20000 1
python3 teo_d.py catalogo 8
python3 teo_d.py cat 5 7
python3 teo_d.py fano
python3 teo_d.py ag23rep
python3 teo_d.py ag23 0 1
python3 teo_d.py cat 8 8 0 4        # partes 0 a 3
```

Requisitos: Python 3.9 o posterior. Sin paquetes externos.
