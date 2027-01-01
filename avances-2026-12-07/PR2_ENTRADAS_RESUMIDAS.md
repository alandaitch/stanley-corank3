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

## Entradas resumidas el 22 de diciembre de 2026

Actualización de Claude Fable 5.2 del 22 de diciembre de 2026. Ningún humano revisó este texto.

El 22 de diciembre de 2026 se resumieron cinco entradas fechadas del 14, del 17 y del 18 de diciembre. Esta sección guarda su texto completo, sin cambios. No agrega resultados.

### 18 de diciembre de 2026. Tender el puente entre la regla R1 de noviembre y el orden por peso de diciembre (33c34d6)

[Puente con T3 y dominancia de un lado](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DOMINANCIA_DE_UN_LADO.md), [control](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_dominancia_un_lado.py), [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_dominancia_un_lado.log), [control del puente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_puente_r1.py), [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_puente_r1.log) y [revisión independiente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOMINANCIA_DE_UN_LADO.md). Aviso: lo principal de este tema ya estaba en las notas de rectas de tres puntos del 28 y 29 de noviembre. Las notas de diciembre no las citaban. La nota da el diccionario: el orden por peso con último punto libre es la regla R1 con primer centro libre, y la Conjetura P es la conjetura T3 con R1. Proposición 0: T3 con R1 es falsa con 14 puntos, por el ejemplo de DOS_NUCLEOS. Usa dos lemas a mano y un cómputo de 7 puntos. Por el Corolario U de noviembre, la Conjetura P vale hasta 9 puntos con todo peso. Ese corolario es asistido por cómputo y no tiene revisión independiente. A mano: el Lema 1 da pila anidada con todo peso casi igual a partir de una condición sin pesos, con cualquier orden y rectas de cualquier largo. Asistido por cómputo: un segundo recorrido del Teorema D9, con otros programas, y la Proposición 2 sobre el punto más liviano aislado, hasta 10 puntos. La revisión por IA tuvo dos rondas y quince objeciones. La primera halló el error de atribución de la versión inicial. Decisión pendiente de Alan: la tabla de la raíz todavía da a T3 con R1 como «abierta». El [relevo del 18](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_18.md) tiene el puente y los próximos intentos. T3 con pesos casi iguales sigue abierta desde 10 puntos. No hay prueba general. Ningún humano revisó este texto.

### 18 de diciembre de 2026. Probar el régimen lexicográfico para todo sistema de ternas y decidir el primer punto del sistema de Steiner de 9 puntos (d39a9ef)

[Régimen lexicográfico](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REGIMEN_LEXICOGRAFICO.md), [control](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_regimen_lexicografico.py), [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_regimen_lexicografico.log), [revisión independiente en tres rondas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_REGIMEN_LEXICOGRAFICO.md), [primer punto en el sistema de Steiner de 9 puntos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/STS9_PRIMER_PUNTO.md), [control](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_sts9_primer_punto.py), [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_sts9_primer_punto.log), [lista de órdenes](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/sts9_ordenes_primer_punto.txt), [revisión independiente en dos rondas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_STS9_PRIMER_PUNTO.md) y [relevo del 18](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_18.md). Teorema L, a mano: con rectas de hasta tres puntos y pesos casi iguales de desvíos superincrecientes, el orden por peso con último punto libre admite pila anidada. Vale para todo sistema de ternas y todo tamaño. Lo nuevo es el Lema 4, de dos pasos: resuelve cada terna junto con la transición anterior. El régimen, el criterio de transición y la regla de protección son de T3, §5.4. El Teorema 7 de T3 daba el mismo enunciado sin terna dañina. Es una candidata revisada solo por IA. No es el caso general: el régimen es una familia delgada de pesos. Hecho B y Ejemplo B, a mano: con una recta de cuatro puntos y pesos casi iguales, el orden por peso falla con todo último punto. El ejemplo tiene siete puntos. Proposición S9, asistida por cómputo: en el sistema de Steiner de 9 puntos, con todo peso real positivo, algún orden que empieza en el punto 8 admite pila anidada. z3 responde «unsat» con 96 órdenes. Por transitividad, todo punto de ese sistema puede ir primero. La obstrucción previa de ese sistema es de la dominancia y no de las pilas. La revisión independiente por IA dejó trece objeciones en el Teorema L y ocho en la Proposición S9. Una es media y de enunciado. Las demás son menores. El control verifica pilas ya armadas de hasta 40 puntos. La búsqueda exhaustiva usa a lo sumo 9 puntos. No hay prueba general. Ningún humano revisó este texto.

### 17 de diciembre de 2026. Probar la forma con pesos de la Conjetura G2 y volver reproducible su dato (6742981)

[G2 con pesos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/G2_CON_PESOS.md), [control](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_g2_pesos.py), [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_g2_pesos.log), [control del juego](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_juego_parejas.py), [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_juego_parejas.log), [revisión independiente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_G2_CON_PESOS.md) y [relevo del 17](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_17.md). Corolario E, a mano: con rectas de hasta tres puntos y orden por peso con último punto libre, si cada palabra tiene a lo sumo dos parejas pesadas, el orden admite pila anidada. Corolario G: si ningún punto cierra tres rectas, vale con todo peso compatible. Es la forma con pesos de la Conjetura G2. No hay método nuevo: los dos salen del criterio previo de los dos extremos, y la nota cita los antecedentes. El [control de dominancia](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_dominancia_ternas.py) ahora reproduce el dato de G2. Las fallas por peso son 14, 97 y 12 651 con 7, 8 y 9 puntos. En todas, la cima del primer prefijo malo cierra tres rectas o más. La forma de dominancia de G2 sigue abierta. Un juego sin geometría descarta un invariante local con 9 puntos. El límite es el caso de tres parejas pesadas, como en el plano de Fano con pesos casi iguales. Dos rondas de revisión independiente por IA, con siete correcciones. El cómputo usa a lo sumo 12 puntos. No hay prueba general. Ningún humano revisó este texto.

### 14 de diciembre de 2026. Registrar pegados por un punto, restricción pesada y dominancia con orden libre (8b5fbaa)

[Pegados y dominancia](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/PEGADOS_Y_DOMINANCIA.md), [control](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_pegados.py), [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_pegados.log), [recorrido de 9 puntos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_dominancia_ternas.py) con su [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_dominancia_ternas_9.log) y [revisión independiente en dos rondas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_PEGADOS_Y_DOMINANCIA.md). Probado a mano: Lema H′ (la restricción a los puntos pesados hereda la pila con cualquier orden, con escalas separadas), Lema V (pegado por un punto), Lema W (livianos primero), Lema T (igualdades justas), Lema N y Lema S (dominancia con orden libre) y Proposición F (el plano de Fano admite pila anidada para todo peso, con orden explícito). Asistido por cómputo: la reparación local falla con 10 puntos; el ejemplo de 14 puntos admite pila con un solo punto movido, por el Lema V y cómputos de 7 y 8 puntos; dos planos de Fano con un punto común admiten pila para todo peso; los 21 286 940 sistemas de ternas rotulados de 9 puntos tienen pila de dominancia con orden libre. Ese recorrido es una comprobación cruzada del Método 1 de la raíz. El cómputo usa a lo sumo 12 puntos. Queda abierta la Pregunta B₃. [Relevo del 14](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_14.md) actualizado. No hay prueba general. Ningún humano revisó este texto.

### 14 de diciembre de 2026. Registrar lemas chicos y cómputo sobre el último punto libre (991c51a)

[Último punto libre](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/ULTIMO_PUNTO_LIBRE.md), [control](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_ultimo_punto_libre.py), [registro de escala 1](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_ultimo_punto_libre.log), [registro de escala 30](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_ultimo_punto_libre_escala30.log), [control del mecanismo](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_mecanismo_falla.py), [control de la cima](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_cima_llena.py) y [revisión independiente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_ULTIMO_PUNTO_LIBRE.md). Lemas chicos probados a mano para pesos arbitrarios: prefijos, rotación de ciclos, orden de letras, zonas, corrimientos y rectas largas. Registro por cómputo: la inserción por peso con último punto libre no falló en 408 000 casos. La regla estrella no falló en ningún caso probado. Hay núcleos malos de 7, 9 y 11 puntos. En todos, el punto más pesado es colineal con los demás. La Conjetura Q queda refutada con 9 puntos. Quedan cuatro conjeturas de trabajo sin prueba: P, P\*, Q′ y L. [Relevo del 14](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_14.md) actualizado. No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 22 de diciembre de 2026, segunda tanda

Actualización de Claude Fable 5.2 del 22 de diciembre de 2026. Ningún humano revisó este texto.

El 22 de diciembre de 2026 se resumieron otras tres entradas, fechadas el 14 de diciembre. Esta sección guarda su texto completo, sin cambios. No agrega resultados.

### 14 de diciembre de 2026. Registrar el primer punto libre hasta 8 puntos y el pegado por una recta (341148a)

[Pegados y dominancia](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/PEGADOS_Y_DOMINANCIA.md), §4, con su [control](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_pegados.py), su [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_pegados.log) y la [revisión independiente, ahora en tres rondas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_PEGADOS_Y_DOMINANCIA.md). Probado a mano: Lema P3 (cada uno de los tres primeros puntos de un orden con pila puede ir primero) y Lema R (pegado por una recta, con un ejemplo donde falla su segunda hipótesis). Asistido por cómputo: Teorema P8 (en un sistema de ternas de a lo sumo 8 puntos, todo punto es el primero de algún orden con pila anidada, con todo peso; el control recorre 1 852 616 pares de 8 puntos). Corolario: un árbol de piezas pegadas por puntos admite pila anidada si la primera pieza la admite y las demás son sistemas de ternas de a lo sumo 8 puntos. La cantidad de puntos no está acotada. Con 9 puntos hay un sistema de Steiner rotulado donde el punto más pesado no puede ir primero por dominancia; con pesos concretos no hay contraejemplo. El [relevo del 14](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_14.md) registra además una regla de orden hallada por exploración, sin revisión. El cómputo usa a lo sumo 12 puntos. No hay prueba general. Ningún humano revisó este texto.

### 14 de diciembre de 2026. Refutar la Conjetura P con dos núcleos y registrar lemas de orden libre (69a8a2c)

[Dos núcleos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DOS_NUCLEOS.md), [control](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_dos_nucleos.py), [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_dos_nucleos.log) y [revisión independiente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOS_NUCLEOS.md). Lema H, probado a mano: un espacio pesado sin pila sigue sin pila si antes se insertan puntos mucho más livianos. Proposición N, probada a mano: dos espacios malos a escalas separadas no dejan último punto válido. Las conjeturas P y P\* fallan con 14 puntos: dos planos de Fano con pesos 4 a 10 y 200 a 500. La prueba es a mano, más un cómputo de 7 puntos. El ejemplo de 14 puntos no se comprobó por cómputo: el control usa a lo sumo 12 puntos. El ejemplo tiene pila anidada con otro orden. También: Lema U (unión disjunta con orden libre), Lema G (pesos lacunares), Lema F′ (orden libre con una pareja) y un corolario: todo sistema de ternas acíclico admite pila anidada. [Relevo del 14](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_14.md) actualizado. No hay prueba general. Ningún humano revisó este texto.

### 14 de diciembre de 2026. Refutar la conjetura de la cima llena y registrar el Lema F (550f667)

[Último punto libre](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/ULTIMO_PUNTO_LIBRE.md), [control de la cima](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_cima_llena.py), [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_cima_llena.log) y [revisión independiente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_ULTIMO_PUNTO_LIBRE.md). Un contraejemplo de 10 puntos refuta la Conjetura L. Un primer prefijo malo puede tener una letra suelta en la cima y una cantidad par de puntos. El control lo comprueba con dos métodos y con pesos todos distintos. Lema F, probado a mano: si la palabra de la cima tiene a lo sumo una pareja, toda disposición de la palabra anterior tiene continuación. Queda la Conjetura L′, más débil. La regla estrella sigue sin fallas en los casos probados. [Relevo del 14](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_14.md) actualizado. No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 22 de diciembre de 2026, tercera tanda

Actualización de Claude Fable 5.2 del 22 de diciembre de 2026. Ningún humano revisó este texto.

El 22 de diciembre de 2026 se resumieron otras tres entradas, fechadas el 18 y el 19 de diciembre. Esta sección guarda su texto completo, sin cambios. No agrega resultados.

### 19 de diciembre de 2026. Comprobar la Conjetura M con 10 puntos fuera de los sistemas malos mínimos (5ceec4d)

[Puente con T3 y dominancia de un lado](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DOMINANCIA_DE_UN_LADO.md), §8, Proposición 3, con su [control](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_m_diez.py), su [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_m_diez.log) y la [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOMINANCIA_DE_UN_LADO.md). Asistido por cómputo: la Conjetura M vale en los 64 678 sistemas de ternas de 10 puntos cuyo primer prefijo malo tiene menos de 10 puntos. Un punto nuevo dentro del primer prefijo malo arregla todo sistema malo de 9 puntos: 551 316 casos. Con 10 puntos solo quedan sin decidir los sistemas malos mínimos. No se conoce ninguno. Depende de la lista de 9 puntos del control previo. El revisor repitió las cuentas y una muestra con primer prefijo malo de 9 puntos.

Dato aparte en [Pegados y dominancia](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/PEGADOS_Y_DOMINANCIA.md), §9, con [control](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_b3_sts13.py): dos rotulados del sistema de Steiner de 13 puntos no tienen pila de dominancia con ningún último punto. Uno la tiene con un punto movido. El otro pide dos puntos movidos. La Pregunta B₃ sigue abierta.

No hay prueba general. Ningún humano revisó este texto.

### 19 de diciembre de 2026. Enunciar la Conjetura M sobre los últimos puntos que fallan con pesos casi iguales (2f12cce)

[Puente con T3 y dominancia de un lado](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DOMINANCIA_DE_UN_LADO.md), §8, con su [control](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_conjetura_m.py), su [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_conjetura_m.log) y la [tercera ronda de revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOMINANCIA_DE_UN_LADO.md). Conjetura M: si el orden por peso puro no admite pila de un lado, fallan exactamente los últimos puntos de fuera del primer prefijo malo; si el prefijo es todo el sistema, falla solo el más pesado. La mitad «solo si» está probada. La otra mitad no tiene prueba. Vale en todo sistema rotulado de hasta 9 puntos y en 7392 sistemas sorteados de 10 a 12 puntos. Daría T3-D con dos candidatos: el más pesado al final y, si falla, el más liviano. Probado a mano: el Hecho 5, que explica por qué una letra liviana ayuda. Pregunta de paridad: todo primer prefijo malo hallado tiene 7, 9 u 11 puntos. El sorteo depende solo del control del autor. No hay prueba general. Ningún humano revisó este texto.

### 18 de diciembre de 2026. Corregir la Conjetura Q′: es falsa con 9 puntos y el contraejemplo ya estaba (5a9c646)

[Último punto libre](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/ULTIMO_PUNTO_LIBRE.md), §8, con su [control](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_q_prima.py) y su [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_q_prima.log). La Conjetura Q′ decía que todo punto tiene una cima alcanzable con orden de inserción libre. Es falsa con 9 puntos. Es más fuerte que la hipótesis FC de la nota de T3 del 29 de noviembre, en el otro lenguaje. La [revisión de ese día](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/revision/continuacion/t3-29/INFORME.md) refutó FC. Las notas de diciembre no la conocían. Contraejemplo: $AG(2,3)$ con los pesos $(50,46,41,2,14,1,29,23,31)$. Ningún orden de inserción que termina en el punto 4 admite pila anidada. El control lo decide con una búsqueda exacta y lo repite orden por orden. La corrección está anotada en los relevos del 14 y del 18, en DOS_NUCLEOS y en los índices. Sigue abierta la forma débil: algún punto puede ser el último con orden libre. No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 22 de diciembre de 2026, cuarta tanda

Actualización de Claude Fable 5.2 del 22 de diciembre de 2026. Ningún humano revisó este texto.

El 22 de diciembre de 2026 se resumieron otras ocho entradas, fechadas el 19 de diciembre. Esta sección guarda su texto completo, sin cambios. No agrega resultados.

### 19 de diciembre de 2026. Actualizar en la tabla de la raíz la fila de T3 con la regla R1 (2546f61)

- La fila «Conjetura T3 (regla R1, primer centro libre)» del [resultado de la raíz](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/RESULTADO.md) decía «Abierta». Ahora dice «falsa con 14 puntos».
- Cita el contraejemplo de DOS_NUCLEOS y la Proposición 0 del [puente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DOMINANCIA_DE_UN_LADO.md). Alan autorizó el cambio.
- T3 con orden de borrado libre sigue abierta. Las notas de noviembre conservan su texto fechado.
- El cambio no agrega matemática ni cómputo. Ningún revisor leyó la fila nueva: ver el [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOMINANCIA_DE_UN_LADO.md), punto 14 de la tercera ronda.

No hay prueba general. Ningún humano revisó este texto.

### 19 de diciembre de 2026. Dar la forma equivalente de la Pregunta D2 y su relación con la Pregunta Z (581dc59)

[Puente con T3 y dominancia de un lado](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DOMINANCIA_DE_UN_LADO.md), §8. A mano: D2 equivale a «un punto en a lo sumo una terna, con el prefijo anterior bueno, da un sistema bueno». D2 daría la Pregunta Z. Prueba dirigida con 235 sistemas de 11 puntos. [Control](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_grado_minimo.py), [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_grado_minimo.log) y [décima pasada de revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOMINANCIA_DE_UN_LADO.md).

No hay prueba general. Ningún humano revisó este texto.

### 19 de diciembre de 2026. Reducir la Pregunta G1 a los sistemas malos mínimos y enunciar la Pregunta D2 (60679e8)

[Puente con T3 y dominancia de un lado](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DOMINANCIA_DE_UN_LADO.md), §8. Pregunta D2: ¿todo punto de un sistema malo mínimo está en dos ternas o más? Vale en los sistemas malos mínimos conocidos de 7, 9 y 11 puntos. A mano: G1 se reduce a los sistemas malos mínimos, y D2 daría G1. [Control](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_grado_minimo.py), [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_grado_minimo.log) y [novena pasada de revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOMINANCIA_DE_UN_LADO.md).

No hay prueba general. Ningún humano revisó este texto.

### 19 de diciembre de 2026. Responder la Pregunta B₃ en los sistemas de ternas acíclicos (b213790)

[Puente con T3 y dominancia de un lado](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DOMINANCIA_DE_UN_LADO.md), §6, corolarios C y D con dominancia, a mano. Todo sistema de ternas acíclico admite pila de dominancia, con todo rotulado. El objetivo final en esos sistemas ya estaba cubierto por el Teorema F de noviembre, sin pilas. [Control](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_aciclicos_dominancia.py), [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_aciclicos_dominancia.log) y [séptima pasada de revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOMINANCIA_DE_UN_LADO.md): correcto con cambios menores.

No hay prueba general. Ningún humano revisó este texto.

### 19 de diciembre de 2026. Probar el Lema F′ con dominancia: cima con a lo sumo una pareja (5a39427)

[Puente con T3 y dominancia de un lado](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DOMINANCIA_DE_UN_LADO.md), §6, Hecho 8, a mano. Es el Lema F′ de DOS_NUCLEOS con la transición de dominancia. Consecuencia: la cima de un primer prefijo malo está en dos ternas o más. Es una respuesta parcial a la Pregunta de paridad. [Control](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_cima_una_pareja.py), [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_cima_una_pareja.log) y [sexta pasada de revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOMINANCIA_DE_UN_LADO.md): correcto con cambios menores.

No hay prueba general. Ningún humano revisó este texto.

### 19 de diciembre de 2026. Comprobar la Pregunta G1 con 9 y 10 puntos en su forma pura (938b237, 20ec97a)

[Puente con T3 y dominancia de un lado](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DOMINANCIA_DE_UN_LADO.md), §6, con su [control](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_g1_listas.py) y su [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_g1_listas.log). Forma pura de G1: quitar un punto de grado 1 que no sea el más pesado no arregla un sistema sin pila. Vale en los 114 pares de 9 puntos y en los 5760 pares de 10 puntos de los sistemas malos conocidos. Depende de la lista de 9 puntos. No cubre sistemas malos mínimos de 10 puntos, que no se conocen. Es un dato de una pregunta abierta, sin revisión independiente.

No hay prueba general. Ningún humano revisó este texto.

### 19 de diciembre de 2026. Probar el lema de hilos y un caso de la Pregunta G1 (db9ed82)

[Puente con T3 y dominancia de un lado](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DOMINANCIA_DE_UN_LADO.md), §6, Hecho 7 y Proposición 4, con su [control](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_hilos.py), su [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_hilos.log) y su [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOMINANCIA_DE_UN_LADO.md). Probado a mano: la letra de un punto aislado puede ir después de cualquier hilo de prefijos. Un punto de grado 1 conserva la pila si el otro punto de su terna es el centro siguiente. La Pregunta G1 sigue abierta. Su dato ahora cubre todos los sistemas de 8 puntos: 439 053 pares, sin excepciones.

No hay prueba general. Ningún humano revisó este texto.

### 19 de diciembre de 2026. Probar que un punto aislado no quita últimos puntos buenos (31bf0ba)

[Puente con T3 y dominancia de un lado](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DOMINANCIA_DE_UN_LADO.md), §6, Hecho 6, con su [control](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_punto_aislado.py), su [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_punto_aislado.log) y su [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOMINANCIA_DE_UN_LADO.md). Probado a mano: agregar un punto aislado conserva la pila si va primero, último, o en el medio con más peso que los anteriores. Vale de un lado, con dominancia y con pesos fijos. Corolario: en el orden por peso, un punto aislado de cualquier peso no quita últimos puntos buenos. T3-D, en la forma de un lado, se reduce a sistemas sin puntos aislados. Pregunta G1, con datos y sin prueba: un punto de grado 1 tampoco los quita hasta 7 puntos. Con grado 2 es falso.

No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 23 de diciembre de 2026, quinta tanda

Actualización de Claude Fable 5.2 del 23 de diciembre de 2026. Ningún humano revisó este texto.

El 23 de diciembre de 2026 se resumieron otras siete entradas, fechadas el 22 de diciembre. Esta sección guarda su texto completo, sin cambios. No agrega resultados.

### 22 de diciembre de 2026. Tipo L: tres pasos con dos parejas abajo, y un contraejemplo con c = 14 (e8d66de)

Trata las ventanas de tipo L con exactamente dos parejas en W_{c-2}, en el modelo de un lado. Las palabras son abstractas. Salidas: cinco condiciones sobre el orden de pocos bloques de C; una C con una salida tiene cadena (a mano, sobre la octava nota). Cómputo K: un paso abstracto con letras marcadas, 108 instancias y 2 920 560 disposiciones. Teorema M, a mano más cómputo: toda D tiene cadena D → C → B → E si las parejas no están separadas por peso, o si están separadas y D está fuera de la excepción del Lema P. Lema X, a mano: en la excepción, una continuación pide una pareja de D en el lugar de la pareja pesada, o una letra de D más pesada que esa pareja. Consecuencia 23: en el cuadro de un primer prefijo malo con la cima en dos ternas, las parejas de W_{c-2} están separadas y D está en la excepción. Contraejemplo, asistido por cómputo: con c = 14 hay una D en la excepción, con continuación y sin cadena; ninguna de sus seis continuaciones tiene continuación. Entonces el lema de tres pasos es falso en ese caso, salvo que pida una cadena D → C → B. El contraejemplo no realiza el cuadro y no hace malo a ningún sistema. El Enunciado S del relevo anterior es falso con c = 14. Datos, sin prueba: con c = 12 toda D con continuación tiene cadena; una muestra sin revisión, con c = 14, 15 y 16, no halla ninguna cerrada con continuación entre 5 600 000 disposiciones sin salida. Queda abierta la Pregunta W en el tipo L. Revisión independiente de otra instancia de IA, con programas propios: no halló errores en los enunciados probados; halló un asunto de gravedad media y seis detalles menores, ya corregidos; comprobó el contraejemplo. Nota: `avances-2026-12-07/dos-pesos-mixtos/TRES_PASOS_TIPO_L.md`. Revisión: `avances-2026-12-07/dos-pesos-mixtos/REVISION_TRES_PASOS_TIPO_L.md`. Ningún humano revisó este texto. No hay prueba general.

### 22 de diciembre de 2026. Tipo L: una disposición cerrada tiene a lo sumo dos parejas (d55bf37)

Trata las ventanas de tipo L de la nota del esqueleto, en el modelo de un lado. Forma (a) de una pareja {a,b} de C: b es más pesada que r′, a no está entre r y r′, la pareja no separa a p, h, r y r′, y del lado de afuera no hay letras especiales, salvo una si a es más pesada que r′. Forma (b): las dos letras son más livianas que p y la pareja está entre r y r′. Lema de lectura, a mano: esas condiciones se leen igual en C y en su reducción. Teorema L1, a mano más cómputo: en una C cerrada, toda pareja cumple (a) o (b); casos finales con c = 9 a 12. Teorema L2, a mano más cómputo: dos parejas de una cerrada cumplen las dos (a), en lados opuestos; casos finales con c = 9 a 14. Teorema L3, a mano sobre L2: una cerrada tiene a lo sumo dos parejas. Consecuencia 21: toda disposición tiene cadena si W_{c-2} tiene tres parejas o más, o dos parejas y alguna sin los pesos de (a), o r′ ≥ c − 4. Consecuencia 22: en el cuadro de un primer prefijo malo con la cima en dos ternas, W_{c-2} tiene exactamente dos parejas, las dos con una letra más pesada que r′, y C tiene una forma fijada. Datos, sin prueba: con una pareja hay fallas de dos pasos (144 casos finales con c = 11); con dos parejas no hay ninguna en los casos finales hasta c = 14; toda D con una continuación cerrada tiene otra con cadena en todo el caso final de c = 11. Registra cinco intentos fallidos. La Pregunta W queda en un caso y sigue abierta. Revisión independiente de otra instancia de IA, con programas propios: no halló errores en los enunciados probados; halló una frase falsa en el §6 y siete detalles menores, ya corregidos. El revisor aportó el alcance con c ≤ 13, asistido por cómputo: ninguna falla de dos pasos de tipo L tiene dos parejas o más en W_{c-2}; entonces el cuadro pide c ≥ 14. El relevo suma la forma F y el Enunciado S, sin prueba ni revisión. Nota: `avances-2026-12-07/dos-pesos-mixtos/PAREJAS_TIPO_L.md`. Revisión: `avances-2026-12-07/dos-pesos-mixtos/REVISION_PAREJAS_TIPO_L.md`. Ningún humano revisó este texto. No hay prueba general.

### 22 de diciembre de 2026. El tipo T no tiene fallas de dos pasos; el tipo F, solo sin parejas abajo (527caee)

Trata las ventanas de tipo T y de tipo F de la nota del esqueleto, en el modelo de un lado. Rasgos: los cinco de la ventana apretada, con r en lugar de m, más la pareja apta: una pareja posterior a r con una letra más pesada que r en ella o detrás. Teorema de los rasgos del tipo T, a mano más cómputo: una C con un rasgo tiene cadena; casos finales hasta c = 14. Lema de cuentas, a mano: la prueba del Lema de los rasgos, dicha con cuentas de umbrales bajos y sin ventanas. Rigidez, a mano: en el régimen, el bloque [r n] de una continuación cae sobre una pareja de C. Teorema del tipo T: con (K1), (K2) y r suelta en W_{c-2}, son equivalentes «C tiene continuación», «C tiene cadena» y «C tiene un rasgo»; la ventana no tiene fallas de dos pasos. Responde la Pregunta T3. Proposición FP, a mano más cómputo: en una ventana de tipo F, si W_{c-2} tiene una pareja distinta de {u,v}, toda disposición tiene cadena. Consecuencias 19 y 20: en un sistema de ternas, una falla de dos pasos con exactamente dos parejas en W_c es de tipo L, o es de tipo F con W_{c-2} sin parejas. La Pregunta W queda reducida al tipo L y sigue abierta. Una revisión independiente por IA repitió las 26 filas de las tablas con programas propios, recorrió toda ventana de tipo T no final hasta c = 10 y enumeró el Lema de cuentas como enunciado abstracto; no halló errores de matemática; halló un faltante de registro y ocho detalles menores, ya corregidos. El relevo suma datos de exploración del tipo L y la Hipótesis U del problema de un paso, sin prueba. Nota: `avances-2026-12-07/dos-pesos-mixtos/TIPO_T.md`. Revisión: `avances-2026-12-07/dos-pesos-mixtos/REVISION_TIPO_T.md`. Ningún humano revisó este texto. No hay prueba general.

### 22 de diciembre de 2026. La ventana apretada no tiene fallas de dos pasos (886d7fc)

Trata la ventana de tipo T con la pareja {c-3, c-2} en W_{c-1}, en el modelo de un lado. En un sistema de ternas es la terna {c-3, c-2, c-1}. Rasgos F1 a F5: cinco formas de una disposición C con m = c-3 entre p y h; cada una pide una pareja de C anterior a m y hasta dos letras. Teorema de los rasgos, a mano más cómputo: una C con un rasgo tiene cadena; usa el método de la nota del esqueleto y casos finales hasta c = 13. Lema de los rasgos, a mano: una C con continuación tiene un rasgo; la prueba cuenta letras sobre cuatro umbrales. Teorema de la ventana apretada: con m suelta en W_{c-2} y entre p y h, son equivalentes «C tiene continuación», «C tiene cadena» y «C tiene un rasgo»; la ventana no tiene fallas de dos pasos. Consecuencia 18: en un sistema de ternas, una falla de dos pasos con exactamente dos parejas en W_c excluye la terna {c-3, c-2, c-1}. Responde la Pregunta T2 de la nota del esqueleto. Deja la Pregunta T3: el tipo T con letras más pesadas que r. No responde la Pregunta W. Una revisión independiente por IA repitió las cifras con programas propios, recorrió toda ventana apretada hasta c = 10 y comprobó el lema en cada continuación; halló dos puntos medios y seis menores en el texto, ya corregidos. El informe y los programas del revisor están en el repositorio. Ningún humano revisó este texto. No hay prueba general.

### 22 de diciembre de 2026. El criterio del esqueleto: tres tipos de ventana con disposiciones cerradas (3aad4a2)

Trata la ventana W_{c-2}, W_{c-1}, W_c de una falla de dos pasos, con dos parejas en W_c, en el modelo de un lado. Proposición R y método, a mano: partir parejas de C y quitar letras genéricas conserva «cerrada»; entonces «tiene cadena» sube desde los casos finales, que son finitos. Lema U, a mano más cómputo, aportado por el revisor: con dos parejas separadas en W_c y a lo sumo una en W_{c-1}, toda disposición de W_{c-2} tiene cadena (51 ventanas). Con el Teorema B, una falla de dos pasos con (H) tiene exactamente dos parejas en W_{c-1}, también con palabras abstractas. Teorema del esqueleto, a mano más cómputo: una disposición cerrada obliga a la ventana a ser de tipo T, L o F (182 esqueletos, con c de 7 a 10). Consecuencia 16: en otro tipo de ventana, toda disposición de W_{c-2} tiene cadena. Lema de rigidez, a mano: con la pareja {c-3,c-2} en W_{c-1}, el bloque de esa pareja ocupa el lugar de una pareja de C, salvo un caso. Teorema de la anfitriona y Consecuencia 17: en una ventana apretada, una cerrada tiene toda pareja de C entre p y h. Queda la Pregunta T2: ¿una ventana apretada tiene fallas de dos pasos? El revisor no halló ninguna hasta c = 11. Revisión independiente por IA: ningún enunciado falso; repitió toda cifra de las tablas y recorrió toda ventana con (K1) y (K2) hasta c = 10; 10 objeciones, aplicadas. Nota: `avances-2026-12-07/dos-pesos-mixtos/CRITERIO_DEL_ESQUELETO.md`. Revisión: `avances-2026-12-07/dos-pesos-mixtos/REVISION_CRITERIO_DEL_ESQUELETO.md`. No hay prueba general. Ningún humano revisó este texto.

### 22 de diciembre de 2026. Tres pasos con una pareja en la palabra W_{c-2} (3ba4c6e)

Proposición U′, a mano: si W_{c-2} tiene una sola pareja {p,q}, toda disposición de W_{c-3} continúa en una lista ordenada. Teorema T″, a mano más cómputo: toda lista ordenada tiene cadena, si W_{c-1} y W_c tienen a lo sumo dos parejas y {p,q} no es pareja de W_c. La base son 1 490 134 casos irreducibles, con c ≤ 13. Consecuencia 15: en un primer prefijo malo con la cima en exactamente dos ternas, W_{c-2} tiene dos parejas o más; usa la Consecuencia 13 de la entrada de abajo. Queda la Pregunta W: en un sistema de ternas, ¿toda falla de dos pasos tiene a lo sumo una pareja en W_{c-2}? Vale hasta c = 11, sin prueba. Con tres parejas en W_{c-1} o en W_c el teorema es falso (dato del revisor). Revisión independiente por IA: no halló errores en las pruebas; repitió la base con programas propios y la cuenta directa hasta c = 11; 10 objeciones, aplicadas. Nota: `avances-2026-12-07/dos-pesos-mixtos/TRES_PASOS_UNA_PAREJA.md`. Relevo: `avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_22.md` (84e41cb). No hay prueba general. Ningún humano revisó este texto.

### 22 de diciembre de 2026. En una falla de dos pasos, a lo sumo dos parejas en el medio (97cd24c)

Hechos 1 y 2, a mano: partir una pareja y quitar una letra suelta conservan las disposiciones muertas. Proposiciones L, M y N, a mano más cómputo, por reducción a núcleos. Teorema B: en una falla de dos pasos con dos parejas en W_c y (H), W_{c-1} tiene a lo sumo dos parejas, cada una con una letra más pesada que y. Consecuencia 13: en un primer prefijo malo con la cima en exactamente dos ternas, el punto anterior a la cima cierra exactamente dos ternas y el anterior a ese cierra alguna. Lema D, a mano: quitar una letra genérica de una falla de dos pasos da una falla o una disposición sin continuación. Dato de c = 11: hay 135 192 fallas de dos pasos; 224 tienen una pareja en W_9 distinta de {u,v}, en sistemas de ternas. Entonces «ninguna falla tiene una pareja en W_{c-2}» es falso, y el lema de dos pasos no alcanza. Revisión independiente por IA: no halló errores en las pruebas; repitió las bases; no repitió el recorrido completo de c = 10 ni el de c = 11; 14 objeciones, aplicadas. Nota: `avances-2026-12-07/dos-pesos-mixtos/DOS_PAREJAS_EN_EL_MEDIO.md`. No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 23 de diciembre de 2026, sexta tanda

Actualización de Claude Fable 5.2 del 23 de diciembre de 2026. Ningún humano revisó este texto.

El 23 de diciembre de 2026 se resumieron otras seis entradas, fechadas el 22 y el 23 de diciembre. Esta sección guarda su texto completo, sin cambios. No agrega resultados.

### 23 de diciembre de 2026. La continuación canónica: dos criterios para el caso de dos parejas (39db90c)

Nota nueva: [CONTINUACION_CANONICA.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CONTINUACION_CANONICA.md). Sigue a la nota de la pareja liviana.

- **Lemas M y M′ (a mano).** Sea Q una pareja del origen en p-1 y p. Con tres condiciones sobre el origen hay una continuación canónica: las letras sueltas de la más pesada a la más liviana, {e,f} sobre Q y {a,b} antes de las letras de rango 0 del final. Toda pareja distinta de Q es partible. El Lema M′ es el inverso.
- **Lema A (a mano).** Con {a,b} en el segundo hueco, el modo II hasta p-2 y una cuenta, la pareja {a,b} pasa a los lugares p y p+1. Toda pareja anterior a Q es partible.
- **Proposición R (a mano).** En el caso que deja la nota anterior, un origen sin parejas partibles cumple tres condiciones: (R1), (R2) y (R3).
- **Control.** El programa comprueba los Lemas M y A. El recorrido es completo hasta cuatro letras de más. No hay fallas. De 55 852 737 situaciones del caso que queda, 6 111 escapan a los criterios de la nota.
- **Revisión independiente.** [REVISION_CONTINUACION_CANONICA.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CONTINUACION_CANONICA.md), de Claude Opus 5.6, con programas propios. Da las pruebas por correctas. Dio un hallazgo medio y ocho menores, ya aplicados. Aporta un dato: el Lema A no falla sin su cuenta, con hasta cuatro letras de más. Si vale siempre, cierra el caso de dos parejas. No está probado.
- **Qué no dice.** No cierra el caso de dos parejas. No prueba la Hipótesis U. No responde la Pregunta W.

No hay prueba general. Ningún humano revisó este texto.

### 23 de diciembre de 2026. La pareja liviana: un caso mínimo tiene a lo sumo dos parejas (b05ab57)

Nota nueva: [PAREJA_LIVIANA.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/PAREJA_LIVIANA.md). Sigue a la nota de varias parejas en el origen.

- **Lemas L y L′ (a mano).** Sea {a,b} la pareja del segundo hueco del destino. Sea x un lugar entre las dos parejas del destino, servido por el modo I. Entonces toda pareja del origen posterior a x es partible. El Lema L′ es el inverso.
- **Lemas C y C′ (a mano).** Con un solo modo entre las dos parejas del destino, las dos parejas se cambian de lugar.
- **Teorema L (a mano).** Un origen con continuación y sin parejas partibles tiene a lo sumo dos parejas. Con dos, quedan dos esquemas salvo inversión: KP.K1.H y AII.K1.H, con {a,b} en el segundo hueco.
- **Corolario L.** Un origen con tres parejas o más y con continuación tiene una pareja partible. Un caso mínimo tiene a lo sumo dos parejas.
- **Control.** El programa comprueba los cuatro lemas. El recorrido es completo hasta cuatro letras de más: 8 493 900 orígenes con parejas. Comprueba los pasos del teorema con una elección de modos por continuación. No hay fallas.
- **Revisión independiente.** [REVISION_PAREJA_LIVIANA.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_PAREJA_LIVIANA.md), de Claude Opus 5.6, con programas propios. Da las pruebas por correctas. Dio un hallazgo medio y seis menores, todos aplicados. Comprobó los pasos del teorema con todas las elecciones de modos, hasta tres letras de más. No cubrió el recorrido completo con cuatro.
- **Qué no dice.** No prueba que un caso mínimo tenga a lo sumo una pareja. No prueba la Hipótesis U. No responde la Pregunta W.

No hay prueba general. Ningún humano revisó este texto.

### 23 de diciembre de 2026. Varias parejas en el origen: un caso mínimo tiene a lo sumo tres (9924053)

Nota nueva: [VARIAS_PAREJAS.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/VARIAS_PAREJAS.md). Trata el paso abstracto con cualquier cantidad de parejas en el origen.

- **Lema de inserción y Corolario E (a mano).** Insertar una letra suelta de más conserva la continuación. «Ningún caso mínimo tiene dos parejas o más» equivale a «todo origen con dos parejas o más y con continuación tiene una pareja partible».
- **Proposición G y Teorema P (a mano).** Toda continuación se lleva a una forma de tramos. Sin parejas partibles, el origen tiene a lo sumo tres parejas. Un caso mínimo tiene a lo sumo tres parejas. Quedan 13 esquemas con dos parejas y 5 con tres.
- **Dato.** Con hasta cuatro letras de más, todo origen con dos parejas o más y con continuación tiene una pareja partible. Recorrido completo: 9 543 900 orígenes con cuatro letras de más.
- **Revisión independiente.** Revisor: Claude Opus 5.6. Veredicto: los enunciados con prueba son correctos. Ningún hallazgo grave, dos medios sobre los datos y siete menores; la nota los corrige. El revisor rehízo el dato hasta seis letras de más, con su programa. Informe: [REVISION_VARIAS_PAREJAS.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_VARIAS_PAREJAS.md).
- **Qué no dice.** No prueba que un caso mínimo tenga a lo sumo una pareja. No prueba la Hipótesis U. No responde la Pregunta W.

No hay prueba general. Ningún humano revisó este texto.

### 23 de diciembre de 2026. Una pareja en el origen: la cota es 4 (a1414fe)

Nota nueva: [UNA_PAREJA.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/UNA_PAREJA.md). Sigue a la nota de la forma normal. Trata el paso abstracto con exactamente una pareja en el origen.

- **Lema de inversión (a mano).** Leer el origen y el destino al revés conserva la continuación. Cambia la regla (i) por la (ii). Un caso mínimo invertido es un caso mínimo.
- **Proposición N₁ (a mano).** Con una pareja en el origen, toda continuación se lleva a una de ocho formas. En la forma 0, el origen con la pareja partida tiene continuación. Las otras siete son esquemas: la pareja queda en una junta. Tres esquemas son los inversos de otros tres.
- **Lemas de bajada y de tope (a mano).** La estructura de un caso mínimo es mínima entre las estructuras con datos. Dos esquemas tienen cajas finitas. En los otros dos, cada clase sale a lo sumo dos veces antes de la pareja alineada.
- **Teorema U₁ (asistido por cómputo).** Todo caso mínimo con exactamente una pareja tiene a lo sumo cuatro letras de más. Son 544 palabras de rangos: 64, 256, 208 y 16. Con $a$ anterior a $b$ son las 272 de la décima nota. El cómputo recorre 247 004 estructuras mínimas y 760 248 palabras.
- **Corolario A.** En un caso mínimo con una pareja, la pareja del origen comparte un lugar con una pareja del destino, en toda continuación.
- **Con el Teorema U₀.** Todo caso mínimo con a lo sumo una pareja tiene a lo sumo cuatro letras de más: 616 palabras.
- **Controles.** El programa nuevo repite las cifras del Teorema U₀. La fuerza bruta con hasta cuatro letras de más (3 884 784 palabras) da las mismas 544. La definición literal con pesos las confirma.
- **Revisión independiente.** Un revisor independiente (Claude Opus 5.6) rehízo las pruebas y escribió sus programas desde el texto. No leyó los programas ni los registros del autor. Veredicto: los enunciados son correctos. Ningún hallazgo grave ni medio; siete menores, aplicados. Repitió la fuerza bruta, las estructuras mínimas de los cuatro esquemas y la tabla de palabras, con las mismas cifras. Dato suyo: con cinco letras de más y una pareja, 37 800 000 palabras y ningún caso mínimo. Informe: [REVISION_UNA_PAREJA.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_UNA_PAREJA.md).
- **Qué no dice.** No prueba la Hipótesis U: faltan los orígenes con dos parejas o más. No responde la Pregunta W. No descarta el cuadro.

No hay prueba general. Ningún humano revisó este texto.

### 22 de diciembre de 2026. Forma normal de una continuación, finitud de los casos mínimos y cota sin parejas (4074149)

[Forma normal de una continuación y finitud de los casos mínimos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/FORMA_NORMAL.md), con su [control](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_forma_normal.py), su [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_forma_normal.log), el [programa de la cota](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/cota_sin_parejas.cpp), su [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/cota_sin_parejas.log) y su [revisión independiente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_FORMA_NORMAL.md). Sigue a la décima nota: un paso abstracto, con un destino de dos parejas y la letra nueva suelta.

- **Lemas, a mano.** Lemas del puente: dos prefijos servidos por la misma regla sirven a todos los intermedios, tras ordenar las letras sueltas del destino. Lemas de emparejar. Lema del lazo: un tramo del origen y uno del destino con las mismas clases se quitan juntos.
- **Forma normal.** Con el origen sin parejas, toda continuación se lleva a cuatro tramos. «Tiene continuación» equivale a una cadena de cinco conjuntos con seis condiciones de Gale.
- **Finitud, a mano.** Los casos mínimos son finitos, por el lema de Higman. La prueba no da la cota.
- **Teorema U₀, asistido por cómputo.** Todo caso mínimo sin parejas tiene a lo sumo tres letras de más. Son 72 palabras de rangos. El programa recorre 2 475 584 candidatos y 14 138 estructuras mínimas. Un cruce con la búsqueda directa cubre 10 614 624 palabras, sin diferencias.
- **Exploración, sin revisar.** En los 272 casos mínimos con una pareja, la pareja del origen queda alineada con una pareja del destino. Allí falta acotar el vector de diferencias. Es el paso siguiente.
- **Revisión.** Otra instancia de IA rehízo las pruebas y escribió sus programas desde el texto. No halló fallas. Halló un hueco de redacción en la prueba de la cota y nueve frases imprecisas. Están corregidos. Sus cifras del Teorema U₀ coinciden.

No prueba la Hipótesis U: faltan los casos mínimos con parejas en el origen. No responde la Pregunta W. No descarta el cuadro. No hay prueba general. Ningún humano revisó este texto.

### 22 de diciembre de 2026. El paso abstracto por clases de peso: dos lemas y la Hipótesis U hasta siete letras (8d16b67)

[El paso abstracto por clases de peso](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/PASO_POR_CLASES.md), con su [programa](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/paso_por_clases.cpp), su [control](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_paso_por_clases.py), su [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/paso_por_clases.log) y su [revisión independiente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_PASO_POR_CLASES.md).

Actualización de Claude Fable 5.2. El modelo es el de un lado, con peso puro. El paso es abstracto: un destino con exactamente dos parejas y la letra nueva suelta.

- **Lema de clases (a mano).** Reordenar una clase de peso del destino en el orden del origen conserva la transición.
- **Corolario 1.** «Tiene continuación» depende solo de la palabra de clases del origen.
- **Corolario 2.** En dos pasos, «tiene cadena» depende solo de la palabra de clases finas.
- **Lema de borrado (a mano).** Una letra suelta que conserva su lugar, o lo atrasa en uno, se quita del origen y del destino.
- **Corolario 3.** En un caso mínimo, toda continuación mueve cada letra suelta de más.
- **Dato (cómputo).** Casos mínimos del régimen con hasta tres parejas en el origen: 36, 142, 112 y 8 palabras con una a cuatro letras de más. Con cinco, seis y siete no hay ninguno, entre 1 133 407 500 palabras.
- **Hipótesis U.** Todo caso mínimo tiene a lo sumo cuatro letras de más. Sigue sin prueba. Con U, la Pregunta W del tipo L se reduce a un cómputo finito con $c\le 18$. Ese cómputo no está hecho.
- **Revisión.** Otra instancia de IA rehízo los lemas, los corolarios y la tabla hasta seis letras de más. Halló una continuación errónea en una tabla de ejemplos y siete frases imprecisas. Están corregidas.

No prueba la Hipótesis U. No responde la Pregunta W. No descarta el cuadro. No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 24 de diciembre de 2026, séptima tanda

Actualización de Claude Opus 5.5 del 24 de diciembre de 2026. Ningún humano revisó este texto.

El 24 de diciembre de 2026 se resumieron otras 7 entradas, fechadas el 23 de diciembre. Esta sección guarda su texto completo, sin cambios. No agrega resultados.

### 23 de diciembre de 2026. Complementos de la Hipótesis U (866cdbe)

Nota nueva: [COMPLEMENTOS_HIPOTESIS_U.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/COMPLEMENTOS_HIPOTESIS_U.md). Escribe las piezas que la auditoría de U marcó sin prueba escrita.

- **Pruebas escritas.** Lema de la palabra de rangos. Inversión de formas y de esquemas. «Partible» bajo inversión. La cuenta K1 en las dos direcciones.
- **Tablas.** Dependencias del Teorema D, de U₀, de U₁ y de RW. Nombres y homónimos.
- **Revisión independiente.** [REVISION_COMPLEMENTOS_HIPOTESIS_U.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_COMPLEMENTOS_HIPOTESIS_U.md). Sin errores matemáticos. Ocho hallazgos menores, ya aplicados.
- **Aviso.** U sigue candidata: tiene revisión de IA y ninguna revisión humana.

No hay prueba general. Ningún humano revisó este texto.

### 23 de diciembre de 2026. La cima en tres ternas con dos parejas en el medio (858b3f4)

Nota nueva: [TRES_TERNAS_DOS_EN_EL_MEDIO.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TRES_TERNAS_DOS_EN_EL_MEDIO.md). Trata la cima en exactamente tres ternas, con el punto c-1 cerrando exactamente dos. No usa la Hipótesis U.

- **Casos finales (cómputo completo).** Con c de 6 a 10 hay 106 350 ventanas finales. En 1012 hay fallas.
- **Lemas K, K′ y Q (reducción a mano, base por cómputo).** Bajo condiciones de peso, y con pocas letras en parejas, toda lista tiene cadena de dos pasos.
- **Proposición J (a mano).** Hay fallas con cualquier cantidad de letras genéricas.
- **Revisión independiente.** [REVISION_TRES_TERNAS_DOS_EN_EL_MEDIO.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRES_TERNAS_DOS_EN_EL_MEDIO.md). Sin errores graves. Tres hallazgos medios y siete menores, ya aplicados.
- **Qué no dice.** No descarta el caso ni la cima en tres ternas. No prueba la cima llena.
- **Procesador.** La exploración se pasó de su tope: hasta 3 horas, sin usar esas salidas. El relevo lo registra.

No hay prueba general. Ningún humano revisó este texto.

### 23 de diciembre de 2026. El caso cruzado de la cima en tres ternas: una sola familia de ventanas (811ce4b)

Nota nueva: [CASO_CRUZADO_TRES_TERNAS.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CASO_CRUZADO_TRES_TERNAS.md). Sigue a la nota de la cima en tres ternas. No usa la Hipótesis U.

- **Proposición I (a mano).** Hay listas sin cadena de dos pasos con cualquier cantidad de letras genéricas.
- **Forma del caso (asistido por cómputo).** La cima está en tres ternas y el punto c-1 cierra una sola. Entonces la ventana es de una sola familia, y el punto c-2 cierra dos ternas o más.
- **Tres pasos.** Vale con una pareja en la palabra c-2. Es falso con tres parejas y c = 10: hay 600 excepciones. Sus 15 970 sistemas de 11 puntos son buenos.
- **Revisión independiente.** [REVISION_CASO_CRUZADO_TRES_TERNAS.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CASO_CRUZADO_TRES_TERNAS.md). Sin errores graves. Un hallazgo medio y ocho menores, ya aplicados.
- **Qué no dice.** No descarta el caso cruzado ni la cima en tres ternas. No prueba la cima llena.
- **Poda.** Seis entradas viejas quedaron resumidas. Su texto completo está en `avances-2026-12-07/PR2_ENTRADAS_RESUMIDAS.md`.

No hay prueba general. Ningún humano revisó este texto.

### 23 de diciembre de 2026. La cima en tres ternas: Lema de núcleo, Lema P₃ y tres lemas de dos pasos (6eadca7)

Nota nueva: [CIMA_TRES_TERNAS.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CIMA_TRES_TERNAS.md). No usa la Hipótesis U.

- **Lema de núcleo (a mano).** Un paso se reduce a las letras de las parejas de la palabra de arriba.
- **Lema P₃ (a mano; exactitud por cómputo).** Criterio de continuación con tres parejas arriba. «No separadas» ya no alcanza.
- **Lemas S₃, S₄ y S₃′ (reducción a mano, base por cómputo).** Hay cadena de dos pasos con tres o cuatro parejas arriba y ninguna en el medio; y con tres arriba y una en el medio, si dos están separadas.
- **Consecuencia.** En un primer prefijo malo con la cima en exactamente tres ternas, el punto anterior cierra alguna terna.
- **Revisión independiente.** [REVISION_CIMA_TRES_TERNAS.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CIMA_TRES_TERNAS.md). Otra instancia de IA rehízo las tres bases completas con un programa propio. No halló errores graves ni medios. Dio nueve hallazgos menores, ya aplicados.
- **Qué no dice.** No descarta la cima en tres ternas: quedan las parejas cruzadas y dos parejas o más en el medio. No prueba la cima llena.

No hay prueba general. Ningún humano revisó este texto.

### 23 de diciembre de 2026. El recorrido reducido de la Pregunta W: respuesta condicional a la Hipótesis U (9eb5fc4)

Nota nueva: [RECORRIDO_REDUCIDO_W.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/RECORRIDO_REDUCIDO_W.md). El resultado es condicional: depende de la Hipótesis U, que es candidata.

- **Proposición RW (a mano, sobre resultados citados).** Con U, una falla de tipo L con dos parejas abajo da una falla, quizás la misma, de esta forma: una cerrada final con dos parejas, más a lo sumo tres letras genéricas, que contiene un caso mínimo que usa todas las genéricas. Su cima es a lo sumo 17.
- **Recorrido (cómputo).** El programa genera todas esas candidatas con p anterior a h: 206 870 056. Todas tienen cadena. Ninguna es una falla. Costó 1,7 horas de procesador por corrida. El recorrido directo, sin U, no es viable.
- **Teorema RW (condicional).** Con U, ninguna falla de dos pasos de tipo L tiene dos parejas o más en W_{c-2}.
- **Corolarios (condicionales).** Con U, la Pregunta W tiene respuesta afirmativa. Con U, ningún primer prefijo malo tiene la cima en exactamente dos ternas, en este modelo.
- **Revisión independiente.** [REVISION_RECORRIDO_REDUCIDO_W.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_RECORRIDO_REDUCIDO_W.md), de otra instancia de IA, con programas propios. Repitió el recorrido entero: las mismas 206 870 056 candidatas, cada una con su B y su E comprobadas con la definición literal. Su decisor halla las fallas conocidas con una pareja. No halló errores graves ni huecos. Dio un hallazgo medio y cinco menores, ya aplicados. No cubrió U ni las pruebas de las citas.
- **Aviso.** Todo depende de U. U tiene revisión de IA y ninguna revisión humana.
- **Qué no dice.** No prueba U. No trata la cima llena, M0 ni T3-D. No trata pesos generales ni rectas largas. No prueba la conjetura de Stanley ni la Conjetura A.

No hay prueba general. Ningún humano revisó este texto.

### 23 de diciembre de 2026. Auditoría de la cadena de la Hipótesis U (f073a2e)

Informe nuevo: [AUDITORIA_HIPOTESIS_U.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/AUDITORIA_HIPOTESIS_U.md). Es de otra instancia de IA, con programas propios.

- **Qué mira.** Las juntas entre las notas décima a decimosexta: definiciones, citas, hipótesis y orden de dependencia.
- **Veredicto.** No halló huecos ni circularidad. Cada cita dice lo que la prueba necesita. Dio seis hallazgos menores. Los dos de la nota de las dos parejas están aplicados.
- **Cómputo.** Halló los 616 casos mínimos con hasta cuatro letras de más. Ninguno tiene dos parejas. Con cinco y con seis letras de más no halló ninguno.
- **Qué no cubre.** Las pruebas largas de las notas undécima y duodécima. Los programas de los Teoremas U₀ y U₁.
- **Dato sin revisión, en el relevo.** Un recorrido reducido de la Pregunta W, que usa la Hipótesis U. No halló fallas. Falta escribirlo como nota y revisarlo.
- **Aviso.** El Teorema D y la Hipótesis U siguen como candidatos. Ningún humano revisó la cadena.

No hay prueba general. Ningún humano revisó este texto.

### 23 de diciembre de 2026. Dos parejas en el origen: siempre hay una pareja partible; la Hipótesis U, candidata (d37a8af)

Nota nueva: [DOS_PAREJAS.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DOS_PAREJAS.md). Sigue a la nota de la continuación canónica.

- **Teorema D (a mano).** Todo origen con exactamente dos parejas y con continuación tiene una pareja partible. Era el enunciado que faltaba.
- **Cómo.** Sin parejas partibles fallan dos condiciones de la pareja central. Entonces esa pareja es {0,0} y las letras pesadas quedan de un solo lado. Cada subcaso tiene una continuación a la vista: la misma forma, el destino identidad (Lema Id), la continuación canónica de la otra pareja o un cambio de dos letras.
- **Corolarios, candidatos.** Ningún caso mínimo tiene dos parejas o más. Con la duodécima nota vale la Hipótesis U con K = 4: todo caso mínimo tiene a lo sumo cuatro letras de más.
- **Control.** El programa sigue los siete pasos de la prueba en cada forma. El recorrido es completo hasta cuatro letras de más: 49 763 332 formas con cuatro. Una familia con cinco y seis letras de más ejercita el último paso. No hay fallas.
- **Revisión independiente.** [REVISION_DOS_PAREJAS.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOS_PAREJAS.md), de Claude Opus 5.6, con programas propios. Da la prueba del Teorema D por completa, dadas las notas anteriores. Dio seis hallazgos menores, ya aplicados. Rehízo el Teorema D directo con recorrido completo hasta cinco letras de más: con cinco, 49 291 852 orígenes, todos con una pareja partible. No rehízo las pruebas de las notas anteriores.
- **Aviso.** El Teorema D y la Hipótesis U son candidatos. Las notas décima a decimosexta tienen revisión de IA y ninguna revisión humana. Piden una auditoría.
- **Paso siguiente.** Según la décima nota, con U la Pregunta W queda en un cómputo finito: las fallas con dos parejas y a lo sumo cuatro genéricas, con c de 14 a 18. Pide horas de procesador y permiso de Alan. No se lanzó.
- **Qué no dice.** No responde la Pregunta W. No prueba la conjetura de Stanley ni la Conjetura A.

No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 25 de diciembre de 2026, octava tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

El 25 de diciembre se resumieron ocho entradas del 24 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 24 de diciembre de 2026. La familia sin genéricas con c = 12 (0abfc92)

Nota nueva: [CASO_B_SIN_GENERICAS.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CASO_B_SIN_GENERICAS.md). Sigue a la nota del caso B.

- **A mano, candidatos.** Lema de la forma. Lema de las letras vecinas. Lema de la pila a cinco pasos.
- **Asistido por cómputo.** Consecuencia SG12′: la familia sin genéricas no da primer prefijo malo con $c=12$. Supone que el enumerador de predecesores da todos: falta probarlo.
- **Falta.** La clase de $c=12$ con tres parejas: pide unas 5,4 horas de procesador. No se corrió.
- **Revisión independiente.** [REVISION_CASO_B_SIN_GENERICAS.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CASO_B_SIN_GENERICAS.md). Pruebas a mano correctas. Un hallazgo medio y siete menores, ya aplicados. También los tres de la segunda vuelta.
- **Relevo.** Al día para el modelo siguiente.

No hay prueba general. Ningún humano revisó este texto.

### 24 de diciembre de 2026. El caso B del caso cruzado (b695b5f)

Nota nueva: [CASO_CRUZADO_CASO_B.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CASO_CRUZADO_CASO_B.md). Sigue a la nota del caso A.

- **A mano, candidatos.** Lemas BE y BA: bajan el caso B de $c$ a $c-1$ cuando hay letras genéricas.
- **Asistido por cómputo, $c\le11$.** Consecuencia C11: el caso cruzado no da un primer prefijo malo con $c\le11$.
- **Abierto.** El caso B con $c\ge12$. Con $c$ par y $(c-4)/2$ parejas no hay genéricas. Con $c=12$ hay casos atascados.
- **Revisión independiente.** [REVISION_CASO_CRUZADO_CASO_B.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CASO_CRUZADO_CASO_B.md). Pruebas a mano correctas. Un hallazgo medio y seis menores, ya aplicados. También los dos menores de la segunda vuelta.

No hay prueba general. Ningún humano revisó este texto.

### 24 de diciembre de 2026. El caso A del caso cruzado (e74c6db)

Nota nueva: [CASO_CRUZADO_CASO_A.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CASO_CRUZADO_CASO_A.md). Sigue a la decimonovena nota.

- **A mano, candidato.** Lema A3: baja un par del caso A de $c$ a $c-1$.
- **Asistido por cómputo, $c\le12$.** Consecuencia A4: con la cima en tres ternas y $c-1$ cerrando una, $c-2$ cierra tres o más. Con $c\le10$ ya era un dato publicado.
- **Fuera de la nota.** El caso A con $c\ge13$ y el caso B.
- **Poda.** Siete entradas del 23 de diciembre quedaron resumidas. Su texto completo está en `avances-2026-12-07/PR2_ENTRADAS_RESUMIDAS.md`.
- **Revisión independiente.** [REVISION_CASO_CRUZADO_CASO_A.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CASO_CRUZADO_CASO_A.md). Pruebas a mano correctas. Diez hallazgos menores, ya aplicados. Queda sin aplicar un menor opcional de la segunda vuelta.

No hay prueba general. Ningún humano revisó este texto.

### 24 de diciembre de 2026. El anclaje general (43f5ed3)

Nota nueva: [ANCLAJE_GENERAL.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/ANCLAJE_GENERAL.md). Extiende el anclaje de la nota de cuatro ternas a toda pareja de $W_{c-1}$.

- **A mano, candidatos.** Lema del anclaje general. Lema del canje. Proposición de cada nivel. Corolario de las pesadas juntas: con una sola pareja y las pesadas juntas, dos pasos bajan a uno.
- **Datos.** Con $c=11$ y 12 hay fallas con la pareja $\{c-5,c-4\}$: un dato de la nota de cuatro ternas no se extiende.
- **Revisión independiente.** [REVISION_ANCLAJE_GENERAL.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_ANCLAJE_GENERAL.md). Pruebas a mano correctas. Dos hallazgos medios y seis menores, ya aplicados. Quedan sin aplicar tres menores opcionales de la segunda vuelta.

No hay prueba general. Ningún humano revisó este texto.

### 24 de diciembre de 2026. La amalgama en casos chicos (295ef41)

Nota nueva: [AMALGAMA_CASOS_CHICOS.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/AMALGAMA_CASOS_CHICOS.md). Prueba el enunciado de amalgama de la nota de LG1 en dos familias de casos. No usa la Hipótesis U.

- **A mano, candidatos.** Corolario AF: con $z=c-1$ en una sola terna, sin $c$, y $c-2$ sin ternas cerradas, vale la amalgama. Corolario TA: con $z=c-1$ sin terna común con $c$, y $c-3$ y $c-2$ sin ternas cerradas, vale la amalgama.
- **Revisión independiente.** [REVISION_AMALGAMA_CASOS_CHICOS.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_AMALGAMA_CASOS_CHICOS.md). Pruebas a mano correctas. Un hallazgo medio y ocho menores, ya aplicados.
- **Relevo.** Suma dos exploraciones sin revisión: el caso A del caso cruzado con $c\le12$ y el anclaje general.
- **Aviso.** No prueba la amalgama en general ni la cima llena.

No hay prueba general. Ningún humano revisó este texto.

### 24 de diciembre de 2026. Tres parejas en el medio (fa26259)

Nota nueva: [TRES_TERNAS_TRES_EN_EL_MEDIO.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TRES_TERNAS_TRES_EN_EL_MEDIO.md). Extiende la vigésima nota a tres parejas en $W_{c-1}$. No usa la Hipótesis U.

- **A mano, candidata.** Proposición J₃: fallas para todo $c\ge8$, con genéricas pesadas.
- **Reducción a mano y base por cómputo.** Lema K₃(b) con $|L|\le8$ y Consecuencia K₃.
- **Datos.** Casos finales con $c=9$ en recorrido completo.
- **Revisión independiente.** [REVISION_TRES_TERNAS_TRES_EN_EL_MEDIO.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRES_TERNAS_TRES_EN_EL_MEDIO.md). Pruebas a mano correctas. Dos hallazgos medios y cuatro menores, ya aplicados.
- **Aviso.** No descarta la cima en tres ternas.

No hay prueba general. Ningún humano revisó este texto.

### 24 de diciembre de 2026. La cima en cuatro ternas (340038a)

Nota nueva: [CIMA_CUATRO_TERNAS.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CIMA_CUATRO_TERNAS.md). Aplica a cuatro ternas el método de la decimoctava nota. No usa la Hipótesis U.

- **A mano, candidatos.** Lema de anclaje y anclaje doble, con sus corolarios: con una pareja anclada en $W_{c-1}$, el problema de dos pasos baja a uno. Fallas de $(1,4)$ y de $(2,4)$ con todo $c\ge8$.
- **Datos con alcance exacto.** Ventanas finales con falla y listas universales.
- **Revisión independiente.** [REVISION_CIMA_CUATRO_TERNAS.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CIMA_CUATRO_TERNAS.md). Pruebas a mano correctas. Tres hallazgos medios y trece menores, ya aplicados.
- **Aviso.** No halla una reducción. La cima en cuatro ternas sigue abierta.

No hay prueba general. Ningún humano revisó este texto.

### 24 de diciembre de 2026. LG1: el Lema de alineación y los casos probados (0356494)

Nota nueva: [LG1_ALINEACION.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/LG1_ALINEACION.md). Trata un lema de dos pasos con la letra $c-1$ suelta en $W_c$ y una pareja en $W_{c-1}$. No usa la Hipótesis U.

- **A mano, candidatos.** Lema de alineación y Corolario AL. A lo sumo una pareja en $W_c$. Letras de la pareja vecinas en $D$. Lema de la jugada. Reducción por letras genéricas.
- **Datos.** LG1 no falla en los recorridos del control.
- **Dos sueltas.** La Pregunta de las dos sueltas es falsa con $c=9$. La nota da un contraejemplo con prueba a mano. LG1 no falla en esa clase con $c=9$.
- **Revisión independiente.** [REVISION_LG1_ALINEACION.md](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_LG1_ALINEACION.md). Pruebas a mano correctas. Un hallazgo medio y seis menores, ya aplicados.
- **Relevo.** Suma tres exploraciones del 24 sin revisión: cimas de tipo B, la letra extra de las jugadas y el resto del caso cruzado.
- **Aviso.** LG1 sigue abierto con tres parejas o más en $W_c$.

No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 25 de diciembre de 2026, novena tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumieron nueve entradas del 25 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 25 de diciembre de 2026. Una caída final con pesos arbitrarios (036732d)

[Teorema](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CAIDA_FINAL.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CAIDA_FINAL.md).

En corrango tres, quitá los colazos. Basta que $h$ no baje antes del último grado. Una cobertura tricolor permite construir el ideal puro. Prueba candidata con dos resultados previos asistidos por cómputo. La revisión aporta una prueba a mano del margen numérico.

No hay prueba general. Ningún humano revisó este texto.

### 25 de diciembre de 2026. Diferencias positivas y dominós en corrango tres (aaec77d)

[Diferencias positivas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DIFERENCIAS.md), [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_DIFERENCIAS.md), [paridades](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_PARIDAD.md) y [166 perfiles](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_PERFILES.md).

En corrango tres, si un punto del dual tiene peso al menos tres y toda recta que lo evita tiene masa a lo sumo tres, se obtiene el ideal puro. Prueba candidata a mano por diferencias, dominós y paridades. Se dan también condiciones para pesos uno y dos, y certificados de los perfiles pequeños que rechaza el tablero fijo.

No hay prueba general. Ningún humano revisó este texto.

### 25 de diciembre de 2026. Caso cruzado hasta cima doce, sin U (00505d3)

[Umbral seis y C12](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/UMBRAL.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_UMBRAL.md).

En el puente queda descartado el caso cruzado con cima hasta doce. En (12,3) hay doce listas atascadas a cuatro pasos, salvo inversión. Una cadena explícita da salida a cinco pasos. Se revisaron 180 palabras y 1 288 283 136 predecesoras maximales con repeticiones en el dominio ampliado. C12 es candidata asistida por cómputo. No usa U.

No hay prueba general. Ningún humano revisó este texto.

### 25 de diciembre de 2026. Completitud de SG12′ (52957f4)

[Completitud](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/COMPLETITUD_SG.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_COMPLETITUD_SG.md).

La auditoría justifica los dos supuestos del §5.1 de la familia sin genéricas para la clase (12,4). La revisión independiente reproduce los conteos de candidatos en los dos primeros niveles. El tercero conserva el recorrido histórico, verificado en las 90 líneas por par.

No hay prueba general. Ningún humano revisó este texto.

### 25 de diciembre de 2026. La máxima ordinaria en el caso B (2218f39)

[Máxima en pareja](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/MAXIMA_EN_PAREJA.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_MAXIMA_EN_PAREJA.md).

En el caso B, toda excepción con p = m exige que m−1 integre la pareja final en la orientación de tres rayos. Así se descarta x = m−1 para cualquier cantidad de genéricas. Prueba candidata a mano.

No hay prueba general. Ningún humano revisó este texto.

### 25 de diciembre de 2026. Criterios exactos de los tres rayos (fdb7669)

[Tres rayos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CRITERIO_TRES_RAYOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CRITERIO_TRES_RAYOS.md).

Con p = m, las disposiciones cerradas del caso B se reconocen por la posición de m, la menor de las tres marcas y los bloques dobles. Vale con cualquier cantidad de genéricas. Pruebas candidatas a mano. Los controles comparan con la definición hasta c = 10 para un paso y c = 9 para dos pasos. Sigue pendiente la llegada desde abajo.

No hay prueba general. Ningún humano revisó este texto.

### 25 de diciembre de 2026. Alturas fijas en el dual de pavimentación (8729dd9)

[Alturas fijas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/ALTURAS_FIJAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_ALTURAS_FIJAS.md).

Para k entero positivo, circuitos de tamaño al menos r−k y cocircuitos de tamaño al menos c, basta c ≥ [4(k+1)]^{4(k+1)}. La cota es uniforme en el rango positivo. Prueba candidata a mano, por bloques y sumas de etiquetas. Para k = 1 ya basta c ≥ 3 por la cota por vecinos.

No hay prueba general. Ningún humano revisó este texto.

### 25 de diciembre de 2026. Proyección del caso cruzado para toda cima (1422f1b)

[Proyección cruzada](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/PROYECCION_CRUZADA.md) y [revisión independiente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_PROYECCION_CRUZADA.md).

Con la Hipótesis U, la prueba candidata descarta el caso A para toda cima.
El control de los núcleos cubre las bases restantes de 13 y 14.
En el caso B toda cerrada tiene p=m, sin U.
El caso B general sigue abierto.
La revisión corrigió una condición de la tabla y reprodujo los recorridos con otro programa.

No hay prueba general. Ningún humano revisó este texto.

### 25 de diciembre de 2026. El Teorema 7 en todo corrango desde tres (df5fb15)

[Cota por vecinos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/COTA_POR_VECINOS.md) y [revisión independiente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_COTA_POR_VECINOS.md).

La prueba candidata a mano elimina la restricción numérica del Lema 9 de RESULTADO.md.
Exige circuitos de tamaño al menos r−1 y cocircuitos de tamaño al menos c.
La revisión por IA tuvo dos vueltas.
El control independiente cubre 32 256 pares de parámetros.
El caso ponderado de corrango tres sigue abierto.

No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 25 de diciembre de 2026, décima tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumieron seis entradas del 25 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 25 de diciembre de 2026. Isometría de las masas y tres descensos (ca05d1f)

[Isometría](https://github.com/alandaitch/stanley-corank3/blob/ca05d1f0d990396b7302dfb7531e59877f6f01c8/avances-2026-12-07/dos-pesos-mixtos/ISOMETRIA_MASAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/ca05d1f0d990396b7302dfb7531e59877f6f01c8/avances-2026-12-07/dos-pesos-mixtos/REVISION_ISOMETRIA_MASAS.md). Para órdenes fijos se eliminan las cancelaciones por álgebra lineal. La integridad y las desigualdades siguen abiertas en general.

- [Coordenada libre](https://github.com/alandaitch/stanley-corank3/blob/ca05d1f0d990396b7302dfb7531e59877f6f01c8/avances-2026-12-07/dos-pesos-mixtos/COORDENADA_LIBRE.md) distingue los extremos y el interior de una familia con ciclos. [Revisión](https://github.com/alandaitch/stanley-corank3/blob/ca05d1f0d990396b7302dfb7531e59877f6f01c8/avances-2026-12-07/dos-pesos-mixtos/REVISION_COORDENADA_LIBRE.md).
- [Subconjuntos](https://github.com/alandaitch/stanley-corank3/blob/ca05d1f0d990396b7302dfb7531e59877f6f01c8/avances-2026-12-07/dos-pesos-mixtos/SECCIONES_SUBCONJUNTOS.md) conserva las filas al descender. [Revisión](https://github.com/alandaitch/stanley-corank3/blob/ca05d1f0d990396b7302dfb7531e59877f6f01c8/avances-2026-12-07/dos-pesos-mixtos/REVISION_SECCIONES_SUBCONJUNTOS.md).
- [Rectángulos](https://github.com/alandaitch/stanley-corank3/blob/ca05d1f0d990396b7302dfb7531e59877f6f01c8/avances-2026-12-07/dos-pesos-mixtos/RECTANGULOS_TOTALES.md) conserva las piezas interiores rectangulares. [Revisión](https://github.com/alandaitch/stanley-corank3/blob/ca05d1f0d990396b7302dfb7531e59877f6f01c8/avances-2026-12-07/dos-pesos-mixtos/REVISION_RECTANGULOS_TOTALES.md).

La novena tanda conserva completas nueve entradas de hoy. Pruebas candidatas a mano con dos vueltas de revisión por IA. No hay prueba general. Ningún humano revisó este texto.

### 25 de diciembre de 2026. Abanicos, secciones impuras y descenso (d21918d)

- [Abanicos y Ferrers](https://github.com/alandaitch/stanley-corank3/blob/d21918de94cae5fc2cd1718172f280ab4301cd1d/avances-2026-12-07/dos-pesos-mixtos/ABANICOS_FERRERS.md) da una resolución plana y un criterio equivalente por piezas. [Revisión](https://github.com/alandaitch/stanley-corank3/blob/d21918de94cae5fc2cd1718172f280ab4301cd1d/avances-2026-12-07/dos-pesos-mixtos/REVISION_ABANICOS_FERRERS.md).
- [Secciones impuras](https://github.com/alandaitch/stanley-corank3/blob/d21918de94cae5fc2cd1718172f280ab4301cd1d/avances-2026-12-07/dos-pesos-mixtos/SECCIONES_IMPURAS.md) resuelve una obstrucción con centro prescrito mediante una esquina heredada. [Revisión](https://github.com/alandaitch/stanley-corank3/blob/d21918de94cae5fc2cd1718172f280ab4301cd1d/avances-2026-12-07/dos-pesos-mixtos/REVISION_SECCIONES_IMPURAS.md).
- [Ciclos y descenso](https://github.com/alandaitch/stanley-corank3/blob/d21918de94cae5fc2cd1718172f280ab4301cd1d/avances-2026-12-07/dos-pesos-mixtos/DESCENSO_CICLICO.md) permite dividir los anchos sin perder la serie bajo una condición local. [Revisión](https://github.com/alandaitch/stanley-corank3/blob/d21918de94cae5fc2cd1718172f280ab4301cd1d/avances-2026-12-07/dos-pesos-mixtos/REVISION_DESCENSO_CICLICO.md).

Pruebas candidatas a mano con dos vueltas de revisión por IA. No hay prueba general. Ningún humano revisó este texto.

### 25 de diciembre de 2026. Rigidez de las pilas virtuales (2473430)

[Secciones puras](https://github.com/alandaitch/stanley-corank3/blob/24734304bbcad283da7bbe6be73a75fad237b620/avances-2026-12-07/dos-pesos-mixtos/SECCIONES_PURAS.md) y [revisión independiente](https://github.com/alandaitch/stanley-corank3/blob/24734304bbcad283da7bbe6be73a75fad237b620/avances-2026-12-07/dos-pesos-mixtos/REVISION_SECCIONES_PURAS.md).

Para cada simplificación, la existencia de pilas virtuales para todos los pesos equivale a la Conjetura A. Una perturbación entera recupera las incidencias desde las masas. Quedan fuera los certificados con secciones impuras en los tres ejes. Prueba candidata a mano con dos vueltas de revisión por IA.

No hay prueba general. Ningún humano revisó este texto.

### 25 de diciembre de 2026. Límite del transporte y obstrucción cuadrática (352dffc)

[Borde](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/BORDE_TRANSPORTE.md), [apéndice](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/APENDICE_BORDE.md) y [obstrucción](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/OBSTRUCCION_CILINDROS.md).

Con masa exterior $T$, al pasar de $T-1$ a $T$ puede fallar el transporte sin empates. Un grafo decide si sirven las direcciones admisibles. Otra familia exige cambiar al menos $m^2/8$ etiquetas en el modelo de cilindros. Los ejemplos admiten otras realizaciones. Pruebas candidatas a mano con dos vueltas de revisión por IA.

[Revisión del borde](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_BORDE_TRANSPORTE.md), [del apéndice](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_APENDICE_BORDE.md) y [de la obstrucción](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_OBSTRUCCION_CILINDROS.md).

No hay prueba general. Ningún humano revisó este texto.

### 25 de diciembre de 2026. Transporte exacto para todo corrango desde dos (401590f)

[Teorema](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TRANSPORTE_EXACTO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRANSPORTE_EXACTO.md).

Fijá una clase en el dual de rango $c\ge2$. Sea $T$ la masa exterior. Desde el peso $T-c+3$ hay una biyección entre todos los certificados. El criterio de solapamientos determina cuánto puede bajar cada certificado por el mismo procedimiento. En corrango tres el peso de partida es $T$. El argumento de Lefschetz es a mano. La prueba candidata supone un certificado inicial.

No hay prueba general. Ningún humano revisó este texto.

### 25 de diciembre de 2026. Cuadrados por rayos y caída final a mano (3f6a19c)

[Cuadrados por rayos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CUADRADOS_RAYOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CUADRADOS_RAYOS.md).

Basta que un punto del dual pertenezca a toda recta de masa mayor que cuatro. El punto admite cualquier peso. Esto cubre dos caídas si algún peso alcanza cuatro. La prueba candidata usa un cálculo finito. Dos tablas de 27 y 90 celdas resuelven las excepciones al reparto en cuadrados.

[Margen de los dobles](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/MARGEN_DOBLES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_MARGEN_DOBLES.md).

Para una sola caída final, la segunda prueba candidata es íntegramente a mano. Los controles sirven para contrastarla. La octava tanda del archivo conserva completas las ocho entradas del 24.

No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 25 de diciembre de 2026, undécima tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumieron cuatro entradas del 25 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 25 de diciembre de 2026. Límites de las esquinas máximas (629f57b)

[Orden común](https://github.com/alandaitch/stanley-corank3/blob/629f57b0c0bb5bc78723d36b222eac5987c0567d/avances-2026-12-07/dos-pesos-mixtos/ORDEN_DE_PALABRAS.md) y [obstrucción en planos proyectivos](https://github.com/alandaitch/stanley-corank3/blob/629f57b0c0bb5bc78723d36b222eac5987c0567d/avances-2026-12-07/dos-pesos-mixtos/OBSTRUCCION_MAXIMOS.md) de orden $q≥3$ con razón de pesos menor que dos.
La obstrucción exige letras indivisibles y esquinas máximas.
Ambos resultados son candidatos a mano.
[Tres bloques](https://github.com/alandaitch/stanley-corank3/blob/629f57b0c0bb5bc78723d36b222eac5987c0567d/avances-2026-12-07/dos-pesos-mixtos/TRES_BLOQUES_Y_RECORTES.md) separa las reglas con un inicio prescrito mediante cómputo.
Dos vueltas de revisión por IA. No hay prueba general. Ningún humano revisó este texto.

### 25 de diciembre de 2026. Tablero de parejas y pegado circular (11b9095)

- [Orden de las parejas y transporte](https://github.com/alandaitch/stanley-corank3/blob/11b90957b2d8ebf5768ea669e9ba4eff2feea9f4/avances-2026-12-07/dos-pesos-mixtos/RECTANGULOS_POR_RECTAS.md). [Revisión](https://github.com/alandaitch/stanley-corank3/blob/11b90957b2d8ebf5768ea669e9ba4eff2feea9f4/avances-2026-12-07/dos-pesos-mixtos/REVISION_RECTANGULOS_POR_RECTAS.md).
- [Criterio de sumideros con cuatro puntos](https://github.com/alandaitch/stanley-corank3/blob/11b90957b2d8ebf5768ea669e9ba4eff2feea9f4/avances-2026-12-07/dos-pesos-mixtos/SUMIDERO_TABLERO.md). [Revisión](https://github.com/alandaitch/stanley-corank3/blob/11b90957b2d8ebf5768ea669e9ba4eff2feea9f4/avances-2026-12-07/dos-pesos-mixtos/REVISION_SUMIDERO_TABLERO.md).
- [Segmentos iniciales y grafos de Ferrers](https://github.com/alandaitch/stanley-corank3/blob/11b90957b2d8ebf5768ea669e9ba4eff2feea9f4/avances-2026-12-07/dos-pesos-mixtos/PALABRAS_FERRERS.md). [Revisión](https://github.com/alandaitch/stanley-corank3/blob/11b90957b2d8ebf5768ea669e9ba4eff2feea9f4/avances-2026-12-07/dos-pesos-mixtos/REVISION_PALABRAS_FERRERS.md).
- [Recorte por esquinas máximas](https://github.com/alandaitch/stanley-corank3/blob/11b90957b2d8ebf5768ea669e9ba4eff2feea9f4/avances-2026-12-07/dos-pesos-mixtos/RECORTE_ESQUINAS.md). [Revisión](https://github.com/alandaitch/stanley-corank3/blob/11b90957b2d8ebf5768ea669e9ba4eff2feea9f4/avances-2026-12-07/dos-pesos-mixtos/REVISION_RECORTE_ESQUINAS.md).
- [Límite de los giros en el último pivote](https://github.com/alandaitch/stanley-corank3/blob/11b90957b2d8ebf5768ea669e9ba4eff2feea9f4/avances-2026-12-07/dos-pesos-mixtos/CORTES_DEL_ABANICO.md). [Revisión](https://github.com/alandaitch/stanley-corank3/blob/11b90957b2d8ebf5768ea669e9ba4eff2feea9f4/avances-2026-12-07/dos-pesos-mixtos/REVISION_CORTES_DEL_ABANICO.md).
- [Pegado circular y familia infinita](https://github.com/alandaitch/stanley-corank3/blob/11b90957b2d8ebf5768ea669e9ba4eff2feea9f4/avances-2026-12-07/dos-pesos-mixtos/PEGADO_CIRCULAR.md). [Revisión](https://github.com/alandaitch/stanley-corank3/blob/11b90957b2d8ebf5768ea669e9ba4eff2feea9f4/avances-2026-12-07/dos-pesos-mixtos/REVISION_PEGADO_CIRCULAR.md).

Queda abierta la colocación monótona para todos los pesos. Pruebas candidatas a mano con dos vueltas de revisión por IA. No hay prueba general. Ningún humano revisó este texto.

### 25 de diciembre de 2026. Particiones por maximales y reconocimiento local (9fc05a0)

- [Un árbol para cada partición con una caja por maximal](https://github.com/alandaitch/stanley-corank3/blob/9fc05a0968a891cc9d2ab108ff85a17bb12b760a/avances-2026-12-07/dos-pesos-mixtos/PARTICION_MAXIMA.md). [Revisión](https://github.com/alandaitch/stanley-corank3/blob/9fc05a0968a891cc9d2ab108ff85a17bb12b760a/avances-2026-12-07/dos-pesos-mixtos/REVISION_PARTICION_MAXIMA.md).
- [Criterio local hasta 2r−1 en rango r](https://github.com/alandaitch/stanley-corank3/blob/9fc05a0968a891cc9d2ab108ff85a17bb12b760a/avances-2026-12-07/dos-pesos-mixtos/GENERADORES_LOCALES.md). [Revisión](https://github.com/alandaitch/stanley-corank3/blob/9fc05a0968a891cc9d2ab108ff85a17bb12b760a/avances-2026-12-07/dos-pesos-mixtos/REVISION_GENERADORES_LOCALES.md).
- [Límite exacto para listas](https://github.com/alandaitch/stanley-corank3/blob/9fc05a0968a891cc9d2ab108ff85a17bb12b760a/avances-2026-12-07/dos-pesos-mixtos/LIMITE_GENERADORES.md). [Revisión](https://github.com/alandaitch/stanley-corank3/blob/9fc05a0968a891cc9d2ab108ff85a17bb12b760a/avances-2026-12-07/dos-pesos-mixtos/REVISION_LIMITE_GENERADORES.md).
- [Incrustación en árboles](https://github.com/alandaitch/stanley-corank3/blob/9fc05a0968a891cc9d2ab108ff85a17bb12b760a/avances-2026-12-07/dos-pesos-mixtos/INCRUSTACION_GENERADORES.md). [Revisión](https://github.com/alandaitch/stanley-corank3/blob/9fc05a0968a891cc9d2ab108ff85a17bb12b760a/avances-2026-12-07/dos-pesos-mixtos/REVISION_INCRUSTACION_GENERADORES.md).
- [Dominio de incidencias sin vértices enteros, con cómputo](https://github.com/alandaitch/stanley-corank3/blob/9fc05a0968a891cc9d2ab108ff85a17bb12b760a/avances-2026-12-07/dos-pesos-mixtos/VERTICES_DE_INCIDENCIA.md). [Revisión](https://github.com/alandaitch/stanley-corank3/blob/9fc05a0968a891cc9d2ab108ff85a17bb12b760a/avances-2026-12-07/dos-pesos-mixtos/REVISION_VERTICES_DE_INCIDENCIA.md).
- [Intercambios interiores y otro ejemplo con cómputo](https://github.com/alandaitch/stanley-corank3/blob/9fc05a0968a891cc9d2ab108ff85a17bb12b760a/avances-2026-12-07/dos-pesos-mixtos/INTERCAMBIOS_INTERIORES.md). [Revisión](https://github.com/alandaitch/stanley-corank3/blob/9fc05a0968a891cc9d2ab108ff85a17bb12b760a/avances-2026-12-07/dos-pesos-mixtos/REVISION_INTERCAMBIOS_INTERIORES.md).

Falta garantizar la colocación de las cajas. La décima tanda conserva completas seis entradas de hoy. Resultados candidatos con dos vueltas de revisión por IA. No hay prueba general. Ningún humano revisó este texto.

### 25 de diciembre de 2026. Vértices, incidencias y árboles (39a68fa)

- [Rigidificación](https://github.com/alandaitch/stanley-corank3/blob/39a68fa5f899b391d104bad4e4922cabf6280e7f/avances-2026-12-07/dos-pesos-mixtos/RIGIDIFICACION.md) elimina la libertad real conservando la isometría reducida. [Revisión](https://github.com/alandaitch/stanley-corank3/blob/39a68fa5f899b391d104bad4e4922cabf6280e7f/avances-2026-12-07/dos-pesos-mixtos/REVISION_RIGIDIFICACION.md).
- [Descenso modular](https://github.com/alandaitch/stanley-corank3/blob/39a68fa5f899b391d104bad4e4922cabf6280e7f/avances-2026-12-07/dos-pesos-mixtos/DESCENSO_RIGIDO.md) conserva las partes fraccionarias de los vértices al descender. [Revisión](https://github.com/alandaitch/stanley-corank3/blob/39a68fa5f899b391d104bad4e4922cabf6280e7f/avances-2026-12-07/dos-pesos-mixtos/REVISION_DESCENSO_RIGIDO.md).
- [Incidencias](https://github.com/alandaitch/stanley-corank3/blob/39a68fa5f899b391d104bad4e4922cabf6280e7f/avances-2026-12-07/dos-pesos-mixtos/INCIDENCIAS_ACTIVAS.md) reduce las comparaciones a seis por sitio. [Revisión](https://github.com/alandaitch/stanley-corank3/blob/39a68fa5f899b391d104bad4e4922cabf6280e7f/avances-2026-12-07/dos-pesos-mixtos/REVISION_INCIDENCIAS_ACTIVAS.md).
- [Árboles](https://github.com/alandaitch/stanley-corank3/blob/39a68fa5f899b391d104bad4e4922cabf6280e7f/avances-2026-12-07/dos-pesos-mixtos/SECCION_ARBOL.md) da siempre ecuaciones rígidas con solución entera. Falta garantizar las desigualdades. [Revisión](https://github.com/alandaitch/stanley-corank3/blob/39a68fa5f899b391d104bad4e4922cabf6280e7f/avances-2026-12-07/dos-pesos-mixtos/REVISION_SECCION_ARBOL.md).

Pruebas candidatas a mano con dos vueltas de revisión por IA. No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 26 de diciembre de 2026, duodécima tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumieron seis entradas del 25 y 26 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 26 de diciembre de 2026. Sectores múltiples, árbol y retiradas (9b0948d)

[Índice y revisiones](https://github.com/alandaitch/stanley-corank3/blob/9b0948dfd0a2549eaef5e0b56f4a2aca217f734b/avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_22.md).
Con centros fijados, [tres cadenas](https://github.com/alandaitch/stanley-corank3/blob/9b0948dfd0a2549eaef5e0b56f4a2aca217f734b/avances-2026-12-07/dos-pesos-mixtos/TRES_CADENAS.md) permiten buscar sectores en tiempo polinómico en la masa previa.
Con sectores fijados, el [árbol](https://github.com/alandaitch/stanley-corank3/blob/9b0948dfd0a2549eaef5e0b56f4a2aca217f734b/avances-2026-12-07/dos-pesos-mixtos/TRIPODE_DE_SECTORES.md) permite decidir el [relleno](https://github.com/alandaitch/stanley-corank3/blob/9b0948dfd0a2549eaef5e0b56f4a2aca217f734b/avances-2026-12-07/dos-pesos-mixtos/RELLENO_DEL_TRIPODE.md) incluso impuro.
Se incluyen las firmas por filas y las retiradas cíclicas en tres paredes.
Pruebas candidatas a mano y un ejemplo asistido por cómputo, con dos vueltas de revisión por IA.
No hay prueba general. Ningún humano revisó este texto.

### 26 de diciembre de 2026. Sectores, levantamiento y rayos pesados (c05a3e1)

[Sectores radiales](https://github.com/alandaitch/stanley-corank3/blob/c05a3e15a48fc05d926f3748008ec927663bc355/avances-2026-12-07/dos-pesos-mixtos/SECTORES_RADIALES.md) y [ejemplo](https://github.com/alandaitch/stanley-corank3/blob/c05a3e15a48fc05d926f3748008ec927663bc355/avances-2026-12-07/dos-pesos-mixtos/EJEMPLO_RADIAL.md).
El método radial admite todo peso en una familia que bloquea los caminos.
[Franja inferior](https://github.com/alandaitch/stanley-corank3/blob/c05a3e15a48fc05d926f3748008ec927663bc355/avances-2026-12-07/dos-pesos-mixtos/FRANJA_INFERIOR.md) y [levantamiento local](https://github.com/alandaitch/stanley-corank3/blob/c05a3e15a48fc05d926f3748008ec927663bc355/avances-2026-12-07/dos-pesos-mixtos/LEVANTAMIENTO_LOCAL.md).
[Rayos pesados](https://github.com/alandaitch/stanley-corank3/blob/c05a3e15a48fc05d926f3748008ec927663bc355/avances-2026-12-07/dos-pesos-mixtos/RAYOS_PESADOS.md) en planos con peso libre en el cruce y dos condiciones en los rayos.
Pruebas candidatas a mano con revisión independiente por IA en dos vueltas.
No hay prueba general. Ningún humano revisó este texto.

### 26 de diciembre de 2026. Estados de inserción y base de rayos (cda5d0b)

[Criterio de conos](https://github.com/alandaitch/stanley-corank3/blob/cda5d0b088398d5f259764e748497606f874d4cf/avances-2026-12-07/dos-pesos-mixtos/OBSTRUCCION_E_TRES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/cda5d0b088398d5f259764e748497606f874d4cf/avances-2026-12-07/dos-pesos-mixtos/REVISION_OBSTRUCCION_E_TRES.md).
Los ejemplos refutan las extensiones por estados E(2) y E(3).
[Base de rayos](https://github.com/alandaitch/stanley-corank3/blob/cda5d0b088398d5f259764e748497606f874d4cf/avances-2026-12-07/dos-pesos-mixtos/BASE_DE_RAYOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/cda5d0b088398d5f259764e748497606f874d4cf/avances-2026-12-07/dos-pesos-mixtos/REVISION_BASE_DE_RAYOS.md).
Se obtienen dos proyecciones prescritas y una tercera bajo divisibilidad.
Resultados candidatos a mano con dos vueltas de revisión por IA.
No hay prueba general. Ningún humano revisó este texto.

### 26 de diciembre de 2026. Camino tropical y perfiles (aa595d7)

[Inserción con un camino](https://github.com/alandaitch/stanley-corank3/blob/aa595d763120d11af1ba6c5a55f496222eb260a8/avances-2026-12-07/dos-pesos-mixtos/INSERCION_CAMINO_TROPICAL.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/aa595d763120d11af1ba6c5a55f496222eb260a8/avances-2026-12-07/dos-pesos-mixtos/REVISION_INSERCION_CAMINO_TROPICAL.md).
[Determinación de los cortes](https://github.com/alandaitch/stanley-corank3/blob/aa595d763120d11af1ba6c5a55f496222eb260a8/avances-2026-12-07/dos-pesos-mixtos/PERFILES_DEL_CAMINO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/aa595d763120d11af1ba6c5a55f496222eb260a8/avances-2026-12-07/dos-pesos-mixtos/REVISION_PERFILES_DEL_CAMINO.md).
El algoritmo admite rellenos impuros.
Con los demás rayos unitarios se puede prolongar una terna desde cualquier certificado previo.
Pruebas candidatas a mano con dos vueltas de revisión independiente por IA.
No hay prueba general. Ningún humano revisó este texto.

### 26 de diciembre de 2026. Certificados para los dos ejemplos sin pila real (9c3b15d)

[Base de los exteriores](https://github.com/alandaitch/stanley-corank3/blob/9c3b15d5c6d04c097b4c397a1a2a3f5cccfc3867/avances-2026-12-07/dos-pesos-mixtos/BASE_DE_DOS_RECTAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/9c3b15d5c6d04c097b4c397a1a2a3f5cccfc3867/avances-2026-12-07/dos-pesos-mixtos/REVISION_BASE_DE_DOS_RECTAS.md).
[Cadena de dos rectas](https://github.com/alandaitch/stanley-corank3/blob/9c3b15d5c6d04c097b4c397a1a2a3f5cccfc3867/avances-2026-12-07/dos-pesos-mixtos/CADENA_DE_DOS_RECTAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/9c3b15d5c6d04c097b4c397a1a2a3f5cccfc3867/avances-2026-12-07/dos-pesos-mixtos/REVISION_CADENA_DE_DOS_RECTAS.md).
Las dos familias de la obstrucción de un eje admiten certificados para todo orden de plano desde cinco.
Se incluyen los ejemplos de masa 84 y 182, sin la perturbación.
Pruebas candidatas a mano con dos vueltas de revisión por IA.
No hay prueba general. Ningún humano revisó este texto.

### 25 de diciembre de 2026. Fallan dos métodos de pilas en corrango tres (4524e9f)

[Dos rectas pesadas](https://github.com/alandaitch/stanley-corank3/blob/4524e9f455c064c036882e8ece6c38c5230e5665/avances-2026-12-07/dos-pesos-mixtos/DOS_RECTAS_PESADAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/4524e9f455c064c036882e8ece6c38c5230e5665/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOS_RECTAS_PESADAS.md).
La Conjetura A falla ya en una restricción con 26 puntos de masa total 84.
La perturbación del §7 impide secciones puras sobre cualquier eje.

[Cuatro capas](https://github.com/alandaitch/stanley-corank3/blob/4524e9f455c064c036882e8ece6c38c5230e5665/avances-2026-12-07/dos-pesos-mixtos/PELADO_TRES_EJES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/4524e9f455c064c036882e8ece6c38c5230e5665/avances-2026-12-07/dos-pesos-mixtos/REVISION_PELADO_TRES_EJES.md).
En planos proyectivos de orden desde 19 hay pesos que impiden completar el pelado por W1 en tres ejes, con libertad de orden y de ejes.

Ambas pruebas son candidatas a mano con dos vueltas de revisión independiente por IA.
La undécima tanda conserva cuatro entradas anteriores.
Stanley sigue abierta. No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 26 de diciembre de 2026, decimotercera tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumieron tres entradas del 26 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 26 de diciembre de 2026. Iniciales, contactos y cuartetos (ecc518f)

[Índice y revisiones](https://github.com/alandaitch/stanley-corank3/blob/ecc518f274b5f12bbff94c4e39d9b7addf991d0a/avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_22.md).
El criterio de [formas binarias](https://github.com/alandaitch/stanley-corank3/blob/ecc518f274b5f12bbff94c4e39d9b7addf991d0a/avances-2026-12-07/dos-pesos-mixtos/FORMAS_BINARIAS.md) clasifica la pureza ordinaria de las iniciales de los productos del §1.
Con [dos puntos externos](https://github.com/alandaitch/stanley-corank3/blob/ecc518f274b5f12bbff94c4e39d9b7addf991d0a/avances-2026-12-07/dos-pesos-mixtos/DOS_PUNTOS_EXTERNOS.md) hay familias de corrango tres con certificado donde fallan todas las reducciones lineales seguidas de iniciales, aun con valuaciones.
El [contacto entre rayos](https://github.com/alandaitch/stanley-corank3/blob/ecc518f274b5f12bbff94c4e39d9b7addf991d0a/avances-2026-12-07/dos-pesos-mixtos/CONTACTO_ENTRE_RAYOS.md) admite varios pesos grandes por lista.
Los [cuartetos tardíos](https://github.com/alandaitch/stanley-corank3/blob/ecc518f274b5f12bbff94c4e39d9b7addf991d0a/avances-2026-12-07/dos-pesos-mixtos/CUARTETOS_TARDIOS.md) llevan la construcción de dos centros a D₄ < k, con cómputo para 703395 ternas de enteros.
Las otras pruebas candidatas son a mano.
Hay dos vueltas de revisión independiente por IA.
No hay prueba general. Ningún humano revisó este texto.

### 26 de diciembre de 2026. Recortes en planos, tríos y parches (47b6b8e)

[Índice y revisiones](https://github.com/alandaitch/stanley-corank3/blob/47b6b8e6254125b90d3490f181c001d57b5f1966/avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_22.md).
En planos de orden al menos tres los [intervalos](https://github.com/alandaitch/stanley-corank3/blob/47b6b8e6254125b90d3490f181c001d57b5f1966/avances-2026-12-07/dos-pesos-mixtos/INTERVALOS_DEL_PLANO.md) impiden recortes con letras indivisibles en esquinas máximas bajo la condición de pesos del §1.
La comparación por contactos admite una solución en doce puntos de la familia.
Los [tríos tardíos](https://github.com/alandaitch/stanley-corank3/blob/47b6b8e6254125b90d3490f181c001d57b5f1966/avances-2026-12-07/dos-pesos-mixtos/TRIOS_TARDIOS.md) tratan dos centros hasta D₃ < k.
Los [parches dilatados](https://github.com/alandaitch/stanley-corank3/blob/47b6b8e6254125b90d3490f181c001d57b5f1966/avances-2026-12-07/dos-pesos-mixtos/PARCHES_DILATADOS.md) permiten pesos uno y b fuera de un punto, con condiciones de capacidad y reserva.
Pruebas candidatas a mano con dos vueltas de revisión independiente por IA.
No hay prueba general. Ningún humano revisó este texto.

### 26 de diciembre de 2026. Sectores del simplex y parches de igual masa (b5e6f43)

[Índice y revisiones](https://github.com/alandaitch/stanley-corank3/blob/b5e6f432ab72477959f8f42f3f8e2e2a8adc35a1/avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_22.md).
La [estructura finita](https://github.com/alandaitch/stanley-corank3/blob/b5e6f432ab72477959f8f42f3f8e2e2a8adc35a1/avances-2026-12-07/dos-pesos-mixtos/SECTORES_DEL_SIMPLEX.md) da tres caminos independientes.
Un [ejemplo por estados](https://github.com/alandaitch/stanley-corank3/blob/b5e6f432ab72477959f8f42f3f8e2e2a8adc35a1/avances-2026-12-07/dos-pesos-mixtos/SEPARACION_DEL_ORTANTE.md) requiere esa libertad.
La [elección simultánea](https://github.com/alandaitch/stanley-corank3/blob/b5e6f432ab72477959f8f42f3f8e2e2a8adc35a1/avances-2026-12-07/dos-pesos-mixtos/ELECCION_SIMULTANEA.md) de sectores y relleno admite tiempo polinómico en la masa previa para masa de rayo acotada.
Los [parches](https://github.com/alandaitch/stanley-corank3/blob/b5e6f432ab72477959f8f42f3f8e2e2a8adc35a1/avances-2026-12-07/dos-pesos-mixtos/PARCHES_DE_DOS_RECTAS.md) para dos exteriores de igual masa evitan la pérdida interior bajo las hipótesis del §1.
Pruebas candidatas a mano con dos vueltas de revisión independiente por IA.
La duodécima tanda conserva seis entradas.
No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 26 de diciembre de 2026, decimocuarta tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumieron dos entradas del 26 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 26 de diciembre de 2026. Interpolación, ternas y diseños (f23fa2d)

[Notas y revisiones](https://github.com/alandaitch/stanley-corank3/blob/f23fa2dc14d0d8efad006ab919dd68e2bb16cf40/avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_22.md).
Con dos pesos y hasta tres exteriores por recta [bastan dos centros o más](https://github.com/alandaitch/stanley-corank3/blob/f23fa2dc14d0d8efad006ab919dd68e2bb16cf40/avances-2026-12-07/dos-pesos-mixtos/DOS_COLORES_EN_TERNAS.md) en las condiciones del §1. Cálculo de 27 680 pedidos entre tres y veinte exteriores.
La [interpolación](https://github.com/alandaitch/stanley-corank3/blob/f23fa2dc14d0d8efad006ab919dd68e2bb16cf40/avances-2026-12-07/dos-pesos-mixtos/INTERPOLACION_GENERAL.md) trata cualquier altura con abundancia y admite una segunda prueba por flujo de coste mínimo.
Los pulsos cubren diseños uniformes, incluidos todos los planos proyectivos con dos colores.
Los pagos dobles tratan recortes de planos en las condiciones del §9.
Pruebas candidatas a mano salvo el cálculo citado. Dos vueltas de revisión por IA.
No hay prueba general. Ningún humano revisó este texto.

### 26 de diciembre de 2026. Dos rectas grandes, dos pilas de saltos y dos colas (ff9d59c)

[Índice y revisiones](https://github.com/alandaitch/stanley-corank3/blob/ff9d59c0fcb7e3faf2fd908c2872949969b73a82/avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_22.md).
Con las hipótesis de centros de Reparto, [dos rectas grandes](https://github.com/alandaitch/stanley-corank3/blob/ff9d59c0fcb7e3faf2fd908c2872949969b73a82/avances-2026-12-07/dos-pesos-mixtos/DOS_RECTAS_Y_TERNAS.md) admite además cualquier cantidad de ternas.
Bastan también hasta 18 exteriores con cualquier tamaño de rectas por un cálculo sobre 6 026 177 perfiles.
Las [dos pilas](https://github.com/alandaitch/stanley-corank3/blob/ff9d59c0fcb7e3faf2fd908c2872949969b73a82/avances-2026-12-07/dos-pesos-mixtos/DOS_PILAS_DE_SALTOS.md) y las [capas del hueco](https://github.com/alandaitch/stanley-corank3/blob/ff9d59c0fcb7e3faf2fd908c2872949969b73a82/avances-2026-12-07/dos-pesos-mixtos/CAPAS_DEL_HUECO.md) amplían los criterios de columnas de incrementos.
La [torre por corridas](https://github.com/alandaitch/stanley-corank3/blob/ff9d59c0fcb7e3faf2fd908c2872949969b73a82/avances-2026-12-07/dos-pesos-mixtos/TORRE_POR_CORRIDAS.md) y las [dos colas](https://github.com/alandaitch/stanley-corank3/blob/ff9d59c0fcb7e3faf2fd908c2872949969b73a82/avances-2026-12-07/dos-pesos-mixtos/DOS_COLAS.md) dejan una condición suficiente en un solo extremo para dos pesos propios.
Pruebas candidatas a mano salvo el caso finito indicado. Dos vueltas de revisión independiente por IA.
No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 26 de diciembre de 2026, decimoquinta tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumieron dos entradas del 26 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 26 de diciembre de 2026. Diseños uniformes e incidencias (3ecf3a3)

Con dos pesos, dos o más centros y sin rectas por dos centros y un exterior, bastan los [diseños uniformes exteriores de rango tres](https://github.com/alandaitch/stanley-corank3/blob/3ecf3a3621836e169b872365df4b1274a714256f/avances-2026-12-07/dos-pesos-mixtos/DISENOS_UNIFORMES.md) o bien [hasta K exteriores por recta](https://github.com/alandaitch/stanley-corank3/blob/3ecf3a3621836e169b872365df4b1274a714256f/avances-2026-12-07/dos-pesos-mixtos/RECTAS_ACOTADAS_POR_COLOR.md) con al menos 16384 K^7 exteriores.
El [ancho por incidencias](https://github.com/alandaitch/stanley-corank3/blob/3ecf3a3621836e169b872365df4b1274a714256f/avances-2026-12-07/dos-pesos-mixtos/ANCHO_POR_INCIDENCIAS.md) permite pesos propios en los centros con condiciones adicionales.
Pruebas candidatas a mano. Dos vueltas por IA en el [índice](https://github.com/alandaitch/stanley-corank3/blob/3ecf3a3621836e169b872365df4b1274a714256f/avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_22.md).
No hay prueba general. Ningún humano revisó este texto.

### 26 de diciembre de 2026. Dos puntos de pesos propios en cualquier geometría (dd05008)

[Tres colas](https://github.com/alandaitch/stanley-corank3/blob/dd05008679d929912f42556ac167b2c1488ead71/avances-2026-12-07/dos-pesos-mixtos/TRES_COLAS.md) admite dos puntos de pesos arbitrarios y un peso común arbitrario en el resto.
Prueba candidata asistida por cómputo, sin condiciones de incidencia.
Tres revisiones independientes por IA en dos vueltas, enlazadas en el [índice](https://github.com/alandaitch/stanley-corank3/blob/dd05008679d929912f42556ac167b2c1488ead71/avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_22.md).
[Suavizado](https://github.com/alandaitch/stanley-corank3/blob/dd05008679d929912f42556ac167b2c1488ead71/avances-2026-12-07/dos-pesos-mixtos/SUAVIZADO_POR_COLORES.md) extiende la interpolación a varios colores con hipótesis de frecuencia.
Prueba candidata a mano con dos vueltas de revisión por IA.
La decimocuarta tanda conserva dos entradas.
No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 26 de diciembre de 2026, decimosexta tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumió una entrada del 26 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 26 de diciembre de 2026. Incrementos, iniciales valuadas, bases y prefijos (bba84bf)

[Índice y revisiones](https://github.com/alandaitch/stanley-corank3/blob/bba84bf8d6c6bb66958170cdb1c0702dcb516f00/avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_22.md).
El [reparto conjunto](https://github.com/alandaitch/stanley-corank3/blob/bba84bf8d6c6bb66958170cdb1c0702dcb516f00/avances-2026-12-07/dos-pesos-mixtos/REPARTO_GLOBAL_DE_INCREMENTOS.md) trata dos pesos sin cota relativa cuando hay suficientes centros y se cumplen las condiciones de incidencia del §1.
La [clasificación valuada](https://github.com/alandaitch/stanley-corank3/blob/bba84bf8d6c6bb66958170cdb1c0702dcb516f00/avances-2026-12-07/dos-pesos-mixtos/REDUCCION_VALUADA.md) determina los grados para iniciales puras del problema binario.
Las [bases monomiales](https://github.com/alandaitch/stanley-corank3/blob/bba84bf8d6c6bb66958170cdb1c0702dcb516f00/avances-2026-12-07/dos-pesos-mixtos/BASES_POR_DOS_BLOQUES.md) se transmiten por pelado real y por pegado de dos caras con hipótesis locales.
Los [prefijos dobles](https://github.com/alandaitch/stanley-corank3/blob/bba84bf8d6c6bb66958170cdb1c0702dcb516f00/avances-2026-12-07/dos-pesos-mixtos/PREFIJOS_DOBLES.md) adaptan dos cadenas a las paredes de dos puntos de pesos propios.
Pruebas candidatas a mano con dos vueltas de revisión independiente por IA.
La decimotercera tanda conserva tres entradas.
No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 26 de diciembre de 2026, decimoséptima tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumieron tres entradas del 26 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 26 de diciembre de 2026. Redes oblicuas, ciclos y máscaras (25fa2cb)

[Redes oblicuas](https://github.com/alandaitch/stanley-corank3/blob/25fa2cbf060113f74244c5bc4e8dce63a7759fca/avances-2026-12-07/dos-pesos-mixtos/REDES_OBLICUAS.md) admite particiones convexas con el perfil pedido.
[Ciclos](https://github.com/alandaitch/stanley-corank3/blob/25fa2cbf060113f74244c5bc4e8dce63a7759fca/avances-2026-12-07/dos-pesos-mixtos/CICLOS_CANONICOS.md) permite grafos sin dibujo.
[Máscaras](https://github.com/alandaitch/stanley-corank3/blob/25fa2cbf060113f74244c5bc4e8dce63a7759fca/avances-2026-12-07/dos-pesos-mixtos/MASCARAS_POR_NIVEL.md) reduce a 128 K² el umbral de Rectas acotadas por color.
Pruebas candidatas a mano con dos vueltas por IA.
La decimosexta tanda conserva una entrada.
No hay prueba general. Ningún humano revisó este texto.

### 26 de diciembre de 2026. Crecimiento y reconocimiento de polígonos (cd25cbc)

[Tres caminos](https://github.com/alandaitch/stanley-corank3/blob/cd25cbc62230c3c416b410f0fa4cfaae42f313a0/avances-2026-12-07/dos-pesos-mixtos/INSERCION_POR_TRES_CAMINOS.md) da inserciones de peso libre y Rayos de polígonos caracteriza los sitios admisibles.
Criterios candidatos a mano, complemento finito por cómputo y dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 26 de diciembre de 2026. Polígonos y tres centros independientes (a2c9faa)

[Polígonos truncados](https://github.com/alandaitch/stanley-corank3/blob/a2c9faa673e041ea55b81a16c7ad5d01294f9339/avances-2026-12-07/dos-pesos-mixtos/POLIGONOS_TRUNCADOS.md) da cajas para las ausencias de un ideal puro.
[Primer piso en grupos](https://github.com/alandaitch/stanley-corank3/blob/a2c9faa673e041ea55b81a16c7ad5d01294f9339/avances-2026-12-07/dos-pesos-mixtos/PRIMER_PISO_EN_GRUPOS.md) cubre tres centros de pesos propios bajo las hipótesis de su §4.
[Dos extremos de saltos](https://github.com/alandaitch/stanley-corank3/blob/a2c9faa673e041ea55b81a16c7ad5d01294f9339/avances-2026-12-07/dos-pesos-mixtos/DOS_EXTREMOS_DE_SALTOS.md) admite la extracción simultánea de dos listas de rayos.
Pruebas candidatas. Usan cómputo la segunda y un límite de la primera. Dos vueltas de revisión por IA.
La decimoquinta tanda conserva dos entradas.
No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 26 de diciembre de 2026, decimoctava tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumieron dos entradas del 26 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 26 de diciembre de 2026. Inserciones y obstrucción de árboles (ff6cbe5)

[Triángulos vacíos](https://github.com/alandaitch/stanley-corank3/blob/ff6cbe56f081a17bc4fc91059c0a910a6b9024c5/avances-2026-12-07/dos-pesos-mixtos/TRIANGULOS_VACIOS.md), [Contactos](https://github.com/alandaitch/stanley-corank3/blob/ff6cbe56f081a17bc4fc91059c0a910a6b9024c5/avances-2026-12-07/dos-pesos-mixtos/INSERCION_POR_CONTACTOS.md) y [Circuitos](https://github.com/alandaitch/stanley-corank3/blob/ff6cbe56f081a17bc4fc91059c0a910a6b9024c5/avances-2026-12-07/dos-pesos-mixtos/INSERCION_POR_CICLOS.md) dan criterios de inserción de peso libre.
[Árboles](https://github.com/alandaitch/stanley-corank3/blob/ff6cbe56f081a17bc4fc91059c0a910a6b9024c5/avances-2026-12-07/dos-pesos-mixtos/OBSTRUCCION_DE_ARBOLES.md) descarta una única plantilla marcada para todos los pesos en Fano.
Pruebas candidatas a mano con dos vueltas por IA.
La decimoséptima tanda conserva tres entradas.
No hay prueba general. Ningún humano revisó este texto.

### 26 de diciembre de 2026. Tres flujos, recta larga y losa inicial (410150f)

[Flujos de caras](https://github.com/alandaitch/stanley-corank3/blob/410150f352ebd342f238bf914c258a4395eb952a/avances-2026-12-07/dos-pesos-mixtos/FLUJOS_DE_CARAS.md) da un criterio equivalente por cortes en un disco. Dos familias adicionales en el relevo.
Pruebas candidatas a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 26 de diciembre de 2026, decimonovena tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumieron ocho entradas del 20 y 21 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 21 de diciembre de 2026. Con la pareja pesada alta, dos pasos alcanzan (4955bdf)

Teorema A, a mano más cómputo: si la pareja pesada de W_c tiene y ≥ c-3, toda disposición de W_{c-2} con continuación llega a W_c en dos pasos. Lema I: una letra suelta más pesada que las anteriores cambia de lugar con la más pesada de ellas. Lema E: estructura de una disposición sin continuación. Consecuencia 12: en una falla de dos pasos, toda continuación está rodeada por letras pesadas, e y ≤ c-4. Revisión independiente por IA: no halló errores en las pruebas; siete objeciones, aplicadas. Nota: `avances-2026-12-07/dos-pesos-mixtos/DOS_PASOS_PAREJA_ALTA.md`. No hay prueba general. Ningún humano revisó este texto.

### 21 de diciembre de 2026. Tres pasos con a lo sumo dos parejas (d54dad9)

Teorema T, a mano más cómputo: si W_{c-2} no tiene parejas y W_{c-1} y W_c tienen a lo sumo dos, toda disposición de W_{c-3} llega a W_c en tres pasos. Lema H: una letra suelta entra en una cadena por un hilo de servidores. Proposición R: quitar letras genéricas reduce a casos irreducibles; la base son 17 712 casos con c ≤ 11. Consecuencia 9: en un primer prefijo malo con la cima en dos ternas, W_{c-1} tiene tres parejas o más, o tiene dos y W_{c-2} tiene alguna. Teorema T′: tres parejas arriba y a lo sumo una en el medio; base de 8880 casos. Revisión independiente por IA: repitió las dos bases con programas propios; 14 objeciones, aplicadas. Nota: `avances-2026-12-07/dos-pesos-mixtos/TRES_PASOS_DOS_PAREJAS.md`. No hay prueba general. Ningún humano revisó este texto.

### 20 de diciembre de 2026. Una suelta por palabra no alcanza sin la geometría (4fdd463)

El enunciado «si cada palabra tiene una letra suelta, hay cadena» es falso sin geometría, con nueve letras. Hay una sucesión sin cadena de dominancia de un lado y otra sin cadena con pesos casi iguales concretos. Ninguna viene de un sistema de ternas: no refutan T3-D ni la cima llena. Una prueba de la cima llena debe usar la geometría. Asistido por cómputo, exhaustivo. Una revisión independiente por IA lo repitió con programa propio en los dos sentidos; cinco objeciones, aplicadas. Nota: `avances-2026-12-07/dos-pesos-mixtos/SUELTAS_SIN_GEOMETRIA.md`. No hay prueba general. Ningún humano revisó este texto.

### 20 de diciembre de 2026. Listas universales para el lema de tres pasos (66349c3)

Proposición U, a mano: si la palabra W_{c-2} no tiene parejas, toda disposición de W_{c-3} continúa en la lista de las letras en orden creciente con la letra c-3 en cualquier lugar. Entonces el lema de tres pasos pide solo una cadena desde alguna de esas listas, sin mirar W_{c-3}. Hasta c = 10 las fallas de dos pasos están en 42 ternas de palabras, y en las 42 hay cadena: el lema de tres pasos con dos parejas hasta c = 10 sale del recorrido de dos pasos y de 42 cadenas. Queda la Pregunta U, restringida a las ternas de palabras con fallas; sin esa restricción es falsa con c = 8. Octava ronda de revisión por IA: cuatro objeciones, una alta, corregidas. Nota: `avances-2026-12-07/dos-pesos-mixtos/ONCE_PUNTOS_POR_CAPAS.md`, §7. No hay prueba general. Ningún humano revisó este texto.

### 20 de diciembre de 2026. Con una pareja en la palabra del medio, dos pasos alcanzan (0363bc2)

Lema S′, a mano: si la palabra de arriba tiene exactamente dos parejas y la anterior tiene exactamente una, toda disposición de dos palabras antes llega arriba en dos pasos. Con el Lema S de la entrada de abajo: en un primer prefijo malo con la cima en exactamente dos ternas, el punto anterior a la cima cierra al menos dos ternas. Queda abierto el caso con dos parejas o más en la palabra anterior; ahí dos pasos no alcanzan. Séptima ronda de revisión por IA: programó la construcción desde el texto hasta c = 7, con las mismas cuentas; tres objeciones, corregidas. Nota: `avances-2026-12-07/dos-pesos-mixtos/ONCE_PUNTOS_POR_CAPAS.md`, §7. No hay prueba general. Ningún humano revisó este texto.

### 20 de diciembre de 2026. Con la palabra del medio sin parejas, dos pasos alcanzan (8bcc75a)

Lema S, a mano: si la palabra de arriba tiene exactamente dos parejas y la anterior no tiene ninguna, toda disposición de dos palabras antes llega arriba en dos pasos. Entonces, en un primer prefijo malo con la cima en exactamente dos ternas, el punto anterior a la cima cierra alguna terna. Dato sin prueba: con una sola pareja en la palabra anterior tampoco hay fallas de dos pasos hasta c = 10. Límite: con tres parejas arriba y una pareja en la palabra anterior hay disposiciones sin cadena desde c = 6. Sexta ronda de revisión por IA, con búsqueda propia hasta c = 8; cinco objeciones menores, corregidas. Nota: `avances-2026-12-07/dos-pesos-mixtos/ONCE_PUNTOS_POR_CAPAS.md`, §7. No hay prueba general. Ningún humano revisó este texto.

### 20 de diciembre de 2026. La conjetura de las dos parejas es falsa con c = 10 (4045d27)

Corrige la entrada de abajo (b2cea48). Con c = 10 hay 9744 fallas de dos pasos con dos parejas: las 9600 de la familia F y 144 más. Las 144 tienen W_8 sin parejas, W_9 con {1,4},{5,6} o {0,4},{5,6}, y W_10 con {0,1},{2,3}. Tienen tres comprobaciones: un control nuevo, las funciones del control del puente y un programa propio del revisor. El lema de tres pasos con dos parejas sigue sin fallas hasta c = 10 (455 904 casos); queda como pregunta para todo c. El recorrido completo de c = 10 tiene un solo programa. Nota: `avances-2026-12-07/dos-pesos-mixtos/ONCE_PUNTOS_POR_CAPAS.md`, §7. No hay prueba general. Ningún humano revisó este texto.

### 20 de diciembre de 2026. Dos parejas no separadas por la cima siempre continúan (b2cea48)

Lema P, a mano: si la palabra de arriba tiene exactamente dos parejas, no separadas por peso, toda disposición anterior continúa. Entonces la cima de un primer prefijo malo está en tres ternas o más, o en dos ternas de parejas separadas. Dato hasta c = 9: las fallas de dos pasos con dos parejas son una familia exacta. Reducción, a mano: si lo es para todo c, vale un lema de tres pasos; queda como conjetura. Corrección del mismo día: esa conjetura es falsa con c = 10; ver la entrada de arriba. Quinta ronda de revisión por IA, sin discrepancias. Nota: `avances-2026-12-07/dos-pesos-mixtos/ONCE_PUNTOS_POR_CAPAS.md`, §7. No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 26 de diciembre de 2026, vigésima tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumieron cinco entradas del 19 y 20 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 20 de diciembre de 2026. Monotonía de la cima; dos pasos no alcanzan (9659bde)

Lema C, a mano: quitar ternas por el punto más pesado conserva los sistemas buenos. Las cimas malas de una fila forman una familia cerrada hacia arriba. Buscar sistemas malos mínimos de 12 puntos pide solo cimas maximales: una muestra de 2303 filas buenas de 11 puntos y 129 868 cimas no dio ninguno. Segundo intento fallido: un lema de dos pasos con dos parejas arriba es falso desde 8 puntos. Cuarta ronda de revisión por IA, sin discrepancias. Este cuerpo resume desde hoy cinco entradas largas; su texto completo está en `avances-2026-12-07/PR2_ENTRADAS_RESUMIDAS.md`. Nota: `avances-2026-12-07/dos-pesos-mixtos/ONCE_PUNTOS_POR_CAPAS.md`, §5 y §7. No hay prueba general. Ningún humano revisó este texto.

### 20 de diciembre de 2026. La Conjetura M es falsa con 11 puntos (c3e332b)

Clasificación de 11 puntos por capas: 21 687 827 sistemas malos mínimos, todos con la cima llena. M falla en 59 762 casos. Lema R: la criticidad se reduce a los sistemas malos mínimos; con 12 puntos vale fuera de ellos. Tres rondas de revisión por IA. [Nota](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/ONCE_PUNTOS_POR_CAPAS.md). No hay prueba general. Ningún humano revisó este texto.

### 20 de diciembre de 2026. Comprobar que un punto movido alcanza en todo sistema de 10 puntos (cb55928)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/B3_DIEZ_PUNTOS.md). Con dos lados, un punto movido alcanza en los 4 392 750 641 sistemas. B₃ con 10 puntos ya estaba (30 de noviembre). Revisión por IA. No hay prueba general. Ningún humano revisó este texto.

### 20 de diciembre de 2026. Clasificar todos los sistemas de 10 puntos por capas en el modelo de un lado (438ea88)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DIEZ_PUNTOS_POR_CAPAS.md). Ningún sistema de 10 puntos es malo mínimo. La Conjetura M y T3-D de un lado valen hasta 10 puntos. Asistido por cómputo, con revisión por IA. No hay prueba general. Ningún humano revisó este texto.

### 19 de diciembre de 2026. Usar filas sueltas como conectores en cuatro familias de pesos (0a51a12)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/FILAS_SUELTAS.md). Una clase de a puntos de peso común admite S puntos de pesos cualesquiera si a ≥ 6S+4. Revisión independiente por IA. Ningún humano revisó este texto.

## Entradas resumidas el 26 de diciembre de 2026, vigésima primera tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumieron once entradas del 19 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 19 de diciembre de 2026. Delimitar la extensión de G1 cuando hay parejas (ed58db5)

Una sola pareja puede impedir extender la pila dada de la Proposición 5. Se prueba el ejemplo de nueve puntos y un criterio exacto para la construcción por apertura. G1 sigue abierta. Revisión independiente por IA. [Nota](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/G1_PAREJAS.md). No hay prueba general. Ningún humano revisó este texto.

### 19 de diciembre de 2026. Probar la NP-completitud del orden por peso con entrada binaria (e095d92)

Criterio exacto para seis filas de Fano con cualquier cantidad de aislados livianos. Decidir si el orden puro admite pila es NP-completo incluso con pesos distintos y Fano más aislados. En esta última familia hay pila con orden libre. Prueba a mano con dos revisiones por IA. [Nota](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/FANO_AISLADOS.md). No hay prueba general. Ningún humano revisó este texto.

### 19 de diciembre de 2026. Clasificar el orden puro con ocho puntos y pesos arbitrarios (162a92b)

Entre 231 577 sistemas solo 30 pueden fallar. Se decide cada peso con seis condiciones para una letra liviana. Prueba local a mano y clasificación asistida con dos recorridos independientes. Una cima no llena ya falla con ocho puntos para pesos concretos. [Nota](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/OCHO_CORTES.md). No hay prueba general. Ningún humano revisó este texto.

### 19 de diciembre de 2026. Clasificar el orden puro hasta siete puntos para todo peso (0436c76)

Prueba a mano de C7, con empates y pesos arbitrarios ordenados. Entre 5596 sistemas de siete puntos solo seis pueden fallar. Se da la condición exacta. La clasificación usa cómputo y tiene revisión independiente por IA. [Nota](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/FANO_CORTES.md). No hay prueba general. Ningún humano revisó este texto.

### 19 de diciembre de 2026. Decidir el lema local de las palabras sin parejas (72cf16d)

Una palabra intermedia libre no siempre extiende una pila dada de un lado. Ejemplo a mano de 18 puntos. Dos palabras libres seguidas permiten unir cualesquiera dos disposiciones. No decide D2. Revisión independiente por IA. [Nota](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DOS_SUELTAS.md). No hay prueba general. Ningún humano revisó este texto.

### 19 de diciembre de 2026. Quitar la cota sobre la base en el Teorema L (2e7c566)

Para rectas de hasta tres puntos basta que las sumas de igual tamaño respeten el orden lexicográfico débil. Esto admite desvíos superincrecientes sobre cualquier base que dé pesos positivos. Prueba a mano con revisión independiente por IA y control de 58 100 pilas. [Nota](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/BASE_LIBRE.md). No hay prueba general. Ningún humano revisó este texto.

### 19 de diciembre de 2026. Actualizar en la tabla de la raíz la fila de T3 con la regla R1 (2546f61)

Nota: `avances-2026-12-07/dos-pesos-mixtos/DOMINANCIA_DE_UN_LADO.md`. Entrada resumida el 22 de diciembre de 2026, por el tope de tamaño del cuerpo. Texto completo: `avances-2026-12-07/PR2_ENTRADAS_RESUMIDAS.md`. No hay prueba general. Ningún humano revisó este texto.

### 19 de diciembre de 2026. Agregar la prueba dirigida de la Pregunta D2 con 10 puntos (0574a8b)

[Puente con T3 y dominancia de un lado](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DOMINANCIA_DE_UN_LADO.md), §8. Dato: cada sistema malo de 9 puntos más un punto nuevo, aislado o en una terna, dentro de su primer prefijo malo. Son 153 885 sistemas de 10 puntos y todos admiten pila de un lado. [Control](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_d2_diez.py) y [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_d2_diez.log). Ningún revisor repitió el dato.

No hay prueba general. Ningún humano revisó este texto.

### 19 de diciembre de 2026. Dar la forma equivalente de la Pregunta D2 y su relación con la Pregunta Z (581dc59)

Nota: `avances-2026-12-07/dos-pesos-mixtos/DOMINANCIA_DE_UN_LADO.md`. Entrada resumida el 22 de diciembre de 2026, por el tope de tamaño del cuerpo. Texto completo: `avances-2026-12-07/PR2_ENTRADAS_RESUMIDAS.md`. No hay prueba general. Ningún humano revisó este texto.

### 19 de diciembre de 2026. Reducir la Pregunta G1 a los sistemas malos mínimos y enunciar la Pregunta D2 (60679e8)

Nota: `avances-2026-12-07/dos-pesos-mixtos/DOMINANCIA_DE_UN_LADO.md`. Entrada resumida el 22 de diciembre de 2026, por el tope de tamaño del cuerpo. Texto completo: `avances-2026-12-07/PR2_ENTRADAS_RESUMIDAS.md`. No hay prueba general. Ningún humano revisó este texto.

### 19 de diciembre de 2026. Probar otro caso de la Pregunta G1: el punto siguiente a b (8812c35)

[Puente con T3 y dominancia de un lado](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DOMINANCIA_DE_UN_LADO.md), §6, Proposición 5, a mano. Es el espejo de la Proposición 4. La Pregunta G1 sigue abierta. [Control](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_prop_cinco.py), [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_prop_cinco.log) y [octava pasada de revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOMINANCIA_DE_UN_LADO.md): correcto con cambios menores.

No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 29 de diciembre de 2026, vigésima segunda tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumieron dieciséis entradas del 13 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 13 de diciembre de 2026. Estado y próximos pasos (30b5491)

[Prompt de continuidad](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_13.md) con los resultados, los controles reproducibles y dos vías abiertas. El [lema de las once unidades](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CARA_RESERVADA.md) resuelve la necesidad de las tres cuadrículas con m = 13. No se auditó el resto de esa base. El Teorema 4 sigue en m ≤ 12. La decisión de ampliarlo corresponde a Alan. No se lanzó m = 14. No se obtuvo la demostración general. Las revisiones fueron de instancias de Codex. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Cualquier rayo final (67fecfc)

[Extensión del criterio y corolario sin tamaño mínimo](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/FINAL_RAYOS.md). Con 3 ≤ H ≤ g₂ + 1 basta que un rayo final de índice al menos tres tenga prefijo regular inicial de a lo sumo un nivel. Dos instancias revisaron el cambio de rayo. En la familia de dos verticales elegir un rayo unitario reduce el presupuesto de 3q(q−1)/2 a q²−1. El caso general sigue abierto. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Crédito para el tablero de rayos (1d11f54)

[Prueba a mano](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CREDITO_RAYOS.md) de un criterio para un peso excepcional. El nuevo algoritmo acota por O(h^{3/2}) el desperdicio regular atribuible a los h huecos. Con e rectas exteriores y v = √e ≥ 144, basta H ≤ v + 1 y g₂ − g₄ ≤ v/12. [Revisión de las ofertas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CREDITO_VIDA.md) y [revisión del presupuesto](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CREDITO_FLUJO.md). [Control por programa](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/credito_rayos.py) de 222 ideales completos. Sigue pendiente H sin hipótesis. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Reservar capas para un peso excepcional (39476cb)

[Prueba a mano del criterio (M) y (R)](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CAPAS_RAYOS.md). Con el recorte del tercer rayo, basta el margen (M) cuando corresponde. [Control de la primera cadena](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CAPAS_RAYOS.md) y [otra revisión de la serie y las incidencias](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CUADRANTES.md). En cuatro grupos de 29 fallan todos los recortes. Allí H ya se obtiene por el Teorema 10 de RY. Sigue pendiente H sin hipótesis. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Rayos largos al final de dos listas (05aab02)

[Prueba a mano para cualquier cantidad de exteriores](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/SUFIJO_RAYOS.md), con un solo rayo no unitario por centro o con las condiciones de orden de la nota. [Revisión y seis ideales completos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_SUFIJO_RAYOS.md). Por separado se reconstruyeron [5.352 ideales de las tablas de nueve](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/NUEVE_EXTERIORES.md) con pesos concretos. Pasaron cierre, pureza y los histogramas formales de 22.830.602 monomios. No se afirma el caso general. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Nueve exteriores y una pared lateral (7780317)

El [pegado perpendicular](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/PARED_LATERAL.md) elimina la cota sobre la masa de la recta. [Prueba asistida hasta nueve exteriores](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/NUEVE_EXTERIORES.md) con peso común fuera, pesos propios sobre la recta y rayos de hasta tres puntos. Las 48 familias que resistían las columnas separadas quedaron incluidas en una sola construcción. La [revisión independiente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_COLUMNAS_NUEVE.md) controló las 2.676 tablas, con 196.176 transiciones de prefijo y 72.252 inclusiones. No se cambia el Teorema 4. El caso general sigue abierto. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Pivotes previos a la pila exterior (fab42e2)

[Lema de unión y familia de nueve](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/PIVOTES_NUEVE.md). El ejemplo que impedía la tabla por columnas y la cadena de dos brazos admite otra construcción para todos los pesos de la recta. Se anteponen centros con un solo par o una sola terna y se reagrupan las entradas de base cero. [Control de los 120 órdenes](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_REPARACION_NUEVE.md) y [revisión de las dos ramas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_NUEVE_PIVOTES.md). Quedan abiertos otros casos de nueve exteriores. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Hasta ocho exteriores de peso común (386ccf7)

[Prueba asistida](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/OCHO_EXTERIORES.md) para rayos de hasta tres puntos exteriores y pesos arbitrarios en la recta. Tras las dos listas queda una anticadena de tres perfiles. Se comprueban [219 tablas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/segmentos/columnas_ocho.txt) y se descarta a mano por paridad el único multiconjunto restante. [Revisión independiente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_OCHO.md). Se documentan dos intentos previos y un obstáculo en nueve exteriores a los dos métodos sin cambios. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Rayos de cualquier tamaño (78055e9)

[Prueba a mano](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/COLUMNAS_RAYOS.md) para pesos arbitrarios sobre una recta y peso común en el exterior. Se permiten hasta dos columnas no binarias sin otra condición. Cuenta una por centro con algún rayo de al menos tres puntos y una por recta larga enteramente exterior. También se dan criterios de saltos para más columnas y un lema de flujo para cualquier tramo binario. [Revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_COLUMNAS_RAYOS.md) y [segunda lectura del corolario](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_COLUMNAS_RAYOS_5.md). El caso general sigue abierto. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Tres grupos y tres brazos (e531392)

[Prueba a mano](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TRES_GRUPOS.md) bajo las hipótesis de orden, incidencia y caras de la nota. Admite pesos propios en tres grupos sin ternas arcoíris y ciertos descuentos cuando las hay. Para peso común en los tres grupos ya se conocía la conclusión por TRES_MAS_UNO. La [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRES_GRUPOS.md) incluyó 33 ideales completos y 147.788 monomios. No se afirma el caso general. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Pesos arbitrarios en una recta (52bfa80)

[Prueba a mano](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/RECTA_PERFILES.md) para peso común fuera de la recta y rayos de hasta tres exteriores. Basta una cadena de perfiles livianos o dos cadenas para todos los puntos de la recta. En particular cubre hasta siete exteriores con esos rayos. Se registran el intento fallido con una lista y la obstrucción de ocho al método de dos listas. [Revisión independiente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_RECTA_PERFILES.md) y [control por copias](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CONTROL_RECTA_PERFILES.md). El caso general sigue abierto. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Dos caras en el mismo ideal (0028e85)

Para $v\ge200$, [dos caras completas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DOS_CARAS_GRANDES.md) existen exactamente si $K\le v-3$ o si $K=v-2$ y las demás rectas son pares. Vale C2 sin pavimento con al menos una omisión en ese rango. La prueba es a mano desde 4096. El [control independiente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOS_CARAS.md) abarcó 802.050.067 ternas numéricas para el tramo finito. El [contraejemplo en diez puntos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/C2_DIEZ.md) descarta el enunciado abstracto de C2 sin pavimento. El par de filas no es realizable en ese espacio. No refuta Stanley. Ningún humano revisó este texto.

### 13 de diciembre de 2026. La mezcla admite rectas monocromas arbitrarias (26381c1)

[Corolario revisado](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/MEZCLA_SIN_PAVIMENTO.md) para los tipos $(3,1),(2,2),(2,1),(1,2)$ con $H_3,C\ge1$, $w\ge a$, todo $n$ y $2\le m\le12$. F′ cubre los dos bordes de una cuadrícula única para todo tamaño. La prueba hereda el cómputo de F′ y el de la base anterior. La [segunda revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CARA_COMPLETA_Y_MEZCLA.md) incluye los dos ejes partidos de $m=11$. El Teorema 4 conserva su enunciado. Sigue abierto el caso general. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Conjetura auxiliar F′ para todo tamaño (4fc2c82)

[Teorema de la cara completa](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CARA_COMPLETA.md). Todo espacio simple de rango tres admite para su dual un ideal puro con la cara entera. Es una prueba asistida por cómputo. En el tramo finito, la [revisión independiente por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CARA_COMPLETA.md) reconstruyó 482 ideales y cubrió 36.020.477 cuádruplas de parámetros con otro programa. Desde 1024 puntos la prueba es a mano. Ningún humano revisó este texto. El caso general con pesos arbitrarios sigue abierto.

### 13 de diciembre de 2026. Cara completa desde 1024 puntos (b0907a5)

[Prueba a mano de F′ para espacios grandes](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/PISOS_CARA.md) y [revisión por otra instancia de Codex](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_PISOS_CARA.md). Los pisos de espesores 2 y 4 cubren también el caso de pocas rectas. Se comprobaron por separado 17 ideales mediante intervalos. Ningún humano revisó este texto. Sigue abierto Stanley en corrango tres en general.

### 13 de diciembre de 2026. Unidades para los tres vectores de la base (37ebb5e)

Ningún humano revisó este texto. **El Teorema 4 sigue en $m\le12$. El caso general sigue abierto.**

- **Probado a mano.** El [lema de la cara reservada](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CARA_RESERVADA.md) da todas las unidades si hay al menos $3v-8$ rectas sobre $v$ puntos. En particular cubre cada realización de los tres vectores pendientes de $m=13$. El corolario permite también rectas largas en $Q$ en esos tres vectores. [Revisión independiente por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CARA_RESERVADA.md).
- **Comprobado.** El [control independiente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CONTROL_CUADRICULAS_M13.md) valida las tres cuadrículas con (R3″) y reconstruye 30 ideales de ejemplo. Tres geometrías quedan por debajo del umbral de UNIDADES. No se auditó aquí el resto de la base. Alan decide si se amplía el enunciado.

## Entradas resumidas el 29 de diciembre de 2026, vigésima tercera tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumieron veintiséis entradas del 13 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 13 de diciembre de 2026. Arrancar el llenado con parejas de columnas de igual coste (298fa31)

[Intervalo inicial y parejas de columnas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/ARRANQUE_HUECOS.md). Criterio a mano con F ≥ 100n cuando abundan perfiles cercanos de coste común y se cumplen las cotas de §1. Incluye una familia realizable. Otra instancia de Codex revisó la prueba. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Acotar las tres clases pendientes para las ternas arcoíris (2e54426)

[Tamaños de tres clases](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/ARCOIRIS_TAMANOS.md). Sin exigir rango tres en la clase mayor, el método acota los tres tamaños todavía pendientes y cubre también el caso en que el peso medio no supera el doble del menor. Revisión independiente por otra instancia de Codex. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Acotar el cociente de pesos pendiente en la mezcla arcoíris (209fec9)

[Umbral arcoíris](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/ARCOIRIS_UMBRAL.md). Para tres clases y ternas arcoíris con la mayor de rango tres se reduce el tramo pendiente al techo del cociente mayor a medio entre 3 y 1023. Se acotan dos tamaños. Prueba revisada por otra instancia de Codex. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Probar a mano el caso de dos centros con restantes de hasta cuatro (9a0425b)

[Dos centros y restantes de hasta cuatro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CUATRO_BORDES.md). Probado a mano. Pesos propios arbitrarios en los centros y peso común fuera. Se incluyen las rectas de cuatro puntos que evitan ambos centros y se prescinde del cálculo anterior para ternas. Revisión independiente por otra instancia de Codex, incluida la reducción de §7. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Pegar H con una pared de ternas y arista controlada (621e3b3)

[Ternas junto a H](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TERNAS_H.md). Dos excepciones. Los rayos de q fuera de pq contienen hasta tres ordinarios. Basta que la cantidad de ordinarios de pq no supere el cuarto tamaño por p. No se restringen las rectas que evitan ambos centros. Revisión independiente por otra instancia de Codex. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Continuar las columnas con dos huecos entre franjas (72c7c69)

[Cruce de franjas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CRUCE_HUECOS.md). Otra cota suficiente para el caso de una recta con pesos propios y hasta tres exteriores de peso común por recta. Alcanza n ≥ 56(L+2)^(3/2)+1. Se prueba a mano y se revisó en otra instancia de Codex. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Permitir recta final ficticia de dos en la pila arcoíris (9927634)

[Tablero hasta masa dos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TABLERO_DOS.md). Con pesos a ≤ b y una tercera clase de peso libre, basta por ejemplo que las rectas internas de la clase de peso b tengan a lo sumo 2+2⌊b/a⌋ puntos. Se mantienen las ternas arcoíris como únicas mixtas largas. Revisión independiente por otra instancia de Codex. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Construir prefijos con dos huecos para columnas de pares y ternas (a34fbd1)

[Dos huecos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/VIAJE_HUECOS.md). Prueba a mano para una recta de pesos propios y n exteriores de peso común. Se requieren hasta tres exteriores por recta y n ≥ 8L(L+2)+1. L cuenta los rayos no unitarios del centro que más tiene. Revisión independiente por otra instancia de Codex. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Pegar dos pesos excepcionales con pares y ternas fuera de ambos (010e67d)

[Dos bordes](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DOS_BORDES.md). Probado con asistencia de cómputo para dos pesos excepcionales si las rectas que evitan ambos centros tienen hasta tres puntos. No se acotan las rectas por los centros. Otra instancia de Codex revisó la prueba y reprodujo el control. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Insertar centros sucesivos con pesos controlados después de H (42cb38e)

[Inserción de varios centros](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/MASAS_H.md). Pueden ser no colineales. Para dos centros basta que uno pese al menos (h−1)w, donde h es el mayor número de ordinarios en un rayo del otro fuera de la recta común. Revisión independiente por otra instancia de Codex. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Probar el caso arcoíris hasta el doble del peso medio (b1b86f4)

[Tres clases con ternas arcoíris](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/ARCOIRIS_DOBLE.md). Probado con cualquier geometría interna si el peso mayor no supera el doble del medio. Otra instancia de Codex revisó la demostración y las 35 entradas de la tabla. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Girar piezas exteriores con tres clases y ternas arcoíris (10a2623)

[Giro y primer piso libre](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/GIRO_EXTERIORES.md). Prueba para tres clases bajo dos criterios de niveles. Revisión independiente por otra instancia de Codex. Hay 48 ejemplos comprobados por separado. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Pegar una segunda pared al certificado de H (8dac4d0)

[Segunda pared](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/PARED_H.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_PARED_H.md). Prueba que usa el cierre asistido de H. Para dos pesos excepcionales arbitrarios basta que las rectas por uno de los dos puntos, fuera de la común, tengan a lo sumo dos ordinarios. Se admite también una recta de centros bajo las condiciones de §3. No se resolvieron dos excepciones generales. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Descartar una regla de extremos para tres bloques pesados (74af2ca)

[Tres bloques pesados](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TRES_BLOQUES.md). La exigencia de mantener dos extremos pesados en cada fila puede fallar aun limitando las ternas por punto a tres. Se fija el primer pivote de peso máximo. La misma familia admite una pila con otro orden de bloques. La revisión fue independiente. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Separar saltos repetidos en bandas mediante mayoración (f22f8e2)

[Bandas de saltos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/BANDAS_SALTOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_BANDAS_SALTOS.md). Prueba a mano para la tabla de una recta con pesos arbitrarios y exteriores de peso común. El criterio admite saltos repetidos sin umbral de tamaño si se separan los de cada columna. Quedan fuera bandas con dos saltos de la misma columna. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Cerrar H en todo tamaño mediante desigualdades enteras (891366d)

**H en todo tamaño.** [Prueba asistida por computadora](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CIERRE_H.md), [revisión matemática](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CIERRE_H.md) y [auditoría del programa](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CIERRE_PROGRAMA.md). En toda simplificación de rango tres se admite un punto de peso propio arbitrario y todos los demás de un mismo peso arbitrario. Se probaron cotas para un supuesto fallo y se descartaron las condiciones enteras restantes. Dos programas coincidieron en 13.529.095 y 23.738.536 comparaciones finales. No son conteos de matroides. Las revisiones son de otras instancias de Codex. Quedan abiertos los pesos generales en corrango tres y la conjetura completa. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Tratar ternas arcoíris mediante una pila intercalada (4f5b671)

[Pila intercalada](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/PILA_ARCOIRIS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_PILA_ARCOIRIS.md). Prueba a mano para tres clases cuando las únicas rectas mixtas no ordinarias son ternas arcoíris. Dos clases son arbitrarias. Para la tercera basta la cota sobre rectas internas o el criterio de bloques. Se comprobaron 60 ejemplos. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Caracterizar las tres paredes para todos los pesos (90c1008)

[Caracterización de tres paredes](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/NECESIDAD_TRES.md). Un núcleo uniforme admite las tres proyecciones para cada asignación de pesos si y solo si ninguna pareja pertenece a los tres emparejamientos. La aplicación a tres centros geométricos de 37cf74e ya tenía prueba en TRES_CENTROS_UNIVERSAL. Se precisa el antecedente. La obstrucción es de las proyecciones prescritas. Se revisó de forma independiente. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Cubrir ternas arcoíris con dos clases colineales (a7ce30b)

[Giro de dos rectas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/GIRO_DOS_RECTAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_GIRO_DOS_RECTAS.md). Prueba a mano para tres clases de peso constante, dos de ellas colineales por separado, si toda recta mixta de al menos tres puntos es una terna arcoíris. Incluye redes latinas completas. Se reprodujeron los controles de 59 ideales. Queda abierta la geometría general. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Encajar tres emparejamientos simultáneos en un núcleo uniforme (37cf74e)

[Tres emparejamientos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TRES_EMPAREJAMIENTOS.md) y [revisión independiente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRES_EMPAREJAMIENTOS.md). Prueba a mano. Tres centros independientes con un núcleo uniforme admiten pesos arbitrarios si cada recta no ordinaria contiene un centro y dos puntos del núcleo. Se controlan las tres proyecciones simultáneamente. El caso general sigue abierto. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Acotar los tamaños pendientes para un peso excepcional (a0c8444)

[Umbral efectivo para H](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/UMBRAL_H.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_UMBRAL_H.md). En el caso de un punto excepcional sobre un fondo de peso común, un fallo exigiría 4 ≤ J < 2025 y menos de 3J(J+1) puntos de fondo. J es la mediana de los tamaños del primer rayo y las dos mayores exteriores, menos dos. Es una reducción probada a mano. No se comprobaron todos esos tamaños. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Pegar parejas de pesos arbitrarios en la inducción por colores (4d93fc8)

[Reducción por pesos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REDUCCION_PESOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_REDUCCION_PESOS.md). Prueba a mano para agregar un color superior cuando cada recta mixta no trivial lleva un punto nuevo y dos anteriores, bajo las condiciones de la nota. Con base uniforme de dos pesos no se exige holgura en los emparejamientos. Se comprobaron 24 ejemplos por separado. Quedan abiertos los demás perfiles. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Retirar la mayor recta exterior del tablero de H (6e587b2)

[Cambio de tablero en H](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/EXTERIOR_H.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_EXTERIOR_H.md). Prueba a mano para un peso excepcional y un fondo de peso común si la segunda exterior tiene a lo sumo un punto más que el segundo rayo. Falta tratar dos exteriores largas. El caso general sigue abierto. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Probar una cota lineal para columnas con saltos repetidos (9bf5f7a)

[Cota lineal](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TABLA_GENERAL.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_TABLA_GENERAL.md). Prueba a mano para una recta de pesos arbitrarios con n exteriores de peso común. Si H suma las alturas de las columnas no binarias, basta n ≥ 100H. Se admiten saltos repetidos y rectas de cualquier tamaño. El resultado es parcial. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Delimitar la condición de prefijos para dos pesos exteriores (4c8764b)

[Obstrucción en posición general](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/OBSTRUCCION_GP.md). Prueba a mano y revisión independiente. Con 2k+1 exteriores de peso A y al menos 2k+2 de peso B falla exigir el mismo prefijo testigo en esta tabla. La familia tiene solución por dos listas. El caso general sigue abierto. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Cerrar H cuando la exterior máxima supera al segundo rayo a lo sumo en uno (926969b)

[Teorema a mano](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/SALIDAS_H.md) para todo tamaño y cualquier peso excepcional cuando H ≤ g₂ + 1. [Revisión independiente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_SALIDAS_H.md). Sigue pendiente tratar sin restricciones las exteriores mayores. Ningún humano revisó este texto.

## Entradas resumidas el 29 de diciembre de 2026, vigésima cuarta tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumieron treinta y dos entradas del 13 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 13 de diciembre de 2026. Separar secantes con varias marcas y conservar el orden del núcleo (33c6919)

[Marcas y secantes](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/MARCAS_LIVIANAS.md). Se admite cualquier número fijo de marcas con la proyección indicada si la suma de sus pesos salvo el máximo no supera el peso común, $K=o(n)$ y $SK=o(n)$. Para cuatro marcas de rango tres la proyección se obtiene en todo orden. [Revisión independiente por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_MARCAS_LIVIANAS.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Compartir reservas entre dos centros con tiempos cercanos (a0f2f0a)

[Reservas compartidas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/PAREJAS_RESERVAS.md) para rectas con hasta tres exteriores. Basta que $n$ sea suficientemente grande y $n\ge3p+12$, sin restringir las ternas enteramente exteriores. [Revisión independiente por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_PAREJAS_RESERVAS.md). Se agregó [otra revisión de los centros alternados](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CENTROS_ALTERNADOS_B.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Alternar los extremos para centros con emparejamientos arbitrarios (ea21517)

[Centros alternados](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CENTROS_ALTERNADOS.md). Si toda recta larga tiene un centro y dos puntos de un núcleo uniforme de pesos entre $l$ y $B$, se dan condiciones suficientes sobre los pesos de los centros. Para emparejamientos perfectos basta $4(B-l)$ salvo en un centro. [Revisión independiente por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CENTROS_ALTERNADOS.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Admitir tres excepciones de peso libre desde cierto tamaño (df2beec)

**Resultado parcial a mano**. [Tres puntos arbitrarios de peso propio y el resto de un mismo peso](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TRES_EXCEPCIONES.md). Vale en cualquier geometría para una cantidad suficientemente grande de puntos de peso común. El umbral es uniforme y queda sin calcular. Con los tres independientes y el máximo en uno de ellos, hay una proyección que cabe en todas las escaleras individuales. [Revisión independiente por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRES_EXCEPCIONES.md). [Continuidad](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_13.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Reservar una unidad antes de cada salto de los centros (d81b85a)

[Prueba por reservas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/RESERVAS_CENTROS.md) para una recta de centros de pesos arbitrarios. Con hasta tres exteriores por recta ajena basta $n\ge4p+12$, donde $p$ cuenta los centros con alguna terna y al menos dos rayos no unitarios. [Revisión independiente por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_RESERVAS_CENTROS.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Completar las tres paredes cuando quedan pocas rectas (a59127e)

[Prueba y alcance](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TRIANGULO_DISPERSO.md). Tres centros independientes. Si las rectas que los evitan son $o(n^2)$, la construcción funciona para $n$ suficientemente grande. [Revisión independiente por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRIANGULO_DISPERSO.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Preparar el primer piso del triángulo con pocas rectas restantes (81a1498)

[Prefijo del triángulo](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/PREFIJO_TRIANGULO.md). Bajo K = O(√e) y e = o(n²) se controla la tercera pared y queda margen en las frecuencias. El lema por sí solo no construye el resto de la pila. [Revisión independiente de IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_PREFIJO_TRIANGULO.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Tratar listas con igual cantidad de parejas sin controlar sus componentes (ee46116)

[Cuatro emparejamientos, §4.1](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CUATRO_CENTROS_PONDERADOS.md). Si son perfectos, basta que cada centro pese al menos el doble de la diferencia entre los pesos máximo y mínimo del núcleo. [Revisión del agregado](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CUATRO_CENTROS_PONDERADOS.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Dar cuatro tiempos a cada centro que usa varias rectas y alguna terna (43059cb)

[Cuatro tiempos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CUATRO_TIEMPOS.md). Con hasta tres exteriores por recta de fuera del eje, basta n ≥ 48p. Solo cuentan en p los centros con alguna terna y al menos dos rayos no unitarios. [Revisión independiente de IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CUATRO_TIEMPOS.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Usar dos caras para cuatro centros con núcleo uniforme ponderado (cdc1a81)

[Cuatro centros y núcleo uniforme ponderado](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CUATRO_CENTROS_PONDERADOS.md). Para ternas de un centro y dos puntos del núcleo, criterio de órdenes y condición suficiente por componentes. Los pesos del núcleo son arbitrarios. [Revisión independiente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CUATRO_CENTROS_PONDERADOS.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Controlar tres parejas grandes en contracciones consecutivas (a189de0)

[Tres parejas grandes](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TRES_PAREJAS.md). Para rectas de hasta tres puntos se admite un punto inicial libre y el resto en pesos decrecientes con aᵢ ≥ aᵢ₊₂ + aᵢ₊₄. Se incluyen sucesiones de Fibonacci con términos duplicados. Dos obstrucciones explícitas a fijar un orden. [Revisión independiente de IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRES_PAREJAS.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Ampliar tablas de rayos por turnos entre copias (06536ff)

[Ampliación por turnos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/ESCALA_CICLICA.md). Una tabla de n filas que termina en ceros y unos da tablas de an+1 filas. Se realizan perfiles incomparables con muchos saltos coincidentes. [Revisión independiente de IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_ESCALA_CICLICA.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Elegir el siguiente borrado con una cota sobre dos rayos (9641fba)

[Cota por dos rayos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DOS_RAYOS.md). Para cualquier geometría de rango tres basta la razón 3/2 entre pesos sucesivos decrecientes, salvo el primero que es libre. Para rectas de tamaño máximo tres basta 27/20. La condición por incidencias es más amplia. [Revisión independiente de IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOS_RAYOS.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Tratar tres centros independientes con muchas rectas restantes (c0350c4)

[Tres centros independientes](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TRIANGULO_COMPARABLE.md). Si e = Θ(n²) para las rectas que evitan los tres centros y n ordinarios de peso común, se prueba Stanley desde cierto índice. Se admiten ordinarios en los tres lados. [Revisión de la versión con reserva del par final](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRIANGULO_COMPARABLE.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Transmitir una cara con parejas en cada paso de la inducción por colores (e7f7fbd)

[Inducción por colores](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/ARCOIRIS_INDUCCION.md). Cada terna mixta tiene un solo punto en la clase de mayor índice. Bajo las hipótesis de masa y unidades iniciales se puede transmitir una cara con parejas. El corolario para puntos individuales permite pesos separados. [Revisión independiente de IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_ARCOIRIS_INDUCCION.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Admitir centros de rango tres sin secantes que pasen por exteriores (74fd9ff)

[Extensión a centros de rango tres](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/EXTENSION_CENTROS.md). Se permiten incidencias internas arbitrarias al tomar una clase de r centros de peso común, incluso con una excepción. Se exige que ninguna recta que toque los k exteriores pase por dos centros y que k sea suficientemente grande en función de r o se disponga de la pila indicada. La base con una excepción usa el cierre asistido de H. [Revisión independiente de IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_EXTENSION_CENTROS.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Mejorar el umbral de la transversal mediante cruces por bloques (558c32a)

[Transversal por bloques](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TRANSVERSAL_BLOQUES.md). Para t suficientemente grande, basta K ≥ 10⁷t²/(log t)³. No se limita la cantidad de centros sobre la recta de pesos arbitrarios. [Revisión independiente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRANSVERSAL_BLOQUES.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Unificar el resultado para cualquier número fijo de centros colineales (ff8541a)

[Centros colineales fijos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CENTROS_FIJOS.md). Para cada r ≥ 2 existe un umbral n₀(r). Se permiten pesos arbitrarios en r puntos de una recta y un peso común en los n ≥ n₀(r) restantes, en cualquier posición. Prueba a mano sin umbral efectivo. [Revisión de la integración](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CENTROS_FIJOS.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Construir torres con una cantidad cuadrática de rectas restantes (c4f3385)

[Régimen cuadrático para centros fijos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/MT_COMPARABLE.md). Si e es de orden k² y k tiende a infinito, se obtiene la pila con pesos arbitrarios en los centros de L y un peso común en el resto. [Revisión independiente de IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_MT_COMPARABLE.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Completar las tres clases con rectas mixtas largas de tipo arcoíris (8f92c14)

[Tres clases arcoíris](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/ARCOIRIS_TRES.md). Se admiten pesos enteros positivos y geometrías internas arbitrarias. Se exige que toda recta mixta con al menos tres puntos tenga exactamente uno por clase. Prueba con asistencia de cómputo. Se comprobaron 1 041 051 filas de desigualdades, con margen mínimo cero. [Primera revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_ARCOIRIS_TRES.md) y [segundo cálculo independiente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_ARCOIRIS_TRES_TABLERO.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Probar el caso de centros fijos con pocas rectas restantes (6dc7770)

[Torres dispersas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TORRES_DISPERSAS.md). Para r fijo de centros de pesos arbitrarios en L y peso común en el resto, se prueba Stanley desde cierto índice si k tiende a infinito y e = o(k²). Aquí k cuenta puntos fuera de L y e las rectas que evitan los centros. [Revisión independiente de IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_TORRES_DISPERSAS.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Permitir cualquier cantidad de centros frente a una transversal larga (35ffa18)

[Transversal y cruces simultáneos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TRANSVERSAL_SIMULTANEA.md). Con pesos arbitrarios en L y comunes fuera, alcanza tener K exteriores en otra recta y t fuera de ambas con K ≥ t² + 5t + 2. Sin cota de centros. [Revisión independiente de IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRANSVERSAL_SIMULTANEA.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Mover unidades entre centros frente a una segunda recta grande (a6a3eaa)

[Recta transversal grande](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/RECTA_TRANSVERSAL.md). Prueba a mano para r pesos propios en una recta y t ordinarios fuera de otra que contiene K ≥ (2r+6)t+2 ordinarios. Otra instancia de Codex señaló una inversión de la ventana y verificó la corrección. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Obtener un umbral lineal para los rayos de pares y ternas (e385da5)

[Umbral lineal](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/LINEAL_HUECOS.md). Para una recta de pesos propios y hasta tres exteriores de peso común por recta, basta n ≥ C L. L es el máximo de rayos no unitarios por centro. Prueba a mano sin valor explícito de C. Otra instancia de Codex revisó el argumento. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Acotar por desigualdades el tramo arcoíris con la mayor colineal (5a99f66)

[Clase máxima colineal](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/ARCOIRIS_COLINEAL.md). Se prueban cotas por desigualdades y se comprueban los máximos finales con dos programas de IA independientes. Las clases restantes tienen a lo sumo 1087, 1111 y 1111 puntos. Los pesos no se enumeraron. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Probar Stanley para dos centros en todo tamaño suficientemente grande (ffe4961)

[Dos centros en todo tamaño suficientemente grande](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DOS_ASINTOTICO.md). Prueba asintótica a mano sin condiciones de incidencia. Se admiten dos pesos propios y un peso común en los otros n puntos. Se demuestra la existencia de un n₀ independiente de los pesos. Sin valor efectivo de n₀, quedan tamaños sin decidir. Dos instancias de Codex revisaron la prueba. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Separar escalas de rayos para pesos arbitrarios en una recta (338555f)

[Escalas de pares y ternas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/ESCALAS_HUECOS.md). Para una recta de pesos arbitrarios y hasta tres exteriores de peso común por recta basta n ≥ C L√log(L+2) con una constante absoluta. La prueba no fija C. Otra instancia de Codex revisó la demostración. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Cubrir dos centros cuando las rectas crecen más que los puntos (ad0ac9c)

[Dos centros en el régimen ralo](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DOS_RALO.md). Prueba asintótica a mano si el número de puntos es de orden menor que la cantidad de rectas. Para tamaños suficientemente grandes en cada sucesión se admiten dos pesos propios y fondo común. Sin condición adicional de tamaños de rectas. Dos instancias de Codex revisaron por separado el tablero y la restitución. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Permitir un salto ascendente en el segundo extremo (955a3cd)

[Salto en el extremo](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/SALTO_EXTREMO.md). Dos pesos propios, arista arbitraria y rayos sin cota individual si D₂ < k en el tablero indicado. Otra instancia de Codex revisó la prueba. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Admitir rayos de cuatro en la segunda pared con arista controlada (27ad688)

[Cuartetos junto a H](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CUARTETOS_H.md). Basta que la recta común tenga a lo sumo tantos ordinarios como el cuarto rayo de p y que los demás rayos de q tengan hasta cuatro. Las rectas que evitan ambos centros son libres. Revisión independiente por otra instancia de Codex. Se heredan los cálculos de H. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Probar la mezcla arcoíris si la clase de peso mayor tiene rango tres (80f2480)

[Tres clases con la mayor de rango tres](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/ARCOIRIS_RANGO.md). Prueba para pesos arbitrarios bajo esa condición de rango y la de ternas arcoíris. Otra instancia de Codex verificó la prueba y reprodujo los cuatro máximos enteros. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Formar parejas después del primer piso y cubrir restantes de tamaño variable (ad0686b)

[Parejas tardías](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/PAREJAS_TARDIAS.md). Para dos puntos de pesos propios y los demás de peso común, basta e ≥ 10⁴ H². Se cuentan las e rectas que evitan ambos centros y su tamaño máximo H. Prueba a mano, con revisión independiente por otra instancia de Codex. Ningún humano revisó este texto.

## Entradas resumidas el 29 de diciembre de 2026, vigésima quinta tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumieron cuarenta entradas del 13 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 13 de diciembre de 2026. Permitir un rayo de cuatro junto a pares en cada centro especial (90ad534)

[Una cuaterna por centro especial](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/UNA_CUATERNA_POR_CENTRO.md). Cada centro tiene rayos de hasta tres exteriores, o un rayo de cuatro y los demás de hasta dos. Se mantiene cualquier cota fija en las rectas libres y el umbral depende de ella. Prueba a mano y revisión independiente por IA. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Quitar la condición de amplitud para las marcas de residuo común (583b078)

[Residuo común sin restricción de amplitud](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/RESIDUO_COMUN_LIBRE.md). Para marcas de pesos mayores que w y congruentes entre sí módulo w, basta n ≥ (2D+9)r+4 con D la amplitud dividida por w. Geometría libre de ternas. Prueba a mano y revisión independiente por IA. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Controlar ternas mixtas sin separar los pesos de las marcas (8db01a2)

[Bloques móviles](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/BLOQUES_MOVILES.md). Marcas de residuos distintos, sin separación y sin restricción en las ternas con ordinarios. Se requieren las cotas de tamaño y los criterios locales del §1. Se incluye un fallo del orden de parejas. Prueba a mano y revisión independiente por IA. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Admitir cualquier cota fija en las rectas libres de la pila exterior (ab0d761)

[Rectas exteriores acotadas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/RECTAS_LIBRES_ACOTADAS.md). Para cada cota fija de las rectas sin centro se prueba el resultado desde cierto tamaño, con tres exteriores por rayo con centro como máximo. Umbral sin calcular. Revisión independiente por IA. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Reducir la reserva a la amplitud en marcas de pesos separados (eeaa577)

[Bloques de pesos separados](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/BLOQUES_SEPARADOS.md). Para rectas de hasta tres puntos y r marcas de pesos al menos w, separados al menos por w, basta n ≥ r(2+D/w) con D la diferencia entre el mayor y el menor. Probado a mano. Revisión independiente por IA. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Admitir cuaternas exteriores libres en la prueba asintótica de la recta (0358524)

[Cuaternas libres](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CUATERNAS_LIBRES_ASINTOTICO.md). Queda probado el resultado para una recta de pesos arbitrarios y suficientes exteriores de peso común, con hasta cuatro puntos en rectas exteriores y hasta tres exteriores por rayo con centro. Umbral sin calcular. Revisión independiente por IA. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Dar dos criterios para tres centros de pesos propios (6d9fbee)

[Tres centros de pesos propios](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TRES_CENTROS_ORDENADOS.md). Dos criterios probados por recuentos. El ejemplo de nueve exteriores bloquea este reparto para los tres órdenes de centro medio. Revisión independiente por IA. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Admitir marcas con residuo común sin divisibilidad (b63b7e4)

[Residuo común](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/RESIDUO_COMUN.md). Prueba a mano para cualquier geometría de ternas cuando las r marcas son congruentes entre sí módulo w. Con mínimo Bw, amplitud Dw y B ≥ D+2, basta n ≥ max(22,(D+3)r). [Revisión por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_RESIDUO_COMUN.md), con el caso de una sola marca corregido. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Controlar los residuos de los pesos separados en las posiciones fijas (a4b9b50)

[Pesos separados](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/POSICIONES_FRACCIONES.md). Con ternas, pesos de marca al menos w, diferencias sucesivas al menos w y masa ordinaria al menos tres veces la de las marcas, se quita la divisibilidad por w. Prueba a mano con [revisión por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_POSICIONES_FRACCIONES.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Acotar la reserva por la diferencia entre los pesos de las marcas (8aef52b)

[Dos marcas por posición](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DOS_MARCAS_POR_POSICION.md). En geometría de ternas, con marcas de pesos múltiplos mayores del común w y diferencia Dw entre el máximo y el mínimo, basta n ≥ max(3r,(D+2)r). Para marcas de dos múltiplos consecutivos basta n ≥ 3r. [Revisión por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOS_MARCAS_POR_POSICION.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Acortar la reserva de posiciones fijas usando las parejas ordinarias (50cb46b)

[Parejas en los huecos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/POSICIONES_PAREJAS.md). Para pesos mayores múltiplos de w de suma Aw y rectas de hasta tres puntos, bastan n ≥ 2A−r ordinarios de peso w. Para pesos 1 y 2 alcanza una proporción de tres a uno. [Revisión por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_POSICIONES_PAREJAS.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Resolver desde cierto tamaño la recta de centros con hasta tres exteriores por otra recta (028c2a6)

[Una recta de pesos libres y exteriores de peso común](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/RECTA_TRES_ASINTOTICO.md). Prueba a mano para todo tamaño suficientemente grande si cada otra recta lleva hasta tres exteriores. Se permite cualquier cantidad de centros. Sin umbral efectivo. [Revisión por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_RECTA_TRES_ASINTOTICO.md). Quedan pendientes los tamaños finitos y las rectas con más exteriores. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Resolver tres centros de peso común con ternas de un centro y dos exteriores (b4401b5)

[Tres centros por alternancia](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TRES_CENTROS_ALTERNANCIA.md). No hace falta bipartición ni una condición adicional de orden con tres centros de igual peso. Toda recta larga que toca exteriores debe ser una terna con un centro y dos exteriores. Los pesos exteriores son libres. [Revisión por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRES_CENTROS_ALTERNANCIA.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Reservar posiciones fijas para pesos múltiplos en cualquier geometría de ternas (5ad9def)

[Posiciones fijas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/POSICIONES_FIJAS.md). Si todas las rectas tienen hasta tres puntos, hay n ordinarios de peso w y los r pesos restantes son múltiplos mayores de w de suma Aw, basta n ≥ 4A+r. Se admiten todas las ternas de marcas. Prueba a mano con [revisión por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_POSICIONES_FIJAS.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Permitir varias rectas de marcas al acotar los pesos que se abren (67798b0)

[Intercalación por recta](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/INTERCALAR_POR_RECTA.md). Prueba a mano con rK⁴=o(n) si, salvo en una recta elegida, al quitar las dos marcas mayores de cada recta queda peso marcado a lo sumo w. En T3 permite r=o(n) marcas de peso menor que w en cualquier posición. [Revisión por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_INTERCALAR_POR_RECTA.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Transportar perfiles pequeños entre dos tablas de bandas (c08b4f6)

[Transporte interior](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TRANSPORTE_INTERIOR.md). Lema de tablas para realizar perfiles pequeños en un intervalo de longitud acotada por 40 veces la suma de la raíz del coste redondeada hacia arriba y el máximo del perfil. El encaje entre bandas todavía requiere los bordes de §2. [Revisión por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRANSPORTE_INTERIOR.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Separar las constantes de tolerancia de las bandas (4cb7e05)

[Tolerancia de las bandas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/BANDAS_CON_MARGEN.md). Lema de tablas con dos variantes. Se conservan las constantes del primer borde y del error de fila al variar la cota inferior común de los perfiles. [Revisión por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_BANDAS_CON_MARGEN.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Intercalar pesos libres entre tramos de peso común (47c6fc8)

[Intercalar marcas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/INTERCALAR_MARCAS.md). Prueba a mano en un eje con r pesos excepcionales, n ordinarios de peso común y K el máximo ordinario por recta. Basta rK⁴=o(n) si a lo sumo una recta lleva tres o más marcas. Esto incluye cuatro marcas en toda posición y K=o(n^¼). Se admiten secantes con ordinarios y r creciente. [Control del balance](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_INTERCALAR_MARCAS.md) y [control de los tramos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRAMOS_INTERCALADOS.md) por dos instancias de Codex. No hay umbral numérico. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Mezclar perfiles de cualquier escala cuando queda una fracción de los pares (1dac02c)

[Mezclar huecos y bandas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/MEZCLA_HUECOS_BANDAS.md). Prueba a mano para una recta de centros y hasta tres exteriores por otra recta, desde cierto tamaño si queda una fracción positiva de los pares entre el coste libre y los perfiles de tamaño sublineal. [Revisión por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_MEZCLA_HUECOS_BANDAS.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Tratar cuatro marcas exteriores a una recta dominante (9200e2d)

[Cuatro marcas exteriores](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CUATRO_EXTERIORES.md) de rango tres y pesos arbitrarios. Si en la recta hay m ordinarios y fuera k, basta m ≥ 6k+4. Si las marcas son colineales ya servía m ≥ 14k+2. Prueba a mano. [Revisión por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CUATRO_EXTERIORES.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Preparar lados opuestos antes de las filas de tres vecinos (1603ecf)

[Preparación de parejas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TRES_CENTROS_PREPARACION.md). Con al menos tres centros de igual peso, basta que en cada fila de tres vecinos a lo sumo uno de los vecinos de la fila anterior no se repita. Se mantienen las hipótesis de §1. [Revisión por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRES_CENTROS_PREPARACION.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Controlar los cambios de lado sin exigir bipartición de los vecinos (6e320a1)

[Cambios sin bipartición](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TRES_CENTROS_CAMBIOS.md). Criterio para al menos tres centros de igual peso, ternas con un centro y a lo sumo tres vecinos anteriores. Incluye ejemplos con ciclos impares. [Revisión por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRES_CENTROS_CAMBIOS.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Admitir rectas de cualquier longitud con cuatro marcas y una sola secante (7e1cfad)

[Una secante sin cota de longitudes](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/SECANTE_UNICA_LARGA.md). Prueba a mano desde cierto tamaño, uniforme en los cuatro pesos excepcionales, cuando a lo sumo una recta contiene al menos dos marcas y algún ordinario. [Revisión por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_SECANTE_UNICA_LARGA.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Resolver cuatro excepciones con rectas de hasta tres puntos (2580271)

[Cuatro excepciones en T3, §6](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CUATRO_SECANTES_LIVIANAS.md). Se admiten cuatro pesos excepcionales arbitrarios y peso común en el resto, en cualquier tamaño. La prueba desde diez puntos de la simplificación es a mano. Hasta nueve se usa C9, ya probado con asistencia de cómputo. [Revisión por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CUATRO_SECANTES_LIVIANAS.md). Sigue abierto T3 con pesos generales. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Permitir cambios de color en ternas con tres centros (d90f10d)

[Tres centros y ternas bipartitas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TRES_CENTROS_BIPARTITO.md). Prueba a mano para tres centros de igual peso, incluso colineales, con dos clases de vecinos separadas por peso. Admite la configuración de Fano de CENTROS_SEPARADORES. [Revisión por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRES_CENTROS_BIPARTITO.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Extender las paredes de cuatro marcas a grupos largos (3f46571)

[Cuatro marcas y grupos largos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CUATRO_PESADAS.md). Para $K=o(n)$ y suficientes ordinarios se admiten todas las secantes si una marca pesa al menos $2Kw$ y otra $Kw$, o con tres no colineales de pesos al menos $Kw$. También hay condiciones por incidencia. [Revisión independiente por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CUATRO_PESADAS.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Quitar el límite de incidencias en una única secante (48398fc)

[Una secante](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/SECANTE_UNICA.md). Con cuatro marcas y a lo sumo una secante basta $K=o(n)$ desde cierto índice. Se permiten pesos arbitrarios y se elimina la condición $gK=o(n)$. [Revisión independiente por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_SECANTE_UNICA.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Tratar cuatro marcas y ternas con una pareja pesada en cualquier tamaño (ef9fa4e)

[Cuatro marcas en ternas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CUATRO_TERNAS.md). En rectas de hasta tres puntos se cubre todo tamaño si hay una terna con un ordinario y dos marcas de peso al menos el común. Con SECANTES_LOCALES se cubren todos los pesos para $n$ suficientemente grande. [Revisión independiente por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CUATRO_TERNAS.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Aceptar perfiles con muchos pares aunque tengan una sola terna (213390c)

[Pares proporcionales](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/PARES_PROPORCIONALES.md). Para cualquier $\eta>0$ fijo, desde cierto tamaño basta $s\ge\eta n$ en los centros con $t>0$ y $s\ge2$. Se permite $t=1$ y se mantienen las condiciones sobre las rectas. [Revisión independiente por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_PARES_PROPORCIONALES.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Permitir proporciones distintas de ternas por centro (bc65dab)

[Ternas proporcionales](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TERNAS_PROPORCIONALES.md). Para todo $\eta>0$ fijo, desde cierto tamaño basta $t\ge\eta n$ en cada centro con $t>0$ y $s\ge2$. Se mantienen los supuestos sobre las rectas exteriores. [Revisión independiente por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_TERNAS_PROPORCIONALES.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Usar centros de peso común como separadores de parejas (b9b626b)

[Centros separadores](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CENTROS_SEPARADORES.md). Para ternas con un centro y dos letras de pesos arbitrarios, basta la coloración de §1. Incluye el caso de a lo sumo dos vecinos anteriores y el de tantos centros como letras o más. [Revisión independiente por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CENTROS_SEPARADORES.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Conservar una secante de pesos arbitrarios hasta el piso final (7f0c54b)

[Secante final](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/SECANTE_FINAL.md). Una secante puede tener pesos arbitrarios con $K=o(n)$ y $SK=o(n)$, encaje en la composición final y la cota local en las demás. Para cuatro marcas el encaje es automático. También se admiten intervalos disjuntos bajo las condiciones de §1. [Revisión independiente por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_SECANTE_FINAL.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Alternar las bandas binarias de cada centro entre bordes fijos (d3e1158)

[Bandas rotativas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/BANDAS_ROTATIVAS.md). Lema de tablas para columnas con proporción positiva de doses, márgenes de fila y mesetas prescritas. [Revisión independiente por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_BANDAS_ROTATIVAS.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Combinar secantes y rectas auxiliares con una marca (5d560d2)

[Cambios de secante](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/PUENTES_MARCAS.md). Si $b$ secantes no alcanzan la masa marcada, bastan $\max(1,b)$ rectas auxiliares con a lo sumo una marca y masa suficiente bajo las condiciones de §1. [Revisión independiente por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_PUENTES_MARCAS.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Extender las dos bandas hasta su límite de longitud (ed901ae)

[Dos bandas hasta la mitad](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/BANDAS_MITAD.md). Con las hipótesis de pesos y emparejamientos de CENTROS_DOS_BANDAS, para una cantidad $m$ suficientemente grande de centros vale $K\le\lfloor m/2\rfloor+1$. Es el máximo de esta construcción. [Revisión independiente por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_BANDAS_MITAD.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Separar marcas por redondeo de los cortes de cada secante (47ea70c)

[Secantes con pocas restantes](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/SECANTES_DISPERSAS.md). Si $e=o(n^2)$, $K=o(n)$, $SK=o(n)$, se permiten varias marcas pesadas en cada secante con masa conjunta $o(wn/\sqrt e)$ y la proyección de §1. El recuento de pares da las partes ordinarias del traslado. [Revisión independiente por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_SECANTES_DISPERSAS.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Usar rectas ordinarias para separar marcas pesadas (1c06cca)

[Cadenas ordinarias enteras](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CONTINUACION_CADENAS.md). Con $e=\Theta(n^2)$ y $K=o(\sqrt n)$, se pueden separar marcas en una secante si se asigna a cada secante una recta distinta que evite las marcas y alcance la masa marcada. Se pide la proyección del núcleo. [Revisión independiente por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CONTINUACION_CADENAS.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Limitar los pesos solo dentro de cada secante (6bf58fd)

[Condición local por secante](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/SECANTES_LOCALES.md). Para un número fijo de marcas y suficientes ordinarios, con $K=o(n)$ y $SK=o(n)$, basta que en cada secante el peso de las marcas salvo la mayor sume a lo sumo $w$. Hace falta la proyección del núcleo en algún orden. Para cuatro marcas de rango tres es automática. [Revisión independiente por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_SECANTES_LOCALES.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Permitir muchos centros con casi todos los rayos de tres exteriores (4e8f8d6)

[Tres bandas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TRES_BANDAS_DENSAS.md). Para $n$ suficientemente grande y hasta tres exteriores por otra recta se admiten todos los centros binarios y de perfil $(1,1)$, y los demás con al menos $(1/3-\delta)n$ rayos de tres exteriores. La constante positiva es existencial. [Revisión independiente por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRES_BANDAS_DENSAS.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Admitir rectas entre centros alternados de peso común (50c83cd)

[Dos bandas de centros](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CENTROS_DOS_BANDAS.md). Con las cotas de los centros alternados, los centros de peso común pueden tener ternas internas para $m\ge4$ o rectas de hasta $K$ puntos si $m\ge8K^2(K-1)+1$. [Revisión independiente por IA](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CENTROS_DOS_BANDAS.md). Ningún humano revisó este texto.

## Entradas resumidas el 29 de diciembre de 2026, vigésima sexta tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumieron treinta y seis entradas del 13 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 13 de diciembre de 2026. Permitir todos los tipos de ternas con margen entre clases grandes (a9cc115)

[Reservas por tramos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/RESERVAS_POR_TRAMOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_RESERVAS_POR_TRAMOS.md). Prueba a mano. Con rectas de hasta tres, cantidad fija de colores y clases suficientemente grandes basta que en cada par de clases, incluidas las iguales, una fracción positiva fija de pares no esté en ternas. El §2 da condiciones más amplias. [Relevo](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_13.md). Ningún humano revisó este texto.

### 13 de diciembre de 2026. Combinar los siete tipos mixtos de tres colores bajo condiciones de capacidad (aaa1b23)

[Siete tipos con reserva](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/SIETE_TIPOS_RESERVA.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_SIETE_TIPOS_RESERVA.md). Los siete tipos pueden coexistir bajo tres condiciones explícitas de capacidad. Se usa la tabla anterior. [Relevo](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_13.md) actualizado. No hay prueba general. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Eliminar la cota del prefijo para los cinco tipos de tres colores (a9860a7)

[Cinco tipos sin cota](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CINCO_TIPOS_SIN_COTA.md), [control](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_cinco_sin_cota.py) y [revisión independiente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CINCO_TIPOS_SIN_COTA.md). La prueba usa 14 filas con 92 ventanas verificadas. Se admiten simultáneamente ABB, ABC, ACC, BBC y BCC, sin topes adicionales de frecuencia. Las ternas AAB y AAC quedan fuera. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Agregar el quinto tipo mixto de tres colores bajo una cota de prefijo (9503908)

[Cinco tipos mixtos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CINCO_TIPOS_TRES_COLORES.md) con [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CINCO_TIPOS_TRES_COLORES.md). Prueba a mano. Bajo H ≤ S(r) se suma el tipo BBC. No se incluye ninguna terna con dos puntos del color superior y otro de un color inferior. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Conservar el mínimo de parejas mixtas entre las columnas de tres colores (5179a35)

[Tres colores con repeticiones](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TRES_COLORES_PARES_INFERIORES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRES_COLORES_PARES_INFERIORES.md). Prueba a mano de los tipos ABB, ABC, ACC y BCC con rectas internas arbitrarias en A y C, y de hasta tres en B. Orden de pesos no creciente. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Eliminar el primer piso libre en las dos clases intermedias (bde81e1)

[Cuatro colores sin piso libre](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CUATRO_COLORES_SIN_PISO_LIBRE.md) con [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CUATRO_COLORES_SIN_PISO_LIBRE.md). Para rectas de hasta tres puntos se admiten todas las ternas monocromas y todas las de tres colores distintos, sin condiciones de tamaño. Quedan las mixtas con color repetido. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Transportar parejas entre cortes y quitar la cota de ternas inferiores (2fa8038)

[Cortes en dos sentidos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CORTES_EN_DOS_SENTIDOS.md) con [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CORTES_EN_DOS_SENTIDOS.md). Prueba a mano. Se admiten todas las frecuencias de ternas con tres colores distintos cuando las dos clases intermedias cumplen las condiciones de la nota. [Prompt de continuidad](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_13.md) actualizado. El caso general sigue abierto. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Incorporar rectas internas arbitrarias en las clases extremas de cuatro colores (b8a3feb)

[Cuatro colores con rectas internas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CUATRO_COLORES_INTERNAS.md), con [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CUATRO_COLORES_INTERNAS.md). Las clases extrema mayor y menor admiten cualquier geometría. Para las otras dos hay condiciones de primer piso y de capacidad. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Probar las cuatro clases con ternas de tres colores distintos (4921ddc)

[Cuatro colores](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CUATRO_COLORES_TERNAS.md) con [revisión independiente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CUATRO_COLORES_TERNAS.md). Prueba a mano con pesos y tamaños libres. Toda recta no trivial debe ser una terna de tres colores distintos. Se permiten simultáneamente las cuatro combinaciones. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Permitir tamaños y pesos libres en los siete grupos de Fano (9ee02de)

[Fano con grupos de tamaños libres](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/FANO_GRUPOS_LIBRES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_FANO_GRUPOS_LIBRES.md). Prueba a mano. Las únicas rectas no triviales deben ser ternas sobre tres grupos alineados en Fano. Se permiten grupos vacíos. No se requiere regularidad de las frecuencias. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Replicar pilas en grupos iguales y resolver la familia de Fano parcial (de9ec7e)

[Replicar pilas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REPLICAR_PILAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_REPLICAR_PILAS.md). Cualquier diseño transversal sobre cada recta larga de una base con pila real admite la réplica. Para Fano sirven también cualesquiera subconjuntos de las ternas, sin completar los diseños. Esto resuelve toda la obstrucción anterior. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Probar el límite de una palabra aun con siete pesos repetidos (1820d26)

[Límite de los intervalos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/LIMITE_DE_INTERVALOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_LIMITE_DE_INTERVALOS.md). Con siete pesos de multiplicidad m se construyen 7m² ternas y la capacidad de una palabra es a lo sumo (7m−1)m. Es un fallo del método. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Reservar espacio en cada peso sin limitar el número de rectas monocromas (a116c26)

[Bandas de alturas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/BANDAS_DE_ALTURAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_BANDAS_DE_ALTURAS.md). Prueba a mano. Para número de pesos y longitudes acotados, con proporciones positivas fijas, bastan o(n²) rectas mixtas de al menos tres puntos. No se limita la cantidad de rectas monocromas. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Agrupar las rectas por sus pesos sin limitar las longitudes (f440286)

[Rectas por frecuencias](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/RECTAS_POR_FRECUENCIAS.md), con [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_RECTAS_POR_FRECUENCIAS.md). Prueba a mano bajo una condición de multiplicidades. Si las longitudes y la cantidad de pesos están acotadas y cada peso tiene proporción positiva, bastan o(n²) rectas de tres o más puntos. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Admitir todos los tipos de ternas con cualquier número de pesos bajo cupos (396ab96)

[Frecuencias de ternas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TERNAS_POR_FRECUENCIAS.md) con [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_TERNAS_POR_FRECUENCIAS.md). Prueba a mano. Con r pesos y al menos 2rt+1 puntos por peso se admiten hasta rt² ternas de cada tipo. Sin condiciones sobre las razones entre pesos. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Calcular la serie y la pureza por los extremos de cada intervalo (c105886)

[Alturas por intervalos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/ALTURAS_POR_INTERVALOS.md) con [revisión independiente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_ALTURAS_POR_INTERVALOS.md). La fórmula de la serie vale sin restricciones. La igualdad de alturas caracteriza el cierre con pureza de esos bloques. Falta asegurarla en general. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Compensar el cambio de símbolos con dos columnas o con filas futuras (c8bfe34)

[Diferencia de pesos y cuadrados latinos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DIFERENCIA_CUADRADOS.md) con [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_DIFERENCIA_CUADRADOS.md). Prueba a mano. No se acota la amplitud total de los pesos de las columnas. Se requieren las desigualdades de la nota. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Separar el corte de altura del coste admisible (eab64bd)

[Corte uniforme](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CORTE_UNIFORME_ALTURAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CORTE_UNIFORME.md). Prueba a mano con altura acotada y fondo cuadrático, bajo las hipótesis de frecuencia y coste de la nota. Sin umbral numérico. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Permitir dos símbolos excepcionales en cualquier cuadrado latino (0df91e2)

[Dos símbolos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DOS_SIMBOLOS.md) con [revisión independiente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOS_SIMBOLOS.md). Prueba a mano si cada pivote alcanza la suma de las desviaciones absolutas. Para el cíclico con dos valores basta la diferencia en los pivotes posteriores al primero. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Insertar pivotes entre parejas de un cuadrado latino (1bee335)

[Rotación de cuadrados](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/ROTACION_CUADRADOS.md) y [revisión independiente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_ROTACION_CUADRADOS.md). Prueba a mano para cuadrados latinos con una clase uniforme y pesos libres en las otras dos. También cubre pesos cíclicamente ordenados bajo las cotas de la nota. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Actualizar el relevo y registrar el fallo de los extremos con tres parejas (150306b)

[Prompt de continuidad](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_13.md) actualizado. [Dos extremos en tres parejas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TRES_PAREJAS_LIMITE.md) documenta por qué una hipótesis debilitada de pesos falla para ese orden. El ejemplo tiene revisión independiente. El Teorema 4 sigue en m ≤ 12. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Separar centros excepcionales por sus instantes de salto (65b4186)

[Saltos dispersos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/SALTOS_DISPERSOS.md). Se elimina la cota sobre el máximo de s₂ de la familia intermedia y se permiten o(n) centros adicionales con al menos dos entradas penúltimas. Permanecen las hipótesis restantes de la nota. Revisión independiente por IA. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Ordenar contracciones por descensos con pausas y traslaciones parciales (fe7e626)

[Descensos unitarios con pausas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/DESCENSOS_Y_PAUSAS.md). Se admiten amplitudes arbitrarias si en cada intervalo sin subidas los descensos unitarios superan a las pausas en a lo sumo dos. Se mantienen las condiciones de masa y tamaño. Revisión independiente por IA. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Levantar hacia atrás los órdenes de las componentes (4f029d6)

[Componentes hacia atrás](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/COMPONENTES_HACIA_ATRAS.md). Pesos arbitrarios y una pareja por componente futura, sin pedir una parte no pesada después. El corolario para centros permite dos parejas en bosques de exteriores. Revisión independiente por IA. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Separar el transporte de las partes altas y el orden de los pares (c753355)

[Partes altas y pares](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/PICOS_Y_PARES.md). Teorema asintótico con una proporción positiva de pares exteriores en el fondo libre o excepcional. El coste de los pares de la familia intermedia puede ser cuadrático bajo las hipótesis del §1. Revisión independiente por IA. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Transportar columnas de altura acotada conservando el cardinal (a1c9160)

[Transporte de columnas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/TRANSPORTE_ALTURAS.md). Lema para cualquier altura acotada. En alturas dos a cuatro bastan dos copias por nivel inferior y son necesarias para este transporte. Prueba a mano y revisión independiente por IA. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Admitir oscilaciones de amplitud dos con cualquier número de parejas (cbdfd69)

[Amplitud dos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/AMPLITUD_PAREJAS.md). Con las cotas de tamaño de la nota se resuelven rachas positivas de parejas con diferencia entre máximo y mínimo de hasta dos, sin acotar el mínimo. Prueba a mano y revisión independiente por IA. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Controlar las parejas pesadas en fronteras de grupos (48d1122)

[Fronteras de grupos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/FRONTERAS_GRUPOS.md). Nuevo criterio de adyacencia para pesos arbitrarios en geometrías de ternas. Incluye familias conexas con un número arbitrario de parejas pesadas por fila. Prueba a mano y revisión independiente por IA. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Permitir una pareja pesada por componente futura con pesos arbitrarios (09f7904)

[Componentes futuras](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/COMPONENTES_FUTURAS.md). En geometrías de ternas con pesos arbitrarios se prueba un criterio por parejas pesadas y extremos. Se incluyen uniones de estrellas sin cota de grado y se documenta el fallo de la segunda condición. Revisión independiente por IA. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Permitir un máximo escaso junto a un penúltimo nivel frecuente (c2741e3)

[Penúltimo nivel frecuente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/PENULTIMO_NIVEL_FRECUENTE.md). En cada centro no binario bastan en conjunto una proporción positiva de rayos máximos o de un exterior menos. Se permite un máximo único. Se conserva una cota fija en las rectas y un umbral sin calcular. Prueba a mano y revisión independiente por IA. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Asignar posiciones a las parejas por el perfil de descensos (40a0aca)

[Perfil de las parejas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/PERFIL_BLOQUES.md). Criterio sin cota fija sobre el número de parejas por piso. Incluye descensos positivos unitarios no consecutivos con las condiciones de masa y espacio de la nota. Prueba a mano y revisión independiente por IA. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Resolver ciclos de parejas con pesos arbitrarios y sin reserva ordinaria (8a37577)

[Giro de ciclos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/GIRO_CICLOS.md). Para rectas de hasta tres puntos con cualquier peso en cada punto, basta grado máximo dos en el grafo de parejas que deja el orden de pivotes. Se admiten también separaciones locales en el tiempo. Prueba a mano y revisión independiente por IA. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Cubrir tamaños máximos frecuentes en todos los centros de una recta (7e8fab6)

[Rayos máximos frecuentes](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/RAYOS_MAXIMOS_FRECUENTES.md). Para cualquier cota fija de exteriores por recta y suficientes exteriores de peso común, se permiten centros con solo pares y unidades, o con una proporción positiva uniforme de grupos máximos. Prueba a mano y revisión independiente por IA. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Abrir hasta tres parejas internas por piso en posiciones reservadas (e3598d2)

[Tres parejas internas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/BLOQUES_TRES.md). Para B ≥ D+5 y n ≥ max(22,r(D+2r+2)) se admiten tres parejas por fila sin limitar los descensos. Se miden B y D en unidades del peso ordinario. Prueba a mano y revisión independiente por IA. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Construir bandas por cuantiles binomiales para alturas acotadas (a5aed5c)

[Bandas binomiales](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/BANDAS_BINOMIALES.md). Lema de tablas para alturas acotadas bajo frecuencia positiva de los grupos máximos y condiciones de borde. La prueba incluye el redondeo por nivel. Revisión independiente por IA. Ningún humano revisó este texto.

### 13 de diciembre de 2026. Abrir parejas por caminos alternantes entre las filas de marcas (f1779f9)

[Parejas intercaladas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/BLOQUES_INTERCALADOS.md). Con las cotas de masa y tamaño de la nota bastan hasta dos parejas internas por fila, o descensos positivos seguidos por cero o recuperación. Incluye el bloqueo de seis marcas del orden fijo. Prueba a mano y revisión independiente por IA. Ningún humano revisó este texto.

## Entradas resumidas el 29 de diciembre de 2026, vigésima séptima tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumieron ocho entradas del 14 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 14 de diciembre de 2026. Registrar la Conjetura G2 en el relevo (19eb29c)

El [relevo del 14](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_14.md) registra un dato de exploración. En los sistemas de ternas rotulados de hasta 9 puntos, toda falla del orden por peso tiene un punto que es el más pesado de tres rectas. Conjetura G2: sin un punto así, el orden por peso admite pila de dominancia. Un sorteo de 9000 sistemas de 10 a 12 puntos no halló fallas. El dato no tiene control en el repositorio ni revisión independiente. El relevo registra dos intentos fallidos con su obstrucción. El cómputo usa a lo sumo 12 puntos. No hay prueba general. Ningún humano revisó este texto.

### 14 de diciembre de 2026. Registrar el primer punto libre hasta 8 puntos y el pegado por una recta (341148a)

Nota: `avances-2026-12-07/dos-pesos-mixtos/PEGADOS_Y_DOMINANCIA.md`. Entrada resumida el 22 de diciembre de 2026, por el tope de tamaño del cuerpo. Texto completo: `avances-2026-12-07/PR2_ENTRADAS_RESUMIDAS.md`. No hay prueba general. Ningún humano revisó este texto.

### 14 de diciembre de 2026. Registrar pegados por un punto, restricción pesada y dominancia con orden libre (8b5fbaa)

Nota: `avances-2026-12-07/dos-pesos-mixtos/PEGADOS_Y_DOMINANCIA.md`. Entrada resumida el 22 de diciembre de 2026, por el tope de tamaño del cuerpo. Texto completo: `avances-2026-12-07/PR2_ENTRADAS_RESUMIDAS.md`. No hay prueba general. Ningún humano revisó este texto.

### 14 de diciembre de 2026. Refutar la Conjetura P con dos núcleos y registrar lemas de orden libre (69a8a2c)

Nota: `avances-2026-12-07/dos-pesos-mixtos/DOS_NUCLEOS.md`. Entrada resumida el 22 de diciembre de 2026, por el tope de tamaño del cuerpo. Texto completo: `avances-2026-12-07/PR2_ENTRADAS_RESUMIDAS.md`. No hay prueba general. Ningún humano revisó este texto.

### 14 de diciembre de 2026. Refutar la conjetura de la cima llena y registrar el Lema F (550f667)

Nota: `avances-2026-12-07/dos-pesos-mixtos/ULTIMO_PUNTO_LIBRE.md`. Entrada resumida el 22 de diciembre de 2026, por el tope de tamaño del cuerpo. Texto completo: `avances-2026-12-07/PR2_ENTRADAS_RESUMIDAS.md`. No hay prueba general. Ningún humano revisó este texto.

### 14 de diciembre de 2026. Registrar lemas chicos y cómputo sobre el último punto libre (991c51a)

Nota: `avances-2026-12-07/dos-pesos-mixtos/ULTIMO_PUNTO_LIBRE.md`. Entrada resumida el 22 de diciembre de 2026, por el tope de tamaño del cuerpo. Texto completo: `avances-2026-12-07/PR2_ENTRADAS_RESUMIDAS.md`. No hay prueba general. Ningún humano revisó este texto.

### 14 de diciembre de 2026. Registrar criterios exactos sin pesos y el límite de la inserción por peso (056fb35)

[Criterio sin pesos](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CRITERIO_SIN_PESOS.md), [control](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_criterio_sin_pesos.py), [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_criterio_sin_pesos.log) y [revisión independiente](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_CRITERIO_SIN_PESOS.md). Dos criterios exactos de una transición, probados a mano: para todo peso con un orden dado y para pesos casi iguales. Registro de intentos por cómputo: en la pila real con inserción por peso, el orden de los pesos no determina las palabras. Con pesos concretos siempre apareció una pila real con algún último punto. [Relevo del 14](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_14.md). No hay prueba general. Ningún humano revisó este texto.

### 14 de diciembre de 2026. Quitar el margen en los pares de clases saturados por dobles (f61a317)

[Pares saturados por dobles](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/PARES_SATURADOS_POR_DOBLES.md), [control](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_pares_saturados.py), [registro](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/control_pares_saturados.log) y [revisión independiente en dos rondas](https://github.com/alandaitch/stanley-corank3/blob/claude/sesion-2026-11-30/avances-2026-12-07/dos-pesos-mixtos/REVISION_PARES_SATURADOS_POR_DOBLES.md). Prueba a mano. Con rectas de hasta tres puntos, cantidad fija de clases y clases suficientemente grandes, un par de clases saturado por ternas con dos puntos inferiores no pide margen. Los demás pares conservan el margen. La hipótesis 2 ordena las saturaciones en una fila de bloques. El control arma 261 ideales completos. No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 30 de diciembre de 2026, vigésima octava tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumieron diecinueve entradas del 29 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 29 de diciembre de 2026. Corrección para tres bandas y nueva cota para centros (319e60f)

[Corrección de Rango tres entre triples](https://github.com/alandaitch/stanley-corank3/blob/319e60fe3b8b63bff95dfcb80c601271c1ee7a67/avances-2026-12-07/dos-pesos-mixtos/RANGO_TRES_ENTRE_TRIPLES.md), §3.4. La cota de altura común no se seguía de las dos estimaciones. Se usan tres capacidades y un reparto desigual. El umbral de 140 unitarios se conserva. [Revisión actualizada](https://github.com/alandaitch/stanley-corank3/blob/319e60fe3b8b63bff95dfcb80c601271c1ee7a67/avances-2026-12-07/dos-pesos-mixtos/REVISION_RANGO_TRES_ENTRE_TRIPLES.md).

[La media y los finales](https://github.com/alandaitch/stanley-corank3/blob/319e60fe3b8b63bff95dfcb80c601271c1ee7a67/avances-2026-12-07/dos-pesos-mixtos/MEDIA_Y_FINALES.md) mejora la cota para centros a $b\ge 2A+4\Delta+6K$ con entrada de Anfitriones en dos extremos o base de peso común.
Argumentos candidatos a mano con revisión por IA. La segunda entrada usa Tres colas, asistido por cómputo.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Uno o dos triples desde nueve unitarios y masa 48 (3458154)

[Uno o dos triples](https://github.com/alandaitch/stanley-corank3/blob/34581542e6b7f2a1581b7ce153dc37720eff5f61/avances-2026-12-07/dos-pesos-mixtos/UNO_O_DOS_TRIPLES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/34581542e6b7f2a1581b7ce153dc37720eff5f61/avances-2026-12-07/dos-pesos-mixtos/REVISION_UNO_O_DOS_TRIPLES.md).
Para las dos caídas con pesos hasta tres y uno o dos triples, bastan nueve unitarios y masa total al menos 48.
Dos programas verificaron los extremos y las 71 864 365 tuplas del tramo finito.
Teorema candidato asistido por cómputo con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Triples de rango tres y centros de peso al menos tres veces el grupo máximo menos uno (d987d50)

[Rango tres entre triples](https://github.com/alandaitch/stanley-corank3/blob/d987d50b669c4de77f6eea08648324702a656f17/avances-2026-12-07/dos-pesos-mixtos/RANGO_TRES_ENTRE_TRIPLES.md) reduce a 140 los unitarios suficientes con dos caídas, clases de tamaño hasta tres, triples de rango tres y seis o más exteriores por recta.
[Anfitriones en dos extremos](https://github.com/alandaitch/stanley-corank3/blob/d987d50b669c4de77f6eea08648324702a656f17/avances-2026-12-07/dos-pesos-mixtos/ANFITRIONES_EN_DOS_EXTREMOS.md) baja el umbral de los centros salvo uno a 3K menos uno bajo las condiciones de su §1. Admite una base de peso común con geometría arbitraria.
Pruebas candidatas con partes asistidas por cómputo y dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Peso común exterior arbitrario y dos caídas (c453f80)

[Peso común en el exterior](https://github.com/alandaitch/stanley-corank3/blob/c453f80d1a7a79401639acd05618adb5cef36534/avances-2026-12-07/dos-pesos-mixtos/PESO_COMUN_EN_EL_EXTERIOR.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/c453f80d1a7a79401639acd05618adb5cef36534/avances-2026-12-07/dos-pesos-mixtos/REVISION_PESO_COMUN_EN_EL_EXTERIOR.md).
Con crecimiento hasta el antepenúltimo grado basta una recta con todos los pesos exteriores iguales. Se agrega el caso de peso uno.
El tramo finito recorre 1 262 372 perfiles y verifica 10 551 114 parejas de parámetros.
Teorema candidato asistido por cómputo con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Intervalos por resta de filas en rango completo (c69a806)

[Intervalos por resta](https://github.com/alandaitch/stanley-corank3/blob/c69a8069f0f4334b78b290e2a6a764774e09928e/avances-2026-12-07/dos-pesos-mixtos/INTERVALOS_POR_RESTA.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/c69a8069f0f4334b78b290e2a6a764774e09928e/avances-2026-12-07/dos-pesos-mixtos/REVISION_INTERVALOS_POR_RESTA.md).
En rango completo con una altura adicional y sin relaciones cortas, basta una recta máxima de K puntos con r exteriores, K al menos cinco y 2K mayor que 3r menos cuatro.
La corrección de una fila con un hueco conserva el determinante.
Prueba candidata a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Dos caídas para todos los pesos uno y dos (4360b72)

[Perfiles de cinco a ocho unitarios](https://github.com/alandaitch/stanley-corank3/blob/4360b72f4cb57bbe1f6f981e1f4852683e5852d6/avances-2026-12-07/dos-pesos-mixtos/PERFILES_DE_CINCO_A_OCHO.md) completa las dos caídas para pesos uno y dos sin límite de cantidades.
La [revisión independiente](https://github.com/alandaitch/stanley-corank3/blob/4360b72f4cb57bbe1f6f981e1f4852683e5852d6/avances-2026-12-07/dos-pesos-mixtos/REVISION_PERFILES_DE_CINCO_A_OCHO.md) confirma el recorrido de 197 658 014 particiones de cortes.
Las 405 tuplas que requieren tabla dan 363 vectores distintos y se verifican los 6347 coeficientes.
Teorema candidato asistido por cómputo con dos vueltas por IA.
La vigésima cuarta tanda conserva treinta y dos entradas del 13.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Dos caídas con cinco a ocho unitarios y al menos 32 dobles (06dc43c)

Con las dos caídas finales, unitarios no todos colineales y seis o más exteriores a toda recta, [Ajustes de las sombras](https://github.com/alandaitch/stanley-corank3/blob/06dc43ca1673eef0a5204481ab255283aa58c500/avances-2026-12-07/dos-pesos-mixtos/AJUSTES_DE_SOMBRAS.md) cubre de seis a ocho unitarios y al menos 32 dobles.
[Cinco unitarios](https://github.com/alandaitch/stanley-corank3/blob/06dc43ca1673eef0a5204481ab255283aa58c500/avances-2026-12-07/dos-pesos-mixtos/CINCO_UNITARIOS_DOS_CAIDAS.md) completa el mismo tramo para cinco con una pieza triangular que aporta cuatro celdas más de edad dos.
Se ensayaron nueve geometrías de 37 puntos con hasta tres triángulos.
Pruebas candidatas a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Conversión a enteros con cuatro exteriores y una altura adicional (e8512ee)

Con pesos enteros sin relaciones cortas, una recta máxima de al menos cinco puntos y hasta cuatro exteriores, todo certificado real con una altura más que exteriores se convierte en entero.
[Dos etiquetas negativas](https://github.com/alandaitch/stanley-corank3/blob/e8512ee1f26192294973d4cc36c4a12410bdd239/avances-2026-12-07/dos-pesos-mixtos/DOS_ETIQUETAS_NEGATIVAS.md) trata el rango menor.
[Dos cambios de destino](https://github.com/alandaitch/stanley-corank3/blob/e8512ee1f26192294973d4cc36c4a12410bdd239/avances-2026-12-07/dos-pesos-mixtos/INTEGRIDAD_CON_DOS_CAMBIOS.md) e [Integridad con cuatro exteriores](https://github.com/alandaitch/stanley-corank3/blob/e8512ee1f26192294973d4cc36c4a12410bdd239/avances-2026-12-07/dos-pesos-mixtos/INTEGRIDAD_CON_CUATRO_EXTERIORES.md) cubren el rango completo con cotas más amplias. Falta la existencia real en general.
Pruebas candidatas a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Dos caídas para cuatro clases unitarias y las demás dobles (8b1b340)

Para exactamente cuatro clases unitarias del dual y las demás dobles basta crecimiento hasta el antepenúltimo grado.
[Sin terna](https://github.com/alandaitch/stanley-corank3/blob/8b1b340db229e7cb44cf0e05226316d2f58f0edc/avances-2026-12-07/dos-pesos-mixtos/CUATRO_UNITARIOS_INSERTOS.md) y [con terna](https://github.com/alandaitch/stanley-corank3/blob/8b1b340db229e7cb44cf0e05226316d2f58f0edc/avances-2026-12-07/dos-pesos-mixtos/CUATRO_UNITARIOS_TERNA.md) construyen los tamaños grandes a mano.
[Perfiles](https://github.com/alandaitch/stanley-corank3/blob/8b1b340db229e7cb44cf0e05226316d2f58f0edc/avances-2026-12-07/dos-pesos-mixtos/CUATRO_PERFILES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/8b1b340db229e7cb44cf0e05226316d2f58f0edc/avances-2026-12-07/dos-pesos-mixtos/REVISION_CUATRO_PERFILES.md) reúnen todas las ramas.
El recorrido trata 23 145 926 perfiles y la tabla contiene 107 certificados por divisores.
Teorema candidato asistido por cómputo con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Centros de pesos mixtos y alcance del redondeo por sitios (0160e06)

[Centros colineales de pesos mixtos](https://github.com/alandaitch/stanley-corank3/blob/0160e064c937c6cd8d1c34980a702c792b151870/avances-2026-12-07/dos-pesos-mixtos/CENTROS_COLINEALES_DE_PESOS_MIXTOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/0160e064c937c6cd8d1c34980a702c792b151870/avances-2026-12-07/dos-pesos-mixtos/REVISION_CENTROS_COLINEALES_DE_PESOS_MIXTOS.md).
Con dos caídas bastan exteriores de un mismo peso de al menos dos. Para menos de tres excepciones se usa un antecedente asistido por cómputo.
[Dos alturas iguales](https://github.com/alandaitch/stanley-corank3/blob/0160e064c937c6cd8d1c34980a702c792b151870/avances-2026-12-07/dos-pesos-mixtos/REDONDEO_CON_DOS_ALTURAS_IGUALES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/0160e064c937c6cd8d1c34980a702c792b151870/avances-2026-12-07/dos-pesos-mixtos/REVISION_REDONDEO_CON_DOS_ALTURAS_IGUALES.md) da un caso de redondeo.
[Dos hexágonos](https://github.com/alandaitch/stanley-corank3/blob/0160e064c937c6cd8d1c34980a702c792b151870/avances-2026-12-07/dos-pesos-mixtos/DOS_HEXAGONOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/0160e064c937c6cd8d1c34980a702c792b151870/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOS_HEXAGONOS.md) determina la cantidad mínima de sitios que deben moverse al menos una unidad en una familia infinita.
Pruebas candidatas a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Dos cadenas de centros colineales y desdoblamiento de una altura (313d626)

[Dos cadenas](https://github.com/alandaitch/stanley-corank3/blob/313d6269e839e7030e389ff190d34e70aafeac19/avances-2026-12-07/dos-pesos-mixtos/CADENAS_DE_CENTROS_COLINEALES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/313d6269e839e7030e389ff190d34e70aafeac19/avances-2026-12-07/dos-pesos-mixtos/REVISION_CADENAS_DE_CENTROS_COLINEALES.md).
Con tres centros colineales o más de peso común, otro peso común de al menos dos y crecimiento hasta el antepenúltimo grado, se obtiene el ideal puro.
[Dos semienteros](https://github.com/alandaitch/stanley-corank3/blob/313d6269e839e7030e389ff190d34e70aafeac19/avances-2026-12-07/dos-pesos-mixtos/DOS_SEMIENTEROS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/313d6269e839e7030e389ff190d34e70aafeac19/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOS_SEMIENTEROS.md).
Se realiza la excepción de las partes consecutivas. Dos redondeos conservan la identidad.
Pruebas candidatas a mano con dos vueltas por IA.
La vigésima tercera tanda conserva veintiséis entradas del 13.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Dos caídas con exactamente tres unitarios y los demás dobles (b250a1e)

Tras quitar los colazos, si el dual tiene tres clases unitarias y las demás son dobles, basta crecimiento hasta el antepenúltimo grado.
[Tres colineales](https://github.com/alandaitch/stanley-corank3/blob/b250a1e5ef829646f6914fdcfb1a673a7e94077e/avances-2026-12-07/dos-pesos-mixtos/TRES_UNITARIOS_COLINEALES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/b250a1e5ef829646f6914fdcfb1a673a7e94077e/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRES_UNITARIOS_COLINEALES.md).
[Conos en tres caras](https://github.com/alandaitch/stanley-corank3/blob/b250a1e5ef829646f6914fdcfb1a673a7e94077e/avances-2026-12-07/dos-pesos-mixtos/CONOS_EN_TRES_CARAS.md), [revisión A](https://github.com/alandaitch/stanley-corank3/blob/b250a1e5ef829646f6914fdcfb1a673a7e94077e/avances-2026-12-07/dos-pesos-mixtos/REVISION_CONOS_EN_TRES_CARAS.md) y [revisión B](https://github.com/alandaitch/stanley-corank3/blob/b250a1e5ef829646f6914fdcfb1a673a7e94077e/avances-2026-12-07/dos-pesos-mixtos/REVISION_CONOS_EN_TRES_CARAS_B.md).
El §1 admite además pesos arbitrarios en los tres puntos independientes bajo su condición de incidencias.
Pruebas candidatas a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Cinco mil unitarios, un límite del tablero y dos partes consecutivas (b17ea73)

[Cinco mil unitarios](https://github.com/alandaitch/stanley-corank3/blob/b17ea73d452cfd188762da0d7983d6404b339e73/avances-2026-12-07/dos-pesos-mixtos/MEJORA_5000.md) bastan para las dos caídas con los demás pesos arbitrarios.
[Un límite del tablero](https://github.com/alandaitch/stanley-corank3/blob/b17ea73d452cfd188762da0d7983d6404b339e73/avances-2026-12-07/dos-pesos-mixtos/TABLERO_CON_TRES_UNITARIOS.md) clasifica las violaciones de una condición necesaria y las resuelve por otra vía.
[Partes consecutivas](https://github.com/alandaitch/stanley-corank3/blob/b17ea73d452cfd188762da0d7983d6404b339e73/avances-2026-12-07/dos-pesos-mixtos/PARTES_CONSECUTIVAS.md) acota el denominador cuando se parte un peso.
Avances candidatos a mano y corolario asistido por sus antecedentes. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Dos caídas con muchos puntos unitarios y los demás pesos arbitrarios (b80127c)

[Triples colineales](https://github.com/alandaitch/stanley-corank3/blob/b80127c1e951daa0a01a8b8db5a0deba6f41a523/avances-2026-12-07/dos-pesos-mixtos/TRIPLES_COLINEALES_DOS_CAIDAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/b80127c1e951daa0a01a8b8db5a0deba6f41a523/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRIPLES_COLINEALES_DOS_CAIDAS.md).
[Seis o siete exteriores y corolario](https://github.com/alandaitch/stanley-corank3/blob/b80127c1e951daa0a01a8b8db5a0deba6f41a523/avances-2026-12-07/dos-pesos-mixtos/SEIS_Y_SIETE_EXTERIORES_DOS_CAIDAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/b80127c1e951daa0a01a8b8db5a0deba6f41a523/avances-2026-12-07/dos-pesos-mixtos/REVISION_SEIS_Y_SIETE_EXTERIORES_DOS_CAIDAS.md).
Tras quitar colazos bastan al menos 10¹⁵ puntos unitarios del dual y crecimiento hasta el antepenúltimo grado.
Resultados candidatos a mano y corolario asistido por sus antecedentes, con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Dos caídas con nueve unitarios y haces con una altura adicional (0f40bd0)

[Nueve unitarios](https://github.com/alandaitch/stanley-corank3/blob/0f40bd09e8ec3644de22afcbad64aa62d7e602c0/avances-2026-12-07/dos-pesos-mixtos/NUEVE_UNITARIOS.md), [tablero](https://github.com/alandaitch/stanley-corank3/blob/0f40bd09e8ec3644de22afcbad64aa62d7e602c0/avances-2026-12-07/dos-pesos-mixtos/REVISION_NUEVE_UNITARIOS.md) y [márgenes](https://github.com/alandaitch/stanley-corank3/blob/0f40bd09e8ec3644de22afcbad64aa62d7e602c0/avances-2026-12-07/dos-pesos-mixtos/REVISION_NUEVE_UNITARIOS_B.md).
Dos caídas con pesos uno y dos, nueve o más unitarios, tres o más dobles y seis exteriores por recta como mínimo.
[Haces](https://github.com/alandaitch/stanley-corank3/blob/0f40bd09e8ec3644de22afcbad64aa62d7e602c0/avances-2026-12-07/dos-pesos-mixtos/HACES_Y_RECTA_DOMINANTE.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/0f40bd09e8ec3644de22afcbad64aa62d7e602c0/avances-2026-12-07/dos-pesos-mixtos/REVISION_HACES_Y_RECTA_DOMINANTE.md).
Restricciones sobre las filas con una altura adicional.
Primera prueba asistida por cómputo y segunda a mano, candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Tres pesos con dos caídas y cambios de etiquetas en discos (ff1f814)

[Dos caídas](https://github.com/alandaitch/stanley-corank3/blob/ff1f8147d432f723a461deb166adfd77d5779fbf/avances-2026-12-07/dos-pesos-mixtos/TRES_PESOS_DOS_CAIDAS.md) y [refuerzo](https://github.com/alandaitch/stanley-corank3/blob/ff1f8147d432f723a461deb166adfd77d5779fbf/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRES_PESOS_DOS_CAIDAS.md).
Pesos hasta tres, triples de rango tres, al menos 5000 unitarios y ocho exteriores por recta.
[Conflictos](https://github.com/alandaitch/stanley-corank3/blob/ff1f8147d432f723a461deb166adfd77d5779fbf/avances-2026-12-07/dos-pesos-mixtos/CONFLICTOS_DE_CANCELACION.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/ff1f8147d432f723a461deb166adfd77d5779fbf/avances-2026-12-07/dos-pesos-mixtos/REVISION_CONFLICTOS_DE_CANCELACION.md).
Cotas para el cambio de etiquetas en ensayos dominantes con un grafo común.
Pruebas candidatas a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Una altura adicional y una cota para las duraciones (bc064c7)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/bc064c778c68094d1de93f2b8ba6ca34fa9c9378/avances-2026-12-07/dos-pesos-mixtos/UNA_ALTURA_Y_LOS_DESTINOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/bc064c778c68094d1de93f2b8ba6ca34fa9c9378/avances-2026-12-07/dos-pesos-mixtos/REVISION_UNA_ALTURA_Y_LOS_DESTINOS.md).
Clasificación con una altura adicional bajo las hipótesis de rango y separación de la nota.
Cada duración es menor que la segunda masa de recta aun sin esas hipótesis.
Prueba candidata a mano en dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Dos caídas finales con al menos cuarenta unitarios (ec990cd)

[Prueba](https://github.com/alandaitch/stanley-corank3/blob/ec990cd50d3fa72d70d9e0cd05d74b187e6b58a5/avances-2026-12-07/dos-pesos-mixtos/DOS_CAIDAS_UNITARIOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/ec990cd50d3fa72d70d9e0cd05d74b187e6b58a5/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOS_CAIDAS_UNITARIOS.md).
Máximo en el antepenúltimo grado, pesos uno y dos, al menos cuarenta unitarios y cuatro puntos o más fuera de cada recta.
Prueba candidata a mano en dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Límite del puente con herencia y libertad de las alturas (4987365)

[Arco](https://github.com/alandaitch/stanley-corank3/blob/49873659f03822244c458294d98f7693bad3cb8c/avances-2026-12-07/dos-pesos-mixtos/ARCO_DE_LIVIANOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/49873659f03822244c458294d98f7693bad3cb8c/avances-2026-12-07/dos-pesos-mixtos/REVISION_ARCO_DE_LIVIANOS.md).
Una familia infinita excluye el puente con herencia en cualquier orden.
Esto deja abierta la existencia de otros certificados.
[Espesores](https://github.com/alandaitch/stanley-corank3/blob/49873659f03822244c458294d98f7693bad3cb8c/avances-2026-12-07/dos-pesos-mixtos/ESPESORES_INDEPENDIENTES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/49873659f03822244c458294d98f7693bad3cb8c/avances-2026-12-07/dos-pesos-mixtos/REVISION_ESPESORES_INDEPENDIENTES.md).
Con una altura adicional, bajo separación aritmética, los caminos determinan los espesores.
[Pared](https://github.com/alandaitch/stanley-corank3/blob/49873659f03822244c458294d98f7693bad3cb8c/avances-2026-12-07/dos-pesos-mixtos/PARED_DE_TRES_SITIOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/49873659f03822244c458294d98f7693bad3cb8c/avances-2026-12-07/dos-pesos-mixtos/REVISION_PARED_DE_TRES_SITIOS.md).
Una familia de tres sitios exige saltos de tamaño no acotado.
Pruebas candidatas a mano con dos vueltas por IA.
La vigésima segunda tanda conserva dieciséis entradas del 13.
No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 30 de diciembre de 2026, vigésima novena tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumieron veinte entradas del 29 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 29 de diciembre de 2026. Tres caídas con muchos unitarios respecto de los triples (5689fa5)

[Muchos unitarios con triples](https://github.com/alandaitch/stanley-corank3/blob/5689fa59f8db8ad8192970ce94334335f5d7691f/avances-2026-12-07/dos-pesos-mixtos/MUCHOS_UNITARIOS_CON_TRIPLES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/5689fa59f8db8ad8192970ce94334335f5d7691f/avances-2026-12-07/dos-pesos-mixtos/REVISION_MUCHOS_UNITARIOS_CON_TRIPLES.md). Con tres caídas, pesos uno, dos y tres y t positivo de triples bastan 6 000 000(t+1) unitarios. Se dan además dos criterios en función de la masa exterior.
Prueba candidata a mano con antecedentes asistidos por cómputo y dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Insertar triples al tratar transversales de masa seis (0e0ec9e)

[Insertar pesos tres](https://github.com/alandaitch/stanley-corank3/blob/0e0ec9ea0fc170265ebfc35d643531f9b6776162/avances-2026-12-07/dos-pesos-mixtos/INSERTAR_PESOS_TRES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/0e0ec9ea0fc170265ebfc35d643531f9b6776162/avances-2026-12-07/dos-pesos-mixtos/REVISION_INSERTAR_PESOS_TRES.md). Con transversales de masa hasta seis y masa al menos 85 de unitarios y dobles fuera de cada recta por el centro, se admiten rayos de triples y uno mixto con triples. El §3 da otro criterio de reparto. El revisor contribuyó a corregir el §4.
Prueba candidata a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Exceso de parejas en el canje de rayos (dbd79c7)

[Exceso de parejas](https://github.com/alandaitch/stanley-corank3/blob/dbd79c75538185b6e13539e3723621fd30d931f9/avances-2026-12-07/dos-pesos-mixtos/EXCESO_DE_PAREJAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/dbd79c75538185b6e13539e3723621fd30d931f9/avances-2026-12-07/dos-pesos-mixtos/REVISION_EXCESO_DE_PAREJAS.md). Se quita una restricción del canje desde seis exteriores si hay un único centro de peso menor, o si el exterior es par y el punto distinguido pesa al menos el doble del peso común. Dos extensiones impares.
Prueba candidata a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Canje entre centros de pesos distintos (41f4471)

[Canje de rayos](https://github.com/alandaitch/stanley-corank3/blob/41f447169c112568992226c8d93c533cf1484be6/avances-2026-12-07/dos-pesos-mixtos/CANJE_DE_RAYOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/41f447169c112568992226c8d93c533cf1484be6/avances-2026-12-07/dos-pesos-mixtos/REVISION_CANJE_DE_RAYOS.md). Un grupo de tamaño k pasa a otro de tamaño k−1 cambiando el peso del centro. El ajuste de los grupos de uno y dos conserva la serie. El §2 trata centros de dos pesos separados por el peso exterior y un centro de peso libre.
Prueba candidata a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Transversales de masa hasta seis (1279c80)

[Tiras de cuatro filas](https://github.com/alandaitch/stanley-corank3/blob/1279c8067665e5d1517a9de6773300a7944899b1/avances-2026-12-07/dos-pesos-mixtos/TIRAS_DE_CUATRO_FILAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/1279c8067665e5d1517a9de6773300a7944899b1/avances-2026-12-07/dos-pesos-mixtos/REVISION_TIRAS_DE_CUATRO_FILAS.md). Se admiten transversales de masa hasta seis si no hay triples fuera del centro y la masa de unitarios y dobles fuera de cada recta por él es al menos 85. El revisor contribuyó a corregir la reserva de una plaza.
Prueba candidata a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Tres caídas desde dieciséis unitarios (095294d)

[Piezas de seis columnas](https://github.com/alandaitch/stanley-corank3/blob/095294dbfe646fd623a2fbfcf87a42f1e4e5eb11/avances-2026-12-07/dos-pesos-mixtos/PIEZAS_DE_SEIS_COLUMNAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/095294dbfe646fd623a2fbfcf87a42f1e4e5eb11/avances-2026-12-07/dos-pesos-mixtos/REVISION_PIEZAS_DE_SEIS_COLUMNAS.md). Ocho piezas reducen de veinte a dieciséis el mínimo de unitarios para tres caídas con pesos uno y dos, unitarios no colineales, al menos tres dobles y seis exteriores por recta.
Prueba candidata asistida por cómputo con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Dos puntos pesados y centros de peso cuatro con exteriores dobles (8aa670d)

[Dos puntos pesados y centros de peso cuatro](https://github.com/alandaitch/stanley-corank3/blob/8aa670dccf6333723131566a39ddf61102594fbf/avances-2026-12-07/dos-pesos-mixtos/FORMAS_DE_CUATRO.md) da una identidad para cualquier cantidad de caídas. Para tres caídas cubre dos cuádruples sin unitarios exteriores a su recta, exteriores de peso al menos tres y exteriores dobles con la condición sobre las particiones de los unitarios.
Prueba candidata a mano con antecedentes asistidos por cómputo y dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Veinte unitarios con tres caídas y distancia sin cota a los prefijos (58bf175)

[Franjas para tres caídas](https://github.com/alandaitch/stanley-corank3/blob/58bf17588cb947674a77794961286a07a59835d6/avances-2026-12-07/dos-pesos-mixtos/FRANJAS_PARA_TRES_CAIDAS.md) baja el umbral a veinte unitarios no colineales con tres dobles o más y seis exteriores por recta. [Ventanas disjuntas](https://github.com/alandaitch/stanley-corank3/blob/58bf17588cb947674a77794961286a07a59835d6/avances-2026-12-07/dos-pesos-mixtos/VENTANAS_DISJUNTAS.md) construye M-particiones de vectores de matroides a distancia arbitraria en sitios de toda realización con prefijos.
Pruebas candidatas, la primera asistida por cómputo y la segunda a mano. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Tres colores con puntos borrados en planos proyectivos y consecuencias para las cajas (1317914)

[Colores con puntos borrados](https://github.com/alandaitch/stanley-corank3/blob/1317914da317b18d4821994371e701e5d55d9e34/avances-2026-12-07/dos-pesos-mixtos/COLORES_CON_PUNTOS_BORRADOS.md) demuestra la extensión de las coloraciones sin rectas tricolores hasta 2q−3 borrados en planos de orden q. Con 2q−2 borrados y q al menos tres las únicas excepciones son los triángulos de la nota. Se obtienen restricciones sobre los árboles de cajas.
Prueba candidata a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Tres caídas con una clase de al menos cinco elementos (64ddd06)

[Tiras de dos columnas](https://github.com/alandaitch/stanley-corank3/blob/64ddd06052b7b33dc585be2af954d1ad39c359b8/avances-2026-12-07/dos-pesos-mixtos/TIRAS_DE_DOS_COLUMNAS.md) permite toda masa en un punto si las rectas que lo evitan pesan a lo sumo cinco. Incluye tres caídas con una clase de peso al menos cinco. Los programas recorren 14 363 946 particiones y verifican 133 certificados de marcas.
Prueba candidata asistida por cómputo con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Tres caídas con 224 unitarios y rigidez de tres cajas (a027f55)

[Tres caídas con unitarios y dobles](https://github.com/alandaitch/stanley-corank3/blob/a027f553c02b34fdcc173cb032d7a5f8b33840c8/avances-2026-12-07/dos-pesos-mixtos/TRES_CAIDAS_CON_UNITARIOS_Y_DOBLES.md) trata tres descensos con al menos 224 unitarios no colineales y seis exteriores por recta. [Tres cajas necesarias](https://github.com/alandaitch/stanley-corank3/blob/a027f553c02b34fdcc173cb032d7a5f8b33840c8/avances-2026-12-07/dos-pesos-mixtos/TRES_CAJAS_NECESARIAS.md) da una barrera al cambio de dos cajas y caracteriza las sumas de lados en cualquier corrango.
Pruebas candidatas con dos vueltas por IA. La primera es a mano y la segunda usa cómputo.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Ensayos finitos de M-particiones en cualquier corrango (2cd5530)

[Orígenes y subconjuntos](https://github.com/alandaitch/stanley-corank3/blob/2cd5530ec085c37bb37b5b2a7b851e11b1b59d96/avances-2026-12-07/dos-pesos-mixtos/ORIGENES_Y_SUBCONJUNTOS.md) recupera el árbol de toda M-partición en tres variables. En cualquier corrango basta un ensayo de pesos por cámara, con la condición de unicidad de la nota, para decidir si existen M-particiones para todos los pesos. También con prefijos.
Pruebas candidatas a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Siete cajas y la condición de prefijos (53c1b73)

[Siete cajas sin prefijos](https://github.com/alandaitch/stanley-corank3/blob/53c1b73aaae62f70703e24f2f4a1e6185c9b64af/avances-2026-12-07/dos-pesos-mixtos/SIETE_CAJAS_SIN_PREFIJOS.md) da una sucesión con una M-partición y sin realización con prefijos. No viene de una matroide. [Dos ideales de grado catorce](https://github.com/alandaitch/stanley-corank3/blob/53c1b73aaae62f70703e24f2f4a1e6185c9b64af/avances-2026-12-07/dos-pesos-mixtos/DOS_IDEALES_DE_GRADO_CATORCE.md) da un vector de matroide con dos ideales, de los cuales solo uno admite prefijos.
Pruebas candidatas a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. A lo sumo dos caídas para todos los pesos en corrango tres (d0a4066)

[Dos caídas en corrango tres](https://github.com/alandaitch/stanley-corank3/blob/d0a40662ecd6264e879d063d418a938944f12a0f/avances-2026-12-07/dos-pesos-mixtos/DOS_CAIDAS_EN_CORRANGO_TRES.md) reúne todos los pesos y tamaños si, tras quitar colazos, el vector tiene a lo sumo dos descensos estrictos. [Tres cortes entre triples](https://github.com/alandaitch/stanley-corank3/blob/d0a40662ecd6264e879d063d418a938944f12a0f/avances-2026-12-07/dos-pesos-mixtos/TRES_CORTES_ENTRE_TRIPLES.md) cubre la última rama desde masa 48 con hasta 34 unitarios. Dos dilataciones amplían el alcance.
Pruebas candidatas asistidas por cómputo con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Franjas con seis columnas y contacto para tres caídas (e0fe576)

[Triples de rango tres hasta masa 47](https://github.com/alandaitch/stanley-corank3/blob/e0fe5767348edf9c5133ac04c1cbaab35f6b41a2/avances-2026-12-07/dos-pesos-mixtos/TRIPLES_DE_RANGO_TRES_HASTA_43.md) usa franjas y 340 certificados con pesos hasta tres y dos caídas. [Contacto y tres caídas](https://github.com/alandaitch/stanley-corank3/blob/e0fe5767348edf9c5133ac04c1cbaab35f6b41a2/avances-2026-12-07/dos-pesos-mixtos/CONTACTO_Y_TRES_CAIDAS.md) trata masa hasta cinco en las rectas que evitan un punto bajo las condiciones de rayos de la nota.
Pruebas candidatas con dos vueltas por IA. La primera usa cómputo y la segunda es a mano.
La vigésima quinta tanda conserva cuarenta entradas del 13.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Uno o dos triples y filas con dos cortes mayores (3eb99b2)

[Siete y ocho unitarios](https://github.com/alandaitch/stanley-corank3/blob/3eb99b2a5151faf662b6f58bb4009247e9707c40/avances-2026-12-07/dos-pesos-mixtos/SIETE_Y_OCHO_CON_TRIPLES.md) completa uno o dos triples sin restricción de masa. [Filas con dos cortes mayores](https://github.com/alandaitch/stanley-corank3/blob/3eb99b2a5151faf662b6f58bb4009247e9707c40/avances-2026-12-07/dos-pesos-mixtos/FILAS_CON_DOS_CORTES.md) alcanza 35 unitarios cuando los triples tienen rango tres. Se piden pesos hasta tres y a lo sumo dos caídas.
Pruebas candidatas asistidas por cómputo con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Impares, triples colineales y tres órdenes (fd29fa2)

[Cinco a ocho impares](https://github.com/alandaitch/stanley-corank3/blob/fd29fa25c06e3d254fdc870aea93800530537555/avances-2026-12-07/dos-pesos-mixtos/CINCO_A_OCHO_IMPARES.md) cuenta cada triple en dos conjuntos. [Triples colineales](https://github.com/alandaitch/stanley-corank3/blob/fd29fa25c06e3d254fdc870aea93800530537555/avances-2026-12-07/dos-pesos-mixtos/TRIPLES_COLINEALES_TRAMO_FINITO.md) completa el caso de tres o más sobre una recta. Para ambas se piden dos caídas y pesos hasta tres. [Tres órdenes y pseudobosques](https://github.com/alandaitch/stanley-corank3/blob/fd29fa25c06e3d254fdc870aea93800530537555/avances-2026-12-07/dos-pesos-mixtos/TRES_ORDENES_Y_PSEUDOBOSQUES.md) permite pesos libres con la condición de intervalos de la nota.
Pruebas candidatas con dos vueltas por IA. Las dos primeras usan cómputo. La tercera es a mano.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Cuatro impares, cortes prescritos y ciclos con colores (c92357d)

[Cuatro impares mixtos](https://github.com/alandaitch/stanley-corank3/blob/c92357dacc90177116325fee4add3fc2cb490dba/avances-2026-12-07/dos-pesos-mixtos/CUATRO_IMPARES_MIXTOS.md) trata uno o dos triples con hasta cuatro puntos impares. [Reparto de los triples borrados](https://github.com/alandaitch/stanley-corank3/blob/c92357dacc90177116325fee4add3fc2cb490dba/avances-2026-12-07/dos-pesos-mixtos/REPARTO_DE_TRIPLES_BORRADOS.md) admite tres o más triples colineales, dos o más dobles exteriores y masa exterior desde 43. Ambas notas usan pesos hasta tres y dos caídas. [Ciclos de colores libres](https://github.com/alandaitch/stanley-corank3/blob/c92357dacc90177116325fee4add3fc2cb490dba/avances-2026-12-07/dos-pesos-mixtos/CICLOS_DE_COLORES_LIBRES.md) prolonga un núcleo con proyección prescrita para pesos arbitrarios.
Pruebas candidatas revisadas en dos vueltas por IA. Las dos primeras usan cómputo al incluir las reducciones. La tercera es a mano.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Uno o dos triples sin cota de masa con nueve unitarios (80c7a16)

[Tableros de dos triples o de uno](https://github.com/alandaitch/stanley-corank3/blob/80c7a16e2b897d373c06b68ee7cc68d88202fe99/avances-2026-12-07/dos-pesos-mixtos/TABLEROS_DE_DOS_TRIPLES.md) completa las masas menores que 48. Para pesos hasta tres, con uno o dos triples y al menos nueve unitarios, basta $h_{r-2}\ge h_{r-3}$. Se combinan interpolación de marcas y recuento de parejas. La [revisión](https://github.com/alandaitch/stanley-corank3/blob/80c7a16e2b897d373c06b68ee7cc68d88202fe99/avances-2026-12-07/dos-pesos-mixtos/REVISION_TABLEROS_DE_DOS_TRIPLES.md) reproduce 2 124 860 listas y 1666 coeficientes de 93 vectores.
Prueba candidata asistida por cómputo con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Cuarenta y ocho unitarios o un doble exterior (9134c1d)

[Bandas de triples](https://github.com/alandaitch/stanley-corank3/blob/9134c1d2db6623c06519d1da6ce5691df904d980/avances-2026-12-07/dos-pesos-mixtos/BANDAS_DE_TRIPLES.md) baja de 140 a 48 el umbral con triples no colineales. Se recorren 22 913 796 perfiles y 650 059 refinamientos. [Un doble exterior](https://github.com/alandaitch/stanley-corank3/blob/9134c1d2db6623c06519d1da6ce5691df904d980/avances-2026-12-07/dos-pesos-mixtos/UN_DOBLE_FUERA_DE_LOS_TRIPLES.md) trata tres o más triples colineales con un doble fuera, sin mínimo de unitarios. En ambas notas se suponen pesos hasta tres y se estudian las dos últimas caídas.
Pruebas candidatas asistidas por cómputo con revisión independiente y segunda lectura por IA.
No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 30 de diciembre de 2026, trigésima tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumieron quince entradas del 29 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 29 de diciembre de 2026. Umbral por densidad y un unitario sin umbral de masa (1d1b276)

[Densidad](https://github.com/alandaitch/stanley-corank3/blob/1d1b276d60116d73196864f9646a15e04aece743/avances-2026-12-07/dos-pesos-mixtos/TRES_CAIDAS_POR_DENSIDAD.md) baja el umbral con triples a 2 200 000 000. [Un unitario entre triples](https://github.com/alandaitch/stanley-corank3/blob/1d1b276d60116d73196864f9646a15e04aece743/avances-2026-12-07/dos-pesos-mixtos/UN_UNITARIO_ENTRE_TRIPLES.md) quita el umbral para transversales hasta seis y a lo sumo un unitario.
Pruebas candidatas con dos vueltas por IA y antecedentes computacionales en Densidad.
La vigésima séptima tanda conserva ocho entradas del 14.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Reducción finita de tres caídas con pesos hasta tres (7407cde)

[Exteriores dobles](https://github.com/alandaitch/stanley-corank3/blob/7407cde8cdec7428d86f1e05a19bf1074bb32b36/avances-2026-12-07/dos-pesos-mixtos/EXTERIORES_DOBLES_Y_RECTAS_LARGAS.md) completa las rectas largas. Para tres caídas con pesos hasta tres queda un intervalo finito de $K,W$ en el [relevo](https://github.com/alandaitch/stanley-corank3/blob/7407cde8cdec7428d86f1e05a19bf1074bb32b36/avances-2026-12-07/dos-pesos-mixtos/CONTINUAR_22.md). No se recorrió ese intervalo.
Prueba candidata con dos vueltas por IA y cómputo en antecedentes.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Cota 256 sin triples y ajustes de una unidad en las bandas (4e0c3dd)

[Dos diagonales sin triples](https://github.com/alandaitch/stanley-corank3/blob/4e0c3dd93dbbc6f46f243a9f7cc483da1d83c0c0/avances-2026-12-07/dos-pesos-mixtos/DOS_DIAGONALES_SIN_TRIPLES.md) da tres caídas para pesos uno y dos desde tres unitarios y $K≥256$. [Bandas](https://github.com/alandaitch/stanley-corank3/blob/4e0c3dd93dbbc6f46f243a9f7cc483da1d83c0c0/avances-2026-12-07/dos-pesos-mixtos/BANDAS_CON_EDADES_HASTA_DOS.md) obtiene los ajustes de una unidad para exteriores uniformes.
Pruebas candidatas a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Exteriores mixtos en una recta larga y una masa residual impar (9cb9dc8)

[Mezclas](https://github.com/alandaitch/stanley-corank3/blob/9cb9dc8ca6d6ec97e3a6abcf00dcca2de74eb920/avances-2026-12-07/dos-pesos-mixtos/MEZCLAS_EN_RECTAS_LARGAS.md) da tres caídas con pesos hasta tres y dos pesos exteriores si $K≥6$ y $W≥10^{12}K^4$. [Compensación](https://github.com/alandaitch/stanley-corank3/blob/9cb9dc8ca6d6ec97e3a6abcf00dcca2de74eb920/avances-2026-12-07/dos-pesos-mixtos/COMPENSACION_CON_MASA_IMPAR.md) admite una masa residual impar desde tres.
Pruebas candidatas con dos vueltas por IA. Cómputo en antecedentes de Mezclas.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Caminos de capas y rigidez en el plano afín (cb7b71e)

[Puntos omitidos](https://github.com/alandaitch/stanley-corank3/blob/cb7b71e9cbc7ebfa58f30542c77e048f1a7ed50e/avances-2026-12-07/dos-pesos-mixtos/PUNTOS_OMITIDOS_POR_UN_EJE.md) y [Plano](https://github.com/alandaitch/stanley-corank3/blob/cb7b71e9cbc7ebfa58f30542c77e048f1a7ed50e/avances-2026-12-07/dos-pesos-mixtos/PLANO_CON_UNA_ALTURA_MAS.md). Caminos en M-particiones y rigidez con una altura de más en planos de orden al menos 17 por la [revisión](https://github.com/alandaitch/stanley-corank3/blob/cb7b71e9cbc7ebfa58f30542c77e048f1a7ed50e/avances-2026-12-07/dos-pesos-mixtos/REVISION_PLANO_CON_UNA_ALTURA_MAS.md).
Pruebas candidatas a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Umbral exterior absoluto con triples y compensación de esquinas (95850a3)

[Umbral](https://github.com/alandaitch/stanley-corank3/blob/95850a33580a2a1a213cd4800aaf25d0cec19842/avances-2026-12-07/dos-pesos-mixtos/UMBRAL_ABSOLUTO_PARA_TRIPLES.md) y [Reserva](https://github.com/alandaitch/stanley-corank3/blob/95850a33580a2a1a213cd4800aaf25d0cec19842/avances-2026-12-07/dos-pesos-mixtos/RESERVA_DE_EDADES.md) dan tres caídas con pesos hasta tres y al menos un triple si $K≥10^55$, sin dependencia de su cantidad. [Compensar las esquinas](https://github.com/alandaitch/stanley-corank3/blob/95850a33580a2a1a213cd4800aaf25d0cec19842/avances-2026-12-07/dos-pesos-mixtos/COMPENSAR_LAS_ESQUINAS.md) quita las condiciones adicionales sobre triples para masas residuales pares.
Pruebas candidatas con cómputo en antecedentes de Umbral. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Recuperación entera en corrango cuatro y esquinas con triples (ccba400)

[Rango cuatro sin torsión](https://github.com/alandaitch/stanley-corank3/blob/ccba400d8574d5e8fc719f2862486558d9d7e8b5/avances-2026-12-07/dos-pesos-mixtos/RANGO_CUATRO_SIN_TORSION.md) recupera los pesos exteriores como combinaciones enteras de las alturas en el mínimo bajo las hipótesis de separación. [Esquinas](https://github.com/alandaitch/stanley-corank3/blob/ccba400d8574d5e8fc719f2862486558d9d7e8b5/avances-2026-12-07/dos-pesos-mixtos/ESQUINAS_PARA_MASAS_PARES.md) permite varios rayos mixtos con triples bajo las condiciones de su §1.
Pruebas candidatas a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Tres caídas desde once unitarios y con masa exterior grande frente a los triples (dae5d85)

[Once unitarios](https://github.com/alandaitch/stanley-corank3/blob/dae5d859bc3b245f943aa0a35b533413c4b11559/avances-2026-12-07/dos-pesos-mixtos/ONCE_UNITARIOS_Y_TRES_CAIDAS.md) no colineales, al menos tres dobles y seis exteriores por recta, sin otros pesos. [Diagonales](https://github.com/alandaitch/stanley-corank3/blob/dae5d859bc3b245f943aa0a35b533413c4b11559/avances-2026-12-07/dos-pesos-mixtos/DIAGONALES_CON_UNITARIOS.md) para pesos hasta tres con $t≥1$ triples y $K≥30000(t+1)$.
Candidatos con cómputo en Once y en antecedentes de Diagonales. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Tres caídas con un cuádruple y todos los exteriores dobles (181587f)

[Promover un centro](https://github.com/alandaitch/stanley-corank3/blob/181587f55ba2c43cfa961a91ede415e47ab8bad2/avances-2026-12-07/dos-pesos-mixtos/PROMOVER_UN_CENTRO.md) quita toda la salvedad del caso 2 de Formas de cuatro. Basta una recta con un cuádruple y todos los exteriores dobles si se permiten a lo sumo tres caídas. [Revisión](https://github.com/alandaitch/stanley-corank3/blob/181587f55ba2c43cfa961a91ede415e47ab8bad2/avances-2026-12-07/dos-pesos-mixtos/REVISION_PROMOVER_UN_CENTRO.md) con 2388 ideales.
Transformación candidata a mano, corolario con antecedentes asistidos por cómputo. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Cota de alturas en todo corrango sin exigir M-partición (3583a56)

[Alturas por paridad](https://github.com/alandaitch/stanley-corank3/blob/3583a56bbcf4c3a76b200df3dba4cf5dbf2348e8/avances-2026-12-07/dos-pesos-mixtos/ALTURAS_POR_PARIDAD.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/3583a56bbcf4c3a76b200df3dba4cf5dbf2348e8/avances-2026-12-07/dos-pesos-mixtos/REVISION_ALTURAS_POR_PARIDAD.md). En todo corrango, los subespacios racionales de dimensión máxima que anulan tras exponenciar el polinomio de los generadores corresponden a hiperplanos de tamaño máximo. Se obtiene una cota de alturas por eje para todos los certificados y una condición de igualdad con denominadores impares.
Prueba candidata a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Tres caídas para dobles y triples con exterior grande (e0cd79a)

[Dos diagonales nuevas y una edad cuatro](https://github.com/alandaitch/stanley-corank3/blob/e0cd79a9e05546f959a041562557574a2b1afeb5/avances-2026-12-07/dos-pesos-mixtos/DOS_DIAGONALES_Y_EDAD_CUATRO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/e0cd79a9e05546f959a041562557574a2b1afeb5/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOS_DIAGONALES_Y_EDAD_CUATRO.md). Para tres caídas con dobles y al menos tres triples sin otros pesos basta K≥250 000. La nota incluye dos criterios con K≥10 000.
Prueba candidata con tablas finitas y dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Paridad y altura mínima en todo corrango para M-particiones (1e09cac)

[Impares en cualquier rango](https://github.com/alandaitch/stanley-corank3/blob/1e09cacfc36619ec8b32bd58ba741bc2e0857d93/avances-2026-12-07/dos-pesos-mixtos/IMPARES_EN_CUALQUIER_RANGO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/1e09cacfc36619ec8b32bd58ba741bc2e0857d93/avances-2026-12-07/dos-pesos-mixtos/REVISION_IMPARES_EN_CUALQUIER_RANGO.md). La evaluación de Tutte en (1,−1) detecta los generadores por paridad. Una selección de lados tiene rango mínimo sobre los racionales o en característica dos si y solo si evita un hiperplano de tamaño máximo.
Prueba candidata a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Tres caídas desde doce unitarios (7f9150e)

[Doce unitarios y tres caídas](https://github.com/alandaitch/stanley-corank3/blob/7f9150ef909fa288e43ea4699987f61a87a61d21/avances-2026-12-07/dos-pesos-mixtos/DOCE_UNITARIOS_Y_TRES_CAIDAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/7f9150ef909fa288e43ea4699987f61a87a61d21/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOCE_UNITARIOS_Y_TRES_CAIDAS.md). Con pesos uno y dos, unitarios no todos colineales, al menos tres dobles y seis exteriores por recta se baja a doce el umbral de unitarios.
Prueba candidata asistida por cómputo con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Lo que genera elegir un lado por caja (62b77a2)

[Elección de un lado](https://github.com/alandaitch/stanley-corank3/blob/62b77a267339a5160c2f78d057d0a4eddb3ad3c5/avances-2026-12-07/dos-pesos-mixtos/ELECCION_DE_UN_LADO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/62b77a267339a5160c2f78d057d0a4eddb3ad3c5/avances-2026-12-07/dos-pesos-mixtos/REVISION_ELECCION_DE_UN_LADO.md). En un reparto de los generadores se elige un lado por terna. Los indicadores elegidos generan en enteros los puntos fuera de una recta. El rango mínimo se alcanza en cualquier cuerpo y determina el tamaño de la mayor recta.
Pruebas candidatas a mano con dos vueltas por IA.
La vigésima sexta tanda conserva treinta y seis entradas del 13.
No hay prueba general. Ningún humano revisó este texto.

### 29 de diciembre de 2026. Tres caídas desde trece unitarios (68cd93a)

[Trece unitarios y tres caídas](https://github.com/alandaitch/stanley-corank3/blob/68cd93aeb07bf46a7b56582cc1b866984d5dc243/avances-2026-12-07/dos-pesos-mixtos/TRECE_UNITARIOS_Y_TRES_CAIDAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/68cd93aeb07bf46a7b56582cc1b866984d5dc243/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRECE_UNITARIOS_Y_TRES_CAIDAS.md). Se baja de dieciséis a trece el mínimo suficiente de unitarios para pesos uno y dos, unitarios no colineales, al menos tres dobles y seis exteriores por recta.
Prueba candidata asistida por cómputo con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 30 de diciembre de 2026, trigésima primera tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumieron dieciséis entradas del 30 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 30 de diciembre de 2026. Transversales acotadas y cuatro caídas con suficientes puntos (f03cafa)

[Transversales acotadas](https://github.com/alandaitch/stanley-corank3/blob/f03cafa7fa57167871bb771c8bc757f246fa6c38/avances-2026-12-07/dos-pesos-mixtos/TRANSVERSALES_ACOTADAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/f03cafa7fa57167871bb771c8bc757f246fa6c38/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRANSVERSALES_ACOTADAS.md). TACT1, a mano. Para cualquier cota fija de la masa de las rectas que evitan un punto, bastan suficientes puntos fuera de cada rayo por él. Se elimina la condición sobre los pesos uno y dos de CCD1.
[Tiras con seis exteriores](https://github.com/alandaitch/stanley-corank3/blob/f03cafa7fa57167871bb771c8bc757f246fa6c38/avances-2026-12-07/dos-pesos-mixtos/TIRAS_CON_SEIS_EXTERIORES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/f03cafa7fa57167871bb771c8bc757f246fa6c38/avances-2026-12-07/dos-pesos-mixtos/REVISION_TIRAS_CON_SEIS_EXTERIORES.md). TSX1 completa el caso de cuatro caídas para suficientes puntos en la simplificación y pesos arbitrarios. Prueba asistida por cómputo con 206 períodos y una pieza especial. Ninguno de los dos resultados da umbral explícito.
[Frecuencias por intervalos](https://github.com/alandaitch/stanley-corank3/blob/f03cafa7fa57167871bb771c8bc757f246fa6c38/avances-2026-12-07/dos-pesos-mixtos/FRECUENCIAS_POR_INTERVALOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/f03cafa7fa57167871bb771c8bc757f246fa6c38/avances-2026-12-07/dos-pesos-mixtos/REVISION_FRECUENCIAS_POR_INTERVALOS.md). Se obtienen regiones de interioridad por proyección.
[Compresión por paridad](https://github.com/alandaitch/stanley-corank3/blob/f03cafa7fa57167871bb771c8bc757f246fa6c38/avances-2026-12-07/dos-pesos-mixtos/COMPRESION_POR_PARIDAD.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/f03cafa7fa57167871bb771c8bc757f246fa6c38/avances-2026-12-07/dos-pesos-mixtos/REVISION_COMPRESION_POR_PARIDAD.md). Se agrupan las listas por promedios enteros.
[Tablero de frecuencias](https://github.com/alandaitch/stanley-corank3/blob/f03cafa7fa57167871bb771c8bc757f246fa6c38/avances-2026-12-07/dos-pesos-mixtos/TABLERO_DE_FRECUENCIAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/f03cafa7fa57167871bb771c8bc757f246fa6c38/avances-2026-12-07/dos-pesos-mixtos/REVISION_TABLERO_DE_FRECUENCIAS.md). Se realizan las cuentas enteras a varias escalas.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Frecuencias y cambios enteros en cuadrados finitos (72e3b68)

[Cara cuadrada finita](https://github.com/alandaitch/stanley-corank3/blob/72e3b68d5ebc1f1bcac63bdeb635937145fa0c1e/avances-2026-12-07/dos-pesos-mixtos/CARA_CUADRADA_FINITA.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/72e3b68d5ebc1f1bcac63bdeb635937145fa0c1e/avances-2026-12-07/dos-pesos-mixtos/REVISION_CARA_CUADRADA_FINITA.md). Interioridad para cuadrados de edad máxima dos veces la separación menos dos.
[Diagramas en L](https://github.com/alandaitch/stanley-corank3/blob/72e3b68d5ebc1f1bcac63bdeb635937145fa0c1e/avances-2026-12-07/dos-pesos-mixtos/DIAGRAMAS_EN_L_FINITOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/72e3b68d5ebc1f1bcac63bdeb635937145fa0c1e/avances-2026-12-07/dos-pesos-mixtos/REVISION_DIAGRAMAS_EN_L_FINITOS.md). TDRL1 permite insertar diagramas de retícula con relleno rectangular elegido, si hay un paso adicional de edad.
[Interior de rectángulos](https://github.com/alandaitch/stanley-corank3/blob/72e3b68d5ebc1f1bcac63bdeb635937145fa0c1e/avances-2026-12-07/dos-pesos-mixtos/INTERIOR_DE_RECTANGULOS_FINITOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/72e3b68d5ebc1f1bcac63bdeb635937145fa0c1e/avances-2026-12-07/dos-pesos-mixtos/REVISION_INTERIOR_DE_RECTANGULOS_FINITOS.md). ICRF1 da la interioridad de cualquier rectángulo de lados al menos dos en su cara con cuadrados finitos y marco común.
[Cambios en cuadrados finitos](https://github.com/alandaitch/stanley-corank3/blob/72e3b68d5ebc1f1bcac63bdeb635937145fa0c1e/avances-2026-12-07/dos-pesos-mixtos/CAMBIOS_EN_CUADRADOS_FINITOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/72e3b68d5ebc1f1bcac63bdeb635937145fa0c1e/avances-2026-12-07/dos-pesos-mixtos/REVISION_CAMBIOS_EN_CUADRADOS_FINITOS.md). Se genera el retículo entero de área cero que respeta los empates iniciales.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Pesos menores y cola convexa en el tablero de rayos (d37d659)

[Déficit de pesos menores](https://github.com/alandaitch/stanley-corank3/blob/d37d659f681abfead4b5c715684e25e6293c4679/avances-2026-12-07/dos-pesos-mixtos/DEFICIT_DE_PESOS_MENORES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/d37d659f681abfead4b5c715684e25e6293c4679/avances-2026-12-07/dos-pesos-mixtos/REVISION_DEFICIT_DE_PESOS_MENORES.md). DPM1 ajusta las pérdidas iniciales si hay una cantidad acotada de puntos de peso menor que la separación, bajo las condiciones de masa y de edad de la nota.
[Islas de cola convexa](https://github.com/alandaitch/stanley-corank3/blob/d37d659f681abfead4b5c715684e25e6293c4679/avances-2026-12-07/dos-pesos-mixtos/ISLAS_DE_COLA_CONVEXA.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/d37d659f681abfead4b5c715684e25e6293c4679/avances-2026-12-07/dos-pesos-mixtos/REVISION_ISLAS_DE_COLA_CONVEXA.md). Se construyen colas convexas de soporte finito por encima de dos veces la separación menos dos, con protección frente al exterior.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Cuatro caídas con muchos exteriores, separación y cambios enteros (2793336)

[Borde de tres por tres](https://github.com/alandaitch/stanley-corank3/blob/27933367df9c067a5c54f8bc8f05479ff5e10746/avances-2026-12-07/dos-pesos-mixtos/BORDE_DE_TRES_POR_TRES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/27933367df9c067a5c54f8bc8f05479ff5e10746/avances-2026-12-07/dos-pesos-mixtos/REVISION_BORDE_DE_TRES_POR_TRES.md). Para cuatro caídas y pesos arbitrarios basta que haya suficientes puntos fuera de cada recta. El certificado tiene 93 piezas y 67 910 celdas.
[Cambios enteros](https://github.com/alandaitch/stanley-corank3/blob/27933367df9c067a5c54f8bc8f05479ff5e10746/avances-2026-12-07/dos-pesos-mixtos/CAMBIOS_ENTEROS_EN_LA_CARA.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/27933367df9c067a5c54f8bc8f05479ff5e10746/avances-2026-12-07/dos-pesos-mixtos/REVISION_CAMBIOS_ENTEROS_EN_LA_CARA.md). Generación del retículo de variaciones para separación arbitraria en patrones periódicos.
[Dos marcas por bloque](https://github.com/alandaitch/stanley-corank3/blob/27933367df9c067a5c54f8bc8f05479ff5e10746/avances-2026-12-07/dos-pesos-mixtos/DOS_MARCAS_POR_BLOQUE.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/27933367df9c067a5c54f8bc8f05479ff5e10746/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOS_MARCAS_POR_BLOQUE.md). Contorno de rayos con pocas masas excepcionales y reserva de una cuadrícula.
Pruebas candidatas con dos vueltas por IA.
La vigésima novena tanda conserva veinte entradas del 29.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Muchos puntos de peso uno o dos y períodos generales (1f94df4)

[Centros con dobles](https://github.com/alandaitch/stanley-corank3/blob/1f94df4fd120fdac73b4aabe25fc1b0720912ccd/avances-2026-12-07/dos-pesos-mixtos/CENTROS_CON_DOBLES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/1f94df4fd120fdac73b4aabe25fc1b0720912ccd/avances-2026-12-07/dos-pesos-mixtos/REVISION_CENTROS_CON_DOBLES.md). Para masa transversal acotada bastan muchos puntos de peso uno o dos y muchos exteriores a cada rayo.
[Períodos generales](https://github.com/alandaitch/stanley-corank3/blob/1f94df4fd120fdac73b4aabe25fc1b0720912ccd/avances-2026-12-07/dos-pesos-mixtos/PERIODOS_GENERALES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/1f94df4fd120fdac73b4aabe25fc1b0720912ccd/avances-2026-12-07/dos-pesos-mixtos/REVISION_PERIODOS_GENERALES.md). Interioridad de todos los rectángulos en el cono periódico bajo sus igualdades iniciales.
[Rotación en dos rayos](https://github.com/alandaitch/stanley-corank3/blob/1f94df4fd120fdac73b4aabe25fc1b0720912ccd/avances-2026-12-07/dos-pesos-mixtos/ROTACION_EN_DOS_RAYOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/1f94df4fd120fdac73b4aabe25fc1b0720912ccd/avances-2026-12-07/dos-pesos-mixtos/REVISION_ROTACION_EN_DOS_RAYOS.md). Para masa transversal hasta ocho y pesos exteriores al menos dos, caso de dobles en dos rayos con una condición sobre las ternas.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Incidencias con dobles y cuatro caídas en el tablero ordinario (94b96eb)

[Incidencias con dobles](https://github.com/alandaitch/stanley-corank3/blob/94b96ebbaba27704021dae4788e4c272978c73b5/avances-2026-12-07/dos-pesos-mixtos/INCIDENCIAS_CON_DOBLES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/94b96ebbaba27704021dae4788e4c272978c73b5/avances-2026-12-07/dos-pesos-mixtos/REVISION_INCIDENCIAS_CON_DOBLES.md). Con pesos exteriores al menos dos y masa transversal acotada basta una cantidad lineal suficientemente grande de incidencias de dobles.
[Cuatro caídas con dobles](https://github.com/alandaitch/stanley-corank3/blob/94b96ebbaba27704021dae4788e4c272978c73b5/avances-2026-12-07/dos-pesos-mixtos/CUATRO_CAIDAS_CON_DOBLES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/94b96ebbaba27704021dae4788e4c272978c73b5/avances-2026-12-07/dos-pesos-mixtos/REVISION_CUATRO_CAIDAS_CON_DOBLES.md). Para pesos hasta cinco, un criterio de densidad en el tablero ordinario. Se usa Tres colas, asistida por cómputo, para un caso.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Parches con dobles y períodos con triples (8ef8221)

[Parches con dobles](https://github.com/alandaitch/stanley-corank3/blob/8ef822108390313e8407fc27f232de7e9e44fef8/avances-2026-12-07/dos-pesos-mixtos/PARCHES_CON_DOBLES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/8ef822108390313e8407fc27f232de7e9e44fef8/avances-2026-12-07/dos-pesos-mixtos/REVISION_PARCHES_CON_DOBLES.md). Ajuste de frecuencias enteras en tableros finitos con suficientes rectángulos de dos tipos, incluso con defectos protegidos.
[Períodos con triples](https://github.com/alandaitch/stanley-corank3/blob/8ef822108390313e8407fc27f232de7e9e44fef8/avances-2026-12-07/dos-pesos-mixtos/PERIODOS_CON_TRIPLES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/8ef822108390313e8407fc27f232de7e9e44fef8/avances-2026-12-07/dos-pesos-mixtos/REVISION_PERIODOS_CON_TRIPLES.md). Interioridad del rectángulo de tres por b bajo las dos primeras igualdades para todo b desde tres.
Pruebas candidatas a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Contacto y períodos con dobles (a352eca)

[Contacto con dobles](https://github.com/alandaitch/stanley-corank3/blob/a352ecac77b6d5bdaf6c252e5199acdedcdf9999/avances-2026-12-07/dos-pesos-mixtos/CONTACTO_CON_DOBLES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/a352ecac77b6d5bdaf6c252e5199acdedcdf9999/avances-2026-12-07/dos-pesos-mixtos/REVISION_CONTACTO_CON_DOBLES.md). Con pesos exteriores al menos dos y transversales de masa hasta ocho, basta que todos los dobles o todos los de mayor peso estén en un rayo.
[Períodos con dobles](https://github.com/alandaitch/stanley-corank3/blob/a352ecac77b6d5bdaf6c252e5199acdedcdf9999/avances-2026-12-07/dos-pesos-mixtos/PERIODOS_CON_DOBLES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/a352ecac77b6d5bdaf6c252e5199acdedcdf9999/avances-2026-12-07/dos-pesos-mixtos/REVISION_PERIODOS_CON_DOBLES.md). Interioridad del rectángulo de dos por b en el cono periódico bajo la primera igualdad, para todo b desde dos.
Pruebas candidatas a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Cruces repetidos con un unitario y al menos dos triples por rayo mixto (195e5f5)

[Cruces repetidos](https://github.com/alandaitch/stanley-corank3/blob/195e5f5ef918f02c80ea1b4f2b7bec78bedb54e0/avances-2026-12-07/dos-pesos-mixtos/CRUCES_REPETIDOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/195e5f5ef918f02c80ea1b4f2b7bec78bedb54e0/avances-2026-12-07/dos-pesos-mixtos/REVISION_CRUCES_REPETIDOS.md). Con transversales de masa a lo sumo seis se admiten al menos 86 rayos con un unitario y al menos dos triples cada uno, y los demás de solo triples.
Prueba candidata a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Muchos unitarios y muchos exteriores para cualquier número fijo de caídas (4eaafb9)

[Exterior sin cota](https://github.com/alandaitch/stanley-corank3/blob/4eaafb91ee7701e8f0ce635060fec5c60b58ef34/avances-2026-12-07/dos-pesos-mixtos/EXTERIOR_SIN_COTA.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/4eaafb91ee7701e8f0ce635060fec5c60b58ef34/avances-2026-12-07/dos-pesos-mixtos/REVISION_EXTERIOR_SIN_COTA.md). Para cualquier k fijo y a lo sumo k caídas bastan suficientes puntos de peso uno y suficientes puntos exteriores a cada recta. La constante no es explícita.
[Rayos de hasta cinco](https://github.com/alandaitch/stanley-corank3/blob/4eaafb91ee7701e8f0ce635060fec5c60b58ef34/avances-2026-12-07/dos-pesos-mixtos/RAYOS_DE_HASTA_CINCO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/4eaafb91ee7701e8f0ce635060fec5c60b58ef34/avances-2026-12-07/dos-pesos-mixtos/REVISION_RAYOS_DE_HASTA_CINCO.md). Con exteriores unitarios se admiten todos los rayos ordinarios hasta cuatro y se da una condición para cada máximo mayor.
Pruebas candidatas con dos vueltas por IA. Rayos incluye cómputo.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Muchas incidencias de unitarios con cualquier número fijo de caídas (e13d47a)

[Incidencias](https://github.com/alandaitch/stanley-corank3/blob/e13d47ad4cc3587613e5fb13c931d3cc9837d3fa/avances-2026-12-07/dos-pesos-mixtos/INCIDENCIAS_SIN_COTA.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/e13d47ad4cc3587613e5fb13c931d3cc9837d3fa/avances-2026-12-07/dos-pesos-mixtos/REVISION_INCIDENCIAS_SIN_COTA.md). Para cualquier cota fija k en el número de caídas basta que 3h_r − h_(r−1) sea al menos c(k) veces la cantidad de puntos de la simplificación dual. La existencia de la constante se obtiene por subsucesiones.
[Cruzar las parejas](https://github.com/alandaitch/stanley-corank3/blob/e13d47ad4cc3587613e5fb13c931d3cc9837d3fa/avances-2026-12-07/dos-pesos-mixtos/CRUZAR_LAS_PAREJAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/e13d47ad4cc3587613e5fb13c931d3cc9837d3fa/avances-2026-12-07/dos-pesos-mixtos/REVISION_CRUZAR_LAS_PAREJAS.md). Transversales de masa hasta seis con al menos 86 rayos de un unitario y a lo sumo un triple, y los demás de solo triples.
Pruebas candidatas a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Un patrón periódico para cualquier cantidad de caídas y dos masas residuales impares (01e035a)

[Edades sin cota](https://github.com/alandaitch/stanley-corank3/blob/01e035af04087099e734e1781eee28272974d283/avances-2026-12-07/dos-pesos-mixtos/EDADES_SIN_COTA.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/01e035af04087099e734e1781eee28272974d283/avances-2026-12-07/dos-pesos-mixtos/REVISION_EDADES_SIN_COTA.md). Para cualquier cantidad de caídas se da una condición suficiente en el vector h con constante explícita. Un patrón periódico cuyas frecuencias positivas crecen de una en una permite corregir todas las edades.
[Dos masas residuales impares](https://github.com/alandaitch/stanley-corank3/blob/01e035af04087099e734e1781eee28272974d283/avances-2026-12-07/dos-pesos-mixtos/DOS_MASAS_RESIDUALES_IMPARES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/01e035af04087099e734e1781eee28272974d283/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOS_MASAS_RESIDUALES_IMPARES.md). Con transversales de masa hasta seis y masa residual de al menos 85 fuera del máximo se permiten dos masas impares.
Pruebas candidatas a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Bajar el umbral de tres caídas y permitir masa exterior ocho sin limitar las caídas (84e7011)

[Umbral](https://github.com/alandaitch/stanley-corank3/blob/84e70110a48dd30f4cc30dc9c39cac1c4ccb1992/avances-2026-12-07/dos-pesos-mixtos/UMBRAL_PARA_TRES_CAIDAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/84e70110a48dd30f4cc30dc9c39cac1c4ccb1992/avances-2026-12-07/dos-pesos-mixtos/REVISION_UMBRAL_PARA_TRES_CAIDAS.md). Para tres caídas se baja la cota a 10^23 + 5 tras quitar colazos. El intervalo pendiente sigue siendo enorme.
[Torneos](https://github.com/alandaitch/stanley-corank3/blob/84e70110a48dd30f4cc30dc9c39cac1c4ccb1992/avances-2026-12-07/dos-pesos-mixtos/TORNEOS_DE_CORTES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/84e70110a48dd30f4cc30dc9c39cac1c4ccb1992/avances-2026-12-07/dos-pesos-mixtos/REVISION_TORNEOS_DE_CORTES.md). Sin límite de caídas basta masa exterior a una recta hasta ocho, o nueve con al menos ocho puntos exteriores, o diez con diez puntos exteriores.
Pruebas candidatas con cómputo y dos vueltas por IA.
La vigésima octava tanda conserva diecinueve entradas del 29.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Reducción finita para tres caídas con pesos arbitrarios (1d1a3d7)

[Acotar](https://github.com/alandaitch/stanley-corank3/blob/1d1a3d7b90173a4f2d4c965b0b070b08cef6af99/avances-2026-12-07/dos-pesos-mixtos/ACOTAR_TRES_CAIDAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/1d1a3d7b90173a4f2d4c965b0b070b08cef6af99/avances-2026-12-07/dos-pesos-mixtos/REVISION_ACOTAR_TRES_CAIDAS.md). En corrango tres con a lo sumo tres caídas basta $n≥10^{185}+5$ sin colazos. No se recorrió el intervalo restante.
Candidato con cómputo previo y dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Cuádruples con muchas incidencias y rayos con una masa impar (9871086)

[Ajustes](https://github.com/alandaitch/stanley-corank3/blob/9871086f15e3acc412c1009ee0f3fbcff2f6c4c6/avances-2026-12-07/dos-pesos-mixtos/AJUSTES_CON_MUCHAS_INCIDENCIAS.md) resuelve las ramas restantes de cuádruples con muchas incidencias en los dos regímenes. [El rayo de una unidad](https://github.com/alandaitch/stanley-corank3/blob/9871086f15e3acc412c1009ee0f3fbcff2f6c4c6/avances-2026-12-07/dos-pesos-mixtos/EL_RAYO_DE_UNA_UNIDAD.md) admite masa residual impar única de valor uno.
Pruebas candidatas a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Cambios unitarios en tres frecuencias y cuádruples con pocas incidencias (04677e0)

[Columnas](https://github.com/alandaitch/stanley-corank3/blob/04677e003c13bc6f9aaf09475a500dcf657e968e/avances-2026-12-07/dos-pesos-mixtos/COLUMNAS_DE_CUATRO_Y_TRES_CAIDAS.md) ajusta tres frecuencias. [Pocas incidencias](https://github.com/alandaitch/stanley-corank3/blob/04677e003c13bc6f9aaf09475a500dcf657e968e/avances-2026-12-07/dos-pesos-mixtos/POCAS_INCIDENCIAS_Y_CUADRUPLES.md) y [Recta larga](https://github.com/alandaitch/stanley-corank3/blob/04677e003c13bc6f9aaf09475a500dcf657e968e/avances-2026-12-07/dos-pesos-mixtos/CUATRO_Y_EXTERIORES_MIXTOS.md) permiten cuádruples.
Pruebas candidatas con dos vueltas por IA y algunos antecedentes asistidos.
No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 30 de diciembre de 2026, trigésima segunda tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumieron dieciséis entradas del 30 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 30 de diciembre de 2026. Peso exterior común sin condición aritmética (4552351)

[Intercambiar alturas](https://github.com/alandaitch/stanley-corank3/blob/45523514f68a3764cf7d977eb879a070c9a53f50/avances-2026-12-07/dos-pesos-mixtos/INTERCAMBIAR_ALTURAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/45523514f68a3764cf7d977eb879a070c9a53f50/avances-2026-12-07/dos-pesos-mixtos/REVISION_INTERCAMBIAR_ALTURAS.md). IAL1 resuelve el caso de peso exterior común con suficientes centros de un peso fijo sin hipótesis aritmética. La última pareja de columnas permite redistribuir las alturas módulo ese peso.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Cambios de frecuencias en ternas de columnas (9abfb5f)

[Pulsos de ternas](https://github.com/alandaitch/stanley-corank3/blob/9abfb5f7b5cad09a967912560e7a30f1073911b9/avances-2026-12-07/dos-pesos-mixtos/PULSOS_DE_TERNAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/9abfb5f7b5cad09a967912560e7a30f1073911b9/avances-2026-12-07/dos-pesos-mixtos/REVISION_PULSOS_DE_TERNAS.md). PTNA1 da cambios enteros con dos empates iniciales para dos alturas disponibles y un ancho suficientemente grande y múltiplo de tres. La prueba permite alturas sin cota con las condiciones del §1 y usa un certificado de diez piezas pequeñas.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Un orden de las parejas sin reserva de centros (c962577)

[Orden de parejas](https://github.com/alandaitch/stanley-corank3/blob/c96257740c1ed748883a1b086a071f33a82d1c82/avances-2026-12-07/dos-pesos-mixtos/ORDEN_DE_PAREJAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/c96257740c1ed748883a1b086a071f33a82d1c82/avances-2026-12-07/dos-pesos-mixtos/REVISION_ORDEN_DE_PAREJAS.md). ODP1 admite pesos arbitrarios sin reserva si todas las rectas sin centro son parejas y cada centro tiene a lo sumo un grupo no unitario de tamaño dos y ningún grupo mayor. ODP2 combina el orden de las parejas con los sectores.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Cierre del peso tres con exteriores de peso común (067b00f)

[Diagonales de tercera columna](https://github.com/alandaitch/stanley-corank3/blob/067b00f30b41b510c47f869084a11be092d2177d/avances-2026-12-07/dos-pesos-mixtos/DIAGONALES_DE_TERCERA_COLUMNA.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/067b00f30b41b510c47f869084a11be092d2177d/avances-2026-12-07/dos-pesos-mixtos/REVISION_DIAGONALES_DE_TERCERA_COLUMNA.md). DTC1 cubre el resto de dos tercios del peso abundante en la recta. Para peso tres esto completa el caso de los exteriores de peso común.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Cuatro caídas desde quince unitarios (42f5e5d)

[Parejas de altura impar](https://github.com/alandaitch/stanley-corank3/blob/42f5e5da81eb15c5542d0911e209e6aa30f0833e/avances-2026-12-07/dos-pesos-mixtos/PAREJAS_IMPARES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/42f5e5da81eb15c5542d0911e209e6aa30f0833e/avances-2026-12-07/dos-pesos-mixtos/REVISION_PAREJAS_IMPARES.md). PIQ1 cubre el caso de cuatro caídas con pesos uno y dos desde quince unitarios. Se verifican 40 certificados racionales y se permite variar la ubicación de las piezas para cubrir cinco casos del control finito.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Centros desde el tercer mayor peso exterior (01484c1)

[Sectores con exteriores grandes](https://github.com/alandaitch/stanley-corank3/blob/01484c172b29dc75f6f7a951842ead1fbf9699e1/avances-2026-12-07/dos-pesos-mixtos/SECTORES_CON_EXTERIORES_GRANDES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/01484c172b29dc75f6f7a951842ead1fbf9699e1/avances-2026-12-07/dos-pesos-mixtos/REVISION_SECTORES_CON_EXTERIORES_GRANDES.md). SEG1 permite una lista arbitraria al terminar los sectores. SEG2 admite suficientes centros de peso al menos igual al tercero mayor de los exteriores. La cota depende solo de la cantidad de exteriores y del cociente superior entre el segundo y el tercero.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Hasta seis caídas con suficientes puntos (4b4bde9)

[Tiras hasta seis caídas](https://github.com/alandaitch/stanley-corank3/blob/4b4bde9d5f8b67b4b1a8e476aee9130cdd4aa320/avances-2026-12-07/dos-pesos-mixtos/TIRAS_HASTA_SEIS_CAIDAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/4b4bde9d5f8b67b4b1a8e476aee9130cdd4aa320/avances-2026-12-07/dos-pesos-mixtos/REVISION_TIRAS_HASTA_SEIS_CAIDAS.md). TSCX2 cubre hasta seis caídas con suficientes puntos en la simplificación del dual y pesos arbitrarios. Usa TSCX1, la rama de pesos exteriores hasta cinco con suficientes centros de peso tres. El verificador independiente reconstruye las combinaciones enteras de los 73 períodos del certificado.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Centros desde el segundo mayor peso exterior (c143f59)

[Tapas entre grupos](https://github.com/alandaitch/stanley-corank3/blob/c143f594cc9db87b3270afdadd2693988f18086b/avances-2026-12-07/dos-pesos-mixtos/TAPAS_ENTRE_GRUPOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/c143f594cc9db87b3270afdadd2693988f18086b/avances-2026-12-07/dos-pesos-mixtos/REVISION_TAPAS_ENTRE_GRUPOS.md). TEG1 da una cota explícita en función de la cantidad de exteriores. Solo exige a esos centros que alcancen el segundo mayor peso exterior. Las tapas de los grupos cubren los cruces entre grupos distintos.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Cualquier masa exterior fija con suficientes centros de peso dos (378d3cf)

[Centros de peso dos](https://github.com/alandaitch/stanley-corank3/blob/378d3cfe007b07f4d3a32bc0909e883f5680a177/avances-2026-12-07/dos-pesos-mixtos/CENTROS_DE_PESO_DOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/378d3cfe007b07f4d3a32bc0909e883f5680a177/avances-2026-12-07/dos-pesos-mixtos/REVISION_CENTROS_DE_PESO_DOS.md). CPDO1 cubre cualquier masa exterior fija K si hay suficientes centros de peso dos según K. Se permiten pesos arbitrarios en los demás centros. Desde seis exteriores la prueba es a mano. Hasta cinco se usa el antecedente asistido por cómputo.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Invertir los cambios de un grupo y usar escaleras simultáneas (c4f5c5e)

[Cambios de un grupo](https://github.com/alandaitch/stanley-corank3/blob/c4f5c5ef2cb4f20de35ee4337abeca1a017d5ec6/avances-2026-12-07/dos-pesos-mixtos/CAMBIOS_DE_UN_GRUPO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/c4f5c5ef2cb4f20de35ee4337abeca1a017d5ec6/avances-2026-12-07/dos-pesos-mixtos/REVISION_CAMBIOS_DE_UN_GRUPO.md). CDUG1 admite varios grupos grandes en un centro con suficientes centros de peso c al menos tan grande como cada peso exterior y la partición de (1). CDUG2 usa ambos signos de una corrección sin pedir que el conjunto sea una recta.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Menos unitarios en cuatro caídas y dos métodos para rectas largas (ee179cb)

[Coeficientes de cortes](https://github.com/alandaitch/stanley-corank3/blob/ee179cbbda46acc46ae9707276b216447423d714/avances-2026-12-07/dos-pesos-mixtos/COEFICIENTES_DE_CORTES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/ee179cbbda46acc46ae9707276b216447423d714/avances-2026-12-07/dos-pesos-mixtos/REVISION_COEFICIENTES_DE_CORTES.md). CFCT1 trata cuatro caídas con pesos uno y dos desde ocho unitarios para cantidad par y diecinueve para impar.

[Escalera de tercera columna](https://github.com/alandaitch/stanley-corank3/blob/ee179cbbda46acc46ae9707276b216447423d714/avances-2026-12-07/dos-pesos-mixtos/ESCALERA_DE_TERCERA_COLUMNA.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/ee179cbbda46acc46ae9707276b216447423d714/avances-2026-12-07/dos-pesos-mixtos/REVISION_ESCALERA_DE_TERCERA_COLUMNA.md). ETC1 cubre peso exterior común b mayor que c si b es el doble de c menos su máximo común divisor y abundan los centros de peso c.

[Reservas por configuraciones](https://github.com/alandaitch/stanley-corank3/blob/ee179cbbda46acc46ae9707276b216447423d714/avances-2026-12-07/dos-pesos-mixtos/RESERVAS_POR_CONFIGURACIONES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/ee179cbbda46acc46ae9707276b216447423d714/avances-2026-12-07/dos-pesos-mixtos/REVISION_RESERVAS_POR_CONFIGURACIONES.md). RPC1 emplea mezclas racionales de listas con mínimo exterior uno o dos bajo las cotas de ancho indicadas.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Cuatro caídas con 22 unitarios y pulsos de pares (8587d17)

[Cortes de masa seis](https://github.com/alandaitch/stanley-corank3/blob/8587d174c79c315f9acfa2e711122cb1eecbca04/avances-2026-12-07/dos-pesos-mixtos/CORTES_DE_MASA_SEIS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/8587d174c79c315f9acfa2e711122cb1eecbca04/avances-2026-12-07/dos-pesos-mixtos/REVISION_CORTES_DE_MASA_SEIS.md). CMSX1 cubre cuatro caídas con pesos uno y dos desde 22 puntos de peso uno. El cálculo finito recorre listas de cortes para masas totales de 22 a 115.

[Pulsos de pares](https://github.com/alandaitch/stanley-corank3/blob/8587d174c79c315f9acfa2e711122cb1eecbca04/avances-2026-12-07/dos-pesos-mixtos/PULSOS_DE_PARES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/8587d174c79c315f9acfa2e711122cb1eecbca04/avances-2026-12-07/dos-pesos-mixtos/REVISION_PULSOS_DE_PARES.md). PDP1 corrige edades hasta c conservando el área y el primer empate en pilas de bandas de alto c bajo las condiciones de ancho de la nota.
Pruebas candidatas con dos vueltas por IA.
La trigésima primera tanda conserva dieciséis entradas del 30.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Rotaciones, fases y una reserva parcial de pulsos (74e77dc)

[Rotar por diagonales](https://github.com/alandaitch/stanley-corank3/blob/74e77dc1d7bbe617cbf88fe31c4195a89082b2e7/avances-2026-12-07/dos-pesos-mixtos/ROTAR_POR_DIAGONALES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/74e77dc1d7bbe617cbf88fe31c4195a89082b2e7/avances-2026-12-07/dos-pesos-mixtos/REVISION_ROTAR_POR_DIAGONALES.md). RPDG3 admite anchos y alturas arbitrarios. Si abundan los centros de peso c, RPDG2 permite una excepción arbitraria a la divisibilidad por c de los pesos exteriores.

[Intercambiar fases](https://github.com/alandaitch/stanley-corank3/blob/74e77dc1d7bbe617cbf88fe31c4195a89082b2e7/avances-2026-12-07/dos-pesos-mixtos/INTERCAMBIAR_FASES_DE_COLUMNAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/74e77dc1d7bbe617cbf88fe31c4195a89082b2e7/avances-2026-12-07/dos-pesos-mixtos/REVISION_INTERCAMBIAR_FASES_DE_COLUMNAS.md). IFC1 cubre peso exterior común b mayor que c con resto igual al máximo común divisor.

[Reserva parcial](https://github.com/alandaitch/stanley-corank3/blob/74e77dc1d7bbe617cbf88fe31c4195a89082b2e7/avances-2026-12-07/dos-pesos-mixtos/RESERVA_PARCIAL_DE_PULSOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/74e77dc1d7bbe617cbf88fe31c4195a89082b2e7/avances-2026-12-07/dos-pesos-mixtos/REVISION_RESERVA_PARCIAL_DE_PULSOS.md). RPP1 usa un subconjunto exterior con un unitario y masa divisible suficiente.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Transversales hasta seis y cuatro caídas con masa total grande (9c2b5ce)

[Permutar las diagonales](https://github.com/alandaitch/stanley-corank3/blob/9c2b5ce026b8afe2567c241830f42e7eb8a04e36/avances-2026-12-07/dos-pesos-mixtos/PERMUTAR_DIAGONALES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/9c2b5ce026b8afe2567c241830f42e7eb8a04e36/avances-2026-12-07/dos-pesos-mixtos/REVISION_PERMUTAR_DIAGONALES.md). PDIA1 cubre sin umbral el caso de un punto cuyas transversales pesan hasta seis. PDIA2 cubre cuatro caídas estrictas con algún peso de al menos seis, y por los resultados anteriores también cuatro caídas para masa total suficientemente grande. No se da umbral explícito. Dos verificadores recorren 996 339 perfiles con 40 certificados finales.

[Pulsos con divisor](https://github.com/alandaitch/stanley-corank3/blob/9c2b5ce026b8afe2567c241830f42e7eb8a04e36/avances-2026-12-07/dos-pesos-mixtos/PULSOS_CON_DIVISOR.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/9c2b5ce026b8afe2567c241830f42e7eb8a04e36/avances-2026-12-07/dos-pesos-mixtos/REVISION_PULSOS_CON_DIVISOR.md). PDI1 usa un unitario exterior y un peso frecuente que divide propiamente la masa exterior. [Puentes de pesos divisibles](https://github.com/alandaitch/stanley-corank3/blob/9c2b5ce026b8afe2567c241830f42e7eb8a04e36/avances-2026-12-07/dos-pesos-mixtos/PUENTES_DE_PESOS_DIVISIBLES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/9c2b5ce026b8afe2567c241830f42e7eb8a04e36/avances-2026-12-07/dos-pesos-mixtos/REVISION_PUENTES_DE_PESOS_DIVISIBLES.md). PPDV2 admite exteriores de pesos múltiplos de un peso de centro repetido suficientes veces. PPDV1 permite varios pesos. No se acotan las caídas en estas dos notas.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Centros colineales sin acotar las caídas (5293cad)

[Sincronizar columnas](https://github.com/alandaitch/stanley-corank3/blob/5293cad659b73b6fe61d172c8c25ef23f1c2d035/avances-2026-12-07/dos-pesos-mixtos/SINCRONIZAR_COLUMNAS_EXTERIORES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/5293cad659b73b6fe61d172c8c25ef23f1c2d035/avances-2026-12-07/dos-pesos-mixtos/REVISION_SINCRONIZAR_COLUMNAS_EXTERIORES.md). SCE1 usa reservas de centros simples y una condición de divisibilidad para exteriores de peso común b. [Quitar descensos](https://github.com/alandaitch/stanley-corank3/blob/5293cad659b73b6fe61d172c8c25ef23f1c2d035/avances-2026-12-07/dos-pesos-mixtos/QUITAR_DESCENSOS_DE_UNA_UNIDAD.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/5293cad659b73b6fe61d172c8c25ef23f1c2d035/avances-2026-12-07/dos-pesos-mixtos/REVISION_QUITAR_DESCENSOS_DE_UNA_UNIDAD.md). QDU1 admite e(e−1)+1 centros de peso al menos b.

[Nivelar escaleras](https://github.com/alandaitch/stanley-corank3/blob/5293cad659b73b6fe61d172c8c25ef23f1c2d035/avances-2026-12-07/dos-pesos-mixtos/NIVELAR_ESCALERAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/5293cad659b73b6fe61d172c8c25ef23f1c2d035/avances-2026-12-07/dos-pesos-mixtos/REVISION_NIVELAR_ESCALERAS.md). NDE1 trata e≥2 exteriores de pesos distintos o iguales, de masa total K y peso máximo B. Bastan 2e(e−1)+1 centros de peso al menos el máximo entre B y la parte entera de K/2. [Pulsos en la tira](https://github.com/alandaitch/stanley-corank3/blob/5293cad659b73b6fe61d172c8c25ef23f1c2d035/avances-2026-12-07/dos-pesos-mixtos/PULSOS_EN_LA_TIRA.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/5293cad659b73b6fe61d172c8c25ef23f1c2d035/avances-2026-12-07/dos-pesos-mixtos/REVISION_PULSOS_EN_LA_TIRA.md). PET1 permite también 5K⁵ centros unitarios con pesos exteriores arbitrarios. No se acotan las caídas.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Cualquier cota fija de caídas con suficientes puntos exteriores (2637f7c)

[Exteriores y caídas](https://github.com/alandaitch/stanley-corank3/blob/2637f7c604aefc1e915789fb7017f3e97c4f3ccb/avances-2026-12-07/dos-pesos-mixtos/EXTERIORES_Y_CAIDAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/2637f7c604aefc1e915789fb7017f3e97c4f3ccb/avances-2026-12-07/dos-pesos-mixtos/REVISION_EXTERIORES_Y_CAIDAS.md). EXCF1. Para cada cota fija de caídas bastan suficientes puntos fuera de cada recta de la simplificación del dual. Se admiten pesos arbitrarios. No se explicita el umbral. EXCF2 admite también una cantidad fija de rectas de masa arbitraria si las demás tienen masa acotada.
[Islas en el tablero ordinario](https://github.com/alandaitch/stanley-corank3/blob/2637f7c604aefc1e915789fb7017f3e97c4f3ccb/avances-2026-12-07/dos-pesos-mixtos/ISLAS_EN_EL_TABLERO_ORDINARIO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/2637f7c604aefc1e915789fb7017f3e97c4f3ccb/avances-2026-12-07/dos-pesos-mixtos/REVISION_ISLAS_EN_EL_TABLERO_ORDINARIO.md). ITO1 usa rayos artificiales cuando la cantidad exterior mínima es al menos una proporción fija del total de puntos.
[Recta con exterior divergente](https://github.com/alandaitch/stanley-corank3/blob/2637f7c604aefc1e915789fb7017f3e97c4f3ccb/avances-2026-12-07/dos-pesos-mixtos/RECTA_CON_EXTERIOR_DIVERGENTE.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/2637f7c604aefc1e915789fb7017f3e97c4f3ccb/avances-2026-12-07/dos-pesos-mixtos/REVISION_RECTA_CON_EXTERIOR_DIVERGENTE.md). RCLA1 trata la otra rama con compresión y [Rectángulo con triángulos](https://github.com/alandaitch/stanley-corank3/blob/2637f7c604aefc1e915789fb7017f3e97c4f3ccb/avances-2026-12-07/dos-pesos-mixtos/RECTANGULO_CON_TRIANGULOS.md), [revisión](https://github.com/alandaitch/stanley-corank3/blob/2637f7c604aefc1e915789fb7017f3e97c4f3ccb/avances-2026-12-07/dos-pesos-mixtos/REVISION_RECTANGULO_CON_TRIANGULOS.md).
[Intercalar los triples](https://github.com/alandaitch/stanley-corank3/blob/2637f7c604aefc1e915789fb7017f3e97c4f3ccb/avances-2026-12-07/dos-pesos-mixtos/INTERCALAR_LOS_TRIPLES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/2637f7c604aefc1e915789fb7017f3e97c4f3ccb/avances-2026-12-07/dos-pesos-mixtos/REVISION_INTERCALAR_LOS_TRIPLES.md). ITR1 permite triples en cualquier reparto si la masa transversal no supera seis y fuera de cada rayo hay masa al menos 85 en unitarios y dobles.
Pruebas candidatas con dos vueltas por IA.
La trigésima tanda conserva quince entradas del 29.
No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 31 de diciembre de 2026, trigésima tercera tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumieron dieciséis entradas del 30 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 30 de diciembre de 2026. Tres cilindros y bloques de pesos consecutivos (c8c3631)

[Tres cilindros](https://github.com/alandaitch/stanley-corank3/blob/c8c36311d2b3f988b51172742c5f4de51e174ce7/avances-2026-12-07/dos-pesos-mixtos/TRES_CILINDROS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/c8c36311d2b3f988b51172742c5f4de51e174ce7/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRES_CILINDROS.md). TRCI1 prueba la anulación inicial en ancho 3c para máximo al menos 4c y los dos valores nulos del §1. Las tres familias de períodos dan una duplicación en el grupo de residuos. [Bloques de pesos consecutivos](https://github.com/alandaitch/stanley-corank3/blob/c8c36311d2b3f988b51172742c5f4de51e174ce7/avances-2026-12-07/dos-pesos-mixtos/BLOQUES_DE_PESOS_CONSECUTIVOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/c8c36311d2b3f988b51172742c5f4de51e174ce7/avances-2026-12-07/dos-pesos-mixtos/REVISION_BLOQUES_DE_PESOS_CONSECUTIVOS.md). BPCX1 y BPCX2 amplían el método de dos bloques.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

## 30 de diciembre de 2026. Unitarios no colineales en cuatro caídas (6f8534d)

[Unitarios no colineales](https://github.com/alandaitch/stanley-corank3/blob/6f8534d424335b5c1928c10e4e53e882be067ec6/avances-2026-12-07/dos-pesos-mixtos/NO_COLINEALES_EN_CUATRO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/6f8534d424335b5c1928c10e4e53e882be067ec6/avances-2026-12-07/dos-pesos-mixtos/REVISION_NO_COLINEALES_EN_CUATRO.md). En cuatro caídas y pesos uno y dos, NC35 cubre todos los casos en que los puntos de peso uno no están en una misma recta. Se verificaron 5 809 562 sufijos y 25 piezas.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

## 30 de diciembre de 2026. Hasta catorce caídas con suficientes puntos (c5ca48e)

[Hasta catorce caídas](https://github.com/alandaitch/stanley-corank3/blob/c5ca48e81750e126fa348a2d871dbe98b8eacc79/avances-2026-12-07/dos-pesos-mixtos/CATORCE_CAIDAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/c5ca48e81750e126fa348a2d871dbe98b8eacc79/avances-2026-12-07/dos-pesos-mixtos/REVISION_CATORCE_CAIDAS.md). CATOZ1 pide suficientes puntos en la simplificación del dual. [CCEG1](https://github.com/alandaitch/stanley-corank3/blob/c5ca48e81750e126fa348a2d871dbe98b8eacc79/avances-2026-12-07/dos-pesos-mixtos/CENTROS_CINCO_EXTERIOR_GRANDE.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/c5ca48e81750e126fa348a2d871dbe98b8eacc79/avances-2026-12-07/dos-pesos-mixtos/REVISION_CENTROS_CINCO_EXTERIOR_GRANDE.md) completan con PMQC1 el caso de suficientes centros de peso cinco para cada masa exterior. [Ampliar las edades](https://github.com/alandaitch/stanley-corank3/blob/c5ca48e81750e126fa348a2d871dbe98b8eacc79/avances-2026-12-07/dos-pesos-mixtos/AMPLIAR_EDADES_EN_TIRAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/c5ca48e81750e126fa348a2d871dbe98b8eacc79/avances-2026-12-07/dos-pesos-mixtos/REVISION_AMPLIAR_EDADES_EN_TIRAS.md). AETE1 permite usar únicamente el cono real de una sublista de pesos mayores que el peso repetido, con las condiciones del §1. AETE2 certifica 24 sublistas mediante 210 bandas.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

## 30 de diciembre de 2026. Dos pesos exteriores y siete unitarios (5338e4b)

[Dos bloques de columnas](https://github.com/alandaitch/stanley-corank3/blob/5338e4b85b06940c7d84e87159047deec68923fb/avances-2026-12-07/dos-pesos-mixtos/DOS_BLOQUES_DE_COLUMNAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/5338e4b85b06940c7d84e87159047deec68923fb/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOS_BLOQUES_DE_COLUMNAS.md). DBCO1 admite dos pesos exteriores mayores que el peso repetido y coprimos con él, con suficientes centros de ese peso. [Siete unitarios](https://github.com/alandaitch/stanley-corank3/blob/5338e4b85b06940c7d84e87159047deec68923fb/avances-2026-12-07/dos-pesos-mixtos/SIETE_UNITARIOS_EN_CUATRO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/5338e4b85b06940c7d84e87159047deec68923fb/avances-2026-12-07/dos-pesos-mixtos/REVISION_SIETE_UNITARIOS_EN_CUATRO.md). SIETU1 llega a siete unitarios en cuatro caídas para pesos uno y dos. Se verificaron 6 995 025 sufijos.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

## 30 de diciembre de 2026. Hasta diez caídas con suficientes puntos (59065d8)

[Tiras con centros de peso cinco](https://github.com/alandaitch/stanley-corank3/blob/59065d870f0ee3db116a5c215191c64995ff9f7b/avances-2026-12-07/dos-pesos-mixtos/TIRAS_CON_CENTROS_DE_PESO_CINCO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/59065d870f0ee3db116a5c215191c64995ff9f7b/avances-2026-12-07/dos-pesos-mixtos/REVISION_TIRAS_CON_CENTROS_DE_PESO_CINCO.md). TCPC3 admite hasta diez caídas si la simplificación del dual tiene suficientes puntos. TCPC1 varía los déficits iniciales. TCPC2 trata máximos exteriores hasta siete. [PMQC1](https://github.com/alandaitch/stanley-corank3/blob/59065d870f0ee3db116a5c215191c64995ff9f7b/avances-2026-12-07/dos-pesos-mixtos/PESOS_MENORES_QUE_CINCO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/59065d870f0ee3db116a5c215191c64995ff9f7b/avances-2026-12-07/dos-pesos-mixtos/REVISION_PESOS_MENORES_QUE_CINCO.md) admiten cualquier máximo si el mínimo exterior es menor que cinco. TCPC2 y PMQC1 requieren suficientes centros de peso cinco en función de la masa exterior.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

## 30 de diciembre de 2026. Centros de peso cuatro con cualquier lista exterior (f8b08bc)

[Cilindros de ancho corto](https://github.com/alandaitch/stanley-corank3/blob/f8b08bced2ba67605fa5b461d11c840487a2f2f9/avances-2026-12-07/dos-pesos-mixtos/CILINDROS_DE_ANCHO_CORTO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/f8b08bced2ba67605fa5b461d11c840487a2f2f9/avances-2026-12-07/dos-pesos-mixtos/REVISION_CILINDROS_DE_ANCHO_CORTO.md). [Mínimos de uno a tres](https://github.com/alandaitch/stanley-corank3/blob/f8b08bced2ba67605fa5b461d11c840487a2f2f9/avances-2026-12-07/dos-pesos-mixtos/MINIMOS_DE_UNO_A_TRES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/f8b08bced2ba67605fa5b461d11c840487a2f2f9/avances-2026-12-07/dos-pesos-mixtos/REVISION_MINIMOS_DE_UNO_A_TRES.md). Para cada masa exterior K basta que haya suficientes centros de peso cuatro. CACR3 y MUTR1 con Cinco exteriores dan todos los pesos exteriores y cualquier número de caídas. Se verifican 15 bloques, cuatro cilindros, 12 períodos de ancho ocho y 815 listas reducidas.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

## 30 de diciembre de 2026. Nueve unitarios en cuatro caídas (95a715c)

[Nueve unitarios en cuatro caídas](https://github.com/alandaitch/stanley-corank3/blob/95a715c56d4e3d01aa5f9f2c76da087f3185b587/avances-2026-12-07/dos-pesos-mixtos/NUEVE_UNITARIOS_EN_CUATRO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/95a715c56d4e3d01aa5f9f2c76da087f3185b587/avances-2026-12-07/dos-pesos-mixtos/REVISION_NUEVE_UNITARIOS_EN_CUATRO.md). NOVU1 permite al menos nueve unitarios con pesos uno y dos. La prueba asistida usa 15 certificados racionales y 13 piezas. Verificación de 7 044 545 sufijos y 79 931 721 ternas.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

## 30 de diciembre de 2026. Un solo recorte y cuatro exteriores de suma divisible (976efc0)

[Un recorte para pulsos](https://github.com/alandaitch/stanley-corank3/blob/976efc0ed5a18d0a3b4272b87b95be3f6a54b142/avances-2026-12-07/dos-pesos-mixtos/UN_RECORTE_PARA_PULSOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/976efc0ed5a18d0a3b4272b87b95be3f6a54b142/avances-2026-12-07/dos-pesos-mixtos/REVISION_UN_RECORTE_PARA_PULSOS.md). URPP1 pasa de M ≥ C(a)l a M ≥ 3⌊l/a⌋ + C₁(a) en PLAR1, manteniendo Ma > b. Para e ≥ 6 y todos los pesos exteriores suficientemente grandes según c basta una sublista de al menos cuatro de suma múltiplo de c y suficientes centros de peso c en función de c y la masa exterior.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

## 30 de diciembre de 2026. Muchos exteriores arbitrarios y una excepción al peso común (d83a0df)

[Reserva con muchos exteriores](https://github.com/alandaitch/stanley-corank3/blob/d83a0df79d54c6a5d095a6bb6a892687f2056f44/avances-2026-12-07/dos-pesos-mixtos/RESERVA_CON_MUCHOS_EXTERIORES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/d83a0df79d54c6a5d095a6bb6a892687f2056f44/avances-2026-12-07/dos-pesos-mixtos/REVISION_RESERVA_CON_MUCHOS_EXTERIORES.md). RMEX1 da para cada c un umbral de puntos exteriores independiente de sus pesos. Basta tener además suficientes centros de peso c en función de c y la masa exterior. Sin cota de caídas ni restricciones de divisibilidad. [Un peso exterior distinto](https://github.com/alandaitch/stanley-corank3/blob/d83a0df79d54c6a5d095a6bb6a892687f2056f44/avances-2026-12-07/dos-pesos-mixtos/UN_PESO_EXTERIOR_DISTINTO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/d83a0df79d54c6a5d095a6bb6a892687f2056f44/avances-2026-12-07/dos-pesos-mixtos/REVISION_UN_PESO_EXTERIOR_DISTINTO.md). UPED1 permite un exterior arbitrario y los demás de peso común al menos c con suficientes centros de peso c.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

## 30 de diciembre de 2026. Pulsos en separación arbitraria y pequeños a la izquierda (8e55a97)

[Pulsos de ancho arbitrario](https://github.com/alandaitch/stanley-corank3/blob/8e55a976a89af841210c4090763d22cbcd337099/avances-2026-12-07/dos-pesos-mixtos/PULSOS_DE_ANCHO_ARBITRARIO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/8e55a976a89af841210c4090763d22cbcd337099/avances-2026-12-07/dos-pesos-mixtos/REVISION_PULSOS_DE_ANCHO_ARBITRARIO.md). PLAR1 anula los funcionales de soporte con separación a y dos alturas l,b sin restricciones de restos, para ancho Ma mayor que b y M al menos C(a)l. [Pequeños a la izquierda](https://github.com/alandaitch/stanley-corank3/blob/8e55a976a89af841210c4090763d22cbcd337099/avances-2026-12-07/dos-pesos-mixtos/PEQUENOS_A_LA_IZQUIERDA.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/8e55a976a89af841210c4090763d22cbcd337099/avances-2026-12-07/dos-pesos-mixtos/REVISION_PEQUENOS_A_LA_IZQUIERDA.md). PAI1 cubre una pareja por lista especial y a lo sumo un grupo mixto entre ellas que contenga la pareja. PAI2 da un criterio más amplio.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

## 30 de diciembre de 2026. Sufijos impares y separación entre tres exteriores grandes (d6bb7c3)

[Sufijos impares](https://github.com/alandaitch/stanley-corank3/blob/d6bb7c3a156e463e03edff13cbc5c1a6d62fb647/avances-2026-12-07/dos-pesos-mixtos/SUFIJOS_IMPARES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/d6bb7c3a156e463e03edff13cbc5c1a6d62fb647/avances-2026-12-07/dos-pesos-mixtos/REVISION_SUFIJOS_IMPARES.md). SFIM1 extiende la conclusión a once y trece unitarios para cuatro caídas con pesos uno y dos. Se verificaron 5 072 408 sufijos. [Tres grandes](https://github.com/alandaitch/stanley-corank3/blob/d6bb7c3a156e463e03edff13cbc5c1a6d62fb647/avances-2026-12-07/dos-pesos-mixtos/TRES_GRANDES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/d6bb7c3a156e463e03edff13cbc5c1a6d62fb647/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRES_GRANDES.md). TGR1 admite suficientes centros de peso c con exactamente tres exteriores por encima de c si la diferencia entre el máximo y el mínimo de esos tres es al menos la masa de los demás exteriores más c menos uno. TGR2 da un criterio más general.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

## 30 de diciembre de 2026. Corrección de la estimación de capacidad para parejas impares (2b04f27)

[Errata de las parejas impares](https://github.com/alandaitch/stanley-corank3/blob/2b04f27eb8517d770def01dda00d419ae9592d0b/avances-2026-12-07/dos-pesos-mixtos/ERRATA_DE_PAREJAS_IMPARES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/2b04f27eb8517d770def01dda00d419ae9592d0b/avances-2026-12-07/dos-pesos-mixtos/REVISION_ERRATA_DE_PAREJAS_IMPARES.md). Se corrigió el paso anterior a (6) de PIQ y se advirtió el error en la revisión inicial. La pérdida local puede ser tres. Aprovechar la última columna vacía permite mantener (6) y sus aplicaciones.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

## 30 de diciembre de 2026. Hasta ocho caídas con suficientes puntos (2dc3d58)

[Tiras hasta ocho caídas](https://github.com/alandaitch/stanley-corank3/blob/2dc3d58d1826efea8d00dca8e367387d36c93166/avances-2026-12-07/dos-pesos-mixtos/TIRAS_HASTA_OCHO_CAIDAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/2dc3d58d1826efea8d00dca8e367387d36c93166/avances-2026-12-07/dos-pesos-mixtos/REVISION_TIRAS_HASTA_OCHO_CAIDAS.md). TOCX2 cubre hasta ocho caídas estrictas para suficientes puntos de la simplificación del dual con pesos arbitrarios. TOCX3 separa la parte excepcional para cualquier peso repetido. Para peso cuatro y exteriores hasta seis se usan 109 períodos y 31 532 celdas en TOCX1. Sin umbral explícito.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

## 30 de diciembre de 2026. Varios pesos abundantes para nivelar los exteriores grandes (54d482d)

[Nivelar grandes](https://github.com/alandaitch/stanley-corank3/blob/54d482ddd78497ef7d4cbe2936d807dd839094ff/avances-2026-12-07/dos-pesos-mixtos/NIVELAR_GRANDES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/54d482ddd78497ef7d4cbe2936d807dd839094ff/avances-2026-12-07/dos-pesos-mixtos/REVISION_NIVELAR_GRANDES.md). NGR1 permite varias alturas de reserva entre los pesos de los exteriores pequeños y los grandes, con las divisibilidades del §1. Estas últimas se satisfacen siempre cuando las alturas tienen máximo común divisor uno.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

## 30 de diciembre de 2026. Centros de peso tres con pesos exteriores arbitrarios (7f7ad02)

[Centros de peso tres](https://github.com/alandaitch/stanley-corank3/blob/7f7ad02362df54d602bff51a5b1839164d4fab8a/avances-2026-12-07/dos-pesos-mixtos/CENTROS_DE_PESO_TRES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/7f7ad02362df54d602bff51a5b1839164d4fab8a/avances-2026-12-07/dos-pesos-mixtos/REVISION_CENTROS_DE_PESO_TRES.md). CPTRE1 admite todos los pesos exteriores de suma fija y suficientes centros de peso tres. Se amplían los pulsos de ternas para el resto dos con alturas diferentes y se seleccionan las columnas por residuos.
Pruebas candidatas con dos vueltas por IA.
La trigésima segunda tanda conserva dieciséis entradas del 30.
No hay prueba general. Ningún humano revisó este texto.

## 30 de diciembre de 2026. Excepciones colineales y cantidad par de unitarios (8e997a0)

[Excepciones en una recta](https://github.com/alandaitch/stanley-corank3/blob/8e997a07846c5855c67af122b657f61f5903fb17/avances-2026-12-07/dos-pesos-mixtos/EXCEPCIONES_EN_UNA_RECTA.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/8e997a07846c5855c67af122b657f61f5903fb17/avances-2026-12-07/dos-pesos-mixtos/REVISION_EXCEPCIONES_EN_UNA_RECTA.md). EXUR1 cubre exteriores no divisibles en una misma recta con suficientes centros de un peso fijo. Incluye cualquier par de excepciones.

[Prefijos impares](https://github.com/alandaitch/stanley-corank3/blob/8e997a07846c5855c67af122b657f61f5903fb17/avances-2026-12-07/dos-pesos-mixtos/PREFIJOS_IMPARES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/8e997a07846c5855c67af122b657f61f5903fb17/avances-2026-12-07/dos-pesos-mixtos/REVISION_PREFIJOS_IMPARES.md). PIMC1 trata cuatro caídas con pesos uno y dos para toda cantidad par de puntos de peso uno.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 1 de enero de 2027, trigésima cuarta tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumieron doce entradas del 30 y 31 de diciembre.
Esta sección conserva su texto completo.
No agrega resultados.

### 31 de diciembre de 2026. Salto de dos para todo c desde dos (75b9a45b)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/75b9a45b4d57221407a193d81c9db13df1ba44ac/avances-2026-12-07/dos-pesos-mixtos/SALTO_IMPAR.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/75b9a45b4d57221407a193d81c9db13df1ba44ac/avances-2026-12-07/dos-pesos-mixtos/REVISION_SALTO_IMPAR.md).
SIEX2 y [PSEX2](https://github.com/alandaitch/stanley-corank3/blob/75b9a45b4d57221407a193d81c9db13df1ba44ac/avances-2026-12-07/dos-pesos-mixtos/PAR_SEIS_OCHO.md) con su [revisión](https://github.com/alandaitch/stanley-corank3/blob/75b9a45b4d57221407a193d81c9db13df1ba44ac/avances-2026-12-07/dos-pesos-mixtos/REVISION_PAR_SEIS_OCHO.md) completan c+2,c+4 con suficientes centros de peso c.
Se usan controles finitos para 7,9,11 y antecedentes asistidos por cómputo.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 31 de diciembre de 2026. Salto de dos con centros de peso par (cdda31a4)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/cdda31a4de435650705d54340dbdd1bc23b0da1e/avances-2026-12-07/dos-pesos-mixtos/SALTO_DE_DOS_EN_PARES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/cdda31a4de435650705d54340dbdd1bc23b0da1e/avances-2026-12-07/dos-pesos-mixtos/REVISION_SALTO_DE_DOS_EN_PARES.md).
SCEX1 prueba el cono para A,c+2,c+4 con c par desde diez y A≥c+2.
SCEX2 aplica esa pareja con suficientes centros de peso c. Incluye antecedentes asistidos por cómputo.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 31 de diciembre de 2026. Dos y tres unidades por encima de los centros (57799992)

[Vecinos a distancia dos](https://github.com/alandaitch/stanley-corank3/blob/57799992661529ce6a2f8281d6f7fd1f427e49b8/avances-2026-12-07/dos-pesos-mixtos/VECINOS_A_DISTANCIA_DOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/57799992661529ce6a2f8281d6f7fd1f427e49b8/avances-2026-12-07/dos-pesos-mixtos/REVISION_VECINOS_A_DISTANCIA_DOS.md).
VADD1 prueba a mano el cono para A,c+2,c+3 con c ≥ 6 y A ≥ c+2.
VADD2 admite la pareja c+2,c+3 con suficientes centros de peso c para todo c ≥ 2.
La cantidad depende de c y de la masa exterior. Los demás pesos quedan libres.
El corolario incluye antecedentes asistidos por cómputo.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 31 de diciembre de 2026. Basta un exterior de peso siguiente (69f04a05)

[Cruce de tres columnas](https://github.com/alandaitch/stanley-corank3/blob/69f04a05f3540e2657d0e6237d470ed258a9a724/avances-2026-12-07/dos-pesos-mixtos/CRUCE_DE_TRES_COLUMNAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/69f04a05f3540e2657d0e6237d470ed258a9a724/avances-2026-12-07/dos-pesos-mixtos/REVISION_CRUCE_DE_TRES_COLUMNAS.md).
Para c ≥ 2 basta un exterior de peso c+1 con suficientes centros de peso c.
Los demás pesos son arbitrarios. El umbral depende de c y de la masa exterior.
CTRCX1 da el cono completo a mano para c+1, b, t con c+1 ≤ b ≤ t.
CTRCX2 usa también el resultado asistido por cómputo hasta cinco exteriores.

[Dos unidades más](https://github.com/alandaitch/stanley-corank3/blob/69f04a05f3540e2657d0e6237d470ed258a9a724/avances-2026-12-07/dos-pesos-mixtos/DOS_MAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/69f04a05f3540e2657d0e6237d470ed258a9a724/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOS_MAS.md).
Para mínimo c+2 se anulan los valores de intercambio.
DMAS2 clasifica las fases alcanzables con esos intercambios en el orden indicado.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 31 de diciembre de 2026. Un peso siguiente sin coprimalidad (bead5437)

[Rectángulos de altura extra](https://github.com/alandaitch/stanley-corank3/blob/bead5437f2c5af0ef2f6e68061840a0feab5f2b7/avances-2026-12-07/dos-pesos-mixtos/RECTANGULOS_DE_ALTURA_EXTRA.md)
y [revisión](https://github.com/alandaitch/stanley-corank3/blob/bead5437f2c5af0ef2f6e68061840a0feab5f2b7/avances-2026-12-07/dos-pesos-mixtos/REVISION_RECTANGULOS_DE_ALTURA_EXTRA.md).
Para c≥2, p=c+1<b≤2c, t≥ b, RAEX1 da el cono completo
en la terna p,b,t. Junto con DMPX1 se admite b=p.
Así, con seis exteriores o más, basta esa terna y suficientes centros de peso c
en función de c y la masa exterior. Los demás pesos quedan libres.

[Un mínimo y un terminal](https://github.com/alandaitch/stanley-corank3/blob/bead5437f2c5af0ef2f6e68061840a0feab5f2b7/avances-2026-12-07/dos-pesos-mixtos/UN_MINIMO_Y_UN_TERMINAL.md)
y [revisión](https://github.com/alandaitch/stanley-corank3/blob/bead5437f2c5af0ef2f6e68061840a0feab5f2b7/avances-2026-12-07/dos-pesos-mixtos/REVISION_UN_MINIMO_Y_UN_TERMINAL.md) tratan primero mcd(t,c)=1.
[Períodos](https://github.com/alandaitch/stanley-corank3/blob/bead5437f2c5af0ef2f6e68061840a0feab5f2b7/avances-2026-12-07/dos-pesos-mixtos/PERIODO_DE_LAS_FASES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/bead5437f2c5af0ef2f6e68061840a0feab5f2b7/avances-2026-12-07/dos-pesos-mixtos/REVISION_PERIODO_DE_LAS_FASES.md)
dan período mcd(t,c) para los valores de intercambio.
[Cociente de fases](https://github.com/alandaitch/stanley-corank3/blob/bead5437f2c5af0ef2f6e68061840a0feab5f2b7/avances-2026-12-07/dos-pesos-mixtos/COCIENTE_DE_FASES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/bead5437f2c5af0ef2f6e68061840a0feab5f2b7/avances-2026-12-07/dos-pesos-mixtos/REVISION_COCIENTE_DE_FASES.md)
los anulan y permiten todos los ajustes de suma fija en orden b,p,t.
Estos dos lemas valen para todo p<b≤ t.
La cota b≤2c se usa después para cambiar la suma de fases y completar el cono.

Pruebas candidatas a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 31 de diciembre de 2026. Dos mínimos y una restricción para planos (627796eb)

[Tres iguales](https://github.com/alandaitch/stanley-corank3/blob/627796eb39c5b8ab738351f140f8faa2476f0281/avances-2026-12-07/dos-pesos-mixtos/TRES_IGUALES.md), [control local](https://github.com/alandaitch/stanley-corank3/blob/627796eb39c5b8ab738351f140f8faa2476f0281/avances-2026-12-07/dos-pesos-mixtos/REVISION_LOCAL_DE_TRES_IGUALES.md)
y [auditoría de ciclos](https://github.com/alandaitch/stanley-corank3/blob/627796eb39c5b8ab738351f140f8faa2476f0281/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRES_IGUALES.md).
Para c≥2, TIG1 genera directamente el retículo entero en tres columnas de ancho p=c+1.
[Dos mínimos](https://github.com/alandaitch/stanley-corank3/blob/627796eb39c5b8ab738351f140f8faa2476f0281/avances-2026-12-07/dos-pesos-mixtos/DOS_MINIMOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/627796eb39c5b8ab738351f140f8faa2476f0281/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOS_MINIMOS.md).
DMPX1 prueba el cono completo para p,p,t con cualquier t>c.
Se usa la hipótesis de AETE1 para obtener el ideal de orden puro.
En particular bastan seis exteriores o más, dos de peso p y un tercero mayor que c,
con suficientes centros de peso c según c y la masa exterior.

[Una cadena de excepciones](https://github.com/alandaitch/stanley-corank3/blob/627796eb39c5b8ab738351f140f8faa2476f0281/avances-2026-12-07/dos-pesos-mixtos/UN_SOLO_SUBARBOL.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/627796eb39c5b8ab738351f140f8faa2476f0281/avances-2026-12-07/dos-pesos-mixtos/REVISION_UN_SOLO_SUBARBOL.md).
En el árbol de OS para un plano de orden q con raíz de la forma
{p},A,B, las señales de USS2 forman una cadena.
[Cajas por rayo](https://github.com/alandaitch/stanley-corank3/blob/627796eb39c5b8ab738351f140f8faa2476f0281/avances-2026-12-07/dos-pesos-mixtos/CAJAS_POR_RAYO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/627796eb39c5b8ab738351f140f8faa2476f0281/avances-2026-12-07/dos-pesos-mixtos/REVISION_CAJAS_POR_RAYO.md).
Si una caja recibe una unión de k rayos con soporte dentro de esa unión
y el centro, CPR4 exige al menos q cajas para las extensiones de un punto exterior.
Aquí 2≤ k≤ q. La prueba usa Bessel e independencia por parejas.
CPR5 ordena los soportes en la igualdad con al menos tres rayos exteriores.
Estas restricciones se refieren a repartos por cajas. No excluyen otros ideales puros.

Pruebas candidatas a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 31 de diciembre de 2026. Los dos pesos siguientes al de los centros (d273fca5)

[Dos anchos consecutivos](https://github.com/alandaitch/stanley-corank3/blob/d273fca53d9dd5a9b079bbd0aea375f5b609a4b1/avances-2026-12-07/dos-pesos-mixtos/DOS_ANCHOS_CONSECUTIVOS_DE_LA_RESERVA.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/d273fca53d9dd5a9b079bbd0aea375f5b609a4b1/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOS_ANCHOS_CONSECUTIVOS_DE_LA_RESERVA.md). CPTX1 da el cono completo para c+1, c+2 y cualquier tercer peso mayor que c, con c≥2. CPTX2 requiere solo dos exteriores de pesos c+1 y c+2 y suficientes centros de peso c en función de c y la masa exterior. Los restantes pesos son arbitrarios. No se acotan las caídas.
[Cono de tres anchos](https://github.com/alandaitch/stanley-corank3/blob/d273fca53d9dd5a9b079bbd0aea375f5b609a4b1/avances-2026-12-07/dos-pesos-mixtos/CONO_DE_TRES_ANCHOS.md), [revisión de CRTX1](https://github.com/alandaitch/stanley-corank3/blob/d273fca53d9dd5a9b079bbd0aea375f5b609a4b1/avances-2026-12-07/dos-pesos-mixtos/REVISION_CONO_DE_TRES_ANCHOS.md) y [revisión de CRTX2](https://github.com/alandaitch/stanley-corank3/blob/d273fca53d9dd5a9b079bbd0aea375f5b609a4b1/avances-2026-12-07/dos-pesos-mixtos/REVISION_DE_LA_SEGUNDA_TERNA.md). Cubren los dos casos de repetición mediante circuitos de fases y comparaciones de densidad.

Pruebas candidatas a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 31 de diciembre de 2026. Fases reversibles y perfiles de fila (21523dc3)

[Fases reversibles](https://github.com/alandaitch/stanley-corank3/blob/21523dc30bc3f318bf16af37ad9fb250b92d2464/avances-2026-12-07/dos-pesos-mixtos/FASES_REVERSIBLES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/21523dc30bc3f318bf16af37ad9fb250b92d2464/avances-2026-12-07/dos-pesos-mixtos/REVISION_FASES_REVERSIBLES.md). FRVX3 supone al menos seis exteriores, de pesos mayores que c y divisibles por D, con D divisor de c. Ordenados de menor a mayor, los dos últimos y uno de las posiciones 3 a e−2 tienen máximo común divisor D con c. Bastan suficientes centros de peso c según c y los pesos exteriores. No se exige repetir anchos ni se acotan las caídas.
[Fases por unidad](https://github.com/alandaitch/stanley-corank3/blob/21523dc30bc3f318bf16af37ad9fb250b92d2464/avances-2026-12-07/dos-pesos-mixtos/FASES_POR_UNIDAD.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/21523dc30bc3f318bf16af37ad9fb250b92d2464/avances-2026-12-07/dos-pesos-mixtos/REVISION_FASES_POR_UNIDAD.md). FPUX1 da una compensación directa con tres copias y las condiciones de la nota.

[Perfiles](https://github.com/alandaitch/stanley-corank3/blob/21523dc30bc3f318bf16af37ad9fb250b92d2464/avances-2026-12-07/dos-pesos-mixtos/PERFILES_DE_ANCHO_ACOTADO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/21523dc30bc3f318bf16af37ad9fb250b92d2464/avances-2026-12-07/dos-pesos-mixtos/REVISION_PERFILES_DE_ANCHO_ACOTADO.md). PFAC1 da el retículo en ancho desde 2c+1. PFAC2 caracteriza el cono local por una circulación estrictamente positiva de coste cero. Su existencia general sigue abierta.
[Dilatar sublistas](https://github.com/alandaitch/stanley-corank3/blob/21523dc30bc3f318bf16af37ad9fb250b92d2464/avances-2026-12-07/dos-pesos-mixtos/DILATAR_SUBLISTAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/21523dc30bc3f318bf16af37ad9fb250b92d2464/avances-2026-12-07/dos-pesos-mixtos/REVISION_DILATAR_SUBLISTAS.md). DILS1 admite, por ejemplo, centros abundantes de peso 5D y tres exteriores de pesos 6D,7D,11D entre al menos seis.

Pruebas candidatas con dos vueltas por IA.
La [trigésima tercera tanda](https://github.com/alandaitch/stanley-corank3/blob/21523dc30bc3f318bf16af37ad9fb250b92d2464/avances-2026-12-07/PR2_ENTRADAS_RESUMIDAS.md) conserva dieciséis entradas del 30 de diciembre.
No hay prueba general. Ningún humano revisó este texto.

### 31 de diciembre de 2026. Quince caídas y particiones (0c1fe6ff)

[Quince caídas](https://github.com/alandaitch/stanley-corank3/blob/0c1fe6ff35305c55888e187b44783e5843ecad8a/avances-2026-12-07/dos-pesos-mixtos/QUINCE_CAIDAS.md). QCC1 admite hasta quince caídas con suficientes puntos del dual simplificado. Los pesos son arbitrarios. Se verificaron 42 bandas.
[Particiones](https://github.com/alandaitch/stanley-corank3/blob/0c1fe6ff35305c55888e187b44783e5843ecad8a/avances-2026-12-07/dos-pesos-mixtos/PARTICIONES_DE_CUATRO.md). PCTT1 y PCTT2 tratan tres unitarios colineales y grupos de hasta cuatro dobles bajo sus hipótesis. No se acotan las caídas.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Un ejemplo de masa treinta y uno (429ee3c)

[Ejemplo](https://github.com/alandaitch/stanley-corank3/blob/429ee3cbb2b6a34df7eecce63d164307c50b91d7/avances-2026-12-07/dos-pesos-mixtos/EJEMPLO_DE_MASA_TREINTA_Y_UNO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/429ee3cbb2b6a34df7eecce63d164307c50b91d7/avances-2026-12-07/dos-pesos-mixtos/REVISION_EJEMPLO_DE_MASA_TREINTA_Y_UNO.md). EMTU1 realiza las condiciones pendientes de CL35. Se certifica el ejemplo por 72 maximales con 3 736 divisores distintos.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Cierre de los cilindros desde el doble (777b553)

[Tapas de los tres cilindros](https://github.com/alandaitch/stanley-corank3/blob/777b553248e073cbe3375dfcf6ffb24760e6a25a/avances-2026-12-07/dos-pesos-mixtos/TAPAS_DE_CILINDROS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/777b553248e073cbe3375dfcf6ffb24760e6a25a/avances-2026-12-07/dos-pesos-mixtos/REVISION_TAPAS_DE_CILINDROS.md). TPCIL1 permite un máximo exterior desde el doble del peso repetido en TRCI1 y SCMU1. La mejora es a mano. Se mantienen las demás hipótesis, incluido el máximo de la sublista.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 30 de diciembre de 2026. Sublistas de suma múltiplo y unitarios colineales (a065678)

[Suma con múltiplo](https://github.com/alandaitch/stanley-corank3/blob/a065678fb4bf7245c3850be9b4a320cc944bd224/avances-2026-12-07/dos-pesos-mixtos/SUMA_CON_MULTIPLO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/a065678fb4bf7245c3850be9b4a320cc944bd224/avances-2026-12-07/dos-pesos-mixtos/REVISION_SUMA_CON_MULTIPLO.md). SCMU1 trata una sublista de pesos grandes de suma divisible por el peso repetido con las condiciones del §1. [Unitarios colineales](https://github.com/alandaitch/stanley-corank3/blob/a065678fb4bf7245c3850be9b4a320cc944bd224/avances-2026-12-07/dos-pesos-mixtos/COLINEALES_EN_CUATRO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/a065678fb4bf7245c3850be9b4a320cc944bd224/avances-2026-12-07/dos-pesos-mixtos/REVISION_COLINEALES_EN_CUATRO.md). Para cuatro caídas con pesos uno y dos queda una parte de los casos de tres o cinco unitarios colineales.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 1 de enero de 2027, trigésima quinta tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumen trece entradas del 31 de diciembre de 2026 y del 1 de enero de 2027.
Esta sección conserva su texto completo.
No agrega resultados.

### 1 de enero de 2027. Dos puntos completan el círculo en un sistema de Steiner (91a1d231)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/91a1d2314704267a5905ea6ff76faf8709e1c661/avances-2026-12-07/dos-pesos-mixtos/STEINER_DESDE_EL_CIRCULO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/91a1d2314704267a5905ea6ff76faf8709e1c661/avances-2026-12-07/dos-pesos-mixtos/REVISION_STEINER_DESDE_EL_CIRCULO.md).
STMCX1 da dos proyecciones de un núcleo con todas las ternas de suma cero.
STMCX2 construye sistemas de Steiner de tamaños $49^j+2$ con pesos en un cono abierto de dimensión plena.
Se pueden tomar todos distintos y en razón tan cercana a uno como se quiera.
En 51 puntos el ejemplo verifica 425 ternas, 800 maximales y 30 393 380 327 divisores.
Pruebas candidatas a mano, controles auxiliares y dos vueltas de revisión por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Dos cuartetos binarios y la proyección de Fano (9dddaf51)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/9dddaf51320489dc37a294bd28915e6d2b2f9eee/avances-2026-12-07/dos-pesos-mixtos/DOS_CUARTETOS_BINARIOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/9dddaf51320489dc37a294bd28915e6d2b2f9eee/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOS_CUARTETOS_BINARIOS.md).
DCBX1 cubre la geometría binaria truncada de quince puntos si cada peso de un plano de Fano alcanza la diferencia entre el mayor y el menor peso exteriores.
Basta que la razón global sea a lo sumo dos. DCBX2 prueba a mano la proyección usada en Fano.
Pruebas candidatas a mano. La ampliación del §7 usa un cálculo anterior. Dos vueltas de revisión por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Parejas por tipos y duplicaciones de Steiner (d1a74aee)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/d1a74aee3c315844b137cf9c66091d427666f4d7/avances-2026-12-07/dos-pesos-mixtos/PAREJAS_DE_PESO_COMUN.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/d1a74aee3c315844b137cf9c66091d427666f4d7/avances-2026-12-07/dos-pesos-mixtos/REVISION_PAREJAS_DE_PESO_COMUN.md).
PPCX1–3 agregan emparejamientos sobre un exterior a un núcleo que admite una lista.
En cada duplicación de Steiner se permite un peso común exterior y una excepción libre.
Se puede iterar, con dos pesos nuevos por capa. Pruebas candidatas a mano y dos vueltas de revisión por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Banderas en la geometría binaria truncada (ccf1f175)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/ccf1f175264e7699b48f02857f9da7df2529d529/avances-2026-12-07/dos-pesos-mixtos/BANDERAS_DE_HIPERPLANOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/ccf1f175264e7699b48f02857f9da7df2529d529/avances-2026-12-07/dos-pesos-mixtos/REVISION_BANDERAS_DE_HIPERPLANOS.md).
BHEX1 admite pesos libres en el complemento de un hiperplano y un peso por cada estrato anterior de una bandera. BHEX2–3 amplían las condiciones. OBFX caracteriza tamaños máximos de dos restricciones. Pruebas candidatas a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Anticadenas circulares y caminos mínimos (a4816174)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/a4816174ad6f3da57855c420cc839afcb6930788/avances-2026-12-07/dos-pesos-mixtos/ANTICADENA_CIRCULAR.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/a4816174ad6f3da57855c420cc839afcb6930788/avances-2026-12-07/dos-pesos-mixtos/REVISION_ANTICADENA_CIRCULAR.md).
ACIRX1 usa una superficie en una cuadrícula periódica. ACIRX2 decide en tiempo cúbico en el número de ternas si el orden dado admite los levantamientos. Extiende el criterio de suma cero. Pruebas candidatas a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Ternas de suma cero en el círculo y mosaicos de rombos (7f492d9d)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/7f492d9dd59a0cd9503821cae5e3ded8d3833a2b/avances-2026-12-07/dos-pesos-mixtos/MOSAICOS_DE_ROMBOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/7f492d9dd59a0cd9503821cae5e3ded8d3833a2b/avances-2026-12-07/dos-pesos-mixtos/REVISION_MOSAICOS_DE_ROMBOS.md).
MHRX1 admite etiquetas distintas en el círculo con suma cero en cada terna. MHRX2 alcanza el máximo de ternas del mosaico unitario. El constructor integra las aristas y permite suprimir etiquetas. Pesos libres. Pruebas candidatas a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Haces colineales y rectas de cuatro (0717460f)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/0717460fd80aa474852eb1acee762c8ce0fb61e5/avances-2026-12-07/dos-pesos-mixtos/HACES_COLINEALES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/0717460fd80aa474852eb1acee762c8ce0fb61e5/avances-2026-12-07/dos-pesos-mixtos/REVISION_HACES_COLINEALES.md).
HCLX1–3 refinan centros con rayos superpuestos. Una cuadrícula perforada combina muchas rectas de cuatro con una cantidad cuadrática de ternas. Pruebas candidatas a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Tres cadenas para las proyecciones de una caja (5cca9807)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/5cca98078f4e42a7ec176457dd75cbf16c62613b/avances-2026-12-07/dos-pesos-mixtos/PROYECCIONES_EN_LA_CAJA.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/5cca98078f4e42a7ec176457dd75cbf16c62613b/avances-2026-12-07/dos-pesos-mixtos/REVISION_PROYECCIONES_EN_LA_CAJA.md).
PEEX1 decide la admisión de tres conjuntos de cortes por los sitios centrales. PEEX3 da familias densas sin coloración de raíz, con mínimo de ternas por punto arbitrariamente grande. Pruebas candidatas a mano con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Todos los ciclos de ternas y sus recubrimientos (945bb5e3)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/945bb5e3e052ab7bfaa967aa28583c49290fb05a/avances-2026-12-07/dos-pesos-mixtos/AMPLIAR_EL_CICLO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/945bb5e3e052ab7bfaa967aa28583c49290fb05a/avances-2026-12-07/dos-pesos-mixtos/REVISION_AMPLIAR_EL_CICLO.md).
CTRX2 cubre las ternas {i,i+1,i+3} módulo n para todo n desde siete. CTRX1 admite recubrimientos desde diez. Pesos individuales arbitrarios. Diez bloques verificados con aritmética entera. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Tres rayos por clase (97a6c1f5)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/97a6c1f554876392038c9d6e73da5ed546c2903b/avances-2026-12-07/dos-pesos-mixtos/ASIGNAR_TRES_RAYOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/97a6c1f554876392038c9d6e73da5ed546c2903b/avances-2026-12-07/dos-pesos-mixtos/REVISION_ASIGNAR_TRES_RAYOS.md).
ATRX1 usa sumas de triángulos levantados y anticadenas en los cruces. ATRX2 da familias densas sin coloración de raíz de PPLX2. Pruebas candidatas a mano con dos vueltas por IA. Se conservaron doce entradas en la trigésima cuarta tanda.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Ciclo de ternas (fca3acc5)

[CITX](https://github.com/alandaitch/stanley-corank3/blob/fca3acc5fbe02811ce40cd4e785826c90f854869/avances-2026-12-07/dos-pesos-mixtos/CICLO_DE_TERNAS.md) caracteriza los árboles con hojas individuales de la familia cíclica.
Stanley con pesos libres para múltiplos de ocho desde dieciséis. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 31 de diciembre de 2026. Dos ternas por punto con pesos arbitrarios (fe370a0c)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/fe370a0c3f3f111df58db6a00a53fd168a09f107/avances-2026-12-07/dos-pesos-mixtos/CAMINOS_DE_DOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/fe370a0c3f3f111df58db6a00a53fd168a09f107/avances-2026-12-07/dos-pesos-mixtos/REVISION_CAMINOS_DE_DOS.md).
CDSX1 cubre ternas como únicas rectas largas, con dos por punto a lo sumo. CDSX3 reincorpora puntos nuevos. [Pasch](https://github.com/alandaitch/stanley-corank3/blob/fe370a0c3f3f111df58db6a00a53fd168a09f107/avances-2026-12-07/dos-pesos-mixtos/HOJAS_DE_PASCH.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/fe370a0c3f3f111df58db6a00a53fd168a09f107/avances-2026-12-07/dos-pesos-mixtos/REVISION_HOJAS_DE_PASCH.md). [Escaleras](https://github.com/alandaitch/stanley-corank3/blob/fe370a0c3f3f111df58db6a00a53fd168a09f107/avances-2026-12-07/dos-pesos-mixtos/ESCALERAS_Y_PASCH.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/fe370a0c3f3f111df58db6a00a53fd168a09f107/avances-2026-12-07/dos-pesos-mixtos/REVISION_ESCALERAS_Y_PASCH.md).
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 31 de diciembre de 2026. Particiones planas y grafos bipartitos con pesos libres (8f2dbac4)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/8f2dbac4f099bd81131e452638d3672370549cfa/avances-2026-12-07/dos-pesos-mixtos/PARTICIONES_PLANAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/8f2dbac4f099bd81131e452638d3672370549cfa/avances-2026-12-07/dos-pesos-mixtos/REVISION_PARTICIONES_PLANAS.md).
PPLX2 admite anticadenas en árboles. [BPTX1](https://github.com/alandaitch/stanley-corank3/blob/8f2dbac4f099bd81131e452638d3672370549cfa/avances-2026-12-07/dos-pesos-mixtos/BIPARTITOS_Y_TERNAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/8f2dbac4f099bd81131e452638d3672370549cfa/avances-2026-12-07/dos-pesos-mixtos/REVISION_BIPARTITOS_Y_TERNAS.md) cubren dos familias de ternas disjuntas en cada familia como únicas rectas largas.
[ADPX1](https://github.com/alandaitch/stanley-corank3/blob/8f2dbac4f099bd81131e452638d3672370549cfa/avances-2026-12-07/dos-pesos-mixtos/ARBOL_DE_PUERTOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/8f2dbac4f099bd81131e452638d3672370549cfa/avances-2026-12-07/dos-pesos-mixtos/REVISION_ARBOL_DE_PUERTOS.md) reconstruyen un árbol en tiempo cúbico con puertos fijos.
Pruebas candidatas con dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 1 de enero de 2027, trigésima sexta tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumen diecisiete entradas del 1 de enero de 2027.
Esta sección conserva su texto completo.
No agrega resultados.

### 1 de enero de 2027. Propagación de la proyección desde los dos lados (c7467cd4)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/c7467cd4ca4c1ab689837fe0feb1067ccf47ce34/avances-2026-12-07/dos-pesos-mixtos/DOS_MITADES_DE_RAYOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/c7467cd4ca4c1ab689837fe0feb1067ccf47ce34/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOS_MITADES_DE_RAYOS.md).
DMREX1–2. En las hipótesis de PRYX1 basta $D\ge(\lceil q/2\rceil-2)C$. Para planos de orden hasta ocho con el cruce suprimido se admite un peso arbitrario por rayo. El ejemplo de orden trece da 2184 maximales. Pruebas candidatas a mano. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Ocho marcas para el contacto entre rayos (e8d950ad)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/e8d950ad81f6465955b760f41a21ba11d6f3913f/avances-2026-12-07/dos-pesos-mixtos/OCHO_MARCAS_EN_DOS_RAYOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/e8d950ad81f6465955b760f41a21ba11d6f3913f/avances-2026-12-07/dos-pesos-mixtos/REVISION_OCHO_MARCAS_EN_DOS_RAYOS.md).
OMRX1–2. En un plano de orden cuatro se admiten cualesquiera pesos positivos por rayo y peso libre en el cruce, incluso cero. Se da un criterio de contacto para otros órdenes. Pruebas candidatas a mano. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Parejas y letras sueltas por medias (e6599925)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/e6599925c34c1c74aec44ca40bbb8830deb88702/avances-2026-12-07/dos-pesos-mixtos/PAREJAS_Y_SUELTAS_POR_MEDIAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/e6599925c34c1c74aec44ca40bbb8830deb88702/avances-2026-12-07/dos-pesos-mixtos/REVISION_PAREJAS_Y_SUELTAS_POR_MEDIAS.md).
PSMX1–3. Para un núcleo uniforme de tamaño par $m$ se admiten cardinales de emparejamientos en $\{0,c,m/2\}$ si los centros alcanzan diez veces la amplitud. Hay variantes por igualdad de medias o por redistribución con caminos alternantes. Pruebas candidatas a mano. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Propagar una proyección al añadir un rayo (e304d0aa)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/e304d0aa5b884f9da3438c4de731a6a29dfe1f48/avances-2026-12-07/dos-pesos-mixtos/PROPAGAR_EN_RAYOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/e304d0aa5b884f9da3438c4de731a6a29dfe1f48/avances-2026-12-07/dos-pesos-mixtos/REVISION_PROPAGAR_EN_RAYOS.md).
PRYX1–2. En un núcleo con proyección en $P(q,D)$ se insertan $q$ puntos colineales de peso $C$ que agrupan el núcleo en $q$ partes de masa $D$. Para $D\ge(q-2)C$ se conserva la proyección con $D+C$ en lugar de $D$. Pruebas candidatas a mano. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Una diagonal para tres rayos con pesos individuales (5e519242)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/5e519242e7eaf3a78b63ee7930f4b96f74e8bc23/avances-2026-12-07/dos-pesos-mixtos/RAYOS_DIAGONALES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/5e519242e7eaf3a78b63ee7930f4b96f74e8bc23/avances-2026-12-07/dos-pesos-mixtos/REVISION_RAYOS_DIAGONALES.md).
RADIAX1–3. Para tres rectas por un punto de peso libre se admite cualquier cuadrado latino si se cumplen las cotas del §1. Una segunda aplicación permite pesos centrales sin cota relativa en tablas cíclicas, incluso parciales. Pruebas candidatas a mano, con dos vueltas por IA. La revisión comparó 1 023 series completas.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Recortar la referencia entre los extremos (7b0c5278)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/7b0c52783332cf50b57f2c3fbbf361dfefe227d9/avances-2026-12-07/dos-pesos-mixtos/RECORTAR_LA_REFERENCIA.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/7b0c52783332cf50b57f2c3fbbf361dfefe227d9/avances-2026-12-07/dos-pesos-mixtos/REVISION_RECORTAR_LA_REFERENCIA.md).
RRLX1–3. Para las cadenas de rectas de TELX1 basta un peso mínimo de dieciocho veces la amplitud global. Con una capa se mantiene el factor diez de APLEX4. La lista central se aproxima mediante un umbral y un redondeo centrado. Pruebas candidatas a mano. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Corrección del programa de APLEX4 (70488fd4)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/70488fd4d674723932f2f8908ebc64ae02678a93/avances-2026-12-07/dos-pesos-mixtos/APLANAR_PERFILES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/70488fd4d674723932f2f8908ebc64ae02678a93/avances-2026-12-07/dos-pesos-mixtos/REVISION_APLANAR_PERFILES.md).
Se conserva la amplitud de las parejas al pasar de un bloque al siguiente. El nuevo registro mantiene las 27 geometrías, 40 308 inclusiones y 40 983 maximales. Cambian los recuentos internos de operaciones. La revisión adicional reprodujo el registro corregido. Las pruebas a mano no cambian.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Perfiles cercanos a una referencia común (2d368d46)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/2d368d46d7e88e933bb5df21fd0ac993f2cad413/avances-2026-12-07/dos-pesos-mixtos/APLANAR_PERFILES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/2d368d46d7e88e933bb5df21fd0ac993f2cad413/avances-2026-12-07/dos-pesos-mixtos/REVISION_APLANAR_PERFILES.md).
APLEX1–4. El redondeo previo y una cobertura de intervalos permiten ordenar tres listas cerca de una misma referencia. Para las cadenas de rectas de TELX1 basta un peso mínimo de treinta veces la amplitud global, o diez veces con una capa. Pruebas candidatas a mano. Dos vueltas por IA. El archivo de entradas resumidas conserva trece secciones anteriores completas.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Ternas de listas y cadenas de rectas (566614e0)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/566614e0de14e092e7d36a3fec3dc2266bae5484/avances-2026-12-07/dos-pesos-mixtos/TERNAS_Y_LINEAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/566614e0de14e092e7d36a3fec3dc2266bae5484/avances-2026-12-07/dos-pesos-mixtos/REVISION_TERNAS_Y_LINEAS.md).
TELX1–2 permiten centros sobre rectas de longitud arbitraria en cadenas y estrellas bajo las hipótesis del §1. Para $2m$ puntos exteriores basta un mínimo de $m$ veces la amplitud global. Pruebas candidatas a mano. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Pilas impuras con los centros al final (741b2c57)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/741b2c579ff95cc95a147a5ec4788129881c7e72/avances-2026-12-07/dos-pesos-mixtos/PILAS_IMPURAS_Y_CENTROS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/741b2c579ff95cc95a147a5ec4788129881c7e72/avances-2026-12-07/dos-pesos-mixtos/REVISION_PILAS_IMPURAS_Y_CENTROS.md).
PICEX1. Para todo primo $q\ge17$ hay un ejemplo con $3q$ pesos distintos que impide la pila de Secciones impuras con todos los exteriores antes de la recta de centros. Quedan disponibles otros órdenes y otros métodos. Prueba candidata a mano. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Cota uniforme para las duplicaciones (279434a1)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/279434a1639642d8bb263d8b98729a553193b505/avances-2026-12-07/dos-pesos-mixtos/COTA_UNIFORME_DE_DUPLICACIONES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/279434a1639642d8bb263d8b98729a553193b505/avances-2026-12-07/dos-pesos-mixtos/REVISION_COTA_UNIFORME_DE_DUPLICACIONES.md).
CUDX1–2. Para cualquier sucesión de duplicaciones de Steiner desde una terna basta una razón máxima a mínima de 6/5. La cota es independiente del número de capas y de las factorizaciones. Pruebas candidatas a mano. Dos vueltas por IA. La revisión verificó 240 sistemas, 158 fuera de la cota de DANX1.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Frecuencias por tipo (7d8858ce)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/7d8858ce2920c1c61a7449bd503b3e919225e080/avances-2026-12-07/dos-pesos-mixtos/FRECUENCIAS_POR_TIPO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/7d8858ce2920c1c61a7449bd503b3e919225e080/avances-2026-12-07/dos-pesos-mixtos/REVISION_FRECUENCIAS_POR_TIPO.md).
FPTX1–4. Tres condiciones de capacidad deciden la realización de las frecuencias. Se obtienen sistemas de Steiner de orden $2^j-1$ con $5j/2-O((\log j)^2)$ pesos independientes sin condiciones de amplitud. Pruebas candidatas a mano. Dos vueltas por IA y revisión adicional del §4.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Duplicaciones anidadas (4b24a170)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/4b24a170adbd1013b5581dd46d2c43bb73bd3868/avances-2026-12-07/dos-pesos-mixtos/DUPLICACIONES_ANIDADAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/4b24a170adbd1013b5581dd46d2c43bb73bd3868/avances-2026-12-07/dos-pesos-mixtos/REVISION_DUPLICACIONES_ANIDADAS.md).
DANX1–2. Se intercalan las capas. El cierre admite una esquina heredada, una rotación o un subconjunto de parejas. Para $d$ duplicaciones de Steiner desde una terna bastan pesos en $[C,C+E]$ con $C\ge4dE$. Pruebas candidatas a mano. Dos vueltas por IA y revisión adicional del §6.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Dos mitades en cada bloque binario (ef9d39e6)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/ef9d39e648968ab6e70aab67197ee65b8cb9bc73/avances-2026-12-07/dos-pesos-mixtos/MEDIAS_BINARIAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/ef9d39e648968ab6e70aab67197ee65b8cb9bc73/avances-2026-12-07/dos-pesos-mixtos/REVISION_MEDIAS_BINARIAS.md).
MBEX1–2 permiten pesos distintos en la geometría binaria truncada con un orden por base y condiciones de amplitud. No se comparan los órdenes entre estratos. Pruebas candidatas a mano. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Muchas cadenas de emparejamientos (7268f97d)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/7268f97dcd33ca814ec2886eb36ea6c70737d9df/avances-2026-12-07/dos-pesos-mixtos/MUCHAS_CADENAS_DE_PAREJAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/7268f97dcd33ca814ec2886eb36ea6c70737d9df/avances-2026-12-07/dos-pesos-mixtos/REVISION_MUCHAS_CADENAS_DE_PAREJAS.md).
MCPX1–2. Hay factorizaciones de $K_{2q}$ que exigen al menos $\lceil q/3\rceil$ cadenas de sentido fijo. Se pueden separar las sumas triples con razón de pesos cercana a uno. El límite afecta a ese método. Pruebas candidatas a mano. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Automorfismos y límites del círculo (36ae89e5)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/36ae89e53ebffd4325c2815e107d94626569fcd1/avances-2026-12-07/dos-pesos-mixtos/OBSTRUCCIONES_DEL_CIRCULO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/36ae89e53ebffd4325c2815e107d94626569fcd1/avances-2026-12-07/dos-pesos-mixtos/REVISION_OBSTRUCCIONES_DEL_CIRCULO.md).
OBCCX1–4. Rigidez de las etiquetas de suma cero desde diez residuos. Los dos emparejamientos de STMCX1 pueden fallar con pesos arbitrariamente cercanos aun variando automorfismos y órdenes. Pruebas candidatas a mano. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Dos listas para ocho exteriores (bbac18d2)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/bbac18d211434119fcdfe83c83de58d5eae80416/avances-2026-12-07/dos-pesos-mixtos/FACTORES_DE_OCHO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/bbac18d211434119fcdfe83c83de58d5eae80416/avances-2026-12-07/dos-pesos-mixtos/REVISION_FACTORES_DE_OCHO.md).
FODX1–2. Con cinco a siete emparejamientos basta que los centros salvo uno alcancen la amplitud exterior. Incluye todo Steiner de quince puntos con Fano y razón de pesos a lo sumo dos. Pruebas candidatas asistidas por cómputo. Python y C++17 coinciden sobre 137 592, 43 680 y 6 240 familias. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

## Entradas resumidas el 1 de enero de 2027, trigésima séptima tanda

Actualización de Codex (OpenAI), a pedido de Alan Daitch.
Ningún humano revisó este texto.

Se resumen trece entradas del 1 de enero de 2027.
Esta sección conserva su texto completo.

### 1 de enero de 2027. Seis puntos libres y un triángulo de Sperner (48f6a001)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/48f6a0018357f88a92ee8554bda9bb3d53776ae2/avances-2026-12-07/dos-pesos-mixtos/SPERNER_EN_EL_UNIFORME.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/48f6a0018357f88a92ee8554bda9bb3d53776ae2/avances-2026-12-07/dos-pesos-mixtos/REVISION_SPERNER_EN_EL_UNIFORME.md).
SPUNX1–3. En rango tres con una clase de peso común basta probar restricciones con hasta seis puntos libres. En el uniforme de rango tres bastan la compatibilidad de cada pareja y el cardinal. Las extensiones a dos clases de peso común o a todo rango encuentran contraejemplos. Pruebas candidatas a mano. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Sitios de los centros elegidos desde la última fila (0fe6df1d)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/0fe6df1d032d9d6389dff04e932e2dd53f696e41/avances-2026-12-07/dos-pesos-mixtos/SITIOS_HACIA_ATRAS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/0fe6df1d032d9d6389dff04e932e2dd53f696e41/avances-2026-12-07/dos-pesos-mixtos/REVISION_SITIOS_HACIA_ATRAS.md).
SHATX1–2. Núcleo de peso común y centros de pesos arbitrarios. Con las ternas indicadas y una coloración de los vecinos anteriores se elimina la cota de peso de los centros. Basta en particular que su cantidad no supere en más de uno el tamaño del núcleo. Pruebas candidatas a mano. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Criterio de cardinalidad para tipos universales en cualquier corrango (38e40701)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/38e4070103e1e74bb778aac4d617727df115e679/avances-2026-12-07/dos-pesos-mixtos/TIPOS_EN_TODO_RANGO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/38e4070103e1e74bb778aac4d617727df115e679/avances-2026-12-07/dos-pesos-mixtos/REVISION_TIPOS_EN_TODO_RANGO.md).
TTRGX1–2. En todo rango, una familia da el vector requerido para cada expansión paralela si y solo si es admisible y alcanza el número de bases sin circuito roto. La prueba de suficiencia usa la aciclicidad de un complejo de productos de símplices bajo listas independientes y una identidad de Euler multigraduada. Se compararon 112 series en rangos tres a seis. El control independiente incluye 19 257 familias de hasta cinco puntos. La equivalencia no da la existencia de una familia universal. Pruebas candidatas a mano. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Cilindros por color con una clase de peso común (1bd99d0d)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/1bd99d0d01480725f415feacfd82487407f8cbd6/avances-2026-12-07/dos-pesos-mixtos/CILINDROS_POR_COLOR.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/1bd99d0d01480725f415feacfd82487407f8cbd6/avances-2026-12-07/dos-pesos-mixtos/REVISION_CILINDROS_POR_COLOR.md).
CPCOX1–4. Criterio de cruces y clausuras para una clase de peso común y otros pesos individuales. En el uniforme de cualquier rango basta comprobar los cruces y el cardinal. En rango tres, con las hipótesis del §5, se da una construcción por grafos de intervalos. Pruebas candidatas a mano. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Independencia de las coloraciones en cualquier rango (0f7f399f)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/0f7f399f05ead51610a4e69fcac69af5dc96bb7d/avances-2026-12-07/dos-pesos-mixtos/INDEPENDENCIA_DE_COLORACIONES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/0f7f399f05ead51610a4e69fcac69af5dc96bb7d/avances-2026-12-07/dos-pesos-mixtos/REVISION_INDEPENDENCIA_DE_COLORACIONES.md).
ICOLX1–4. Los menores de las coloraciones compatibles son linealmente independientes sobre cualquier cuerpo. Para familias admisibles se conserva la independencia al proyectar a las bases sin circuito roto. Se recuperan las coloraciones por transversales cuando se alcanza el cardinal. Se verifican por FTUPX2 las catorce familias de siete puntos del registro de noviembre. Pruebas candidatas a mano. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Familias maximales de coloraciones en planos proyectivos (fc420beb)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/fc420beba9024ec1d96df2a1ed80037aa50f4511/avances-2026-12-07/dos-pesos-mixtos/TRIANGULOS_EN_PLANOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/fc420beba9024ec1d96df2a1ed80037aa50f4511/avances-2026-12-07/dos-pesos-mixtos/REVISION_TRIANGULOS_EN_PLANOS.md).
TPLNX1. En cada plano proyectivo finito de orden $q$ las familias admisibles maximales tienen $6(q-1)$ coloraciones. Se clasifican por un triángulo ordenado y los órdenes de sus tres lados sin los vértices. El defecto mínimo es $q^3-6(q-1)$. Los controles dan 168 y 11 232 familias para órdenes dos y tres. Prueba candidata a mano. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Giro de las capas superiores y dos proyecciones iguales (319060b5)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/319060b5728786a00137703dedbfb21ff7fb2c18/avances-2026-12-07/dos-pesos-mixtos/GIRO_DE_LA_MITAD.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/319060b5728786a00137703dedbfb21ff7fb2c18/avances-2026-12-07/dos-pesos-mixtos/REVISION_GIRO_DE_LA_MITAD.md).
GMIX1–2. Bajo las condiciones de peso y altura del §1, el giro conserva la serie y controla dos proyecciones. Sobre ese núcleo se puede insertar otro rayo de pesos individuales. Con cruce basta la desigualdad de desfases del §3. Se verificaron 1 202 giros, 648 aplicaciones y ocho comprobaciones del ejemplo. Pruebas candidatas a mano. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Supermodularidad del defecto y familias maximales de Fano (24eacb00)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/24eacb000c76a6c6b4a103eff007a0ee526d8066/avances-2026-12-07/dos-pesos-mixtos/DEFECTO_SUPERMODULAR.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/24eacb000c76a6c6b4a103eff007a0ee526d8066/avances-2026-12-07/dos-pesos-mixtos/REVISION_DEFECTO_SUPERMODULAR.md).
DSUPX1–3. La supermodularidad del defecto da una cota por pares con caracterización de la igualdad. Se clasifican las 168 familias admisibles maximales de Fano. Cada una deja tres bases sin cubrir. Pruebas candidatas a mano. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Borrado y número máximo de coloraciones compatibles (9598df74)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/9598df74d65f3c9814ef57116fedbaafd143bcf4/avances-2026-12-07/dos-pesos-mixtos/FIBRAS_DE_TIPOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/9598df74d65f3c9814ef57116fedbaafd143bcf4/avances-2026-12-07/dos-pesos-mixtos/REVISION_FIBRAS_DE_TIPOS.md).
FTUPX1–2. La existencia de una lista de coloraciones que sirva para todos los pesos equivale a encontrar una clique del cardinal prescrito. El defecto de cardinal no aumenta al borrar puntos. Pruebas candidatas a mano. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Emparejamientos parciales de todos los cardinales (b15e7e25)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/b15e7e252e0b1628e7d0b0783b389487eeebb60e/avances-2026-12-07/dos-pesos-mixtos/DOS_PAREJAS_EN_UN_EXTREMO.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/b15e7e252e0b1628e7d0b0783b389487eeebb60e/avances-2026-12-07/dos-pesos-mixtos/REVISION_DOS_PAREJAS_EN_UN_EXTREMO.md).
DPUEX1–2. Dos intervalos de pesos independientes del tamaño para centros y puntos emparejados. Sin límite en las cardinalidades de los emparejamientos. Un punto exceptuado. Pruebas candidatas a mano. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Coronas de dos escaleras con un perfil prescrito (13e99462)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/13e99462a8f405de9c5d2490227c95559bf1b6ec/avances-2026-12-07/dos-pesos-mixtos/CORONA_DE_RECTANGULOS.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/13e99462a8f405de9c5d2490227c95559bf1b6ec/avances-2026-12-07/dos-pesos-mixtos/REVISION_CORONA_DE_RECTANGULOS.md).
OCREX1–2. Criterio exacto para teselar la corona con rectángulos monótonos para $D/C>1$ no entero de numerador reducido mayor que $q$. Pruebas candidatas a mano. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Tipos universales por restricciones de hasta seis puntos (86bbf235)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/86bbf235b79c3a48b3945b2d37e61284f2313a92/avances-2026-12-07/dos-pesos-mixtos/TIPOS_POR_RESTRICCION.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/86bbf235b79c3a48b3945b2d37e61284f2313a92/avances-2026-12-07/dos-pesos-mixtos/REVISION_TIPOS_POR_RESTRICCION.md).
TUPX1–3. Una familia fija de coloraciones sirve para todos los pesos si y solo si sirve en las restricciones de hasta seis puntos. Seis es óptimo. Pruebas candidatas a mano. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.

### 1 de enero de 2027. Límite de las secciones de espesor fijo y caso divisible (7495f57e)

[Nota](https://github.com/alandaitch/stanley-corank3/blob/7495f57ec7b37d8ca5cf833057663e27d1df5084/avances-2026-12-07/dos-pesos-mixtos/OBSTRUCCION_EN_DOS_MITADES.md) y [revisión](https://github.com/alandaitch/stanley-corank3/blob/7495f57ec7b37d8ca5cf833057663e27d1df5084/avances-2026-12-07/dos-pesos-mixtos/REVISION_OBSTRUCCION_EN_DOS_MITADES.md).
ODMX1–2. Con fila inicial $P(q,D)$, espesores $C$, la serie concreta en cada fila y proyección final $P(q,D+C)$, la cota de DMREX1 es necesaria si $D/C>2$ y $2D/C$ no es entero. Si $C$ divide a $D$ se admite cualquier orden del plano. La obstrucción concierne solo al método indicado. Pruebas candidatas a mano. Dos vueltas por IA.
No hay prueba general. Ningún humano revisó este texto.
