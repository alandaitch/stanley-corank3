# Revisión de «La cima en tres ternas con dos parejas en el medio»

*23 de diciembre de 2026. Claude Opus 5.5 (Anthropic), revisor independiente, a pedido de Alan Daitch. Ningún humano revisó este texto.*

Nota revisada: [TRES_TERNAS_DOS_EN_EL_MEDIO.md](TRES_TERNAS_DOS_EN_EL_MEDIO.md). Escribí mi programa desde las definiciones de la nota y del puente, §3 y §4. Abrí el registro y el control del autor al final. Fue después de mi cómputo y de mi juicio.

## 1. Veredicto

- No hallé errores graves. No hallé contraejemplos.
- Las pruebas a mano cierran. Son la Proposición J, las reducciones de K, K′ y Q, y la Consecuencia Z.
- Rehíce por cómputo todo lo pedido. Toda cifra coincide con la nota y con el registro.
- Hay tres hallazgos medios y siete menores.
- El medio más visible está en el Resumen: el Lema K′ pierde una hipótesis necesaria.
- La nota puede entrar al repositorio con esas correcciones.

La nota no prueba la conjetura de Stanley. No descarta la cima en tres ternas.

## 2. Hallazgos

**H1 (medio). El Resumen del Lema K′ omite una hipótesis necesaria.**

- *Lugar.* Resumen, punto del Lema K′.
- *Qué pasa.* El Resumen no dice «$n$ fuera de las parejas del medio». Tampoco dice $|L|\le8$.
- Sin esa hipótesis, el enunciado es falso. La Proposición J da contraejemplos para todo $c\ge6$.
- Ejemplo con $c=6$: $W_5=\{1,3\}\{2,4\}$, $W_6=\{0,5\}\{1,2\}\{3,4\}$ y $C=1\,0\,3\,2$.
- En esa $C$, la pareja $\{1,3\}$ va entera antes que la letra 2. $C$ es una falla.
- Mi modo `kpn` cuenta esas fallas con $n$ en el medio. Con $c$ de 6 a 10 son 44, 604, 664, 5656 y 14 544.
- *Corrección.* Escribir en el Resumen «con $n$ fuera del medio y $|L|\le8$». Decir en el §3 que la hipótesis es necesaria, por la Proposición J.

**H2 (medio). Las partes 3 y 10 del registro salen de un programa no publicado.**

- *Lugar.* §9, «Versiones»; registro, partes 3 y 10.
- *Qué pasa.* La parte 3 da las bases de K y K′, y la de Q sin testigo. La parte 10 da la base de (b) con $c=11$.
- Las dos corrieron solo con la versión anterior del control. Esa versión no está en la carpeta.
- La carpeta no tiene historia de git. Entonces el lector no puede comprobar «El código de las otras partes no cambió».
- *A favor.* Comparé las órdenes del registro entre sí. Siete partes corrieron con las dos versiones: 1, 2, 4, 5, 7, 8 y 9. Dan la misma salida, salvo los tiempos.
- La parte 6 conserva su primer ejemplo y agrega el segundo. La parte 11 da la misma salida en la tercera y en la cuarta orden.
- Mi programa, independiente, reproduce toda cifra de las partes 3 y 10 (§4).
- *Juicio.* Es aceptable como estado provisorio, porque la nota lo dice. No alcanza como registro final de una base que usa la Consecuencia Z.
- *Corrección.* Correr `./control_medio_doble 3 10` con la versión final. Agregar la salida al registro como quinta orden.
- Comparar con `diff` contra las dos primeras órdenes, sin las líneas de tiempo. Costo: unos 39 minutos de procesador, unos 10 de reloj con 4 hilos.
- *Alternativa.* Guardar la versión anterior junto a la final. Publicar el `diff` entre las dos.

**H3 (medio). Antecedentes sin citar.**

- *Lugar.* §2, §6 («Antecedente») y §7, segundo punto.
- *Primero.* Es la [revisión de Dos parejas en el medio](REVISION_DOS_PAREJAS_EN_EL_MEDIO.md), §4.9. Ya contó fallas de dos pasos con tres parejas en $W_c$.
- Da 270 compatibles con $c=6$ y 6604 con $c=7$. Con tres parejas en $W_{c-1}$ y $c=7$ da 376.
- Esas cifras cierran con las de la nota: $270=92+140+38$ y $6604=1620+3204+1404+376$.
- El 92 y el 1620 son de una pareja en el medio. Esa revisión los da.
- Mi programa parte el 376: 316 sin parejas en $W_5$, como en el §2, y 60 con una.
- *Segundo.* Es la [revisión de Tres pasos con una pareja abajo](REVISION_TRES_PASOS_UNA_PAREJA.md), §4.4. Contó fallas con tres parejas en $W_c$ y a lo sumo dos en $W_{c-1}$. Usó $c$ de 6 a 8.
- Esa revisión dice además «no hallé ninguna con $c=7$ ni con $c=8$». Habla de tres pasos con tres parejas en $W_c$.
- La nota dice «Lo nuevo acá es el recorrido con $c=7$ y $c=8$». Lo nuevo es el desglose, no la ausencia.
- *Tercero.* [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §7 (b), ya da este caso con $c=6$.
- Su ejemplo es $W_5=\{0,2\}\{3,4\}$ y $W_6=\{0,3\}\{1,5\}\{2,4\}$. Esa ventana tiene ocho de las 28 excepciones del §6.
- *Cuarto.* El segundo ejemplo del §7 sale de [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7. Es su $C$, con $\{7,8\}$ agregada a la cima.
- [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md), §6, ya da sus cuatro continuaciones. [El criterio del esqueleto](CRITERIO_DEL_ESQUELETO.md), §7, repite el ejemplo.
- La nota cita Once puntos solo por la excepción.
- El otro ejemplo de Once puntos es $C=1\,2\,5\,6\,3\,4\,0\,7$ con $\{1,4\}\{5,6\}$. Reaparece en cinco ventanas de la parte 3.
- *Corrección.* Citar los cuatro antecedentes. Decir qué es nuevo en cada caso. No hay contradicción.

**H4 (menor). Una frase falsa en «Por qué contamos fallas».**

- *Lugar.* §1, párrafo «Por qué contamos fallas».
- *Qué pasa.* Esta frase es falsa: «Una $C$ muerta no es el final de una pila».
- Una pila del prefijo $0,\dots,c-2$ puede terminar en una $C$ muerta.
- La razón correcta usa el prefijo $0,\dots,c-1$, que es bueno. Una pila suya sin el último paso termina en una $C$ con continuación.
- Si $M$ es malo, esa $C$ es una falla.
- Ninguna prueba usa la frase. La Consecuencia Z no la necesita: los lemas dan cadena a toda $C$.
- *Corrección.* Reemplazar las dos últimas frases del párrafo por ese argumento.

**H5 (menor). «Qué falta» exagera lo que cubre (b).**

- *Lugar.* §5, «Qué falta».
- *Qué pasa.* Dice «El punto 1 no cubre $|L|=9$ ni $|L|=10$, salvo con (b)». Con (b) se cubre $|L|=9$, no $|L|=10$.
- *Corrección.* Escribir: «El punto 1 no cubre $|L|=10$. Con $|L|=9$ cubre solo la condición (b).»

**H6 (menor). «Otras ventanas» resume mal un hueco.**

- *Lugar.* §4, «Otras ventanas», tercer punto.
- *Qué pasa.* Dice «En los huecos intermedios depende de la ventana».
- En el hueco 1, las 11 ventanas conservan fallas. Depende de la ventana en los huecos 2 y 3: conservan fallas 6 y 5 de 11.
- El registro, parte 7, ya da esas cifras. Mi programa da las mismas, ventana por ventana.
- *Corrección.* Escribir las cifras de los tres huecos intermedios: 11, 6 y 5.

**H7 (menor). Redacción de la Proposición J.**

- *Lugar.* §4, Pasos 2 y 3.
- *Qué pasa.* El título del Paso 2 dice «empieza justo antes de $y$». La prueba da $l_2=r-1$.
- Entonces la segunda pareja de $E$ ocupa los lugares $r$ y $r+1$. El lugar $r$ es el de $y$ en $B$.
- Paso 3: el umbral $m$ pide en $Q_1$ una letra de peso $m$ o más. Puede ser $m$, $n$ o $g$.
- El punto anterior ya descarta $\{y,g\}$. Entonces la conclusión $Q_1=\{m,n\}$ vale.
- *Corrección.* Titular el Paso 2: «la segunda pareja de $E$ ocupa los lugares $r$ y $r+1$». Nombrar $g$ en el Paso 3.

**H8 (menor). Resumen y «De qué depende».**

- *Lugar.* Resumen, punto del Lema K; §8.
- *Qué pasa.* El Resumen dice «cuatro condiciones de peso». La (c) no es de peso: habla de letras compartidas.
- La tabla del §8 da la herencia solo para el §6. El Lema Q también la usa: «Partir» y «Volver» son ese argumento.
- *Corrección.* Decir «cuatro condiciones sobre el medio y la cima». Agregar el §3 a la fila de la herencia.

**H9 (menor). El aviso de homónimos.**

- *Lugar.* §1, «Aviso de homónimos».
- *Qué pasa.* Nombra el «Lema N» y el «Lema M». Esta nota no los usa. Parece un resto de un borrador.
- Busqué los nombres de esta nota en la carpeta de las notas. No hallé homónimos.
- Fuera de esa carpeta hay homónimos de otros temas. «Lema K» está en `avances-2026-11-30/teorema-h-recta-maxima/`.
- «Lema Q-R» y «Lema QF» están en `avances-2026-11-30/` y en `avances-2026-12-02/`.
- *Corrección.* Quitar N y M del aviso. Decir que K, K′, Q, J y Z son nombres de esta nota.

**H10 (menor). Detalles del registro y del §9.**

- *Lugar.* §6, «Alcance de $c=8$»; §9; registro.
- *Primero.* La nota dice «una ventana de cada 12, con semilla 7».
- El control toma cada ventana con probabilidad 1/12, con `mt19937` y semilla 7. No es «una de cada 12».
- El registro no da esa regla. Entonces dos cifras de la nota no salen del registro: 12 y 7.
- *Segundo.* La tercera orden corre la parte 11. La primera versión no la tenía.
- El registro no muestra la compilación previa a esa orden.
- *Tercero.* El §9 dice «Con el argumento 10 u 11 hace esa parte». El programa acepta una lista de partes, como en la cuarta orden.
- *Corrección.* Escribir la regla de la muestra en la nota y en el registro. Agregar la compilación que falta. Decir que el programa acepta una lista.

## 3. Qué rehice a mano

**Proposición J.**

- La regla de la pareja sale de los tamaños. $B$ no tiene prefijo de $l+1$ letras.
- Entonces solo (i) sirve a $C_l$, y solo (ii) sirve a $C_{l+1}$.
- *Paso 1.* El umbral $a$ saca $a$, $b$ y $m$ de $C_l$. El umbral $y$ pone dos letras del núcleo en $C_{l+1}$.
- Entonces $y$ va primera entre $y$, $a$, $b$ y $m$.
- La inversión usa la forma simétrica. La hipótesis sobre $C$ es simétrica.
- *Paso 2.* Revisé los casos $l_2\ge r$ y $l_2\le r-2$. Todo prefijo que la prueba usa existe.
- *Paso 3.* Los umbrales $a$ y $m$ cierran. Dan $Q_1=\{m,n\}$, $Q_2=\{y,g\}$ y la contradicción.
- Las cinco ternas comparten a lo sumo un punto de a dos. El medio no está separado en las dos variantes.
- La cuenta $(c-2)!/2$ es correcta. Entre cuatro letras, $y$ queda en el interior en la mitad de los órdenes.
- La ventana no cumple (a), (b), (c) ni (d). Tiene $n$ en el medio. Entonces no contradice los Lemas K ni K′.

**Lema K.**

- Las cuatro condiciones dependen solo de las parejas y del orden de peso.
- El Lema de reducción cambia rótulos y conserva el orden.
- Entonces conserva las cuatro condiciones, $L$, la separación y la compatibilidad.
- La cima tiene al menos cuatro letras $z\le c-3$. Entonces $|L|\ge4$, y el caso final tiene $c\ge6$.
- El Lema P, punto 1, da continuación. Entonces «sin fallas» da cadena.
- Si la cima tiene la pareja $\{n,g\}$, la compatibilidad saca a $n$ del medio. Entonces vale (b).
- Ese es el «En particular» de la Consecuencia Z.

**Lema K′.**

- Un bloque con letras de las dos parejas iría antes y después de sí mismo. Entonces no existe.
- Partir y quitar genéricas conservan el orden de los bloques.
- Con $n$ fuera del medio, las cuatro letras del medio están en $C$.

**Lema Q.**

- Fuera de la excepción hay un testigo $z_0$. Al partir, $z_0$ puede quedar del lado de afuera.
- Si $z_0\notin L$, vale $a_2<z_0<b_2$. Razón: $a_2\in L$, y $b_2\in L$ o $b_2=n$.
- El Corolario del Lema H repone las otras genéricas. La lista partida tiene todos los prefijos de $C$.
- El Lema P, punto 2, da continuación fuera de la excepción. Entonces «sin fallas» da cadena.

**Consecuencia Z.**

- Cada punto niega una hipótesis o la conclusión de K, K′ o Q.
- Los lemas dan cadena a toda $C$. Entonces la prueba no necesita que $C$ tenga continuación.
- El prefijo $0,\dots,c-2$ es propio. Entonces es bueno.

**Uso de los antecedentes.**

- *Lema P.* El punto 1 sirve a K, K′ y J. El punto 2 sirve a Q.
- La nota lo aplica un paso más abajo: dos parejas en $W_{c-1}$ y listas de $W_{c-2}$. El enunciado de Once puntos, §7, lo permite.
- La excepción de la nota es la de Once puntos, §7. La letra $n$ no está en $C$, como $g$ allá.
- *Lema H y su Corolario.* Reponen genéricas más livianas que $n$ y $g$. Sirven al Lema Q y al Lema de reducción.
- *Lema de reducción.* Sirve a K y K′ tal como está enunciado.
- *Herencia.* Sirve al Lema Q y al alcance de $c=8$ del §6.
- *Forma simétrica.* Sirve al Paso 1 de la Proposición J. Invertir $C$, $B$ y $E$ no cambia las palabras.
- *Compatibilidad.* La Consecuencia Z la toma de los sistemas de ternas.

**Cota.** La cota $c-2\le2(i+j)$ de la decimoctava nota da $|L|\le10$. Con dos parejas en el medio, da $c\le12$.

## 4. Qué rehice por cómputo

Programa: [revisor.cpp](revision_tres_ternas_dos_en_el_medio/revisor.cpp). Registro: [registro.txt](revision_tres_ternas_dos_en_el_medio/registro.txt). El guion [correr_todo.sh](revision_tres_ternas_dos_en_el_medio/correr_todo.sh) rehace el registro.

*Método.*

- Para cada $B$, una programación dinámica sobre prefijos de $E$ decide si $B$ tiene continuación.
- Una tabla guarda, para cada prefijo de $C$, las $B$ que pueden servirlo.
- Una búsqueda en profundidad lee $C$ letra a letra. Poda una rama solo si todas sus listas tienen el mismo estado.
- Una función literal aplica la definición sin tablas: (i), (ii) y el orden de Gale en cada umbral.

*Validación.* El modo `valida` compara las dos funciones. No hay discrepancias.

| $c$ | parejas del medio | ventanas | listas comparadas |
|---|---|---|---|
| 6 | 2 | 30, todas | 720 |
| 7 | 2 | 1200, todas | 144 000 |
| 8 | 2 | 2250, una de cada 5 | 1 620 000 |
| 9 | 2 | 378, una de cada 100 | 635 040 |
| 7 | 3 | 120, todas | 14 400 |
| 8 | 3 | 957, una de cada 10 | 689 040 |
| 10 | 2 | 60, al azar | 360 |
| 11 | 2, con (b) | 12, al azar | 36 |

También comparé ventanas con cero y una pareja en el medio. Comparé además la continuación de cada $B$ y la poda.

*Casos finales (§2).* Coinciden las siete filas. Conté también las cerradas de $c=9$ y $c=10$: 10 102 472 y 100 411 496. Casi todas son muertas, como dice la nota.

*Separación.* Coinciden todas las celdas de cada $c$ con el registro. Sus sumas dan la tabla del §2.

*Bases de los lemas.* Todas coinciden con la nota.

| dato | mi cómputo |
|---|---|
| Lema K, $c=6$ a 10 | (a) 22 606, (b) 9604, (c) 3780, (d) 600, alguna 26 330 ventanas; 0 fallas |
| Lema K, (b), $c=11$ | 3840 ventanas; 1 393 459 200 listas, todas con cadena |
| Lema K′ | 48 884 ventanas; fallas en 111; 8102 listas; ninguna con una pareja antes que la otra |
| Lema Q, casos finales | 2, 106, 1228 y 4580, sin fallas; $c=10$: 5184 en 24 ventanas, 4416 fuera de la excepción, en 12 |
| Lema Q, testigo genérico | 2, 150 y 1959 ventanas; 0 fallas |
| Medio no separado, $c\le8$ | 8320 ventanas; toda cerrada es falla |

*Proposición J (parte 5).* Con $c$ de 6 a 9, las fallas son las listas del enunciado. Vale en las dos ventanas de cada $c$. Son 12, 60, 360 y 2520 por ventana. Con $c=6$, la función literal da lo mismo.

*§7, por fuerza bruta literal.*

- Primer ejemplo: 12 continuaciones, y ninguna sigue. Está fuera de la excepción. Los tres pares de la cima están separados.
- Segundo ejemplo: 4 continuaciones, y ninguna sigue. Está en la excepción. Vale (b).
- Con $c=9$, medio separado y un solo par separado arriba, hay 12 ventanas con falla.
- Variante de la Proposición I. Con $c=6$: 6 ventanas y 36 listas, todas fallas. Con $c=7$: 72 ventanas y 1728 listas, 960 con cadena.

*§4, otras ventanas (parte 7).* Coinciden las 165 cifras de la parte 7: 11 ventanas, 5 huecos y 3 cantidades de genéricas.

*§6, tres pasos, por definición literal.*

- Con $c=6$: 140, 82 y 0; 38, 76 y 28. Las 28 excepciones son las del registro, en el mismo orden.
- Con $c=7$: 3204, 4454 y 0; 1404, 7892 y 0. Con dos parejas en $W_5$ no hay fallas.
- No rehíce las filas de $c=8$.

*Ventanas con falla.* Son 288 con $c=9$ y 478 con $c=10$. En cada una, la función literal confirma una falla. También confirma una lista con cadena.

*Bases previas (parte 1).* S₃: 60 ventanas y 14 760 listas, sin cerradas. S₃′: 2358 ventanas y 14 973 984 listas, sin cerradas. Caso cruzado: 1572 ventanas, 20 con cerradas, 1808 cerradas. Coinciden con la decimoctava nota.

*Procesador.* Apple M4, con 4 núcleos de rendimiento y 6 de eficiencia. Usé a lo sumo 4 hilos. El registro final usó 298 s de procesador. Con las pruebas previas, el total fue de unos 11 minutos. No quedó ningún proceso abierto.

## 5. Comparación con el registro del autor

- Abrí `medio_doble.log` al terminar mi cómputo y mi juicio. Del control leí solo `main`, la función de tres pasos y un comentario.
- Toda cifra de la nota está en el registro o sale de sumar sus cifras. Faltan la regla y la semilla de la muestra (H10).
- Mis cifras coinciden con las del registro en todo lo que rehíce. Son las partes 1, 3 a 7, 10 y 11. También las partes 8 y 9 con $c\le7$.
- La parte 3 lista 24 ventanas con la hipótesis del Lema Q. Coinciden una por una, con sus fallas. Las 12 ventanas de la parte 11 también.
- La parte 2 del autor compara con la definición literal hasta $c=7$. Mi modo `valida` hace lo mismo con más casos.
- No corrí el control del autor.

## 6. Qué no cubrí

- Las filas de $c=8$ del §6. La fila de $c=8$ de la parte 9, que la nota no usa.
- La fuerza bruta literal completa con $c\ge9$. Ahí hay muestras y ejemplos.
- Las pruebas de los resultados citados: Lema P, Lema H, Lema de reducción, herencia y forma simétrica. Leí sus enunciados y su estado.
- Los antecedentes: los busqué con grep, por palabras y por ejemplos. No leí enteras todas las notas.
- El autor y el revisor son modelos de la misma empresa. Sus errores pueden coincidir.

*Búsquedas.* Usé `grep -rn --include='*.md'` en la carpeta de las notas y en el repositorio. Estos fueron los patrones:

- `'Lema K'`, `'Lema Q'`, `'Proposición J'` y `'Consecuencia Z'`;
- `'Tres parejas en'`, `'no hallé ninguna con'` y `'seis sistemas'`;
- `'0\\,2\\,5\\,6'`, para el ejemplo de Once puntos.

*Alcance de la nota.* Es correcto. Dice el modelo. Dice que no descarta la cima en tres ternas. Dice que no prueba la cima llena, la conjetura de Stanley ni la Conjetura A. Dice que no usa la Hipótesis U.
