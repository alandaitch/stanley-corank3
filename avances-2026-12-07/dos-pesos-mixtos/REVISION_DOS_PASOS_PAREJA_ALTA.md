Revisión hecha por otra instancia de IA (Claude). Ningún humano revisó este texto.

# Revisión de «Dos pasos con la pareja pesada alta»

*21 de diciembre de 2026. Revisor: otra instancia de IA, Claude Fable 5.2 (Anthropic).*

Nota revisada: [Dos pasos con la pareja pesada alta](DOS_PASOS_PAREJA_ALTA.md). Versión leída: 264 líneas y 28 026 bytes, guardada el 21 de diciembre de 2026 a las 21:49:52. Su §8 dice «Pendiente». La nota no cambió durante la revisión.

## 1. Veredicto

- Los enunciados del cuerpo de la nota son correctos. Son seis: Lema I, Lema E, Proposición K, Teorema A y Consecuencias 11 y 12.
- Las pruebas son correctas. Las revisé a mano, paso por paso (§6.3).
- Programé las diez construcciones del Lema E desde las tablas. Ninguna falla hasta $c=8$.
- Repetí las cifras de los §4, §6 y §7 con programas propios. Todas coinciden. Ninguna difiere (§3).
- Las fallas de dos pasos publicadas cumplen la Consecuencia 12, hasta $c=10$.
- Hago 7 objeciones: 2 medias y 5 menores. Ninguna es grave. Ninguna toca un teorema (§2).
- Objeción 1: la condición 3 del Lema I sobra. La nota dice que hace falta.
- Objeción 2: el Resumen enuncia el Lema E sin (H). Así es falso.
- Hallé datos nuevos (§4). El Lema I salva algunas disposiciones rodeadas. La nota sugiere lo contrario.
- No hallé antecedentes del Lema I ni del Teorema A en el repositorio (§6.4).
- La nota no contradice ningún dato publicado que yo haya comparado.
- No hay prueba general. La nota no afirma ninguna.
- La nota no prueba la conjetura de Stanley ni la Conjetura A. No las nombra.
- Tampoco prueba el lema de tres pasos. Lo dice en su «Alcance».

## 2. Errores y objeciones

No hallé errores graves. Ningún enunciado del cuerpo cambia.

| N.º | Gravedad | Lugar | Objeción |
|---|---|---|---|
| 1 | media | Resumen, §2 y §6 | La condición 3 del Lema I sale de la condición 1. |
| 2 | media | Resumen | El Lema E está enunciado sin (H). Sin (H) es falso. |
| 3 | menor | §1 | (H) sobra en el caso L. |
| 4 | menor | §6 | «Para las disposiciones rodeadas hace falta otra idea» dice más que los datos. |
| 5 | menor | Resumen y §6 | «El Lema I no mueve nada en la familia $F$» se muestra en una sola disposición. |
| 6 | menor | §2 | El Lema S no cambia dos letras de lugar. Falta citar la Proposición U. |
| 7 | menor | §6 | Las 24 fallas no están «contadas por $C$ y cima». |

### Objeción 1 (media). La condición 3 del Lema I sobra

**Citas.**

- Resumen: «Sus tres hipótesis hacen falta.»
- §2: «3. $b=n$, o el bloque de $n$ está después de $b$.»
- §2, prueba: «Además $n\notin V$, por la condición 3.»
- §6: «**Las tres condiciones del Lema I hacen falta (ejemplos hallados por cómputo, comprobados a mano).**»
- §6: «*Condición 3.* $C=0\;2\;1$ y $B=0\;[2\,3]\;1$, con $n=3$. La letra 1 está después del bloque de $n$. Cambiar 1 con 0 da $1\;[2\,3]\;0$. El prefijo $\{0,2\}$ queda sin servidor.»

**Argumento (a mano).**

- Sea $b$ una letra suelta con la condición 1. Supongamos $b\ne n$.
- Entonces $n>b$: $n$ es la letra más pesada de $B$.
- Por la condición 1, $n$ no está antes de $b$.
- $n$ no comparte bloque con $b$: $b$ es suelta.
- Entonces el bloque de $n$ está después de $b$. Vale la condición 3.
- La forma invertida es igual.

**Qué cambia.**

- La condición 3 no es una hipótesis independiente. La frase «las tres condiciones hacen falta» es falsa para la tercera.
- El tercer ejemplo no aísla la condición 3. Ahí $a=0$ y $b=1$. La letra 3 está antes de 1. Fallan también las condiciones 1 y 2.
- Ningún ejemplo puede cumplir 1 y 2 sin cumplir 3.
- Los otros dos ejemplos son correctos. El de la condición 2 cumple 1 y 3. El de la condición 1 cumple 2 y 3.
- El lema es verdadero como está escrito. La objeción no toca su prueba.

**Cómputo.**

- `lema_i.py`, variante «con 1 y 2 y sin 3»: 0 cambios hasta $c=7$.
- `hipotesis.py`: 32 418 letras sueltas con la condición 1 con $c=8$. Todas cumplen la 3.
- `ejemplos.py` evalúa las tres condiciones en los tres ejemplos de la nota.

**Propuesta.**

- Quitá la condición 3, o decí que sale de la 1.
- En la prueba, cambiá «por la condición 3» por «por la condición 1».
- Escribí «las condiciones 1 y 2 hacen falta». Borrá el tercer ejemplo.
- En el Resumen, quitá «y que la letra nueva no esté antes».

### Objeción 2 (media). El Resumen enuncia el Lema E sin (H)

**Citas.**

- Resumen: «**Lema E (§3; a mano).** Sea $W_c$ con exactamente dos parejas separadas. Una disposición $B$ sin continuación tiene una estructura precisa. Las letras del intervalo de la pareja pesada son sueltas.»
- §1: «Las palabras son *abstractas*, salvo aviso.»

**Contraejemplo (a mano y por cómputo).**

- $c=5$. $W_4$ tiene la pareja $\{0,3\}$. $W_5$ tiene $\{1,2\}$ y $\{3,4\}$. Es el caso G, con $x=3$.
- $B=1\;[0\,3]\;2$. La letra 3 está en la zona y no es suelta. No vale (H).
- $B$ es muerta. Recorrí a mano las seis disposiciones $E$. En cada una queda sin servidor el prefijo $\{1\}$ o el prefijo $\{0,1,3\}$.
- Entonces una disposición muerta no cumple (E1).

**Cuentas (cómputo).**

- Caso G sin (H): hay 2, 8, 36, 192 y 1200 pares de $B$ muerta y cima, con $c=5$ a 9.
- Hasta $c=8$, en todos falla solo (E1) (`hipotesis.py`).

**Alcance.**

- Cuatro enunciados usan (H): Lema E, Proposición K, Teorema A y Consecuencia 12.
- El cuerpo de la nota pide (H) en los cuatro. Ahí son correctos.
- El Resumen omite (H) en los cuatro.
- Sin (H), el Lema E es falso. Los otros tres no están probados sin (H).
- En esos tres no hallé contraejemplos sin (H), hasta $c=9$ (§4.3).
- (H) vale en toda palabra de un sistema de ternas. La nota lo dice en el §1.

**Propuesta.** Nombrá (H) en esas cuatro líneas del Resumen. Sirve «con (H)» o «en palabras de sistemas de ternas».

### Objeción 3 (menor). (H) sobra en el caso L

**Cita.** §1: «En el caso L, $\{x,y\}$ no es una pareja de $W_{c-1}$.»

**Argumento (a mano; es del revisor y nadie lo revisó).**

- Supongamos el caso L y que $[x\,y]$ es un bloque de $B$. Entonces $B$ es viva.
- Si $u$ y $v$ comparten bloque, $E$ es $B$ con $g$ al final. Las otras parejas de $B$ se abren. Todo prefijo de $B$ es prefijo de $E$.
- Si no, $E$ tiene $[u\,v]$ en el lugar de $\ell_1$. Tiene $g$ en el de $\ell_2$. El bloque $[x\,y]$ queda en su lugar. Las demás letras quedan sueltas en su lugar.
- Los tramos dan $V=P$, $V=P+\ell_2$ y $V=P+g$. Los dos últimos sirven por (ii).

**Cómputo.**

- `hipotesis.py` arma esa $E$ y comprueba $B\to E$ con la definición literal. Son 79 800 pares con $c=8$, sin fallas.
- El motor no halla disposiciones muertas en 1 512 000 pares con $c=9$.

**Lectura.**

- Sin (H), el caso L no tiene disposiciones muertas. El Lema E, la Proposición K y el Teorema A valen ahí sin (H).
- (H) hace falta solo en el caso G (objeción 2).
- No es un error. Es una precisión.
- Otra precisión. (H) usa $x$ e $y$ de las parejas separadas. La Consecuencia 12 supone (H) antes de saber que están separadas: «Supongamos que $W_c$ tiene exactamente dos parejas y que vale (H).» Alcanza con definir $y$ como en el Teorema A.

### Objeción 4 (menor). Las disposiciones rodeadas y el Lema I

**Cita.** §6: «**Un cambio conserva los lugares.** El Lema I cambia dos letras sueltas de lugar. No mueve bloques. Dos letras pesadas, una a cada lado del intervalo, siguen así después de cualquier cadena de cambios entre ellas. Para las disposiciones rodeadas hace falta otra idea.»

**Primera parte: vale, pero la razón no alcanza.**

- La frase trata los cambios «entre ellas». No trata los demás cambios.
- «No mueve bloques» no alcanza. Un cambio puede mover una letra pesada suelta.
- Enunciado preciso: todo cambio del Lema I lleva una disposición rodeada a una disposición rodeada.
- Prueba (a mano; es del revisor y nadie la revisó). Sea $B$ rodeada. Sea $Q$ el primer bloque de $B$ con una letra pesada. $Q$ está antes de toda letra de $I$. Sea $(a,b)$ un cambio de la forma directa.
  - *$b$ está después de $Q$.* Entonces $b$ pesa más que una letra pesada: es pesada. La letra $a$ también: es la más pesada anterior. El cambio cambia dos letras pesadas entre sí. El conjunto de lugares con letras pesadas no cambia. Las letras de $I$ no se mueven.
  - *$b$ es el bloque $Q$.* Toda letra anterior está antes de toda letra de $I$ y no es pesada. Entonces $a<x$. La letra pesada $b$ pasa a un lugar anterior. Las letras de $I$ no se mueven.
  - *$b$ está antes de $Q$.* Entonces $a$ y $b$ son menores que $x$. El cambio no mueve letras de $I$ ni letras pesadas.
  - En los casos segundo y tercero no se mueve la letra pesada posterior a $I$.
  - La forma invertida es simétrica. Usa el último bloque con una letra pesada.
- Cómputo: 26 712 cambios en disposiciones rodeadas con $c=8$, sin excepciones (`hipotesis.py`). El motor no halla excepciones hasta $c=9$.

**Segunda parte: dice más que los datos.**

- Una disposición rodeada puede ser viva. «Rodeada» no implica «muerta».
- Un cambio del Lema I puede llevar una $B$ muerta y rodeada a una $B'$ viva. $B'$ sigue rodeada.
- Ejemplo con $c=8$, comprobado con la definición literal (`ejemplos.py`, parte 7). $W_6$ y $W_7$ no tienen parejas. $W_8$ tiene $\{1,2\}$ y $\{3,4\}$. Sean $C=0\;1\;5\;3\;4\;2$ y $B=0\;1\;5\;3\;4\;2\;6$.
- $I=\{3,4\}$. Las letras pesadas son 5 y 6. $B$ es muerta, cumple (E0) a (E3) y está rodeada. No vale la hipótesis de la Proposición K.
- La letra 1 pesa más que la letra anterior, 0. El cambio da $B'=1\;0\;5\;3\;4\;2\;6$. Es viva: sigue $E=[1\,2]\;5\;6\;7\;0\;[3\,4]$.
- Pares de $B$ muerta y rodeada y cima, con (H): 72, 2080 y 41 988 con $c=7$, 8 y 9.
- De ellos llegan a una viva con cadenas de cambios del Lema I: 0, 208 y 7452.

**Lectura.** La Proposición K no cubre las disposiciones rodeadas. El Lema I sí salva algunas. En una falla de dos pasos no salva ninguna: ahí toda continuación es muerta.

**Propuesta.** Cambiá la última frase por «La Proposición K no cubre las disposiciones rodeadas». Agregá el enunciado preciso.

### Objeción 5 (menor). «El Lema I no mueve nada en la familia $F$»

**Citas.**

- Resumen: «El Lema I no mueve nada en la familia $F$.»
- §6: «**El Lema I no mueve nada en la familia $F$.** Con $c=7$: $W_6$ tiene $\{0,4\}$ y $\{1,5\}$, $W_7$ tiene $\{0,1\}$ y $\{2,3\}$, y $B=[0\,4]\;2\;3\;[1\,5]$.»

**Objeción.**

- La nota muestra una sola $B$, con $c=7$. El título habla de toda la familia.
- Lo comprobé en toda continuación de toda falla publicada de $F$ (`fallas_publicadas.py`). Son 48, 1296, 40 320 y 1 587 840 continuaciones con $c=7$, 8, 9 y 10.
- El Lema I no permite ningún cambio en ninguna.
- Entonces la frase vale como dato hasta $c=10$. No está probada para todo $c$.
- Fuera de $F$ es distinto. Las 144 fallas nuevas de $c=10$ tienen 1304 continuaciones. El Lema I permite un cambio en cada una.

**Propuesta.** Decí el alcance: «dato hasta $c=10$». Nombrá las 144 fallas nuevas.

### Objeción 6 (menor). El antecedente y el ejemplo de uso

**Citas.**

- §2: «*Antecedente.* El Lema S de Once puntos cambia de lugar la letra nueva y una letra de la pareja liviana. Es un intercambio con una condición sobre $C$.»
- §2: «En particular, si $W_{c-1}$ no tiene parejas, toda $C$ con continuación tiene una continuación que empieza con $n$ y otra que termina con $n$.»

**Objeción.**

- El Lema S no cambia dos letras de lugar. [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7, dice: «$w$ sale de su lugar, la letra $c-2$ ocupa ese lugar y $w$ va justo después de $x$.»
- Ahí la letra nueva entra en el lugar de $w$. La letra $w$ no pasa al lugar de otra letra. No es un intercambio de dos letras de $B$.
- El «en particular» ya está publicado. Sale de la Proposición U de Once puntos, §7, que da más.
- La Proposición U, con los índices corridos, dice esto. Supongamos $W_{c-1}$ sin parejas. Toda $C$ continúa en la lista creciente con $n$ en cualquier lugar.
- No es un error: la nota no lo presenta como nuevo. Falta la cita.

**Propuesta.** Describí el movimiento del Lema S como es. Citá la Proposición U en el ejemplo de uso.

### Objeción 7 (menor). «contadas por $C$ y cima»

**Cita.** §6: «Halla 24 fallas de dos pasos, contadas por $C$ y cima, todas con $y=3=c-4$.»

**Objeción.**

- Las 24 son ternas de $C$, palabra $W_{c-1}$ y cima.
- Los pares distintos de $C$ y cima son 12: 8 de sistemas y 4 con $\{0,1\}$ en $W_5$.
- Cada par aparece con dos palabras $W_6$: $\{0,4\},\{1,5\}$ y $\{0,5\},\{1,4\}$.
- La cifra 24 es correcta. La unidad está mal nombrada.

**Propuesta.** Escribí «contadas por $C$, palabra $W_{c-1}$ y cima».

## 3. Cifras que coinciden y cifras que difieren

### 3.1 Cifras que difieren

Ninguna.

### 3.2 Cifras de la nota que coinciden

«Dos programas» quiere decir: un programa de Python y el motor de C++. Los dos son del revisor.

| Lugar | Cifra de la nota | Cifra del revisor | Programas |
|---|---|---|---|
| §7, parte 1, $c=7$ | 957 332 transiciones | 957 332 | dos |
| §7, parte 1, $c=7$ | 1 573 092 cambios | 1 573 092 | dos |
| §7, parte 2, caso G, $c=8$ | 141 288 con (E0) | 141 288 | dos |
| §7, parte 2, caso G, $c=8$ | 98 908 con construcción | 98 908 | `lema_e.py` |
| §7, parte 2, caso G, $c=8$ | 42 380 con la estructura | 42 380 | dos |
| §7, parte 2, caso L, $c=8$ | 100 896 con (E0) | 100 896 | dos |
| §7, parte 2, caso L, $c=8$ | 68 424 con construcción | 68 424 | `lema_e.py` |
| §7, parte 2, caso L, $c=8$ | 32 472 con la estructura | 32 472 | dos |
| §7, parte 3, $c=7$ | 2 122 920 ternas | 2 122 920 | dos |
| §7, parte 3, $c=7$ | 3 975 138 procesos | 3 975 138 | dos |
| §7, parte 3, $c=7$ | el proceso más largo tiene 4 cambios | 4 | dos |
| §6, $c=7$, caso G | 3608 con (E0) a (E3); 72 vivas | 3608 y 72 | dos |
| §6, $c=7$, caso L | 1868 con (E0) a (E3); 160 vivas | 1868 y 160 | dos |
| §6, $c\le6$ | ninguna disposición con (E0) a (E3) es viva | ninguna | `lema_e.py` |
| §6, $c=7$ | 29 628 ternas con $B$ rodeada, todas con $y=3$ | 29 628, todas con $y=3$ | dos |
| §6, $c=7$ | 24 fallas de dos pasos, todas con $y=3$ | 24, todas con $y=3$ | dos |
| §6, $c=7$ | 16 de sistemas de ternas | 16 | dos |
| §6, $c=7$ | 8 con $\{0,1\}$ en $W_5$ y en $W_7$ | 8 | dos |
| §6, ejemplo de $c=8$ | 4208 continuaciones; 2764 vivas | 4208 y 2764 | `ejemplos.py` |
| §6, ejemplo de $c=8$ | ninguna viva a uno o dos cambios; cuatro a tres | 0, 0 y 4 | `ejemplos.py` |
| §6, «sacar a $n$ de la zona» | sin fallas hasta $c=8$; falla con $c=9$ | 0 hasta $c=8$; 64 con $c=9$ | dos hasta $c=7$; motor después |
| §6, «la letra nueva en una punta» | sin fallas hasta $c=7$; falla con $c=8$ | 0 hasta $c=7$; 3552 con $c=8$ | dos hasta $c=7$; motor después |

### 3.3 Ejemplos de la nota que comprobé

`ejemplos.py` usa solo la definición literal. Todas sus comprobaciones dan bien.

- §4, caso G, $c=8$: $C\to B$; $B$ es muerta; el cambio de 4 y 6 es del Lema I; $C\to B'$; $B'\to E$.
- §4, $y=c-3$, $c=7$: $C\to B$; $B$ es muerta; los dos cambios son del Lema I; la disposición del medio es muerta; la última sigue en $E$.
- §6, familia $F$, $c=7$: las letras pesadas son 4 y 5; $B$ está rodeada y es muerta; el Lema I no permite cambios.
- §6, tres ejemplos del Lema I: $C\to B$ vale, $C\to B'$ no vale, y el prefijo dicho queda sin servidor. La objeción 1 trata el tercero.
- §6, dos disposiciones vivas con (E0) a (E3): valen (H), la estructura y $B\to E$.
- §6, ejemplo de $W_5$ con $\{0,1\}$: es una de mis 8 fallas abstractas.
- §6, «mover un solo bloque vecino»: las cuatro vivas a tres cambios son $0\;4\;1\;3\;2\;6\;5$, $0\;4\;1\;5\;3\;6\;2$, $0\;6\;1\;4\;3\;5\;2$ y $4\;6\;0\;1\;3\;5\;2$.

### 3.4 Datos publicados que comparé

- [dos_pasos_fallas.txt](dos_pasos_fallas.txt) tiene 16, 144 y 1152 fallas con $c=7$, 8 y 9. Mi búsqueda directa da las mismas listas, línea por línea (`comparar_fallas.py`).
- Las 1312 fallas de esa lista y las 9744 de [dos_pasos_fallas_c10.txt](dos_pasos_fallas_c10.txt) cumplen la Consecuencia 12. Las parejas están separadas, vale (H) e $y\le c-4$. Toda continuación es muerta, cumple (E0) a (E3) y está rodeada. Son 48, 1296, 40 320 y 1 589 144 continuaciones.
- [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7, da 65 674 casos sin continuación con parejas separadas y $c=8$. Mi cuenta de pares muertos con (H) es 65 674.
- Once puntos pide parejas compatibles. (H) pide menos: admite que $\{u,v\}$ sea pareja de $W_{c-1}$. Esos casos no tienen disposiciones muertas, por el punto 2 del Lema P.
- Once puntos, §7, da la tabla de casos sin continuación. Repetí cuatro filas: (588, 32), (13 140, 420), (216 720, 54 024) y (267 300, 5244).
- La familia $F$ cumple $y\le c-4$ por definición. Las 144 fallas nuevas de $c=10$ tienen $y=3$. El Teorema A no las contradice.

## 4. Datos nuevos del revisor

Son datos de programas del revisor. Nadie los repitió. No son teoremas. Cada dato dice cuántos programas lo dan. Mis dos programas no son independientes entre sí: tienen el mismo autor.

### 4.1 Lema I con $c$ mayor

| $c$ | Transiciones | Cambios | Fallas | Programas |
|---|---|---|---|---|
| 7 | 957 332 | 1 573 092 | 0 | dos |
| 8 | 57 541 070 | 105 483 942 | 0 | uno (motor) |
| 9 | 4 412 837 164 | 8 838 004 956 | 0 | uno (motor) |

### 4.2 Variantes del Lema I (un programa, $c=7$)

`lema_i.py` aplica cada variante a toda transición. Cuenta los cambios que rompen la transición.

| Variante | Cambios | Rompen | Primer $c$ con falla |
|---|---|---|---|
| Sin la condición 2: $a$ suelta anterior, no la más pesada | 2 101 790 | 185 482 | 5 |
| Sin la condición 1: $b$ más liviana que $a$ | 1 110 150 | 54 690 | 6 |
| Con 1 y 2 y sin 3 | 0 | 0 | no hay casos |
| $a$ en una pareja; cambia el bloque entero | 360 988 | 127 442 | 5 |
| $b$ en una pareja; sus dos letras pesan más que lo anterior | 91 582 | 55 534 | 4 |
| $b$ en una pareja; solo $b$ pesa más que lo anterior | 288 994 | 96 006 | 5 |
| $a$ pesa más solo que las letras entre $a$ y $b$ | 869 520 | 37 746 | 6 |
| $b$ pasa al primer lugar | 1 934 080 | 198 144 | 5 |
| $b$ cambia con el bloque justo anterior | 1 934 080 | 98 992 | 5 |

- Respuesta a dos preguntas del encargo. El lema no vale con $a$ en una pareja. Tampoco vale con $b$ en una pareja.
- Ejemplo con $a$ en una pareja: $C=0\;1\;2$, $B=3\;0\;[1\,2]$, forma invertida, $B'=[1\,2]\;0\;3$.
- Ejemplo con $b$ en una pareja: $C=0\;1$, $B=0\;[1\,2]$, $B'=[1\,2]\;0$.
- El registro tiene un ejemplo de cada variante.

### 4.3 La hipótesis (H)

- *Lema E sin (H), caso G (dos programas hasta $c=8$).* Es falso: objeción 2.
- *Caso L sin (H) (argumento a mano del revisor y dos programas).* No hay disposiciones muertas: objeción 3.
- *Teorema A sin (H) (dato; dos programas con $c=7$, uno después).* No hallé fallas hasta $c=9$.
- Un caso es una terna: una $C$ con continuación, una palabra $W_{c-1}$ y una cima.
- Casos sin (H) con $y\ge c-3$: 1 390 480, 61 450 880 y 2 962 737 190 con $c=7$, 8 y 9.
- Toda falla de dos pasos hallada cumple (H). Son 24, 216 y 1728 con $c=7$, 8 y 9.
- El caso que decide es el caso G sin (H). Solo ahí hay disposiciones muertas sin (H).
- Son 405 716, 17 849 804 y 862 775 034 casos con $c=7$, 8 y 9. Ninguno falla.
- No tengo prueba. No es un teorema. Sin (H) la prueba de la nota no sirve: falla (E1).

### 4.4 Lema E por fuerza bruta con $c=9$ (un programa)

El motor decide si cada $B$ es viva sin usar las tablas.

| Caso, con (H) | Con (E0) | Con la estructura | Vivas con la estructura | Muertas |
|---|---|---|---|---|
| G, $c=8$ | 141 288 | 42 380 | 2398 | 39 982 |
| L, $c=8$ | 100 896 | 32 472 | 6780 | 25 692 |
| G, $c=9$ | 2 286 312 | 528 680 | 54 332 | 474 348 |
| L, $c=9$ | 2 219 256 | 563 768 | 189 480 | 374 288 |

- Toda disposición muerta con (H) cumple (E0) a (E3), hasta $c=9$.
- Las filas de $c=8$ salen de dos programas.
- *Lema P, punto 1.* La nota lo cita con palabras abstractas. Once puntos lo enuncia sin pedir compatibilidad. Lo comprobé: con parejas no separadas no hay disposiciones muertas. Son 258 300, 4 939 200 y 97 161 120 pares con $c=7$, 8 y 9.
- *Las filas valen sin el cierre (un programa, $c\le8$).* Cada fila sirve siempre que vale su columna «Orden en $B$ y condición». No hace falta (E0). En el caso G tampoco hace falta (H). Son 1 418 368 disposiciones $E$ armadas con $c=8$.

### 4.5 Dos pasos con $c=8$ y $c=9$ (un programa)

| $c$ | Casos con (H) e $y\ge c-3$ | Fallas ahí | Fallas de dos pasos | De sistemas | Abstractas |
|---|---|---|---|---|---|
| 7 | 1 860 872 | 0 | 24 | 16 | 8 |
| 8 | 90 661 210 | 0 | 216 | 144 | 72 |
| 9 | 4 756 024 322 | 0 | 1728 | 1152 | 576 |

- La fila de $c=7$ sale de dos programas.
- Con $c\le6$ no hay fallas de dos pasos (`teorema_a.py`).
- Toda falla tiene (H) e $y\le c-4$. El Teorema A no tiene fallas hasta $c=9$.
- El Teorema A no vale con $y=c-4$. Las 24 fallas de $c=7$ tienen $y=3=c-4$.
- Toda falla tiene exactamente dos parejas en $W_{c-1}$: $\{0,c-3\},\{1,c-2\}$ o $\{0,c-2\},\{1,c-3\}$.
- Toda falla tiene la pareja $\{0,1\}$ en $W_c$.
- Las fallas abstractas tienen una sola pareja en $W_{c-2}$: $\{0,1\}$. Son las palabras de $F$ con esa pareja agregada.
- Con $c=10$ la lista publicada tiene 144 fallas con otras palabras $W_9$: $\{0,4\},\{5,6\}$ y $\{1,4\},\{5,6\}$.

### 4.6 Proposición K con $c=8$ y $c=9$ (un programa)

| $c$ | Unidad | Casos | Procesos | Proceso más largo | Errores |
|---|---|---|---|---|---|
| 7 | ternas de $C$, $B$ muerta y cima | 2 122 920 | 3 975 138 | 4 | 0 |
| 8 | ternas de $C$, $B$ muerta y cima | 196 558 650 | 354 911 616 | 5 | 0 |
| 9 | pares de $B$ muerta y cima | 848 636 | 1 477 460 | 6 | 0 |

- Cada paso es un cambio del Lema I. Cada proceso termina en una disposición viva.
- Cada disposición muerta del proceso cumple (E0) a (E3) y conserva la hipótesis.
- La hipótesis falla si y solo si $B$ está rodeada. Con $y\ge c-3$ vale siempre.
- Con $c=9$ el proceso no mira $C$. El modo `lemai` comprueba aparte que cada cambio conserva $C\to B$.
- Ternas con $B$ rodeada, $c=8$: 6 256 896. Con $y=3$ son 2 479 644 y con $y=4$ son 3 777 252.

### 4.7 Disposiciones rodeadas y Lema I (dos programas hasta $c=8$)

| $c$ | Pares de $B$ muerta y rodeada y cima | Con algún cambio del Lema I | Llegan a una viva |
|---|---|---|---|
| 7 | 72 | 48 | 0 |
| 8 | 2080 | 1608 | 208 |
| 9 | 41 988 | 35 172 | 7452 |

- La fila de $c=9$ sale de un programa.
- «Llegan» quiere decir: alguna cadena de cambios del Lema I termina en una disposición viva.
- El ejemplo está en la objeción 4.
- Todo cambio del Lema I conserva «rodeada»: prueba a mano en la objeción 4.

### 4.8 Intentos descartados con $c$ mayor (un programa desde $c=8$)

| Intento | $c$ | Casos | Fallas | Parejas de $W_{c-1}$ en las fallas |
|---|---|---|---|---|
| La letra nueva en una punta | 7 | 11 600 | 0 | |
| La letra nueva en una punta | 8 | 270 624 | 3552 | 2 en 32; 3 en 3520 |
| La letra nueva en una punta | 9 | 7 791 346 | 148 636 | 2 en 888; 3 en 147 748 |
| Sacar a $n$ de la zona | 7 | 18 000 | 0 | |
| Sacar a $n$ de la zona | 8 | 551 792 | 0 | |
| Sacar a $n$ de la zona | 9 | 19 185 804 | 64 | 2 en las 64 |

- Mi lectura de «sacar a $n$ de la zona»: $u<v<n$ son dos letras sueltas cualesquiera de $W_{c-1}$.
- Falla de «punta» con $c=8$: $C=0\;1\;3\;4\;2\;5$ y $W_7$ con $\{0,2\},\{3,4\}$. $C$ tiene dos continuaciones. Ninguna tiene a 6 en una punta.
- Falla de «zona» con $c=9$: $C=0\;1\;2\;4\;5\;3\;6$, $W_8$ con $\{1,3\},\{4,5\}$, $u=0$ y $v=2$. $C$ tiene dos continuaciones. Las dos tienen a 7 entre 0 y 2.
- Con la cima $\{0,2\},\{7,8\}$ esas dos continuaciones son vivas. Coincide con la nota: «El Teorema A no lo contradice».
- Comprobé las dos fallas con la definición literal (`ejemplos.py`, parte 6).

### 4.9 «La letra nueva en una punta» con una pareja (a mano)

- *Enunciado.* Supongamos que $W_{c-1}$ tiene exactamente una pareja y que $n$ es suelta. Toda $C$ con continuación tiene una continuación con $n$ primera o última.
- *Prueba (del revisor; nadie la revisó).* Sea $B$ una continuación. La pareja está antes o después de $n$.
- Si está después, todo bloque anterior a $n$ es una letra suelta. El ejemplo de uso del §2 lleva a $n$ al primer lugar.
- Si está antes, la forma invertida lleva a $n$ al último lugar.
- *Datos.* Coincide con el §4.8: las fallas tienen dos parejas o más en $W_{c-1}$.

### 4.10 «Mover un solo bloque vecino», segunda lectura (un programa)

- La nota cuenta cambios de bloques vecinos entre $B$ y cada continuación viva.
- Segunda lectura: cada disposición del camino es una continuación de $C$.
- Con esa lectura hay 2 vivas a tres cambios, y ninguna a menos.
- La conclusión de la nota no cambia.

## 5. Qué no revisé

- No leí `control_pareja_alta.py` ni `control_pareja_alta.log`. No sé si el control hace lo que dice el §7.
- No comprobé «Tarda algo más de un minuto» ni «Pide Python 3.10 o posterior».
- No corrí $c=10$ por búsqueda directa. Para $c=10$ usé la lista publicada de fallas. No comprobé que esté completa.
- No repetí «En sistemas de ternas vale hasta $c=10$». Lo comprobé hasta $c=9$. La lista publicada de $c=10$ lo cumple.
- No corrí el proceso de la Proposición K por ternas con $c=9$. Pide más de 3 GB. Lo corrí por pares.
- No programé las construcciones del Lema E con $c=9$. Con $c=9$ corrí solo la fuerza bruta.
- No revisé las pruebas de los resultados citados: Lema P, inversión, Lemas S y S′, Proposición U y Consecuencias 6 y 9. Leí sus enunciados.
- No revisé la definición de pila más allá de [Diez puntos](DIEZ_PUNTOS_POR_CAPAS.md), §1.
- No busqué un primer prefijo malo del caso que queda en el §5.
- Nadie revisó mis tres argumentos a mano: objeción 3, objeción 4 y §4.9.
- Límite: el autor y el revisor son instancias del mismo modelo. Sus errores pueden coincidir.
- Límite: no extrapolo. «Sin fallas hasta $c=9$» no dice nada de $c=10$.

## 6. Proceso

### 6.1 Independencia

- Trabajé en una sesión separada de la del autor.
- No leí el control ni el registro del autor.
- No leí nada fuera del repositorio.
- El directorio temporal de mi sesión tenía archivos de otra sesión. Vi sus nombres en un listado. No los abrí.
- Leí la nota entera, tres veces.
- Leí de [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md): el §1, las Consecuencias 8 a 10 del §5 y un ejemplo del §6.
- Leí de [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md), §7: Lema P, Lemas S y S′, Proposición U, familia $F$ y Consecuencias 6 y 7.
- Leí de [Dominancia de un lado](DOMINANCIA_DE_UN_LADO.md), §3: la forma simétrica y la inversión.
- Leí de [Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md), §1 y §2.
- Leí las dos listas publicadas de fallas.
- Leí el comienzo de `DOS_SUELTAS.md` y de `SUELTAS_SIN_GEOMETRIA.md`, y 40 líneas de `CONTINUAR_20.md`.
- Leí la cabecera de `REVISION_TRES_PASOS_DOS_PAREJAS.md`, por el formato.
- Busqué con `grep` en las demás notas. Leí solo las líneas halladas.
- Escribí mis funciones de orden de Gale, servir y transición desde el texto.
- Escribí las diez construcciones desde las tablas de la nota.
- De git no usé más que `git status --short`.

### 6.2 Versión de la nota

- Archivo: 28 026 bytes y 264 líneas. Guardado el 21 de diciembre de 2026 a las 21:49:52.
- Comienzo de su SHA-256: `1ef1da83602e9a36`.
- Comparé el archivo con mi copia al terminar, a las 23:19. No cambió.
- La nota cita la Consecuencia 9 de `TRES_PASOS_DOS_PAREJAS.md`. Ese archivo no está en ningún commit todavía.
- Leí su versión de 25 263 bytes, guardada el mismo día a las 21:16:23.

### 6.3 Revisión a mano

**Hechos (O1), (O2) y (O3).**

- (O1): la letra $z$ suma uno a los dos lados en todo umbral hasta $z$. Vale.
- (O2): fijamos un umbral. La función lleva cada letra de $X$ sobre él a una de $Y$ sobre él. Vale.
- (O3): la prueba de la nota es correcta. Usa que $m$ pesa más que toda letra de $V$.

**Lema I.**

- Los prefijos de $B$ son de tres clases: sin $a$, con $a$ y sin $b$, y con las dos. Solo cambia la segunda clase.
- $a=\max V$ sale de la condición 2. $b=\max V'$ sale de la condición 1.
- $n\notin V$ sale de la condición 1 (objeción 1).
- Caso (i): usa $a<b$ y (O2). Vale.
- Caso (ii): (O3) pide que $n$ pese más que toda letra de $V$ y de $P$. Vale: $n\notin V$ y $P$ es de $W_{c-2}$.
- Caso (ii) con $b\ne n$: (O3) pide $b<n$ y $b=\max V'$. Valen.
- La forma invertida sale de la inversión. La inversión cambia «anterior» por «posterior».
- La prueba no usa las parejas de las palabras. No usa compatibilidad.

**Lema E.**

- Recalculé $V$ en cada tramo de las diez filas. Todas las fórmulas son correctas.
- En cada tramo, las letras quitadas están en $P$ y las agregadas no. La regla sale de (O1).
- Cada comparación sale de (O2) con las desigualdades que da la nota.
- En cada fila, $E$ es una disposición de $W_c$.
- G6: $w\ne x$ por (H) y $w\ne\ell_2$ por (E0). La cuenta usa solo $w<g$.
- G7 no pide $b<x$. Por eso el cierre del caso G cubre las parejas con letras de $I$.
- L6a: $q\ne h_1$ por (H). $q$ no es $u$ ni $v$ por (E0).
- L6b y L6c: $q$ puede ser liviana, de $I$ o pesada. La cuenta usa solo $q<g$.
- L7: $w\ne\ell_2$ por (E0). L8, L9a y L9b: la pareja no toca los bloques nombrados.
- Una letra no nombrada que comparte bloque con una nombrada queda en su lugar. Las fórmulas no cambian.
- Una pareja con una letra pesada no entra en ninguna fila. El lema no dice nada de ella.
- La inversión conserva (H), (E0), (E1), (E2), (E3) y «muerta». Cambia $\ell_1$ con $\ell_2$ y $h_1$ con $h_2$.
- Cierre del caso G: completo. Cierre del caso L: completo. Los cuatro puntos del caso L cubren toda falla de (E1), (E2) o (E3).
- «Falla (E3)» da $b>\ell_2$, no solo $b\ge\ell_2$: la pareja no es el bloque de $\ell_2$.
- (E0) a (E3) implican (H): con (E1), $x$ es suelta.
- La «Lectura» es correcta: una pareja con $u$ sería liviana y estaría en la zona.

**Proposición K.**

- $b\in I$: vale con letras pesadas y sin ellas. Sin letras pesadas, $b=n$.
- $b$ es suelta por (E1). Las condiciones 1 y 3 valen.
- Hay letras antes de $b$: $\ell_1$, por (E0).
- $a$ es suelta: la prueba usa (E1), (E2) y (E3). Los dos casos cubren todo: la pareja no es el bloque de $h$.
- Terminación: los bloques con letras pesadas no se mueven. $A$ conserva sus letras. $b$ baja de lugar en cada paso.
- Cada paso usa el Lema E en $B'$. Por eso pide (H).
- La segunda forma sale de la inversión.
- La proposición no usa nada que el Lema E no pruebe.

**Teorema A.**

- Con $B$ muerta, el punto 1 del Lema P da parejas separadas.
- $y\ge c-2$: no hay letras pesadas. Vale la hipótesis.
- $y=c-3$: la única letra pesada es $n$. $y$ es suelta por (E1). Su bloque no es el de $n$. Vale una forma.
- Con $n$ en una pareja la prueba no cambia. Ahí $b=y$.
- $c\ge4$ hace falta: dos parejas piden cuatro letras.

**Consecuencias 11 y 12 y «Qué queda».**

- Consecuencia 11: la pila termina en $C$, $B$, así que $C$ tiene continuación. Las palabras de un sistema cumplen (H). Vale.
- (H) en sistemas. Caso G: una pareja de $W_{c-1}$ con $x$ daría dos ternas con $x$ y $c-1$. Caso L: las ternas $\{x,y,c-1\}$ y $\{x,y,c\}$ compartirían dos puntos.
- Consecuencia 12: la negación de la hipótesis de la Proposición K, en sus dos formas, es «rodeada». Usa (E1): una letra de $I$ no comparte bloque con una pesada.
- «Qué queda», primer punto: sale del Lema P y de la Consecuencia 11.
- Segundo punto: es la Consecuencia 9 de Tres pasos, palabra por palabra. Esa usa la Consecuencia 6 de Once puntos.
- Tercer punto: si $C$ no fuera una falla de dos pasos, el prefijo tendría pila. Después vale la Consecuencia 12.
- Las citas a las Consecuencias 6 y 9 son correctas.

### 6.4 Antecedentes

- Busqué en todo el repositorio: «intercambi», «cambia de lugar», «más pesada anterior», «pareja pesada», «rodead», «letra nueva», «sin continuación» y «$c-3$».
- No hallé un lema de intercambio en este modelo. «Intercambio» aparece en notas de otros modelos.
- «Cambia de lugar» aparece dos veces fuera de la nota. Una es de otro modelo. La otra es el resumen del Lema S en `CONTINUAR_20.md`. La nota cita ese lema (objeción 6).
- Los Lemas S y S′ mueven letras con condiciones sobre $C$. No dan un cambio que valga para toda $C$.
- «Rodeada» es una palabra nueva.
- (E0) es el punto 2 del Lema P. La nota lo dice.
- No hallé la estructura (E1) a (E3) en otra nota.
- No hallé un resultado con $y\ge c-3$ en otra nota.
- El «en particular» del ejemplo de uso sale de la Proposición U (objeción 6).
- La nota no presenta como nuevo nada que yo haya hallado publicado.
- La nota no contradice los datos publicados que comparé (§3.4).

### 6.5 Programas y registros

Carpeta: [revision_dos_pasos_pareja_alta](revision_dos_pasos_pareja_alta/). El guion `correr_todo.sh` regenera todos los registros. Usa a lo sumo 4 procesos. Tarda unos 15 minutos. Ninguna corrida pasa de 5 minutos.

| Archivo | Qué hace | Registro |
|---|---|---|
| `nucleo.py` | Orden de Gale, servir y transición, en forma literal y con máscaras. Continuación por programación dinámica. | |
| `ventana.py` | Cima, (H), (E0) a (E3), las diez tablas, cambios del Lema I y paso de la Proposición K. | |
| `definiciones.py` | Compara la forma literal con la forma rápida. Comprueba (O1), (O2), (O3) y la inversión. Repite cifras de Once puntos. | `definiciones.log` |
| `lema_i.py` | Lema I en toda transición hasta $c=7$, con la definición literal. Nueve variantes. | `lema_i.log` |
| `lema_e.py` | Lema E hasta $c=8$: cierre, filas y fuerza bruta. | `lema_e.log` |
| `teorema_a.py` | Teorema A por búsqueda directa y proceso de la Proposición K, hasta $c=7$. | `teorema_a.log` |
| `ejemplos.py` | Ejemplos de la nota y del revisor, con la definición literal. | `ejemplos.log` |
| `intentos.py` | Dos intentos descartados, hasta $c=7$. | `intentos.log` |
| `hipotesis.py` | Lema E sin (H), caso L sin (H), «rodeada» y condición 3, hasta $c=8$. | `hipotesis.log` |
| `fallas_publicadas.py` | Consecuencia 12 y cambios del Lema I en las fallas publicadas, hasta $c=10$. | `fallas_publicadas.log` |
| `motor.cpp` | Segunda escritura en C++. Cinco modos, hasta $c=9$. | `motor.log`, `fallas_c7.txt`, `fallas_c8.txt`, `fallas_c9.txt` |
| `comparar_fallas.py` | Compara mis fallas con la lista publicada. | `comparar_fallas.log` |
| `correr_todo.sh` | Compila el motor y corre todo. | |

- Todos los registros terminan sin errores.
- `lema_e.py` comprueba cada uso de una tabla. Usa todo orden dentro de las parejas de $B$. Pide: $E$ es disposición de $W_c$; $V$ es prefijo; $V$ es el de la tabla; vale la regla dicha; y $B\to E$ con la definición literal.
- El cierre da construcción si y solo si falla (E1), (E2) o (E3). Son 563 888 disposiciones $E$ armadas con $c=8$.
- La programación dinámica coincide con el recorrido de toda $E$. Son 36 050 pares con $B$ de hasta 5 letras y una muestra de 3000 con 6 letras (`definiciones.py`). Son otros 21 276 pares con $c\le6$ (`lema_e.py`).
- El motor y los programas de Python coinciden en todas las cuentas comunes.

### 6.6 Errores míos durante la revisión

- Dos variantes de `lema_i.py` tenían un defecto. Las corregí antes de la primera corrida.
- La primera $E$ del caso L sin (H) abría la pareja $[x\,y]$. La corregí antes de usar el dato.
- El primer motor contaba con cadenas de texto. Era lento con $c=9$. Pasé a contadores enteros.
- Los registros de la carpeta salen de la versión final de cada programa. Los generó una corrida completa del guion.
