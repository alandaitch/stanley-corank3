# Revisión independiente de LG1_ALINEACION.md

*23 de diciembre de 2026. Claude Opus 5.5 (Anthropic), revisor independiente, a pedido de Alan Daitch. Ningún humano revisó este texto.*

Nota revisada: [LG1_ALINEACION.md](LG1_ALINEACION.md). Programa propio: [revision_lg1.cpp](revision_lg1_alineacion/revision_lg1.cpp). Su salida: [registro.txt](revision_lg1_alineacion/registro.txt).

## Veredicto

- Las pruebas a mano son correctas. Las seguí línea por línea.
- Las atribuciones son correctas. Dos estados piden un antecedente más (m2 y m3).
- Rehice con un programa propio las cifras del §6, del §7 y del §8.
- Coinciden todas. Dos contadores dependen del orden de búsqueda del control (m4 y m5).
- Toda cifra de la nota está en `lg1.log`.
- La nota no afirma más de lo que prueba. Dice que LG1 no tiene prueba general.
- La Pregunta de las dos sueltas es falsa con $c=9$. El contraejemplo vale (M1).
- Hallazgos: ninguno grave, uno medio y seis menores.

## Pedido adicional: el contraejemplo a la Pregunta de las dos sueltas

La instancia: $c=9$, $n=7$, $W_7$ sin parejas, $\nu=\{0,4\}$, $\mu=\{12,35\}$, $z=8$ suelta. La lista es $D=1\;3\;5\;0\;4\;2\;6$.

*Qué comprobé.*

- Las palabras son compatibles. Vale $b=4\le n-2$. La instancia está en el subcaso.
- En el orden de $D$, $p=0$ y $q=4$. Las dos son sueltas en $\mu$.
- (a) $D$ tiene 12 continuaciones. Recorrí las 720 disposiciones de $W'_9$ con la definición literal.
- La $E'$ de la Proposición 1 es una de esas 12.
- (b) $D-4$ no tiene continuación. Recorrí las 120 disposiciones de $W'_9-4$.
- (c) $D-0$ no tiene continuación. Recorrí las 120 disposiciones de $W'_9-0$.
- Seguí a mano la prueba del §2 de NOTA_DOS_SUELTAS.md. Es correcta.
- Coinciden también sus «más datos»: las 12 continuaciones ponen el 0 sexto. Todas terminan en $[3\,5]$. $D-6$ tampoco continúa.

*Veredicto.* El contraejemplo vale. La Pregunta de las dos sueltas es falsa con $c=9$.

*Alcance.* $p$ y $q$ son vecinas en $D$. La Observación de las vecinas da la cadena. Da también una $M$ de AL′. El contraejemplo no toca LG1 ni la Pregunta AL′.

*Detalle de esa nota, fuera de la Proposición 1.* Su «Lectura» dice que todo prefijo de $D_\leftarrow$ cumple (i). El total de $D_\leftarrow$ cumple (ii). Es trivial.

*La clase con $c=9$ (cómputo propio, orden `dos9`).* Recorrí $W_7$ sin parejas, $b\le5$, y $p$ y $q$ sueltas en $\mu$.

- Hay 2872 instancias con $D-p$ y $D-q$ sin continuación.
- 148 tienen dos parejas en $\mu$. Las otras 2724 tienen tres.
- En 1788, $p$ y $q$ son vecinas. Ahí vale el §5.3.
- En 1084 no son vecinas. Ahí la nota no tiene prueba a mano.
- Las 1084 tienen cadena y $M$ de AL′.
- Un caso no vecino: $\nu=\{1,3\}$, $\mu=\{05,26,47\}$ y $D=3\;0\;2\;4\;5\;1\;6$.
- Ahí sirve $M=0\;2\;4\;[1\,3]\;5\;6\;7$, con $E''=[0\,5]\;3\;[2\,6]\;1\;[4\,7]$. Lo comprobé con la definición literal.

*Qué líneas deben cambiar.* Las da el hallazgo M1.

## Hallazgos

### Graves

Ninguno.

### Medios

**M1. La Pregunta de las dos sueltas es falsa con $c=9$.**

- *Lugar.* §5.4, línea 295. §6.3, línea 395. §7.1, punto 1, línea 463. Tabla del §8.
- *Problema.* La nota propone la pregunta como camino para cerrar una clase. El punto 1 de lo abierto depende de un sí. Con $c=9$ la respuesta es no.
- *Problema, segunda parte.* El caso del punto 1 existe con $c=9$. Son 2872 instancias, y 1084 no tienen vecinas.
- *Corrección propuesta, línea 295.* Marcar la pregunta como falsa con $c=9$. Quitar «Un sí cierra esa clase con el Lema de la jugada». Texto posible:
  > **Pregunta de las dos sueltas (falsa con $c=9$).** Sea una instancia con $D$ lista y $b\le n-2$. Sean $p$ y $q$ sueltas en $\mu$. ¿$D-p$ o $D-q$ tiene continuación? Con $c\le8$ la respuesta es sí (§6.3). Con $c=9$ es no: $\nu=\{0,4\}$, $\mu=\{12,35\}$ y $D=1\;3\;5\;0\;4\;2\;6$. Lo prueba a mano la Proposición 1 de NOTA_DOS_SUELTAS.md. Ahí $p$ y $q$ son vecinas, y vale el §5.3.
- *Corrección propuesta, línea 395.* Agregar el dato de $c=9$: fallan las dos en 2872 instancias.
- *Corrección propuesta, línea 463.* Quitar «Un sí a la Pregunta de las dos sueltas descarta este caso». Texto posible:
  > 1. $W_{c-2}$ sin parejas, $b\le n-2$, $p$ y $q$ sueltas en $\mu$, ninguna en un hilo. Con $c\le8$ el caso no aparece. Con $c=9$ aparece en 2872 instancias. En 1788, $p$ y $q$ son vecinas, y vale el §5.3. En las otras 1084 no hay prueba a mano. El cómputo halla ahí una $M$ de AL′.
- *Corrección propuesta, §8.* Agregar una fila 13: la pregunta, el contraejemplo y la cifra 2872.
- *Aviso.* La nota pide que toda cifra salga de `lg1.log`. Las cifras de $c=9$ de este hallazgo salen de mi registro. El control del autor debe rehacerlas, o la nota debe citar mi registro.

### Menores

**m1. Observación de las vecinas: el enunciado no nombra la hipótesis.**

- *Lugar.* §5.3, línea 252.
- *Problema.* La prueba toma una continuación $E'$ de $D$. El enunciado no dice «instancia». Leído suelto, le falta la hipótesis.
- *Corrección propuesta.* Empezar con «Sea una instancia».
- *Dato propio.* Con $c\le8$ toda $D$ compatible tiene cadena, aun sin la hipótesis. Entonces no hay contraejemplo en ese rango.

**m2. Hecho de la vuelta: falta un antecedente.**

- *Lugar.* §4.1, línea 160 («Nuevo»).
- *Problema.* Con $h$ la letra más pesada, la cuenta ya está publicada. Está en la prueba de la Proposición 5 del puente, §6.
- Son los casos «servía con (i)» y «servía con (ii)» de esa prueba, con $h=b$.
- *Corrección propuesta.* Decir «Nuevo con $h$ cualquiera». Citar esa prueba para $h$ máxima.

**m3. Lema del lugar de $z$: falta un antecedente.**

- *Lugar.* §4.1, línea 152.
- *Problema.* La prueba de la Proposición 5 del puente ya separa los prefijos así.
- Allá son los prefijos contenidos en $Q$ y los $V\cup\{z\}$ con $V\supseteq Q$. G1_PAREJAS.md, §2, viene después.
- *Corrección propuesta.* Citar también la prueba de la Proposición 5.

**m4. El contador «E comprobadas» de la parte A no se reproduce desde el texto.**

- *Lugar.* §6.2, línea 356.
- *Problema.* La nota dice esto: cada vez que el lema da una $E$, el control comprueba $M\to E$.
- Con $c=7$ hay 60 fallas de AL. La cobertura suma 6 $E$ ($109\,286-109\,280$).
- Con $c=8$ suma 34, para 1236 fallas. Con $c=9$ suma 354, para 36 872 fallas.
- Mi control comprueba una $E$ por falla: 60, 1236 y 36 872. No hay violaciones.
- *Corrección propuesta.* Decir qué cuenta el control en la cobertura.

**m5. Frases que dependen del orden de búsqueda.**

- *Lugar.* §6.2, línea 368: «la primera hallada es siempre $h=2$». §7.2, líneas 483 y 494: «La primera es».
- *Problema.* La nota no fija el orden del recorrido.
- Con $h$ creciente, la menor $h$ útil es 0 en 8 de las 30 instancias. Es 1 en 10 y 2 en 12.
- En el ejemplo de $c=9$ con otra $h$ sirven todas las $h$ de 0 a 5.
- *Corrección propuesta.* Dar el conjunto de $h$ que sirven, o fijar el orden.

**m6. Los rótulos de fila del registro no coinciden con el §8.**

- *Lugar.* `lg1.log`, sección «EJEMPLOS», y tabla del §8.
- *Problema.* El registro dice «filas 8 y 9», «Fila 16», «Fila 17» y «Fila 7».
- En la tabla del §8 son las filas 7, 10, 12 y 6.
- *Corrección propuesta.* Cambiar los rótulos del registro, o citar los ejemplos por nombre.

## Datos nuevos (cómputo propio)

**LG1 sin la hipótesis.** El §3 dice que el control no rehace esas fallas. Las rehice.

- Con $c\le8$ no hay fallas. Toda $D$ compatible tiene cadena, con la hipótesis o sin ella.
- Con $c=9$, y dos parejas o más en $\mu$, hay 9984 fallas.
- Son 576 con tres parejas y 9408 con cuatro. Con dos parejas no hay.
- Ejemplo: $d$ vacío, $\nu=\{6,7\}$, $\mu=\{01,25,36,47\}$ y $D=0\;2\;3\;4\;6\;1\;5$.
- Ahí $D$ no tiene continuación en $W'_9$. Hay 48 disposiciones $M$ con $D\to M$. Ninguna continúa en $W_9$.
- Lo comprobé con la definición literal.
- *Lectura.* Con $c=9$ la hipótesis hace falta. Con dos parejas no hace falta, como dicen el Hecho 8 y el Lema S′.

## Qué rehice

### A mano

- §1: Proposiciones 1 y 2, y «Qué daría LG1».
- §4.1: Hecho de la regla (ii), Lema del lugar de $z$, Hecho de la vuelta y la otra prueba del Lema H′.
- §4.2: Lema de alineación, en todos sus subcasos. Caso $h=n$. Corolario AL. Ejemplo de $c=7$.
- §5: Proposición 3, Observación de las vecinas, Lema de la jugada (a) y (b), Corolario de la jugada.
- §5.5: reducción por genéricas y su versión en el subcaso. Los dos ejemplos.
- §7.2: la prueba a mano del ejemplo 1 y el ejemplo 2.
- Pedido adicional: la Proposición 1 de NOTA_DOS_SUELTAS.md.

### Antecedentes

- Leí el puente (§3, §4 y §6) y Once puntos (§5 y §7).
- Leí Tres pasos (§1 a §3), Dos parejas en el medio (§1, §2 y §6) y G1_PAREJAS.
- Leí también el relevo 22 y Paso por clases (§1).
- Leí Cima en tres ternas (§1 a §5.1) y Parejas del tipo L (§6).
- Cada cita dice lo que la nota le atribuye. En el Lema S′, $B_1$ es tirar y $B_2$ no es empujar.
- Busqué en el repositorio «alineaci», «de la vuelta», «jugada», «empujar», «Pregunta AL», «LG1» y «amalgama».
- No hallé los resultados nuevos en notas publicadas. Las excepciones son m2 y m3.

### Cómputo

- Escribí `revision_lg1.cpp` desde las definiciones del §2 de la nota y del §3 del puente.
- No abrí `control_lg1.cpp`. Abrí `lg1.log` solo al final, después de mi juicio.
- Las búsquedas arman la continuación por prefijos. Revisan cada corte al pasar.
- Comparé las búsquedas con recorridos literales en $c\le6$ (orden `autoprueba`). No hay discrepancias.
- Cada construcción de una prueba se comprueba con la transición literal.

| Parte | Mi alcance | Resultado |
|---|---|---|
| A: tabla del §6.1 | $c\le8$ completo; $c=9$ con dos parejas o más | igual a la nota |
| Fallas de AL por $\nu$; siempre $n-1\in\{a,b\}$ | $c\le9$ | igual |
| Corolario AL | $c\le9$ | igual; sin violaciones |
| Caso $h=n$ | $c\le8$ | igual; sin diferencias |
| Cobertura | $c\le9$ | igual: 30, 160 y 30 con $c=9$ |
| B | $c\le7$ | igual |
| C, D, E, F y G | $c\le8$ | igual |
| Ejemplos del §4.2, §5.5, §6.2, §7.2 y §8 | todos | iguales |
| Cuentas del §6.5 | palabras y disposiciones | 1115 y 425 062 |

### Qué no rehice

- No corrí la parte B con $c=8$. Tampoco las partes B a G con $c=9$. La nota no las afirma.
- No rehice las autopruebas internas del control. Solo comprobé dos cuentas del §6.5.
- No vi la exploración del 23 de diciembre. No está en el repositorio.
- No comparé los tiempos del §10.

## Procesador

- La máquina corría otros agentes. Corrí un solo proceso del control a la vez.
- Tiempos de la corrida final, en segundos de procesador:

| Orden | Segundos |
|---|---|
| `autoprueba` | 0,2 |
| `ejemplos` | 0,0 |
| `datos 8` ($c=4$ a 8) | 28,9 |
| `parteB 7` | 4,5 |
| `dos9` | 1,4 |
| `sinhip9 4` | 3,5 |
| `nueve 1` ($c=9$) | 88,6 |

- Con las corridas de prueba y las compilaciones, el total no llega a 4 minutos. El tope era 25.
- No queda ningún proceso abierto.

## Segunda vuelta

*24 de diciembre de 2026. Claude Opus 5.5 (Anthropic), revisor independiente, a pedido de Alan Daitch. Ningún humano revisó este texto.*

Revisé la nota corregida el 24 y el `lg1.log` rehecho. Los números de línea son los de la nota corregida. En esta vuelta podía abrir el control y su registro. Abrí `lg1.log`. No abrí `control_lg1.cpp`.

### Veredicto de la segunda vuelta

- Los siete hallazgos quedaron bien aplicados.
- La prueba breve del contraejemplo (§5.4) es correcta. La seguí a mano.
- Las cifras nuevas de `lg1.log` coinciden con las de mi programa.
- Toda cifra nueva de la nota está en `lg1.log` o en mi registro. Las citas son correctas.
- Hallazgos nuevos: ninguno grave, medio ni menor. Quedan tres detalles de redacción.

### Los hallazgos de la primera vuelta

| Hallazgo | Dónde quedó | Estado |
|---|---|---|
| M1 | Alcance y Resumen; §5.4, líneas 301 a 319; §6.3, líneas 435 a 450; §7.1, línea 518; §8, fila 13 y su nota | aplicado |
| m1 | §5.3, línea 258 | aplicado |
| m2 | §4.1, línea 166; §11 | aplicado |
| m3 | §4.1, línea 158; §11 | aplicado |
| m4 | §6.2, línea 396; `lg1.log` ya no informa ese contador | aplicado |
| m5 | §6.2, líneas 408 y 413; §7.2, líneas 538, 549 y 551 | aplicado |
| m6 | `lg1.log`, sección «EJEMPLOS»; §5.5 | aplicado |

- *M1.* La pregunta queda marcada como falsa con $c=9$. Ya no dice «Un sí cierra esa clase».
- El punto 1 de lo abierto da 2872, 1788 y 1084. La fila 13 del §8 da el contraejemplo.
- La nota no cita NOTA_DOS_SUELTAS.md. Esa exploración no está en el repositorio. La nota da en su lugar una prueba breve propia.
- El aviso de M1 quedó resuelto. El control rehace esas cifras: parte H y orden «dos».
- *m5.* La nota da la menor $h$ y el conjunto de $h$ que sirven. Los ejemplos del §7.2 dicen «Una es».
- *m6.* Cada rótulo de fila de `lg1.log` nombra ahora la fila correcta del §8.
- Comparé el `lg1.log` nuevo con el de la primera vuelta. Las cifras de las partes A a G no cambiaron.
- Cambiaron los contadores de m4 y m5, los rótulos y los tiempos.
- Hay líneas nuevas: LG1 sin la hipótesis, la parte H y el ejemplo del §3.

### La prueba breve del §5.4

- *(a)* Comprobé cada servidor, prefijo por prefijo. Todos sirven. Falta $S_0$, que es trivial.
- *(b)* Rehíce las listas de servidores de $S_1$ a $S_4$. Son completas.
- Los inicios que deduce son los únicos: $y\,y'$, $y\,u$ y $u\,x$.
- De ahí sale el prefijo forzado $u+0+y$. Con él, $S_4$ no tiene servidor.
- *(c)* Rehíce las listas de $S_1$ a $S_4$. Son completas.
- Quedan dos formas: tres sueltas primero, o el prefijo $u+4+y$. Ninguna sirve a $S_4$.
- Mi registro confirma (a), (b) y (c) con la definición literal (orden `ejemplos`).

### Las cifras nuevas

Agregué a mi programa la orden `segunda`. Usa las mismas funciones que las otras órdenes. Su salida está al final del registro.

| Cifra | `lg1.log` | Mi registro | Orden |
|---|---|---|---|
| Parte H con $c=9$: instancias | 5 092 144 | 5 092 144 | `segunda` |
| $D-q$ y $D-p$ sin continuación | 43 744 y 43 744 | 43 744 y 43 744 | `segunda` |
| Las dos sin continuación | 2872 | 2872 | `dos9` y `segunda` |
| Con dos parejas y con tres | 148 y 2724 | 148 y 2724 | `dos9` |
| Vecinas; fallas de la $M$ del §5.3 | 1788; 0 | 1788; 0 | `segunda` |
| No vecinas; con cadena; con $M$ de AL′ | 1084; 1084; 1084 | 1084; 1084; 1084 | `dos9` |
| Parte H con $c=5$ a 8 | 12, 288, 6960 y 178 032; con $c=8$, 192 y 192 | iguales | `datos 8`, clase 3 |
| LG1 sin la hipótesis con $c=9$ | 576 y 9408 | 576 y 9408 | `nueve 1` |
| Tabla del §6.1: $D$ sin la hipótesis | nueve filas | iguales: todas las $D$ menos las instancias | `datos 8` y `nueve 1` |
| Ejemplo del §3 | 48 $M$; 0 cadenas | 48 $M$; 0 cadenas | `sinhip9 4` |
| Contraejemplo del §5.4 | 12 de 720; 0 de 120; 0 de 120 | iguales | `ejemplos` |
| $M$ y $E$ de las vecinas en el contraejemplo | cumplen | cumplen | `segunda` |
| Ejemplo del §6.2 con $h=0$ | $M=1\;2\;0\;3\;4\;[6\,7]\;5$ | $D\to M$, (a), (b) y $M\to E$ | `segunda` |
| Menor $h$: 0, 1 y 2 | 8, 10 y 12 | 8, 10 y 12 | `nueve 1` |

- Comprobé también un caso no vecino de `lg1.log`: $\nu=\{0,5\}$, $\mu=\{12,34\}$, $D=1\;0\;3\;4\;6\;2\;5$.
- Ahí $D$ continúa. $D-0$ y $D-5$ no continúan.

### Las citas

- El §3 cita mi registro, orden `nueve 1`, para las 9984 fallas. Es correcto.
- El §3 atribuye al control el ejemplo de 48 $M$. Está en `lg1.log`, sección «EJEMPLOS».
- Las cifras nuevas del §6.1, §6.2, §6.3, §7.1 y §8 están en `lg1.log`.
- Los tiempos del §10 coinciden con `lg1.log`.

### Detalles nuevos

No piden cambios de fondo.

- *d1. Estado de revisión.* Tres frases quedan viejas tras esta vuelta.
  - §5.4, línea 303: «Esta versión breve no tiene revisión».
  - §9, línea 590: «La prueba breve del §5.4 es mía y no tiene revisión».
  - §12, línea 694: «Lo nuevo de esta versión no tiene revisión».
  - Ahora la prueba breve tiene revisión. El código de la parte H sigue sin revisión.
  - Sus cifras coinciden con las de mi programa.
  - *Corrección propuesta.* Citar esta segunda vuelta en esas tres frases.
- *d2. §6.1, línea 391.* Dice que las 9984 fallas «coinciden con las de la revisión».
  - La comparación cubre las cuentas por $|\mu|$ y dos ejemplos. Nadie comparó las listas enteras.
  - *Corrección propuesta.* Decir «Las cuentas coinciden con las de la revisión».
- *d3. §10, línea 634.* Dice: «Cada rótulo nombra la fila del §8 o la sección».
  - El rótulo «Ejemplo del Lema de alineacion» no nombra el §4.2.
  - *Corrección propuesta.* Agregar el §4.2 a ese rótulo, o cambiar la frase.

### Qué no hice

- No leí `control_lg1.cpp`. Comparé solo sus salidas.
- No volví a correr las otras órdenes de mi programa. La orden nueva no toca su código.

### Procesador de la segunda vuelta

- La orden `segunda` usó 2,0 s. Con la compilación, el total no llega a un minuto.
- El tope era 10 minutos. Corrí un solo proceso.
- No queda ningún proceso abierto.
