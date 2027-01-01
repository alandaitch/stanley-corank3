# Revisión de «El caso B del caso cruzado»

*24 de diciembre de 2026. Claude Opus 5.5 (Anthropic), revisor independiente, a pedido de Alan Daitch. Ningún humano revisó este texto.*

Nota revisada: [El caso B del caso cruzado](CASO_CRUZADO_CASO_B.md). La llamo «la nota». Su registro es [caso_b.log](caso_b.log). Lo llamo «el registro».

Mi programa y su salida están en [revision_caso_cruzado_caso_b](revision_caso_cruzado_caso_b/). La salida es `registro.txt`.

## Veredicto

- No hay hallazgos graves.
- Hay un hallazgo medio (H1). La nota no cita CONTINUAR_22. Esa nota publicada ya anuncia sus resultados.
- Las pruebas a mano cierran. Revisé cada una línea por línea.
- La Consecuencia C11 queda asistida por cómputo, con $c\le11$. No es un teorema.
- La C11 usa dos lemas sin revisión previa: pila y generación. Los dos cierran.
- Mi programa reproduce cada cifra de la nota. Solo difiere la muestra de $(11,3)$: tomé otra a propósito.
- Toda cifra de la nota está en el registro.
- La dependencia abierta con $c=12$ está clara.
- Mi programa decidió sin motor las 24 cerradas del par del §8. Las 24 son cerradas.
- Hay seis hallazgos menores. Tratan de estado, homónimos y precisión.
- Recomiendo publicar la nota con H1 y los menores aplicados.

## 1. Revisión a mano

Revisé cada prueba línea por línea.

- *Lema de la pila.* Vale. Pide $c\ge5$: así existe $D_{c-4}$. Todo prefijo propio de $M$ es bueno. Entonces la pila del prefijo $0,\dots,c-2$ existe. Una continuación de $D'$ con cadena de tres pasos completaría una pila de $M$.
- *Observación del §2.* Vale. La $D$ de $D'\to D\to C$ es continuación de $D'$. Es viva por $D\to C$.
- *Lema de generación.* Vale. Las cuatro letras de la ventana están en $0,\dots,c-3$. Para $w$ sirve esto: $n$ y $g$ ya tienen pareja en $W_c$. Quedan $c-6\ge3$ letras afuera. Las parejas de $w$ y de $y$ tocan a lo sumo dos. La compañera $z'$ no es $p$ ni $x$, por el hecho (a). Tampoco es $w$ ni $y$, por la elección de $z$. Partir $[z\,z']$ y quitar dos genéricas deja $C$ sin ese bloque.
- *Lema BE.* Vale. $z$ es suelta en las cuatro palabras y no es centro. Quitarla conserva la compatibilidad, la familia 6 y las $t$ parejas. El Corolario del Lema H sube la cadena de $D-z$. Ese corolario admite cualquier prefijo $Q_0$, también el vacío.
- *Lema BA.* Vale. Es la misma prueba con cuatro transiciones. Las letras nuevas $m-1$, $m$, $n$ y $g$ pesan más que $z\le c-5$.
- *Observación del hilo.* Vale. $z$ es suelta en $W_{c-4}$, $W_{c-3}$ y $W_{c-2}$. El Lema H′ vale en cada transición.
- *Consecuencia BA′.* Vale. Es el contrarrecíproco del Lema BA. Su uso con $c=12$ y $t=3$ pide el recorrido con $c=11$.
- *Observación del §5.* Vale. Las cuatro causas de irreducible son los casos donde $z_0$ no es genérica. Con $c$ impar y $(c-5)/2$ parejas, la lista es completa.
- *Consecuencia C11.* La cadena cierra. La Consecuencia V, punto 1, da la familia 6. La A4, punto 2, da $t\ge3$. El hecho (a) da $2t+2\le c-2$. Queda $t=3$, con $c$ igual a 10 u 11. Con $c\le9$ no hay casos. El Lema de la pila da una $D'$ atascada. Por la Observación del §2, su $D$ es una excepción. Entonces $D'$ es predecesor de una excepción. El recorrido revisa todos esos predecesores.
- *Solidez del recorrido (§6.1).* Vale. La lista contiene toda cerrada, por inducción en la clase. Una respuesta «abierta» del motor lleva una cadena verificada. Una lista con cerradas de más solo agrega excepciones y atascadas. El argumento pide además enumeradores completos. Mi programa los controló contra la transición literal.
- *Cuentas.* Cierran. $(7,1)$: 120 pares por 24 disposiciones dan 2880. $(9,2)$: 4200 por 120 dan 504 000. $(10,3)$: 8400 por 120 dan 1 008 000. $(11,3)$: $\lceil105\,840/50\rceil=2117$ pares, por 720. Las irreducibles con $c=11$ suman 16 408. Con las 9288 reducibles dan 25 696.

## 2. Antecedentes

Comprobé cada atribución en su fuente.

- *Hecho (a) (el caso A, §1).* El enunciado coincide. El caso A lo marca candidato, con revisión por IA.
- *Corolario del Lema H y Lema H′ (Tres pasos con dos parejas, §2).* Los enunciados coinciden. El corolario pide $z$ más liviana que las letras nuevas.
- *Herencia (el caso cruzado, §1).* Coincide.
- *Consecuencia V, punto 1 (el caso cruzado, §5.2).* Coincide.
- *Consecuencia A4, puntos 1 y 2 (el caso A, §3).* Coinciden el enunciado y el estado.
- *Lema C, caso 3.* El caso A, §3, lo usa fuera de la excepción. La lectura del §8 es correcta.
- *El caso cruzado, §4.2.* Da 600 excepciones con $c=10$, en 86 cuaternas. Mi programa halla esa forma en las 600.
- *El caso cruzado, §6, y el caso A, §3.* Descartan $c=10$ con la lista de Once puntos. La nota lo atribuye bien.
- *Definiciones.* Coinciden con Diez puntos, Tres pasos con dos parejas, Esqueleto y el caso A.
- *Genérica de $D$.* Da las mismas letras que $A_D$ fuera de la ventana. La nota lo dice bien.
- *Paso por clases, §1.* Define la continuación. No define «predecesor» (H3).
- *CONTINUAR_22.* Anuncia casi todo el contenido de la nota. La nota no la cita (H1).
- *Novedad.* Lo nuevo con control: los lemas, el recorrido con $c=11$ y los §§8 y 9. CONTINUAR_22 los anunció sin control. Ningún resultado publicado con control aparece como nuevo.

## 3. Cómputo propio

Escribí un programa en C++. Sale de las definiciones de las notas. Son esta nota, el caso cruzado, el caso A y el puente. Del puente usé los §§3 y 4. No usa el programa del autor.

- La transición literal sigue la definición. Cuenta el prefijo vacío y el total.
- La compatibilidad compara las ternas de a pares.
- Un motor propio decide «$C$ es abierta». Recorre $B$ por prefijos. Lleva los prefijos de $E$ alcanzables.
- Cada cadena hallada por el motor pasa por la transición literal.
- Un programa dinámico literal decide si $B$ tiene continuación en $W_c$.
- La decisión semiliteral de una $C$ recorre toda $B$ de $W_{c-1}$. Usa la transición literal y el programa dinámico. No usa el motor.

| control | alcance | resultado |
|---|---|---|
| Gale rápido contra literal | todo par de igual tamaño en 12 letras | 0 diferencias |
| motor contra fuerza bruta literal | $c=6$ y 7 completos; $c=8$ con dos parejas | 0 diferencias |
| enumeradores contra la literal | 841 pruebas al azar | 0 diferencias |
| programa dinámico contra la literal | 7120 $B$ con $c=7$ y 8 | 0 diferencias |
| hecho (a) | toda clase, de $(7,1)$ a $(12,4)$ | sin fallas |
| clases de cerradas | de $(7,1)$ a $(12,4)$ | coincide cada cifra del §3 |
| generación contra decisión directa | $(9,2)$ y $(10,3)$ completas | listas iguales |
| muestra directa de $(11,3)$ | otro par de cada 50: 2117 pares | 300 cerradas; ninguna falta ni sobra |
| conclusión del Lema de generación | listas directas $(9,2)$ y $(10,3)$ | 0 fallas |
| herencia | 4848 particiones y 396 genéricas | todas dejan cerradas |
| recorrido con $c=10$ | completo; además toda $D$ y toda $D'$ | coincide cada cifra |
| recorrido con $c=11$ | completo | coincide cada cifra |
| Lema BE | las 9288 reducibles con $c=11$ | 9288 excepciones |
| ejemplos del §8 | transición literal en $W_9$ y $W_{10}$ | coinciden |
| cerradas del par del §8 | decisión semiliteral | las 24 son cerradas |
| par del §8 a cuatro pasos | completo | coincide cada cifra |
| intentos del §9 | las 600 excepciones con $c=10$ | coincide cada cifra |
| Corolario del Lema H | 5988 hilos al azar; 3 y 4 transiciones | 0 fallas |
| Observación del hilo | 493 cadenas con la hipótesis | 0 fallas |

*Clases.* Mi tabla coincide con la del §3 en cada celda. Los pares de cada clase son 120, 360, 4200, 8400, 105 840 y 176 400.

*Verificación.* Verifiqué más que la nota. Cada predecesor que no es excepción tiene una continuación tomada por abierta. Verifiqué ese $D\to C$ con la transición literal. Decidí esa $C$ con el motor y verifiqué su cadena. Con $c=11$ son 48 201 800 predecesores y 44 045 $C$ distintas. Verifiqué también cada testigo $D'\to\tilde D\to\tilde C$: son 19 300 696 con $c=11$.

*Modo completo con $c=10$.* Recorrí toda $D$ de toda $W_7$ compatible: son 336 960. De ellas, 190 448 tienen alguna continuación cerrada. Hay 600 excepciones y 71 608 muertas. Recorrí también toda $D'$ de toda $W_6$ compatible: son 138 096. Las 115 502 predecesoras de excepciones coinciden con el otro método. Ninguna está atascada. Este control no usa el enumerador de predecesores.

*Cerradas del §8 sin motor.* Para cada una de las 24 cerradas recorrí las 3 628 800 $B$ de $W_{11}$. Ninguna $B$ con $C\to B$ tiene continuación en $W_{12}$. Entonces las 24 son cerradas. Incluyen las ocho $C$ de los dos ejemplos. Las otras 696 $C$ del par tienen cadena verificada. Así las 274 atascadas del par no usan ninguna respuesta «cerrada» de un motor.

*Intentos del §9.* Coinciden 1528; 380 y 220; 560 y 40; 528 y 32; 8970 y 96. Los cuatro ejemplos valen. El ejemplo con reemplazo tiene tres reemplazos a distancia 2 (H6).

*Lemas en casos chicos.* Usé palabras al azar, sin compatibilidad. Las pruebas a mano no la usan.

- Corolario del Lema H: hallé 1497 cadenas sin $z$, de 3 o 4 transiciones. En cada una probé cuatro hilos de servidores al azar. Las 5988 cadenas subidas valen.
- Observación del hilo: tomé 2976 cadenas $D'\to D\to C$ al azar. En 493 vale la hipótesis. En las 493 vale la conclusión.
- Enunciados de los Lemas BE y BA sin contexto: si $X-z$ tiene cadena, $X$ también. No falla. Casi toda $X$ tiene cadena: este control discrimina poco.
- El Lema de la pila es lógica pura. No lo controlé por cómputo.

## 4. Comparación con el registro

Abrí el registro después de terminar mi cómputo y mi juicio. No abrí el programa del autor.

- Toda cifra de la nota está en el registro.
- Cada cifra del registro coincide con la mía. Difieren la muestra de $(11,3)$ y los tiempos.
- La muestra del registro da 80 cerradas. La mía da 300. Son muestras distintas del mismo tamaño. Ninguna halla faltantes.
- El registro muestra un solo reemplazo más cercano en el §9.3. Mi programa halla tres (H6).
- El registro cuenta 49 151 abiertas de muestra y 3 149 315 cadenas. Mi programa cuenta de otro modo: verifica toda abierta usada.

## 5. Hallazgos

### Graves

Ninguno.

### Medios

**H1. Antecedente publicado sin citar: CONTINUAR_22.**

- *Lugar.* §1, «Aviso de homónimos», primera viñeta. «En pocas palabras», segunda viñeta. §§4, 5, 7, 8 y 9.
- *Problema.* CONTINUAR_22 tiene dos secciones del 24 sobre este tema. Son «Resto del caso cruzado» y «Caso B del caso cruzado».
  - Anuncian los dos lemas del §4 y el límite del §5.
  - Anuncian el caso B con $c=11$: 25 696 excepciones y ninguna $D'$ atrapada.
  - Anuncian la conclusión de la C11.
  - Anuncian la vía con $c=10$ «un nivel más abajo».
  - Con $c=12$ y cuatro parejas dan «3480 en el 30 % recorrido».
  - Su «Lo que no anduvo» se parece a los intentos 1 y 2 del §9.
  - La nota no cita CONTINUAR_22. Llama a su fuente «una exploración sin publicar».
  - CONTINUAR_22 usa «atrapada» con el sentido de «atascada».
  - La cifra 3480 no aparece en la nota.
- *Corrección.* Citá CONTINUAR_22 en los §§4, 5, 7, 8 y 9. Escribí: «CONTINUAR_22 anunció estos datos sin control. Esta nota da el control y los lemas escritos.» En el aviso, decí que CONTINUAR_22 ya usa «atrapada». En el §8, citá las 3480 como exploración sin control. Decí que el registro recorre un solo par.

### Menores

**H2. Estado de la C11 en «En pocas palabras».**

- *Lugar.* «En pocas palabras», primera viñeta.
- *Problema.* Enuncia la C11 sin su estado. Se lee como un teorema. La tabla de arriba sí da el estado. El caso A tuvo el mismo hallazgo.
- *Corrección.* Agregá: «(asistida por cómputo; candidata; usa dos lemas sin revisión)».

**H3. «Predecesor» no viene de Paso por clases.**

- *Lugar.* §1, «Definiciones citadas», tercera viñeta.
- *Problema.* Paso por clases, §1, define la continuación. No define «predecesor». La nota lo define en la misma viñeta. Otras notas usan «predecesor» con otro sentido. Por ejemplo, Dos predecesores habla de predecesores por peso.
- *Corrección.* Pasá «predecesor» a «Definiciones de esta nota». Sumalo al aviso de homónimos.

**H4. Homónimos sin aviso.**

- *Lugar.* §1, «Aviso de homónimos».
- *Problema.* Busqué con grep en la carpeta publicada. Hallé tres choques.
  - «Irreducible». Tres pasos con una pareja abajo, §3, llama irreducible a un caso sin letras genéricas. Tres pasos con dos parejas, §3, y el caso cruzado, §1, siguen ese uso. Es casi la familia sin genéricas. En la nota, «irreducible» califica una excepción.
  - «Caso B» es rótulo local en Inducción, Franja, Pareja liviana y otras notas.
  - «C11» recuerda a la Proposición C10 de Diez puntos. Ahí 10 cuenta puntos. Acá 11 es la cima.
  - No hallé choques con los demás nombres nuevos, como «atascada» o «Lema BE».
- *Corrección.* Agregá los tres choques al aviso. Para «irreducible», decí en qué difiere del caso irreducible.

**H5. «No hay casos donde medir el Lema BA».**

- *Lugar.* Resumen, fila del Lema BA. §4, «Medición».
- *Problema.* La razón omite la clase $(12,3)$. La nota no la recorrió. Ahí $W_{10}$ tiene dos letras sueltas más. Pueden ser genéricas. La Consecuencia BA′ predice algo medible ahí: $D'-z$ sin cadena de dos pasos. Con $c\ge13$ tampoco hay datos.
- *Corrección.* Escribí: «En los casos recorridos no hay dónde medirlo. La clase $(12,3)$ no se recorrió.»

**H6. El reemplazo más cercano del §9.3 no es único.**

- *Lugar.* §9.3, «Ejemplo con reemplazo».
- *Problema.* Hay tres reemplazos comunes a distancia 2. Son $[0\,2]\,4\,3\,1\,6\,5$, $[0\,2]\,4\,5\,1\,3\,6$ y $[0\,2]\,5\,4\,1\,6\,3$. Verifiqué los tres con la transición literal. «El reemplazo más cercano» sugiere uno solo. El registro muestra el primero que halla.
- *Corrección.* Escribí: «Uno de los tres reemplazos más cercanos es $[0\,2]\,4\,3\,1\,6\,5$.»

**H7. Dependencias abiertas que esta revisión cubre en parte.**

- *Lugar.* §7, «Antecedente». §8, «Lo que no se verificó». §10. §11, «Dependencias abiertas».
- *Problema.* La nota pide una revisión independiente. Pide una decisión sin motor de las cerradas del §8. Dice que la vía con $c=10$ sale de un solo programa. Esta revisión cubre esas tres cosas en parte (§3).
- *Corrección.* Citá esta revisión en esos lugares. Decí que las 24 cerradas del par del §8 tienen decisión semiliteral. Decí que los recorridos con $c=10$ y $c=11$ salen de dos programas. Dejá abiertas $(11,3)$ sin el lema y la clase $(12,4)$ fuera del par.

## 6. Qué no rehice

- La clase $(11,3)$ completa sin el Lema de generación. Pide unos 15 minutos de procesador. Tomé una muestra de uno en 50, distinta de la nota.
- La clase $(12,4)$ entera a cuatro pasos. La empecé. La corté tras 37 de los 90 pares, por el tope. No uso esas cifras.
- La clase $(12,3)$.
- La fuerza bruta literal de cadenas con $c\ge9$. Usé mi motor, contrastado con la literal hasta $c=8$. Con $c=12$ sumé la decisión semiliteral de 24 $C$.
- El Lema de la pila por cómputo. Es lógica pura.
- Los tiempos de la nota. Dependen de la máquina.
- Las bases de la Consecuencia V, la A4, la herencia y el Lema C. Solo comprobé sus enunciados.
- Leí las secciones citadas de cada nota. No leí enteras todas las notas.

## 7. Procesador

- Máquina: Apple M4 con 10 núcleos. Usé un solo proceso pesado a la vez.
- Las corridas de prueba usaron unos 274 s. La corrida cortada de la clase $(12,4)$ usó 444 s.
- La corrida final usó 161 s. Las compilaciones, unos 35 s. El total es de unos 15 minutos.
- En la corrida final, lo más caro fue la parte 3: 63,5 s. Después, el recorrido con $c=11$: 60,4 s.
- `registro.txt` es la salida de la corrida final. Usa el programa entregado, sin cambios.
- Cerré todo proceso. Borré los binarios.

## 8. Independencia

- Escribí el programa desde el texto de las notas.
- Abrí el registro del autor al terminar mi cómputo y mi juicio.
- No abrí el programa del autor. No lo corrí.
- El autor y el revisor son modelos de la misma empresa. Sus errores pueden coincidir.
- No corregí la nota. No hice commit.

Ningún humano revisó este texto.

## Segunda vuelta

*24 de diciembre de 2026. Claude Opus 5.5 (Anthropic), revisor independiente, a pedido de Alan Daitch. Ningún humano revisó este texto.*

El autor aplicó H1 a H7. Cambió la nota y el programa. Rehízo el registro. Comparé la nota nueva con la de la primera vuelta, línea por línea. Comparé también los dos registros. Esta vez abrí el programa y el registro del autor.

### Veredicto

- H1 a H7 están bien aplicados.
- El registro nuevo repite cada cuenta del anterior. Cambian los tiempos y cuatro líneas de la parte 3.
- Toda cifra de la nota está en el registro, salvo citas y restas.
- Las citas de CONTINUAR_22 son exactas.
- Las frases sobre esta revisión son exactas.
- Una frase nueva afirma más de lo probado: «Esta nota da la prueba» (N1).
- Una fila del Resumen es inexacta sobre la Observación del hilo (N2).
- N1 y N2 son menores. No hay hallazgos graves ni medios.
- Corrijo un rótulo de mi primera vuelta (§5 de esta sección). No toca la nota.
- Recomiendo publicar la nota con N1 y N2 aplicados.

### 1. Control de H1 a H7

| hallazgo | lugar en la nota | estado |
|---|---|---|
| H1 | Alcance; «En pocas palabras»; aviso de homónimos; §§4, 5, 6.2, 7, 8 y 9 | aplicado; ver N1 |
| H2 | «En pocas palabras», primera viñeta | aplicado |
| H3 | §1, «Definiciones de esta nota»; aviso de homónimos | aplicado |
| H4 | §1, aviso de homónimos | aplicado |
| H5 | Resumen, fila del Lema BA; §4, «Medición» | aplicado; ver N2 |
| H6 | §9.3; programa y registro, parte 3 | aplicado |
| H7 | Resumen; §§3, 4 y 6 a 11 | aplicado |

Detalles.

- *H1.* Leí las dos secciones de CONTINUAR_22 del 24.
  - «Resto del caso cruzado» da la vía con $c=10$. Da también los intentos de quitar una letra o un bloque.
  - «Caso B del caso cruzado» da los dos lemas, el límite y el caso $c=11$. Da la conclusión y las 3480 $D'$ atrapadas en el 30 %.
  - Las dos secciones dicen «exploración» y «No tiene control público».
  - CONTINUAR_22 usa «atrapada» por «atascada». No usa «Lema B3», «Lema B4» ni «Lema G».
  - La nota atribuye cada dato a la sección correcta.
- *H3.* Dos predecesores se titula «Testigos entre los predecesores por peso». Ahí un predecesor es un punto anterior por peso.
- *H4.* Los enlaces nuevos a otras notas existen en la carpeta publicada. Sus nombres cortos corresponden a los títulos.
- *H6.* La parte 3 del programa guarda todos los reemplazos a la distancia mínima. Imprime cuántos son y cuáles. Para $D=[0\,2]\,4\,5\,1\,6\,3$ el registro da tres. Son los tres de mi registro, en el mismo orden. El primero es el del registro anterior.
- *H7.* La nota cita la decisión sin motor de las 24 cerradas. Dice que los recorridos salen de dos programas. Deja abiertas la clase $(11,3)$ sin el lema y la clase $(12,4)$ fuera del par.

### 2. Registro nuevo

- Recuperé el registro de la primera vuelta. Lo comparé con el nuevo, sin los tiempos.
- Difieren cuatro líneas, todas de la parte 3.
  - Dos renombran el histograma de distancias. Las cuentas siguen: 528 y 32.
  - Dos muestran tres reemplazos más cercanos por ejemplo. El primero de cada lista es el del registro anterior.
- Toda otra línea coincide.
- Busqué cada número de la nota en el registro nuevo. Faltan solo estos:
  - 3480 y 30 %: citas de CONTINUAR_22.
  - 300, 493 y 3 628 800: citas de esta revisión.
  - 696 y 89: restas, $720-24$ y $90-1$.
- Los tiempos de la nota son los del registro nuevo: 0,3 s, 108,1 s y 204,8 s.
- La nota dice que dos corridas anteriores dieron las mismas cuentas. Confirmo una: la que leí en la primera vuelta.

### 3. Frases nuevas

Revisé cada frase agregada o cambiada. Comprobé contra mi registro las que citan esta revisión.

- «La revisión controló cada prueba y rehízo las cuentas»: exacto. Mi muestra de $(11,3)$ es otra, y la nota lo dice.
- «Rehízo las clases de $(7,1)$ a $(12,4)$. Coincide cada cuenta»: exacto.
- «Revisó 2117 pares y halló 300 cerradas directas»: exacto. Es mi muestra de resto 25 módulo 50.
- «Probó la Observación del hilo en 493 cadenas chicas al azar»: exacto.
- «Decidió con su motor cada continuación tomada por abierta»: exacto. Mi programa toma por abierta una continuación de cada $D$ clasificada. La decide con el motor y verifica su cadena.
- «Con $c=10$ recorrió además toda $D$ y toda $D'$»: exacto.
- «Recorrió las 3 628 800 disposiciones $B$ de $W_{11}$»: exacto, para cada una de las 24 cerradas.
- «Las otras 696 $C$ del par tienen cadena verificada»: exacto, en los dos programas.
- «La revisión verificó los tres con la transición literal»: exacto. Todo predecesor de $D$ va a cada reemplazo, por la transición literal. La cadena de cada reemplazo se verificó en el recorrido completo con $c=10$.
- «La revisión no auditó el programa»: sigue exacto (§6 de esta sección).
- La cabecera dice que los hallazgos están aplicados. Es exacto para H1 a H7.

Dos frases tienen problemas: N1 y N2.

### 4. Hallazgos nuevos

**N1. «Esta nota da la prueba» (menor).**

- *Lugar.* Alcance, «Lo nuevo». «En pocas palabras», tercera viñeta. §7, «Antecedentes», última viñeta.
- *Problema.* La frase no da el estado. Afirma más de lo probado.
  - Los lemas son candidatos. La C11 es asistida por cómputo y candidata.
  - La cabecera dice «No hay prueba general».
  - En «Lo nuevo», la frase sigue a la lista de CONTINUAR_22. Esa lista incluye las 3480 $D'$ atrapadas. La nota no rehace esa cifra.
  - Mi H1 proponía otra frase: «Esta nota da el control y los lemas escritos».
- *Corrección.* Escribí: «Esta nota da pruebas candidatas, con control por cómputo y revisión por IA.» En «Lo nuevo», agregá: «No rehace la cifra 3480.»

**N2. La Observación del hilo en la fila del Lema BA (menor).**

- *Lugar.* Resumen, fila «Lema BA, Observación del hilo y Consecuencia BA′».
- *Problema.* La fila dice «en los casos recorridos no hay dónde medirlos».
  - Vale para el Lema BA y la Consecuencia BA′. Los dos piden una $D'$ atascada.
  - La Observación del hilo no la pide. Pide una cadena $D'\to D\to C$ y una genérica de $D'$.
  - Con $c=11$ hay excepciones con una genérica $z_0\le6$ de $D$.
  - Prueba: por el Lema BE, cada reducible baja a una de las 600 con $c=10$.
  - Con $z_0=7$, la excepción de $c=10$ y el lugar de $z_0$ determinan la de $c=11$.
  - La de $c=10$ tiene a lo sumo siete bloques: hay a lo sumo ocho lugares.
  - Entonces caben a lo sumo 4800 con $z_0=7$. Las reducibles son 9288.
  - Sea $D'$ un predecesor de una con $z_0\le6$, con $z_0$ suelta en $W_7$. Entonces $z_0$ es genérica de $D'$.
  - Así el recorrido con $c=11$ puede tener casos medibles. Ni el registro ni mi programa los miden.
  - El §4, «Medición», es exacto. Mi H5 propuso la frase de la fila: el descuido también es mío.
- *Corrección.* Separá la Observación del hilo en otra fila. Escribí en el control: «El registro no la mide. La revisión la probó en 493 cadenas chicas al azar.»

### 5. Corrección de mi primera vuelta

- Mi §3, «Verificación», dice «48 201 800 predecesores». El rótulo es inexacto.
- Esa cifra cuenta cada $D$ clasificada con una continuación abierta.
- Incluye 12 852 continuaciones $\tilde D$ de las $D'$ que no son predecesores de una cerrada.
- Los predecesores que no son excepción son $48\,214\,644-25\,696=48\,188\,948$.
- La verificación cubre a todos. La nota no usa esa cifra.

### 6. Programa del autor

- Leí el encabezado, `clase`, `pasaHerencia`, `barre` y la parte 3. No audité el programa entero.
- El encabezado cita esta revisión. Dice que la revisión no auditó el código. Es exacto.
- `barre` sigue el §6.1 de la nota. Una de cada mil continuaciones tomadas por abiertas pasa por el motor.
- Comparé tres piezas con control_caso_cruzado.cpp: el orden de Gale, el motor y la transición literal. Coinciden línea por línea, salvo comentarios.
- La función `abierta` suma un contador de decisiones. No cambia ninguna respuesta.

### 7. Qué no hice

- No corrí el programa del autor. Sus cuentas ya coinciden con las de mi programa.
- No verifiqué los reemplazos del segundo ejemplo del registro. La nota no los cita.
- No medí la Observación del hilo en el recorrido con $c=11$ (N2).
- No comprobé los nombres de la exploración sin publicar. Solo comprobé que CONTINUAR_22 no los usa.
- No abrí los demás archivos de la exploración.

### 8. Procesador

- Menos de 15 s. Usé lecturas, búsquedas de texto, comparaciones de versiones y un guion corto de Python.
- No compilé nada. No quedó ningún proceso. No hay binarios nuevos.

No corregí la nota. No hice commit.

Ningún humano revisó este texto.
