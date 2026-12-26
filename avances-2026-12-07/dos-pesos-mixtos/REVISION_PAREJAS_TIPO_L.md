Revisión hecha por otra instancia de IA (Claude). Ningún humano revisó este texto.

# Revisión de «Tipo L: una disposición cerrada tiene a lo sumo dos parejas»

*22 de diciembre de 2026. Revisor: otra instancia de IA, Claude Fable 5.2 (Anthropic), en una sesión aparte.*

Nota revisada: [Parejas del tipo L](PAREJAS_TIPO_L.md), en la versión anterior a las correcciones. El §9 de la nota dice qué cambió después.

El texto que sigue es el informe del revisor. El autor cambió una sola cosa: esta cabecera.

Revisé la nota `PAREJAS_TIPO_L.md` de la carpeta `dos-pesos-mixtos`. No leí los controles del autor ni su registro. Escribí mis programas desde el texto de las notas. No leí ni usé ningún programa publicado. No leí los núcleos de los revisores anteriores. Leí `REVISION_TIPO_T.md` como modelo de formato. Una búsqueda de texto me mostró renglones sueltos de otras dos revisiones. Mis programas y mis registros están en [revision_parejas_tipo_l](revision_parejas_tipo_l/).

## 1. Veredicto

No hallé errores de matemática en los enunciados probados. Hallé una frase falsa en el §6: ninguna prueba la usa. Hallé siete detalles menores.

| Enunciado | Veredicto | Base |
|---|---|---|
| Lema de lectura (§1) | Probado | Relectura de cada propiedad y de los casos de borde. |
| Teorema L1 (§2) | Probado, dadas las citas | Relectura. Parte 1 repetida: cifras iguales. Comprobación directa con $c\le 11$. |
| Lecturas del Teorema L1 (§2) | Probado, dado L1 | Los casos 2 y 3 son el complemento de los pesos. El caso 1 es un subcaso. |
| Teorema L2 (§3) | Probado, dadas las citas | Relectura. Partes 2 y 2 bis repetidas: cifras iguales. Comprobación directa con $c\le 11$. |
| Complemento (c) (§3) | Probado, dadas las citas | Relectura. (c) vale en toda cerrada de mi Parte 2. |
| Forma de una cerrada con dos parejas (§3) | Probado, dados L2 y (c) | Relectura. Ver el hallazgo 8. |
| Teorema L3 (§4) | Probado, dado L2 | Relectura. Con tres y cuatro parejas no hallé cerradas. |
| Consecuencia 21 (§4) | Probado, dados L1, L2 y L3 | Relectura de los cuatro puntos. |
| Consecuencia 22 (§4) | Probado, dadas las citas | Relectura. Ver el hallazgo 7. |
| Datos del §5 | Repetidos | Toda cifra repetida coincide. Una muestra no se puede repetir: hallazgo 3. |
| Ejemplos del §6 | Repetidos | Los tres ejemplos valen. |
| Frase de la obstrucción local (§6) | Falso, como está escrita | Hallazgo 1. Es un dato suelto. |

- «Probado, dadas las citas» significa: no hallé hueco. No volví a probar los resultados citados.
- Las citas son cuatro. Uno: la Proposición R, con el Hecho 3 y el Lema D. Dos: el Teorema del esqueleto. Tres: las Consecuencias 19 y 20. Cuatro: el origen de (K1) y (K2).
- Ningún enunciado quedó «con hueco». Ningún enunciado probado quedó «falso».
- Toda cifra de la nota que repetí coincide con la mía. No hubo ninguna diferencia.
- *A mano:* el Lema de lectura, el Teorema L3 y las Consecuencias 21 y 22. Cada uno vale dadas sus premisas.
- *Asistido por cómputo:* los Teoremas L1 y L2 y el Complemento (c). Usan los casos finales.
- *Datos y ejemplos:* los §5 y §6 de la nota. También el §4 de esta revisión.

## 2. Hallazgos

1. **Media. §6, «Una obstrucción local».** La frase dice: «la mejor $B$ sirve todos los prefijos menos el último». Es falsa como está escrita. Leí «el último» como el último prefijo propio de $C$. Quité un prefijo propio por vez. Busqué una $B$ que sirva todos los demás.

   | $c$ | cerradas finales con dos parejas | alcanza quitar cualquiera | no alcanza quitar el último | no alcanza quitar el primero | alcanza quitar alguno |
   |---|---|---|---|---|---|
   | 11 | 576 | 576 | 0 | 0 | 576 |
   | 12 | 10 528 | 8992 | 768 | 768 | 10 528 |
   | 13 | 70 720 | 51 520 | 10 368 | 10 368 | 70 720 |

   - Con $c=11$ la frase vale. Ahí alcanza quitar cualquiera de los seis prefijos propios.
   - Con $c=12$ y 13 la frase falla: 768 y 10 368 cerradas.
   - Con $c=13$, 1536 cerradas están en las dos columnas de «no alcanza».
   - Los prefijos del medio alcanzan siempre.
   - *Contraejemplo con $c=12$.* $W_{12}$ tiene $\{0,1\},\{2,3\}$. $W_{11}$ tiene $\{1,4\},\{5,6\}$. $W_{10}$ tiene $\{1,7\},\{8,9\}$. $C=[1\,7]\;5\;6\;2\;3\;4\;[8\,9]\;0$. Ninguna $B$ sirve todos los prefijos salvo el de 9 letras. Para cada tamaño de 2 a 7 hay una $B$ que falla solo ahí.
   - Decidí el contraejemplo dos veces: con el núcleo y con la fuerza bruta literal. La fuerza bruta recorre las 362 880 disposiciones $B$.
   - Lo que vale en mis datos: alguna $B$ sirve todos los prefijos menos uno. Vale en toda cerrada final con $c=11$, 12 y 13.
   - En la mayoría de las cerradas alcanza quitar cualquier prefijo propio. El último prefijo no tiene un papel aparte.
   - No corrí $c=14$.
   - No leí el control del autor. No sé qué midió.
   - *Corrección:* limitá la frase a $c=11$, o escribí «menos uno». Decí con qué $c$ se midió.

2. **Menor. Resumen, §5 y §7: alcance de los datos con dos parejas.** La nota dice menos de lo que sus datos muestran. Sea una ventana con dos parejas de los pesos de (a). Tiene nueve letras no genéricas o más: siete especiales, $b_1$ y $b_2$. $W_{c-2}$ tiene $c-2$ letras. Entonces la ventana tiene a lo sumo $c-11$ letras genéricas. Son cero con $c=11$, una con $c=12$ y dos con $c=13$. La Parte 2 y la tabla del §5 recorren todos esos casos. Con $c\le 13$ no queda ninguna ventana sin recorrer. La frase «las ventanas con más letras genéricas no están recorridas» vale desde $c=14$. *Corrección:* agregá un enunciado al Resumen y al §7. Texto propuesto: «Sea $c\le 13$, en el tipo L con (K1) y (K2). Ninguna falla de dos pasos tiene dos parejas o más en $W_{c-2}$». Marcalo como asistido por cómputo. Usa los Teoremas L2 y L3 y la tabla del §5. Sale otra lectura: el cuadro de la Consecuencia 22 pide $c\ge 14$. Mis cifras coinciden, por dos caminos: ver el §3.5.

3. **Menor. §5, «Muestra con $c=12$».** La nota no dice qué 4 ventanas de las 1250 forman la muestra. No pude repetir las cifras 272 y 413 111 268. El registro puede decirlo: no lo leí. Mi cuenta de ventanas da 1250. Corrí otra muestra: 10 ventanas, 488 cerradas y 815 925 960 pares. Ninguna excepción. *Corrección:* escribí el reparto de la muestra en el §5. Otro detalle: «el recorrido entero pide horas» depende del programa. Mi programa recorre 10 ventanas en 14 segundos. Con ese ritmo, el recorrido entero pide unos 30 minutos. No lo corrí: excede mi presupuesto.

4. **Menor. §4, «Comprobación», contra la tabla del §8.** El §4 dice: la Parte 3 evalúa «toda disposición del régimen» con $c=11$ y 12. La tabla del §8 dice «sin filtro y un lado». Las dos frases no coinciden. *Corrección:* escribí en el §4 «toda disposición del régimen de un lado». Decí que el otro lado sale por la inversión. Mis corridas evalúan los dos lados con $c=9$ a 12: ninguna cerrada.

5. **Menor. §1, condición (c).** Dos detalles. Uno: el «o sea» supone un orden entre las letras especiales. Ese orden existe si cada bloque tiene a lo sumo una letra especial. Vale en una cerrada con dos parejas: ahí $b_1$ y $b_2$ no son especiales. No vale siempre: una pareja $\{u,p\}$ lo rompe. Dos: $\rho$ no está definida si $r$ y $r'$ comparten un bloque. No afecta al Complemento (c): ahí $r$ y $r'$ son sueltas. *Corrección:* limitá el «o sea» a las $C$ sin dos letras especiales en un bloque.

6. **Menor. §7, «Lema de tres pasos».** Dice: «Una $C'$ fuera de la forma tiene cadena, por los Teoremas L1 y L2». La forma del §3 junta el régimen, el Teorema L2 y (c). Entonces la frase usa el Teorema del esqueleto, el Teorema L2 y el Complemento (c). No usa L1 de forma directa. *Corrección:* cambiá la cita.

7. **Menor. §4, prueba de la Consecuencia 22.** La cita al §1 del esqueleto da (K1) y (K2) para una falla con (H). La prueba no dice que un sistema de ternas cumple (H). Lo dice la prueba de la Consecuencia 19 de El tipo T. Otro detalle: la Consecuencia 20 pide (K1) y (K2). La prueba la usa antes de nombrarlas. *Corrección:* agregá «un sistema de ternas cumple (H)». Poné la frase de (K1) y (K2) antes de la Consecuencia 20.

8. **Menor. §3, «La forma de una cerrada con dos parejas».** La lista ordenada no nombra la letra especial de afuera. La frase siguiente sí la nombra. Con esa letra, el orden empieza o termina con una letra de la cima. *Corrección:* agregá dos veces «a lo sumo una letra de la cima». Van antes de $Q_1$ y después de $Q_2$. Un dato: en mis corridas, la letra de afuera pesa menos que $p$. Ver el §4.

## 3. Cifras: las mías contra las de la nota

Evalúo los dos lados del régimen. Cuento una vez cada disposición. Cuento el régimen de dos maneras: por fórmula y por enumeración. Las dos cuentas coinciden en toda corrida sin filtro. Con filtro cuento el régimen solo por fórmula.

- *Corridas enteras.* Partes 1, 2 y 2 bis. Tres parejas. Datos del §5. Tres pasos con $c=11$. Ventanas no finales con $c\le 11$. $c=14$ con una letra genérica.
- *Muestras declaradas.* Parte 2 sin filtro con $c=13$ y 14. Tres pasos con $c=12$. Un solo paso con $c=12$. $c=14$ con dos y con tres letras genéricas.

### 3.1 Parte 1: casos finales con una pareja (§2)

| $c$ | ventanas | disposiciones del régimen | cumplen (a) o (b) | cerradas | cerradas con (a) | cerradas con (b) | fallas de dos pasos | ¿igual a la nota? |
|---|---|---|---|---|---|---|---|---|
| 9 | 84 | 8160 | 96 | 24 | 0 | 24 | 0 | sí |
| 10 | 364 | 288 960 | 11 760 | 2888 | 2456 | 432 | 0 | sí |
| 11 | 504 | 3 386 880 | 197 760 | 40 648 | 37 768 | 2880 | 144 | sí |
| 12 | 225 | 13 608 000 | 994 560 | 171 000 | 163 800 | 7200 | 0 | sí |

- Toda cerrada cumple (a) o (b). No hay violaciones del Teorema L1.
- Ventanas con el régimen vacío: 20 con $c=9$ y 25 con $c=10$. La tabla las cuenta, como dice la nota.
- La nota da las cifras de (a) y de (b) con $c=9$ y 10. Coinciden.
- Las 144 fallas: 72 por lado, todas de (a), en 2 ventanas. Todas tienen la pareja $\{0,8\}$, con dos letras no especiales. $p=u$ en 32 y $p=v$ en 112.
- Conté las ventanas a mano: 84, 364, 504 y 225.

### 3.2 Parte 2 y Parte 2 bis: casos finales con dos parejas (§3)

| $c$ | ventanas | disposiciones del régimen | pasan el filtro | cerradas | con continuación | ¿igual a la nota? |
|---|---|---|---|---|---|---|
| 9 | 420 | 5280 | 0 | 0 | 0 | sí |
| 10 | 4410 | 417 000 | 312 | 0 | 0 | sí |
| 11 | 16 632 | 12 579 840 | 28 256 | 576 | 0 | sí |
| 12 | 28 980 | 188 697 600 | 813 120 | 10 528 | 0 | sí |
| 13 | 23 760 | 1 437 004 800 | 9 660 480 | 70 720 | 0 | sí |
| 14 | 7425 | 4 490 640 000 | 42 271 680 | 172 704 | 0 | sí |

- En toda cerrada, las dos parejas cumplen (a), tienen lados opuestos y vale (c).
- Mi filtro calcula la forma en la disposición misma. No arma la reducción a una pareja. Da las cifras de la nota.

Tres cuentas más, fuera de la nota:

| $c$ | ventanas con cerradas | disposiciones con (a) en las dos parejas y lados opuestos | de esas, con (c) |
|---|---|---|---|
| 11 | 48 | 6720 | 1920 |
| 12 | 318 | 176 640 | 46 656 |
| 13 | 592 | 1 738 560 | 423 936 |
| 14 | 330 | 6 326 400 | 1 428 480 |

- *Parte 2 bis.* Evalué sin filtro todo el régimen con $c=9$ a 12: 201 699 720 disposiciones. Cerradas: 0, 0, 576 y 10 528. Toda cerrada pasa el filtro. Coincide con la nota.
- *Muestras sin filtro, fuera de la nota.* Con $c=13$: 372 ventanas, 22 498 560 disposiciones y 1664 cerradas. Con $c=14$: 29 ventanas, 17 539 200 disposiciones y ninguna cerrada. Toda cerrada pasa el filtro.
- Conté las ventanas a mano con $c=13$ y 14: 23 760 y 7425.

### 3.3 Casos finales con tres parejas (§4)

| $c$ | ventanas | disposiciones del régimen | pasan el filtro | evaluadas | cerradas |
|---|---|---|---|---|---|
| 9 | 420 | 768 | 0 | 768 | 0 |
| 10 | 12 180 | 151 320 | 0 | 151 320 | 0 |
| 11 | 113 400 | 10 277 280 | 432 | 10 277 280 | 0 |
| 12 | 488 250 | 352 107 000 | 50 712 | 352 107 000 | 0 |
| 13 | 1 108 800 | 6 945 523 200 | 2 471 616 | 2 471 616 | 0 |

- La nota no da cifras de la Parte 3. Coincide el resultado: ninguna cerrada.
- Con $c=9$ a 12 evalué todo el régimen, de los dos lados. Con $c=13$ evalué las disposiciones que pasan el filtro.

### 3.4 Fallas con una pareja (§5)

| ventanas | $c$ | evaluadas | cerradas | fallas de dos pasos | ¿igual a la nota? |
|---|---|---|---|---|---|
| finales | 9, 10 y 12 | 1 006 416 | 173 912 | 0 | sí |
| finales | 11 | 197 760 | 40 648 | 144 | sí |
| con una letra genérica | 10 | 5376 | 288 | 0 | sí |
| con una letra genérica | 11 | 846 720 | 132 336 | 80 | sí |
| con dos letras genéricas | 11 | 193 536 | 2880 | 0 | sí |
| con una letra genérica | 12 | 17 798 400 | 2 528 640 | 5448 | sí |

- Ventanas con letras genéricas: 672, 3276, 3024 y 5040, en el orden de la tabla.
- *Las 224 fallas, sin la reducción.* Evalué todo el régimen de toda ventana de $c=11$ con una pareja. Son 6804 ventanas y 40 642 560 disposiciones. Hallé 175 864 cerradas y 224 fallas. Son las sumas de la tabla: $40\,648+132\,336+2880$ y $144+80$.
- Las 80 fallas están en una ventana. Ahí $p=u$, y la pareja tiene una letra no especial.
- Las 5448 fallas están en 19 ventanas, 2724 por lado. Todas cumplen (a). La pareja tiene dos letras no especiales. Es $\{0,9\}$ en 4616.
- El número 5448 aparece en Dos parejas en el medio, §6, con otro universo. Ahí cuenta fallas de $c=11$ con una letra genérica no borrable. No investigué la coincidencia.

### 3.5 Dos parejas y letras genéricas (§5)

| $c$ | letras genéricas | ventanas | evaluadas | cerradas | con continuación | ¿igual a la nota? |
|---|---|---|---|---|---|---|
| 12 | 1 | 166 320 | 537 600 | 25 088 | 0 | sí |
| 13 | 1 | 318 780 | 17 487 360 | 587 328 | 0 | sí |
| 13 | 2 | 914 760 | 26 611 200 | 705 056 | 0 | sí |

- Las evaluadas cumplen (a) en las dos parejas, con lados opuestos. No piden (c).
- De las evaluadas, cumplen (c): 153 600, 4 618 944 y 7 603 200. Ninguna evaluada sin (c) es cerrada.
- *Segundo camino.* El programa `inserta` toma cada cerrada final. Le inserta las letras genéricas con todo peso y en todo lugar. Decide cada candidata. Son 46 080, 1 042 272 y 2 280 960 candidatas. Da las mismas cerradas: 25 088, 587 328 y 705 056. Ninguna tiene continuación.
- El segundo camino usa el Lema D. Toda cerrada con letras genéricas sale de una cerrada final.
- El segundo camino no supone L2 en la ventana con letras genéricas. El primero sí. Las cuentas iguales comprueban L2 en esas ventanas, dado el Lema D.

### 3.6 Tres pasos (§5)

| dato | nota | mío |
|---|---|---|
| ventanas de $c=11$ con dos parejas de los pesos de (a) | 80 | 80 |
| ventanas con cerradas | 48 | 48 |
| cerradas | 576 | 576 |
| pares $(C,D)$ | 118 284 264 | 118 284 264 |
| excepciones | 0 | 0 |
| ventanas de $c=12$ | 1250 | 1250 |
| muestra de $c=12$ | 4 ventanas, 272 cerradas, 413 111 268 pares | otra muestra: 10 ventanas, 488 cerradas, 815 925 960 pares |

- Con $c=11$ recorrí todo. En cada ventana con cerradas: las 764 palabras $W_8$ y sus 385 560 disposiciones $D$. Son 18 506 880 casos.
- En 15 255 000 casos, $D$ tiene una continuación cerrada. Cada una tiene otra continuación que no es cerrada.
- Decido «cerrada» en toda disposición de $W_9$, también fuera del régimen.
- Mi programa tiene dos caminos. Uno prueba $D\to C$ con cada cerrada. El otro lista toda continuación de $D$. Dan las mismas cuentas en una muestra de 5 ventanas.
- Mi muestra de $c=12$: las ventanas de índice 7 módulo 125. El orden es el de mi programa. Ninguna excepción.

### 3.7 Ejemplos del §6

| ejemplo | resultado |
|---|---|
| $C=1\;3\;6\;7\;4\;5\;2\;[0\,8]$, con $c=11$ | 8 continuaciones, todas muertas: es una falla de dos pasos |
| sus dos partidas, con $W_9$ sin parejas | 4 continuaciones cada una, todas muertas: son fallas |
| «unir letras vecinas» | sale de las dos filas de arriba |
| $D=0\;2\;3\;4\;1$ hacia $\{2,3\},\{4,5\}$ | la única continuación es $0\;[2\,3]\;[4\,5]\;1$ |

Decidí cada ejemplo dos veces: con el núcleo y con la fuerza bruta literal.

## 4. Qué intenté romper

Nada de lo que sigue rompió un enunciado probado de la nota. La frase del hallazgo 1 sí cayó.

**Los Teoremas L1, L2 y L3 sin la reducción.** Recorrí toda ventana de tipo L con (K1) y (K2). Recorrí toda $W_{c-2}$, con sus letras genéricas. Pedí en cada cerrada: régimen, L1, L2, L3 y (c).

| $c$ | parejas en $W_{c-2}$ | qué evalué | ventanas | disposiciones | cerradas | violaciones |
|---|---|---|---|---|---|---|
| 9 | 0 a 3 | toda disposición | 928 | 141 120 | 3384 | 0 |
| 10 | 0 a 4 | toda disposición | 28 268 | 14 265 720 | 235 088 | 0 |
| 11 | 1 a 4 | todo el régimen | 494 991 | 108 795 960 | 176 440 | 0 |

- Con $c=9$ y 10 no usé el Teorema del esqueleto. Con $c=11$ sí: evalué solo el régimen.
- Cerradas por cantidad de parejas, con $c=10$: 231 912, 3176, 0, 0 y 0. Con $c=11$, de una a cuatro parejas: 175 864, 576, 0 y 0.
- Con $c=10$ hallé 144 fallas, todas sin parejas en $W_8$. Las cifras 235 088 y 144 coinciden con un dato publicado: El criterio del esqueleto, §9.
- Con tres parejas o más no hallé cerradas.
- Las 576 cerradas con dos parejas de $c=11$ están todas en casos finales.
- Con $c=12$ y 13, el segundo camino del §3.5 comprueba L2 en ventanas no finales.

**Fuera del régimen.** No hallé cerradas fuera del régimen.

- Con $c=9$ y 10, toda ventana: 123 552 y 12 411 576 disposiciones fuera del régimen.
- Casos finales de $c=11$: 16 934 400 con una pareja y 71 245 440 con dos.

**Versiones de (a3).** Conté las letras especiales del lado de afuera. Miré cada pareja con (a) de cada cerrada.

| variante más fuerte | resultado |
|---|---|
| sin la excepción: «afuera no hay letras especiales» | falsa. Una pareja: 632 casos con $c=11$ y 5400 con $c=12$. Dos parejas: 768 con $c=12$ y 10 368 con $c=13$ |
| con la excepción, y la letra de afuera pesa menos que $p$ | vale en todos los casos de la fila de arriba |

- Las versiones más débiles no hacen falta: (a3) vale como está en toda corrida.
- Con $a<r$ no hay letras especiales afuera. Con $a>r'$ nunca hay dos.
- Ejemplo de la excepción: la $C$ del hallazgo 1. La pareja $\{8,9\}$ tiene afuera la letra 0.
- Las cifras 768 y 10 368 repiten las del hallazgo 1. Los conjuntos son distintos.
- No medí el peso de la letra de afuera con $c=14$.
- *Una versión más fuerte, dato del revisor.* En toda cerrada de la Parte 1, la letra de afuera pesa menos que $p$. El peso y el lado se leen igual en $C$ y en su reducción. Entonces la prueba del Teorema L1 da también esa versión. Nadie revisó este argumento.

**Versiones de (c) y de la forma del §3.** Las medí en las cerradas con dos parejas.

| variante más fuerte | resultado |
|---|---|
| «ninguna letra especial entre $p$ y $h$, salvo $r$ y $r'$» | falsa en 256 de las 576 cerradas de $c=11$ |
| «ninguna letra de la cima entre $Q_1$ y $p$» | falsa en 128 de las 576 |
| «ninguna letra entre $p$ y $\rho$, salvo $r$ y $r'$» | falsa con letras genéricas. Con $c=13$ y una letra genérica: 112 576 de 587 328 cerradas |
| «$\rho$ es siempre $r'$» | falsa: mitad y mitad en toda corrida |

- Ejemplo de la primera fila, con $c=11$: $W_{11}=\{0,1\},\{2,3\}$, $W_{10}=\{0,4\},\{5,6\}$, $W_9=\{0,7\},\{1,8\}$ y $C=[0\,7]\;5\;6\;2\;3\;4\;[1\,8]$. Es cerrada. Las letras 2 y 3 están entre $\rho=6$ y $h=4$.
- (c) no se puede reforzar en esas direcciones.

**El enunciado de un solo paso del §7.** Dice: sea $D\to C$, con $C$ en la forma del §3. Entonces hay $C'$ fuera de la forma, con $D\to C'$. La nota no lo afirma: lo propone. Lo medí.

| $c$ | ventanas | disposiciones con la forma | $D$ con una continuación con la forma | pares $(C,D)$ | excepciones |
|---|---|---|---|---|---|
| 11 | las 80 | 1920 | 23 838 468 | 368 482 824 | 0 |
| 12 | 10 de 1250 | 1416 | 36 054 300 | 2 300 120 526 | 0 |

- Con $c=11$ el recorrido es entero: toda $W_8$ y toda $D$. El enunciado vale.
- Con $c=12$ es una muestra: las ventanas de índice 7 módulo 125.
- Escribí la forma dos veces, en dos programas. Las dos cuentas dan 1920 con $c=11$.

**Dos parejas y letras genéricas con $c=14$.** La nota no recorre estas ventanas. Busqué una cerrada con continuación.

| letras genéricas | camino | parte recorrida | candidatas o evaluadas | cerradas | con continuación |
|---|---|---|---|---|---|
| 1 | `inserta` | entera: las 70 720 cerradas finales de $c=13$ | 8 486 400 | 4 914 304 | 0 |
| 2 | `inserta` | 3 de 4 partes: 7896 de las 10 528 cerradas finales de $c=12$ | 46 902 240 | 15 384 528 | 0 |
| 3 | `inserta` | 36 de las 576 cerradas finales de $c=11$ | 5 702 400 | 1 055 340 | 0 |
| 1 | condiciones necesarias de L2 | 713 ventanas: 1 de cada 400 | 429 600 | 10 544 | 0 |
| 2 | condiciones necesarias de L2 | 4782 ventanas: 1 de cada 400 | 2 563 200 | 65 736 | 0 |

- No hallé ninguna cerrada con dos parejas y con continuación.
- Con una letra genérica el recorrido es entero, dado el Lema D.
- Las partes de `inserta` son clases de índice de las cerradas finales. Dos letras: 0, 1 y 2 módulo 4. Tres letras: 5 módulo 16.
- Falta la cuarta parte de dos letras genéricas: unos 8 minutos. Falta el resto de tres letras genéricas: unos 20 minutos.
- Es un dato. No dice nada de $c\ge 15$.

**Casos de borde.**

- *$p$ o $h$ dentro de la pareja.* Ocurre en cerradas. Casos finales de $c=11$ con una pareja: $a=p$ en 6424 cerradas y $a=h$ en 1096. Con dos parejas y $c=11$: $p$ está en una pareja en 320 cerradas. $h$ está en 128.
- *Pareja con dos letras especiales.* Solo puede cumplir (b): con (a1), $b$ no es especial. Ocurre: son las 24 cerradas de $c=9$.
- *Pareja de $W_{c-2}$ igual a una pareja de $W_c$.* Ocurre con palabras abstractas. Ejemplo con $c=9$: $W_9=\{0,1\},\{2,3\}$, $W_8=\{3,4\},\{5,6\}$, $W_7=\{0,1\}$ y $C=2\;3\;5\;[0\,1]\;6\;4$. Es cerrada y cumple (b).
- *Pareja igual a $\{p,h\}$.* El régimen queda vacío. No hay cerradas.
- *Pareja igual a $\{r,r'\}$.* El régimen no queda vacío. Ninguna disposición es cerrada.
- *$r$ y $r'$ en un mismo bloque.* Es el caso anterior. Mi fórmula del régimen lo cuenta aparte.
- *$p$ igual a una letra de la cima.* Son las ventanas con siete letras especiales. Están en toda corrida.

## 5. Qué leí a mano

- **§1, definiciones.** Seguí cada una. «Separa», lado y lado de afuera están bien definidos. La razón: fuera de $Q$ quedan dos letras de $\{p,h,r,r'\}$ o más. Con (a1), $Q$ contiene a lo sumo a $p$ o a $h$. La razón: $b>r'$, y $a$ no es $r$ ni $r'$.
- **§1, cota de $c$.** $W_{c-2}$ tiene $c-2$ letras. En un caso final son especiales o de parejas: a lo sumo $8+2k$. Las siete letras especiales seguras dan $c\ge 9$. Sale $9\le c\le 10+2k$.
- **§1, Lema de lectura.** Miré cada propiedad. Miré cuatro bordes. Uno: una pareja partida con una letra especial. Dos: $r$ y $r'$ en una pareja partida. Tres: $p$ o $h$ dentro de $Q$. Cuatro: $r$ o $r'$ dentro de $Q$. Todos cierran. Las formas (a) y (b) son conjunciones de propiedades de la lista.
- **§2, Teorema L1.** La cadena cierra: reducción, caso final, Parte 1, Teorema del esqueleto y Lema de lectura. La ventana reducida cumple (K1) y (K2): lo dice el esqueleto, §2.
- **§2, Lecturas.** Negué los pesos. Queda $b\ge p$, con $b\le r'$ o con $r\le a\le r'$. Son los casos 2 y 3. El caso 1 cae en uno de ellos.
- **§3, Teorema L2.** $C'$ es cerrada y está en el régimen. Por L1, sus dos parejas cumplen (a) o (b). Entonces la Parte 2 la evalúa. No hay círculo: L1 no usa L2.
- **§3, Complemento (c).** La reducción no parte parejas. La hipótesis del Lema de lectura vale sola.
- **§3, la forma.** Sea $p$ anterior a $h$. La pareja izquierda no contiene a $h$: $p$ quedaría después de $h$. Entonces $Q_1$ contiene a $p$ o a ninguna de las cuatro. Lo mismo vale con $Q_2$ y $h$. El orden de la nota sale.
- **§4, Teorema L3.** El lado de una pareja se lee en $C$ sola. Tres parejas y dos lados: dos comparten lado. Contradice L2.
- **§4, Consecuencia 21.** Los puntos 1 a 3 son los teoremas. Punto 4: arriba de $r'$ queda a lo sumo una letra.
- **§4, Consecuencia 22.** Seguí las citas: ver el §6. El punto 3 usa el punto 4 de la Consecuencia 21.
- **Cuentas de ventanas.** Conté a mano seis filas: 84, 364, 504, 225, 23 760 y 7425.

## 6. Citas

| cita | ¿existe y dice eso? |
|---|---|
| Proposición R (esqueleto, §2) | sí; pide exactamente dos parejas en $W_c$; vale con toda $W_{c-2}$ |
| «(K1), (K2) y el tipo se conservan» (esqueleto, §2) | sí |
| Teorema del esqueleto, parte (L) (esqueleto, §3) | sí; vale con toda $W_{c-2}$ y con «entre» estricto |
| Hecho 3 y Lema D (Dos parejas en el medio, §6) | Sí. El Lema D pide $C$ cerrada y $z$ genérica. La sección pide dos parejas en $W_c$. |
| Definiciones: letra especial, genérica, «entre», tipo L (esqueleto, §1) | sí |
| Origen de (K1) y (K2) (esqueleto, §1) | sí; pide (H): ver el hallazgo 7 |
| Consecuencia 19 (El tipo T, §5) | sí |
| Consecuencia 20, punto 2 (El tipo T, §6) | sí; pide un sistema de ternas |
| 224 fallas con una pareja (relevo) | sí; mi cuenta directa da 224 |
| Inversión (puente, §3) | La nota no la nombra. La usa la Parte 3, que recorre un lado. La enuncia el esqueleto, §1. No la leí en su fuente. |

## 7. Qué no revisé

- Los controles del autor y su registro. Me lo pidieron así.
- Por eso no revisé cuatro cosas del §8. Son las 37 corridas, el tiempo, la Parte 5 y la Parte 7.
- Las pruebas de los resultados citados. Son la Proposición R, el Hecho 3 y el Lema D. Son también el Teorema del esqueleto y las Consecuencias 19 y 20.
- Lo que esas pruebas citan a su vez. Ejemplos: las Consecuencias 12 y 16 y el Teorema B.
- La Parte 2 sin filtro con $c=13$ y 14, salvo dos muestras.
- Las ventanas con una pareja y dos o tres letras genéricas, con $c=12$.
- Las ventanas no finales con $c\ge 12$. Excepciones: las del §5 y las de $c=14$ del §4.
- El dato de tres pasos con $c=12$, salvo una muestra.
- La frase del §6 sobre las letras genéricas. No es un enunciado preciso.
- El relevo `CONTINUAR_22.md`, salvo las frases que la nota cita.

## 8. Límites

- Leí el modelo en las mismas notas que el autor. Un error de lectura compartido no se vería.
- Soy el mismo modelo de IA que el autor. Un sesgo compartido tampoco se vería.
- Lo atenúan cuatro cruces.
  - Mi núcleo coincide con la fuerza bruta literal en 248 903 pruebas, con $c=4$ a 10.
  - Mi núcleo coincide con una búsqueda lenta de servir literal. Son 41 220 disposiciones, con $c=11$ a 14.
  - Mis cuentas por umbral coinciden con Gale literal. Son 1 301 589 comparaciones, con 6 a 14 letras.
  - Mi núcleo repite dos datos publicados fuera de la nota. Uno: 235 088 cerradas y 144 fallas con $c=10$. Dos: 224 fallas con $c=11$.
- El cómputo es finito. Los enunciados generales descansan en las pruebas a mano y en las citas.
- Los datos de $c=14$ con letras genéricas son parciales.
- La revisión vale solo en el modelo de la nota. El modelo: orden por peso puro y pila de un lado.
- No afirmo nada sobre el caso general de la conjetura.
- Usé unos 58 minutos de procesador. Nunca corrieron más de 4 procesos míos.
- Corté dos corridas mal medidas. Costaron unos 5 minutos y no dieron resultado.

## 9. Programas y registros

Están en [revision_parejas_tipo_l](revision_parejas_tipo_l/). Las rutas dentro de los programas son relativas. Los registros están en la subcarpeta `reg`.

| archivo | qué hace |
|---|---|
| `nucleo.h` | Palabras, bloques y cuentas por umbral. Búsqueda de un paso y de dos pasos. Recorrido de disposiciones. |
| `literal.h` | Fuerza bruta literal: Gale, servir y transición. No usa la búsqueda del núcleo. |
| `prueba_nucleo.cpp` | Cruza el núcleo con la fuerza bruta literal. Modos `a`, `l9`, `l10` y `g`. |
| `tipo_l.cpp` | Programa principal. Modos `T`, `R`, `F` y `N`. Opciones `v`, `d` y `o`. El encabezado explica cada uno. |
| `inserta.cpp` | Inserta letras genéricas en las cerradas finales. Busca cerradas con continuación. |
| `tres_pasos.cpp` | Dato de tres pasos del §5. Con la letra `f`: enunciado de un solo paso del §7. |
| `ejemplos.cpp` | Ejemplos del §6, con el núcleo y con la fuerza bruta literal. |
| `obstruccion_literal.cpp` | Tres casos del hallazgo 1, por fuerza bruta literal. |
| `compila.sh` | Compila los seis programas. |
| `corre.sh` | Corre un programa y guarda su registro. |
| `corre_pruebas.sh` | Controles del núcleo, ejemplos y cruces de `inserta`. |
| `corre_datos_chicos.sh`, `corre_lote_a.sh`, `corre_lote_b.sh`, `corre_lote_c.sh` | Lotes chicos. Cada guion dice qué corre. |
| `corridas.sh` | Las corridas grandes, por bloque: `p2`, `p2bis`, `p3`, `nofinal`, `datos`, `c14` y `tres`. |

Compilá con `sh compila.sh`. No guardé binarios. No guardé los volcados de cerradas: `corre_pruebas.sh` y `corre_lote_b.sh` los rehacen.

| registros | contenido | segundos de procesador |
|---|---|---|
| `prueba_nucleo_*.log`, `ejemplos.log`, `obstruccion_literal.log` | Controles del núcleo, §3.7 y hallazgo 1. | 15 |
| `final_1par_c*_R.log` | §3.1. | 43 |
| `final_2par_c*_F*.log` | §3.2. La fila de $c=14$ está en cuatro partes. | 170 |
| `final_2par_c9_R.log` a `final_2par_c12_R_*.log` | Parte 2 bis. La fila de $c=12$ está en cuatro partes. | 116 |
| `final_2par_c13_R_9de64.log`, `final_2par_c14_R_77de256.log` | Muestras sin filtro del §3.2. | 48 |
| `final_3par_*.log` | §3.3. | 157 |
| `gen_*.log` | §3.4 y §3.5. | 356 |
| `nofinal_*.log` | §4, sin la reducción. La corrida de $c=11$ está en tres registros. | 61 |
| `final_1par_c*_T.log`, `final_2par_c*_T.log` | §4, fuera del régimen. | 31 |
| `obstruccion_c*.log` | Hallazgo 1. | 18 |
| `inserta_c11_g1.log`, `inserta_c11_g2.log`, `inserta_c12_g1.log` | §3.5, segundo camino. | 23 |
| `inserta_c13_g1.log`, `inserta_c12_g2_*.log`, `inserta_c11_g3_*.log` | §4, $c=14$. | 1815 |
| `muestra_c14_*.log` | §4, $c=14$ con las condiciones necesarias. | 54 |
| `tres_pasos_*.log`, `un_paso_forma_*.log` | §3.6 y §4. | 80 |

- Los registros suman 2985 segundos. Las corridas sin registro suman unos 495: dos cortadas, repeticiones y volcados.
- Al final repetí trece corridas chicas con las fuentes guardadas. Son los cuatro controles del núcleo, los ejemplos y ocho corridas de `tipo_l`. Las salidas son iguales a los registros.
- `inserta_c11_g3_21de64.log` es una muestra contenida en `inserta_c11_g3_5de16.log`.
- Agregué un renglón a la salida de `tipo_l` a mitad de la revisión. El renglón: «letra especial de afuera mas liviana que p». Los registros `final_2par_*_F`, `final_2par_c9_R` a `c12_R`, `final_3par_*` y `gen_*` son anteriores. No tienen ese renglón. Sus demás cifras no cambian: repetí la Parte 1 y ocho corridas más con la versión final.
