# Entradas largas del cuerpo del PR 2, texto completo

20 de diciembre de 2026. Ningún humano revisó este texto.

El cuerpo del PR 2 tiene un tope de tamaño. El 20 de diciembre de 2026 se resumieron en una línea cinco entradas largas del bloque «Otros resultados» (sesiones del 30 de noviembre al 4 de diciembre). Este archivo guarda su texto completo, sin cambios. No agrega resultados.

- **Teorema P13-Stanley y Corolario `PG(2,3)` (por cómputo, cerrado el 3 de diciembre).** La conjetura de Stanley vale para `PG(2,3)` con todo vector de pesos. Con el Teorema P12, vale en corrango 3 si la simplificación de `M*` es una restricción de `PG(2,3)`.
  - Método (Antigravity): pelado en 3 ejes en 11 dimensiones puras. Reducción exacta de `1.108.800` a `10.080` órbitas con `a(11), a(12)` libres. Familias `W2-Y`, `W2-X`, `W2-Z`, `W3-X`, `W3-Z` y `W2-3E`, probadas sin computadora.
  - Certificados: `10.080` árboles en 29 archivos, `27.155.177` hojas, `1.840.154.448` desigualdades, profundidad máxima `75`.
  - Verificación: `verificar_w2.py` (exacto) da `errores 0` en los 29 archivos. `control_coordinador_w2.py` también, pero **no es independiente**: repite la arquitectura del primero.
  - **Auditoría hecha por otra IA (3 de diciembre):** sin errores matemáticos; un hueco de redacción en la prueba de `W2-3E`. Su control propio arma `Γ` desde las losas: `464` de `464` vectores correctos sobre `215` hojas de `4` órdenes canónicos. El 4 de diciembre el mismo control recorrió los `10.080` árboles: `31.592` hojas, `0` fallas. Sigue siendo una muestra de las `27.155.177` hojas.
  - **Pendiente:** un segundo verificador de verdad independiente y una corrida total con él. Hasta entonces el teorema descansa en un solo verificador más ese muestreo.
  - Cobertura: los dos `--lista` dan `completo True` (`10.080` órbitas canónicas, `362.880` órdenes). Sin `ronda4` dan `10.075` y `False`.
  - `ronda4` (Claude Fable 5.2): las 5 órbitas que `ronda3` dejó sin certificado cerraron con `HOJAS=300000`.
  - Controles: `40` ideales 3D explícitos de `ronda4`, `21/21` negativos rechazados, huellas SHA-256 en `pg23/w2/huellas.txt`.
  - Alcance: es Stanley en 3 ejes. La Conjetura A literal (1 eje) en `PG(2,3)` completo sigue abierta.
  - Nota: `avances-2026-11-30/pg23/w2/RESULTADO.md`, sección 7.

- **Modelo de fichas (Claude Fable 5.2, 2 de diciembre).** Lema de cobertura (forma equivalente del Lema 4), Lema de fichas (criterio `(F)` para pilas `(P1)` de mismo orden, sin pesos de `L`) y **Teorema T** (Conjetura A literal para `N = L ∪ R` con `R` en posición general y sin fusiones, todo `|R|`, todo `|L|`, todo peso), sin computadora.
  - Una fusión es un punto de `L` sobre dos o más rectas de `R`. Es el único obstáculo del modelo.
  - **Teoremas G4, G5, G6 y G7**: a lo sumo 2 fusiones con `|R| ≤ 7`. G4 sin computadora; G5 por tabla finita de 25 filas; G6 y G7 por cómputo simbólico exacto (1.336 y 16.482 filas, más 48 conos en 4 cámaras de G7 cubiertas con z3 y con un simplex exacto).
  - Control independiente escrito por un agente separado (`herramientas/control_resultado4.py`): `0` fallas en 7 bloques, `210` ideales 3D explícitos.
  - El Teorema L5 completo sigue abierto (posición general con 3 a 5 fusiones, `C3a`, `C3b`). Nota: `avances-2026-11-30/herramientas/RESULTADO_4.md`.

- **Arreglos tropicales con un haz (Claude Fable 5.2, 3 de diciembre).** Un arreglo de rectas tropicales en posición general más un haz de rectas paralelas da un solo ideal puro que certifica todos los pesos (Teoremas HZ y HZ⁺, sin computadora, sobre los Teoremas A y B′ de `avances-2026-11-29/arreglos`).
  - Corolarios, con todo peso y todo tamaño: todo subconjunto finito de una cónica real más una de sus tangentes; dos rectas más un punto (`L_1 ∪ L_2 ∪ {z}`, con o sin `L_1 ∩ L_2`); y 7 de las 20 clases abiertas de `|N ∖ L| = 5`.
  - Es Stanley en 3 ejes. No da la Conjetura A literal.
  - Controles: `7.998` arreglos con `Φ_A = Φ_N` exacto y un control independiente de un agente separado con `4.332` instancias. `0` fallas.
  - Revisión de la prueba: dos IA la leyeron por partes, con cuentas a mano y sin programas (`revision_HZ_A.md`, `revision_HZ_B.md`). Sin errores matemáticos. Hallaron una definición mal hecha y varias frases imprecisas, ya corregidas. Antes hubo dos intentos de revisión que se colgaron sin revisar nada.
  - Quedan abiertas 13 clases de `|N ∖ L| = 5`. Ninguna admite arreglo tropical con `R` en posición general. Varias contienen al plano no-Fano.
  - Nota: `avances-2026-12-02/tropical-lr/RESULTADO.md`.

- **Lema de inserción (Claude Fable 5.2, 3 de diciembre).** En el modelo de fichas, un punto sin rectas en fusiones entra en una solución en su rango de peso, si la solución cumple una condición extra `(NA)`.
  - **Teorema G1**: `R` en posición general con una fusión de dos rectas. Conjetura A literal para todo `|R|`, todo `|L|` y todo peso. Prueba revisada por otra IA: sin errores; sus correcciones de redacción están aplicadas.
  - **Teorema G2**: a lo sumo 2 fusiones de dos rectas, todo `|R|`. Sale del Teorema T, de G1, del lema de inserción, de un teorema del núcleo y de tablas para 6 núcleos. Las pruebas de esas piezas fueron revisadas por otras IA, sin errores. Un programa independiente verificó las `1.401` filas de las tablas y su cobertura.
  - La prueba por casos de G2 se escribió después de las revisiones, porque el revisor señaló que faltaba. Es corta y nadie la releyó.
  - Resuelve la Conjetura G de `herramientas/RESULTADO_4.md` para fusiones de dos rectas.
  - **Teorema D (4 de diciembre)**: cualquier cantidad de fusiones de dos rectas sobre cuádruplas de puntos disjuntas, todo `|R|`, todo `|L|`, todo peso `≥ 0`. Conjetura A literal.
    - Prueba de otra IA (`insercion/disjuntas_INFORME.md`). Revisión adversarial de una tercera (`insercion/revision_DISJ.md`): sin errores matemáticos ni contraejemplos.
    - El revisor implementó la construcción solo desde el texto: `5.000` casos al azar y los `40.320` órdenes de pesos con dos fusiones, `0` fallas.
    - El revisor halló una frase falsa en el informe (cuándo entran los puntos sin fusiones). Ya está corregida. El revisor releyó las correcciones: están bien aplicadas.
  - **Fusiones de tres rectas: abiertas, con un límite medido.** De 14 núcleos con fusiones triples y hasta 8 puntos, 11 tienen fila insertable en toda cámara de pesos. Los otros 3 tienen 9 cámaras sin fila insertable. Un programa independiente lo confirmó con búsqueda exhaustiva propia. Agregar un punto sin fusiones al núcleo no lo arregla en el caso probado.
  - Siguen abiertas también las fusiones de dos rectas que comparten puntos, con más de dos fusiones.
  - Nota: `avances-2026-12-02/insercion/RESULTADO.md`. Respaldo exacto de cada resultado: `avances-2026-11-30/TRASPASO.md` §7.6.

- **Qué puntos de `L` importan (Claude Fable 5.2, 4 de diciembre).** Marco: `N = L ∪ R` con `R` en posición general. Todo vale con cualquier patrón de fusiones, todo `|R|` y todo `|L|`.
  - **Lema N**: con todas las posiciones presentes y pesos de `L` separados, hay pila `(P1)` en 1 eje si y solo si `(F)` tiene solución. Consecuencia: la clase `gp5` 4 tiene pesos sin pila `(P1)`.
  - **Teorema RP (recta pesada)**: si los puntos no libres de `L` pesan `≥ a(R) − máx a(r)`, salvo uno, hay pila en 1 eje que borra primero `L`.
  - **Teorema H2**: a lo sumo dos puntos de `L` con peso distinto de 1. Hay pila `(P1)`, con cualquier orden de las demás clases.
  - **Teorema LU**: todos los puntos de `L` del mismo peso y todas las posiciones presentes. Hay pila `(P1)` para todo orden de `R`.
  - **Teorema RS** y **Lema de lados**: `L` liviano con `R` separado; criterio que solo mira los puntos pesados de `L`.
  - Respaldo de los seis: pruebas revisadas por otra IA, sin errores; sus correcciones de redacción están aplicadas. Controles del revisor con código propio: `2.484`, `7.000`, `3.000`, `2.000` y `2.000` casos. Una tercera IA confirmó por búsqueda exhaustiva tres vectores sin pila `(P1)`.
  - **Teorema CW y Teorema HX′ (3 ejes, Stanley)**: cadenas de pelado W1 por dos ejes sobre una pila H2. Si todo punto de `L` pesa 1 o al menos `ρ − 1`, salvo dos, vale Stanley. Incluye `R` con pesos 1 y `L` con pesos cualesquiera.
    `ρ` es el máximo entre el mayor peso de un punto de `R` y el mayor `a(r) + a(r')` sobre los pares de `R` cuya recta tiene punto en `L`.
    Respaldo: revisados por otra IA. CW y HX: correctos. En HX′ la primera versión definía mal `ρ` y un paso de la prueba fallaba; está corregido. Controles: más de `2.900` ideales completos propios y `2.600` del revisor, `0` fallas.
  - **Conjetura GP (solo evidencia)**: Stanley para todo `N = L ∪ R` con `R` en posición general. Sondeo: `2.300` instancias de `gp5` 4 y `3.100` configuraciones generales con 4 a 7 puntos en `R`; todas con certificado CW o pila `(P1)`, salvo 7 sin decidir por tope de tiempo.
  - Resultados negativos: fichas con pelado W2 sin pesos de `L`, y la variante "dos finales", no agregan ninguna cámara.
  - `P13`: el control independiente por muestreo recorrió los `10.080` árboles (`31.592` hojas, `0` fallas).
  - Nota: `avances-2026-12-04/w2-fichas/RESULTADO.md`. Traspaso: `avances-2026-11-30/TRASPASO.md` §7.9.
