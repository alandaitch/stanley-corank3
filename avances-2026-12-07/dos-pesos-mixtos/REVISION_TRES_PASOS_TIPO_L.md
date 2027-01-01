Revisión hecha por otra instancia de IA (Claude). Ningún humano revisó este texto.

# Revisión de «Tipo L: tres pasos con dos parejas abajo»

*22 de diciembre de 2026. Revisor: otra instancia de IA, Claude Fable 5.2 (Anthropic), en una sesión aparte.*

Nota revisada: [Tipo L: tres pasos con dos parejas abajo](TRES_PASOS_TIPO_L.md), en la versión cuyo §10 dice «Pendiente».

Revisé la nota `TRES_PASOS_TIPO_L.md` de la carpeta `dos-pesos-mixtos`. No leí los controles del autor ni su registro. No leí los programas de otras carpetas `revision_*`. Escribí mis programas desde el texto de las notas. Leí `REVISION_PAREJAS_TIPO_L.md` como modelo de formato. Mis programas y mis registros están en [revision_tres_pasos_tipo_l](revision_tres_pasos_tipo_l/).

Durante la revisión llegó un pedido más: comprobar un ejemplo nuevo con $c=14$. Está en el §4.

El autor cambió la nota después de mi primera entrega. Los hallazgos describen la versión anterior. El §12 dice qué leí de la versión nueva.

## 1. Veredicto

No hallé errores en los enunciados probados. Toda cifra de la nota que repetí coincide con la mía. La pregunta abierta del §8 tiene respuesta negativa con $c=14$: ver el §4. Hallé un asunto de gravedad media y seis detalles menores.

| Enunciado | Veredicto | Base |
|---|---|---|
| Lema de salida (§2) | Probado, dadas las citas | Relectura. En mis corridas ninguna cerrada tiene salida. |
| Lema de orden (§2) | Probado | Relectura. |
| Cómputo K (§3), puntos 1 a 4 y dato de más | Repetido | Programa propio. Toda cifra coincide. |
| Lema de subida (§4) | Probado, dado el Lema H | Relectura. Releí también la prueba del Lema H. |
| Teorema M (§4) | Probado, dadas las citas y el Cómputo K | Relectura. Ataque directo: $c=11$ entero, $c=12$ en parte, muestras con $c=13$ y 14. |
| Uso del Lema P un nivel más abajo (§1) | Válido | §8 y hallazgo 6. |
| Lema X (§5) | Probado | Relectura. Fuerza bruta con destinos de 5 a 8 letras. |
| Corolario X (§5) | Probado | Relectura. Fuerza bruta con destinos de 5 a 8 letras. |
| Datos del §5: 98 instancias y 248 atrapadas | Repetidos | Toda cifra coincide. |
| «Con $c=12$» (§5) | Probado, dadas las citas y el cómputo | Cómputo repetido: 20 ventanas, 832 cerradas, 587 126 580 pares. |
| «Ventanas al azar» (§5) | No se puede repetir | Hallazgo 2. |
| Consecuencia 23 (§6) | Probado, dadas las citas | Relectura contra el cuadro del relevo. |
| Frases del §7 | Repetidas en parte | Las 52 y las 248. La frase de la letra especial libre: 1200 atrapadas. |
| Pregunta del §8, como está escrita | Respuesta negativa con $c=14$ | §4 y hallazgo 1. No es un enunciado de la nota. |
| Ejemplo de $c=14$ (pedido aparte) | Verificado | §4. Fuerza bruta literal entera. |

- «Probado, dadas las citas» significa: no hallé hueco. No volví a probar los resultados citados.
- Las citas son: el Teorema del esqueleto, el Teorema L2, el Complemento (c), las Consecuencias 21 y 22, el Lema P, el Lema H y el cuadro del relevo.
- Ningún enunciado quedó «con hueco». Ningún enunciado probado quedó «falso».
- El ejemplo del §4 no contradice ningún enunciado de la nota. Cambia el estado del caso abierto y cinco frases.

## 2. Qué rehice

**Verificado con mis programas.**

- El Cómputo K entero: las 88 instancias, los puntos 1 a 4 y el dato de más.
- Los datos del §5: las 98 instancias y las 248 atrapadas.
- Los tres ejemplos de la nota, con el núcleo y con la fuerza bruta literal.
- El Lema P con palabras abstractas: destinos de 5 a 9 letras enteros; de 10 letras, una muestra.
- El Lema X y el Corolario X: destinos de 5 a 8 letras, enteros.
- El Lema de salida, de frente: ninguna cerrada hallada tiene salida. Son 576 con $c=11$, 35 616 con $c=12$ y 48 128 en veinte ventanas de $c=14$.
- El Teorema M, de frente y sin usar su prueba: ver el §5.
- La prueba del Teorema M, paso por paso, en ventanas al azar con $c=11$ a 14: 3 895 211 cadenas armadas.
- El dato de $c=12$: 20 ventanas, 832 cerradas y 587 126 580 pares.
- El ejemplo agregado con $c=14$: §4.

**Leído a mano.** El Lema de salida, el Lema de orden, el Lema de subida, el Teorema M con sus tres casos, el Lema X, el Corolario X, la Consecuencia 23 y la prueba de «Con $c=12$». Releí además la prueba del Lema H y el enunciado y la prueba del Lema P. Detalle en el §7.

**No revisado.** Los programas y el registro del autor. Las pruebas de la octava nota y del Teorema del esqueleto. Los puntos del cuadro anteriores a la Consecuencia 22. El dato «Ventanas al azar». Detalle en el §9.

## 3. Hallazgos

1. **Media. §8 y §5: la pregunta del caso de la excepción tiene respuesta negativa con $c=14$.** El §8 dice: «¿$D$ tiene cadena? Con $c=12$, sí. Para todo $c$ no hay prueba.» El §5 dice: «No dice que el lema de tres pasos falle ahí.» Con $c=14$ hay una $D$ de la excepción con continuación y sin cadena. El ejemplo y su comprobación están en el §4.

   - No es un error de la nota: ningún enunciado suyo afirma lo contrario.
   - Sí cambia el plan del §8. El primer camino no puede probar «$D$ tiene cadena»: es falso.
   - En el ejemplo, ninguna continuación $C$ de $D$ tiene continuación $B$. Ninguna pila que llega a $W_{13}$ pasa por esa $D$.
   - En el cuadro, $D$ tiene una cadena $D\to C\to B$. La pregunta útil pide esa hipótesis.
   - El relevo ya lo dice en sus datos de revisores. Un lema de tres pasos así «tiene que pedir una cadena $D\to C\to B$».
   - La versión revisada no nombraba el contraejemplo. La versión nueva sí: ver el §12.
   - *Corrección.* Agregá el ejemplo a la nota. Cambiá cinco frases: la lista está al final del §4.

2. **Menor. §5, «Ventanas al azar (dato)».** La frase dice: «Con $c=11$ a 14 y dos semillas: 1444 casos en la excepción. De esos, 574 no tienen continuación y 870 tienen cadena. Ninguno tiene continuación y carece de cadena.»

   - No pude repetir la cifra: depende del generador del autor, y no leí su programa.
   - La frase no dice cuántos casos tiene cada $c$, ni cuántas ventanas tienen $b_2\le c-5$.
   - La muestra no vio el caso de $c=14$. En dos ventanas conté 768 y 1344 disposiciones sin parejas con continuación y sin cadena. Son el 0,06 % de las que tienen continuación.
   - Mi muestra dirigida tampoco lo vio con $D$ al azar. Fueron 133 814 casos de la excepción, en seis de esas ventanas.
   - *Corrección.* Decí la composición de la muestra. Agregá que una muestra así no ve casos de esa frecuencia.

3. **Menor. §2 y §4: (S3) no hace falta.** El §2 dice: «(S3) Ninguna pareja separa, y las dos tienen el mismo lado.» El §4 dice: «Acá no hace falta ninguna letra especial libre: valen (S1), (S2) o (S3).»

   - Repetí el Cómputo K sin (S3). No cambia ninguna cifra: 52 atrapadas en el punto 1, y ninguna en los puntos 2, 3 y 4.
   - Ninguna disposición de los puntos 1 a 4 depende solo de (S3).
   - Las otras cuatro salidas hacen falta: ver el §6.
   - (S3) es correcta: el Lema de salida la cubre. Solo sobra en el cómputo.
   - *Corrección.* Decí que el cómputo no usa (S3). En la frase del caso 2 escribí «valen (S1) o (S2)».

4. **Menor. §2: las cinco salidas no agotan el Teorema L2.** El §2 dice: «$C$ tiene una *salida* si cumple alguna de estas cinco condiciones.» La parte (a3) del Teorema L2 dice más: con $a_i>r'$, el lado de afuera admite una sola letra especial.

   - Llamo (S6) a esta condición: una pareja con $a_i>r'$ no separa, y dos letras especiales libres están de su lado de afuera.
   - Una $C$ con (S6) no es cerrada, por (a3). En mis corridas ninguna cerrada cumple (S6): 576, 35 616 y 48 128 cerradas con $c=11$, 12 y 14.
   - Con $c=12$, 168 disposiciones $D$ de la excepción tienen cadena y ninguna continuación con (S1) a (S5). Las 168 tienen una continuación con (S6).
   - Ejemplo. $W_{12}$: $\{0,1\},\{2,3\}$. $W_{11}$: $\{2,4\},\{5,6\}$. $W_{10}$: $\{2,7\},\{8,9\}$. $D=2\;8\;[0\,3]\;4\;1\;5\;6\;7$. Su continuación $C=0\;1\;3\;[8\,9]\;4\;5\;6\;[2\,7]$ tiene cadena y no cumple ninguna de las cinco. Cumple (S6): 0, 1 y 3 están afuera de $[8\,9]$.
   - (S6) tampoco alcanza en la excepción: ver el §6, punto 3.
   - El relevo resume (S4) como «(a3) rota». (S4) cubre solo el caso $a_i<r$.
   - *Corrección.* Agregá en el §2: «Las cinco condiciones no son todas las que da el Teorema L2.» La prueba del Teorema M no cambia.

5. **Menor. §5, Corolario X: los puntos 3 y 4 del Cómputo K salen a mano.** La nota dice: «Coincide con el Cómputo K, puntos 3 y 4: ahí ninguna letra de $D^*$ pesa más que $b_2$, y la excepción es exacta.»

   - Es más que una coincidencia. Fuera de la excepción, $D^*$ tiene continuación por el Lema P. En la excepción, $D^*$ es muerta por el Corolario X.
   - En esas instancias $b_2$ es la letra $k-1$ o la letra $k-2$. Entonces vale $y\ge g-1$.
   - «Muerta si y solo si está en la excepción» queda probado a mano en esas instancias.
   - El cómputo aporta ahí una sola cosa: ninguna es atrapada.
   - *Corrección.* Escribilo así en el §5 o en el §3.

6. **Menor. §1, Lema P: el alcance del control citado.** La nota dice: «La prueba del lema usa solo que $g$ es la letra más pesada. Acá lo usamos con la palabra $W_{c-2}$ y con $g=n'$.»

   - Es cierto. El enunciado original habla de un paso y de cualquier palabra de abajo. Cambiar de nivel es renombrar.
   - El control publicado del Lema P recorre solo pares de parejas compatibles, hasta $c=8$. La nota lo usa con palabras abstractas.
   - Mi cómputo recorre todo par de parejas, compatible o no. No hay violaciones con destinos de 5 a 9 letras. Con 10 letras corrí una muestra.
   - En el subconjunto compatible repito las cifras publicadas: 3 570 000, 1 785 000, 242 184, 176 510 y 65 674.
   - *Corrección.* Agregá una frase sobre el alcance del control citado.

7. **Menor. §10 y el relevo: la revisión figura antes de existir.** El relevo dice que la nota «tiene control, registro y revisión independiente». El §10 de la nota dice «Pendiente».

   - La frase del relevo se escribió antes de este informe.
   - *Corrección.* Completá el §10 con el resultado de esta revisión.

## 4. Ejemplo agregado durante la revisión

*El pedido.* Comprobar con un programa mío una afirmación nueva. No estaba en la versión revisada.

*La afirmación.* Con $c=14$ hay una $D$ en la excepción, con continuación y sin cadena.

- $W_{14}$: parejas $\{0,1\}$ y $\{2,3\}$. $W_{13}$: parejas $\{3,4\}$ y $\{5,6\}$. $W_{12}$: parejas $\{4,7\}$ y $\{8,9\}$. $W_{11}$: sin parejas.
- Entonces $p=3$, $h=4$, $r=5$, $r'=6$, $a_1=4$, $b_1=7$, $a_2=8$, $b_2=9$ y $n'=11$.
- $D=1\;10\;0\;2\;4\;5\;8\;9\;6\;3\;7$.

*Resultado.* La afirmación vale. Las tres comprobaciones pedidas dieron bien. El programa es [ejemplo14.cpp](revision_tres_pasos_tipo_l/ejemplo14.cpp). El registro es `reg/ejemplo14.log`. No leí el control del autor para este ejemplo.

**1. La ventana es de la nota.**

- Vale (K1): $0<1<2<3\le 10$.
- Es de tipo L: $3<4<5<6\le 11$, y la letra 12 es suelta en $W_{13}$.
- Vale (K2): cada pareja de $W_{13}$ tiene una letra más pesada que 3.
- $W_{12}$ tiene exactamente dos parejas. Tienen los pesos de (a): $7>6$, $4<5$, $9>6$ y $8>6$.
- Están separadas: $7<8$.
- La ventana está en mi lista de 8 379 855 ventanas de $c=14$. Tiene dos letras genéricas.
- $D$ es una permutación de 0 a 10. Está en la excepción: 8 y 9 quedan entre 4 y 7. Lo conté dos veces.

**2. $D$ tiene seis continuaciones y no otras.**

- El núcleo halla 6 continuaciones.
- La fuerza bruta literal recorre las 3 628 800 disposiciones de $W_{12}$. Halla 6.
- Una segunda fuerza bruta literal, sin poda, recorre las mismas 3 628 800. Halla 6.
- Las tres listas son iguales: $1\;[8\,9]\;0\;2\;3\;5\;X\;Y\;Z\;[4\,7]$, con $X\,Y\,Z$ las seis permutaciones de 6, 10 y 11.
- A mano comprobé una: $C=1\;[8\,9]\;0\;2\;3\;5\;6\;10\;11\;[4\,7]$. Los diez prefijos propios de $D$ tienen servidor.

**3. Ninguna de las seis tiene continuación $B$.**

- El núcleo no halla ninguna continuación en $W_{13}$, para cada una de las seis.
- La fuerza bruta literal sin poda recorre las 39 916 800 disposiciones de $W_{13}$, para cada una. Halla 0.
- *Control.* La misma fuerza bruta halla continuaciones cuando las hay. Con $C'=0\;1\;2\;3\;[4\,7]\;5\;6\;[8\,9]\;10\;11$ cuenta 2 697 984. El núcleo cuenta 2 697 984.
- Evalué toda disposición de $W_{12}$ en la ventana: hay 2352 cerradas. Las seis continuaciones de $D$ son cerradas.

Entonces $D$ tiene continuación y no tiene cadena.

**¿Contradice algún enunciado de la nota?** No.

- *Teorema M.* $D$ está en la excepción. El teorema no la cubre.
- *Lema X y Corolario X.* Coinciden con el ejemplo. El prefijo de $C$ anterior a $[8\,9]$ es $\{1\}$: $k=2$. La letra de $D$ del lugar 2 es 10, más pesada que 9. Las letras 4 y 7 quedan después.
- *«Con $c=12$».* Habla de otro $c$. Con $c=12$ repetí el cómputo entero: ninguna $D$ así.
- *Consecuencia 23.* Sus tres puntos valen en el ejemplo. Pero el ejemplo no es un cuadro: ver abajo.
- *«Ventanas al azar».* Es una muestra. El ejemplo no está en ella. Ver el hallazgo 2.
- *§8.* La pregunta «¿$D$ tiene cadena?» queda respondida: con $c=14$, no. La frase «Para todo $c$ no hay prueba» no es falsa, pero ya no describe el estado.

**Qué no dice el ejemplo.**

- No realiza el cuadro. En el cuadro, $D$ tiene una cadena $D\to C\to B$. Acá ninguna $C$ tiene continuación.
- No responde la Pregunta W. Las seis $C$ son cerradas y no tienen continuación.
- No es un contraejemplo a la existencia de pilas. En la misma ventana, 2 208 192 disposiciones sin parejas de la excepción tienen cadena.
- $D$ no queda excluida por abajo. Si las palabras anteriores no tienen parejas, $D$ es alcanzable. La razón, a mano: quitar la letra más pesada de una lista da una transición.

**Datos míos sobre el mismo fenómeno.** Nadie los revisó.

| Dato con $c=14$ | Cifra |
|---|---|
| Ventanas de tipo L con dos parejas en $W_{12}$ | 8 379 855 |
| Con los pesos de (a) | 56 844 |
| De esas, separadas | 2056 |
| De esas, con $b_2=9$: una letra de $D$ pesa más que $b_2$ | 20 |
| Cerradas en las 20 ventanas (toda disposición de $W_{12}$ evaluada) | 48 128 |
| Cerradas con continuación $B$ en las 20 ventanas | 0 |

| Toda $D$ sin parejas de la excepción | Ventana del ejemplo | Ventana $W_{13}$: $\{0,4\},\{5,6\}$; $W_{12}$: $\{0,7\},\{8,9\}$ |
|---|---|---|
| Disposiciones | 6 652 800 | 6 652 800 |
| Sin continuación | 4 443 264 | 5 402 880 |
| Con cadena | 2 208 192 | 1 249 152 |
| Con continuación y sin cadena | 1344 | 768 |
| De esas, con una cadena $D\to C\to B$ | 0 | 0 |

- En la ventana del ejemplo hay 1344 disposiciones sin parejas como la del pedido.
- Otro ejemplo, de la segunda ventana: $D=0\;5\;8\;9\;6\;7\;1\;2\;3\;4\;10$, con 96 continuaciones. Depende solo de mi núcleo: no lo repetí con la fuerza bruta literal.
- Una muestra halló otra $D$ de la segunda ventana, hacia atrás desde una cerrada: $D=10\;3\;4\;1\;2\;7\;5\;8\;9\;0\;6$.
- Esa muestra tomó $D$ al azar, con cero a tres parejas. Cubrió 6 de las 20 ventanas. Ninguna $D$ al azar tiene continuación y carece de cadena.
- Las otras 18 ventanas no tienen el recorrido de $D$. Las dos corridas pidieron 1,4 y 3,6 minutos de procesador.
- En las 20 ventanas ninguna cerrada tiene continuación. Entonces ahí toda $D$ con una cadena $D\to C\to B$ tiene cadena: esa $C$ no es cerrada.
- Es un dato parcial para la Pregunta W con $c=14$ y dos letras genéricas. Cubre 20 ventanas.
- *Por qué $c=14$.* En una ventana separada con los pesos de (a), $b_2\ge 9$. Con $c\le 13$ vale $b_2\ge n'-1$: ninguna letra de $D$ pesa más que $b_2$.
- Entonces, con $c\le 13$, toda $D$ sin parejas de la excepción es muerta: es el Corolario X.
- Con $c\le 13$, el Lema X dice más. Sea $D$ de la excepción, con continuación. Le falta el prefijo de tamaño $k-1$ o el de tamaño $k$. Un contraejemplo con $c=13$ necesita una pareja de $D$ en ese lugar.
- Con $c=14$ y $b_2=9$, la letra 10 puede abrir una continuación.
- Con $c=13$ corrí una muestra: 30 de las 278 ventanas separadas. Fueron 2 045 886 disposiciones de la excepción, con cero a tres parejas. Ninguna tiene continuación y carece de cadena. No es un recorrido entero.
- El paso con letras marcadas ya lo anunciaba. Una atrapada mía con dos letras especiales libres es $D^*=0\;4\;7\;8\;5\;6\;1\;2\;3\;9$. Al renombrar y agregar la tercera letra de la cima da la $D$ de 96 continuaciones.

**Frases para cambiar en la versión revisada.** La versión nueva ya las cambió: §12.

1. *Alcance.* «La nota prueba el lema de tres pasos en dos casos y deja uno abierto.» Escribí: en el tercer caso, «toda $D$ con continuación tiene cadena» es falso con $c=14$.
2. *Resumen, «Lo que queda».* Escribí la pregunta con la hipótesis $D\to C\to B$.
3. *§5.* «No dice que el lema de tres pasos falle ahí.» Agregá: el ejemplo de $c=14$ dice que falla sin esa hipótesis.
4. *§6.* «Con $c\ge 14$ falta el caso de la excepción.» Escribí: falta descartar una $D$ de la excepción con una cadena $D\to C\to B$.
5. *§8.* «¿$D$ tiene cadena? Con $c=12$, sí. Para todo $c$ no hay prueba.» Escribí: con $c=14$, no. Dejá como abierta la pregunta con $D\to C\to B$.

**El relevo y la octava nota.** Los dos cambiaron durante la revisión. Leí los cambios.

- El relevo dice: «Con $c=14$ hay una $D$ en la excepción, con continuación y sin cadena.» Coincide con mi comprobación.
- El relevo dice: «Sus seis continuaciones son cerradas y no tienen continuación.» Coincide.
- El relevo dice: «No realiza el cuadro: ahí la $C$ de la pila tiene continuación.» Coincide.
- El relevo dice: «Con $c=13$ no se sabe.» Coincide con mis datos: tengo solo una muestra.
- La octava nota dice: «el enunciado de un paso es falso con $c=14$». Coincide: las seis continuaciones son cerradas.
- La octava nota agrega que ese enunciado vale fuera de la excepción. Sale de la prueba del Teorema M: da una continuación con salida. No revisé esa frase a fondo.
- El relevo dice: «S es falso con $c=14$». Coincide, por la misma razón. Usa una cita: toda cerrada tiene la forma F.

## 5. Cifras: las mías contra las de la nota

**Cómputo K (§3) y datos del §5 y del §7.**

| Dato | Nota | Mío |
|---|---|---|
| Instancias sin letra de más | 88: 76 y 12 | 88: 76 y 12 |
| Punto 1: instancias y disposiciones | 76 y 1 001 040 | 76 y 1 001 040 |
| Punto 1: muertas | 0 | 0 |
| Punto 1: atrapadas | 52, en cuatro instancias | 52, en cuatro instancias |
| Las cuatro instancias | 8, 8, 20 y 16 | 8, 8, 20 y 16 |
| Punto 2: instancias y disposiciones | 8 y 23 040 | 8 y 23 040 |
| Punto 2: muertas y atrapadas | 0 y 0 | 0 y 0 |
| Punto 3: instancias y disposiciones | 12 y 192 960 | 12 y 192 960 |
| Punto 3: muertas; en la excepción | 35 760; las mismas | 35 760; las mismas |
| Punto 3: atrapadas | 0 | 0 |
| Punto 4: instancias y disposiciones | 12 y 1 703 520 | 12 y 1 703 520 |
| Punto 4: muertas; en la excepción | 181 776; las mismas | 181 776; las mismas |
| Punto 4: atrapadas | 0 | 0 |
| Dato de más: instancias y disposiciones | 208 y 26 029 440 | 208 y 26 029 440 |
| Dato de más: muertas y atrapadas | 0 y 0 | 0 y 0 |
| §5: instancias con $z$ de cualquier peso | 98 y 15 069 600 | 98 y 15 069 600 |
| §5: $z$ más liviana que $b_2$ | la excepción es exacta | exacta: 2 352 336 muertas de 13 537 440 |
| §5: $z$ más pesada que $b_2$ | 248 atrapadas, en dos instancias | 248: 48 y 200 |
| §7: $z$ más pesada que $b_2$ y una letra especial libre | «quedan atrapadas» | 1200, en 4 de 14 instancias |

- Las cuatro instancias del punto 1 son las de la nota: $p\,h\,r\,s=0\,1\,2\,3$, parejas $\{0,4\},\{1,5\}$ o $\{1,4\},\{0,5\}$, con $k=6$ y 7.
- Las dos instancias del §5: $k=9$, $p\,h\,r\,s=0\,1\,2\,3$, $\{0,4\}$ o $\{1,4\}$, $\{5,6\}$ y $z=7$.
- Con $z$ más pesada que $b_2$: 1 532 160 disposiciones. En la excepción hay 255 360: 192 408 muertas y 62 952 con continuación.
- La fuerza bruta literal repite 32 instancias: 22 del punto 1, las 8 del punto 2 y 2 del punto 4. Ninguna diferencia.

**Ejemplos.**

| Ejemplo | Nota | Mío |
|---|---|---|
| §3: $D^*=0\;1\;2\;3\;4$ | dos continuaciones, las dos en el régimen | las mismas dos; ninguna cumple (S1), (S2) ni (S3) |
| §5: $D^*=0\;2\;5\;6\;4\;3\;1\;7$ | en la excepción; cuatro continuaciones | en la excepción; las mismas cuatro; ninguna cumple (S1), (S2) ni (S3) |
| §5: $D=[0\,1]\;8\;5\;6\;2\;3\;4\;7$ | 576 continuaciones; las dos partidas, ninguna | 576; la citada está; las dos partidas, 0 |

Cada ejemplo salió igual con el núcleo y con la fuerza bruta literal.

**El dato de $c=12$ (§5).**

| Dato | Nota | Mío |
|---|---|---|
| Ventanas separadas con los pesos de (a) | 20 | 20 |
| Cerradas | 832 | 832 |
| Pares $(C,D)$ con $C$ cerrada y $D\to C$ | 587 126 580 | 587 126 580 |
| $D$ con continuación y sin cadena | ninguna | ninguna |

- Mi método cuenta lo mismo que la nota. Junta las cerradas en toda disposición de $W_{10}$, sin el filtro del régimen. Después recorre hacia atrás toda $D$ de toda palabra $W_9$.
- Corrí además otro recorrido en las 20 ventanas: toda $D$ de toda palabra $W_9$. Son 94 802 400 disposiciones. Sin continuación: 3 214 968, todas en la excepción. Con continuación y sin cadena: 0.
- En la excepción hay 26 913 600: 3 214 968 muertas y 23 698 632 con cadena.
- Fuera de la excepción hay 67 888 800. Todas tienen una continuación con (S1), (S2) o (S3).

**Cifras de otras notas que la nota usa.**

| Dato | Publicado | Mío |
|---|---|---|
| $c=11$: ventanas con los pesos de (a) | 80 | 80, ninguna separada |
| $c=11$: ventanas con cerradas; cerradas | 48; 576 | 48; 576 |
| $c=11$: pares $(C,D)$ | 118 284 264 | 118 284 264 |
| $c=12$: ventanas con los pesos de (a) | 1250 | 1250 |
| $c=12$: cerradas en casos finales | 10 528 | 10 528, en 318 ventanas |
| $c=12$: cerradas con una letra genérica | 25 088 | 25 088, en 472 ventanas |
| $c=13$: ventanas separadas | 278 | 278 |
| Lema P, $c=8$, pares compatibles | 3 570 000; 1 785 000; 242 184; 176 510; 65 674 | las mismas |
| Lema P, $c=8$, $B$ sin parejas en la excepción | 61 296, con continuación 1108 | 61 296 y 1108 |

**El Teorema M de frente: qué corrió entero y qué fue muestra.**

| $c$ | Qué recorrí | Entero o muestra | Resultado |
|---|---|---|---|
| 9 y 10 | Las 420 y las 7770 ventanas; toda disposición de $W_{c-2}$ | Entero | Ninguna cerrada |
| 11 | Las 71 442 ventanas; toda disposición de $W_9$ | Entero | 576 cerradas, en 48 ventanas con los pesos de (a) |
| 11 | Toda $D$ en las 48 ventanas: 18 506 880 | Entero | Toda $D$ tiene cadena |
| 11 | Lema P abstracto, destino de 9 letras: 145 741 680 casos | Entero | Ninguna violación |
| 12 | Cerradas de las 1250 ventanas con los pesos de (a) | Entero | 35 616 cerradas; ninguna con salida |
| 12 | Toda $D$ en las 20 ventanas separadas: 94 802 400 | Entero | Ninguna violación |
| 12 | Toda $D$ en 77 de las 1230 ventanas no separadas: 364 989 240 | Muestra | Toda $D$ tiene cadena |
| 12 | Cerradas en 2221 de las 444 150 ventanas | Muestra | Ninguna cerrada sin los pesos de (a) |
| 12 | Lema P abstracto, destino de 10 letras: 53 de 630 pares, 251 226 360 casos | Muestra | Ninguna violación |
| 13 | 40 ventanas al azar con los pesos de (a): 17 264 000 $D$ | Muestra | Ninguna violación |
| 13 | 30 de las 278 ventanas separadas: 11 356 000 $D$ | Muestra | Ninguna violación |
| 14 | 12 ventanas al azar con los pesos de (a): 7 856 000 $D$ | Muestra | Ninguna violación |
| 14 | 6 de las 20 ventanas con $b_2=9$: 3 956 000 $D$ | Muestra | Ninguna violación; una $D$ de la excepción sin cadena |

- «Violación» es una $D$ del ámbito del teorema sin cadena. El ámbito: parejas no separadas, o separadas con $D$ fuera de la excepción.
- Con $c=11$ el recorrido es entero en este sentido. En las ventanas con cerradas, toda $D$ se clasifica. En las ventanas sin cerradas, «cadena» equivale a «continuación»: es el Lema P de 9 letras.
- Con $c=12$ no hay recorrido entero. Faltan 1153 ventanas no separadas con los pesos de (a).
- Las muestras incluyen ventanas con letras genéricas y $D$ con parejas.
- Las $D$ de cada muestra son de dos tipos: al azar, con cero a tres parejas, y hacia atrás desde una cerrada.
- En toda ventana recorrida junté las cerradas por búsqueda. Ninguna cerrada tiene salida.
- Con $c=11$, 1920 disposiciones $D$ no tienen continuación con (S1), (S2) ni (S3). Tienen una con (S4) o (S5).

**La prueba del Teorema M, paso por paso.** El programa `subida.cpp` arma $D'$, $M$, $D^*$ y $C^*$ como dice la prueba. Sube $C^*$ con el Lema H. Comprueba $D\to C^+$ con el núcleo y con la definición literal. Comprueba que $C^+$ tiene salida y que tiene cadena.

| $c$ | Ventanas | Casos | En la excepción | Cadenas armadas | Fallos |
|---|---|---|---|---|---|
| 11 | las 80 | 160 000 | 0 | 160 000 | 0 |
| 12 | 400 | 800 000 | 3486 | 796 514 | 0 |
| 13 | 400 | 800 000 | 4508 | 795 492 | 0 |
| 14 | 300 | 600 000 | 5103 | 594 897 | 0 |
| 12 | las 20 separadas | 400 000 | 116 756 | 283 244 | 0 |
| 13 | las 278 separadas | 834 000 | 231 455 | 602 545 | 0 |
| 14 | 300 de las 2056 separadas | 900 000 | 237 481 | 662 519 | 0 |

- El caso 1 pidió la letra $\sigma$ 9127 veces. Siempre fue en una de las cuatro instancias.
- Bordes visitados en las tres corridas separadas: $z$ en un bloque con $a_1$ o $b_1$, 144 933 veces; $a_1$ y $b_1$ en el mismo bloque, 69 065 veces.
- En esas corridas, $z$ fue $a_2$ o $b_2$ en 1 468 440 casos. En los otros 79 868, $z$ quedó estrictamente entre $a_2$ y $b_2$.
- La letra $n'$ estuvo en la pareja pesada en 3 502 526 de las cadenas armadas.
- $D$ tuvo parejas en 2 938 076 de las cadenas armadas.

## 6. Qué intenté romper

1. **Quitar una de las cinco salidas.** Repetí el Cómputo K sin cada salida. La tabla cuenta las atrapadas.

   | Sin | Punto 1 (76 instancias) | Punto 3 (12 instancias) | Punto 2 (8 instancias) | Punto 4 (12 instancias) |
   |---|---|---|---|---|
   | (S1) | 15 548 | 4176 | 0 | 14 016 |
   | (S2) | 1112 | 372 | 0 | 1256 |
   | (S3) | 52, las mismas | 0 | 0 | 0 |
   | (S4) | no se usa | no se usa | 140 | no se usa |
   | (S5) | no se usa | no se usa | 248 | no se usa |
   | (S4) y (S5) | no se usa | no se usa | 532 | no se usa |

   - (S1), (S2), (S4) y (S5) hacen falta. (S3) no: hallazgo 3.
   - *Ejemplo sin (S1).* $k=7$, $p\,h\,r\,s=0\,1\,2\,3$, parejas $\{0,4\}$ y $\{5,6\}$, $D^*=4\;0\;1\;2\;3\;5$. Queda atrapada.
   - *Ejemplo sin (S2).* La misma instancia, $D^*=1\;5\;0\;2\;3\;4$.
   - *Ejemplo sin (S4).* $k=7$, $\sigma=0$, $p\,h\,r\,s=1\,2\,3\,4$, parejas $\{1,5\}$ y $\{2,6\}$, $D^*=0\;1\;2\;3\;4\;5$.
   - *Ejemplo sin (S5).* La misma instancia, $D^*=1\;0\;2\;3\;4\;5$.

2. **El caso 1 sin la letra $\sigma$.** La prueba cae: quedan las 52 atrapadas. El teorema no cae.

   - En ventanas reales la letra hace falta. Con $c=11$ son 1920 disposiciones $D$. En mi muestra de $c=12$ son 98 648.
   - *Ejemplo con $c=12$.* $W_{12}$: $\{0,1\},\{2,3\}$. $W_{11}$: $\{0,4\},\{5,6\}$. $W_{10}$: $\{0,7\},\{4,8\}$. $D=0\;1\;2\;\cdots\;8$. Ninguna continuación cumple (S1), (S2) ni (S3). Alguna cumple (S4) o (S5).
   - La prueba paso a paso pidió $\sigma$ solo en las cuatro instancias: $a_1$ y $a_2$ son $p$ y $h$.

3. **El caso 2 con $z$ más pesada que $b_2$.** Es falso como teorema. Tres niveles.

   - *Un paso.* La recíproca del Corolario X es falsa. Destino de 8 letras con $\{0,1\}$ y $\{2,3\}$. $D=0\;2\;3\;1\;4\;5\;6$ está en la excepción. Las letras 4, 5 y 6 pesan más que $y$ y están fuera del tramo. $D$ no tiene continuación. Con 8 letras hay 4992 disposiciones así, y 3884 son muertas.
   - *Letras marcadas, una letra especial libre.* 14 instancias y 37 739 520 disposiciones. Quedan 1200 atrapadas.
   - *Letras marcadas, dos letras especiales libres.* Las dos bases del §5: 6 instancias y 21 772 800 disposiciones. Quedan 7680 atrapadas. Con la salida (S6) además, quedan 6192.
   - *Ventanas reales.* El ejemplo del §4: $z=10$ pesa más que $b_2=9$ y está fuera del tramo. $D$ tiene continuación y no tiene cadena.
   - En las dos ventanas de $c=14$ recorridas, (S6) tampoco alcanza. Hay disposiciones con cadena y sin continuación con (S1) a (S6): 1056 en la ventana del ejemplo y 1248 en la otra.

4. **El Lema X sin la hipótesis de los dos prefijos.** Es falso. Con destinos de 8 letras miré los pares $(D,C)$ sin alguno de los dos prefijos. En 19 557 958 de 20 921 562, el bloque del lugar $k$ no tiene una letra más pesada que $y$. El ejemplo de la nota con la pareja $[0\,1]$ es de este tipo, con un destino de 10 letras.

5. **La Consecuencia 23 contra el cuadro del relevo.** No hallé contradicción.

   - Los puntos 1 y 2 son los dos últimos renglones del cuadro. El punto 3 no está en el cuadro.
   - El cuadro da $b_1,b_2>r'$. Los pesos de (a) enteros salen del Teorema L2, porque $C$ es cerrada. El Teorema M no los pide.
   - «$D$ no tiene cadena» usa que una pila es una cadena de transiciones. Cambiar el final de la pila da otra pila.
   - En el cuadro, $D\to C\to B$. El §8 de la nota olvida esa hipótesis: hallazgo 1.
   - En mis datos ninguna cerrada con dos parejas tiene continuación: 576, 35 616 y 48 128 cerradas con $c=11$, 12 y 14. El cuadro pide una.

6. **La salida (S6).** Busqué una cerrada con (S6). No hay ninguna en mis corridas. Ver el hallazgo 4.

## 7. Qué leí a mano

- **Definiciones.** «Servir» y «transición» de las notas coinciden con las del pedido. El prefijo vacío y el total se sirven solos. Un prefijo propio solo admite servidores propios.
- **Lema H, bordes.** Releí los cuatro casos de su prueba. Con $Q$ vacío sirve $Q'$ vacío, por (i). Con $Q$ total sirve $Q'$ total, por (ii). La nota elige esos dos. Hay otros servidores posibles; no hacen falta.
- **Lema de salida.** Es el contrarrecíproco de cuatro citas. (S1): Teorema del esqueleto. (S2): parte (a2) del Teorema L2. (S3): lados opuestos. (S4): parte (a3) con $a_i<r$. (S5): Complemento (c). Con los pesos de (a), $r$ y $r'$ son sueltas. Cierra.
- **Lema de orden.** Cada condición habla del orden de los bloques de siete letras o parejas. En el régimen, «la más lejana a $p$» depende solo de ese orden. Cierra.
- **Lema de subida.** $Q$ es un prefijo de la lista actual. $Q'$ existe por la transición, o es vacío o total. La letra $z$ pesa menos que $n'$ y es suelta arriba. Todo prefijo de $D$ es prefijo de $D'$. Cierra.
- **Teorema M, sin los pesos de (a).** El Lema P da $C$: las hipótesis del teorema son las del lema. La Consecuencia 21, punto 3, da la cadena de $C$. Cierra.
- **Teorema M, caso 1.** Con los pesos de (a), $r'<b_1<b_2\le n'$: las cuatro letras $p$, $h$, $r$, $r'$ están en $M$. El renombre da una instancia del §3, con $6\le k\le 9$. En las cuatro instancias la única marca menor que $h$ es $p$. La cima da tres letras libres o más. Cierra, dado el Cómputo K.
- **$p$ o $h$ dentro de una pareja.** Los pesos de (a) lo permiten. Quedan tres letras de $\{p,h,r,r'\}$ fuera de la pareja: el lado está definido. Las cuatro instancias con atrapadas son de este tipo.
- **$n'$ dentro de la pareja pesada.** Es $b_2=n'$. La instancia lo cubre: «la letra $k-1$ es $b_2$ o es suelta».
- **Teorema M, caso 2.** Las demás marcas pesan menos que $a_2$: $r'<b_1<a_2$. Entonces $z$ es $a_2$, es $b_2$ o no es una marca.
- **$z$ igual a $a_2$ o a $b_2$.** No hay letra de más: es el punto 3.
- **$z$ en un bloque de $D$ junto a $a_1$ o $b_1$.** Su bloque no está estrictamente entre los dos. En $D'$ se pone $z$ del lado opuesto a la otra letra. Queda fuera del tramo.
- **$a_1$ y $b_1$ en el mismo bloque de $D$.** Nada está estrictamente entre ellas. $D$ está fuera de la excepción, porque $a_2$ es una letra de $D$. Cualquier $z$ sirve.
- **Lema X.** Rehice las cuentas de $L_t$. Con $k-1=0$, $P$ y $V$ son vacíos y vale la igualdad. Con $k=g$, $V$ tiene todo salvo $x$ e $y$, y $P$ tiene todo salvo $d$. En los dos casos $d\ge x$, y $V$ y $P$ tienen las mismas letras menores que $x$. La excepción da la contradicción con $d\le y$. Cierra.
- **Lema X con $y=g$.** La conclusión es imposible. Entonces a $D$ le falta uno de los dos prefijos.
- **Corolario X.** Una $D$ sin parejas tiene todos los prefijos. Cierra.
- **Consecuencia 23.** Ver el §6, punto 5. Cierra, dadas las citas.
- **«Con $c=12$».** En una ventana separada con los pesos de (a), $y<h<r<r'<b_1<a_2<b_2$. Entonces $b_2\ge 9$. Con $c=12$, $b_2\le n'=9$: todo queda fijado salvo $p$ y $a_1$. Son 4 por 5: veinte ventanas. Con $c=11$, $n'=8$: no hay ninguna separada.
- **Conteos a mano.** Las 12 instancias separadas. Las cifras 192 960, 1 703 520, 23 040, 98, 15 069 600 y 1 532 160. Coinciden.
- **El ejemplo de $c=14$.** Comprobé a mano una de las seis transiciones $D\to C$: §4.

## 8. Citas

| Cita | ¿Existe? | ¿Dice lo citado? |
|---|---|---|
| Lema P, [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md), §7 | Sí | Sí. Habla de $W_{c-1}$ y $W_c$. La nota lo renombra. Ver el hallazgo 6. |
| Lema H, [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §2 | Sí | Sí. Incluye «pueden ser vacíos o totales» y «pueden tener parejas». |
| Definiciones, [El criterio del esqueleto](CRITERIO_DEL_ESQUELETO.md), §1 y §2 | Sí | Sí. |
| Definiciones, [Las parejas del tipo L](PAREJAS_TIPO_L.md), §1 | Sí | Sí: régimen, separa, lado, lado de afuera, forma (a), pesos y condición (c). |
| Teorema del esqueleto | Sí | Sí: una cerrada está en el régimen. |
| Teorema L2 y Complemento (c) | Sí | Sí. |
| Consecuencia 21, punto 3 | Sí | Sí: dos parejas, y una sin los pesos de (a). Vale para todo $c$. |
| Consecuencia 22 | Sí | Sí. |
| El cuadro, [relevo](CONTINUAR_22.md) | Sí | Sí. Sus dos últimos renglones ya citan la Consecuencia 23. |
| «La octava nota da $c\ge 14$ en el cuadro» | Sí | Sí: es el «Alcance con $c\le 13$». Es asistido por cómputo. |
| «Pregunta W. Vale con $c\le 13$, por cómputo» | Sí | Sí, en la octava nota y en el relevo. |
| Programa de la octava nota, letra `p` | No lo leí | No lo comprobé. Repetí su resultado con mi programa. |

**El Lema P con palabras abstractas, un nivel más abajo.** Se puede usar como hace la nota.

- El enunciado habla de un solo paso. Pide una palabra de arriba con exactamente dos parejas.
- No pide nada de la palabra de abajo. No pide compatibilidad.
- Su prueba arma la continuación desde la lista de abajo. Usa solo que $g$ es la letra más pesada.
- Cambiar $W_{c-1}\to W_c$ por $W_{c-3}\to W_{c-2}$ es renombrar las letras.
- Mi cómputo lo confirma con todo par de parejas y toda disposición de abajo. Destinos de 5 a 9 letras: enteros. Destino de 10 letras: 53 de 630 pares.

## 9. Qué no revisé

- Los programas del autor y su registro. No los leí.
- El control nuevo del autor para el ejemplo de $c=14$. No lo leí.
- Los otros cinco ejemplos de $c=14$ de la versión nueva. No los comprobé.
- La prueba del Teorema del esqueleto, la de los Teoremas L1 y L2 y la del Complemento (c).
- Las consecuencias 9, 11, 12, 13 y 15, que arman el cuadro.
- El dato «Ventanas al azar» del §5. No se puede repetir sin el programa del autor.
- La frase del §7 «Quitar una letra genérica de $D$». No la probé.
- La frase «Con $c=13$ el recorrido pide horas de procesador». No lo medí.
- El recorrido entero de las 1230 ventanas no separadas de $c=12$. Corrí 77.
- El recorrido entero de las ventanas separadas de $c=13$. Corrí una muestra de 30.
- El recorrido de $D$ en 18 de las 20 ventanas de $c=14$ con $b_2=9$.
- Las $D$ con parejas en esas ventanas, salvo una muestra.
- Las ventanas separadas de $c=14$ con $b_2\ge 10$, salvo la prueba paso a paso.
- La Pregunta W con $c=13$. Mis datos de cerradas con continuación son de $c=11$, 12 y 14.
- Los textos nuevos del relevo, salvo las frases sobre el ejemplo. No revisé sus «Ideas para W».
- El caso general de la conjetura de Stanley. Este informe no dice nada sobre él.

## 10. Límites

- Usé unos 43 minutos de procesador. Nunca corrí más de cuatro procesos a la vez.
- Los registros con renglón de tiempo suman 34,6 minutos. El resto son pruebas y corridas repetidas.
- Cada cómputo grande depende de mi núcleo: una búsqueda con máscaras de bits.
- Crucé el núcleo con una fuerza bruta literal. Destinos de 3 a 6 letras: 36 048 casos enteros. Destinos de 7, 8 y 9 letras: muestras. Ninguna diferencia.
- Crucé «tiene cadena» con la fuerza bruta literal solo con $c=9$. Fueron 12 ventanas, con $W_7$ sin parejas, con una y con dos. Son 23 520 disposiciones y 3360 cerradas. Ninguna diferencia.
- Con $c=14$ crucé las seis continuaciones del ejemplo y un control. Las otras cuentas de $c=14$ dependen del núcleo.
- Mis cifras coinciden con las de la nota. Dos programas de autores distintos dan lo mismo. No es una prueba formal.
- Las muestras no prueban nada. Dicen que no hallé violaciones.
- Los datos del §4 y la salida (S6) son míos. Nadie los revisó.
- La app se cerró una vez durante el trabajo. Los registros ya escritos quedaron enteros. Recompilé los programas para las corridas finales.

## 11. Programas y registros

Carpeta [revision_tres_pasos_tipo_l](revision_tres_pasos_tipo_l/). No tiene binarios. Compilá con `sh compila.sh DIR`, donde `DIR` es un directorio fuera del repositorio. Usa `c++ -O2 -std=c++17`.

| Archivo | Qué hace |
|---|---|
| `nucleo.h` | Gale, servir, transición, búsqueda de continuaciones, recorridos, salidas y excepción. |
| `literal.h` | Fuerza bruta literal. No usa el núcleo. |
| `cruce.cpp` | Cruza el núcleo con la fuerza bruta literal. |
| `marcas.cpp` | El Cómputo K, los datos del §5 y las variantes. |
| `un_paso.cpp` | Lema P abstracto, Lema X, Corolario X y los ejemplos. |
| `ventana.h` y `ventanas.cpp` | Ventanas reales: cerradas por búsqueda y clase de cada $D$. |
| `subida.cpp` | La prueba del Teorema M, paso por paso. |
| `ejemplo14.cpp` | El ejemplo del §4. |
| `compila.sh` | Compila los seis programas. |
| `corre.sh` | Corre un programa y agrega el tiempo al registro. |
| `corre_marcas.sh` y `corre_quita_ejemplos.sh` | Corren el Cómputo K, sus variantes y los ejemplos del §6. |

| Registro en `reg/` | Orden | Qué da |
|---|---|---|
| `cruce_a6`, `cruce_r7`, `cruce_r8`, `cruce_r9` | `cruce a 6`; `cruce r 7 20000 12`; `cruce r 8 4000 13`; `cruce r 9 600 14` | Núcleo contra literal |
| `marcas_1`, `marcas_2`, `marcas_2a`, `marcas_3`, `marcas_4` | `marcas 1`, `2`, `2a`, `3`, `4` | Puntos 1 y 3; punto 2; dato de más; punto 4; §5 |
| `marcas_5`, `marcas_6` | `marcas 5`; `marcas 6` | $z$ pesada con una y con dos letras libres |
| `marcas_1_v`, `marcas_2_v`, `marcas_3_v` | `marcas N v` | Dependencia de una sola salida |
| `marcas_1_lit7`, `marcas_2_lit8`, `marcas_3_lit8` | `marcas N lit M` | Cruce literal del Cómputo K |
| `marcas_quita_salidas`, `marcas_quita_salidas_ejemplos` | `corre_marcas.sh`; `corre_quita_ejemplos.sh` | §6, punto 1 |
| `lema_p_n5` a `lema_p_n9`, `lema_p_n10_5de12` | `un_paso P n`; `un_paso P 10 12 5` | Lema P abstracto |
| `lema_x_n5` a `lema_x_n8` | `un_paso X n` | Lema X y Corolario X |
| `ejemplos` | `un_paso E` | Los tres ejemplos y la recíproca |
| `ventanas_T9`, `ventanas_T10`, `ventanas_T11_0de4` a `3de4` | `ventanas T c`; `ventanas T 11 4 r` | $c=9$, 10 y 11 enteros |
| `ventanas_Q11`, `ventanas_Q12`, `ventanas_Q14_sepz` | `ventanas Q 11`; `Q 12`; `Q 14 sepz` | Cerradas, salidas y cerradas con continuación |
| `ventanas_K12_7de200` | `ventanas K 12 200 7` | Muestra de toda ventana de $c=12$ |
| `ventanas_A12_sep_0de4` a `3de4` | `ventanas A 12 sep 4 r pares` | El dato de $c=12$ |
| `ventanas_S12` | `ventanas S 12` | $c=12$, las $D$ de la excepción y (S6) |
| `ventanas_A12_nosep_3de32`, `19de32` | `ventanas A 12 nosep 32 r` | Muestra no separada de $c=12$ |
| `ventanas_M13_s21`, `ventanas_M13_sep_s23` | `ventanas M 13 40 200000 2000 21 todas`; `M 13 30 150000 1000 23 sep` | Muestras de $c=13$ |
| `ventanas_M14_s22`, `ventanas_M14_sepz_s24` | `ventanas M 14 12 200000 1000 22 todas`; `M 14 6 150000 200 24 sepz` | Muestras de $c=14$ |
| `ventanas_S14_z_sp_0de20`, `19de20` | `ventanas S 14 20 r z sp` | $c=14$: toda $D$ sin parejas de la excepción, dos ventanas |
| `ventanas_L` | `ventanas L 1 0` | Cruce literal de «tiene cadena» con $c=9$ |
| `subida_c11` a `subida_c14`, `subida_c12_sep` a `subida_c14_sep` | `subida c ventanas casos semilla [sep]` | La prueba paso a paso |
| `ejemplo14` | `ejemplo14` | §4 |

- Algunos registros salieron de versiones anteriores de `ventanas.cpp`: `T11`, `K12`, `A12`, `M13_s21` y `M14_s22`. La versión final agrega renglones al final: ejemplos, (S6), cerradas con continuación. No cambia las cuentas.
- Repetí con los binarios finales seis registros viejos: `marcas_1`, `marcas_2`, `marcas_3`, `marcas_1_v`, `cruce_a6` y `ventanas_L`. Salieron idénticos.
- Los registros `marcas_1` a `marcas_4` y sus variantes no tienen renglón de tiempo.
- El renglón `real` de algunos registros incluye pausas del equipo. El tiempo de procesador es el renglón `user`.
- El registro `ventanas_S14_z_sp_0de20` salió de una corrida de medida. Sus tres renglones de tiempo los copié a mano.
- Ningún archivo tiene rutas de la máquina ni nombres de usuario.

## 12. La versión nueva de la nota

El autor cambió la nota después de mi primera entrega. Usó la primera versión de este informe. Leí la versión con hora de archivo 20:27, del 22 de diciembre.

**Lo que leí.** El alcance, el resumen y los §1 a §8 y §10. El §3 y las pruebas del §4 no cambiaron.

- Las cinco frases del §4 de este informe están cambiadas.
- Las correcciones de los hallazgos 2 a 7 están aplicadas.
- El §8 nuevo pide la hipótesis $D\to C\to B$. Coincide con el hallazgo 1.

**Frases que citan mis datos.** Son fieles a mis registros.

- 1344 disposiciones sin parejas en la ventana del ejemplo y 768 en otra.
- El 0,06 % de las $D$ sin parejas con continuación, en dos ventanas.
- 1200 atrapadas con una letra especial libre y 7680 con dos.
- 48 128 cerradas en las 20 ventanas con $b_2=9$, ninguna con continuación.
- 3 895 211 cadenas armadas, sin fallos.
- (S3): el Cómputo K no cambia sin ella.
- El Lema P con todo par de parejas.

**Una cifra para corregir.** El §10 nuevo dice «unos 42 minutos de procesador». La cifra final es 43. Hubo corridas después de la primera entrega.

**Lo que no revisé de la versión nueva.**

- Los otros cinco ejemplos de $c=14$: las $D$ con 24, 48, 4, 24 y 72 continuaciones.
- El control `control_tres_pasos_excepcion.cpp`. No lo leí.
- Los datos nuevos de «Ventanas al azar»: 20 000 casos por semilla, y 211 casos con $c=15$ a 17.
- La frase «De dónde sale» del §5.
- La muestra nueva del relevo para la Pregunta W.

**El dato nuevo del §8 sobre el paso $C\to B$.** Lo leí a mano.

- Es el Lema X con $\{u,v\}=\{p,h\}$ y $\{x,y\}=\{r,r'\}$.
- $W_{c-1}$ tiene exactamente dos parejas, y están separadas: $p<h<r<r'$.
- La hipótesis es que $C$ esté en la excepción de ese paso. La nota la escribe.
- La conclusión sale del lema: $d>r'$, y $p$ y $h$ quedan del mismo lado de $d$.
- Cierra.
