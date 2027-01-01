# Revisión de «El paso abstracto por clases de peso»

*22 de diciembre de 2026. Revisión independiente hecha por otra instancia de Claude Fable 5.2 (Anthropic). Ningún humano revisó este texto.*

Nota revisada: [PASO_POR_CLASES.md](PASO_POR_CLASES.md). No leí los programas ni los registros del autor. Rehice todo desde el texto. Mis programas están en [revision_paso_por_clases](revision_paso_por_clases).

## Veredicto

| Enunciado | Veredicto |
|---|---|
| Lema de clases (§2) | Correcto. La prueba cierra. Cómputo: 0 fallas. |
| Corolario 1 (§2) | Correcto. La prueba cierra. Cómputo: 0 diferencias. |
| Procedimiento de los nueve umbrales (§2) | Correcto. Coincide con la decisión con pesos. |
| Corolario 2 (§3) | Correcto. Un paso cita el Corolario 1 fuera de su marco: hallazgo 3. Cómputo: 0 diferencias, sin fallas de dos pasos: hallazgo 8. |
| Lema de borrado (§4) | Correcto. La prueba cierra. Cómputo: 0 fallas. Sin la condición es falso. |
| Corolario 3 (§4) | Correcto. Cómputo: 0 fallas en toda continuación de toda mínima. |
| Tabla del §5, filas $k=1$ a 6 | Coinciden todas las cifras. |
| Tabla del §5, fila $k=7$ | Coincide la cantidad de palabras. No decidí esa fila. |
| Las 26 mínimas sin parejas y las ocho de $k=4$ | Coinciden las listas. |
| Tabla de familias, continuación de β1 | **Errónea** para dos de las cuatro: hallazgo 1. |
| Cuenta $c\le 18$ y uso de U (§7) | Correctos. U queda como hipótesis. |
| Frases que dicen de más | Cuatro: hallazgos 2, 4, 6 y 7. |

La nota no afirma la Hipótesis U. No afirma la Pregunta W. No afirma el caso general.

## Qué rehice

- **Definición literal.** Escribí el orden de Gale por comparación de letras ordenadas. No usé las cuentas $L_t$ de la nota.
- **Dos lenguajes.** El control en Python usa conjuntos. El control en C++ usa máscaras. Coinciden en cantidad de transiciones y en una huella.
- **Búsqueda con poda.** Un prefijo de tamaño $s$ de $S$ pide en $Y$ tamaño $s$ o $s+1$. La búsqueda poda con eso. La comparé con el recorrido de toda $Y$: coincide con $N\le 6$.
- **Lema de clases.** Recorrí toda continuación de cada origen. Probé todo intervalo $K$ de letras sueltas en $Y$. Probé los dos órdenes de cada pareja de $S$ dentro de $K$.
- **Corolario 1.** Decidí cada disposición con pesos y agrupé por palabra de clases.
- **Nueve umbrales.** Escribí la decisión por clases con los nueve umbrales de borde. La comparé con la decisión con pesos.
- **Corolario 2.** Decidí «tiene cadena» con pesos. Recorrí toda $B$ que continúa a $C$ y busqué una $E$. Comparé $C$ con $C'$, que cambia dos genéricas de pesos vecinos. Esos cambios generan toda permutación de una clase fina.
- **Lema de borrado.** Quité cada letra suelta en $S$ y en $Y$, con todo corrimiento de lugar.
- **Corolario 3.** Recorrí toda continuación de cada mínima, con todo reparto de pesos.
- **Tabla.** Recorrí las palabras del régimen. Con $k\le 5$ decidí todo reparto de pesos de cada palabra. Ahí no usé el Corolario 1. Con $k=6$ decidí un reparto por palabra: usé el Corolario 1.
- **Pruebas a mano.** Leí las tres pruebas paso a paso. Revisé umbrales, parejas de $S$, la letra $g$, prefijos vacíos y prefijos totales.

## Hallazgos

**1. (Media) La continuación de la familia β1 no sirve a dos de sus cuatro miembros.** §5, tabla de familias. La fila β1 da $[e\,f]\ x\ d\ [a\,b]\ g$. Vale si $x$ está entre $e$ y $f$. No vale si $x$ está después de $e$ y de $f$. Ejemplo: $S=d\ a\ e\ f\ x\ b$. El prefijo $\{d,a,e,f\}$ pide un prefijo de $Y$ de tamaño 4 o 5. El de tamaño 4 es $\{e,f,x,d\}$: falla la regla (i), porque $x<a$. No hay prefijo de tamaño 5. Las únicas continuaciones de ese $S$ son $[e\,f]\ x\ d\ g\ [a\,b]$ y $[e\,f]\ x\ g\ d\ [a\,b]$. La primera sirve a las cuatro de β1.

- *Corrección.* En la fila β1, cambiar «$[e\,f]\ x\ d\ [a\,b]\ g$» por «$[e\,f]\ x\ d\ g\ [a\,b]$».
- Las otras cuatro continuaciones de la tabla sirven a toda su familia.

**2. (Media) Tres frases callan el tope de tres parejas.** El recorrido toma hasta tres parejas en $S$. Con $k\ge 4$ existen orígenes del régimen con cuatro parejas. Con $k\ge 6$ existen con cinco.

- §5, «Lo nuevo». Cambiar «ningún caso mínimo tiene dos parejas o más» por «en el recorrido, ningún caso mínimo tiene dos parejas ni tres».
- Resumen. Cambiar «Los casos mínimos del régimen, por palabras de clases, con una a siete letras de más.» por «Los casos mínimos del régimen con hasta tres parejas en $S$, por palabras de clases, con una a siete letras de más.»
- Alcance del título. Cambiar «Da los casos mínimos de «tiene continuación» hasta siete letras de más.» por «Da los casos mínimos del régimen, con hasta tres parejas en $S$ y hasta siete letras de más.»
- *Dato mío.* Sin tope de parejas, con $k\le 5$, tampoco hay mínimas con dos parejas o más. Con $k=6$ y 7 no lo recorrí.

**3. (Menor) El Corolario 2 cita el Corolario 1 fuera de su marco.** §3, Paso 1. El Corolario 1 está dicho en el marco del §1. Ahí las parejas son $\{a,b\}$ y $\{e,f\}$, con $a<b<e<f$. En la ventana abstracta las parejas de $E$ son dos parejas cualesquiera. La prueba del Corolario 1 no usa la forma de las parejas. Usa que cada clase es un intervalo de letras sueltas en $Y$.

- *Corrección.* Agregar después del Corolario 1: «*Sobre las hipótesis.* La prueba no usa que las parejas de $Y$ sean $\{a,b\}$ y $\{e,f\}$. Vale con dos parejas cualesquiera de $Y$: la clase de una letra es la cantidad de letras de esas parejas más livianas que ella.»
- *Dato mío.* Con parejas cruzadas o anidadas, todo origen de hasta siete letras tiene continuación. Ahí el Corolario 1 vale sin contenido.

**4. (Menor) «Lo corre en uno» es ambiguo.** El lema vale con lugar $m$ o $m+1$. Con lugar $m-1$ es falso. Ejemplo en el marco del §1, con las letras escritas por su peso: $S=0\ 2\ 1\ 4\ 3$, $Y=[0\,1]\ 4\ [2\,3]\ g$, $z=4$. El lugar de $z$ es 4 en $S$ y 3 en $Y$. Vale $S\to Y$. No vale $S-z\to Y-z$: el prefijo $\{0,2\}$ queda sin servir.

- Resumen. Cambiar «Una letra suelta que conserva su lugar, o lo corre en uno» por «Una letra suelta que conserva su lugar, o lo atrasa en uno».
- §8. Cambiar «que conserva su lugar o lo corre en uno» por «que conserva su lugar o lo atrasa en uno».

**5. (Menor) Dos citas apuntan a la sección equivocada.** La inversión y el Lema D están citados en el §1 del Criterio del esqueleto. El §2 de esa nota los usa.

- §5. Cambiar «sale por la inversión ([El criterio del esqueleto](CRITERIO_DEL_ESQUELETO.md), §2)» por «... §1)».
- §7. Cambiar «Es cerrada por el Lema D ([El criterio del esqueleto](CRITERIO_DEL_ESQUELETO.md), §2)» por «... §1)».
- *Dato mío.* La inversión no falló en ninguna transición. El régimen con $b$ anterior a $a$ da las mismas cifras con $k\le 4$.

**6. (Menor) La última frase del §7 dice de más.** El Corolario 3 habla de letras sueltas de más. $k$ cuenta también las letras de más en parejas de $S$.

- Cambiar «Una cota para las letras que una continuación debe mover daría U.» por «Una cota para las letras movidas acotaría las letras sueltas de más de un caso mínimo. Las letras de más en parejas de $S$ piden otro argumento.»

**7. (Menor) El paso 2 del camino afirma sin prueba.** §7, «Autómata».

- Cambiar «es un lenguaje regular de palabras de clases» por «sería un lenguaje regular de palabras de clases. No está probado».

**8. (Menor) El control del Corolario 2 no toca fallas de dos pasos.** En mis ventanas todo caso sin cadena es un caso sin continuación. No hallé ninguna $C$ con continuación y sin cadena. Entonces el cómputo prueba el corolario solo en su parte fácil.

- *Corrección.* En «Qué no cubre el control» del §8, decir de qué tipo son los casos sin cadena del control. Si ninguno tiene continuación, decirlo: «Ningún caso sin cadena del control tiene continuación. El control no incluye fallas de dos pasos.»
- *Sugerencia.* Sumar al control fallas conocidas con dos genéricas en una clase fina.

## Cifras: las mías contra las de la nota

Régimen con $a$ anterior a $b$ y hasta tres parejas en $S$.

| $k$ | Palabras | Con continuación | Mínimas sin parejas | Con una pareja | Con dos o tres | Contadas con pesos | Contra la nota |
|---|---|---|---|---|---|---|---|
| 1 | 90 | 40 | 4 | 32 | 0 | 36 | Coincide |
| 2 | 2 200 | 1 496 | 14 | 128 | 0 | 146 | Coincide |
| 3 | 39 750 | 32 346 | 8 | 104 | 0 | 156 | Coincide |
| 4 | 598 000 | 532 482 | 0 | 8 | 0 | 32 | Coincide |
| 5 | 7 896 250 | 7 380 350 | 0 | 0 | 0 | 0 | Coincide |
| 6 | 94 123 750 | 90 384 894 | 0 | 0 | 0 | 0 | Coincide |
| 7 | 1 031 387 500 | no decidida | — | — | — | — | Coincide la primera columna |

- **Cómo decidí.** Con $k\le 5$: definición con pesos, todo reparto de cada palabra. Con $k=6$: un reparto por palabra, por el Corolario 1.
- **Disposiciones con pesos con $k=5$.** Conté 34 995 240. Coincide con el dato del relevo.
- **Familias sin parejas.** 10, 4, 4, 2 y 2. Coinciden. Las cuatro de $k=1$ también.
- **Los ocho casos de $k=4$.** Coinciden, palabra por palabra.
- **Mínimas sin parejas en la excepción, con pesos.** 0, 14, 8 y 0 con $k=1$ a 4. Coinciden.
- **Cifras que no coinciden.** Ninguna. El único dato erróneo es la continuación de β1.

Otros conteos de mi control.

| Control | Alcance | Pruebas | Fallas |
|---|---|---|---|
| Lema de clases, toda $Y$ | toda $S$ con $N\le 5$ | 3 924 536 con $N=5$ | 0 |
| Lema de clases, $Y$ con dos parejas | toda $S$ con $N=6$ | 1 068 594 | 0 |
| Lema de clases, $Y$ con dos parejas | 4 000 orígenes con $N=7$ | 40 657 610 | 0 |
| Lema de clases, $Y$ con dos parejas | 200 orígenes con $N=8$ | 46 553 356 | 0 |
| Lema de borrado, lugar $m$ o $m+1$ | los mismos recorridos | 41 586 438 con $N=7$ | 0 |
| Corolario 1, todo origen | $k\le 4$, cualquier cantidad de parejas | 9 543 900 palabras con $k=4$ | 0 |
| Corolario 1, régimen | $k=5$ | 34 995 240 disposiciones | 0 |
| Nueve umbrales contra pesos | toda palabra con $k\le 4$ | 9 543 900 con $k=4$ | 0 |
| Corolario 3 | toda mínima con $k\le 4$ | 6 472 continuaciones | 0 |
| Corolario 2, toda ventana con $N=6$ y 7 | toda $C$ | 13 090 320 pares | 0 |
| Corolario 2, 300 ventanas con $N=8$ | $C$ con hasta dos parejas | 47 544 840 pares | 0 |
| Corolario 2, tipo L con $N=10$ y 11 | muestra de $C$ del régimen | 5 508 212 pares | 0 |

$N$ es la cantidad de letras de $L$. Un par es $(C,C')$ con dos genéricas vecinas cambiadas.

*Casos sin cadena en el control del Corolario 2.* 614 926 pares. Todos son pares sin continuación. Fallas de dos pasos: 0.

## Qué intenté romper

- **$K$ que no es un intervalo.** El Lema de clases falla: 176 726 fallas en 1 613 308 pruebas con $N=6$. La hipótesis hace falta.
- **Orden contrario al de $S$.** Falla: 245 798 fallas en 1 121 752 pruebas con $N=6$.
- **Una letra de $K$ en una pareja de $Y$.** Cambié dos letras de pesos vecinos al orden de $S$. No falló nunca. Las parejas de $Y$ cambian: por eso el lema pide letras sueltas.
- **$Y$ fuera del marco.** Probé $Y$ con cero a tres parejas, y con $g$ en pareja. Los dos lemas valen igual.
- **Lema de borrado sin la condición.** Es falso con todo corrimiento distinto de 0 y 1. Con $N=6$: 29 797 fallas de 859 005 con corrimiento $-1$. Lo mismo con corrimiento $+2$.
- **Casos de borde del borrado.** $z$ primera, $z$ última, $S$ con parejas, $L$ con dos letras. Sin fallas.
- **Corolario 1 con parejas de $Y$ cruzadas o anidadas.** Sin diferencias. Todo origen tiene continuación.
- **Parejas de dos letras entre $a$, $b$, $e$ y $f$ en $S$.** Las incluí en «todo origen». Sin diferencias.
- **La propiedad sube.** Ninguna palabra sin continuación tiene una reducción con continuación, con $k\le 4$.
- **Más de tres parejas.** Régimen sin tope de parejas con $k\le 5$. Ninguna mínima nueva.
- **Corolario 2 fuera de su marco.** Ventanas de tipo T, con $n$ en una pareja de $B$. 3 629 410 pares sin diferencias.
- **Búsqueda de fallas de dos pasos.** Muestras en 45 ventanas de tipo L con 10 letras y 45 con 11. No apareció ninguna.

## Qué no revisé

- **Fila $k=7$.** Solo conté las palabras.
- **Fila $k=6$ con pesos.** La decidí con un reparto por palabra.
- **Corolario 2 en una falla de dos pasos.** No hallé ninguna. La prueba a mano cubre ese caso.
- **Resultados citados.** Lema H, Lema D, Lema P y Hecho 3. Los tomé como están dichos.
- **Definiciones de notas viejas.** No comprobé que coincidan con las del §1.
- **Marco del §3 en el tipo L.** No comprobé que ninguna pareja de $W_{c-1}$ sea pareja de $W_{c-2}$.
- **«Hecho hasta ahora» del §7.** No leí Las parejas del tipo L.
- **El camino del §7.** El ancho acotado y el autómata son un plan.
- **Programas y registros del autor.** No los leí.

## Programas y registros

Carpeta: [revision_paso_por_clases](revision_paso_por_clases). Los ejecutables quedan fuera del repositorio.

| Archivo | Qué hace |
|---|---|
| `nucleo.h` | Definición literal: Gale, servir, continuar. Búsqueda de destinos con poda. |
| `lemas.cpp` | Lema de clases, Lema de borrado, inversión y controles negativos. |
| `tabla.cpp` | Palabras de clases, Corolario 1, nueve umbrales, mínimas y Corolario 3. |
| `cor2.cpp` | Corolario 2 por fuerza bruta en ventanas abstractas. |
| `literal.py` | Definición con conjuntos de Python. Control cruzado y familias del §5. |
| `explora_cor2.sh`, `suma_cor2.awk` | Ventanas de tipo L y de tipo T, y su resumen. |
| `correr.sh`, `correr_largo.sh` | Compilan y corren todo. Piden la variable `BIN`. |

| Registro en `reg/` | Contenido |
|---|---|
| `lemas.log` | Los dos lemas, la inversión y los controles negativos. |
| `tabla.log` | Filas $k=0$ a 4, con la lista de mínimas. |
| `tabla_k5.log`, `tabla_k5_sin_tope.log`, `tabla_k6.log`, `tabla_k7_cuenta.log` | Filas largas. |
| `tabla_variantes.log` | Régimen con $b$ anterior a $a$. Régimen sin tope de parejas. |
| `cor1.log` | Corolario 1 con todo origen. |
| `cor2.log`, `cor2_tipoL_N10.log`, `cor2_tipoL_N11.log`, `cor2_tipoT_N9.log`, `cor2_resumen.log` | Corolario 2. |
| `literal.log`, `familias_literal.log`, `familias.log` | Control en Python y familias. |
| `minimas_calculadas.txt`, `minimas_de_la_nota.txt` | Las 34 palabras comparadas. |

*Procesador.* Los registros suman 307 segundos. Las pruebas previas sumaron unos 50 segundos más. Total: unos seis minutos.

*Qué fue entero.* Los lemas con $N\le 6$. El Corolario 1 con $k\le 4$. La tabla con $k\le 6$. El Corolario 2 con $N\le 7$.

*Qué fue muestra.* Los lemas con $N=7$ y 8. El Corolario 2 con $N\ge 8$.
