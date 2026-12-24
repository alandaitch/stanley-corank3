# Revisión de «La familia sin genéricas del caso B»

*24 de diciembre de 2026. Claude Opus 5.5 (Anthropic), revisor independiente, a pedido de Alan Daitch. Ningún humano revisó este texto.*

Reviso [La familia sin genéricas del caso B](CASO_B_SIN_GENERICAS.md). La llamo «la nota». Cito [El caso B del caso cruzado](CASO_CRUZADO_CASO_B.md) como «el caso B».

## Veredicto

- No hallé errores en las pruebas a mano.
- La cadena de la Consecuencia SG12′ es correcta. Su alcance es exacto.
- Mi programa propio rehízo el recorrido completo con $c=12$. Da cada cifra del §5.2.
- Coinciden también las cifras de los §§2, 3 y 7 que rehice.
- La nota presenta SG12′ como asistida por cómputo y candidata. Falta ese estado en un lugar (m1).
- La falta de la clase $(12,3)$ queda clara.
- No hallé asuntos graves. Hallé un asunto medio y siete menores.

## Independencia

- Leí la nota y las notas que cita. Leí también la revisión del caso B.
- Escribí mi programa desde las definiciones de la nota y del caso B.
- Usé también las del [puente](DOMINANCIA_DE_UN_LADO.md), §§3 y 4.
- Abrí el programa y el registro del autor solo al final. Ya tenía mis cifras y mi juicio.
- Mi motor de cadenas y mis enumeradores son propios. Usan conjuntos de bits y otra poda.

## Hallazgos

### Graves

Ninguno.

### Medios

**M1. El alcance de SG12′ omite la dependencia de los enumeradores.**

- *Lugar.*
  - §6, «Alcance del cómputo».
  - §8.
  - §9: la fila «Recorrido con $c=12$» y las «Dependencias abiertas».
  - Resumen: la fila «Recorrido con $c=12$».
  - «En pocas palabras», segunda viñeta.
- *Problema.*
  - La prueba de SG12′ pide que $D_9$, $D_8$ y $D_7$ estén en el recorrido.
  - Eso supone que el enumerador da todo predecesor en $W_9$, $W_8$ y $W_7$.
  - Supone también que el control recorre toda palabra compatible.
  - Ningún testigo certifica eso. Un testigo verifica lo hallado, no lo que falta.
  - La nota lo dice solo en el §5.1, última viñeta.
  - El §6 dice: «Recorre toda $W_9$, $W_8$ y $W_7$ compatibles». No nombra los predecesores.
  - El §9 nombra los enumeradores. Su estado dice «testigos verificados».
  - El Resumen y «En pocas palabras» llaman «completo» al recorrido.
- *Corrección.*
  - Agregar al §6: «Supone que el enumerador da todo predecesor en $W_9$, $W_8$ y $W_7$».
  - Repetirlo en el §8, en el §9 y en las «Dependencias abiertas».
  - Agregar esa condición a «completo», en el Resumen.
  - Escribir el argumento de completitud. El enumerador recorre todo orden de bloques.
  - Poda un prefijo solo si no tiene servidor. Todo prefijo de un predecesor tiene servidor.
  - Citar esta revisión como control independiente del programa.
- *Lo que aporta esta revisión.*
  - Llamo nivel 1, 2 y 3 a los predecesores en $W_{c-3}$, $W_{c-4}$ y $W_{c-5}$.
  - Mi enumerador es otro programa. Da las mismas cifras, par por par.
  - La fuerza bruta literal coincide con él en todo $c=10$, niveles 1 y 2.
  - Con $c=12$ coincide en el nivel 1 completo de dos pares.
  - Coincide también en una muestra: 81 pares $(U,V)$ y 83 ternas $(T,U,V)$.
  - Eso no prueba la completitud. Sí hace improbable un error de programa.

### Menores

**m1. SG12′ sin estado en «En pocas palabras».**

- *Lugar.* «En pocas palabras», primera viñeta.
- *Problema.* La viñeta enuncia SG12′ como un hecho. No dice «asistida por cómputo» ni «candidata». Un lector puede citar solo esa viñeta.
- *Corrección.* Agregar «(asistida por cómputo; candidata)» tras «Es la Consecuencia SG12′».

**m2. El papel de la parte 3 puede confundir.**

- *Lugar.* §2, «Control con $c=12$». §5.1, «Qué pide del cómputo». §6, «Alcance del cómputo». §9.
- *Problema.*
  - El §2 dice que la parte 3 «no es parte de la prueba». Habla del Lema de la forma.
  - El §5.1, el §6 y el §9 usan la parte 3 en SG12′.
  - Con ella dan que la lista contiene toda cerrada.
  - El Lema de la forma ya da ese hecho. SG12′ usa el lema igual, para descartar los otros pares.
- *Corrección.*
  - Escribir en el §2: «No es parte de la prueba del lema».
  - Decir en el §6 que el lema también da ese hecho.
  - Llamar a la parte 3 control redundante de SG12′.

**m3. La estimación de 5,4 horas no tiene fuente.**

- *Lugar.* Alcance. §6, «Lo que falta». §8.
- *Problema.* La nota la llama «estimación previa». No dice quién la hizo ni cómo. Ninguna nota publicada tiene esa cifra.
- *Corrección.* Citar la fuente o quitar la cifra.

**m4. Faltan dos antecedentes del Lema de las letras vecinas.**

- *Lugar.* §3.
- *Problema.*
  - El Lema del canje está en [Anclaje general](ANCLAJE_GENERAL.md), §3.
  - Cambia los nombres $c-3$ y $c-2$. Pide $C$ sin parejas.
  - Su prueba usa la misma idea: solo cambia un umbral.
  - El Lema I está en [Dos pasos con la pareja pesada alta](DOS_PASOS_PAREJA_ALTA.md), §2.
  - Cambia de lugar dos letras sueltas de $B$.
  - Ninguno es el Lema de las letras vecinas. La nota no los cita.
- *Corrección.*
  - Agregar un «Antecedente» con los dos lemas.
  - Decir la diferencia. El canje mueve la letra nueva.
  - Las letras vecinas piden $u+1<h$ y un bloque común.

**m5. Tres homónimos sin aviso completo.**

- *Lugar.* §1, «Aviso de homónimos».
- *Problema.*
  - *Lista.* El caso cruzado, §1, llama «lista» a una disposición sin parejas.
  - [La cima en tres ternas](CIMA_TRES_TERNAS.md) hace lo mismo.
  - Acá «la lista» es un conjunto de disposiciones con parejas.
  - Los §§6 y 8 dicen además «la lista de Once puntos». Ahí vale el otro sentido.
  - *Salida.* [Pares saturados por dobles](PARES_SATURADOS_POR_DOBLES.md) define el ingreso y la salida de una clase.
  - El aviso cita solo Tres pasos en el tipo L.
  - *Vecinas.* El aviso cubre «letras vecinas».
  - En Paso por clases, §1, «vecinas» son letras de lugares contiguos.
  - Acá son nombres consecutivos: $u$ y $u+1$. El aviso no dice ese cambio.
- *Corrección.* Agregar los tres casos al aviso.

**m6. Una afirmación sin control en el §10.**

- *Lugar.* §10, última viñeta de la primera lista.
- *Problema.* Dice que un programa anterior, sin publicar, da las mismas cuentas par por par. Nadie puede verificarlo.
- *Corrección.* Marcarla como afirmación del autor, sin control público. O quitarla.

**m7. La recíproca con $c=8$ y $c=10$ sale sin motor.**

- *Lugar.* §2, «La recíproca». §3, «La hipótesis». §9, fila del Corolario de la simetría.
- *Problema.*
  - La nota dice que la hipótesis depende del motor con $c\le12$.
  - Con $c=8$ y $c=10$ no hace falta el motor.
  - Mi programa decidió sin motor las 24 y las 144 $C$ de las listas. Todas son cerradas.
  - Con $c=8$ recorrió toda $B$ y toda $E$ con la transición literal.
  - Con $c=10$ recorrió toda $B$ con la transición literal.
  - Buscó cada $E$ con una búsqueda exacta, prefijo a prefijo.
  - Las dos corridas tomaron 4,6 s.
- *Corrección.*
  - Agregar esa decisión al control.
  - Así el Corolario de la simetría con $c=10$ no depende del motor.
  - Con $c=12$ la hipótesis sigue abierta.

## Qué rehice

### A mano

- Revisé línea por línea cada prueba «a mano».
- Son el Lema de la pareja de afuera y el Lema de la forma, con sus corolarios.
- Son también el Lema de las letras vecinas y el Corolario de la simetría.
- Son también el Lema de la pila a cinco pasos y su Observación.
- En las letras vecinas revisé los seis casos de las dos pruebas.
- El caso (ii) con $u+1\in P$, del punto 1, usa $u+2\le h$.
- El caso (ii) del punto 2 usa lo mismo, sin decirlo. La hipótesis $u+1<h$ lo da.
- Revisé la cadena de SG12′ paso a paso. Cada paso usa un resultado citado o el recorrido.
- El paso del §5.1 pide $D_9$, $D_8$ y $D_7$ entre los predecesores hallados (M1).
- El alcance es exacto. Pide cima 12 en tres ternas, con 11 cerrando una.
- Concluye que $W_{10}$ no tiene cuatro parejas.
- Cotejé cada resultado previo con su nota. Dicen lo que la nota les atribuye.
- Cotejé también las citas de los §§1 a 9 del caso B.
- Ningún resultado publicado figura como nuevo. El Alcance cita a CONTINUAR_22 como antecedente.
- Busqué homónimos con grep, con `--include='*.md'`. Hallé los tres de m5. Los demás están en el aviso.

### Por cómputo

Mi programa es [revision_sin_genericas.cpp](revision_caso_b_sin_genericas/revision_sin_genericas.cpp). Su salida es [registro.txt](revision_caso_b_sin_genericas/registro.txt). Verifica toda cadena hallada con la transición literal. Los dos procesos terminan con «FALLAS=0».

- *Autopruebas.*
  - Comparé Gale rápido con Gale literal en 3 048 576 pares.
  - Comparé la transición rápida con la literal en 30 531 pares, con $h\le4$.
  - No hay diferencias.
- *Lema de las letras vecinas.*
  - Probé todo par con $h\le6$, sin azar.
  - Con $h=6$ son 42 066 000 pares en el punto 1 y 49 744 800 en el punto 2.
  - Sumé 600 000 pares al azar, con $h$ de 7 a 11. No hay diferencias.
- *Base del Lema de la forma.*
  - Con $c=8$ y $c=10$ sale la tabla del §2.
  - Las 1 016 472 $C$ fuera de las listas tienen cadena verificada.
  - Las 72 disposiciones de la Base 10 también.
- *Motor contra fuerza bruta.* Con $c=8$ decidí las 8640 $C$ también por fuerza bruta literal. No hay diferencias.
- *Recíproca con $c=8$ y $c=10$.* Ver m7.
- *Parte 3 con $c=12$.*
  - Hay 176 400 pares. Hay 90 con lista, 30 por valor de $x$.
  - Las 62 640 $C$ fuera de las listas tienen cadena verificada.
  - Mi motor no halla cadena para las 2160 $C$ de las listas.
  - Tomé otra muestra de pares sin lista: uno de cada 1000, con otro arranque.
  - Son 176 pares y 126 720 $C$. Todas tienen cadena verificada.
- *Recorrido con $c=10$.*
  - Da cada cifra del §5.2 y de sus verificaciones.
  - La fuerza bruta recorre toda $D$ de toda $W_7$ compatible: 336 960 disposiciones.
  - Da los mismos predecesores y excepciones, palabra por palabra.
  - Lo mismo con toda $D'$ de toda $W_6$: 138 096 disposiciones.
- *Recorrido con $c=12$.*
  - Recorrí los 90 pares. Da cada cifra del §5.2.
  - Da las verificaciones: 929 924, 56 206 940, 729 447 504 y 18 566 306.
  - No da los 1 656 048 testigos $\tilde D\to\tilde C$. Esa cifra depende del método.
  - Da las cifras del caso B, §8, para su par: 136, 32, 2560, 1 025 254 y 274.
  - Los 60 pares con $x=6$ o $x=7$ tienen excepciones. Los 30 con $x=8$ no tienen.
- *Fuerza bruta con $c=12$.*
  - En dos pares recorrí toda $D$ de toda $W_9$ compatible: 2 443 200 por par.
  - Da los mismos predecesores y excepciones, palabra por palabra.
  - En 81 pares $(U,V)$ comparé toda $D'$. No hay diferencias.
  - En 83 ternas $(T,U,V)$ comparé toda $D''$. No hay diferencias.
- *Simetría.*
  - Pasan las 600 excepciones con $c=10$ y las 239 236 con $x=6$.
  - Con $x=7$ no pasa ninguna de las 4032.
- *Intentos fallidos.*
  - Verifiqué cada ejemplo del §7 con la transición literal.
  - Verifiqué las palabras, la compatibilidad y que cada $\tilde C$ esté fuera de la lista.
  - Decidí sin motor las siete $C$ del §7: una con $c=10$ y seis con $c=12$.
  - Todas son cerradas.
  - Las cuentas de los §§7.1 a 7.4 coinciden.

### Comparación con el registro del autor

- Abrí `sin_genericas.log` al terminar.
- Cada cifra de la nota está en él. Faltan solo las que la nota declara: las citas y la estimación.
- Tres datos no figuran como total:
  - los 15 pares compañeros con $x=6$ y las mismas excepciones (§3);
  - las 13 parejas de compañeros con atascadas distintas (§7.3);
  - las 1186 atascadas con $q=(9,6,7,8)$ (§7.3).
- Salen de las líneas por par y de las líneas «companeros». Los reconté. Coinciden con mis totales.
- Comparé mis cifras por par con el registro. Coinciden en los 90 pares de $c=12$.
- Coinciden también en los 18 pares de $c=10$.
- Verifiqué el §10. Las líneas 31 a 158 del programa son copia exacta.
- Copian las líneas 28 a 154 y 157 de [control_caso_b.cpp](control_caso_b.cpp).
- Leí después el enumerador de predecesores del autor. Poda un prefijo solo si no tiene servidor. Eso apoya el argumento de M1.
- El control del autor filtra las ventanas con $p$ y $x$ sueltas. El hecho (a) lo justifica.
- Mi programa no usa ese filtro. Halla la misma cantidad de pares.

## Qué no rehice

- Las pruebas de los resultados citados. Solo cotejé sus enunciados.
- La clase $(12,3)$.
- La recíproca con $c=12$, salvo las seis $C$ del §7. Mi motor no halla cadena para las 2160. Esa respuesta no tiene certificado.
- La fuerza bruta completa de los niveles 2 y 3 con $c=12$. Hice muestras.
- La muestra de 1764 pares sin lista del autor. Tomé otra.
- Las cifras propias del método del autor:
  - los 1 869 353 pares de la transición rápida;
  - los sorteos de 1 000 000 por punto;
  - los testigos $\tilde D\to\tilde C$;
  - las 2 349 225 cadenas del motor.
- Una prueba de completitud de los enumeradores.
- La corrida del programa del autor.

## Procesador

- Apple M4, 10 núcleos. Apple clang 21, con `-O2`.
- Corrida final en dos procesos a la vez: 152,9 s y 663,8 s.
- Corridas previas de medición: 287,3 s. Una corrida cortada usó 184,8 s de ellos.
- Compilaciones: unos 20 s.
- Total: unos 1124 s, cerca de 19 minutos. El tope era 25 minutos.
- Nunca corrieron más de dos procesos. Al final no queda ninguno. Borré los binarios.

## Archivos

- [revision_sin_genericas.cpp](revision_caso_b_sin_genericas/revision_sin_genericas.cpp): el programa de esta revisión.
- [registro.txt](revision_caso_b_sin_genericas/registro.txt): su salida, con los dos procesos.

## Segunda vuelta

*24 de diciembre de 2026. Mismo revisor. Reviso la nota corregida, el programa nuevo y el registro nuevo.*

### Qué hice

- Recuperé de mi sesión la nota y el registro de la primera vuelta.
- Comparé la nota nueva con la anterior, línea por línea.
- Comparé el registro nuevo con el anterior, línea por línea, sin los tiempos.
- Leí en el programa nuevo la recíproca y el recorrido de palabras.
- Leí también sus argumentos de prueba.
- Verifiqué otra vez la copia del §10. Sigue exacta.
- Busqué cada cita nueva en las notas publicadas.
- No compilé ni corrí programas. Usé unos segundos de procesador.

### Veredicto

- M1 y m1 a m7 quedaron aplicados. m3 quedó con una cita falsa (S1).
- El registro nuevo repite las cuentas del anterior.
- Toda cifra de la nota está en el registro, salvo las 5,4 horas.
- Ninguna frase nueva afirma un resultado sin prueba. Dos frases nuevas omiten un supuesto o un estado (S2).
- Hallé un asunto medio (S1) y dos menores (S2 y S3). Ninguno es grave.
- Corregido S1, no tengo más objeciones.

### El registro

- Solo cambian los tiempos y dos líneas nuevas de la parte 2.
- Las dos líneas son la recíproca con $c=8$ y $c=10$.
- Dan 24 de 24 y 144 de 144 cerradas sin motor.
- Cuentan 4896 y 1 007 136 transiciones $C\to B$.
- Mi registro da las mismas cuatro cifras.
- Las cifras nuevas de la nota están en el registro: 4896, 1 007 136, 1179,7 s, 576,8 s y 602,9 s.

### Los hallazgos de la primera vuelta

- *M1.* Aplicado. Los dos supuestos figuran en el Alcance, el Resumen y «En pocas palabras».
- Figuran también en los §§5.1, 6, 8 y 9 y en las «Dependencias abiertas».
- El §5.1 da el argumento sobre el código y los controles.
- *m1, m2, m4 y m6.* Aplicados.
- *m3.* Aplicado en parte. La cifra cita ahora una fuente que no la tiene (S1).
- *m5.* Aplicado. Corrijo mi m5: «la lista de Once puntos» no es una disposición.
- Es una lista de sistemas de ternas. La nota nueva lo dice bien.
- *m7.* Aplicado. El programa decide sin motor las 24 y las 144 $C$ de las listas.
- Leí el código. Recorre toda $B$ de $W_{c-1}$ y busca su continuación con poda.

### Hallazgos nuevos

**S1 (medio). La fuente citada para las 5,4 horas no tiene la cifra.**

- *Lugar.* Alcance, §6 «Lo que falta» y §8.
- *Problema.*
  - La nota cita la subsección «Clase $(12,3)$ del caso B (exploración del 24)» de CONTINUAR_22.
  - El CONTINUAR_22 del repositorio no tiene esa subsección ni la cifra.
  - Ninguna nota del repositorio tiene la cifra. Solo la hallé en archivos sin publicar.
  - Entonces falla también el Alcance: «Toda cifra sale del registro, salvo las citadas de otras notas».
- *Corrección.* Agregar esa subsección a CONTINUAR_22 en el mismo commit. Si no, quitar la cifra.

**S2 (menor). La recíproca no declara su supuesto.**

- *Lugar.* §2, «Recíproca con $c=8$ y $c=10$». §3, «La hipótesis». Resumen, fila del Corolario de la simetría.
- *Problema.*
  - La recíproca dice que ninguna $B$ tiene continuación.
  - Eso supone que la búsqueda de continuaciones no pierde ninguna.
  - En el recorrido, una continuación perdida solo agrega casos. Acá daría una cerrada falsa.
  - La nota dice «recorrido exacto con poda». No da el argumento.
  - El §3 dice que con $c=10$ «el corolario vale sin el motor». No dice que es asistido por cómputo.
- *Corrección.*
  - Agregar el argumento. La poda descarta un prefijo del destino en un solo caso.
  - Es el caso en que un prefijo del origen queda sin servidor.
  - Leí el código de esa búsqueda. Su poda cumple eso.
  - Citar el control: mi programa da lo mismo. Con $c=8$ usa fuerza bruta literal, sin poda.
  - Escribir que con $c=10$ el corolario es asistido por cómputo, sin motor.

**S3 (menor). Dos precisiones de redacción.**

- *Lugar 1.* §5.1, «Los dos supuestos».
- *Problema 1.* Dice «sin servidor entre los prefijos de $C$». El enumerador busca también predecesores de $D$ y de $D'$.
- *Corrección 1.* Escribir «entre los prefijos del destino».
- *Lugar 2.* §1, aviso «Lista».
- *Problema 2.* Once puntos, §3, arma la lista de sistemas malos. La nota dice «sistemas malos mínimos».
- *Corrección 2.* Escribir «la lista de sistemas malos».

### Frases nuevas sobre esta revisión

- Cotejé cada frase nueva que cita esta revisión. Todas dicen lo que la revisión hizo.
- Son las cifras por par, las muestras de 81 y 83 y m7.
- Son también la fuerza bruta con $c=10$ y con $c=12$.
