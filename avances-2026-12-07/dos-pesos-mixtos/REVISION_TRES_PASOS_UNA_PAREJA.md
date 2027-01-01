Revisión hecha por otra instancia de IA (Claude). Ningún humano revisó este texto.

# Revisión de «Tres pasos con una pareja abajo: la lista ordenada»

*22 de diciembre de 2026. Revisor: otra instancia de IA, Claude Fable 5.2 (Anthropic).*

Nota revisada: [Tres pasos con una pareja abajo](TRES_PASOS_UNA_PAREJA.md). Versión leída: 185 líneas y 18 859 bytes. Se guardó el 22 de diciembre de 2026 a la 01:06:29. Su §8 dice «Pendiente». La nota no cambió durante la revisión.

## 1. Veredicto

- No hallé errores en los enunciados del cuerpo de la nota.
- Son siete: Proposición U′, Proposición Q, cota, método, Teorema T″ y Consecuencias 14 y 15.
- No hallé errores en las pruebas a mano. Las revisé paso por paso (§6.3).
- Repetí la base del Teorema T″ con un programa propio. Son 1 490 134 casos irreducibles y 12 209 246 listas. Todas tienen cadena.
- La tabla del §4 coincide columna por columna. Con $c=14$ no hay casos irreducibles.
- Revisé cada cadena dos veces con la definición: una en C++ y otra en Python.
- Repetí la cuenta directa hasta $c=10$: 9 995 298 casos y 79 406 604 listas. Coincide.
- Seguí la cuenta directa hasta $c=11$. Todas las listas tienen cadena (§4.9).
- Comprobé la Proposición U′ con la definición literal hasta $c=11$. Comprobé cada fila de su tabla.
- Repetí las cifras de los límites (a), (b) y (c). Todas coinciden. Ninguna cifra difiere (§3).
- Hago 10 objeciones: 2 medias y 8 menores. Ninguna es grave. Ningún enunciado del cuerpo cambia (§2).
- Objeción 1: la Consecuencia 15 depende de una nota sin publicar. El Resumen no lo avisa.
- Objeción 2: la Pregunta W no define «falla de dos pasos». Con tres parejas en $W_c$ la respuesta es no.
- Dato nuevo: todo caso excluido con una lista sin cadena viene de dos casos de $c=7$ (§4.1).
- Dato nuevo: con tres parejas en $W_{c-1}$ o en $W_c$ el Teorema T″ es falso. Pasa también en sistemas de ternas (§4.4).
- Dato nuevo: con dos parejas en $W_{c-2}$, pedir «$D$ tiene continuación» no alcanza desde $c=8$ (§4.3).
- No hallé antecedentes de la lista ordenada en el repositorio (§6.4).
- No hay prueba general. La nota no afirma ninguna.
- La nota no prueba la conjetura de Stanley ni la Conjetura A. No las nombra.
- La nota no prueba «la cima en tres ternas o más». Lo dice en su «Alcance».

## 2. Errores y objeciones

No hallé errores graves. Ningún enunciado del cuerpo cambia.

| N.º | Gravedad | Lugar | Objeción |
|---|---|---|---|
| 1 | media | Resumen y §5 | La Consecuencia 15 depende de una nota sin publicar. El Resumen no lo avisa. |
| 2 | media | §1 y §5 | La Pregunta W no define «falla de dos pasos». Con tres parejas en $W_c$ la respuesta es no. |
| 3 | menor | §5 y §7 | Dos frases sobre las fallas de dos pasos omiten condiciones. |
| 4 | menor | §6 (c) | «Tiene que pedir que $D$ tenga continuación» no alcanza desde $c=8$. Falta una cita. |
| 5 | menor | Resumen | La línea de la Proposición Q omite dos hipótesis. |
| 6 | menor | §6 (a) | Las cifras 6, 12 y 20 no dicen qué casos cuentan. |
| 7 | menor | §6 (b) | Las 892 listas no tienen continuación. La nota dice menos. |
| 8 | menor | §2 | El caso $P\subsetneq S$ cita (G2) sin dar la biyección. |
| 9 | menor | §3 y §4 | La cota baja a $c\le 12$. La columna $c=13$ sale de la de $c=12$. |
| 10 | menor | §1 | (G1) y (G2) repiten (O1) y (O2) con otro nombre. |

### Objeción 1 (media). La Consecuencia 15 depende de una nota sin publicar

**Citas.**

- Resumen: «**Consecuencia 15 (§5).** Sea un primer prefijo malo con la cima en exactamente dos ternas. Entonces $W_{c-2}$ tiene dos parejas o más.»
- §5, prueba: «Por la Consecuencia 13 de [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md), $W_{c-1}$ tiene exactamente dos parejas y $W_{c-2}$ tiene al menos una.»

**Argumento (a mano).**

- La Consecuencia 13 sale del Teorema B de «Dos parejas en el medio».
- Esa nota no está publicada. Tiene una revisión aparte. No revisé su Teorema B.
- El Resumen enuncia la Consecuencia 15 sin esa condición.
- Cuatro enunciados no dependen de esa nota: las Proposiciones U′ y Q, el Teorema T″ y la Consecuencia 14.
- Sin esa nota queda un enunciado más débil. Sale de la Consecuencia 9 de [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md).
- Enunciado débil: pasa una de dos cosas. O $W_{c-1}$ tiene tres parejas o más. O tiene exactamente dos y $W_{c-2}$ tiene dos o más.
- Prueba. La Consecuencia 9 da dos casos. En el segundo, $W_{c-1}$ tiene exactamente dos parejas y $W_{c-2}$ tiene alguna.
- Supongamos que $W_{c-2}$ tiene exactamente una. Valen las hipótesis del Teorema T″. El argumento de la pila da la contradicción.
- El cuadro del §5 tiene cuatro líneas. La segunda es la Consecuencia 13. La tercera es la Consecuencia 15.
- Entonces esas dos líneas dependen de la nota sin publicar. La primera y la cuarta no.

**Propuesta.**

- Enunciá la Consecuencia 15 en dos partes: el enunciado débil, y el fuerte «con la Consecuencia 13».
- Avisá en el Resumen que el enunciado fuerte y el cuadro dependen de «Dos parejas en el medio».

### Objeción 2 (media). La Pregunta W no define «falla de dos pasos»

**Citas.**

- §1: «Las definiciones son las de [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §1: palabra, disposición, prefijo, orden de Gale, servir y transición.»
- §5: «**Pregunta W.** En un sistema de ternas, ¿toda falla de dos pasos tiene a lo sumo una pareja en $W_{c-2}$?»

**Argumento.**

- «Falla de dos pasos» no está en la lista del §1. La nota no la define.
- El §1 de «Tres pasos con dos parejas» tampoco la define.
- La definición está en [Dos pasos con la pareja pesada alta](DOS_PASOS_PAREJA_ALTA.md), §1.
- Ahí la ventana fija una cima: $W_c$ tiene exactamente dos parejas.
- La Pregunta W no nombra esa condición. El cuadro del §5 usa la misma palabra.
- Sin esa condición la respuesta es no (cómputo).

**Cómputo.**

- `ventana.cpp censo` busca las fallas de dos pasos con exactamente tres parejas en $W_c$. No usa lemas.
- Cuenta las fallas en sistemas de ternas con dos parejas en $W_{c-2}$.
- Son 0 con $c=6$ y con $c=7$. Son 776 con $c=8$ y 36 424 con $c=9$.
- Ejemplo con $c=8$: $W_6=\{0,2\},\{1,3\}$, $W_7=\{0,1\},\{2,4\},\{3,5\}$, $W_8=\{0,4\},\{1,5\},\{2,3\}$ y $C=[0\,2]\;4\;5\;[1\,3]$.
- Las ocho ternas son compatibles. $C$ tiene cuatro continuaciones en $W_7$. Ninguna sigue en $W_8$.
- `ejemplos.py` repite ese ejemplo con la definición literal y fuerza bruta.

**Alcance.**

- Con exactamente dos parejas en $W_c$ la pregunta está bien planteada.
- Una respuesta afirmativa da lo que la nota dice.
- La razón: en el cuadro, $C$ es una falla de dos pasos. Por la Consecuencia 15, $W_{c-2}$ tiene dos parejas o más.
- Con esa lectura no hallé contraejemplos. Mi búsqueda directa llega a $c=10$ (§4.7).

**Propuesta.**

- Agregá la definición de «falla de dos pasos» al §1, con su cita.
- Escribí la pregunta con «$W_c$ con exactamente dos parejas».

### Objeción 3 (menor). Dos frases sobre las fallas de dos pasos

**Citas.**

- §5: «El control inverso de la nota anterior halla todas las fallas de dos pasos hasta $c=11$, con palabras abstractas.»
- §7: «La nota anterior halla 224 fallas de dos pasos con una pareja en $W_9$. El Teorema T″ las cubre.»

**Argumento sobre la primera.**

- «Dos parejas en el medio», §6, dice otra cosa: el control busca «con palabras abstractas y (H)».
- Ahí $W_c$ tiene exactamente dos parejas.
- El control usa la Consecuencia 12 para armar las disposiciones. Su modo directo coincide «hasta $c=9$».
- Entonces las filas de $c=10$ y $c=11$ dependen de la Consecuencia 12.
- La frase omite tres cosas: (H), las dos parejas de $W_c$ y el uso de la Consecuencia 12.
- En un sistema de ternas vale (H). La omisión no cambia la Pregunta W.

**Argumento sobre la segunda.**

- La nota hermana escribe: 224 fallas «con una pareja en $W_{c-2}$ distinta de $\{u,v\}$».
- $\{u,v\}$ es la pareja liviana de $W_c$. La frase del §7 omite esa condición.
- Con palabras abstractas hay fallas con la pareja liviana en $W_{c-2}$. Son 8, 72, 576 y 4800 con $c=7$ a 10 (§4.7).
- Esas ventanas son casos excluidos. El Teorema T″ no las cubre.

**Cómputo.** Mi búsqueda directa no usa lemas ni (H). Da las mismas cifras con $c=7$, 8, 9 y 10 (§3.4). No repetí $c=11$.

**Propuesta.**

- En el §5 escribí «con exactamente dos parejas en $W_c$ y con (H)». Decí que desde $c=10$ la búsqueda usa la Consecuencia 12.
- En el §7 escribí «con una pareja en $W_9$ distinta de la pareja liviana de $W_{11}$».

### Objeción 4 (menor). «Tiene que pedir que $D$ tenga continuación»

**Cita.** §6 (c): «Entonces un lema de tres pasos con dos parejas en $W_{c-2}$ tiene que pedir que $D$ tenga continuación. Ese enunciado no pasa por la reducción: quitar una letra no conserva «tiene continuación».»

**Argumento.**

- La primera frase da una condición necesaria. Es correcta.
- La condición no alcanza. Desde $c=8$ hay disposiciones $D$ con continuación y sin cadena de tres pasos.
- Pasa también en sistemas de ternas.
- En todas, ninguna continuación de $D$ sigue en $W_{c-1}$.
- O sea: $D$ es una falla de dos pasos de la ventana $W_{c-3}$, $W_{c-2}$, $W_{c-1}$.
- La segunda frase es correcta. No cita su antecedente.
- El antecedente es «Tres pasos con dos parejas», §7 (c). Da el ejemplo y dos cifras (§3.4).

**Cómputo (`ventana.cpp tres`, un programa).**

- La unidad es $(D,W_{c-2},W_{c-1},W_c)$, con $D$ con continuación en $W_{c-2}$.
- $W_{c-2}$ tiene exactamente dos parejas. $W_{c-1}$ y $W_c$ tienen a lo sumo dos.
- Con $c=6$ y con $c=7$ no hay unidades sin cadena de tres pasos.
- Con $c=8$ hay 5736. De ellas, 1360 están en sistemas de ternas.
- Con $c=9$ hay 89 640. De ellas, 27 216 están en sistemas de ternas.
- Las cifras son $24\cdot 239$ y $216\cdot 415$: las fallas de dos pasos de $c-1$, por las palabras $W_c$.
- Ejemplo con $c=8$: $W_5$ sin parejas, $D=0\;1\;2\;3\;4$, $W_6=\{0,4\},\{1,5\}$ y $W_7=\{0,1\},\{2,3\}$.
- $D$ sigue en $[0\,4]\;2\;3\;[1\,5]$ y en $[0\,4]\;3\;2\;[1\,5]$. Ninguna sigue en $W_7$. Es la familia $F$ con $c-1$.
- Si $D$ tiene una cadena $D\to C\to B$, no hallé fallas hasta $c=9$.

**Otra precisión.** «Con dos parejas» quiere decir «con exactamente dos». Los totales 36, 990 y 20 250 lo confirman.

**Propuesta.**

- Escribí que el lema tiene que pedir una cadena $D\to C\to B$.
- Agregá el ejemplo de $c=8$. Escribí «exactamente dos parejas».
- Citá «Tres pasos con dos parejas», §7 (c), en la última frase.

### Objeción 5 (menor). La línea de la Proposición Q en el Resumen

**Cita.** Resumen: «Entonces «toda lista ordenada tiene cadena» vale en todos los casos si vale en los casos irreducibles. Esos casos tienen $c\le 13$.»

**Argumento (a mano).**

- La segunda frase vale con a lo sumo dos parejas en $W_{c-1}$ y en $W_c$. El Resumen no lo dice.
- Sin esa condición la cota es otra. Con tres parejas en una palabra es $c\le 15$.
- La primera frase no dice de qué familia habla.
- El §3 enuncia bien las dos cosas: una familia cerrada, con parejas acotadas.

**Propuesta.** Escribí «en una familia cerrada por quitar letras genéricas» y «con a lo sumo dos parejas en $W_{c-1}$ y en $W_c$».

### Objeción 6 (menor). Las cifras 6, 12 y 20

**Cita.** §6 (a): «Con $c=8$, 9 y 10 hay 6, 12 y 20 listas sin cadena en casos excluidos.»

**Argumento.**

- La base del §4 cuenta casos irreducibles. Estas cifras cuentan todos los casos excluidos.
- Con $c=8$, 9 y 10 ningún caso excluido irreducible tiene una lista sin cadena (cómputo).
- La frase no dice cuál de las dos cuentas usa.
- Hay un dato más fuerte, y la nota no lo da (§4.1).

**Propuesta.** Escribí «contando todos los casos excluidos, sin reducción». Agregá el dato del §4.1 si otro programa lo repite.

### Objeción 7 (menor). Las 892 listas no tienen continuación

**Cita.** §6 (b): «de 1 074 837 listas, 892 no tienen cadena.»

**Argumento (cómputo, un programa).**

- Las 892 listas no tienen ninguna continuación en $W_7$. El obstáculo es de un paso.
- La lista del ejemplo, $0\;2\;3\;1\;[4\,5]$, tampoco tiene continuación en $W_7$. `ejemplos.py` lo repite.
- «No tienen cadena» es correcto y dice menos.

**Propuesta.** Escribí «no tienen continuación en $W_7$».

### Objeción 8 (menor). El caso $P\subsetneq S$ de la Proposición U′

**Cita.** §2: «Por (G3), $S_j\preceq P$. La letra que falta de $S_{j+1}$ pesa menos que $c-3$, y $c-3$ no está en $P$. Por (G2), $S_{j+1}\preceq P\cup\{c-3\}$.»

**Argumento (a mano).**

- (G2) pide una biyección. La relación $S_j\preceq P$ no nombra ninguna.
- La biyección sale de la razón de (G3): la $i$-ésima letra de $S_j$ va a la $i$-ésima de $P$.
- Se agrega $s_{j+1}\mapsto c-3$. Ahí sí aplica (G2).
- El paso es correcto. Falta una frase.

**Propuesta.** Escribí: «La biyección de (G3) lleva $S_j$ a $P$. Agregamos $s_{j+1}\mapsto c-3$.»

### Objeción 9 (menor). La cota baja a $c\le 12$

**Citas.**

- §3: «Una letra $z$ es *genérica* si $z\le c-4$, $z$ no es $p$ ni $q$, y $z$ está suelta en $W_{c-1}$ y en $W_c$.»
- §3: «Entonces $c-5\le 8$, o sea $c\le 13$.»

**Argumento (a mano; es del revisor y nadie lo revisó).**

- Sea $z=c-3$, con $z\ne q$ y $z$ suelta en $W_{c-1}$ y en $W_c$.
- Quitar $z$ da un caso con $c-1$: queda $q\le c-4$.
- $z$ es la última letra de $L_S$. Quitarla da la lista ordenada del caso menor.
- $Q_0$ es el prefijo total de $L'$. El Lema H admite prefijos totales.
- $z$ pesa menos que $c-2$ y que $c-1$. La prueba de la Proposición Q sigue igual.
- Entonces alcanza con los casos sin letras genéricas y con la letra $c-3$ no quitable.
- Ahí toda letra de 0 a $c-3$ está en alguna pareja. Las excepciones son $p$ y $q$.
- Queda $c-4\le 8$, o sea $c\le 12$, para todo $q$.

**Cómputo.**

- `base.cpp` con `ext=1` cuenta los casos sin letras genéricas y sin la letra $c-3$ quitable.
- Son 745 067 casos y 6 104 623 listas, con $c$ de 4 a 12. Con $c=13$ no hay ninguno.
- Es la mitad exacta de la base.
- La razón: un caso irreducible es uno de esos, o uno de esos con una letra agregada.
- `prop_q.py` arma y revisa las cadenas con la letra $c-3$, hasta $c=8$.

**Lectura.** No es un error. La base de la nota es correcta y tiene el doble de casos.

**Propuesta.** Dejá la base como está. Agregá una frase: la columna $c=13$ sale de la columna $c=12$.

### Objeción 10 (menor). Nombres repetidos

**Cita.** §1: «Usamos tres hechos del orden de Gale.»

**Argumento.**

- (G1) es (O1) de «Dos pasos con la pareja pesada alta», §1, palabra por palabra.
- (G2) es (O2) de esa nota, con una biyección en lugar de una función inyectiva.
- La carpeta ya usa «G1» para otra cosa: la Pregunta G1 del [puente](DOMINANCIA_DE_UN_LADO.md), §6.
- «Proposición Q» comparte letra con las Conjeturas Q y Q′ de [Último punto libre](ULTIMO_PUNTO_LIBRE.md), §8.
- «U′» ya nombró un «Lema U′» en la primera versión del puente (§6.4).
- El §1 avisa: «Los nombres de los enunciados valen dentro de esta nota.» Alcanza para los enunciados.

**Propuesta.** Citá (O1) y (O2) en lugar de repetirlos, o decí que son los mismos.

## 3. Cifras que coinciden y cifras que difieren

### 3.1 Cifras que difieren

Ninguna.

### 3.2 Cifras de la nota que coinciden

Todos los programas son del revisor.

| Lugar | Cifra de la nota | Cifra del revisor | Programas |
|---|---|---|---|
| Resumen y §4 | 1 490 134 casos irreducibles | 1 490 134 | `base.cpp`, `verificar.py` |
| Resumen y §4 | 12 209 246 listas, todas con cadena | 12 209 246, todas con cadena | `base.cpp`, `verificar.py` |
| §4, tabla, casos | 32, 596, 6540, 40 896, 148 815, 326 205, 436 590, 349 020, 153 090, 28 350 y 0 | las mismas once cifras | `base.cpp`, `verificar.py` |
| §4, tabla, listas | 32, 784, 11 708, 101 748, 523 593, 1 646 001, 3 191 670, 3 717 900, 2 377 620, 638 190 y 0 | las mismas once cifras | `base.cpp`, `verificar.py` |
| §3, cota | $c\le 13$ | con $c=14$ hay 0 casos | `base.cpp`; a mano |
| §4, cuenta directa | 9 995 298 casos hasta $c=10$ | 9 995 298 | `base.cpp`, `formulas.py` |
| §4, cuenta directa | 79 406 604 listas, todas con cadena | 79 406 604, todas con cadena | `base.cpp`, `formulas.py` |
| §4 | 77 490 ternas con $c=9$ | 77 490 | `uprima.cpp`, `ejemplos.py` |
| §6 (a) | dos casos excluidos con una lista sin cadena, $c=7$ | 2 | `base.cpp`, `ejemplos.py` |
| §6 (a) | 6, 12 y 20 listas sin cadena con $c=8$, 9 y 10 | 6, 12 y 20 | `base.cpp` |
| §6 (b) | 1 074 837 listas con $S$ en todos los órdenes | 1 074 837 | `base.cpp` |
| §6 (b) | 892 sin cadena, todas con $p=4$ y $\lvert S\rvert=4$ | 892, todas con $p=4$ y $\lvert S\rvert=4$ | `base.cpp` |
| §6 (c) | 2 de 36 con $c=6$ | 2 de 36 | `uprima.cpp`, `ejemplos.py`, `ventana.cpp` |
| §6 (c) | 34 de 990 con $c=7$ | 34 de 990 | `uprima.cpp`, `ejemplos.py`, `ventana.cpp` |
| §6 (c) | 428 de 20 250 con $c=8$ | 428 de 20 250 | `uprima.cpp`, `ejemplos.py`, `ventana.cpp` |
| §5 y §7 | 224 fallas con $c=11$ en tres ternas de palabras | 32, 112 y 80: 224 | `ventana.cpp` |

Notas a la tabla.

- La cuenta directa da 32, 660, 8424 y 70 760 casos con $c=4$ a 7.
- Da 424 815, 1 972 467 y 7 518 140 casos con $c=8$, 9 y 10.
- Sus listas son 32, 880, 15 444 y 183 976 con $c=4$ a 7.
- Son 1 614 297, 11 271 240 y 66 320 735 listas con $c=8$, 9 y 10.
- `formulas.py` compara esas cifras con una fórmula cerrada. Coinciden.
- `verificar.py` repite la cuenta directa hasta $c=9$. Enumera los casos y revisa otra vez cada cadena.
- Fórmula de los casos: $\binom{c-2}{2}\,f(c-1)\,\bigl(f(c)-1-\binom{c-2}{2}\bigr)$, con $f(n)=1+\binom n2+\tfrac12\binom n2\binom{n-2}2$.
- Fórmula de las listas: la misma, con $\sum_{p<q\le c-3}2^p$ en lugar de $\binom{c-2}{2}$.
- Conté a mano tres columnas de la tabla del §4: $c=4$, $c=5$ y $c=13$.
- Con $c=13$: $45\cdot 70\cdot 9=28\,350$ casos y $630\cdot 1013=638\,190$ listas.
- Las 224 fallas de $c=11$: comprobé las tres ternas de palabras. No comprobé que no haya otras.
- Mi registro da las cuentas por valor de $p$. No las comparé con el registro del autor: no lo leí.

### 3.3 Ejemplos de la nota que comprobé

`ejemplos.py` usa solo la definición literal. Todas sus comprobaciones dan bien.

- §1: las dos listas de $c=11$, $p=1$ y $q=8$.
- §6 (a): los dos casos de $c=7$. La lista $[0\,1]\;2\;3\;4$ tiene 4 continuaciones y ninguna cadena.
- §6 (a): en los dos casos, las 66 disposiciones de $W_4$ tienen una cadena de tres pasos.
- §6 (b): $D=0\;2\;3\;1\;4$ continúa en $0\;2\;3\;1\;[4\,5]$. Esa lista no tiene continuación en $W_7$.
- §6 (b): $0\;1\;2\;3\;[4\,5]\to[0\,1]\;[2\,3]\;4\;5\;6\to 0\;1\;2\;3\;4\;5\;6\;7$.
- §6 (c): $W_4=\{0,1\},\{2,3\}$ y $D=0\;2\;1$. $D$ no tiene continuación.
- §7: las cuatro cadenas de $c=11$. Cada lista es la lista ordenada. Valen las dos transiciones.
- §7: la nota no escribe $W_{11}$. Lo leí de las cadenas: $\{1,2\},\{3,4\}$.
- §7: las tres ternas de palabras son compatibles. $\{p,q\}$ no es pareja de $W_{11}$.

### 3.4 Datos publicados que comparé

- «Dos pasos con la pareja pesada alta», §6, da 24 fallas de dos pasos con $c=7$.
- De ellas, 16 son de sistemas y 8 tienen $\{0,1\}$ en $W_5$ y en $W_7$. Mi búsqueda directa da 24, 16 y 8.
- «Dos parejas en el medio», §6, tabla: 24, 216, 1728 y 14 544 fallas con $c=7$ a 10. Mi búsqueda directa da las mismas.
- La misma tabla: 16, 144, 1152 y 9744 en sistemas de ternas. Mi búsqueda da las mismas.
- La misma tabla: ninguna falla con una pareja en $W_{c-2}$ distinta de $\{u,v\}$, hasta $c=10$. Mi búsqueda da ninguna.
- No comparé las sumas de control de esa tabla. La nota no dice cómo se calculan.
- La misma nota, §6: en las tres ternas de palabras de $c=11$, toda $D$ llega en tres pasos.
- Son 385 560 disposiciones por terna de palabras. Mi cuenta de disposiciones de $W_8$ da 385 560.
- Dos comprobaciones mías dan ese dato: la Proposición U′ literal con $c=11$ y las cuatro cadenas del §7.
- [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7: las fallas están en 2, 6, 12 y 22 ternas de palabras. Mi búsqueda da 2, 6, 12 y 22.
- «Tres pasos con dos parejas», Consecuencia 8: sin parejas en $W_{c-2}$, toda disposición llega en tres pasos.
- Pide a lo sumo dos parejas en $W_{c-1}$ y en $W_c$. Mi búsqueda directa no halla fallas hasta $c=9$.
- «Tres pasos con dos parejas», §7 (c): quitar una letra deja una disposición sin continuación.
- Pasa en 4 de 1652 casos con 4 letras viejas. Pasa en 116 de 35 936 con 5.
- `uprima.cpp quitar` da 4 de 1652 y 116 de 35 936. Los totales suman las corridas de 0, 1, 2 y 3 parejas.
- Su ejemplo es $C=0\;2\;1\;3$, con $\{0,1\},\{2,4\}$ y $z=3$. Mi programa halla el mismo. `ejemplos.py` lo repite.
- La nota no contradice ningún dato publicado que yo haya comparado.

## 4. Datos nuevos del revisor

Son datos de programas del revisor. Nadie los repitió. No son teoremas. Cada dato dice cuántos programas lo dan. Mis programas no son independientes entre sí: tienen el mismo autor.

### 4.1 Casos excluidos: solo dos casos irreducibles fallan

- `base.cpp` con `excl=1` recorre los casos excluidos irreducibles.
- `verificar.py` enumera otra vez la familia y revisa otra vez las cadenas.
- Hay casos de este tipo con $c$ de 4 a 11. Con $c\ge 12$ no hay ninguno.
- Casos por $c$: 8, 104, 756, 3030, 6690, 8100, 5040 y 1260.
- Listas por $c$: 8, 136, 1338, 7372, 22 578, 38 016, 32 715 y 11 115.
- Solo dos listas no tienen cadena. Son las de los dos casos de $c=7$ de la nota.
- Consecuencia (por la Proposición Q, a mano). Sea un caso excluido con una lista sin cadena. Quitar todas sus letras genéricas da uno de esos dos casos.
- La razón: la familia de los casos excluidos es cerrada. La Proposición Q no usa el punto 3.
- Forma que queda: $W_c=\{p,q\},\{a,b\}$ con $q<a<b\le c-4$; y $W_{c-1}=\{p,c-3\},\{q,c-2\}$ o $\{p,c-2\},\{q,c-3\}$.
- La recíproca no vale. Con $c=8$ solo fallan los casos con $p=0$ y $q=1$.
- La cuenta directa da lo mismo: 2, 6, 12 y 20 listas, todas con $p=0$, $q=1$ y $S=\emptyset$.
- Los casos de esa forma con $p=0$ y $q=1$ son $2\binom{c-5}{2}$. Entonces, hasta $c=10$, fallan todos ellos y ningún otro.
- Lectura: la prueba del Teorema T″ cubre más casos. Cubre los casos excluidos que no vienen de esos dos.
- Usa la Proposición Q y mi base de casos excluidos irreducibles.
- No extrapolo. Es una base de cómputo del revisor. Nadie la repitió.

### 4.2 Tres pasos por búsqueda directa, con una pareja en $W_{c-2}$

- `ventana.cpp tres` no usa listas ni reducción. Recorre toda $D$ de toda palabra $W_{c-3}$.
- Busca una cadena $D\to C\to B\to E$ con toda continuación $C$. Un programa.
- $W_{c-2}$ tiene exactamente una pareja. $W_{c-1}$ y $W_c$ tienen a lo sumo dos.
- Hay 5 113 020 unidades $(D,W_{c-2},W_{c-1},W_c)$ con $c=7$.
- Hay 204 882 750 con $c=8$ y 7 685 845 650 con $c=9$.
- Ninguna unidad queda sin cadena de tres pasos. Coincide con la Consecuencia 14.
- Las unidades incluyen los casos excluidos. Tampoco ahí hay fallas, hasta $c=9$.
- La nota lo dice solo para los dos casos de $c=7$.
- Lectura: el punto 3 hace falta para las listas. Hasta $c=9$ no hace falta para los tres pasos.
- Con $c=5$ y con $c=6$ el buscador lento literal repite cada respuesta.

### 4.3 Dos parejas o más en $W_{c-2}$

- El mismo programa, con exactamente dos parejas en $W_{c-2}$. Las cifras están en la objeción 4.
- Toda unidad sin cadena de tres pasos tiene una $D$ sin cadena $D\to C\to B$.
- Dicho de otro modo: si $D\to C\to B$ para algún $C$ y algún $B$, hay cadena de tres pasos. Vale hasta $c=9$.
- Con exactamente tres parejas en $W_{c-2}$ no hay unidades sin cadena. Lo miré con $c=8$ y con $c=9$.
- Ahí hay más disposiciones sin continuación: 1896 de 6750 pares con $c=8$.
- Con $c=9$ son 70 738 de 387 450 pares.
- El límite (c) con $c=9$: 5280 de 387 450 pares sin continuación (`uprima.cpp dos`).
- «Quitar una letra no conserva «tiene continuación»»: lo conté con `uprima.cpp quitar`.
- Con dos parejas en la palabra nueva pasa 4, 116 y 1716 veces. Son las cuentas de $c=7$, 8 y 9.
- Las dos primeras cifras ya estaban publicadas (§3.4). La tercera es nueva.
- Con tres parejas en la palabra nueva pasa 12 572 veces con $c=9$. Con $c\le 8$ no pasa.
- Con una pareja o ninguna no pasa: ahí toda disposición tiene continuación.
- No extrapolo. La nota recuerda que el dato de $c=11$ ya rompió un enunciado parecido.

### 4.4 Tres parejas en $W_{c-1}$ o en $W_c$

La nota dice en el §6 (d): «No se buscó.» Busqué, con un programa (`base.cpp`, sin reducción).

- Tres parejas en $W_{c-1}$ y a lo sumo dos en $W_c$, con el punto 3. El menor $c$ posible es 7.
- Con $c=7$: 45 240 listas y 8468 sin cadena. En sistemas de ternas: 3900 listas y 925 sin cadena.
- Con $c=8$: 1 334 655 listas y 166 358 sin cadena. En sistemas: 271 548 y 34 019.
- Ninguna de esas listas tiene continuación en $W_{c-1}$. El obstáculo es de un paso.
- Ejemplo en un sistema: $W_5=\{0,1\}$, $W_6=\{0,3\},\{1,4\},\{2,5\}$ y la lista $[0\,1]\;2\;3\;4$.
- Tres parejas en $W_c$ y a lo sumo dos en $W_{c-1}$, con el punto 3. El menor $c$ posible es 6.
- Con $c=6$: 3432 listas y 105 sin cadena. En sistemas: 330 y 12.
- Con $c=7$: 142 740 y 723. En sistemas: 22 620 y 154.
- Con $c=8$: 2 714 625 y 2921. En sistemas: 694 431 y 899.
- Todas esas listas tienen continuación en $W_{c-1}$. Ninguna continuación sigue.
- Ejemplo en un sistema: $W_4=\{0,1\}$, $W_5=\{0,2\},\{3,4\}$, $W_6=\{0,3\},\{1,5\},\{2,4\}$ y la lista $[0\,1]\;2\;3$.
- Esas $W_5$ y $W_6$ son las del límite (b) de «Tres pasos con dos parejas», §7.
- Entonces el Teorema T″ es falso con tres parejas en $W_{c-1}$. También es falso con tres en $W_c$.

Los tres pasos, con el mismo cambio (`ventana.cpp tres`, un programa).

- Tres parejas en $W_{c-1}$: hay $D$ sin cadena de tres pasos desde $c=7$. Son 14 732 unidades; 2144 en sistemas.
- En todas, ninguna continuación de $D$ sigue en $W_{c-1}$.
- Ejemplo: $D=0\;1\;2\;3$, $W_5=\{3,4\}$ y $W_6=\{0,3\},\{1,4\},\{2,5\}$.
- Tres parejas en $W_c$: hay $D$ sin cadena de tres pasos con $c=6$. Son 308 unidades; 28 en sistemas.
- Ejemplo: $D=1\;0\;2$, $W_4=\{1,2\}$, $W_5=\{0,1\},\{3,4\}$ y $W_6=\{0,4\},\{1,3\},\{2,5\}$.
- Con tres parejas en $W_c$ no hallé ninguna con $c=7$ ni con $c=8$.
- `ejemplos.py` repite los cuatro ejemplos con la definición literal.

### 4.5 El orden de $S$

- Con $c\le 7$ toda lista con $S$ en cualquier orden tiene cadena. Recorrí todos los casos, sin reducción.
- Con $c=8$ y todos los casos: 3 540 125 listas y 892 sin cadena. Son las mismas 892 de los casos irreducibles.
- Las 892 están en 223 casos, cuatro por caso.
- Con palabras compatibles y $c=8$: 1 412 125 listas y 472 sin cadena, en 118 casos.
- El ejemplo de la nota tiene palabras compatibles.
- Un programa (`base.cpp orden=todos`).

### 4.6 La cota $c\le 12$

- Está en la objeción 9.
- Casos por $c$, de 4 a 8: 32, 564, 5976, 34 920 y 113 895.
- Casos por $c$, de 9 a 12: 212 310, 224 280, 124 740 y 28 350.
- Todas las listas tienen cadena.

### 4.7 Fallas de dos pasos por búsqueda directa

- `ventana.cpp censo` recorre toda palabra $W_{c-2}$ y toda disposición $C$.
- Recorre toda palabra $W_{c-1}$ y toda cima de dos parejas.
- No usa lemas. No pide (H) ni parejas separadas. Un programa.
- Fallas con $c=7$, 8, 9 y 10: 24, 216, 1728 y 14 544. Todas cumplen (H).
- En todas, $W_{c-1}$ tiene exactamente dos parejas.
- En todas, $W_{c-2}$ no tiene parejas o tiene solo $\{u,v\}$, la pareja liviana de $W_c$.
- Las segundas son 8, 72, 576 y 4800. Ninguna está en un sistema de ternas.
- Entonces coincide la frase de la nota: «Con $c\le 10$ no tiene ninguna, o tiene la pareja liviana de $W_c$.»
- La fila de $c=10$ no depende aquí de la Consecuencia 12.
- Con tres parejas en $W_c$ hay más fallas. Son 1032, 19 356, 266 370 y 4 017 324, con $c=6$ a 9.
- De ellas, en sistemas de ternas: 270, 6604, 110 104 y 1 879 440.
- En sistemas y con dos parejas en $W_{c-2}$: 0, 0, 776 y 36 424 (objeción 2).

### 4.8 Palabras compatibles

- El Teorema T″ vale con palabras abstractas. Entonces vale con palabras compatibles.
- De los 1 490 134 casos irreducibles, 1 231 622 tienen las tres palabras compatibles. Tienen 10 997 580 listas.
- Con $c=12$ y con $c=13$ todos los casos irreducibles son compatibles.
- Los límites (b) y (c) pasan también con palabras compatibles. El límite (a) no: es su definición.
- Los contraejemplos de los §4.3 y §4.4 existen también con palabras compatibles.
- No hallé ningún enunciado de la nota que cambie al pedir compatibilidad.

### 4.9 Cuenta directa con $c=11$

- La nota llega a $c=10$. Seguí con $c=11$, en cuatro corridas.
- Son 24 555 024 casos y 342 406 168 listas. Todas tienen cadena.
- La fórmula del §3.2 da las mismas dos cifras.
- Un programa (`base.cpp modo=todo`). Cada cadena pasó la revisión literal en C++.

### 4.10 Proposición U′ y Proposición Q, caso por caso

- `uprima.cpp` sigue la prueba de la Proposición U′ en cada prefijo de cada disposición.
- Comprueba el caso de $P$, la fila de la tabla y las imágenes.
- Comprueba las letras que quedan y el prefijo $V$.
- En las filas 4 y 5 prueba toda letra $h$ posible.
- Ternas con $c=4$ a 8: 1, 9, 72, 660 y 6750.
- Ternas con $c=9$, 10 y 11: 77 490, 987 840 y 13 880 160. Sin fallas.
- Las cinco filas aparecen. Con $c=11$ la fila 1 tiene 25 023 600 prefijos.
- Las filas 2 y 3 tienen 12 670 560 cada una. Las filas 4 y 5 tienen 5 871 744 y 13 417 902.
- La lista con $S$ en el orden de $D$ también continúa a $D$. Vale en todas las ternas.
- `prop_q.py` arma las cadenas de la Proposición Q con todo hilo posible, hasta $c=8$.
- Con $c=8$: 1 564 894 listas con letra genérica y 2 834 594 cadenas armadas. Todas pasan la revisión literal.
- En 12 de esas listas el caso menor no tiene cadena: son casos excluidos. Ahí la proposición no dice nada.

### 4.11 Intentos de romper que no rompieron

- Busqué más casos excluidos irreducibles con listas sin cadena. Hay solo los dos de $c=7$ (§4.1).
- Busqué fallas de tres pasos en casos excluidos, con una pareja en $W_{c-2}$. No hay hasta $c=9$ (§4.2).
- Busqué un caso del Teorema T″ sin cadena con la cuenta directa. No hay hasta $c=11$ (§4.9).
- Busqué una diferencia entre palabras abstractas y compatibles. No cambia ningún enunciado (§4.8).
- Busqué una respuesta negativa a la Pregunta W, con dos parejas en $W_c$. No hay hasta $c=10$ (§4.7).
- Busqué una falla de la Proposición U′ con todo emparejamiento de $W_{c-3}$. No hay hasta $c=11$ (§4.10).
- Busqué una falla de la Proposición Q con todo hilo y con la letra $c-3$. No hay hasta $c=8$.
- Busqué otra falla de tres pasos con dos parejas en $W_{c-2}$: una $D$ con cadena $D\to C\to B$. No hay hasta $c=9$ (§4.3).
- Comparé el buscador rápido con el buscador lento literal. No difieren.

## 5. Qué no revisé

- No leí los programas ni los registros del autor. La consigna lo prohíbe.
- Entonces no sé si esos programas hacen lo que el §7 dice. No comparé tiempos.
- No comparé las cuentas por $p$ con el registro del autor.
- No revisé la frase «usa otra búsqueda» del §4. El §7 dice que el segundo control importa otro control.
- No repetí el censo de fallas de dos pasos con $c=11$. Comprobé solo las tres ternas de palabras del §7.
- Entonces no comprobé «En todas, $W_{c-2}$ tiene a lo sumo una pareja» con $c=11$.
- No revisé las pruebas de «Dos parejas en el medio»: ni el Teorema B ni la Consecuencia 13.
- No revisé las pruebas de las Consecuencias 9, 11 y 12. Revisé solo que la nota las cita bien.
- No repetí «hasta 11 puntos no hay ninguno». Es un dato de «Once puntos».
- No revisé un resultado anterior: la cima de un primer prefijo malo está en dos ternas o más. Está en «Once puntos», §7.
- La cuenta directa llega a $c=11$. No la hice con $c=12$ ni con $c=13$.
- La búsqueda directa de tres pasos llega a $c=9$. La de fallas de dos pasos llega a $c=10$.
- `prop_q.py` llega a $c=8$. Con $c$ mayor la Proposición Q queda revisada solo a mano.
- No usé otro compilador ni otra máquina.
- No busqué con cuatro parejas en una palabra.
- No traté pesos generales ni rectas largas. La nota tampoco.

## 6. Proceso

### 6.1 Independencia

- Trabajé en una sesión separada de la del autor.
- No abrí, no ejecuté y no importé `control_tres_pasos_una_pareja.cpp` ni `control_tres_pasos_una_pareja.py`.
- Tampoco `control_dos_parejas_medio.py`, `control_pareja_abajo.py` ni `control_fallas_inverso.cpp`.
- No abrí ningún registro de esos cinco programas.
- No leí nada de la carpeta de testigos.
- No abrí la revisión de «Dos parejas en el medio». Una búsqueda me mostró dos líneas suyas (§6.4).
- Un incidente. El directorio temporal de mi sesión tenía archivos de la sesión del autor.
- Vi sus nombres en un listado. No abrí ninguno. Después trabajé en una subcarpeta propia.
- La consigna pedía mirar `ps`. Ahí vi nombres de procesos del autor. No vi su contenido.
- Leí entera la nota revisada. Leí enteras otras cuatro notas.
- Son «Tres pasos con dos parejas», «Dos parejas en el medio», «Dos pasos con la pareja pesada alta» y «Diez puntos por capas».
- Leí el §7 de «Once puntos por capas».
- Del puente leí solo líneas halladas con `grep`.
- Leí dos revisiones anteriores, solo para copiar el formato.
- Escribí mis programas desde el texto de la nota.
- Límite: el autor y el revisor son instancias del mismo modelo. Sus errores pueden coincidir.

### 6.2 Versión de la nota

- Leí la versión de 185 líneas y 18 859 bytes, guardada a la 01:06:29.
- Su SHA-256 empieza con `46610246f4831b1f`.
- Al terminar comparé líneas, bytes y SHA-256. La nota no cambió.
- «Dos parejas en el medio»: leí la versión de 266 líneas y 28 649 bytes.
- Su SHA-256 empieza con `30712ed4e85abe75`. Tampoco cambió.

### 6.3 Revisión a mano

**Hechos (G1), (G2) y (G3).** Valen.

- (G1): la letra $z$ suma lo mismo a los dos lados, en cada umbral.
- (G2): $\varphi$ lleva cada letra de $X$ sobre un umbral a otra sobre ese umbral.
- (G3): la biyección que respeta el orden cumple (G2).

**Proposición U′.** Vale.

- $p\le c-4$. Entonces $p$ es una letra de $D$ y $b^*$ existe.
- Las letras de $S(D)$ son menores que $p$, por la definición de $b^*$.
- Un prefijo es una unión de bloques iniciales. Entonces $P\subseteq S$, o $P$ contiene a $S$ y a $b^*$.
- Caso $P\subsetneq S$: vale. La cita de (G2) pide una frase más (objeción 8).
- Caso $P=S$: $S$ es el prefijo $S_k$ de $L_S$. Vale la regla (i).
- Caso con $b^*$: $|V|=k+2+m=|P|+1$. (G1) quita las letras de $S$, que no están en $A$ ni en $X$.
- $c-3$ no está en $P'$. Entonces $|X|=m+2=|A|$.
- Las cinco filas cubren todos los casos y no se pisan. $q\in P'$ excluye $q=c-3$.
- Fila 1: si $q\in P'$ quedan $P'\setminus\{p,q\}$ y $c-3$. Si $q=c-3$ queda $P'\setminus\{p\}$. Son $m$ letras.
- Filas 2 y 3: las imágenes son distintas, porque $c-3$ no es una letra de $P'$.
- Filas 4 y 5: $h$ existe, porque $b^*$ tiene una letra mayor o igual que $p$ y $p\notin P'$.
- En la fila 5, $h\ne q$ porque $q\notin P'$.
- En cada fila las imágenes no pesan menos: $h>p$ y $c-3\ge q$.
- Las letras que quedan no son de $S$, ni $p$, ni $q$. Están en $R$. (G3) da $R_m\preceq$ esas letras.
- $V$ es prefijo de $L_S$: $m\le|R|$ equivale a $|P|+1\le c-2$.
- Vale con cualquier emparejamiento de $W_{c-3}$. La prueba usa solo que $P$ es unión de bloques.
- Vale con $q=c-3$: son las filas 1 y 4.
- Vale con $q<c-3$: son las filas 1, 2, 3 y 5.
- Vale con $p=0$: $S=\emptyset$ y hay una sola lista.

**Proposición Q.** Vale.

- Quitar $z$ de $L_S$ da la lista ordenada del caso menor. Su conjunto es $S\setminus\{z\}$, con los rótulos bajados.
- Si $z<p$, las letras de $S'$ siguen menores que el nuevo $p$. Si $z>p$, $S$ no cambia.
- El caso menor cumple $q'\le c-4$: si $z<q$ baja $q$; si $z>q$ es $q<c-4$.
- $Q_0$ es un prefijo de $L'$ en los dos lugares posibles de $z$: dentro de $S$ o en el final.
- El corolario del Lema H pide tres cosas: una cadena, un prefijo cualquiera y una letra agregada.
- La letra agregada tiene que pesar menos que las letras nuevas. Vale: $z\le c-4<c-2<c-1$.
- $B$ y $E$ son disposiciones de sus palabras, porque $z$ está suelta en las dos.

**Cota y método.** Valen.

- Las letras de 0 a $c-4$ son $c-3$. Sin $p$ y $q$ quedan $c-5$, o $c-4$ si $q=c-3$.
- Dos palabras con a lo sumo dos parejas cubren a lo sumo 8 letras.
- El método es una inducción en $c$. La familia tiene que ser cerrada.

**Teorema T″.** La lógica vale.

- La familia es cerrada: quitar una letra suelta no cambia las parejas ni el punto 3.
- Con $c=4$ no hay letras genéricas. Con $c=5$ el caso menor tiene $c=4$.
- La base es un cómputo. La repetí (§3).

**Consecuencia 14.** Vale. Junta la Proposición U′ y el Teorema T″.

**Consecuencia 15.** Vale, sobre la Consecuencia 13 (objeción 1).

- La cita de la Consecuencia 13 es correcta: exactamente dos parejas en $W_{c-1}$ y al menos una en $W_{c-2}$.
- El punto 3 vale en un sistema: $\{p,q,c-2\}$ y $\{p,q,c\}$ compartirían dos puntos.
- La cima está en exactamente dos ternas. Entonces $W_c$ tiene exactamente dos parejas.
- El argumento de la pila es el de la Consecuencia 9 de «Tres pasos con dos parejas».
- El prefijo de los puntos 0 a $c-3$ es propio. Es bueno. Su pila termina en una $D$ de $W_{c-3}$.
- Agregar $L_S$, $B$ y $E$ da una pila de $M$.

**Cuadro.** Las cuatro líneas salen de los resultados citados.

- Es el cuadro de «Dos parejas en el medio», §5, con la tercera línea cambiada.
- Línea 1: Consecuencia 11 y Lema P. Línea 2: Consecuencia 13. Línea 3: Consecuencia 15.
- Línea 4: «Dos pasos con la pareja pesada alta», §5.

**Pregunta W.** Ver la objeción 2.

- «En todas, $W_{c-2}$ tiene a lo sumo una pareja» sale de la tabla de la nota hermana.
- Las 224 fallas con otra pareja están en tres ternas de palabras. Ahí $W_9$ tiene una sola pareja.
- Las demás fallas no tienen ninguna pareja distinta de $\{u,v\}$.

**Límites.** Revisé a mano una frase del §6 (b) y los totales del §6 (c).

- El §6 (b) dice de la lista con $S$ en el orden de $D$: «También es una continuación de $D$.» Vale.
- La razón: cada prefijo $P\subseteq S$ de $D$ es un prefijo de esa lista. Sirve la regla (i) con $V=P$.
- Los demás prefijos usan el tercer caso de la Proposición U′. Ahí $V$ no depende del orden de $S$.
- $36=3\cdot 12$, $990=15\cdot 66$ y $20\,250=45\cdot 450$.
- Son las palabras con exactamente dos parejas, por las disposiciones de $W_{c-3}$.
- $77\,490=3690\cdot 21$: disposiciones de $W_6$, por parejas $\{p,q\}$.
- 6, 12 y 20 son $2\binom{c-5}{2}$: las ternas de palabras de la familia $F$.

### 6.4 Antecedentes

- Busqué con `grep` en todo el repositorio. Leí solo las líneas halladas.
- «Pregunta W», «Proposición Q», «Consecuencia 14» y «Consecuencia 15» no aparecen fuera de la nota.
- «Lista ordenada» aparece en otras notas como frase común. No nombra este concepto.
- «T″» aparece solo en «Dos parejas en el medio» y en su revisión. Las dos citan esta nota.
- «U′» aparece antes en la revisión del puente. Nombra un «Lema U′» de su primera versión. Es otro enunciado.
- «Dos parejas en el medio» cita a esta nota como «la nota siguiente». No la adelanta.
- Las Consecuencias 14 y 15 siguen la numeración: 5 a 7, 8 a 10, 11 y 12, y 13.
- La Proposición U de «Once puntos», §7, es el antecedente directo. La nota lo dice.
- El Lema H y su corolario son de «Tres pasos con dos parejas». La nota lo dice.
- La última frase del límite (c) repite un dato de «Tres pasos con dos parejas», §7 (c). La nota no lo cita (objeción 4).
- No hallé un enunciado anterior que ya dé el Teorema T″.

### 6.5 Programas y registros

Están en [revision_tres_pasos_una_pareja/](revision_tres_pasos_una_pareja/). No hay binarios.

| Archivo | Qué hace | Registro |
|---|---|---|
| `nucleo.hpp` | Definición literal, buscador lento literal y buscador rápido con máscaras. | — |
| `base.cpp` | Recorre casos y listas. Busca una cadena y la revisa con la definición literal. | `base.log`, `directa.log`, `directa11.log`, `excluidos.log`, `excluidos_irr.log`, `desorden.log`, `base_ext.log`, `tres_parejas.log`, `sistemas.log`, `lento.log` |
| `verificar.py` | Enumera la familia por su cuenta. Revisa otra vez cada cadena. Compara la cobertura. | `verificar.log`, `verificar_directa.log`, `verificar_excluidos.log` |
| `formulas.py` | Compara la cuenta directa con una fórmula cerrada. | `formulas.log` |
| `definiciones.py` | Definición literal en Python y un buscador con poda literal. | `ejemplos.log` |
| `ejemplos.py` | Ejemplos de la nota y del informe. Proposición U′ hasta $c=9$. Límite (c). | `ejemplos.log` |
| `prop_q.py` | Proposición Q, caso por caso, hasta $c=8$. | `prop_q.log` |
| `uprima.cpp` | Proposición U′ paso por paso, hasta $c=11$. Límite (c). Quitar una letra. | `uprima.log`, `dos.log` |
| `ventana.cpp` | Búsqueda directa: fallas de dos pasos y cadenas de tres pasos. | `censo.log`, `censo10.log`, `censo_k3.log`, `ternas_c11.log`, `tres.log`, `tres_k3.log` |
| `correr_base.sh` | Corre la base con sus dos revisiones. | — |
| `correr_resto.sh` | Corre todo lo demás, por pasos. | — |

Cómo se cruzan.

- El buscador rápido es un recorrido con memoria sobre pares de prefijos.
- Toda cadena que halla pasa por `cadena_lit`: vectores y umbrales uno por uno.
- `verificar.py` lee las cadenas y las revisa otra vez. Una de cada 50 pasa además por conjuntos de Python.
- `verificar.py` enumera la familia sin usar el programa de C++. Compara cantidades y una suma de claves.
- Cada «sin cadena» se repite con otro recorrido: todas las continuaciones $B$ y un paso desde cada una.
- Hasta $c=9$ se repite además con el buscador lento literal. Los casos excluidos, hasta $c=10$.
- Con $c\le 7$ el buscador lento repite todas las respuestas de `base.cpp` (`lento.log`).
- `ventana.cpp` usa otro camino: tablas de bits por palabra. Con $c\le 6$ el buscador lento repite todo.
- Sus cifras de tres pasos coinciden con sus cifras de dos pasos: $5736=24\cdot 239$ y $89\,640=216\cdot 415$.
- `censo10.log` y `directa11.log` tienen varias corridas. Sus cuentas se suman.

Tiempos en mi máquina. Cada corrida usa un procesador. Las revisiones en Python usan dos.

- Base con las dos revisiones: 7 minutos.
- Cuenta directa hasta $c=10$: 8 minutos. Su revisión en Python hasta $c=9$: 6 minutos.
- Cuenta directa con $c=11$: cuatro corridas de 10 a 12 minutos.
- Censo directo con $c=10$: dos corridas, de 12 y 17 minutos.
- `prop_q.py`: 5 minutos. `uprima.cpp` hasta $c=11$: 4 minutos.
- Los demás pasos: menos de 5 minutos cada uno.
- Compilador: `c++ -O2 -std=c++17`. Python 3.12.

### 6.6 Errores míos durante la revisión

1. Listé el directorio temporal de la sesión. Tenía archivos del autor. Vi nombres y no abrí ninguno (§6.1).
2. Estimé menos de 30 minutos para el censo directo de $c=10$. Tardó 34. Pasó el límite de 30 de la consigna.
3. Cambié `ventana.cpp` después de ese censo: agregué ejemplos y el reparto en corridas. Repetí todos sus registros con la versión final. El censo de $c=10$ lo repetí en dos corridas. Las cifras no cambiaron.
4. Mi primer registro de la base salió de una versión anterior de `base.cpp`. No pude probar de qué versión salió el de la cuenta directa. Repetí las dos corridas con la versión final. Las cifras no cambiaron.
5. `uprima.cpp` tenía un bloque sin efecto y `ejemplos.py` una variable sin uso. Los quité. Las cifras no cambiaron.
6. Mi primera búsqueda de antecedentes usó un filtro de `grep`. El filtro ocultaba líneas de otras notas. La repetí sin el filtro. Aparecieron el «Lema U′» y las citas de la nota hermana.
7. Un borrador de este informe presentó como nuevo el ejemplo de «quitar una letra». Ya estaba en «Tres pasos con dos parejas», §7 (c). Lo corregí.
8. El mismo borrador decía que la carpeta usa «G1» para casos de lemas. Es la Pregunta G1. Lo corregí.
