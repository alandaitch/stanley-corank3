Fecha: 5 de diciembre de 2026. Autor: Claude Opus 5.5 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.

# Pilas de 1 eje con hasta 5 puntos fuera de `L`: familias estructuradas

Carpeta: `avances-2026-12-05/un-eje/`.
Referencias: `CUB` = `avances-2026-12-05/cubrimiento/RESULTADO.md` (Teorema L5, método, §8 ter). `RL` = `avances-2026-12-05/recta-liviana/RESULTADO.md` (Teorema RL5g). `W2F` = `avances-2026-12-04/w2-fichas/RESULTADO.md` (Teorema RP, pilas de recta fija).

Todo lo que sigue es **1 eje**: pilas anidadas del Teorema 1. Da la Conjetura A literal en la región que cubre. El Teorema L5 de `CUB` usa 3 ejes en algunas cámaras.

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| M | **Lema M.** En una pila LF con la clase de `L` última en cada etapa de `P`, la validez no depende de `a(u_1)` y se conserva al subir `a(u_2), …, a(u_p)` | **Probado** (§3). Control por cómputo |
| F | **Lema F.** Una pila de 1 eje que empieza por un punto de `L` se extiende a cualquier cantidad de puntos libres nuevos | **Probado** (§3). Control por cómputo |
| C175 | `gp5` 175, cámara `40123`: pila anidada de 1 eje para todo peso | **Probado por cómputo** (§4), junto con el Teorema RL5g. Verificador propio aparte: `unsat` repetido |
| A175 | `gp5` 175, cámaras `01234` y `01243` | **No cerró** con tope de 30 minutos (§4). Evidencia: en ningún punto faltó pila de 1 eje |
| B3 | Barrido de las cámaras de `gp5` donde el Teorema L5 usó 3 ejes (sin la configuración 175) | **Probado por cómputo** en `297` de `298` cámaras, con la restricción y el Teorema RL5g (§5). Falta `157 23401` |

Lectura corta.
- Las familias nuevas tienen pocos parámetros: un orden `σ` de `R`, un orden `ω` de lugares, una lista `P` de puntos de `L` y su posición en el orden de borrado.
- Las etapas de `L` ordenan sus clases por una regla fija: los rayos según `σ` y la clase de `L` primera o última. La región de una construcción es la unión exacta sobre esas dos elecciones en cada etapa.
- Con eso la cámara `40123` cierra con `136` construcciones. El intento anterior (`CUB` §8 ter) usó `877`.
- En el barrido de las otras `298` cámaras que pidieron 3 ejes cierran `297` en 1 eje, con la restricción. Falta una, de la configuración 157.
- Las otras dos cámaras malas de la 175 no cierran en 30 minutos. El volumen sin cubrir es chico: `0` de `1.500` puntos al azar. Los puntos que quedan están cerca de empates entre pesos de `R`.

---

## 1. Marco

`N = L ∪ R`, `R` en posición general, `|R| = 5`. Anfitrión: punto de `L` sobre una recta con dos puntos de `R` (`RL` §1).
Configuración y cámara como en `CUB` §1. La configuración 175 es el cuadrángulo tipo Fano más un punto: `u0, u1, u2` están cada uno en dos rectas de `R`, y `u3, …, u6` en una (`r_i r_4`).
Las tres cámaras malas son las que en el Teorema L5 pidieron 3 ejes: `01234`, `01243`, `40123` (orden de pesos de `R`, de mayor a menor).

**Restricción.** Uso la cámara con la condición extra "algún anfitrión pesa al menos lo que el tercer punto más pesado de `R`".
Es una disyunción en z3: `∨_u a(u) ≥ a(o_3)`, con `o_3` el tercer punto de la cámara.
El resto de la cámara cumple la hipótesis del Teorema RL5g de `RL`: todos los anfitriones pesan a lo sumo el tercero. Ahí hay pila de recta fija, en 1 eje.
Uso `≥` en lugar de `>`: la región restringida queda un poco más grande. Eso no cambia la conclusión.

## 2. Familias

Todas son pilas anidadas de 1 eje. La validez de una pila es el Lema 4 entre etapas seguidas (`RESULTADO.md` §4).
Para una pila fija, la región de validez es una fórmula lineal con "y" y "o" (`formula_pila` de `CUB`).

- **OM (recta fija).** `(σ, ω)` como en `W2F` §6.12. Borra solo `R`.
- **LF ("primero `L`, después recta fija").** Datos: una lista `P = (u_1, …, u_p)` de puntos de `L`, un orden `σ` de `R` y un orden `ω` de lugares de `N ∖ P`.
  Borra `u_1, …, u_p` y después `R` con la pila de recta fija `(σ, ω)` de `N ∖ P`. Las rectas de `R` cuyo anfitrión está en `P` pasan a lugar virtual.
  En la etapa de `u_t` las clases son los rayos de `u_t` en `R` y la clase con los demás puntos de `L`.
  **Regla de `L`.** Los rayos van ordenados por `σ`: primero el rayo con el punto que `σ` borra antes. La clase de `L` va primera o última.
  Con `P = L` entero, la familia contiene a la pila del Teorema RP de `W2F` (con `σ` en el orden de esa prueba).
- **IR (recta fija intercalada).** Datos: un orden de borrado que mezcla puntos de `L` con todos los de `R`, y un orden `ω` de todos los lugares: los puntos de `L` y un lugar virtual por cada recta de `R`.
  En una etapa de `R`, la clase de la recta por `r` va en el anfitrión de esa recta si sigue presente; si no, en su lugar virtual. Las etapas de `L` siguen la regla de `L`, con `σ` = el orden de `R` dentro del orden de borrado.
  LF es el caso con todos los puntos de `L` al principio.
- **P1 (pila libre de `R`).** Borra solo `R`, con órdenes de clases libres. La halla el buscador exacto de otra IA (`gp5_4_ag_buscar.search`). Último recurso.
- **G1.** Pila general del buscador de otra IA sobre órdenes candidatos. Último recurso. No hizo falta en los certificados de este informe.

**Región de una construcción LF o IR.** Es la unión de las regiones de todas las pilas que salen de elegir, en cada etapa de `L`, la clase de `L` primera o última.
Se escribe con un programa dinámico: `alc_1(π) = verdadero`; `alc_{t+1}(π') = ∨_π (alc_t(π) ∧ Lema4(π, π'))`. Las etapas de `R` tienen una sola fila.
Es exacta: un punto está en la región si y solo si alguna de esas pilas es anidada en ese punto.

## 3. Lemas con prueba

**Lema M (monotonía de LF).** Sea una pila LF con `P = (u_1, …, u_p)` y la clase de `L` última en cada etapa de `P`.
Su validez no depende de `a(u_1)`. Si vale en `a` y `b` difiere de `a` solo en `P`, con `b(u_t) ≥ a(u_t)` para `t ≥ 2`, también vale en `b`.

*Prueba.* Los cortes de la etapa de `u_t` son las sumas prefijas propias de sus rayos y el corte `a(R)`, anterior a la clase de `L`. Solo usan pesos de `R`.
Los cortes de las etapas de `R` usan pesos de `R` y de `L ∖ P`.
El peso de un punto borrado solo aparece como ventana de la transición que llega a su etapa: `l' ≤ l ≤ l' + a(q)`.
`u_1` es la primera etapa: no hay transición que llegue a ella. Para `t ≥ 2`, la condición con ventana `a(u_t)` es monótona en `a(u_t)`. ∎

*Control por cómputo* (`control_lema_m.py`, registro `control_lema_m.log`): `300` pilas LF halladas en `gp5` 175, `900` pruebas con `a(u_1)` cambiado y los demás pesos de `P` subidos. Todas pasan `check_1axis` de otra IA; `491` ideales completos. Control negativo: bajar a 1 un `a(u_t)` con `t ≥ 2` rompe la pila en `245` de `283` casos.

**Lema F (puntos libres para pilas que empiezan en `L`).** Sea una pila anidada de 1 eje de `N` cuya primera etapa borra un punto `u_1 ∈ L`, con la clase de `L` primera o última. Sea `N^+ = N ∪ \{f\}`, con `f` un punto libre nuevo de `L` y peso cualquiera.
Entonces `N^+` tiene una pila anidada de 1 eje: borra `f` primero y después sigue la pila de `N` sin cambios.
Etapa de `f`: sus clases son los puntos de `R` sueltos y la clase `L_N` de los puntos de `L` de `N`. Los puntos sueltos van en el orden de los rayos de `u_1`, abriendo cada rayo. `L_N` va en la misma posición que la clase de `L` en la etapa de `u_1`.

*Prueba.* `N^+` tiene rango 3. Las rectas por `f` son `L` y las rectas `\{f, r\}`, porque `f` es libre: las clases son las dichas. Después de borrar `f` queda `N`, y la pila sigue igual.
Solo falta la transición `f → u_1`, con ventana `a(u_1)`.
- Clase de `L` última. Los cortes de `u_1` son las sumas prefijas propias de sus rayos y `a(R)`. Las sumas prefijas de los puntos abiertos contienen todas las de los rayos, y `a(R)` es el corte anterior a `L_N`. Testigo `l = l'`.
- Clase de `L` primera. Los cortes de `u_1` son `a(L_N) − a(u_1) + s`, con `s` en `\{0\}` ∪ sumas prefijas propias de rayos. Los de `f` incluyen `a(L_N) + s` para esos mismos `s`. Testigo `l = l' + a(u_1)`.
Repetí el paso para cada punto libre nuevo: la pila obtenida empieza otra vez por un punto de `L`, con su clase de `L` en la misma posición. ∎

*Control por cómputo* (`control_lema_f.py`, registro `control_lema_f.log`): `300` pilas LF de `gp5` 175 extendidas con 1 o 2 puntos libres de peso al azar. Todas pasan `check_1axis`; `202` ideales completos de otra IA.

**Alcance del Lema F.** Las construcciones OM y P1 se extienden por el Lema de puntos libres de `CUB` §4. Las LF, por el Lema F.
Las IR que empiezan por un punto de `R` no tienen extensión probada. Intenté poner `f` primero o último en `ω`: la transición de una etapa de `L` a una de `R` falla en general. No sigo.

## 4. La configuración 175

Programa: `cubrir_ir.py`. En cada punto que da z3 junta candidatos de OM, LF e IR (y P1, G1 como último recurso), controla cada uno con `check_1axis` de otra IA y elige el que cubre más puntos de una nube de 300 puntos enteros alrededor del punto. La nube solo sirve para elegir.
Luego agrega la negación de la región exacta. Tope de 30 minutos por cámara.

| Cámara | Resultado | Construcciones | OM | LF | IR | P1 | Tiempo |
|---|---|---|---|---|---|---|---|
| `40123` | **cubierta en 1 eje** (`unsat`) | 136 | 44 | 59 | 33 | 0 | 425 s |
| `01234` | sin cerrar, tope de 30 min | 262 | 59 | 130 | 71 | 2 | 1.800 s |
| `01234`, con semilla | sin cerrar, tope de 30 min | 258 | 53 | 130 | 74 | 1 | 1.800 s |
| `01243` | sin cerrar, tope de 30 min | 235 | 72 | 105 | 49 | 9 | 1.800 s |

Comparación con `CUB` §8 ter (pilas de recta fija y pilas generales, sin restricción): `40123` cerró con `877` construcciones en `1.174` s; `01234` y `01243` no cerraron en 3 horas, con `2.745` y `2.912`.

El certificado de `40123` salió de una versión anterior de `cubrir_ir.py`: sin P1, con un solo solver incremental y con la nube en punto flotante. Nada de eso cambia la validez del certificado: la verificación de abajo lo controla desde cero.

**Verificación de `40123`** (`verificar.py`, escrito aparte del programa de búsqueda; registro `pruebas/verif_40123.log`).
- Arma la geometría desde las rectas, sin `GeoGen`.
- Expande cada construcción en sus pilas explícitas: `2.124` pilas. Controla las clases de cada una con `check_stack_classes` de otra IA: `0` mal.
- Escribe con código propio el Lema 4 de cada pila. z3 responde `unsat`: no hay punto de la cámara restringida fuera de todas.
- Muestreo: `3.000` puntos enteros al azar de la cámara restringida. Todos caen en alguna pila. Esa pila pasa `check_1axis`; con masa hasta 110, `496` ideales completos de otra IA. `0` fallas.

**Enunciado probado por cómputo (C175).** Sea `N` la configuración `gp5` 175, sin puntos libres. Para todo peso `a` con orden de `R` en la cámara `40123`, `(N, a)` tiene una pila anidada de 1 eje.
*Prueba.* Si todos los anfitriones pesan a lo sumo el tercer punto de `R`, vale el Teorema RL5g de `RL`. Si no, `a` cae en la cámara restringida, y la respuesta `unsat` da una construcción válida en `a`. ∎ (por cómputo; depende de z3, del Teorema RL5g y del Lema 4)
El certificado de `40123` usa `33` construcciones IR que empiezan en un punto de `R`. Por eso no lo extiendo a puntos libres (§3).

**Las dos cámaras que no cerraron.**
- En ningún punto que dio z3 faltó una pila de 1 eje. En `01243` una corrida anterior se detuvo en `a(r) = (48, 38, 33, 3, 4)`, anfitriones `(53, 40, 46, 28, 31, 28, 43)`: las familias OM, LF e IR no hallaron pila. El buscador exacto de otra IA halló una pila P1 con `σ = (r_0, …, r_4)` (`pruebas/punto_01243.log`). Por eso P1 entró como último recurso.
- Volumen sin cubrir al final, por muestreo con enteros hasta `10^6` (`medir.py`): `0` de `1.500` puntos en `01234` y `0` de `1.500` en `01243`. Con `237` construcciones de una corrida anterior quedaban `3` de `1.500`.
- Forma de los huecos (`hueco.py`, registro `pruebas/hueco_01234.log`): los puntos que da z3 tienen pesos de `R` casi empatados. Ejemplos normalizados: `(1, 1, 0,68, 0,53, 0,12)`, `(1, 1, 0,96, 0,84, 0,76)`, `(1, 0,90, 0,88, 0,45, 0,43)`. En cada uno las familias hallaron pila (OM o LF).
- En los últimos 50 puntos la nube cubierta por la mejor construcción baja de `277` a `190` de `300` (`01234`) y de `280` a `105` (`01243`). Las regiones nuevas son cada vez más finas.
- z3 se vuelve lento: en `01234` usó `742` de los `1.706` s. Una corrida anterior con un solo solver incremental quedó 3 horas en una consulta; ahora cada consulta usa un solver nuevo con tope.
- Lectura: no hay evidencia en contra de la Conjetura A literal. El método no demuestra que estas cámaras cierren con una cantidad finita de construcciones de estas familias.

## 5. Barrido de las cámaras con 3 ejes

`lista_3ejes.py` lee los certificados del Teorema L5 (`../cubrimiento/certs_gp5.jsonl.gz`) y toma las cámaras cuyo certificado usa la familia D: `301` cámaras en `22` configuraciones. Sin la configuración 175 quedan `298`.
`barrer_uneje.py` corre `cubrir_ir.py` en cada una, con la restricción de §1 y tope de 240 s. Tres trabajadores, por la cola.

Primera pasada: tope de 240 s. Las primeras `85` cámaras usaron un presupuesto de búsqueda de 3 s por punto; el resto, 1 s.
Segunda pasada: las `16` cámaras cortadas, otra vez desde cero, con tope de 900 s.

| Pasada | Cámaras | Cubiertas (`unsat` del programa) | Cortadas | Construcciones de las cubiertas | Máximo | Más lenta |
|---|---|---|---|---|---|---|
| 1 (240 s) | 298 | 282 | 16 (4 de la conf. 149, 12 de la 157) | 16.048 | 143 | 227 s |
| 2 (900 s) | 16 | 14 | 2 (`157 24301`, `157 23401`) | 2.175 | 247 | 532 s |

Por configuración, todas las cámaras de las configuraciones 25, 59, 67, 68, 105, 115, 116, 117, 118, 149, 150 a 155, 158, 176, 177 y 178 quedaron cubiertas. En la 157 quedaron `49` de `50`.
Familias en los certificados finales de las `296` cámaras cubiertas por el programa: `6.887` OM, `7.140` LF, `4.194` IR, `2` P1, `0` G1.
La familia G1 no hizo falta. P1 entró dos veces.

**Dos casos de borde.**
- `157 24301` (segunda pasada): el programa se cortó por tope en la última consulta a z3. El verificador aparte, con todo el certificado, obtuvo `unsat`. La cuento como cubierta, con esa salvedad.
- `157 23401`: z3 da un punto sin cubrir tanto en el programa como en el verificador. **No cerró.**

Certificados: `certs_3ejes.jsonl.gz` (primera pasada) y `certs_3ejes_segunda.jsonl.gz` (segunda), una línea por cámara; SHA-256 en `huellas.txt`. `python3 empaquetar.py desempaquetar PAQUETE DIR` recrea un archivo por cámara. Resúmenes: `resumen_barrido.jsonl`, `resumen_segunda.jsonl`.

**Verificación del barrido** (`verificar_lote.py`, el mismo verificador aparte de §4, con 300 puntos al azar por cámara; `verif_3ejes.jsonl`, `verif_3ejes_segunda.jsonl`).
- Primera pasada: las `282` cámaras cubiertas dan `unsat` también en el verificador. De las `16` cortadas, `15` dan `sat` y una (`157 40213`) da `unsat`.
- Segunda pasada: las `14` cubiertas dan `unsat`; `157 24301` da `unsat`; `157 23401` da `sat`.
- `168.723` pilas explícitas, `0` con clases mal. `94.164` puntos de muestra dentro de alguna pila; todas pasan `check_1axis`; `29.111` ideales completos de otra IA. `0` fallas.

**Enunciado probado por cómputo (B3).** Sea `(conf, cámara)` una de las `298` cámaras de `gp5` (sin la configuración 175) donde el certificado del Teorema L5 usa 3 ejes, salvo `157 23401`. Sea `N` esa configuración tal como la lista `barrer_liviano.configuraciones(5)`, con los puntos libres que esa lista agrega para tener 2 puntos en `L` y ninguno más. Para todo peso de esa cámara, `(N, a)` tiene una pila anidada de 1 eje.
*Prueba.* Como en C175: el Teorema RL5g cubre los pesos con todos los anfitriones a lo sumo el tercer punto de `R`, y la respuesta `unsat` cubre el resto. ∎ (por cómputo)
Alcance. Solo `2` de los `282` certificados de la primera pasada no usan construcciones IR que empiezan en `R`. Entonces el Lema F no alcanza para agregar puntos libres: el enunciado no cubre configuraciones con más puntos libres.

## 6. Qué no se probó

- Las cámaras `01234` y `01243` de la configuración 175, y `157 23401`, siguen sin certificado de 1 eje.
- Las configuraciones con puntos libres agregados: el Lema F cubre LF, y `CUB` §4 cubre OM y P1. Las IR que empiezan en `R` no tienen extensión probada.
- Las cámaras de `gp5` donde el Teorema L5 no usó 3 ejes: no las barrí. Muchas ya están en 1 eje por los certificados de `CUB` (familia OM), pero eso vale sin restricción y solo con recta fija: no lo volví a revisar.
- Los tipos con ternas colineales (`c3a`, `c3b`).
- Todo depende de z3, del Lema 4 y del Teorema RL5g.

## 7. Ideas sin verificar

- Los huecos están cerca de empates entre pesos de `R`. Una familia con regiones que contengan un entorno de esos empates podría cerrar las dos cámaras.
- Una regla con los rayos ordenados de otra forma (por ejemplo, por peso) agrandaría la unión de LF e IR.
- Un lema de extensión a puntos libres para IR permitiría pasar de la configuración 175 sin puntos libres a toda la familia.

## 8. Archivos y cómo correr

| Archivo | Qué hace |
|---|---|
| `uneje_lib.py` | Familias LF e IR: búsqueda en un punto, región exacta (unión), validez numérica |
| `cubrir_ir.py` | Cubrimiento de una cámara con OM, LF, IR, P1 y G1 |
| `cubrir_uneje.py`, `cubrir_voraz.py` | Versiones anteriores (solo OM, LF, G1). Las usa `cubrir_ir.py` |
| `semilla.py` | Semilla por cubrimiento voraz sobre una muestra global |
| `barrer_uneje.py`, `lista_3ejes.py`, `empaquetar.py` | Barrido de las cámaras con 3 ejes y empaquetado |
| `verificar.py`, `verificar_lote.py` | Verificador aparte: pilas explícitas, Lema 4 propio, z3, muestreo con la biblioteca de otra IA |
| `medir.py`, `hueco.py`, `analizar.py`, `buscar_punto.py`, `bench_z3.py` | Medidas y diagnóstico |
| `control_lema_m.py`, `control_lema_f.py` | Controles de los lemas |
| `sondeo_lf.py`, `sondeo_reglas.py` | Sondeos iniciales |
| `pruebas/` | Certificados y registros de la configuración 175 |

```
python3 cubrir_ir.py 175 40123 1800 SALIDA.json.gz tercero 3     # una cámara; usar la cola
python3 verificar.py pruebas/ir_40123.json.gz 3000                # verificador aparte; usar la cola
python3 barrer_uneje.py 0 3 certs_3ejes 240 camaras_3ejes_sin175.json   # barrido, trabajador 0 de 3
python3 empaquetar.py desempaquetar certs_3ejes.jsonl.gz certs_3ejes      # recrea los certificados
python3 verificar_lote.py certs_3ejes 300 0 3 SALIDA.jsonl        # verificación del barrido
python3 control_lema_m.py 300 2; python3 control_lema_f.py 300 2
```
