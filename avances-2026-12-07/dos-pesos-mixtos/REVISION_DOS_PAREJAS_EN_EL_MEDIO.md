Revisión hecha por otra instancia de IA (Claude). Ningún humano revisó este texto.

# Revisión de «Dos parejas en el medio: la reducción a núcleos»

*22 de diciembre de 2026. Revisor: otra instancia de IA, Claude Fable 5.2 (Anthropic).*

Nota revisada: [Dos parejas en el medio: la reducción a núcleos](DOS_PAREJAS_EN_EL_MEDIO.md). Versión leída: 266 líneas y 28 649 bytes. Fue guardada el 22 de diciembre de 2026 a la 01:06:29. Su §9 dice «Pendiente». La nota no cambió durante la revisión.

## 1. Veredicto

- Los enunciados del cuerpo de la nota son correctos. Revisé diez.
- Son los Hechos 1, 2 y 3 y las Proposiciones L, M y N.
- Son también el Teorema B, la Consecuencia 13 y el Lema D.
- El décimo es el criterio del hilo.
- Las pruebas a mano son correctas. Las revisé paso por paso (§6.3).
- Probado a mano: los Hechos 1, 2 y 3, el Lema D y el criterio. También las reducciones.
- Asistido por cómputo: las bases de L, M y N. De ellas dependen el Teorema B y la Consecuencia 13.
- Datos: la tabla del §6, el dato de $c=11$ y el dato de tres pasos.
- Las citas son fieles. Son el Lema H, su corolario, el Lema H′ y (E1).
- Son también las Consecuencias 6, 9, 11 y 12.
- Repetí las bases de L, M y N con programas propios. Todas las cifras coinciden (§3.2).
- Repetí las tres proposiciones sin la reducción, hasta 8 letras. No hallé excepciones.
- El Teorema B vale en las 11 056 fallas publicadas, con $c=7$ a 10.
- Repetí por búsqueda directa las fallas de $c=7$, 8 y 9: 24, 216 y 1728.
- El dato de $c=11$ es correcto en lo que repetí. Hallé las tres ternas de palabras, con 32, 112 y 80 fallas.
- El ejemplo de $c=11$ es correcto. Tiene cuatro continuaciones. Las cuatro son muertas.
- El dato de tres pasos es correcto en las tres ternas de palabras.
- Son 385 560 disposiciones en cada una. Todas tienen cadena.
- No repetí el recorrido completo de $c=10$ ni el de $c=11$. Repetí esas dos filas de la tabla solo en parte (§3.3 y §5).
- Tres cifras difieren de las mías. Las tres tienen una causa de redacción (§3.1).
- Hago 14 objeciones: 3 medias y 11 menores. Ninguna es grave. Ninguna toca un teorema (§2).
- Objeción 1: el Resumen enuncia «Un enunciado falso» sin «en un sistema de ternas». Así falla desde $c=7$.
- Objeción 2: el Resumen enuncia el Hecho 2 sin «suelta en $W_c$». Así es falso.
- Objeción 3: «familia $F$» nombra 129 600 fallas. La familia $F$ publicada tiene 86 400.
- Los límites (a) a (f) son verdaderos. El límite (b) muestra menos de lo que dice (objeción 6).
- Hallé datos nuevos (§4). «Rodeada» sobra en la Proposición L: alcanza con $y\le c-3$.
- El Lema S′ vale con (H) (§4.4). Eso justifica el recorte a dos parejas del §8.
- La nota no contradice ningún dato publicado que yo haya comparado.
- Recomiendo corregir las objeciones 1 a 4 antes de publicar.
- No hay prueba general. La nota no afirma ninguna.
- La nota no prueba «la cima en tres ternas o más». Lo dice en su «Alcance».
- No revisé la nota siguiente ni su Teorema T″.

## 2. Errores y objeciones

No hallé errores graves. Ningún enunciado del cuerpo cambia.

| N.º | Gravedad | Lugar | Objeción |
|---|---|---|---|
| 1 | media | Resumen | «Un enunciado falso» está enunciado sin «en un sistema de ternas». Así falla desde $c=7$. |
| 2 | media | Resumen | El Hecho 2 está enunciado sin «suelta en $W_c$». Así es falso. |
| 3 | media | §6 | «Familia $F$» nombra 129 600 fallas. La familia $F$ publicada tiene 86 400. |
| 4 | menor | §6 | La cuenta de fallas reducidas de $c=11$ quedó incompleta. La nota lo avisa. |
| 5 | menor | §4 | La comprobación directa de L cuenta solo palabras con a lo sumo dos parejas. |
| 6 | menor | §4 y §7 (b) | La cifra 2266 no dice su unidad. Ningún ejemplo tiene letras pesadas. |
| 7 | menor | §6 y §8 | «Es el Teorema B» no justifica mirar solo palabras con dos parejas. |
| 8 | menor | §6 | La suma de control no está definida. Las 18 ternas de palabras no están listadas. |
| 9 | menor | Resumen y §4 | Los 13 casos de L no son núcleos. Los 427 casos incluyen los 91 núcleos. |
| 10 | menor | Resumen | Dos frases dicen más que el cuerpo: Consecuencia 13 y «las puntas». |
| 11 | menor | §5 | «Forma de una continuación» no cubre a $u$ o $v$ dentro de una pareja. |
| 12 | menor | §7 (a) | Ningún ejemplo muestra «otra letra liviana». Dos frases nombran mal los ejemplos. |
| 13 | menor | §3, §5 y §6 | Nombres repetidos: $M$, «núcleo» y «genérica». |
| 14 | menor | §2 y §6 | Faltan tres antecedentes. |

### Objeción 1 (media). El Resumen enuncia «Un enunciado falso» sin «en un sistema de ternas»

**Citas.**

- Resumen: «**Un enunciado falso (§6; dato).** «Ninguna falla de dos pasos tiene una pareja en $W_{c-2}$» vale hasta $c=10$. Es falso con $c=11$: hay 224 fallas con una pareja en $W_{c-2}$, todas en sistemas de ternas.»
- §1: «Las palabras son *abstractas*, salvo aviso.»
- §6: «en un sistema de ternas, ninguna falla de dos pasos tiene una pareja en $W_{c-2}$».
- §6: «Hay 224 fallas con una pareja en $W_{c-2}$ distinta de $\{u,v\}$.»

**Contraejemplo (publicado; lo comprobé con la definición literal).**

- $c=7$. $W_5$ tiene la pareja $\{0,1\}$. $W_6$ tiene $\{0,4\},\{1,5\}$. $W_7$ tiene $\{0,1\},\{2,3\}$.
- $C=[0\,1]\;2\;3\;4$ tiene cuatro continuaciones. Las cuatro son muertas (`ejemplos.py`).
- $C$ es una falla de dos pasos con una pareja en $W_{c-2}$. Vale (H).
- El ejemplo es de Pareja alta, §6.

**Cuentas (cómputo).**

- Con palabras abstractas hay fallas con una pareja en $W_{c-2}$ desde $c=7$.
- Son 8, 72 y 576, con $c=7$, 8 y 9 (`fallas.cpp`).
- La pareja es siempre $\{u,v\}=\{0,1\}$.
- Con $c=11$ conté 43 424 fallas con alguna pareja en $W_9$.
- Las conté en 45 pares de palabras (§4.7).
- De esas, 43 200 tienen la sola pareja $\{0,1\}$. Las otras 224 son las de la nota.

**Alcance.**

- El §6 enuncia bien. Pide «en un sistema de ternas» y cuenta las parejas «distinta de $\{u,v\}$».
- El Resumen omite las dos cosas. Con la convención del §1 dice algo falso.
- Las fallas con $\{0,1\}$ en $W_{c-2}$ ya estaban publicadas (objeción 14).

**Propuesta.** Copiá en el Resumen el enunciado del §6. Escribí «224 fallas con una pareja en $W_{c-2}$ distinta de $\{u,v\}$».

### Objeción 2 (media). El Resumen enuncia el Hecho 2 sin «suelta en $W_c$»

**Citas.**

- Resumen: «Quitar una letra suelta de una disposición muerta da una disposición muerta.»
- §2: «Sea $z$ una letra de $B$, suelta en $W_{c-1}$ y en $W_c$.»

**Contraejemplo (a mano y por cómputo).**

- $c=4$. $W_3$ no tiene parejas. $W_4$ tiene $\{0,1\}$ y $\{2,3\}$. $B=0\;2\;1$.
- $B$ es muerta. En $E=[0\,1]\;[2\,3]$ queda sin servidor el prefijo $\{0,2\}$. En $E=[2\,3]\;[0\,1]$ queda sin servidor el prefijo $\{0\}$.
- La letra 0 es suelta en $W_3$. No es suelta en $W_4$.
- Quito el 0 de las dos palabras. Su compañera, el 1, queda suelta arriba.
- Queda $B^-=2\;1$, con la pareja $\{2,3\}$ arriba. $B^-$ es viva: sigue $E^-=[2\,3]\;1$.
- Entonces quitar una letra suelta de $B$ no conserva «muerta».

**Cuentas (cómputo).**

- Tomé toda palabra $W_c$ y toda $B$ muerta.
- Tomé toda letra $z$ suelta en $W_{c-1}$ y con pareja en $W_c$.
- Con 3, 4, 5 y 6 letras son 6, 104, 8392 y 297 564 casos.
- Sin $z$ la disposición es viva en 6, 104, 7588 y 268 020 (`romper.cpp`, modo `hecho2`).

**Alcance.**

- El §2 pide las dos condiciones. Ahí el Hecho 2 es correcto.
- Las pruebas de L, M y N quitan solo letras fuera de la cima. Usan bien el Hecho 2.
- El Resumen omite la condición sobre $W_c$. Un lector entiende «suelta en $W_{c-1}$».

**Propuesta.** Escribí «Quitar una letra suelta en $W_{c-1}$ y en $W_c$».

### Objeción 3 (media). «Familia $F$» nombra dos familias distintas

**Citas.**

- §6, nota †: «El cuarto tiene las 129 600 fallas de la familia $F$.»
- §6, Lectura: «Con $c=11$, 129 600 fallas son de la familia $F$. Las otras 5592 están en 18 ternas de palabras.»
- §6, Lectura: «Con $c=10$ aparecen 144 fallas reducidas nuevas. [...] Son las fallas fuera de la familia $F$ de Once puntos, §7.»
- Once puntos, §7: «$W_{c-2}$ no tiene parejas» y «Son $8\binom{c-5}{2}(c-5)!$ casos».

**Argumento (a mano y por cómputo).**

- La familia $F$ publicada tiene 86 400 fallas con $c=11$: $8\cdot15\cdot720$.
- Las 129 600 de la nota son esas 86 400 y otras 43 200.
- Las otras 43 200 tienen la sola pareja $\{0,1\}$ en $W_9$. $C$ tiene el bloque $[0\,1]$.
- Esas 43 200 no son de la familia $F$ publicada. Tampoco son de sistemas de ternas.
- Mi cuenta directa da 86 400 y 43 200 (`once.cpp`, modo `familia`).
- Con $c=10$ pasa lo mismo: 9600 y 4800.
- Fuera de la familia $F$ publicada hay 4944 fallas abstractas, no 144.
- Las 144 son las fallas de sistemas de ternas fuera de $F$. Ahí la frase de la nota vale.
- La variante con el bloque $[0\,1]$ tiene $4\binom{c-5}{2}(c-5)!$ fallas: 8, 72, 576, 4800 y 43 200.

**Qué cambia.**

- Las cifras de la nota son coherentes con la unión de las dos familias.
- No son coherentes con la definición que la nota cita.
- Un lector que usa la fórmula de Once puntos halla 86 400 y no 129 600.

**Propuesta.** Definí la familia ampliada y dale otro nombre. O escribí «86 400 de la familia $F$ y 43 200 con el bloque $[0\,1]$».

### Objeción 4 (menor). La cuenta de fallas reducidas de $c=11$ quedó incompleta

**Citas.**

- §6, tabla: «832 †».
- §6: «† Cuenta de tres de los cuatro repartos. [...] Ahí la corrida con la opción `r` no había terminado al cerrar esta nota.»
- §6, Lectura: «El Lema D se comprobó en cada borrado: ninguna $C^-$ tiene una continuación viva.»

**Objeción.**

- La nota avisa que la cuenta está incompleta. Entonces 832 es una cota inferior en la nota.
- La frase sobre el Lema D no cubre todavía el cuarto reparto.
- Mi corrida propia cubre lo que falta (`once.cpp`, modo `familia 11`).
- Las 129 600 fallas del cuarto reparto tienen 518 400 letras genéricas. Todas son borrables.
- Ninguna de esas 129 600 fallas es reducida.
- Ningún borrado da una $C^-$ con continuación viva.
- Entonces las fallas reducidas son 832 entre las 135 192 fallas que tengo.

**Propuesta.** Terminá la corrida, o citá esta cuenta. Después quitá la marca †.

### Objeción 5 (menor). La comprobación directa de L cuenta solo palabras con a lo sumo dos parejas

**Cita.** §4: «Recorre toda palabra $W_{c-1}$ de hasta 8 letras, con letras quitables y con otras parejas. Con 8 letras comprueba la Proposición M en 3 704 400 disposiciones, la L en 131 664 y el punto 1 de la N en 469 056.»

**Objeción (cómputo).**

- Con 8 letras hay 158 340 disposiciones rodeadas con una pareja liviana (`directo.cpp`).
- De esas, 131 664 tienen a lo sumo dos parejas en $W_{c-1}$.
- Las otras 26 676 tienen tres parejas o más. Están entre las 3 704 400 de la Proposición M.
- Las 158 340 son vivas. La cifra de la nota es correcta con esa restricción.
- `segunda.py` repite 158 340, 131 664 y 26 676 sin el motor de C++.
- La frase dice «toda palabra». No dice la restricción.

**Propuesta.** Escribí «la L en 131 664, con a lo sumo dos parejas en $W_{c-1}$».

### Objeción 6 (menor). El límite (b): la cifra 2266 y lo que muestran los ejemplos

**Citas.**

- §7 (b): «Hay disposiciones muertas con una pareja liviana. Ejemplo: cima $\{2,3\},\{4,5\}$ y $B=2\;[0\,1]\;4\;3$. Hasta 7 letras son 2266. Ninguna está rodeada.»
- §4: «La Proposición L pide «rodeada»: sin ella es falsa (§7).»

**Objeción (cómputo).**

- La cifra 2266 no dice su unidad. Son pares de $B$ muerta y cima.
- Son los pares con exactamente una pareja liviana en $B$ (`directo.cpp`, modo `limites`).
- Con alguna pareja liviana son 2298 pares. Los otros 32 tienen dos parejas livianas.
- Las disposiciones $B$ distintas son 1366.
- De los 2298 pares, 2270 tienen $y=c-1$. El ejemplo de la nota es de esos.
- Los otros 28 tienen $y=c-2$.
- `segunda.py` repite 2298, 2270 y 28 sin el motor de C++.
- Con $y\ge c-2$ ninguna letra de $B$ pesa más que $y$.
- Entonces $B$ no tiene letras pesadas en ninguno de los 2298 pares.
- Hasta 8 letras son 30 102 pares. Todos tienen $y\ge c-2$ (`romper.cpp`, modo `L`).
- Entonces el límite (b) no muestra que «rodeada» haga falta. Muestra que hace falta una letra pesada.
- Con una letra pesada alcanza: es la Proposición L′ del §4.1.

**Qué cambia.** El límite (b) es verdadero. La frase del §4 es verdadera. La hipótesis «rodeada» pide más de lo necesario.

**Propuesta.** Decí la unidad de 2266. Decí que esas disposiciones no tienen letras pesadas.

### Objeción 7 (menor). «Es el Teorema B» no justifica mirar solo dos parejas

**Citas.**

- §8: «Con $c=11$ el programa mira solo las palabras $W_{c-1}$ con dos parejas: es el Teorema B. Una versión anterior del programa, sin la opción `r`, recorrió todas las palabras $W_{c-1}$ con $c=11$.»
- §5: «con a lo sumo una pareja en $W_{c-1}$ no hay fallas de dos pasos. Su prueba usa palabras compatibles.»
- §6: «busca todas las fallas de dos pasos con palabras abstractas y (H)».
- §6: «En toda falla hallada, $W_{c-1}$ tiene exactamente dos parejas. Coincide con el Teorema B.»

**Objeción.**

- El Teorema B da «a lo sumo dos parejas». No excluye una pareja ni ninguna.
- Sin parejas en $W_{c-1}$ alcanza el Lema S. Su prueba no usa compatibilidad.
- Con una pareja hace falta el Lema S′. La nota dice que su prueba usa palabras compatibles.
- La tabla del §6 cuenta fallas con palabras abstractas y (H).
- Entonces el recorte a dos parejas no sale de lo que la nota cita.
- El hueco se cierra a mano: la prueba del Lema S′ vale con (H) (§4.4).
- Con $c=11$, el registro mira solo palabras con dos parejas.
- Ahí la frase sobre «toda falla hallada» sale del recorte. No es un dato de esas corridas.
- La nota apoya la frase en una corrida anterior, con todas las palabras.
- El §8 lista las corridas del registro. Esa corrida no está en la lista.
- No leí el registro. No sé si la tiene.
- Hasta $c=9$ mi búsqueda mira todas las palabras. Toda falla tiene dos parejas en $W_{c-1}$.

**Propuesta.** Citá los Lemas S y S′ junto al Teorema B. Decí que la prueba del Lema S′ vale con (H). Guardá en el registro la corrida con todas las palabras, o decí que falta.

### Objeción 8 (menor). Cifras que el lector no puede rehacer

**Citas.**

- §6: «La suma de control no depende del orden.»
- §6, Lectura: «Las otras 5592 están en 18 ternas de palabras. Las fallas de esas 18 no tienen todas sus letras genéricas borrables».

**Objeción.**

- La nota no define la suma de control. No pude compararla con mis listas.
- La nota no lista las 18 ternas de palabras. Las hallé por otro camino y las listo en el §4.6.
- «No tienen todas sus letras genéricas borrables» no describe a 144 de las 5592 fallas.
- Esas 144 no tienen letras genéricas. Para ellas la frase es falsa en sentido literal.
- Son las de las dos primeras ternas del dato de $c=11$.
- En las otras 5448 la frase vale: tienen una letra genérica no borrable.

**Propuesta.** Definí la suma de control en una línea. Listá las 18 ternas de palabras. Escribí «las que tienen letras genéricas tienen alguna no borrable».

### Objeción 9 (menor). Los 13 casos de L no son núcleos

**Citas.**

- Resumen: «La base son 13 núcleos.» Tabla del §4: «Núcleos de L».
- §3: «Un caso es un *núcleo* si no tiene letras quitables.»
- Resumen: «La base son 91 núcleos, con 220 disposiciones muertas, y 427 casos con una letra más.»

**Objeción.**

- Los 13 casos tienen a $H_1$ y a $H_2$. Son sueltas en $W_{c-1}$ y en $W_c$: son quitables.
- La prueba las guarda adrede, para conservar «rodeada». Eso es correcto.
- El método del §3 lo admite: habla de «una lista finita», no de núcleos.
- Entonces los 13 casos son casos de la lista. No son núcleos.
- Los 427 casos son los 91 núcleos y 336 casos con una letra más (`bases.cpp`).

**Propuesta.** Escribí «13 casos» en el Resumen y en la tabla. Escribí «427 casos: los 91 núcleos y 336 con una letra más».

### Objeción 10 (menor). Dos frases del Resumen dicen más que el cuerpo

**Citas.**

- Resumen, Consecuencia 13: «Cada una tiene un punto más pesado que los de las ternas de la cima.»
- Resumen, Proposición N: «Las parejas van en las puntas.»

**Objeción.**

- La cima $c$ es un punto de las ternas de la cima. Ningún punto anterior pesa más que $c$.
- El §5 dice bien: «un punto mayor que $y$».
- «Las parejas van en las puntas» es el título del punto 1 de la Proposición N.
- Como frase suelta dice más: vale solo en los núcleos.
- En general hay letras fuera de las parejas. Son los tramos $A_0$ y $A_1$ del §5.
- El punto 1 dice bien. Habla solo de las letras sueltas de $u$ a $y$.

**Propuesta.** Escribí «más pesado que $y$», o «sin contar la cima». Escribí «toda letra de $u$ a $y$ va entre las parejas».

### Objeción 11 (menor). «Forma de una continuación» con $u$ o $v$ en una pareja

**Cita.** §5: «$P_1$ y $P_2$ son los bloques pareja. [...] $M$ tiene a $x$ y a $y$, juntas, con $u$ de un lado y $v$ del otro.»

**Objeción.**

- $u$ o $v$ puede estar en una pareja. Lo dice el §4: «pueden estar sueltas o en una pareja».
- Entonces esa letra está en $P_1$ o en $P_2$. No está en $M$.
- Ejemplo de la nota: $[6\,7]\;0\;1\;3\;4\;8\;9\;[2\,5]$, con la cima $\{1,2\},\{3,4\}$. Ahí $v=2$ está en $P_2$.
- «Juntas» admite letras sueltas entre $x$ e $y$ que no son de la cima. Es el punto 2.

**Propuesta.** Escribí: «$x$ e $y$ están en $M$. Una de $u$ y $v$ está antes de las dos y la otra después. Cada una está en $M$ o en una pareja.»

### Objeción 12 (menor). El límite (a)

**Cita.** §7 (a): «Hay de todo tipo de pareja: con $u$ o $v$, con otra letra liviana, y con dos letras pesadas. Ejemplos con la cima $\{0,1\},\{2,3\}$: $[0\,4]\;2\;3\;[1\,5]$, $[1\,4]\;2\;3\;0\;[5\,6]$ y $[4\,5]\;0\;2\;3\;1\;[6\,7]$. La primera es de la familia $F$. La segunda es de las fallas nuevas de $c=10$.»

**Objeción.**

- Con la cima $\{0,1\},\{2,3\}$ no hay otra letra liviana. Ningún ejemplo muestra ese tipo de pareja.
- El tipo existe. Ejemplo mío: $[0\,5]\;1\;3\;4\;[2\,6]$ con la cima $\{1,2\},\{3,4\}$. Es un núcleo y es muerta.
- Otro: $[0\,5]\;3\;4\;2\;[1\,6]$ con la cima $\{0,2\},\{3,4\}$. La letra 1 está entre $u$ y $v$.
- La familia $F$ es una familia de disposiciones $C$. $[0\,4]\;2\;3\;[1\,5]$ es una continuación de una $C$ de $F$, con $c=7$.
- $[1\,4]\;2\;3\;0\;[5\,6]$ no es una falla de $c=10$. Tampoco es una continuación de una.
- Es una continuación sin las letras 7 y 8. Sale de $C=1\;2\;5\;6\;3\;4\;0\;7$ (`ejemplos.py`).

**Propuesta.** Agregá un ejemplo con otra letra liviana. Escribí «es una continuación de» y «es el núcleo de una continuación de».

### Objeción 13 (menor). Nombres repetidos

**Citas.**

- §5: «Proposición M», «Sea $M$ un primer prefijo malo» y «$A_0\;P_1\;M\;P_2\;A_1$».
- §3: «Un caso es un *núcleo* si no tiene letras quitables.»
- §6: «Una letra $z$ es *genérica* si $z\le c-3$ y es suelta en $W_{c-2}$, en $W_{c-1}$ y en $W_c$.»
- Tres pasos, §3: «Una letra $z$ es *genérica* si $z\le c-4$ y $z$ está suelta en $W_{c-1}$ y en $W_c$.»

**Objeción.**

- $M$ nombra tres cosas en el §5: una proposición, un prefijo y un tramo.
- $H$ nombra la hipótesis (H), el Lema H y los testigos $H_1$ y $H_2$.
- Tres pasos, §3, llama «irreducible» al caso sin letras para quitar. Esta nota lo llama «núcleo».
- `DOS_NUCLEOS.md`, de la misma carpeta, usa «núcleo» con otro sentido. Tiene otra «Proposición N».
- «Genérica» tiene dos definiciones en dos notas seguidas.
- El §1 avisa de las letras de los enunciados. No avisa de «núcleo» ni de «genérica».

**Propuesta.** Cambiá el nombre del prefijo o el del tramo. Avisá en el §1 de «núcleo» y de «genérica».

### Objeción 14 (menor). Faltan tres antecedentes

**Objeción.**

- *Las fallas abstractas.* Pareja alta, §6, da las 24 fallas de $c=7$. Son 16 de sistemas y 8 con $\{0,1\}$ en $W_5$. Su revisión, §4.5, da 216 y 1728, con 72 y 576 abstractas. La tabla del §6 repite esas cifras sin citarlas.
- *Quitar no conserva «viva».* Tres pasos, §7 (c), ya lo muestra con un ejemplo. Da dos cifras: 4 y 116. La nota remite solo a su §7. Mi cuenta da 4 y 116 (`directo.cpp`).
- *Los dos rasgos.* Once puntos, §7, dice: «Todas las fallas conocidas con dos parejas en $W_c$ comparten dos rasgos: $W_{c-2}$ no tiene parejas, y $W_c$ tiene la pareja $\{0,1\}$ y otra pareja más pesada. No sabemos si valen para todo $c$.»
- El dato de $c=11$ refuta los dos rasgos. La nota nombra solo el primero.
- El segundo cae aun con $W_9$ sin parejas.
- Ahí hay fallas con las cimas $\{0,2\},\{3,4\}$ y $\{1,2\},\{3,4\}$ (§4.8).

**Propuesta.** Citá los dos primeros antecedentes. Decí que el dato de $c=11$ refuta también el segundo rasgo.

## 3. Cifras que coinciden y cifras que difieren

### 3.1 Cifras que difieren

| Lugar | Cifra de la nota | Cifra del revisor | Causa |
|---|---|---|---|
| §4, comprobación directa | la L en 131 664 disposiciones | 158 340 | La nota cuenta solo palabras con a lo sumo dos parejas (objeción 5). |
| §7 (b) | 2266 hasta 7 letras | 2298 pares; 1366 disposiciones | La nota cuenta pares con exactamente una pareja liviana (objeción 6). |
| §6, Lectura | 129 600 fallas de la familia $F$ | 86 400 de la familia $F$ publicada | La nota suma las 43 200 con el bloque $[0\,1]$ (objeción 3). |

Con la restricción dicha, mis programas dan 131 664, 2266 y 129 600. Las cifras 158 340 y 2298 salen de dos escrituras: `directo.cpp` y `segunda.py`.

### 3.2 Cifras de la nota que coinciden

Mis programas de C++ comparten un motor, `motor.hpp`. No son independientes entre sí. «A mano» quiere decir: conté los casos con una fórmula (§6.3).

| Lugar | Cifra de la nota | Cifra del revisor | Programas |
|---|---|---|---|
| §4, L | 13 casos; 5780 disposiciones rodeadas; todas vivas | 13; 5780; 0 muertas | `bases.cpp` |
| §4, tabla, L | 1, 6 y 6 casos; 20, 720 y 5040 rodeadas | iguales | `bases.cpp`; a mano |
| §4, M | 19 335 núcleos; 22 126 950 disposiciones; todas vivas | 19 335; 22 126 950; 0 muertas | `bases.cpp` |
| §4, tabla, M | 225, 2100, 6300, 7560 y 3150 núcleos | iguales | `bases.cpp`; a mano |
| §4, tabla, M | 1350, 50 400, 756 000, 5 443 200 y 15 876 000 disposiciones | iguales | `bases.cpp`; a mano |
| §4, N (i) | 91 núcleos; 30 768 disposiciones; 220 muertas | 91; 30 768; 220 | `bases.cpp`, `romper.cpp`; los núcleos, a mano |
| §4, N (i) | muerta si y solo si tiene la forma | 0 muertas sin la forma; 0 vivas con la forma | `bases.cpp`, `romper.cpp` |
| §4, N (ii) | 427 casos; 828 432 disposiciones; todas vivas | 427; 828 432; 0 muertas | `bases.cpp` |
| §4, tabla, N (ii) | 12, 80, 191 y 144 casos | iguales | `bases.cpp`; a mano |
| §4, tabla, N (ii) | 240, 8640, 128 352 y 691 200 disposiciones | iguales | `bases.cpp` |
| §4, directa, 8 letras | M en 3 704 400 disposiciones | 3 704 400; 0 muertas | `directo.cpp` |
| §4, directa, 8 letras | punto 1 de N en 469 056 | 469 056; 0 muertas | `directo.cpp` |
| §4, directa, 8 letras | otras 51 504, con 3392 muertas, todas con la forma | 51 504; 3392; 0 sin la forma | `directo.cpp`, `romper.cpp` |
| §5 | 16, 144, 1152 y 9744 fallas publicadas | iguales | `publicadas.cpp` |
| §5 | 48, 1296, 40 320 y 1 589 144 continuaciones | iguales; ninguna viva | `publicadas.cpp` |
| §5 | ninguna contradice el Teorema B | 0 fallos de los puntos 1, 2 y 3 | `publicadas.cpp` |
| §6, tabla, $c=7$ | 24 fallas; 16 en sistemas; 0 con otra pareja; 24 reducidas | iguales | `fallas.cpp` |
| §6, tabla, $c=8$ | 216; 144; 0; 0 | iguales | `fallas.cpp`, `descenso.cpp` |
| §6, tabla, $c=9$ | 1728; 1152; 0; 0 | iguales | `fallas.cpp`, `descenso.cpp` |
| §6, Lectura | con $c\le 9$, $W_{c-1}$ tiene exactamente dos parejas | 24, 216 y 1728 con dos parejas | `fallas.cpp` |
| §6, Lectura | con $c=8$ y 9, toda letra genérica es borrable | 216 y 3456 borrados; todos dan una falla | `fallas.cpp` |
| §6, Lectura | el Lema D, en cada borrado | 0 borrados con continuación viva, con $c\le 9$ | `fallas.cpp` |
| §6, criterio del hilo | borrable si y solo si está en un hilo | 216 y 3456 casos; 0 diferencias | `fallas.cpp` |
| §6, ejemplo de $c=10$ | cuatro continuaciones; el 7 no está en un hilo; $C$ sin 7 no tiene continuación | iguales | `once.cpp`, `ejemplos.py` |
| §6, Lectura, $c=10$ | las 144 tienen una letra genérica, no borrable | 144 letras; 144 borrados sin continuación | `publicadas.cpp`, `once.cpp` |
| §6, $c=11$ | tres ternas de palabras: 32, 112 y 80 fallas | 32, 112 y 80 | `once.cpp`, cinco modos |
| §6, $c=11$ | ejemplo: cuatro continuaciones, muertas, con la forma | iguales | `once.cpp`, `ejemplos.py` |
| §6, $c=11$ | la pareja de $W_9$ tiene al 8, y al 0 o al 1 | $\{0,8\}$ y $\{1,8\}$ | `once.cpp` |
| §6, $c=11$ | sin letras genéricas en dos ternas; el 0, no borrable, en la tercera | 0, 0 y 80 letras; 0 borrables | `once.cpp` |
| §6, $c=11$ | todas en sistemas de ternas | las tres ventanas son compatibles | a mano |
| §6, tres pasos | 385 560 disposiciones por terna de palabras; todas con cadena | 385 560; todas | `once.cpp`; la cifra, a mano |
| §7 (a) | 220 muertas; tres ejemplos muertos | 220; los tres muertos | `romper.cpp`, `ejemplos.py` |
| §7 (b) | el ejemplo es una disposición muerta; ninguna está rodeada | muerta; 0 rodeadas hasta 8 letras | `directo.cpp`, `ejemplos.py` |
| §7 (c) | 252 muertas con 9 letras; las tres parejas livianas; vale (H) | 252; 252; 252 | `directo.cpp` |
| §7 (d) | 35 formas; 19 vivas; el ejemplo y su $E$ | 35; 19; iguales | `directo.cpp`, `ejemplos.py` |
| §7 (e) | las 144 fallas reducidas tienen una letra no borrable | 144 | `publicadas.cpp` |
| §7 (f) | $C$ gana otras continuaciones | 48, 432 y 3456 casos; todos con una continuación viva nueva | `romper.cpp` |

### 3.3 Cifras de la nota que repetí en parte

No repetí el recorrido completo de $c=10$ ni el de $c=11$. La tabla dice qué parte repetí.

| Lugar | Cifra de la nota | Qué repetí | Qué no repetí |
|---|---|---|---|
| §6, tabla, $c=10$ | 14 544 fallas | 14 400 con una letra borrable, por inserción (§4.5). Con las 144 publicadas son 14 544. | Que no haya otras fallas reducidas. |
| §6, tabla, $c=10$ | 9744 en sistemas | Las 9600 compatibles por inserción están en la lista publicada. Las otras 144 de la lista son reducidas. | Que la lista publicada esté completa. |
| §6, tabla, $c=10$ | 0 con pareja distinta de $\{u,v\}$; 144 reducidas | Vale en las 14 544 fallas que tengo. | Lo mismo. |
| §6, tabla, $c=11$ | 135 192 fallas | 135 192 en 45 pares de palabras $W_{10}$ y $W_{11}$, con toda palabra $W_9$, por búsqueda directa (§4.7). | Que no haya fallas con otros pares de palabras. |
| §6, tabla, $c=11$ | 91 992 en sistemas | 91 992 en esos 45 pares. | Lo mismo. |
| §6, tabla, $c=11$ | 224 con pareja distinta de $\{u,v\}$ | 224 en esos 45 pares. | Lo mismo. |
| §6, tabla, $c=11$ | 832 reducidas | 832 en esos 45 pares. | Lo mismo. |
| §6, Lectura | 5592 fallas en 18 ternas de palabras | 5592 en 18 ternas de palabras (§4.6). | Que sean todas. |
| §6, Lectura | 4760 con una letra borrable; 832 reducidas; 224 y 608 | iguales | |
| §6, $c=11$ | las 224 tienen la cima $\{1,2\},\{3,4\}$ | Con esa cima y una pareja en $W_9$ hay 224 fallas. Recorrí toda palabra $W_{10}$ con dos parejas (§4.7). | Las otras cimas, fuera de los 45 pares. |

- Las fallas con una letra borrable salen completas de la lista de $c-1$. Es el Lema D (§4.5).
- Entonces queda una sola cosa sin repetir.
- Es esta: no hay otras fallas reducidas con $c=10$ ni con $c=11$.
- Mis cuentas no contradicen ninguna cifra de esas dos filas.

### 3.4 Ejemplos de la nota que comprobé

`ejemplos.py` usa la definición literal hasta 8 letras. Con más letras usa una búsqueda con poda. Todas sus comprobaciones dan bien.

- §6, letra no borrable, $c=10$: las cuatro continuaciones son las de la nota. Las cuatro son muertas.
- §6, dato de $c=11$: las cuatro continuaciones son las de la nota. Las cuatro son muertas, están rodeadas y tienen la forma.
- §7 (a): las tres disposiciones son muertas. La objeción 12 trata de dónde salen.
- §7 (b): $B=2\;[0\,1]\;4\;3$ es muerta con la cima $\{2,3\},\{4,5\}$.
- §7 (c): $B=0\;8\;[1\,2]\;[3\,4]\;[5\,6]\;7$ es muerta con la cima $\{0,7\},\{8,9\}$. Vale (H).
- §7 (d): $[0\,4]\;2\;3\;[1\,5]$ es muerta. $0\;[1\,5]\;3\;4\;[2\,6]$ sigue en $E=5\;[1\,2]\;6\;7\;[3\,4]\;0$.
- §7 (d): las 35 inserciones están en `directo.log`, una por línea.

### 3.5 Datos publicados que comparé

- [dos_pasos_fallas.txt](dos_pasos_fallas.txt) tiene 16, 144 y 1152 fallas. Mis fallas compatibles son las mismas 1312, línea por línea.
- [dos_pasos_fallas_c10.txt](dos_pasos_fallas_c10.txt) tiene 9744 fallas. Mi subida por inserción da 9600 de ellas. Las otras 144 son reducidas.
- Las 11 056 fallas publicadas cumplen el Teorema B y la Consecuencia 12 (`publicadas.cpp`).
- Once puntos, §7, da 32 y 112 fallas nuevas con $c=10$. Las da entre 34 704 y 35 160 disposiciones con continuación. Mi cuenta da lo mismo.
- Once puntos, §7, da 1304 continuaciones en esas 144 fallas. Mi cuenta da 112 y 1192.
- Once puntos, §7, da 65 674 casos muertos con parejas separadas y $c=8$. Mi cuenta da 65 674 con (H).
- Once puntos, §7, da 92 y 1620 fallas con tres parejas en $W_c$. Tienen una pareja en $W_{c-1}$. Mi cuenta da 92 y 1620.
- Pareja alta, §7, da 957 332 transiciones con $c=7$. Mi cuenta da 957 332.
- Pareja alta, §6, da 72, 2080 y 41 988 pares de $B$ muerta y rodeada. Mi cuenta da lo mismo.
- La revisión de Pareja alta da 2, 8, 36 y 192 pares muertos sin (H). Mi cuenta da lo mismo.
- Tres pasos, §7 (c), da 4 y 116 casos de «viva» que no baja. Mi cuenta da 4 y 116.

## 4. Datos nuevos del revisor

Son datos de programas del revisor. Nadie los repitió. No son teoremas publicados. Cada argumento a mano es del revisor y nadie lo revisó. Las cuentas de los §4.1 a §4.3 tienen dos escrituras mías. Una está en C++ y la otra en Python (`segunda.py`).

### 4.1 Proposición L′: alcanza con una letra pesada (a mano más cómputo)

**Enunciado.** Sea $W_c$ con dos parejas separadas. Sea $y\le c-3$. Toda disposición de $W_{c-1}$ con una pareja liviana es viva.

- Con $y\le c-3$, la letra $c-2$ es pesada. Entonces «$y\le c-3$» equivale a «$B$ tiene una letra pesada».
- *Prueba.* Es la de la Proposición L, con un solo testigo $H$.
- Parto toda otra pareja. Quito toda letra distinta de $a$, $b$, $u$, $v$, $x$, $y$ y $H$.
- Quedan de 5 a 7 letras: 13 casos, con 24, 720 y 4320 disposiciones.
- Las 5064 disposiciones son vivas (`romper.cpp`, modo `Lprima`).
- `segunda.py` repite la base con la definición literal, en Python. Da lo mismo.
- *Comprobación sin reducción.* Hasta 8 letras, ninguna $B$ muerta con una pareja liviana tiene una letra pesada.
- Con 8 letras hay 4 103 568 pares con pareja liviana e $y\le c-3$. Ninguno es muerto (`segunda.py`).
- *Consecuencia.* La Proposición L vale sin «rodeada». El Teorema B no cambia.
- *Límite.* Con $y=c-2$ hay disposiciones muertas con una pareja liviana. Son 4, 24 y 144 pares, con 6, 7 y 8 letras.
- Las dos escrituras dan esas tres cifras.
- Ejemplo con $y=c-2$: cima $\{2,3\},\{4,5\}$ y $B=2\;4\;[0\,1]\;5\;3$.

### 4.2 Dos parejas en $W_{c-1}$: la hipótesis de N sale sola (a mano más cómputo)

**Enunciado.** Sea $W_c$ con dos parejas separadas e $y\le c-2$. Sea $B$ una disposición muerta de $W_{c-1}$. Si $W_{c-1}$ tiene exactamente dos parejas, cada una tiene una letra pesada. Ninguna tiene una letra de $I$.

- *Prueba.* Quito toda letra suelta que no es de la cima. Queda una disposición muerta, por el Hecho 2.
- Quedan dos parejas y letras de la cima: de 4 a 8 letras.
- Recorrí toda palabra con exactamente dos parejas, de 4 a 8 letras.
- Recorrí toda cima con $y\le c-2$ (`romper.cpp`, modo `N`).
- Son 6, 450, 16 200, 441 000 y 10 584 000 disposiciones.
- Las muertas son 0, 0, 8, 192 y 3392. Todas tienen dos parejas con letra pesada y sin letras de $I$.
- `segunda.py` repite las cinco cuentas sin el motor de C++. Da las mismas cifras.
- *Consecuencia.* Sea $W_{c-1}$ con dos parejas. Ahí el Teorema B no necesita (E1) ni la Proposición L.
- Tampoco necesita «rodeada». Alcanza con parejas separadas e $y\le c-2$.
- Las da la Consecuencia 12, que usa (H).
- *El punto 4 de N.* Sus dos partes hacen falta. En los núcleos hay disposiciones vivas que cumplen todo lo demás.
- 96 fallan solo la primera parte. 52 fallan solo la segunda. 8 fallan las dos (`romper.cpp`, modo `nucleos`).
- *La segunda parte no es simétrica.* La pareja del lado de $v$ puede tener una letra entre $u$ y $v$.
- Pasa en 8 y en 212 disposiciones muertas, con 7 y 8 letras.

### 4.3 La Proposición M con $y=c-1$ (a mano más cómputo)

**Enunciado.** Sea $y=c-1$. Sea $B$ una disposición muerta de $W_{c-1}$ con tres parejas o más. Entonces $u$, $v$ y $x$ son sueltas y toda pareja es liviana.

- *Prueba.* Elijo tres parejas cualesquiera. Parto las otras. Quito toda letra suelta fuera de la cima.
- Quedan tres parejas y las letras sueltas de la cima. Son de 6 a 9 letras.
- Con 6, 7 y 8 letras hay 300, 1575 y 2520 núcleos. Ninguna disposición es muerta.
- Con 9 letras hay 1260 núcleos y 907 200 disposiciones. Las muertas son 252.
- En las 252, las tres parejas son livianas (`directo.cpp`, modo `limites`).
- `segunda.py` repite las cuatro cuentas sin el motor de C++. Da las mismas cifras.
- Con 9 letras, $u$, $v$ y $x$ son sueltas en todo núcleo.
- Las tres parejas son cualesquiera. Entonces toda pareja de $B$ es liviana y no tiene a $u$ ni a $v$.
- El límite (c) de la nota da las 252. No da el enunciado.

### 4.4 El Lema S′ vale con (H) (a mano)

- La prueba del Lema S′ está en Once puntos, §7.
- Usa tres veces la compatibilidad: dos ternas comparten a lo sumo un punto.
- *Caso II, «$x\ne n$».* Si $x=n$, entonces $y=g$. (H) pide que $x$ sea suelta en $W_{c-1}$. Pero $n$ está en la pareja $\{a,n\}$.
- *Caso II, «si $a=x$, entonces $y\le c-3$».* Si $y=g$, (H) pide que $x$ sea suelta, y $x=a$ no lo es. Si $y=n$, la pareja $\{a,n\}$ es $\{x,y\}$, y (H) lo prohíbe.
- *Caso I, «$\{a,b\}\ne\{x,y\}$».* Ahí $y\le c-3$. (H) dice que $\{x,y\}$ no es una pareja de $W_{c-1}$.
- Revisé el resto de la prueba, corte por corte. No usa compatibilidad en otro lugar.
- Miré aparte el caso $\{a,b\}=\{u,v\}$. Un sistema de ternas lo excluye. (H) no.
- Ahí $u$ y $v$ comparten bloque. Entonces $x$ es libre en $B_1$, y la prueba termina.
- Revisé la prueba del Lema S. No usa compatibilidad ni (H).
- No revisé los casos de la prueba del Lema P. Esa prueba parte $B$ en una lista de letras.
- No compara las parejas de $W_{c-1}$ con las de $W_c$.
- Dato: el Lema P vale con toda palabra abstracta, hasta 7 letras en $B$.
- Lo cuenta `segunda.py`, parte 6.
- Con 7 letras miré 4 939 200 pares de $B$ y $W_c$ sin parejas separadas. Ninguno es muerto.
- Con parejas separadas hay 65 866 pares muertos. Todos están en el caso del punto 2.
- Son 65 674 con (H) y 192 sin (H). `romper.cpp` da las mismas cifras.
- Sean palabras abstractas con (H).
- Entonces una falla de dos pasos tiene exactamente dos parejas en $W_{c-1}$.
- Sale del Lema S, del Lema S′ con (H) y del Teorema B.
- Dato: hasta $c=9$ ninguna falla tiene menos de dos parejas en $W_{c-1}$.
- Vale con (H) y sin (H) (`fallas.cpp`).

### 4.5 Subida por inserción (un programa; usa el Lema D)

- Sea $C$ una falla con $c+1$ y con una letra borrable $z$. Entonces $C$ sin $z$ es una falla con $c$.
- Entonces $C$ sale de una falla con $c$ al insertar una letra genérica.
- `descenso.cpp` lee todas las fallas con $c$. Inserta una letra en todo rango de peso y en todo lugar.
- Comprueba cada resultado de forma directa.
- Busca todas sus continuaciones y mira si alguna es viva.
- El Lema D entra solo en que la lista sale completa. Cada falla hallada se comprueba sin lemas.
- El método da todas las fallas con una letra borrable. No da las reducidas.

| De $c$ a $c+1$ | Fallas leídas | Inserciones | Disposiciones distintas | Fallas con $c+1$ | Familia $F$ | Con el bloque $[0\,1]$ | Otras |
|---|---|---|---|---|---|---|---|
| 7 a 8 | 24 | 816 | 816 | 216 | 144 | 72 | 0 |
| 8 a 9 | 216 | 10 080 | 8352 | 1728 | 1152 | 576 | 0 |
| 9 a 10 | 1728 | 105 984 | 77 184 | 14 400 | 9600 | 4800 | 0 |
| 10 a 11 | 14 544 | 1 134 864 | 745 776 | 134 360 | 86 400 | 43 200 | 4760 |

- Con $c=8$ y 9 comparé esa lista con la de la búsqueda directa. Son iguales, línea por línea.
- Con $c=10$ leí mis 1728 fallas de $c=9$. Las 9600 compatibles que salen están en la lista publicada.
- Con $c=11$ leí esas 14 400 y las 144 reducidas publicadas.
- Las 4760 «otras» están en 15 ternas de palabras, todas con $W_9$ sin parejas (§4.6).
- Ninguna inserción da una $C$ sin continuación. Es lo que dice el Lema H.
- La subida de 10 a 11 tarda 80 segundos. La nota da cuatro horas para su recorrido completo.
- $134\,360+832=135\,192$. Es el total de la nota. Las 832 reducidas salen de la búsqueda directa del §4.6.
- La cuenta depende de la lista de $c=10$. Si faltara una falla reducida con $c=10$, faltarían sus inserciones.

### 4.6 Las 18 ternas de palabras de $c=11$ (un programa, búsqueda directa)

Para cada terna de palabras recorrí toda disposición $C$ de $W_9$. Conté las fallas, las reducidas y las que tienen una letra borrable. Después recorrí toda palabra $W_8$ y toda disposición $D$ suya.

| $W_9$ | $W_{10}$ | $W_{11}$ | Fallas | Reducidas | Con una letra borrable | $D$ con cadena de tres pasos |
|---|---|---|---|---|---|---|
| sin parejas | $\{0,4\},\{5,6\}$ | $\{0,1\},\{2,3\}$ | 224 | 0 | 224 | 385 560 de 385 560 |
| sin parejas | $\{0,4\},\{5,7\}$ | $\{0,1\},\{2,3\}$ | 96 | 0 | 96 | 385 560 de 385 560 |
| sin parejas | $\{0,4\},\{6,7\}$ | $\{0,1\},\{2,3\}$ | 160 | 0 | 160 | 385 560 de 385 560 |
| sin parejas | $\{0,5\},\{6,7\}$ | $\{0,1\},\{2,3\}$ | 144 | 48 | 96 | 385 560 de 385 560 |
| sin parejas | $\{0,5\},\{6,7\}$ | $\{0,1\},\{2,4\}$ | 144 | 48 | 96 | 385 560 de 385 560 |
| sin parejas | $\{0,5\},\{6,7\}$ | $\{0,1\},\{3,4\}$ | 176 | 48 | 128 | 385 560 de 385 560 |
| sin parejas | $\{0,5\},\{6,7\}$ | $\{0,2\},\{3,4\}$ | 64 | 0 | 64 | 385 560 de 385 560 |
| sin parejas | $\{1,4\},\{5,6\}$ | $\{0,1\},\{2,3\}$ | 992 | 0 | 992 | 385 560 de 385 560 |
| sin parejas | $\{1,4\},\{5,7\}$ | $\{0,1\},\{2,3\}$ | 456 | 0 | 456 | 385 560 de 385 560 |
| sin parejas | $\{1,4\},\{6,7\}$ | $\{0,1\},\{2,3\}$ | 560 | 0 | 560 | 385 560 de 385 560 |
| sin parejas | $\{1,5\},\{6,7\}$ | $\{0,1\},\{2,3\}$ | 624 | 128 | 496 | 385 560 de 385 560 |
| sin parejas | $\{1,5\},\{6,7\}$ | $\{0,1\},\{2,4\}$ | 624 | 128 | 496 | 385 560 de 385 560 |
| sin parejas | $\{1,5\},\{6,7\}$ | $\{0,1\},\{3,4\}$ | 736 | 128 | 608 | 385 560 de 385 560 |
| sin parejas | $\{1,5\},\{6,7\}$ | $\{1,2\},\{3,4\}$ | 144 | 80 | 64 | 385 560 de 385 560 |
| sin parejas | $\{2,5\},\{6,7\}$ | $\{1,2\},\{3,4\}$ | 224 | 0 | 224 | 385 560 de 385 560 |
| $\{0,8\}$ | $\{1,5\},\{6,7\}$ | $\{1,2\},\{3,4\}$ | 32 | 32 | 0 | 385 560 de 385 560 |
| $\{0,8\}$ | $\{2,5\},\{6,7\}$ | $\{1,2\},\{3,4\}$ | 112 | 112 | 0 | 385 560 de 385 560 |
| $\{1,8\}$ | $\{1,5\},\{6,7\}$ | $\{1,2\},\{3,4\}$ | 80 | 80 | 0 | 385 560 de 385 560 |
| | | Total | 5592 | 832 | 4760 | |

- Los totales son los de la nota: 5592, 832 y 4760. Las reducidas son 224 y 608.
- Las 15 primeras ternas salen de la subida por inserción. Las tres últimas salen de la nota.
- No sé si son las 18 ternas de la nota. La nota no las lista. Las cifras coinciden.
- Las 18 ventanas son compatibles: ninguna pareja se repite en dos palabras. Lo miré a mano.
- Las fallas de las 18 ternas tienen 187 984 continuaciones. Todas son muertas, están rodeadas y tienen la forma de N.
- El Lema D vale en cada borrado: ninguno da una continuación viva.
- *Tres pasos.* La nota da el dato en tres ternas de palabras. Vale en las 18.
- Entonces ninguna de las 18 ternas de palabras da un primer prefijo malo.
- Con $W_9$ sin parejas, la nota atribuye ese resultado al Teorema T de Tres pasos. Mi cuenta lo repite en esas 15 ternas.
- *La familia.* Las 129 600 fallas restantes tienen 132 230 400 continuaciones. Todas tienen la forma de N.
- *El Teorema B con $c=11$.* Las 135 192 fallas que tengo cumplen sus tres puntos.
- El punto 2 lo miré a mano en los 45 pares de palabras.

### 4.7 Los 45 pares de palabras y la cima $\{1,2\},\{3,4\}$ (un programa, búsqueda directa)

- Hallé fallas en 45 pares de palabras $W_{10}$ y $W_{11}$.
- Son 30 pares de la familia y 15 más.
- Para cada par recorrí toda palabra $W_9$ con alguna pareja. Son 2619 palabras.
- En los 30 pares de la familia hay 1440 fallas por par. Todas tienen la sola pareja $\{0,1\}$ en $W_9$.
- En 13 de los otros 15 pares no hay fallas con parejas en $W_9$.
- En los otros dos pares están las 224.
- Son 112 con $W_{10}=\{2,5\},\{6,7\}$.
- Son 80 y 32 con $W_{10}=\{1,5\},\{6,7\}$.
- Ninguna falla de esos 45 pares tiene dos parejas o más en $W_9$.
- Con $W_9$ sin parejas, esos 45 pares tienen 86 400 y 5368 fallas.
- Salen de `once.cpp`, modos `familia` y `terna`.
- Total en los 45 pares: $86\,400+5368+43\,200+224=135\,192$. Es el total de la nota.
- *La cima $\{1,2\},\{3,4\}$.* Recorrí toda palabra $W_{10}$ con dos parejas: son 630.
- Con cada una recorrí toda palabra $W_9$ con una sola pareja: son 36.
- Hay 224 fallas. Están en las tres ternas de palabras de la nota: 112, 32 y 80.
- Ninguna tiene la pareja $\{1,2\}$ en $W_9$.
- No recorrí las otras cimas. No recorrí ahí las palabras $W_9$ con dos parejas o más.

### 4.8 El segundo rasgo de Once puntos cae con $c=11$ (un programa)

- Once puntos, §7, pregunta si toda falla tiene la pareja $\{0,1\}$ en $W_c$.
- Con $c=11$ hay fallas en sistemas de ternas sin la pareja $\{0,1\}$ en $W_{11}$.
- Con la cima $\{0,2\},\{3,4\}$ son 64, con $W_9$ sin parejas y $W_{10}=\{0,5\},\{6,7\}$.
- Con la cima $\{1,2\},\{3,4\}$ son 592.
- Son 368 con $W_9$ sin parejas y las 224 de la nota.
- Hasta $c=10$ toda falla que tengo tiene la pareja $\{0,1\}$ en $W_c$.

### 4.9 Tres parejas en $W_c$ (un programa; el primer dato tiene antecedente)

- El Teorema B pide exactamente dos parejas en $W_c$. Miré qué pasa con tres.
- Con $c=6$ hay 1032 fallas de dos pasos con tres parejas en $W_6$. 270 son compatibles.
- Con $c=7$ hay 19 356. Son compatibles 6604.
- *Una pareja en $W_{c-1}$.* Hay 92 y 1620 fallas compatibles con $c=6$ y 7. Once puntos, §7, ya da esas dos cifras.
- *Tres parejas en $W_{c-1}$.* Con $c=7$ hay 2728 fallas. 376 son compatibles. No hallé este dato publicado.
- Ejemplo con $c=7$: $W_5$ sin parejas, $W_6$ con $\{0,1\},\{2,4\},\{3,5\}$, $W_7$ con $\{0,4\},\{1,5\},\{2,3\}$ y $C=2\;0\;1\;3\;4$.
- Su única continuación es $[2\,4]\;[0\,1]\;[3\,5]$. Es muerta (`ejemplos.py`, definición literal).
- Entonces «a lo sumo dos parejas en $W_{c-1}$» no vale con tres parejas en $W_c$.

### 4.10 Los Hechos 1 y 2 con toda palabra $W_c$ (un programa)

- El §8 dice qué prueba el control de la nota.
- Prueba los Hechos 1 y 2 con dos parejas en $W_c$, hasta 6 letras.
- El §2 los enuncia para toda palabra $W_c$. Los probé así, hasta 7 letras (`directo.cpp`, modo `hechos`).
- Con 7 letras hay 3 774 456 pares de $B$ muerta y palabra $W_c$.
- Dan 6 892 856 formas de partir una pareja y 2 724 572 formas de quitar una letra.
- Ninguna da una disposición viva.
- «Viva» no baja al quitar.
- Pasa en 4, 116, 14 288 y 661 930 casos, con 4 a 7 letras.

### 4.11 El límite (f) en todas las fallas hasta $c=9$ (un programa)

- Tomé cada falla y cada una de sus dos parejas de $W_{c-1}$. Quité la pareja de la palabra.
- Son 48, 432 y 3456 casos con $c=7$, 8 y 9.
- En todos, $C$ tiene una continuación viva con la palabra nueva (`romper.cpp`, modo `partir`).
- *El Hecho 3.* Partí la pareja $\{0,1\}$ de $C$ en las fallas que la tienen.
- Son 16, 144 y 1152 formas de partir. Todas dan una falla.

### 4.12 Intentos de romper que no dieron nada

- *El Teorema B sin (H).* Hasta $c=9$ no hay fallas de dos pasos sin (H). No hay nada que romper ahí.
- *La Proposición L con un solo testigo.* No hay disposiciones muertas. Salió la Proposición L′ (§4.1).
- *La Proposición N con una pareja sin letra pesada.* Con $y\le c-2$ no hay disposiciones muertas así (§4.2).
- *La Proposición M con $y=c-1$ y menos de 9 letras.* No hay disposiciones muertas en esos núcleos (§4.3).
- *El punto 4 de N.* Es exacto en los núcleos. Sus dos partes hacen falta (§4.2).
- *Insertar en una falla.* Insertar puede romper la falla. Lo dice la nota. Pasa en 600 de 816 inserciones con $c=7$.
- *Una hipótesis mía, falsa.* Supuse que sin (H) toda $B$ es viva. No es así (§6.6).

## 5. Qué no revisé

- No leí los controles ni los registros del autor. No sé si hacen lo que dice el §8.
- No repetí el recorrido completo de $c=10$ ni el de $c=11$. El §3.3 dice qué parte repetí.
- No comprobé que la lista publicada de $c=10$ esté completa.
- No busqué fallas reducidas de $c=10$ fuera de las 144 publicadas.
- No busqué de forma directa fallas de $c=11$ fuera de los 45 pares de palabras.
- La excepción es la cima $\{1,2\},\{3,4\}$ con una pareja en $W_9$ (§4.7).
- Fuera de eso usé solo la subida por inserción.
- No comprobé las sumas de control. La nota no las define.
- No comprobé «Los dos modos dan las mismas fallas hasta $c=9$». Mi búsqueda directa da las mismas cuentas.
- No comprobé los tiempos del §8 ni «Pide Python 3.10 o posterior».
- No leí la nota siguiente, `TRES_PASOS_UNA_PAREJA.md`. No revisé su Teorema T″.
- Entonces no revisé dos frases: «La nota siguiente lo prueba» y «Cubre estas tres ternas de palabras».
- Tampoco revisé «Falta un lema de tres pasos con dos parejas o más en $W_{c-2}$».
- No revisé las pruebas de los otros resultados citados. Leí sus enunciados.
- Son los Lemas E y P y el Teorema A.
- Son también las Consecuencias 6, 9, 11 y 12.
- Revisé las pruebas de los Lemas S y S′, para el §4.4.
- No busqué un primer prefijo malo del caso que queda en el §5.
- Nadie revisó mis argumentos a mano: §4.1 a §4.5 y las objeciones 2 y 7.
- Límite: mis programas de C++ comparten un motor. Un error del motor tocaría todas las cuentas.
- `segunda.py` no usa ese motor. Repite solo seis cuentas: las de los §3.1 y §4.1 a §4.4.
- Límite: el autor y el revisor son instancias del mismo modelo. Sus errores pueden coincidir.
- Límite: no extrapolo. «Sin fallas reducidas nuevas en lo que miré» no dice nada del resto.

## 6. Proceso

### 6.1 Independencia

- Trabajé en una sesión separada de la del autor.
- No abrí, no corrí y no importé ningún programa ni registro del autor.
- No leí `TRES_PASOS_UNA_PAREJA.md` ni su carpeta de revisión.
- No leí la carpeta de testigos. No leí los archivos de salida de las tareas.
- El directorio temporal de mi sesión tenía archivos de otra sesión. Lo listé una vez.
- Vi nombres de archivos del autor. No abrí ninguno.
- Después trabajé en un directorio temporal propio.
- Los listados de procesos muestran nombres de programas ajenos. No toqué esos procesos.
- Leí la nota entera, cuatro veces.
- Leí de [Dos pasos con la pareja pesada alta](DOS_PASOS_PAREJA_ALTA.md) el Resumen y el §1.
- Leí también los enunciados del Lema E y de las Consecuencias 11 y 12.
- Leí datos de sus §6 y §7.
- Leí de [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md) el §2 y el §3.
- Leí también su Consecuencia 9, el enunciado de su Teorema T y su §7 (c).
- Leí de [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md) solo el §7.
- Ahí leí el Lema P, la familia $F$ y los datos de $c=10$.
- Ahí leí también los Lemas S y S′ y la Consecuencia 6.
- Leí de [Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md): el §1.
- Leí las dos listas publicadas de fallas.
- Leí `REVISION_DOS_PASOS_PAREJA_ALTA.md`, por el formato. Usé dos datos de su §4, como antecedentes.
- Listé la carpeta de programas de esa revisión. No abrí ninguno.
- Busqué con `grep` en otras notas. Leí solo las líneas halladas.
- Escribí mis funciones de orden de Gale, servir y transición desde el texto.
- Escribí «rodeada», «forma de N», «genérica», «borrable» e «hilo» desde el texto de la nota.
- De git usé solo comandos de lectura. No hice commits ni cambié de rama.

### 6.2 Versión de la nota

- Archivo: 28 649 bytes y 266 líneas. Guardado el 22 de diciembre de 2026 a la 01:06:29.
- Comienzo de su SHA-256: `30712ed4e85abe75`.
- Comparé el archivo al terminar, a las 03:40. No cambió.
- La nota y `TRES_PASOS_UNA_PAREJA.md` están sin seguimiento en git. No leí el segundo archivo.

### 6.3 Revisión a mano

**Marco (§1).**

- «Una disposición rodeada tiene dos letras pesadas. Entonces $y\le c-4$.» Vale: las letras de $B$ llegan a $c-2$.
- Leí «rodeada» por bloques: un bloque testigo no tiene letras de $I$. La otra lectura no cambia las pruebas.
- Las cuatro citas del §1 son fieles a los enunciados publicados.
- Revisé las pruebas del Lema H, de su corolario y del Lema H′. Son correctas.

**Hecho 1.**

- Un prefijo de $B$ es una unión de bloques iniciales. Partir un bloque agrega un prefijo y no quita ninguno.
- Si $B'\to E$, cada prefijo de $B$ tiene servidor. Vale con los dos órdenes de $p$ y $q$.
- No usa nada de $W_c$. Vale para toda palabra $W_c$.

**Hecho 2.**

- El Lema H se aplica con $D=B^-$ y $E=E^-$. La letra agregada es $z<g$.
- $Q$ es un prefijo de $B^-$. Tiene un servidor $Q'$ en $E^-$, porque $B^-\to E^-$.
- El Lema H da $B\to E$. $E$ es una disposición de $W_c$ porque $z$ es suelta ahí.
- La condición «suelta en $W_c$» hace falta (objeción 2).
- La «Lectura» es el contrarrecíproco de los dos hechos. Vale.

**Núcleos y método (§3).**

- La cota vale. Toda letra de un núcleo está en alguna pareja. Las parejas son $t+k$.
- El método es lógica. Toda muerta con la propiedad baja a una muerta de la lista.
- La lista no tiene muertas con la propiedad. Entonces no hay ninguna.

**Proposición L.**

- Partir no cambia el orden de los bloques viejos. $H_1$ y $H_2$ siguen de testigos.
- $H_1$ y $H_2$ no están en la pareja liviana: son mayores que $y$.
- Las letras quitadas son sueltas en $W_{c-1}$ después de partir. No son de la cima. El Hecho 2 se aplica.
- Conté los casos. Hay 1 con $\{a,b\}=\{u,v\}$.
- Hay 6 con una letra común y 6 sin letras comunes.
- Conté las rodeadas: 4 órdenes de $x$, $y$, $H_1$, $H_2$ entre 24. Da 20, 720 y 5040.

**Proposición M.**

- Partir y quitar conservan las tres parejas elegidas y las cuatro letras de la cima.
- Lo que queda es un núcleo. La condición $y\le c-2$ se conserva.
- Conté los núcleos con $m$ letras: $15\binom{m}{4}\binom{4}{10-m}$. Da 225, 2100, 6300, 7560 y 3150.
- Cada núcleo tiene $(m-3)!$ disposiciones. Da la fila de la tabla.

**Proposición N.**

- $B^\circ$ tiene las dos parejas y las letras sueltas de la cima. Cada pareja tiene a lo sumo una letra de la cima.
- Conté los núcleos: 12 con 6 letras, 44 con 7 y 35 con 8.
- Los puntos 2, 3 y 4 hablan del orden de bloques que quedan en $B^\circ$. Pasan a $B$.
- El punto 2 pasa así. En $B$, entre $x$ e $y$ solo hay letras quitadas.
- Punto 1: el caso con $z$ tiene a lo sumo 9 letras. $z$ guarda su lugar frente a las parejas.
- Conté los 336 casos con una letra más: 36, 156 y 144.

**Teorema B.**

- La Consecuencia 12 da parejas separadas, $y\le c-4$ y toda continuación muerta y rodeada.
- (E1): toda letra de $I$ es suelta. Una pareja sin letras de $I$ es liviana o tiene una letra pesada.
- L quita las livianas. M acota a dos parejas: usa $y\le c-2$. N da la forma.
- Los tres puntos salen. «Forma de una continuación» sale del punto 1, con el detalle de la objeción 11.

**Consecuencia 13.**

- El prefijo anterior tiene pila. Sus dos últimas disposiciones son $C$ y $B$.
- Si $C$ tuviera una continuación viva, el prefijo malo tendría pila. Entonces $C$ es una falla.
- Las palabras de un sistema cumplen (H). Lo dice Pareja alta, §1. Lo comprobé a mano.
- El Teorema B y la Consecuencia 9 dan los tres puntos.
- «Qué queda» junta bien las cuatro consecuencias.

**Hecho 3, Lema D y criterio.**

- Hecho 3: todo prefijo de $C$ es un prefijo de $C'$. Una continuación de $C'$ sirve a $C$.
- Lema D: $z\le c-3$ pesa menos que $n$ y que $g$. El corolario del Lema H pide eso.
- El corolario pone a $z$ después de $Q_0$ en $C^-$. Eso da la $C$ original.
- En $B^-$ la pone después de un servidor de $Q_0$.
- En $E^-$ la pone después de un servidor de ese servidor.
- $B$ y $E$ son disposiciones de sus palabras porque $z$ es suelta en las dos.
- Criterio, de hilo a borrable: es el Lema H′, con $C\to B$.
- Criterio, de borrable a hilo: el Lema H pone a $z$ después de un servidor. Ese servidor es el hilo.
- «Toda falla sale de una reducida» vale por inducción en $c$.

**El dato de tres pasos.**

- $385\,560$ es la suma de los órdenes de bloques sobre toda palabra de 8 letras. Lo conté a mano.
- Si toda $D$ tiene cadena, la pila del prefijo de $c-3$ puntos se completa. La inferencia de la nota vale.

**Límites.**

- (a) a (d): son datos. Los repetí (§3.2).
- (e): es una lectura de los datos. No afirma más que ellos.
- (f): partir una pareja de $B$ conserva $C\to B$ y «muerta», por el Hecho 1. Lo demás es dato.

### 6.4 Antecedentes

- Busqué en el repositorio siete nombres y las cifras de la tabla del §6.
- Los nombres: «núcleo», «irreducible», «genérica», «borrable», «reducida», «Teorema B» y «Lema D».
- El método de quitar letras es de Tres pasos, §3. La nota lo cita.
- El Hecho 1 no tiene antecedente que yo haya hallado.
- Once puntos usa «partir» con otro sentido: escribir las letras de $B$ en una lista.
- La numeración «Consecuencia 13» sigue a la 12 de Pareja alta.
- «Quitar no conserva viva» tiene antecedente en Tres pasos, §7 (c) (objeción 14).
- «Borrable» aparece en Tres pasos, §7 (c), sin definición. La nota la define.
- Las fallas abstractas de $c\le 9$ tienen antecedente (objeción 14).
- Las fallas con tres parejas en $W_c$ tienen antecedente en Once puntos, §7.
- El dato de $c=11$ responde a los dos rasgos de Once puntos (objeción 14).
- No hallé publicadas las Proposiciones L, M y N.
- Tampoco hallé publicados el Teorema B, la Consecuencia 13 ni el Lema D.
- Otras notas usan los nombres «Teorema B», «Lema D» y «Proposición N» para otros enunciados. El §1 lo avisa.
- Fuera de la objeción 14, no hallé publicado nada que la nota presente como nuevo.
- La nota no contradice los datos publicados que comparé (§3.5).

### 6.5 Programas y registros

Carpeta: [revision_dos_parejas_en_el_medio](revision_dos_parejas_en_el_medio/). El guion `correr_todo.sh` regenera los registros. Usa un proceso por vez.

- `sh correr_todo.sh` hace las corridas cortas. Tarda de 8 a 11 minutos de procesador.
- `sh correr_todo.sh largas` hace diez corridas largas. Tardan unos 110 minutos en total.
- Ninguna corrida pasa de 22 minutos de procesador.
- El guion escribe los binarios en una carpeta temporal y la borra.

| Archivo | Qué hace | Registro |
|---|---|---|
| `motor.hpp` | Orden de Gale, servir, transición, continuaciones por programación dinámica, cima y (H). | |
| `formas.hpp` | «Rodeada», pareja liviana, letra pesada y la forma de la Proposición N. | |
| `nucleo.py` | Las definiciones en forma literal, en Python, y una búsqueda con poda. | |
| `validar.cpp` | Compara el motor con la fuerza bruta de la definición literal. | `validar.log` |
| `definiciones.py` | Compara `nucleo.py` con la forma literal. Comprueba la inversión y tres ejemplos. | `validar.log` |
| `bases.cpp` | Bases de L, M y N. | `bases.log`, `bases_M.log` |
| `directo.cpp` | Hechos 1 y 2, las tres proposiciones sin reducción y los límites (a) a (d). | `directo.log` |
| `fallas.cpp` | Búsqueda directa de fallas de dos pasos, con dos o tres parejas en $W_c$. | `fallas.log`, `fallas_c9.log`, `fallas_c7.txt`, `fallas_c8.txt`, `fallas_c9.txt` |
| `publicadas.cpp` | Teorema B, Consecuencia 12 y Lema D en las fallas publicadas. | `publicadas.log` |
| `romper.cpp` | Intentos de romper las hipótesis. Lista de las 220 muertas. Límite (f). | `romper.log` |
| `descenso.cpp` | Subida por inserción. | `descenso.log` |
| `once.cpp` | Ejemplos, ternas de palabras, familias, pares de palabras y cima, con $c=10$ y 11. | `once.log`, `once_familia11.log`, `once_pares.log`, `once_cima.log` |
| `ejemplos.py` | Ejemplos de la nota y del revisor. | `ejemplos.log` |
| `segunda.py` | Segunda escritura, en Python, de seis cuentas del revisor. No usa el motor. | `segunda.log`, `segunda_largas.log` |
| `correr_todo.sh` | Compila y corre todo. | |

- Todos los registros terminan sin errores.
- El motor coincide con la definición literal en 36 050 pares, hasta 5 letras (`validar.cpp`).
- El motor y `nucleo.py` dan las mismas cuentas hasta 5 letras.
- El motor y `segunda.py` dan los mismos pares muertos, hasta 7 letras (§4.4).
- El motor repite las cifras publicadas del §3.5.
- Mis listas de fallas son de $c=7$, 8 y 9. Usan el formato de las listas publicadas.
- Llevan la marca `#abstracta` en las ventanas no compatibles.
- Los registros cortos salen de una corrida de `sh correr_todo.sh` con el código final.
- Esa corrida tardó 494 segundos de procesador. Después cambié solo un comentario del guion.
- Los registros largos salen de corridas sueltas, con los comandos del guion.
- Comparé los binarios de esas corridas con los del código final. Son iguales byte por byte.
- No corrí entero el modo `largas` del guion.
- Usé tres programas de exploración para hallar la causa de dos diferencias (§3.1).
- No están en la carpeta. Sus cuentas quedaron en `directo.cpp`.
- Las siete primeras corridas largas tardaron 211, 291, 419, 1051, 922, 828 y 830 segundos.
- Las tres de `segunda.py` tardaron 1282, 493 y 285 segundos.
- Las dos primeras usaron una versión anterior de ese archivo.
- Después agregué las partes 5 y 6 y una columna en la parte 4. Las partes 2 y 3 no cambiaron.

### 6.6 Errores míos durante la revisión

- *Una hipótesis falsa.* Supuse que sin (H) toda disposición es viva. La cuenta la refutó. Hay 2, 8, 36 y 192 pares muertos sin (H), con 4 a 7 letras. No usé la hipótesis.
- *Una tabla lenta.* La primera tabla de continuaciones no terminaba con $c=9$. La cambié por otra y repetí $c=7$ y 8.
- *Una búsqueda lenta.* La primera subida por inserción buscaba «viva» en cada continuación. Pasé a tablas por par de palabras.
- *Rótulos.* `once.cpp` escribía «$W_{10}$» para todo $c$. Lo corregí antes de guardar los registros.
- *Un listado.* Listé una vez el directorio temporal compartido. Mostró nombres de archivos del autor. No abrí ninguno.
- *Una estimación mala.* Creí que cada reparto de los 45 pares tardaría 40 minutos. Tardaron 18 y 16.
- *Un binario viejo.* La corrida de `familia 11` era anterior al último cambio de `once.cpp`. La repetí con el binario final. Dio lo mismo. Las otras corridas largas usaron binarios iguales a los finales.
- *Una columna sin respaldo.* El borrador de la tabla del §4.5 mezclaba inserciones y disposiciones distintas. La rehíce con las cifras de `descenso.log`.
