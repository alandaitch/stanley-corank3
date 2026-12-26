# Revisión independiente de DOMINANCIA_DE_UN_LADO

18 de diciembre de 2026. Revisor independiente: Claude Opus 5.5 (Anthropic), en otra instancia. Ningún humano revisó este texto.

El revisor no leyó los controles del autor ni sus registros. Leyó la [nota](DOMINANCIA_DE_UN_LADO.md), las notas citadas y las listas del control previo. Escribió sus programas desde las definiciones. Sus programas no están en el repositorio.

## Primera ronda

La primera versión de la nota presentaba como nuevos un «Lema U′», una «Proposición U9» y una «Conjetura P⁺». El autor halló antecedentes mientras corría la revisión. Avisó al revisor y le pidió comparar.

### 1. Dictamen

**Correcta en la matemática. Con errores de atribución.**

El revisor repasó las pruebas a mano. Repitió con sus programas todos los datos de cómputo de la nota. No halló ningún error matemático. Halló una objeción grave de novedad y seis menores.

### 2. Objeciones y correcciones

**O1 (grave, novedad).** El criterio de parejas es la «pila D» de la segunda nota de rectas de tres puntos, del 28 de noviembre. El «Lema U′» es la unión de su Lema R, su Lema D y su Corolario R1. También es la Proposición 2 de CRITERIO_SIN_PESOS. El «Corolario U9» ya está en el Teorema D9. La «Conjetura P⁺» implica T3-D y no agrega nada para Stanley. Los datos del plano de Fano ya estaban. La frase «lo nuevo acá es la forma sin pesos» era falsa.
*Corrección:* el autor reescribió la nota. El §1 abre con un aviso de antecedentes. El §2 nuevo da el diccionario entre los dos lenguajes y sus consecuencias. El criterio queda como «Hecho 2 (previo)». La proposición queda como segundo recorrido del Teorema D9. La conjetura nombrada es T3-D. Los nombres «Lema U» y «U9» ya existían en otras notas: ahora son Lema 1 y Proposición 1.

**O2 (menor). La recta quitada.** Los seis sistemas malos de 7 puntos son los tres planos malos y los mismos sin una recta. Esa recta no es «la de los tres puntos más livianos». Es la única contenida en $\{0,1,2,3\}$.
*Corrección:* el §6 lo dice así. El control lo comprueba.

**O3 (menor). De un lado implica parejas.** La nota lo deducía de dos lemas con hipótesis distintas.
*Corrección:* el Hecho 3 lo prueba directo de la definición, sin pesos.

**O4 (menor). La cota.** El resumen mezclaba $N\ge\sum e$ con $N>\sum e$.
*Corrección:* el Lema 1 usa $N\ge\sum e$. El Hecho 2 usa $N>\sum e$. Cada enunciado dice su cota.

**O5 (menor). Un dato citado como teorema.** La desigualdad $e_3+e_4\le e_0+e_5$ es un dato de sorteos con desvíos distintos. Con empates falla.
*Corrección:* el §5 lo dice.

**O6 (menor). El punto aislado.** Un punto aislado más liviano no rompe ninguna pila de un lado. Entonces el dato vale para todo sistema de hasta 10 puntos.
*Corrección:* son el Hecho 4 y la Proposición 2.

**O7 (menor). Las listas.** La proposición depende de que las listas del control previo estén completas. El enlace a este archivo no existía.
*Corrección:* el §6 lo dice. Este archivo existe.

### 3. Cómputo propio del revisor

- Sistemas rotulados de 3 a 7 puntos: 2, 5, 26, 271 y 5596. Plano de Fano en el orden puro: 22, 27 y 27. Los tres rotulados sin pila coinciden. Mínimo de 5 últimos puntos buenos.
- Hecho F3: solo $[2\,0]\,[4\,3]\,1$ y su inversa tienen continuación. Ninguna disposición de $W_4$ sirve.
- Ejemplo del invariante de punta: 16 pilas de un lado y 16 pilas D, todas con el $4$ en el bloque del medio.
- Listas de 7, 8 y 9 puntos: los mismos histogramas. Sin pila en el orden puro: 6, 15 y 1920. El punto aislado más liviano los arregla todos.
- Los 231 577 sistemas rotulados de 8 puntos, con programa propio: los 97 sin pila de dominancia en el orden puro son los de la lista. La lista de 9 puntos no se repitió.
- Planos apilados: los últimos puntos buenos son exactamente $0$ a $6$ en los 9 casos. Con el punto aislado, el orden puro tiene pila.
- Lema 1: 166 049 transiciones de un lado y 1 992 588 pesos, con $N=\sum e$ y con $N$ mayor. Ninguna falla. Con $N=\sum e-1$ hubo 596 incompatibilidades.
- Hecho 2: 969 005 pares de disposiciones. El criterio coincide con los pesos escalón en todos. De un lado sin criterio: 0. Criterio sin un lado: 71 619.

El revisor no repitió la exploración sin control del §8.

### 4. Diccionario

El revisor comparó con los textos de noviembre. El diccionario del §2 es correcto, con dos precisiones.

- La regla R1 termina en un resto colineal. Eso solo afecta a los primeros puntos insertados. Sus transiciones salen de palabras con un bloque y son compatibles siempre.
- En la nota de noviembre, el prefijo superior no contiene al centro $q$ y el inferior sí. El superior es un prefijo de la disposición vieja. El inferior es uno de la nueva.

La nota recoge las dos.

## Segunda ronda

El mismo revisor leyó la nota reescrita. Tampoco leyó los dos controles del autor ni sus registros. Escribió programas nuevos.

### 1. Dictamen

**Correcta, con cambios menores.**

La atribución quedó bien: no halló nada presentado como nuevo que ya estuviera, ni nada atribuido de más. El diccionario y las cifras son correctos. Los Hechos 3 y 4 y la Proposición 2 son correctos. T3 con R1 es falsa con 14 puntos. La nota no afirma el caso general. El revisor confirmó que el registro de la primera ronda lo representa bien.

### 2. Objeciones y correcciones

La versión revisada numeraba cuatro consecuencias en el §2. La versión final las llama Consecuencia 1, Proposición 0, Consecuencia 2 y Consecuencia 3.

**O8 (media). Estado del Corolario U.** La Consecuencia 1 lo citaba sin su estado de revisión. La revisión de noviembre cubre el Teorema U, de 5 a 8 puntos y en $AG(2,3)$, y el Teorema D9. No cubre el Teorema U9 completo ni el Corolario U.
*Corrección:* el §1 y el §2 dicen «asistido por cómputo, sin revisión independiente». El §2 agrega el control cruzado: las 21 286 940 órbitas de noviembre son los sistemas rotulados que cuenta otro programa de diciembre.

**O9 (media). T3 con R1 es falsa con 14 puntos.** El enunciado es correcto. Era el resultado más fuerte de la nota y estaba entre las consecuencias. El revisor pidió enunciarlo aparte, con su prueba y la lista de lo que usa.
*Corrección:* ahora es la Proposición 0 del §2, con prueba, lista de lo que usa y el alcance del cómputo directo. La nota no cambia la tabla de la raíz ni los resúmenes de noviembre. Queda como decisión para Alan.
*Actualización del 19 de diciembre:* Alan autorizó el cambio. La fila de la raíz dice «falsa con 14 puntos». Ver el punto 14 de la tercera ronda.

**O10 (menor). Dos regímenes.** La hipótesis (CI) de noviembre y la cota $N>\sum e_x$ no son iguales.
*Corrección:* la Consecuencia 2 lo dice. El criterio con sumas es el mismo en los dos y no depende de $N$.

**O11 (menor). Dos lecturas de «superincreciente».** El Teorema L pide desvíos superincrecientes solo en los puntos distintos del último.
*Corrección:* la Consecuencia 3 cita el Corolario L1, con desvíos superincrecientes en todos los puntos, y aclara lo que pide el Teorema L.

**O12 (menor). Lema U2.** El antecedente del Lema 1 no citaba el Lema U2 de la nota de noviembre: la pila uniforme es anidada con todo peso de su cono, sin (CI) y sin cota para el largo de las rectas.
*Corrección:* citado en el §3.

**O13 (menor). «Cubre ese aviso».** El segundo recorrido cambia la dependencia del catálogo por la dependencia del control previo en 9 puntos. Ese programa no tiene repetición independiente con 9 puntos.
*Corrección:* el §6 lo dice.

**O14 (menor). Prueba de la Proposición 2.** Solo nombraba las listas. Con 7 puntos o menos hace falta el recorrido completo de 3 a 7 puntos.
*Corrección:* agregado. Los casos de 1 y 2 puntos no tienen ternas.

**O15 (menor, opcional). Hecho 3.** La prueba no usa el orden por peso. Solo usa que cada bloque tiene una o dos letras.
*Corrección:* anotado después de la prueba.

### 3. Comprobado por el revisor

A mano:

- Lema U1 de noviembre: «pila uniforme» es pila de dominancia. Las dos condiciones equivalen a $S\preceq T\preceq S\cup\{q\}$.
- Cifras: 5596, 231 577 y 21 286 940. Vale $21\,274\,289+12\,564=21\,286\,853$ y $21\,286\,940-21\,286\,853=87$.
- Hechos 3 y 4. La cuenta $576=3\cdot168+3\cdot24$.
- Definiciones de R3, §1: con pesos distintos, R1 con primer centro $f$ es el orden por peso con último punto $f$.
- La prueba del Lema H de DOS_NUCLEOS y los dos casos de su Proposición N.

Con programas propios:

- Pila D en los 5596 sistemas rotulados de 7 puntos, de dos formas: sin discrepancias. Seis sin pila D.
- Listas de 7, 8 y 9 puntos con la pila D: los mismos histogramas y los mismos 6, 15 y 1920 sistemas. Los mismos últimos puntos que con un lado, en todos los sistemas.
- $T_2$ con los pesos $4,\dots,10$: primeros centros válidos $0$ a $5$, con su programa y con el de noviembre.
- Espacio de 14 puntos: «sin pila» para el primer centro en la copia pesada. Para la copia liviana la búsqueda no terminó, tampoco con el programa de noviembre.

### 4. Agregado después de la segunda ronda

El autor agregó un dato al §6 y al control: el tamaño del primer prefijo malo y los últimos puntos que fallan. El segundo revisor no lo vio. Su cuenta de 246 y 1674 coincide con un dato que ese revisor sí repitió en la primera ronda: el punto aislado de rango 7 u 8. La tercera ronda revisó ese agregado.

## Tercera ronda: Conjetura M

19 de diciembre de 2026. Otro revisor independiente: Claude Opus 5.5 (Anthropic), en una instancia nueva. Revisó solo lo agregado al §8: la Conjetura M, sus datos, sus consecuencias, sus antecedentes y la Pregunta de paridad. No leyó los controles del autor ni sus registros. Escribió sus programas desde las definiciones de la nota. Sus programas no están en el repositorio.

### 1. Dictamen

**Correcto con cambios.** Las deducciones a mano no tienen hueco. Todos los datos que el revisor comprobó coinciden con la nota. Faltaban antecedentes.

### 2. Objeciones y correcciones

- **M1.** «Colineal» es ambiguo: con rectas de dos puntos, todo par de puntos es colineal. *Corrección:* la Pregunta de paridad dice ahora «está en una terna con cada uno de los demás puntos» y define la cima llena.
- **M2.** En la consecuencia 2 faltaba decir que los rótulos bajan en 1 y que $\preceq$ solo depende de su orden. *Corrección:* agregado.
- **M3.** Faltaba un antecedente de la conjetura: ULTIMO_PUNTO_LIBRE, §4, Parte 2 y el párrafo que sigue a su Parte 7. *Corrección:* la nota los cita y presenta la conjetura como la forma de un lado de ese patrón.
- **M4.** Faltaba un antecedente de la Pregunta Z: la lectura de la Parte 2 de esa nota. *Corrección:* citado.
- **M5.** Faltaba el dato de R3B, §11: en 252 órdenes el más liviano falla. M0 pide que ahí sirva el más pesado. *Corrección:* citado. El dato completo de 9 puntos de la nota lo da. Nadie repitió esos 252 órdenes con el programa de R3B.
- **M6.** Faltaba aclarar que el primer centro de Pa no es el punto más pesado. *Corrección:* aclarado. R9 y la regla de dos candidatos difieren en el primer candidato.
- **M7.** El dato del ejemplo de 10 puntos figuraba como prueba suelta. El revisor lo confirmó. *Corrección:* la nota lo dice.
- **M8.** La Pregunta de paridad figuraba como nueva sin más. Es la forma de un lado de la Conjetura L. *Corrección:* «nueva en el modelo de un lado». La nota cita también la Conjetura L′.
- **M9.** El formato de las listas no estaba documentado. *Corrección:* el §9 lo describe.

### 3. Comprobado por el revisor

A mano:

- La mitad «solo si» de la conjetura.
- Las consecuencias 1 y 2.
- Las dos implicaciones de la Pregunta de paridad.
- Las citas del Lema A, la regla estrella, la Conjetura L, la excepción de 10 puntos, R9 y «ningún rango fijo».
- Búsqueda en el repositorio: no halló otra nota con la regla de dos candidatos ni con la paridad en el modelo de pesos casi iguales.

Con programas propios:

- Plano de Fano, 30 rotulados: 27 con pila en el orden puro; mínimo de 5 últimos puntos buenos.
- Lista de 7 puntos: 6 sistemas sin pila en el orden puro, $k=7$ en los 6, últimos puntos buenos $0$ a $5$, cima llena en los 6.
- Lista de 8 puntos: 15 sistemas, $k=7$ en los 15, últimos puntos buenos $0$ a $6$ en los 15.
- Sistema de 10 puntos de la Conjetura L: el orden puro tiene pila; falla solo el último punto $0$.

Sin comprobar por este revisor:

- Las cifras 1920, 246 y 1674 de 9 puntos, y la cima llena con 9 puntos. Su corrida de la lista de 9 puntos no terminó en el tiempo dado. El revisor de la segunda ronda sí repitió los últimos puntos buenos de los 1920 sistemas, con la pila D.
- El sorteo de 10 a 12 puntos. Depende solo del control del autor.

### 4. Segunda pasada de la tercera ronda

El autor aplicó M1 a M9 y agregó tres textos al §8: la consecuencia 3, la observación sobre el rango del último punto y el Hecho 5. El mismo revisor los leyó.

**Dictamen: correcto con cambios menores.** M1 a M9 quedaron bien aplicadas. Los tres agregados son correctos.

- **M10.** Consecuencia 3: «con ternas cualesquiera» admitía ternas nuevas entre puntos viejos. Entonces la restricción a los puntos viejos ya no es $T$. *Corrección:* la nota pide ternas nuevas que pasan por el punto nuevo y aclara el corrimiento de rótulos.
- **M11.** «Con $z$ primero en todas las disposiciones no hay ganancia» vale solo si $z$ es un punto aislado. *Corrección:* la nota lo pide.
- **M12.** El dato de 9 puntos que cubre los 252 órdenes de R3B es de la pila de un lado. R3B usa la pila D. *Corrección:* la nota dice que las respuestas coinciden y cita el §6.

Comprobado a mano por el revisor: la consecuencia 3, paso por paso; la observación; el Hecho 5, con sus tres casos, el caso de $P'$ vacío y la forma equivalente de $\preceq$. Solo hace falta que $z$ sea más liviana que $g$, y eso vale porque $g$ es letra de la palabra nueva. La frase «con $z$ último en todas, tampoco» es correcta.

Comprobado con programa propio: el Hecho 5 contra la definición del §3, en 300 000 casos al azar, con los tres casos por igual. Sin discrepancias.

Agregado después de esta pasada, sin revisar: una línea de exploración sobre reglas fijas de orden de bloques (§8).

### 5. Tercera pasada de la tercera ronda: Proposición 3 y dato de B₃

19 de diciembre de 2026. El autor agregó la Proposición 3 al §8 y un párrafo sobre el sistema de Steiner de 13 puntos al §9 de [PEGADOS_Y_DOMINANCIA](PEGADOS_Y_DOMINANCIA.md). El mismo revisor los leyó. No leyó los controles nuevos ni sus registros.

**Dictamen: correcto con cambios menores.** La reducción de la Proposición 3 es correcta. La lectura de la nota del 28 de noviembre, §14.3, también.

- **O14.** «La Pregunta de paridad dice que no existen.» Es una pregunta, no un enunciado. *Corrección:* «Una respuesta afirmativa a la Pregunta de paridad diría que no existen.»
- **O15.** «Usa solo los que contienen un sistema malo de 9 puntos al quitar un punto.» Era impreciso. *Corrección:* la nota separa la parte (a), que quita el punto más pesado, y la parte (b), que quita el punto nuevo.

Comprobado a mano por el revisor:

- Parte (a). La restricción $T$ a los puntos $0$ a $8$ no tiene pila y su primer prefijo malo es el mismo. Las ternas nuevas pasan por el punto $9$ y dan pares libres disjuntos. Cada sistema sale una sola vez. Con $k\le9$ vale $\min(k,n-1)=k$.
- Parte (b). Es la misma reducción con el punto nuevo de rango $f<k$. La cuenta $15\,393\cdot7+49\,285\cdot9=551\,316$ coincide.
- Las cuatro frases de la lectura. La tercera depende de que la lista de 9 puntos esté completa.
- La lectura «sin certificado de una hoja con ningún primer centro» como «ningún último punto da pila de dominancia». El registro de noviembre tiene ese rotulado como único caso con cortes. El programa de noviembre prueba todos los primeros centros antes de cortar.

Comprobado con programa propio del revisor:

- Los sistemas de 9 puntos con prefijo de 7 puntos malo son 246. Sus conjuntos de pares libres disjuntos suman 15 393. Coincide con la parte (a) para $k=7$.
- Rotulado 1 del sistema de Steiner de 13 puntos: ningún último punto da pila de dominancia; los 13 dan pila de un lado; el orden con el 8 antes del 7 tiene pila de dominancia; de los 144 órdenes con un punto movido, 10 la tienen.

Corridas que lanzó el autor con el programa del revisor, sin cambiar su lógica:

- Proposición 3, muestra de 200 líneas de la lista de 9 puntos. La corrida del revisor no terminó en su tiempo. El autor la repitió con una línea de salida por sistema. Dio 37 sistemas malos de 9 puntos, todos con $k=9$. Parte (a): 1149 sistemas de 10 puntos, sin fallas. Parte (b): 10 341 sistemas, sin fallas. Un sistema con $k=7$ quedó sin decidir: el buscador del revisor pasó su tope de 20 segundos.
- Rotulado 2 del sistema de Steiner de 13 puntos: ningún último punto da pila de dominancia; ninguno de los 144 órdenes con un punto movido la da; el orden con dos puntos movidos sí.

Sin comprobar por el revisor:

- Las cifras completas de la Proposición 3: 64 678 y 551 316. Dependen del control del autor.
- La búsqueda de pilas en los sistemas con $k=7$. De ellos el revisor solo repitió las cuentas.
- Que el sistema del registro de noviembre sea el sistema cíclico de la nota. El resultado coincide con ese sistema.

### 6. Cuarta pasada de la tercera ronda: Hecho 6

19 de diciembre de 2026. El autor agregó al §6 el Hecho 6, su corolario y su lectura. El mismo revisor los leyó. No leyó el control nuevo ni su registro.

**Dictamen: correcto con cambios.** Las pruebas de (b) y (c), las tres variantes y los dos puntos del corolario no tienen hueco. Dos frases de la lectura pedían corrección.

- **O16.** «T3-D, en la forma de un lado y en la de dominancia, se reduce a sistemas sin puntos aislados.» Con la dominancia, «algún último punto da pila» ya es falso con 9 puntos. *Corrección:* la nota habla solo de la forma de un lado. Con la dominancia, el caso (a) reduce la Pregunta B₃.
- **O17.** «El corolario da los que ya eran buenos en el plano solo.» El corolario habla de pilas sin pesos y el dato citado usa pesos numéricos. *Corrección:* la nota cita la variante con pesos fijos del caso (c).

Comprobado a mano por el revisor:

- Caso (b). El peso de $z$ no interviene.
- Caso (c). Los bloques de las palabras nuevas. Los prefijos de la disposición de $z$: no falta ninguno, porque los bloques tienen a lo sumo dos letras. El peso se usa solo en el tipo 2.
- Las variantes de dominancia y de pesos fijos.
- El corolario, con todos los casos del lugar de $z$. El peso de $f$ no importa.
- «La recíproca es falsa».
- Novedad: no halló el hecho en el repositorio. Antecedentes parciales: el Hecho 4, una frase del §7 de PEGADOS_Y_DOMINANCIA sobre puntos aislados más pesados, y una frase de otro problema en `avances-2026-12-05/homogeneo`.

Comprobado con programa propio del revisor:

- Corolario, punto 1: todos los sistemas rotulados de 5 y 6 puntos, todo último punto bueno y todo rango de $z$. Son 12 162 casos con la pila de un lado y 12 162 con la de dominancia. Sin fallas.
- Corolario, punto 2: 2053 casos con cada tipo de pila. Sin fallas.
- La hipótesis de peso de (c) hace falta. Con $z$ en el medio y más liviano que algún punto anterior, la pila se pierde en 7888 de 30 015 órdenes. Ejemplo mínimo: la terna $\{3,4,5\}$ y $z=0$. El autor lo agregó a la nota y al control.

Sin comprobar por el revisor:

- La construcción de la prueba, transición por transición, con programa. La revisó a mano.
- La Pregunta G1 y sus datos. El autor la agregó después de esta pasada. Depende solo del control del autor.

### 7. Quinta pasada de la tercera ronda: Hecho 7 y Proposición 4

19 de diciembre de 2026. El autor agregó al §6 el Hecho 7 (hilos) y la Proposición 4. El mismo revisor los leyó. No leyó el control nuevo ni su registro.

**Dictamen: correcto con cambios menores.** Las dos pruebas cierran a mano.

- **O18.** «Vale igual con la pila de dominancia.» El hilo debe ser de dominancia. *Corrección:* la nota lo dice.
- **O19.** A la prueba de la Proposición 4 le faltaba el caso en que $b$ es el último centro. *Corrección:* la nota dice que la prueba termina en la transición de $z$ a $b$.
- **O20.** En la primera situación del orden por peso, $a$ debe ser distinto de $f$. *Corrección:* la nota lo dice.

El revisor pidió además aclarar que los dos servidores a la vez son la obstrucción de la construcción y no de la pregunta. La nota lo dice.

Comprobado a mano por el revisor:

- Hecho 7. El prefijo vacío y el total como miembros de un hilo. Los cuatro casos entre centros posteriores, con los tamaños. Los cuatro casos de la transición de $z$ al centro siguiente, sin casos faltantes. El caso «$z$ va primero». La variante de dominancia. La frase «en cualquier orden»: se usan las dos letras de cada pareja y la hipótesis de peso alcanza.
- Proposición 4. La letra $a$ es suelta en $D_b$. La transición de $z$ a $b$ con la pareja $[z\,a]$. La transición de $b$ al centro siguiente. Las dos situaciones del orden por peso.
- Novedad: «hilo» y «servidor» no aparecen con este sentido en otra nota del repositorio.

Sin comprobar por el revisor:

- Ningún control con programa propio. Su verificador decide si hay pila y no devuelve las disposiciones. Las construcciones dependen del control del autor.
- El dato de 8 puntos de la Pregunta G1. Depende solo del control del autor.
- La forma pura de G1 y su dato de 9 y 10 puntos. El autor los agregó después de esta pasada. Dependen del control del autor y de la lista de 9 puntos.

### 8. Sexta pasada de la tercera ronda: Hecho 8

19 de diciembre de 2026. El autor escribió un borrador del Hecho 8. El mismo revisor lo leyó. No leyó el control del autor ni su registro.

**Dictamen: correcto con cambios menores.** La prueba cierra a mano en sus tres casos.

- **O21.** «Ninguno se deduce del otro» era falso: el Hecho 8 implica el lema previo de pesos. *Corrección:* la Lectura lo dice.
- **O22.** «La construcción es la misma» no era exacta respecto del Lema F. *Corrección:* la nota cita ahora el Lema F′, que tiene esas disposiciones. Ver la aclaración de abajo.
- **O23.** El caso sin pareja es la construcción del Hecho 6 (b). *Corrección:* la nota lo cita.
- **O24.** Faltaba «rectas de tres puntos». *Corrección:* la nota lo dice.
- **O25.** La hipótesis de peso se puede debilitar: basta una letra de la pareja más liviana que $g$. El revisor dio la disposición y la cuenta. *Corrección:* la nota usa la hipótesis débil y agrega el caso.
- **O26.** El ejemplo de la terna $123$ es un caso del corolario de PEGADOS, §6. Falla también $B=2\;1$. *Corrección:* la nota lo dice.
- **O27.** La consecuencia 4 usa el orden con último punto $f$ y el encabezado decía «orden puro». *Corrección:* el encabezado nombra los dos órdenes.
- **O28.** La consecuencia 3 no es un caso de la forma pura de G1: G1 excluye al punto más pesado. *Corrección:* la nota dice «análogo».
- **O29.** Faltaba un ejemplo con dos parejas. *Corrección:* la nota trae las ternas $014$ y $234$.

Aclaración del autor, posterior a la pasada. El borrador citaba solo el Lema F de ULTIMO_PUNTO_LIBRE. El autor halló después el Lema F′ de DOS_NUCLEOS, §7. Tiene la misma hipótesis débil y las mismas disposiciones, con pesos. La nota presenta ahora el Hecho 8 como el Lema F′ con dominancia. El revisor no leyó esa cita ni el caso $y>g$ en su redacción final.

Comprobado a mano por el revisor:

- Los tres casos de la prueba, con el prefijo vacío y el total. La disposición $A$ respeta los bloques.
- El ejemplo de la terna $123$ con el orden $1,2,0,3$. El ejemplo de las ternas $014$ y $234$.
- Las cuatro consecuencias se deducen.
- La cuenta de O21: dominancia implica compatibilidad con todo peso compatible con los rótulos.

Comprobado por el revisor con un programa propio:

- Los 26 sistemas de 5 puntos con todos sus órdenes. Los 271 sistemas de 6 puntos con el orden puro y 8 órdenes al azar.
- Con la hipótesis del borrador: 42 207 pares de transición y disposición $B$. Todos tienen una $A$ de dominancia. La disposición del borrador sirve en todos.
- Con la hipótesis débil de O25: 4624 pares, todos con una $A$.
- Con las dos letras más pesadas que $g$: 4704 pares, ninguno con una $A$.

Sin comprobar por el revisor:

- Las consecuencias 2 a 4 sobre listas de sistemas malos.
- Órdenes arbitrarios con 6 puntos fuera de la muestra. Sistemas de 7 puntos o más.
- El control del autor y su registro.

### 9. Séptima pasada de la tercera ronda: corolarios C y D con dominancia

19 de diciembre de 2026. El autor escribió los corolarios C y D con dominancia. El mismo revisor leyó el enunciado y el texto final del Hecho 8, con la cita del Lema F′. No leyó el control del autor ni su registro.

**Dictamen: correcto con cambios menores.** No halló el enunciado escrito antes.

- **O30.** A la prueba le faltaba el inicio de la inducción. *Corrección:* la nota nombra las palabras de $p_1$ y de $p_2$.
- **O31.** Faltaba decir por qué el orden del Corolario D sirve con todo rotulado. *Corrección:* la nota dice que ese orden no depende de los rótulos.
- **O32.** El corolario implica el Corolario D. *Corrección:* la nota lo dice.
- **O33.** Faltaba el contexto: el Teorema F de la nota de arreglos ya cubre el objetivo final en los sistemas acíclicos, sin pilas. *Corrección:* la nota lo cita.

Comprobado a mano por el revisor:

- La deducción desde el Hecho 8 y desde la prueba del Corolario D.
- Una pila de dominancia solo pide una disposición por palabra y transiciones de dominancia entre centros seguidos.
- La frase sobre la Pregunta B₃ es correcta tal como B₃ está enunciada.
- Búsqueda de duplicados: «acíclic», «cierre», «cierra», «árbol» y «bosque» en todas las notas del repositorio.

Comprobado por el revisor con un programa propio:

- 400 sistemas acíclicos al azar de 6 a 9 puntos, con 1015 ternas, rotulado al azar y el orden del Corolario D. Los 400 tienen pila de dominancia, con búsqueda exhaustiva por transición.

Sin comprobar por el revisor:

- Sistemas acíclicos de 10 puntos o más. Su generador da pocas ternas por sistema.
- La prueba del Teorema F. Leyó solo el enunciado.
- El control del autor y su registro.

### 10. Octava pasada de la tercera ronda: Proposición 5

19 de diciembre de 2026. Un subagente de exploración halló la Proposición 5 y su prueba. El autor la releyó y escribió un borrador. El mismo revisor lo leyó. No leyó el control del autor ni su registro.

**Dictamen: correcto con cambios menores.** Las cuatro cuentas con centro anterior $z$ cierran a mano.

- **O34.** El Hecho 7 pide $z$ aislado y acá no lo es. Sus cuentas entre centros posteriores solo usan que $z$ es letra suelta. *Corrección:* la prueba lo dice.
- **O35.** Faltaba decir que los prefijos de $A$ están encajados, y el caso $j=\alpha$. *Corrección:* la prueba lo dice.
- **O36.** «Si el hilo es de dominancia» sobraba: en una pila de dominancia los servidores se eligen de dominancia. *Corrección:* la nota lo dice así.
- **O37.** En la lectura con último punto $f$ faltaba $a\ne f$. *Corrección:* la nota lo dice.
- **O38.** Faltaba el caso en que $c$ es el último centro. *Corrección:* la prueba lo dice.

Comprobado a mano por el revisor:

- Los prefijos de la disposición de $z$. Las inclusiones entre $U_j$ y $Q$. Las cuatro cuentas. La variante de dominancia. La lectura con último punto $f$.

Comprobado por el revisor con un programa propio:

- Sistemas de 5 y 6 puntos con órdenes al azar. Son 19 080 pares de disposiciones, con 19 080 transiciones de $b$ a $z$, 27 600 de $z$ a $c$ y 59 182 posteriores. Sin fallas. El control es local, con hilos de un paso.

Sin comprobar por el revisor:

- Pilas completas. Todos los órdenes de 6 puntos. El caso sin «$a$ va antes que $b$».
- El revisor dio un ejemplo sin la hipótesis de peso: la terna $124$ con el orden $2,3,4,1,0$, $B=2\;3$ y $A=2\;3\;4$. El autor lo repitió con su control. Con la pila de dominancia, ninguna extensión conserva las dos disposiciones. Con la pila de un lado hay cinco. La nota no lo incluye.
- El control del autor y su registro.

### 11. Novena pasada de la tercera ronda: Pregunta D2 y reducción de G1

19 de diciembre de 2026. El autor escribió la Pregunta D2 y la reducción de G1 a los sistemas malos mínimos. El mismo revisor leyó el borrador. No leyó el control del autor ni su registro.

**Dictamen: correcto con cambios menores.** Los cuatro casos de la reducción cierran a mano.

- **O39.** El caso 3 no decía qué parte del Hecho 6 usa. *Corrección:* la nota cita el Hecho 6 (a) o (c).
- **O40.** El caso 1 no decía por qué $U$ es prefijo de $S\setminus z$. *Corrección:* la nota lo dice y cita el Lema A.
- **O41.** El caso 4 no decía que $U$ es malo mínimo. Con D2 tampoco ocurre el caso 3. *Corrección:* la nota dice las dos cosas.
- **O42.** La Lectura usaba la letra $b$ sin definirla. La Proposición 4 cubre un subcaso. *Corrección:* la nota define la terna y cita la Proposición 4.
- **O43.** La nota ya tenía la reducción como dato de 10 puntos. *Corrección:* la nota lo dice.

Comprobado a mano por el revisor:

- Los cuatro casos. La deducción de la Lectura. Búsqueda de duplicados: «malo mínimo», «grado mínimo» y «dos ternas».

Comprobado por el revisor con un programa propio:

- El plano de Fano rotulado del §5 es malo mínimo y todos sus puntos tienen grado 3.

Sin comprobar por el revisor:

- Las demás cifras de grado mínimo: los otros 5 sistemas de 7 puntos, los 1674 de 9 y los cinco de 11.
- El control del autor y su registro.

### 12. Décima pasada de la tercera ronda: forma equivalente de D2

19 de diciembre de 2026. El autor escribió la forma equivalente de D2 y su relación con la Pregunta Z. El mismo revisor leyó el borrador. No leyó el control del autor ni su registro.

**Dictamen: correcto con cambios menores.** Las dos direcciones de la equivalencia cierran a mano.

- **O44.** La vuelta citaba el Hecho 8 para el punto más pesado. No hace falta. *Corrección:* la nota trata todos los puntos igual y deja el Hecho 8 como observación.
- **O45.** La ida no decía por qué $U$ queda antes de $z$. *Corrección:* la nota lo dice.
- **O46.** Faltaba fijar que el sistema vacío es bueno. La forma da más que la Pregunta Z. *Corrección:* la nota dice las dos cosas.
- **O47.** Faltaba decir «sistema de ternas» y «con sus ternas». *Corrección:* la nota lo dice.

Comprobado a mano por el revisor:

- Las dos direcciones. El caso del punto más liviano. Que no choca con la Proposición 2 ni con el ejemplo del plano de Fano más un punto liviano.

Comprobado por el revisor con un programa propio:

- El plano de Fano rotulado del §5 con un punto podado: 24 sistemas, todos con pila de un lado.

Sin comprobar por el revisor:

- Los 235 sistemas de 11 puntos de la Parte 3 del control.

### 13. Dato sin revisión: prueba dirigida de D2 con 10 puntos

19 de diciembre de 2026. La prueba dirigida de D2 con 10 puntos es posterior a la décima pasada. Ningún revisor leyó ese párrafo ni repitió el dato. El control `control_d2_diez.py` y su registro son del autor.

### 14. Actualización de la tabla de la raíz

19 de diciembre de 2026. Alan autorizó actualizar la fila «Conjetura T3 (regla R1, primer centro libre)» del `RESULTADO.md` de la raíz. La fila decía «Abierta». Ahora dice «falsa con 14 puntos» y cita la Proposición 0. El cambio no agrega matemática. Copia el estado de la Proposición 0, que pasó por la segunda ronda (objeción O9). Ningún revisor leyó la fila nueva. Las notas de noviembre conservan su texto fechado.

### 15. Ejemplo de la punta

19 de diciembre de 2026. En el §6 se aclaró que la terna 345 ya usa el par 34 del ejemplo. El ejemplo de reemplazo con par libre y su revisión están en [Hilos simultáneos](HILOS_SIMULTANEOS.md) y su [informe](REVISION_HILOS_SIMULTANEOS.md). Ningún humano revisó este texto.

### 16. Recorrido directo de G1 con nueve puntos

19 de diciembre de 2026. Se repitió el dato de la exploración desde el programa público, con seis procesos y sin lista. Es otra verificación del caso de nueve puntos. Se reutiliza el motor de búsqueda de esta nota. Ningún revisor independiente repitió este recorrido directo para la entrada nueva del §6. La cifra de 114 pares de la forma pura se refiere a una subfamilia y sigue proviniendo del control con lista. Ningún humano revisó este texto.
