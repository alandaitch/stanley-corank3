Revisión hecha por otra instancia de IA (Claude). Ningún humano revisó este texto.

# Revisión de «El tipo T no tiene fallas de dos pasos. El tipo F, solo sin parejas abajo»

*22 de diciembre de 2026. Revisor: otra instancia de IA, Claude Fable 5.2 (Anthropic), en una sesión aparte.*

Nota revisada: [El tipo T](TIPO_T.md), en la versión anterior a las correcciones. El §9 de la nota dice qué cambió después.

El texto que sigue es el informe del revisor. El autor cambió dos cosas: esta cabecera y la primera línea del §9. Los programas y los registros del revisor están en [revision_tipo_t](revision_tipo_t/).

Revisé la nota `TIPO_T.md` de la carpeta `dos-pesos-mixtos`. No leí los controles del autor ni sus registros. Escribí mis programas desde el texto de las notas.

## 1. Veredicto

No hallé errores de matemática. Hallé un faltante de registro y ocho detalles menores.

| Enunciado | Veredicto | Base |
|---|---|---|
| Teorema de los rasgos del tipo T (§2) | Probado | Método releído. 16 filas repetidas, cifras iguales. |
| Lema de cuentas (§3) | Probado | Relectura línea por línea. Enumeración completa con $j-1\le 5$. |
| Rigidez del tipo T (§4) | Probado | Relectura. $1{,}69\times10^9$ continuaciones sin excepción. |
| Lema de los rasgos del tipo T (§4) | Probado | Relectura. El mismo cómputo. |
| Teorema del tipo T (§5) | Probado, dadas las citas | Usa (T), T⁺ y el Método de la nota del esqueleto. |
| Consecuencia 19 (§5) | Probado, dada la Consecuencia 16 | Relectura. |
| Proposición FP (§6) | Probado | Método releído. Casos finales repetidos. |
| Consecuencia 20 (§6) | Probado | Relectura. |
| Datos y ejemplos del §7 | Repetidos | Todas las cifras coinciden. |

- «Probado» significa: no hallé hueco. No volví a probar los resultados citados.
- Ningún enunciado quedó «con hueco». Ninguno quedó «falso».
- Toda cifra de la nota que repetí coincide con la mía. No hubo ninguna diferencia.

## 2. Hallazgos

1. **Media. §8, renglón de `control_tipo_t.cpp`.** El enlace `control_tipo_t.log` no tiene archivo. La carpeta no lo contenía al revisar (22 de diciembre, 08:15). El control en Python tampoco tiene registro. La frase «Toda corrida termina con `TODO BIEN`» queda sin respaldo guardado. *Corrección:* guardá los registros de las corridas del §8 antes de publicar. Mis programas repiten las cifras: ver el §3.
2. **Menor. Título.** «El tipo F, solo sin parejas abajo» omite «en un sistema de ternas». Con palabras abstractas hay fallas de tipo F con la pareja $\{u,v\}$ abajo. Mis cifras: 8, 72, 576 y 4800 con $c=7$ a 10. «El tipo T no tiene fallas» omite «con $r$ suelta en $W_{c-2}$». El Resumen sí dice las dos condiciones. *Corrección:* agregá las condiciones al título, o una línea debajo.
3. **Menor. §1, rasgo F3.** «Una letra $z$ entre $e'$ y $Q$» es simétrico, según la definición de «entre» del esqueleto, §1. Admite la lectura con $Q$ anterior a $e'$. No cambia el conjunto de disposiciones con rasgo: ahí vale F1. *Corrección:* escribí «posterior a $e'$ y anterior a $Q$».
4. **Menor. §2, las dos tablas.** La nota no dice qué ventanas cuenta. Mis cifras coinciden con esta regla: $r$ suelta, $Q\ne\{p,h\}$, y se cuentan las ventanas con el régimen vacío. Ejemplos de ventanas con el régimen vacío: 8 de 210 con $(k,c)=(0,9)$; 64 de 1680 con $(1,10)$; 288 de 7560 con $(2,11)$. *Corrección:* agregá la regla bajo la primera tabla.
5. **Menor. §3, Caso II, frase «Las de $C$ se usan con $s\le I$».** Los pasos (5) y (6) usan $\ell_s$ con $s$ hasta $j-2$. Ahí $s$ es tamaño de prefijo de $C$: la cuenta está bien definida. *Corrección:* escribí «con $s\le I$, o con $s$ tamaño de prefijo de $C$».
6. **Menor. §3, Datos.** Dos datos sobran en el enunciado abstracto. «$B$ no tiene prefijo de $j$ letras» ya está en (ii), como $s\le j-2$. «$j\ge 2$» sale de «$e'$ anterior a $Q$». No es un error. *Corrección:* opcional. Decí que (ii) con $s\le j-2$ es la forma de ese dato.
7. **Menor. §4, primer párrafo, y §7, Límites.** La hipótesis «$r$ suelta» se usa solo en el Lema de los rasgos. La prueba de la Rigidez no la usa. La prueba del Teorema de los rasgos tampoco: el Método parte la pareja de $r$. La nota no lo dice. *Corrección:* decí en el §7 dónde se usa. Los datos con $r$ emparejada están en el §4 de esta revisión.
8. **Menor. §6, «La pareja $\{u,v\}$ es la excepción».** La cita a Tres pasos con una pareja abajo, §6, da las dos ternas de palabras. No da las 8 fallas. La cifra está en Dos parejas en el medio, §6 («variante»), y en Pareja alta, §6. *Corrección:* citá también una de esas dos.
9. **Menor. §7, Límites.** «Con $c=9$ hay 24 disposiciones así» no dice el universo. Mi cuenta da 24 con toda ventana de tipo T de $c=9$, con $r$ suelta. El mismo 24 aparece arriba en el tipo L: es otra cuenta. En el segundo ejemplo, «$W_5$» nombra dos palabras distintas. *Corrección:* decí el universo. Nombrá $W_4$ (sin parejas) y $W_5$ después de quitar la letra.

## 3. Cifras: las mías contra las de la nota

### 3.1 Casos finales del Teorema de los rasgos (§2, primera tabla)

Mi modo de contar es el de la nota. Evalúo el lado α. Cuento una vez cada disposición.

| $k$ | $c$ | ventanas (nota) | ventanas (mías) | evaluadas (nota) | evaluadas (mías) | sin cadena |
|---|---|---|---|---|---|---|
| 0 | 8 | 36 | 36 | 654 | 654 | 0 |
| 0 | 9 | 210 | 210 | 21 418 | 21 418 | 0 |
| 0 | 10 | 352 | 352 | 250 880 | 250 880 | 0 |
| 0 | 11 | 180 | 180 | 1 054 332 | 1 054 332 | 0 |
| 1 | 9 | 252 | 252 | 3764 | 3764 | 0 |
| 1 | 10 | 1680 | 1680 | 252 166 | 252 166 | 0 |
| 1 | 11 | 3168 | 3168 | 5 136 656 | 5 136 656 | 0 |
| 1 | 12 | 1800 | 1800 | 33 134 526 | 33 134 526 | 0 |
| 2 | 10 | 1008 | 1008 | 7160 | 7160 | 0 |
| 2 | 11 | 7560 | 7560 | 544 560 | 544 560 | 0 |
| 2 | 12 | 15 840 | 15 840 | 12 607 560 | 12 607 560 | 0 |
| 2 | 13 | 9900 | 9900 | 92 043 960 | 92 043 960 | 0 |
| 3 | 11 | 3024 | 3024 | 480 | 480 | 0 |
| 3 | 12 | 25 200 | 25 200 | 58 320 | 58 320 | 0 |
| 3 | 13 | 58 080 | 58 080 | 1 900 800 | 1 900 800 | 0 |
| 3 | 14 | 39 600 | 39 600 | 18 295 200 | 18 295 200 | 0 |

- Usé dos generadores distintos de las disposiciones con rasgo.
  - *Filtro:* recorre el régimen y aplica el predicado de los rasgos con marcas.
  - *Asignación:* arma cada rasgo como un orden parcial de papeles y recorre sus extensiones.
- Los dos dan la misma cantidad y la misma suma de control en ocho filas: (0,8), (0,9), (0,10), (1,9), (1,10), (2,10), (2,11) y (3,11).
- Las otras filas corrieron con un solo generador.

### 3.2 La recíproca en los casos finales (§2, segunda tabla)

| $k$ | $c$ | ventanas | disposiciones | con rasgo | sin rasgo | ¿igual a la nota? |
|---|---|---|---|---|---|---|
| 0 | 8 | 36 | 1440 | 1308 | 132 | sí |
| 0 | 9 | 210 | 47 040 | 41 940 | 5100 | sí |
| 0 | 10 | 352 | 534 240 | 471 600 | 62 640 | sí |
| 0 | 11 | 180 | 2 150 400 | 1 890 336 | 260 064 | sí |
| 1 | 9 | 252 | 56 160 | 52 430 | 3730 | sí |
| 1 | 10 | 1680 | 2 466 576 | 2 264 844 | 201 732 | sí |
| 1 | 11 | 3168 | 36 220 800 | 32 914 632 | 3 306 168 | sí |
| 1 | 12 | 1800 | 183 012 480 | 165 345 456 | 17 667 024 | sí |
| 2 | 10 | 1008 | 1 469 664 | 1 396 772 | 72 892 | sí |
| 2 | 11 | 7560 | 83 575 296 | 78 286 920 | 5 288 376 | sí |

- En las diez filas: con rasgo, con cadena. Sin rasgo, sin continuación. Ninguna falla.
- *Ventanas apretadas solas.* Mis cifras son el doble de la tabla de `VENTANA_APRETADA.md`, §2, en seis filas: (0,8), (0,9), (0,10), (0,11), (1,9) y (1,10). Confirma la frase del §8 sobre las letras `a` y `t`.

### 3.3 Ventanas de tipo T no finales

Toda $W_{c-2}$ con cero a tres parejas y con $r$ suelta. Apretadas y no apretadas.

| $c$ | ventanas | disposiciones | fuera del régimen | con rasgo | sin rasgo | continuaciones | usos del Lema de cuentas |
|---|---|---|---|---|---|---|---|
| 8 | 104 | 9120 | 6336 | 1692 | 1092 | 16 528 | 396 |
| 9 | 2508 | 712 800 | 507 240 | 144 490 | 61 070 | 6 128 798 | 266 718 |
| 10 | 35 264 | 35 622 720 | 25 884 216 | 7 577 172 | 2 161 332 | 1 680 361 868 | 97 614 558 |

- Punto 1: toda disposición fuera del régimen tiene cadena.
- Punto 2: en el régimen, rasgo, cadena y continuación coinciden.
- Punto 3: ninguna falla.
- Rigidez: en toda continuación, el bloque $[r\,n]$ cae sobre una pareja de $C$.
- Lema de los rasgos: toda continuación del caso (α) tiene un rasgo del lado α. Lo mismo con β.
- Lema de cuentas: cuando F1 falla, armo los datos del lema desde $C$ y $B$. Valen siempre. Con salto aplico el cambio de letra. Alguna salida vale siempre. Cada salida da el rasgo que la nota dice.
- Los casos (α) y (β) dan cantidades iguales: lo pide la inversión.
- *Más allá del §8 de la nota.* Tres parejas con $c=10$. Una muestra con $c=11$: 2618 ventanas y 24 060 960 disposiciones. Ventanas al azar con $c=11$ a 14 y cero a cuatro parejas: 3 600 000 disposiciones. Ninguna excepción.
- *Cruce con el revisor anterior.* La nota del esqueleto, §9, da 2 179 332 cerradas de tipo T con $c=10$. Mi cuenta: 2 161 332 con $r$ suelta, más 18 000 con $r$ emparejada y hasta tres parejas. La suma es igual.

### 3.4 Lema de cuentas, sin ventanas

| corrida | datos que cumplen las hipótesis | sin ninguna salida |
|---|---|---|
| completa, $j-1=1$, 6 letras | 60 | 0 |
| completa, $j-1=2$, 7 letras | 3892 | 0 |
| completa, $j-1=3$, 8 letras | 343 436 | 0 |
| completa, $j-1=4$, 8 letras | 7 505 680 | 0 |
| completa, $j-1=5$, 8 letras | 95 970 924 | 0 |
| al azar, $j-1=5$ a 8 | 2 190 918 | 0 |

- Cada salida, de (A) a (E), es la única en algún dato. Ninguna sobra.

### 3.5 Tipo F (§6)

| cuenta | nota | mía |
|---|---|---|
| casos finales, $c=7$ | 18 ventanas, 432 disposiciones | iguales; todas con cadena |
| casos finales, $c=8$ | 60 y 7200 | iguales; todas con cadena |
| casos finales, $c=9$ | 42 y 30 240 | iguales; todas con cadena |
| $Q=\{u,v\}$, $c=7$ | 2 ventanas, 48, 40 con cadena, 8 fallas | iguales |

- *No finales, con alguna pareja distinta de $\{u,v\}$.* Con $c=7$: 612 disposiciones. Con $c=8$: 34 200. Con $c=9$: 1 239 840. Con $c=10$ y una a tres parejas: 37 820 160. Todas tienen cadena.
- *Dato del §7.* Con $c=7$ a 10 y cero a tres parejas, toda cerrada de tipo F es una falla. Sin parejas: 16, 144, 1152 y 9600. Con la sola pareja $\{u,v\}$: 8, 72, 576 y 4800.

### 3.6 Tipo L y ejemplos (§5 y §7)

| dato de la nota | mi cifra |
|---|---|
| 11 056 fallas publicadas; ninguna de tipo T | 11 056 leídas; las 11 056 son fallas según mi núcleo; tipo T: 0; tipo L: 144; tipo F: 10 912 |
| 224 fallas con una pareja en $W_9$ | 32, 112 y 80 en las tres ternas de palabras: 224 |
| tipo L, una pareja, $c=9$: 24 sin continuación, sin fallas | 24 y 0 (84 ventanas) |
| tipo L, una pareja, $c=10$: 2888 sin continuación, sin fallas | 2888 y 0 (364 ventanas) |
| tipo L, una pareja, $c=11$: 144 fallas | 144 (504 ventanas) |
| tipo L, dos parejas, $c\le 11$: sin fallas; 576 sin continuación con $c=11$ | 0 fallas con $c=9$, 10 y 11; 576 con $c=11$ |
| «rasgo más simple»: 24 con $c=9$ | 24 |
| ejemplo $C=0\;3\;5\;[1\,2]\;6\;4$: sin continuación | sin continuación, también por fuerza bruta literal |
| ejemplo $C=0\;[3\,4]\;2\;1$: con continuación; sin la letra 4, sin continuación | las dos cosas valen, también por fuerza bruta literal |

- En el tipo L, toda disposición sin continuación tiene a $r$ y $r'$ entre $p$ y $h$.

## 4. Qué intenté romper

Nada de lo que sigue rompió un enunciado de la nota.

**Hipótesis «$r$ suelta en $W_{c-2}$».** Corrí toda $W_{c-2}$ con $r$ emparejada y una a tres parejas.

| $c$ | disposiciones | fallas | rasgo sin cadena | con cadena y sin rasgo |
|---|---|---|---|---|
| 8 | 5640 | 0 | 0 | 474 |
| 9 | 451 440 | 0 | 0 | 32 520 |
| 10 | 22 599 360 | 0 | 0 | 1 300 188 |

- La equivalencia «continuación si y solo si rasgo» falla sin la hipótesis. Ejemplo: $W_6=\{3,5\}$, $W_7=\{0,4\},\{5,6\}$, $W_8=\{0,1\},\{2,3\}$, $C=0\;[3\,5]\;1\;2\;4$. Tiene cadena y no tiene rasgo.
- La hipótesis hace falta para el Lema de los rasgos, con los rasgos como están definidos.
- No hallé fallas de dos pasos con $r$ emparejada. La rigidez valió en las 6 846 646 continuaciones de $c=8$ y 9.
- El revisor del esqueleto dio el mismo dato: sin fallas de tipo T con $c\le 10$ y toda $W_{c-2}$.

**Hipótesis (K2).** Corrí ventanas con $h\le y$ y $\{p,h\}\ne\{x,y\}$. La letra $r$ sigue siendo la especial más pesada.

- Con $c=8$: 104 880 disposiciones. Con $c=9$: 4 903 200. Con $c=10$: una muestra de 15 702 120.
- Los tres puntos del teorema valen sin excepción. (K2) no hizo falta en los datos.
- No es una prueba: (T), T⁺ y los casos finales se calcularon solo con (K2).

**El régimen en la Rigidez.** Hace falta. Fuera del régimen, una $C$ sin parejas tiene continuación.

**Rasgos debilitados.** Aflojé una condición por vez. Conté las disposiciones nuevas, con $c=9$ (cero a tres parejas) y con $c=10$ (una o dos).

| condición aflojada | nuevas con $c=9$ | nuevas con $c=10$ | ¿tienen cadena? |
|---|---|---|---|
| F2 con salto con una sola letra | 24 | 720 | ninguna |
| pareja posterior a $r$ apta sin letra pesada | 8246 | 335 844 | ninguna |
| F2 admite $\omega=r$ | 8990 | 350 964 | ninguna |
| F2 admite $\omega=e$ | 1338 | 43 500 | ninguna |
| F2 sin $\omega>e'$ | 8990 | 350 964 | ninguna |
| F3 sin $z<e$ | 1680 | 93 504 | ninguna |
| F3 con $z$ anterior a $e'$ | 1858 | 88 246 | ninguna |
| F4 sin $z<e$ | 30 | 1932 | ninguna |
| F4 sin $e'<e$ | 1436 | 76 394 | ninguna |
| F5 sin el orden de $w$ y $z$ | 100 | 8500 | ninguna |
| F5 sin $z<e$ | 212 | 19 172 | ninguna |

- Cada condición de los rasgos hace falta.
- Probé también el salto con la letra pesada anterior a $Q$. No agrega disposiciones: el lado β ya las cubre.

**Lema de cuentas con una hipótesis menos.** Enumeración completa con $j-1\le 4$ y 7 letras.

| hipótesis quitada | resultado | contraejemplo más chico |
|---|---|---|
| todo bloque de $C$ anterior a $e'$ es suelto | el lema falla | $C=[0\,1]\;2\;Q$, $Y=[2\,3]\;0$, $e'=2$, $e=3$, $T=4$ |
| $T$ mayor que $e$ y que $e'$ (uso $T=\max$) | el lema falla | $C=0\;2\;Q$, $Y=[0\,1]$, $e'=0$, $e=1$, $T=1$ |
| $e$ fuera de $C_{j-1}$ | el lema falla | $C=0\;1\;Q$, $Y=[0\,1]$, $e'=0$, $e=1$, $T=2$ |
| (ii) solo con $s\le j-2$ | el lema falla | $C=0\;2\;Q$, $B=[0\,1]\;2\ldots$, $e'=0$, $e=1$, $T=2$ |
| todo otro bloque de $B$ dentro de $Y$ es suelto | el lema vale en los datos | ninguno entre 2 694 826 datos con $j-1=4$ |

**Proposición FP con $Q=\{u,v\}$.** Falla, como dice la nota: 8 fallas con $c=7$.

**Enunciados más fuertes.** «Toda $C$ del régimen con una pareja tiene cadena» es falso. Lo muestra el ejemplo del §7: $C=0\;3\;5\;[1\,2]\;6\;4$.

## 5. Qué leí a mano

- **§3, Lema de cuentas.** Seguí cada paso: Paso 1, Paso 2, Caso I con (1) a (3) y Caso II con (4) a (6). Miré los bordes: $j=2$, $k=1$, $I=1$, $\lambda=0$ y los prefijos que no existen. Todos cierran. Con $I=1$ en el Caso II, (4) ya da la contradicción.
- **§3, cuentas bien definidas.** $a_s$ y $\alpha_s$ no dependen del orden dentro de una pareja. La nota lo justifica en los dos casos. Queda el detalle del hallazgo 5.
- **§4, Rigidez.** Los tres casos de $j$ salen. El paso con (O1) quita la letra $n$ de los dos lados. La prueba usa el régimen y no usa «$r$ suelta».
- **§4, Lema de los rasgos.** Caso normal y caso con salto. Comprobé cada dato del Lema de cuentas, con $B$ y con $B^\circ$. Comprobé las cinco salidas en los dos casos. El uso de $z_1$ en lugar de $\omega'$ en (E) es necesario: $\omega'$ puede ser $r$.
- **§2 y §6, el Método.** Las dos familias son cerradas. Miré cada relación posible entre una pareja partida y una marca. Miré lo mismo con una letra quitada. El régimen, la pareja apta y cada rasgo se conservan. Las cotas salen: $k\le 3$, $8+k\le c\le 11+k$, y $7\le c\le 9$ en el tipo F.
- **§5 y §6.** El Teorema del tipo T, las Consecuencias 19 y 20, y la forma de la Pregunta W salen de lo anterior.

## 6. Citas

| cita | ¿existe y dice eso? |
|---|---|
| Método (esqueleto, §2) | sí; incluye las parejas y letras marcadas |
| «Las operaciones conservan (K1), (K2) y el tipo» (esqueleto, §2) | sí |
| Teorema del esqueleto, parte (T) (§3) | sí; vale con toda $W_{c-2}$ y con «entre» estricto |
| Proposición T⁺ (§4) | sí |
| Consecuencia 16 (§3) | sí, punto 2 |
| Proposición F⁺ (§4) | sí |
| Inversión (puente, §3) | sí; «conserva tiene cadena» sale de aplicarla dos veces |
| (O1) (Pareja alta, §1) | sí |
| «Un sistema de ternas cumple (H)» (Pareja alta, §1) | sí |
| Las 224 fallas y sus palabras (Dos parejas en el medio, §6) | sí; repetí 32, 112 y 80 |
| «Toda cerrada de tipo F es una falla», $c\le 10$ (esqueleto, §9) | sí; lo repetí |
| 11 056 fallas publicadas | sí: 16, 144, 1152 y 9744 renglones |
| «Las fallas con la pareja liviana» (Tres pasos con una pareja abajo, §6) | parcial: ver el hallazgo 8 |
| Rasgos de la ventana apretada (§1 de esa nota) | sí: son los de esta nota con $r=c-3$ |

## 7. Qué no revisé

- Los controles del autor y sus registros. Me lo pidieron así.
- Las pruebas de los resultados citados: Proposición R, Hecho 3, Lema D, Teorema del esqueleto, T⁺, F⁺, Consecuencia 16, Consecuencia 12, Teorema B y Lema U.
- La nota `VENTANA_APRETADA.md`, salvo sus definiciones y su tabla.
- Los tiempos del §8.
- Las ventanas no finales con $c\ge 11$, salvo las muestras.
- El tipo L fuera de los casos finales del §7.
- Que las 224 fallas sean todas las de $c=11$ con una pareja abajo.

## 8. Límites

- Leí el modelo en las mismas notas que el autor. Un error de lectura compartido no se vería.
- Lo atenúan tres cruces con fuentes ajenas a la nota.
  - Mi núcleo coincide con la fuerza bruta literal en 114 291 pruebas, con $c=5$ a 10.
  - Mi núcleo confirma las 11 056 fallas publicadas.
  - Mi núcleo repite la tabla del esqueleto, §3, y la cifra 2 179 332 de su revisor.
- Leí el núcleo del revisor anterior (`revision_criterio_esqueleto/rev.h`) antes de escribir el mío. No copié código.
- El cómputo es finito. Los enunciados generales descansan en las pruebas a mano y en el Método.
- La revisión vale solo en el modelo de la nota: orden por peso puro y pila de un lado.
- Usé unos 46 minutos de procesador. Nunca corrieron más de 6 procesos.

## 9. Programas y registros

Están en [revision_tipo_t](revision_tipo_t/). Las rutas dentro de los programas son relativas.

| archivo | qué hace |
|---|---|
| `nucleo.h` | Palabras, prefijos, Gale, transición literal, búsqueda de un paso y de dos pasos, fuerza bruta. |
| `prueba_nucleo.cpp` | Cruza el núcleo con la fuerza bruta literal ($c=5$ a 7) y tres búsquedas entre sí ($c=8$ a 12). |
| `prueba_tipos.cpp` | Cruza el núcleo con la fuerza bruta literal en ventanas de tipo T, L y F ($c=7$ a 10). |
| `tipo_t.cpp` | Modos `final`, `rec`, `nofinal`, `debil`, `azar` y `esq`. El encabezado explica cada uno. |
| `cuentas.h`, `cuentas.cpp` | El Lema de cuentas como enunciado abstracto. Modos `exh`, `var` y `azar`. |
| `otros.cpp` | Tipo F, tipo L, ejemplos del §7 y fallas publicadas. |
| `perfil.cpp` | Mide tiempos del núcleo. No es parte del control. |
| `corre_chicas.sh` | Compila todo y repite las corridas chicas (unos 2,5 minutos). |
| `corre_final.sh`, `corre_rec.sh`, `corre_final2.sh` | Las filas grandes de las dos tablas del §2. |
| `corre_nofinal10.sh` | Ventanas no finales con $c=10$, con toda continuación. |
| `corre_hip.sh`, `corre_varios.sh` | Hipótesis quitadas, tipo F con $c=10$, tipo L con $c=11$. |

Compilá con `c++ -O2 -std=c++17 -o nombre nombre.cpp`. Borré los binarios.

| registro | contenido |
|---|---|
| `prueba_nucleo.log`, `prueba_tipos.log`, `esq.log` | Controles del núcleo. |
| `final_*.log` | §3.1. La fila (2,13) está en tres partes. |
| `rec_*.log` | §3.2. Las filas (1,11), (2,11) y (1,12) están en partes. |
| `nofinal_8.log`, `nofinal_9.log`, `nofinal_10_*.log`, `nofinal_11_muestra.log`, `azar_*.log` | §3.3. |
| `cuentas_*.log` | §3.4 y la última tabla del §4. |
| `tipo_f*.log` | §3.5. |
| `tipo_l_*.log`, `ejemplos.log`, `publicadas.log` | §3.6. |
| `hip_rpar*.log`, `hip_sink2_*.log`, `debil*.log` | §4. Los registros `hip_rpar` muestran violaciones: son el resultado. |
