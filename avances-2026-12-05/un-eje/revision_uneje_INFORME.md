6 de diciembre de 2026. Autor: Claude Sonnet 5.5 (Anthropic), revisor adversarial. Ningún humano revisó este texto.

# Revisión de `un-eje/RESULTADO.md` (pilas de 1 eje, hasta 5 puntos fuera de `L`)

Carpeta: `avances-2026-12-05/un-eje/`. Todos mis archivos se llaman `revision_uneje_*`.
No importé `uneje_lib.py` ni `verificar.py`. Leí solo las líneas de la restricción (`cubrir_ir.py`, `verificar.py`, `RES_IDX` de `uneje_lib.py`), después de escribir mis programas.
Usé de los archivos del autor solo los datos: certificados, `barrer_liviano.py` (únicamente las funciones puras del índice de configuración) y `certs_gp5.jsonl.gz`.

## 1. Veredicto por ítem

| Ítem | Veredicto |
|---|---|
| 1. Lógica del enunciado | Correcta, con dos precisiones de redacción (§3). La lista de 298 está bien armada. |
| 2. Lemas M y F | Las dos pruebas son correctas. Las controlé en 1.500 casos cada una, sin fallas. |
| 3. Certificados con z3 | `unsat` en 297 de 298 cámaras. Falla solo `157 23401`, como dice el texto. Más la cámara `175 40123`: `unsat`. |
| 4. Control por puntos | 18.000 vectores: todos tienen pila anidada. 10.425 ideales completos sin fallas. |
| 5. Afirmaciones de más | Ninguna falsa. Hay diez imprecisiones menores (§3). Un hallazgo a favor del texto: la restricción no hace falta (§2.3). |

## 2. Números exactos

### 2.1 Lista de cámaras (`revision_uneje_lista.py`, `.log`)
- `certs_gp5.jsonl.gz`: 12.353 líneas. 3 no tienen `datos`. Quedan 12.350 claves (configuración, cámara), sin repetidas.
- Cámaras con alguna construcción de familia `D` (prueba estructurada, no por subcadena): **301** en 22 configuraciones.
- Sin la configuración 175: **298** en 21 configuraciones. Las tres de la 175 son `01234`, `01243`, `40123`.
- Mi lista es igual a `camaras_3ejes.json` (301) y a `camaras_3ejes_sin175.json` (298).
- Las 298 claves son exactamente las de los certificados del barrido (unión de las dos pasadas).
- Las 21 configuraciones tienen de 3 a 7 anfitriones. Ninguna lleva punto libre agregado. Chequeé las 188 configuraciones: cada par de puntos está en una sola recta.
- Las 298 claves están en el paquete de RL5g, con el mismo representante de órbita.

### 2.2 Restricción
- Cámara: `V[o_i] ≥ V[o_{i+1}]`. Restricción del texto: `∨_u V[u] ≥ V[o[2]]`, con `u` los anfitriones y `o[2]` el tercer punto (índice 2 desde 0).
- RL5g usa `V[u] ≤ V[o[2]]` para todo anfitrión (`COTA=tercero` vale índice 2). El complemento exacto en la cámara es `∃u: V[u] > V[o[2]]`.
- La restricción del texto usa `≥`. Es un superconjunto del complemento por los empates. Cubrir más es más fuerte. Por eso la lógica es correcta, también con empates.
- Corrí z3 con las dos formas: `ge` (texto) y `gt` (complemento exacto). Dieron resultados idénticos en los 314 certificados.
- Extremo a extremo (`revision_uneje_union.py`): 17.880 vectores enteros de la cámara, sin restricción, con muchos empates. 1.961 cumplen la hipótesis de RL5g y 15.919 no. Todos tienen pila: los primeros por el certificado de RL5g, los otros por el certificado del texto. 0 sin pila.

### 2.3 Certificados con z3 (`revision_uneje_z3.py`, `revision_uneje_z3_175.py`)
Armé la región con mi Lema 4 y un programa dinámico sobre las dos posiciones de la clase de `L` en cada etapa de `L`. z3 5.4.1, pesos reales positivos salvo que diga lo contrario.

| Modo | Certificados | `unsat` | `sat` | z3 total | z3 máximo |
|---|---|---|---|---|---|
| `ge` (texto) | 314 | 298 | 16 | 354 s | 40 s |
| `gt` (complemento exacto) | 314 | 298 | 16 | 361 s | 44 s |
| `none` (sin restricción) | 314 | 298 | 16 | 421 s | 40 s |
| `ge`, pesos enteros | 314 | 298 | 16 | 541 s | 40 s |

- Los 314 son los 298 de la primera pasada más los 16 de la segunda.
- Certificados finales (segunda pasada si existe): **297 de 298 `unsat`**. El único `sat` es `157 23401`.
- Los 16 `sat` son los 15 de la primera pasada cortados por tope más `157 23401` de la segunda. Los 16 puntos que da z3 son huecos reales: en cada uno verifiqué con aritmética exacta que están en la cámara, cumplen la restricción y ninguna construcción es válida (`revision_uneje_sat.py`).
- Dos diferencias con el estado que registró el autor, y las dos están en el texto. `157 40213` en la primera pasada: el programa cortó y yo obtengo `unsat`. `157 24301` en la segunda: igual. Esa cámara cuenta como cerrada por el verificador del autor. Ahora la confirma también mi programa, en los cuatro modos.
- Cámara `175 40123` (`pruebas/ir_40123.json.gz`): **`unsat`** en `ge`, `gt` y `none`, 8,3 s. 136 construcciones: 44 OM, 59 LF, 33 IR. Las 33 IR empiezan en `R`.
- Certificados parciales de la 175 (`ir2_01234`, `ir2_01243`, `irsem_01234`): `sat`. No cierran, como dice el texto.
- Hallazgo: el modo `none` también da `unsat` en 297 de 298 y en `175 40123`. Los certificados cubren toda la cámara, no solo la parte restringida. En 29.800 vectores con todos los anfitriones `≤` el tercero (`revision_uneje_sinrestriccion.py`), ninguno quedó sin construcción. Entonces estas 297 cámaras y la 175 `40123` tienen pila de 1 eje para todo peso sin usar RL5g. Esto es mío y depende de z3.
- Control extra del Teorema RL5g con mi Lema 4: **12.350 de 12.350** cámaras de `gp5` dan `unsat` (hipótesis: todos los anfitriones `≤` el tercero). z3: 1.210 s en total, máximo 1,2 s. Incluye las 298 de la lista. No es lo que pediste. El texto tomaba RL5g como dado.

### 2.4 Lemas (`revision_uneje_lemas.py`, `.log`)
Semilla 20261206. Configuraciones al azar entre las 188, pilas y órdenes `ω` al azar.
- **Fórmula de `h` propia** contra fuerza bruta (subconjuntos de elementos, masa ≤ 12): 150 casos, 0 diferencias. La uso en todos los controles de ideal.
- **Lema M:** 1.500 pilas LF válidas con la clase de `L` última en las etapas de `P`. 4.500 variantes (`a(u_1)` cambiado, `a(u_2..u_p)` subidos): 0 fallas. 38.308 cambios de solo `a(u_1)`: 0 cambios de validez, en válidas e inválidas.
  Control negativo: bajar a 1 un `a(u_t)`, `t ≥ 2`, rompe la pila en 636 de 1.143 casos.
- **Lema F:** 1.500 pilas válidas que empiezan en un punto de `L` (mezcla LF/IR). Extendí con 1 o 2 puntos libres de peso al azar. 1.500 extensiones: 0 fallas del Lema 4. 1.434 ideales completos (orden, pureza, conteo contra `h`): 0 fallas.
  Control negativo: la clase de `L` en la posición contraria rompe la extensión en 1.243 de 1.500 casos.
  Las clases de `f` coinciden con la geometría de `N^+` en todos los casos.

### 2.5 Control por puntos (`revision_uneje_puntos.py`, `.log`)
Certificado final de cada una de las 298 cámaras, más `175 40123`. Vectores con cámara y restricción `≥`. Para cada uno: busco una construcción cuya región (programa dinámico) lo contenga, repito con la pila explícita, y con masa ≤ 100 armo el multicomplejo completo.
- Corrida normal (semilla 20261206, 40 por cámara, pesos 1 a 60): 11.980 vectores. 11.980 con pila anidada. 8.543 ideales completos. 0 fallas.
- Corrida de borde (semilla 77, 20 por cámara, pesos hasta 10^6, empates y casi empates con el tercero): 6.020 vectores. 6.020 con pila. 1.882 ideales completos. 0 fallas.
- Total: 18.000 vectores y 10.425 ideales completos (orden, pureza, conteo igual a `h`). 0 fallas.
- Programa dinámico y pila explícita coinciden siempre. La fórmula z3 coincide con mi evaluación numérica en 9.000 pares (construcción, punto) (`revision_uneje_formula.py`).
- Primera construcción válida: 13.011 OM, 2.481 LF, 2.508 IR.
- En `157 23401` los vectores al azar cayeron todos en alguna construcción. Los huecos de z3 son finos.

### 2.6 Recuentos del texto que reproduje (`revision_uneje_resumen.py`)
- Primera pasada: 282 cubiertas, 16 cortadas (4 de la 149, 12 de la 157). Segunda pasada: 14 cubiertas, 2 cortadas. Coincide.
- Construcciones de las cubiertas: 16.048 (máximo 143) y 2.175 (máximo 247). Coincide.
- Familias en las 296 cubiertas: 6.887 OM, 7.140 LF, 4.194 IR, 2 P1, 0 G1. Coincide.
- Pilas explícitas en los 314 certificados: 168.723. Coincide. En `40123`: 2.124. Coincide. 877, 2.745 y 2.912 construcciones del certificado antiguo de CUB: coinciden.
- Certificados de la primera pasada sin IR que empiecen en `R`: 2 de 282 (`178 01324` y `25 01234`). Coincide.
- Configuración 157: el programa cerró 48 de 50. Con `24301` por el verificador son 49. Coincide con "49 de 50".

## 3. Errores o imprecisiones, con corrección sugerida

1. **La restricción no se necesita.** El texto dice que el resto lo cubre RL5g. Eso es cierto. Pero mi `unsat` en modo `none` muestra que los certificados cubren toda la cámara. Corrección: agregá una nota con ese hecho. Podés enunciar B3 y C175 como "pila de 1 eje para todo peso de la cámara", sin RL5g, para esas 297 cámaras y la `175 40123`. Verificalo con tu verificador en modo sin restricción.
2. **Puntos libres en la tabla de §0.** La fila B3 y la "Lectura corta" no dicen que el enunciado es para `N` sin puntos libres agregados. Lo dicen bien §4 (C175) y §5. Corrección: copiá la frase de alcance a la fila B3. En estas 21 configuraciones el número de puntos libres agregados es 0, así que "los que esa lista agrega" queda vacío. Podés decirlo.
3. **Fila C175 de la tabla.** Dice "para todo peso" sin aclarar "sin puntos libres". Mismo arreglo.
4. **Notación `o_3`.** El texto escribe `o_3` para el tercer punto. El código usa `o[2]` (índice desde 0). Es consistente, pero se presta a error. Corrección: escribí `o_(3)` con "tercero en orden de peso" o `o[2]` con índice desde 0.
5. **`orden` truncado.** En 2.333 de 8.594 construcciones LF y en 276 de 4.794 IR, el campo `orden` es más corto que `P + σ` o que `orden_completo`. La pila termina cuando el resto es colineal. El texto no lo explica. Tampoco dice cómo se ordenan en la regla de `L` los puntos de `R` que la pila nunca borra. Se ordenan por `σ` completo. Corrección: documentá ambas cosas en §2.
6. **Fila A175.** Dice "en ningún punto faltó pila de 1 eje". §4 cuenta que en una corrida las familias OM, LF e IR no hallaron pila y que P1 sí. La frase vale solo con P1 incluida. Además, "0 de 1.500" es muestreo, no prueba. Corrección: decir "evidencia por muestreo, con P1".
7. **Lema M.** Es correcto, pero la prueba dice que el corte `a(R)` existe siempre. Si `P = L` no hay clase de `L` en la última etapa de `P`, y `a(R)` es el total, no un corte propio. La conclusión no cambia. Corrección: agregá "si la clase de `L` es vacía, no hay corte `a(R)`". Además el Lema M no se usa en ningún resultado ni certificado del texto.
8. **Lema F.** Pide implícitamente que `L` tenga al menos 2 puntos (la clase de `L` en la etapa de `u_1` no vacía). Se cumple siempre acá. Corrección: agregalo al enunciado. El texto dice que solo las LF se extienden. Las IR que empiezan en un punto de `L` también se extienden por el mismo lema.
9. **Frase de §3 sobre IR que empiezan en `R`.** "Falla en general" se confirma: con `f` primero en `ω` la pila extendida se rompe en 405 de 476 casos, y con `f` último en 356 de 476 (`revision_uneje_ir_libres.py`, muestra del punto de cada construcción, `f` de peso al azar). No es una prueba de que no exista otra extensión.
10. **"Otras 298 cámaras" en la Lectura corta.** "Las otras" sugiere que son distintas de las de la 175. Son las 298 de las configuraciones sin la 175. Redacción menor.

Las pruebas de los Lemas M y F, línea por línea, no tienen errores. Detalle de los pasos que controlé:
- Lema M: los cortes de las etapas de `P` solo usan pesos de `R` (clase de `L` última). Los de las etapas de `R` usan pesos de `R` y de `L ∖ P`. El peso de `u_t` solo aparece en la ventana de la transición que llega a su etapa. Esa condición es monótona. La etapa de `u_1` no tiene transición de entrada.
- Lema F: la etapa de `f` tiene como clases los puntos sueltos de `R` y la clase `L_N`. Con la clase de `L` última, el testigo es `l = l'`. Con la clase primera, el testigo es `l = l' + a(u_1)`, que cae justo en el borde de la ventana. La iteración con más puntos libres funciona porque la pila obtenida vuelve a empezar en un punto de `L`.

Observación sin prueba: con la clase de `L` primera en todas las etapas de `P`, subir `a(u_t)` tampoco rompió la pila en 641 de 641 casos. La hipótesis "última" del Lema M parece suficiente, no necesaria.

## 4. Qué no pude verificar

- La validez de `unsat` de z3. Lo repetí en cuatro modos (reales, enteros, dos formas de restricción), y los puntos `sat` los verifiqué a mano. Pero no tengo un segundo resolvedor. No instalé uno.
- El Teorema 1 y el Lema 4, como teoremas. Los controlé por cómputo: 10.425 ideales completos, con `h` por mi fórmula de Tutte, que contrasté con fuerza bruta en 150 casos. Eso respalda ambos en los casos probados, no los prueba.
- La corrección de mi geometría más allá de que cada par de puntos esté en una sola recta y de que las clases de las 13.388 construcciones LF e IR coincidan con las filas que guardó el autor. El índice `ci` salió de `barrer_liviano.configuraciones(5)`. Lo contrasté con los lugares virtuales de las 7.897 omegas OM: todos exactos.
- El estado de `157 23401`. En su hueco de z3 (`a = (123, 111, 191, 189, 186; u: 175, 80, 398, 195, 186, 126)`, masa 1.960) una búsqueda al azar halló una pila LF en 151 estructuras (Lema 4 sí; ideal completo no, por la masa). Es evidencia de que el hueco es del certificado y no de la conjetura. No es una construcción nueva certificada.
- Los verificadores de otras IA y las muestras del autor (94.164 puntos, 29.111 ideales): no los repetí. Hice los míos.
- Las cámaras `01234` y `01243` de la 175, y los casos con más puntos libres. Están fuera del alcance del texto.
- Tipos con ternas colineales (`c3a`, `c3b`): no los toqué.

## 5. Archivos creados

Programas: `revision_uneje_lib.py`, `revision_uneje_lista.py`, `revision_uneje_z3.py`, `revision_uneje_z3_175.py`, `revision_uneje_sat.py`, `revision_uneje_formula.py`, `revision_uneje_puntos.py`, `revision_uneje_union.py`, `revision_uneje_lemas.py`, `revision_uneje_rl5g.py`, `revision_uneje_ir_libres.py`, `revision_uneje_hueco.py`, `revision_uneje_sinrestriccion.py`, `revision_uneje_resumen.py`.
Registros: los `revision_uneje_*.log` y `revision_uneje_*.jsonl` de la misma carpeta. Entre ellos `revision_uneje_resumen.log` (recuentos y resultados de z3), `revision_uneje_lemas.log`, `revision_uneje_puntos.log`, `revision_uneje_puntos_borde.log`, `revision_uneje_union.log` y `revision_uneje_rl5g_todas_resumen.log`.
Datos: `revision_uneje_lista298.json`, `revision_uneje_puntos_sincubrir.json`, `revision_uneje_puntos_borde_sincubrir.json` (vacíos: 0 puntos sin cubrir).
