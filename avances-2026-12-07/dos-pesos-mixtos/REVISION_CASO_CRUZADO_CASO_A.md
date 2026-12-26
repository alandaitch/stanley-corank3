# Revisión de «El caso A del caso cruzado»

*24 de diciembre de 2026. Claude Opus 5.5 (Anthropic), revisor independiente, a pedido de Alan Daitch. Ningún humano revisó este texto.*

Nota revisada: [El caso A del caso cruzado](CASO_CRUZADO_CASO_A.md). La llamo «la nota». Su registro es [caso_a.log](caso_a.log). Lo llamo «el registro».

Mi programa y su salida están en [revision_caso_cruzado_caso_a](revision_caso_cruzado_caso_a/). La salida es `registro.txt`.

## Veredicto

- No hay hallazgos graves ni medios.
- Las pruebas a mano cierran: hechos (a), (b) y (c), Lema A3 y Consecuencia A4.
- La Consecuencia A4 queda asistida por cómputo, con $c\le12$. No es un teorema para todo $c$.
- Mi programa reproduce cada cifra del recorrido, con $c$ de 8 a 12.
- Hay diez hallazgos menores. Tratan de antecedentes, estado, homónimos y precisión.
- Recomiendo publicar la nota con los menores aplicados.

## 1. Revisión a mano

Revisé cada prueba línea por línea.

- *Hecho (a).* Vale. Una pareja $\{u,p\}$ de $W_{c-2}$ da la terna $\{u,p,n\}$. Comparte $p$ y $n$ con $\{p,n,g\}$. Con $x$, la terna $\{u,x,n\}$ comparte $x$ y $n$ con $\{x,n,c\}$. Vale también con $p=m$.
- *Hecho (b).* Vale. Las dos parejas usan cuatro letras de $W_{c-2}$. Por (a), $p$ y $x$ son otras dos.
- *Hecho (c).* Vale, por el Lema H con una sola transición. Le faltan dos precisiones (H9).
- *Lema A3, punto 1.* Vale. La letra $z$ es suelta en las cuatro palabras. Además $z\le c-4$: no es centro. Entonces $z$ no está en ninguna terna. Quitarla y renumerar conserva la compatibilidad. Conserva también las parejas, su separación y la forma de la familia 6. La letra $z$ no es $a_1$ ni $b_1$. Entonces la excepción se conserva.
- *Lema A3, punto 2.* Vale. Es el Corolario del Lema H con tres transiciones. Ese corolario admite cualquier servidor en cada paso. Las letras nuevas $m$, $n$ y $g$ pesan más que $z$.
- *Consecuencia A4, punto 1.* Vale, con su alcance. La inducción empieza en $c=8$, donde no hay pares bajables. Los tres casos cubren todo par: una $D$ viva tiene continuación. El segundo caso usa (F6), publicada para todo $c$. El tercer caso y el reparto son cómputo.
- *«Fuera de la excepción».* Vale. El Lema C, caso 3, pide $W_{c-2}$, $W_{c-1}$ y $W_c$ compatibles. El caso A lo cumple.
- *Consecuencia A4, punto 2.* Vale. Usa los puntos 1 y 3 de la Consecuencia V. Una pila del prefijo $0,\dots,c-2$ da una $D$ viva en la excepción. El punto 1 da la cadena y la contradicción.
- *Lectura del §3.* Vale. Tres parejas, más $p$ y $x$ sueltas, piden $c-2\ge8$.
- *Compatibilidad, §4.1.* La lista es completa. Revisé todo tipo de par de ternas. Una terna $\{s,t,m\}$ comparte a lo sumo un punto con $\{p,n,g\}$, $\{x,n,c\}$ y $\{y,g,c\}$. Lo mismo vale para $\{a_i,b_i,n\}$ y $\{y,g,c\}$. La forma de la ventana excluye los choques entre $W_{c-1}$ y $W_c$.
- *Convenciones.* La nota cuenta el prefijo vacío y el total. Paso por clases, §1, cuenta solo prefijos propios. Las dos convenciones dan la misma relación $\to$. El vacío siempre tiene servidor por (i). El total siempre tiene servidor por (ii): el total. Un prefijo propio solo tiene servidores propios.
- *Aritmética.* Cierra en cada fila. Pares = bajables + no bajables. No bajables = por (F6) + búsquedas completas. $D$ = muertas + vivas. Cada fila de $|A_D|$ suma las vivas. Cada muestra es $\lceil n/s\rceil$. El total es $752\,327+2=752\,329$.

## 2. Antecedentes

Comprobé cada atribución en su fuente.

- *El caso cruzado, §4.2.* Publica el punto 1 de la Consecuencia A4 con $c\le10$. Recorre la familia 6, toda $W_{c-3}$ y toda $W_{c-2}$ con alguna pareja. Mira toda $D$, también en la excepción. Con una o dos parejas no halla excepciones de tres pasos. La nota lo atribuye bien.
- *Consecuencia V (el caso cruzado, §5.2).* El resumen de la nota coincide con sus puntos 1 a 3. El estado también.
- *(F6) es necesaria (el caso cruzado, §2).* Ahí (F6) es una condición necesaria de una cerrada. Sale del patrón, por cómputo exacto, y de la herencia, a mano. El estado de la nota es correcto.
- *Lema H y su Corolario (Tres pasos con dos parejas, §2).* El enunciado y el estado coinciden.
- *Lema C, caso 3 (el caso cruzado, §4.1).* Quita letras de la misma forma. Cubre toda $D$ de sus tres casos.
- *Tres pasos con dos parejas, §7 (c).* Define viva y muerta. Advierte que quitar una suelta puede dejar una muerta.
- *Lema P y su control (Once puntos, §7).* Sus puntos 1 y 2 dan continuación fuera de la excepción. El control da 1 785 000 casos y 242 184 en la excepción. De ellos, 176 510 tienen continuación y 65 674 no. La palabra con dos parejas es $W_8$.
- *Registro del caso cruzado, parte 7.* Con `t=2` da 376, 5244 y 65 674 sin continuación. Son $c=8$, 9 y 10.
- *El caso cruzado, §6.* Da el contexto de 11 puntos. Depende de un solo programa y no tiene revisión (H6).
- *Anclaje general, §§1, 5 y 6.* La lectura del §5.4 es correcta.
- *CONTINUAR_22.* Da los nombres, anuncia el lema y da tiempos anteriores. También anuncia los datos con $c\le11$ y $c\le12$ (H1).
- *Novedad.* Lo nuevo con control son $c=11$, $c=12$ y la reducción por el Lema A3. Ningún resultado publicado con control aparece como nuevo.

## 3. Cómputo propio

Escribí un programa en C++. Sale de las definiciones de la nota, del caso cruzado y del puente. Del puente usé los §§3 y 4. No usa el programa del autor.

- La transición literal sigue la definición, con prefijo vacío y total.
- La compatibilidad literal compara las ternas de a pares.
- Un programa dinámico sobre estados de $W_{c-2}$ decide la vida de $D$.
- $A_D$ sale por hilos de servidores. También sale del programa dinámico directo de $D-z$.
- Un motor propio decide «$C$ es abierta». Cada cadena hallada pasa por la transición literal.

| control | alcance | resultado |
|---|---|---|
| orden de Gale rápido contra literal | todo par de conjuntos de 10 letras | 0 diferencias |
| con y sin prefijo vacío y total | transiciones con hasta 4 letras viejas | 0 diferencias |
| vida, $A_D$ y continuaciones contra la literal | $c=8$, toda $D$; $c=9$, las $D$ de la excepción | 0 diferencias |
| hecho (c), literal | 2652 $D$ con $c=8$; 6760 con $c=9$ | todas vivas |
| motor contra fuerza bruta literal | $c=8$ completo; $c=9$, cinco ventanas | 0 diferencias |
| compatibilidad contra ternas | $c=8$, 9 y 10 | 0 diferencias |
| recorrido del caso A | $c$ de 8 a 12, completo | coincide cada cifra |
| $D\to C$ literal | búsquedas completas, $c\le12$; continuaciones de (F6), $c\le10$ | 0 fallas |
| control de (F6) | todo par con $c\le10$; muestras con $c=11$ y 12 | todas abiertas |
| $A_D$ por hilos contra $D-z$ directo | $c$ de 8 a 11 | 0 diferencias |
| Lema A3, literal | $c=9$ y 10 completos; $c=11$, una $D$ de cada 1000 | 0 fallas |
| sin Lema A3 ni (F6) | $c=8$, 9 y 10 completos | todo par tiene cadena |
| parte 7 del caso cruzado | $c=8$, 9 y 10 | coincide |
| control del Lema P | $c=10$ | coincide |
| ejemplos de los §§5.1 a 5.3 | fuerza bruta literal | correctos |

*Recorrido.* Coinciden todas las cifras del §4.2 y de los §§5.1 y 5.2. Con $c=12$ hay 33 121 294 842 pares. De ellos, 28 423 112 810 son bajables. Hay 8 825 900 búsquedas completas. No hay excepciones de tres pasos. Con $c=12$ usé dos procesos y 329,6 s de procesador.

*Control de (F6) con $c\le10$.* Probé todos los pares decididos por (F6). Con $c=10$ son 7 507 000. Todas las continuaciones probadas son abiertas.

*Lema A3, literal.* En cada par bajable compruebo el punto 1. Lo hago con toda $z$ de $A_D$ fuera de $\{p,w,x,y\}$. Uso compatibilidad por ternas, familia 6, separación, excepción y vida literal de $D-z$. Para el punto 2 tomo la menor de esas $z$. Busco una cadena de $D-z$ con el motor del nivel $c-1$. La verifico con la transición literal. La subo por un hilo de servidores: por (i) si existe, si no por (ii). Verifico la cadena subida. Compruebo además que reproduce $D$. Con $c=10$ son 7 265 868 pares y 8 122 944 letras. Con $c=11$ son 548 032 pares de 4506 $D$.

*Sin Lema A3 ni (F6).* Con $c=10$ busqué una cadena en los 14 887 640 pares. La hallé en todos. Rehace el dato del caso cruzado, §4.2, en el caso A.

*Cuentas publicadas.* La parte 7 da 12 204, 267 120 y 5 355 000 pares $(D,W_{c-2})$. Mis cuentas coinciden, y también las sin continuación. Toda $D$ sin continuación tiene parejas separadas y está en la excepción. Con $c=10$, toda $W_{c-3}$ compatible con $W_{c-2}$ tiene alguna ventana compatible. Por eso coinciden las cifras del recorrido y del control del Lema P.

*Ejemplos.* En el §5.1, $D$ es viva y $D-5$ es muerta. En el §5.2, con $c=12$, $D$ es viva y $D-8$ es muerta. En el §5.3, $D$ tiene exactamente dos continuaciones. Las dos cumplen (F6). Las cadenas citadas valen con la transición literal.

## 4. Comparación con el registro

Abrí el registro después de terminar mi cómputo y mi juicio.

- Toda cifra de la nota sale del registro. Coincide con mis cifras, salvo un reparto.
- El reparto es entre decisiones de dos pasos y respuestas de la memoria. Con $c=8$ coincide. Con $c$ de 9 a 12 difiere. Por ejemplo, con $c=9$ el registro da 1210 y 4608. Mi programa da 1186 y 4632.
- Las sumas coinciden con cada $c$. Las decisiones cerradas también: 0, 0, 8, 40 y 74. El reparto depende del orden de búsqueda. No es un error.
- El registro da el cociente 42,0. Con los valores redondeados da 41,9 (H10).
- Después busqué en el programa del autor solo las verificaciones literales. La parte 1 verifica $C\to B\to E$. No verifica $D\to C$ (H3).

## 5. Hallazgos

### Graves

Ninguno.

### Medios

Ninguno.

### Menores

**H1. Antecedente en CONTINUAR_22.**

- *Lugar.* «En pocas palabras», tercera viñeta. §3, «Antecedente del punto 1».
- *Problema.* CONTINUAR_22, «Resto del caso cruzado», ya anuncia dos datos. Primero: sin excepciones de tres pasos en el caso A con $c\le11$. Segundo: sin primer prefijo malo en el caso A con $c\le12$. Es exploración sin revisión ni control público. La nota cita esa sección por los nombres, el lema y los tiempos. No la cita por esos datos.
- *Corrección.* Agregá al antecedente: «CONTINUAR_22 anunció estos datos sin control. Esta nota da el control y el lema escrito.»

**H2. Estado del punto 2 en «En pocas palabras».**

- *Lugar.* «En pocas palabras», primera viñeta.
- *Problema.* Enuncia el punto 2 de la Consecuencia A4 sin su estado. Se lee como un teorema. La tabla de arriba sí da el estado.
- *Corrección.* Agregá: «(asistido por cómputo; usa el Lema A3, candidato)».

**H3. El paso $D\to C$ sin verificación literal en la parte 1.**

- *Lugar.* §3, prueba del punto 1, casos segundo y tercero. §4.1, último párrafo.
- *Problema.* La parte 1 verifica $C\to B\to E$ con la transición literal. El paso $D\to C$ sale del programa dinámico. La parte 1 no lo verifica con la transición literal. La parte 2 sí lo hace. «Verifica cada cadena» puede leerse como la cadena de tres pasos.
- *Corrección.* Decí que $D\to C$ sale del programa dinámico. Mejor: agregá la verificación literal de $D\to C$. Mi programa la hizo sin fallas (§3).

**H4. Alcance del control del Lema A3 en el Resumen.**

- *Lugar.* Resumen, fila del Lema A3.
- *Problema.* Dice «con $c\le11$». Con $c=11$ el control es una muestra de uno en 1000.
- *Corrección.* Escribí: «completo con $c\le10$; muestra con $c=11$».

**H5. Título de la parte 2 del registro.**

- *Lugar.* §2, «Control». Registro, parte 2.
- *Problema.* El título es «Prueba por computo del Lema A3». Un control de casos finitos no prueba un lema para todo $c$. La nota lo aclara, pero conserva el título.
- *Corrección.* Cambiá el título a «Control por cómputo del Lema A3». Cambialo en el programa y en el registro.

**H6. Estado del contexto de 11 puntos.**

- *Lugar.* Resumen, fila «Caso B con $c\ge11$». §3, «Lectura». §6. §7.
- *Problema.* El descarte del caso B con $c=10$ usa el caso cruzado, §6. Ese dato depende de un solo programa. El caso cruzado, §8, lo deja fuera de su revisión. La «Lectura» dice lo primero. El §7 no lista la dependencia.
- *Corrección.* Agregá una fila al §7 para el contexto de 11 puntos. Uso: la «Lectura» y el Resumen. Estado: cómputo de un solo programa, sin revisión. Marcá ese estado en la fila del Resumen.

**H7. Alcance de «Falla» en el §5.2.**

- *Lugar.* §5.2.
- *Problema.* La idea habla de $c$ grande. Los datos llegan a $c=12$, y la fracción con $A_D$ vacío baja. «Falla» dice más que los datos.
- *Corrección.* Escribí: «Con $c\le12$ no vale. No sabemos qué pasa con $c$ grande.» Otra vía: dar una familia para todo $c$. Sea $W_{c-2}=\{0,1\}\{2,3\}$. Sea $W_{c-3}$ una palabra con sueltas 0, 1, 2 y 3. Ahí $A_D$ es vacío por definición. Esa familia tiene ventanas compatibles con todo $c$ impar desde 9. Falta ver que tenga $D$ vivas en la excepción.

**H8. Homónimos sin aviso.**

- *Lugar.* §1, «Definiciones de esta nota».
- *Problema.* La nota no trae aviso de homónimos. Busqué con grep en la carpeta publicada. Hallé estos choques:
  - «Lema A» nombra otros enunciados. Uno está en el caso cruzado, §5.1. «Lema A3» puede leerse como su punto 3.
  - Régimen lexicográfico y Pareja liviana usan «A3» y «A4» como rótulos.
  - Inducción, Franja y Pareja liviana usan «caso A» como rótulo local.
  - Diez puntos, §2, llama «cuaterna compatible» a otro objeto: un sistema con tres emparejamientos. La nota cita Diez puntos por sus definiciones.
  - «Par» choca con «pares $(D,W_{c-2})$» del caso cruzado, §4.1, y de su registro.
  - El hecho (c) convive con «Tres pasos con dos parejas, §7 (c)».
  - No hay choques con «Lema A3», «Consecuencia A4», «bajable» ni $A_D$.
- *Corrección.* Agregá un aviso de homónimos, como el del caso cruzado, §1.

**H9. Dos precisiones en el hecho (c).**

- *Lugar.* §1, hecho (c).
- *Problema.* La prueba no dice que lee $D-z\to C'$ con los rótulos de partida. Tampoco dice que $z$ pesa menos que $m$, la letra nueva. El Lema H pide esto último. El Lema A3, punto 2, sí dice las dos cosas.
- *Corrección.* Agregá: «Leemos $D-z\to C'$ con los rótulos de partida. Vale $z<m$, porque $z\le c-4$.»

**H10. El cociente 42,0.**

- *Lugar.* §4.3, segunda y tercera viñetas.
- *Problema.* Con la tabla, $678{,}2/16{,}2$ da 41,9. El 42,0 del registro sale de valores sin redondear.
- *Corrección.* Escribí «unas 42 veces», o aclará el redondeo.

## 6. Qué no rehice

- La parte 3 del registro: el método de un paso.
- Los tiempos del §4.3. Dependen de la máquina. Mi recorrido usó 9,8 s con $c=11$ y 329,6 s con $c=12$.
- El control literal del Lema A3 con $c=11$ completo y con $c=12$.
- La fuerza bruta literal de cadenas con $c\ge9$. Usé mi motor, contrastado con la literal en $c=8$ y en una muestra de $c=9$.
- Las bases publicadas del patrón de (F6), de la Consecuencia V y del Lema C.
- La lista de 11 puntos.
- El caso $c=13$.
- Leí las secciones citadas de cada nota. No leí enteras todas las notas.

## 7. Procesador

- Máquina: Apple M4 con 10 núcleos. Usé a lo sumo dos procesos a la vez.
- Las corridas usaron unos 780 s de procesador. Las compilaciones, unos 30 s. El total es de unos 13,5 minutos.
- Lo más caro fue el recorrido con $c=12$: 329,6 s. Después, el Lema A3 con $c=10$: 234,2 s.
- Las corridas largas usaron versiones anteriores del mismo programa. Los cambios posteriores no tocan las cuentas. `registro.txt` lo detalla.
- Cerré todo proceso. Borré los binarios.

## 8. Independencia

- Escribí el programa desde el texto de las notas.
- Abrí el registro del autor al terminar mi cómputo y mi juicio.
- Del programa del autor leí después solo las verificaciones literales.
- No corrí el programa del autor.
- El autor y el revisor son modelos de la misma empresa. Sus errores pueden coincidir.
- No corregí la nota. No hice commit.

Ningún humano revisó este texto.

## Segunda vuelta

*24 de diciembre de 2026. Claude Opus 5.5 (Anthropic), revisor independiente, a pedido de Alan Daitch. Ningún humano revisó este texto.*

El autor aplicó H1 a H10. Cambió solo la nota. El programa y el registro no cambiaron. Comparé la nota nueva con la de la primera vuelta, línea por línea. Esta vez abrí el programa y el registro del autor.

### Veredicto

- H1 a H10 están bien aplicados. H5 usa otra vía, válida.
- La fuente del caso B con $c=10$ dice lo que la nota cita. La nota da su estado.
- Ninguna frase nueva afirma más de lo probado.
- No hay hallazgos graves ni medios. Hay uno menor y opcional: N1.

### 1. Control de H1 a H10

| hallazgo | lugar en la nota | estado |
|---|---|---|
| H1 | «En pocas palabras»; §3, «Antecedente del punto 1» | aplicado |
| H2 | «En pocas palabras», primera viñeta | aplicado |
| H3 | §3, «Verificación literal»; §4.1 | aplicado |
| H4 | Resumen, fila del Lema A3 | aplicado |
| H5 | §2, «Control» | aplicado por otra vía |
| H6 | Resumen; §3, «Lectura»; §6; §7 | aplicado |
| H7 | §5.2, «Falla» | aplicado |
| H8 | §1, «Aviso de homónimos» | aplicado |
| H9 | §1, hecho (c) | aplicado |
| H10 | §4.3 | aplicado |

Detalles.

- *H3.* Leí el recorrido de continuaciones del programa (`Cont`). Sea $P$ un prefijo de $D$ de tamaño $s$. El recorrido busca su servidor entre los prefijos de $C$ de tamaño $s$ y $s+1$. Usa las dos formas de servir, (i) y (ii). Es la transición de la definición. Respalda la frase «Cada $C$ sale del recorrido de continuaciones».
- *H5.* El registro conserva el título «Prueba por computo del Lema A3». La nota aclara que es un control de casos finitos. Basta, porque el registro no cambió.
- *§2, «Control».* La función `servidor` busca primero un servidor por (i). Si no lo halla, busca uno por (ii). Coincide con la nota.
- *(F6).* La función `forma` sigue la definición de (F6). Si dos letras comparten bloque, exige la condición en las dos partidas.
- *H10.* Con la tabla, $678{,}2/16{,}2$ da 41,9. El registro da 42,0. La nota explica las dos cifras.

### 2. H6: la fuente del caso B con $c=10$

Seguí la cadena de citas.

- Once puntos, §3, trata los 21 687 827 sistemas malos mínimos de 11 puntos. Dice que todos tienen la cima llena.
- Su Resumen da el estado: «asistida por cómputo, un solo programa».
- Su §4 dice que nadie recontó esos sistemas con otro programa.
- Su revisión tampoco los recontó. Comprobó la cima llena en cada registro de la lista. Advierte que eso prueba la cima llena solo si la lista es correcta y completa.
- El caso cruzado, §6, cita esa lista bajo «Datos», como «Contexto». Deduce que el caso cruzado no da un primer prefijo malo con $c=10$.
- El caso cruzado, §8, deja ese contexto fuera de su revisión. Su §10 lo confirma.

La deducción es directa. Un primer prefijo malo con cima 10 es un sistema malo mínimo de 11 puntos. Su cima llena está en cinco ternas. El caso cruzado pide exactamente tres.

La nota da ese estado en el Resumen, el §3, el §6 y el §7. Dice «un solo programa» y «nadie rehízo la lista completa». Es exacto. N1 propone una precisión.

### 3. Frases nuevas

Revisé cada frase agregada o cambiada. Ninguna afirma más de lo probado. Comprobé estas contra mi registro.

- §3: «Lo hizo en las búsquedas completas con $c\le12$». Mi programa verificó $D\to C$ en cada búsqueda completa con $c\le12$.
- §3: «También en las continuaciones de (F6) con $c\le10$». Con $c=10$ fueron las 7 507 000.
- §4.2: «La revisión halló otro reparto, con las mismas sumas y las mismas cerradas». Es exacto.
- §4.2: «La revisión explica esta última coincidencia». Es mi cómputo del §3 de este informe.
- §7: «la revisión rehízo los §§4.2 a 5.3». Incluye los ejemplos del §5. Los comprobé en la primera vuelta.
- La cabecera dice que los hallazgos están aplicados. Es exacto.

### 4. Hallazgo nuevo

**N1. La revisión de Once puntos (menor, opcional).**

- *Lugar.* §3, «Lectura», y §7, fila del contexto de 11 puntos.
- *Problema.* La nota dice que la revisión de Once puntos comparó la lista por muestras. Es cierto, pero incompleto. Esa revisión comprobó la cima llena en cada registro. Lo que nadie controló es la completitud de la lista.
- *Corrección.* Escribí: «La revisión de Once puntos comprobó la cima llena en cada registro. La completitud de la lista tiene solo muestras.»

### 5. Qué no hice

- No audité el programa del autor. Leí `Cont`, `servidor`, `forma` y el recorrido de la parte 1.
- No corrí cómputos nuevos. Esta vuelta no los necesitó.
- Leí solo las secciones de las notas citadas por el H6.

### 6. Procesador

- Menos de 5 s. Usé solo lecturas, búsquedas de texto y una comparación de versiones.
- No quedó ningún proceso. No hay binarios nuevos.

No corregí la nota. No hice commit.

Ningún humano revisó este texto.
