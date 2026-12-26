# Revisión de «La cima en tres ternas con tres parejas en el medio»

*24 de diciembre de 2026. Claude Opus 5.5 (Anthropic), revisor independiente, a pedido de Alan Daitch. Ningún humano revisó este texto.*

Nota revisada: [TRES_TERNAS_TRES_EN_EL_MEDIO.md](TRES_TERNAS_TRES_EN_EL_MEDIO.md). Escribí mi programa desde las definiciones de las notas citadas. Abrí el registro del autor al final. Fue después de mi cómputo y de mi juicio.

## 1. Veredicto

- No hallé errores graves. No hallé contraejemplos.
- Las pruebas a mano cierran. Son el Hecho del corte y la Proposición J₃. También la reducción del Lema K₃(b) y la Consecuencia K₃.
- Rehíce por cómputo todo lo pedido. Toda cifra de la nota coincide con mi programa y con el registro.
- Hay dos hallazgos medios y cuatro menores. Los medios son antecedentes sin citar.
- Una frase del §5 dice más de lo que la nota prueba (H5).
- La nota puede entrar al repositorio con esas correcciones.

La nota no prueba la conjetura de Stanley. No descarta la cima en tres ternas.

## 2. Hallazgos

**H1 (medio). El Hecho del corte ya está publicado.**

- *Lugar.* §1, «Aviso de homónimos»; §2.1, «Antecedente»; §6.
- *Qué pasa.* El aviso cuenta el Hecho del corte entre los nombres de la nota.
- El antecedente sugiere un hecho nuevo: «Este hecho parte una pareja de $W_{c-1}$».
- [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md), §2, tiene el Hecho 1. Parte una pareja de una $B$ de $W_{c-1}$.
- Su prueba es la misma: todo prefijo de $B$ es un prefijo de $B'$.
- Esa nota, §7, límite (f), dice que partir una pareja de $B$ conserva $C\to B$.
- Ese es el enunciado del Hecho del corte. La [revisión de esa nota](REVISION_DOS_PAREJAS_EN_EL_MEDIO.md), §6.3, lo repite.
- [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md), §5, tiene el Lema C. Usa el mismo argumento en la última disposición.
- *Corrección.* Citar el Hecho 1 y el límite (f) de Dos parejas en el medio. Citar el Lema C de Once puntos.
- Decir que solo el nombre es nuevo. Ajustar el aviso de homónimos.

**H2 (medio). Otros antecedentes sin citar.**

- *Lugar.* §2.2, «Antecedentes»; §3.3; §3.6.
- *Primero.* Es la [revisión de Dos parejas en el medio](REVISION_DOS_PAREJAS_EN_EL_MEDIO.md), §4.9. Da la ventana reducida de la Proposición J₃.
- Es $W_6=\{0,1\}\{2,4\}\{3,5\}$ y $W_7=\{0,4\}\{1,5\}\{2,3\}$, con $W_5$ sin parejas.
- Da ahí la falla $C=2\,0\,1\,3\,4$. Su única continuación es $[2\,4]\,[0\,1]\,[3\,5]$, y está muerta.
- Mi programa lo confirma (parte D).
- *Segundo.* La misma revisión da 376 fallas compatibles con tres parejas en el medio y $c=7$.
- La vigésima nota, §2, «Antecedente», repite la cifra.
- Su [revisión](REVISION_TRES_TERNAS_DOS_EN_EL_MEDIO.md), H3, la parte en 316 sin parejas en $W_5$ y 60 con una.
- Son las dos filas de $c=7$ del §3.6. El §3.6 no las cita.
- *Tercero.* Dos parejas en el medio, §9, da un dato de su revisor. Trata dos parejas en $W_c$.
- Ahí, partir una pareja de $W_{c-1}$ en una falla da siempre cadena. Vale hasta $c=9$.
- La revisión de esa nota, §4.11, da los casos: 48, 432 y 3456.
- El §3.3 es el análogo con tres parejas en $W_c$. Ahí el dato cambia.
- Con $c=7$, 244 de las 316 fallas siguen falla tras un corte.
- *Corrección.* Citar los tres antecedentes. Decir qué es nuevo en cada caso.
- Lo nuevo es la familia de J₃ y los cortes con tres parejas. También son nuevas las filas de $c=8$ del §3.6.

**H3 (menor). La Paridad mezcla dos estados.**

- *Lugar.* §1, «Paridad»; §6, fila de la Paridad.
- *Qué pasa.* La nota da a toda la Paridad el estado «dato de listas».
- [Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md), §5, punto 3, tiene dos partes.
- La primera dice que no hay primer prefijo malo de 8 ni de 10 puntos. Da $c=7$ y $c=9$.
- Sale de la Proposición C10, asistida por cómputo. Su revisor rehízo el cómputo con un programa propio.
- La segunda mira los 1674 sistemas malos mínimos de 9 puntos. Cada uno tiene cuatro ternas por el punto 8. Da $c=8$.
- Es un dato de listas. Su revisor no repitió las listas.
- «Este tipo pide $c\ge10$» usa las dos partes. La más débil es la de $c=8$.
- *Corrección.* Dar los dos estados por separado, en el §1 y en el §6.

**H4 (menor). «Al menos una genérica» es inexacto.**

- *Lugar.* §2.3, «Alcance» de la Consecuencia K₃.
- *Qué pasa.* Con $c\ge10$ hay al menos ocho letras $z\le c-3$. Con $|L|\le7$, alguna queda fuera de $L$.
- Esa letra es suelta en $W_{c-1}$ y en $W_c$. Puede estar en una pareja de $W_{c-2}$.
- La decimoctava nota, §1, pide a una genérica ser suelta también en $W_{c-2}$.
- Entonces esa letra puede no ser genérica. Lo es después de partir $C$.
- *Corrección.* Escribir: «Hay al menos una letra $z\le c-3$ fuera de $L$. Es genérica después de partir $C$.»

**H5 (menor). El cierre del §5 dice más que la nota.**

- *Lugar.* §5, «Qué queda en un primer prefijo malo de este tipo»; §5, «Dice», tercer punto.
- *Qué pasa.* La frase «Sin (b) quedan fallas en todo $c$, revividas o no» tiene dos lecturas.
- Primera lectura: el método no descarta fallas sin (b). Es correcta.
- Segunda lectura: en todo $c$ hay fallas de las dos clases. La nota no la prueba.
- La Proposición J₃ da fallas revividas para todo $c\ge8$. Las fallas no revividas de la nota tienen $c\le9$.
- Además, son fallas de ventanas. Ninguna sale de un primer prefijo malo.
- El tercer punto de «Dice» es un dato con $c\le9$. El §5 no da su estado.
- *Corrección.* Escribir: «Sin (b), el método no descarta fallas. La Proposición J₃ da fallas revividas para todo $c\ge8$.»
- Agregar «(dato, $c\le9$)» al tercer punto de «Dice».

**H6 (menor). Redacción y términos.**

- *Lugar.* §1; §2.2, «Lectura»; §3.4; §4, intento 6; §2.1 y §3.3.
- *Genéricas en la Proposición J₃.* La «Lectura» dice: «La prueba no usa las genéricas». Es inexacto.
- La Afirmación 1 usa su lugar en $C$ y en $B^0$. La Afirmación 3 usa que pesan más que 4.
- Corrección: «De las genéricas, la prueba usa solo su lugar y que pesan más que 4».
- *«Conservan fallas».* El §3.4 no lo define. Lo reproduje así: la ventana nueva tiene al menos una lista falla.
- Con esa lectura salen todas las cifras. Corrección: escribir la definición.
- *Intento 6.* Las cifras 560 y 22 304 usan el orden de Gale completo.
- Con solo los umbrales 2 y 4 son 864 y 39 744. La Afirmación 3 usa solo esos umbrales.
- Corrección: escribir «con todos los umbrales».
- *«Corte» y «partir».* La nota usa las dos palabras para la misma operación: §2.1, §3.3 y §4.
- En Once puntos, §7, un corte es un prefijo de letras. En [Dominancia de un lado](DOMINANCIA_DE_UN_LADO.md), §4, es el largo de un prefijo.
- Corrección: usar «partir», como el Hecho 1 de Dos parejas en el medio.
- *«Ventana».* El §1 la cita en la decimoctava nota, §1. Esa sección define solo «ventana final».
- Corrección: definir la ventana como el par $W_{c-1}$, $W_c$.

## 3. Qué rehice a mano

**Marco.**

- El orden de Gale, (i) y (ii) coinciden con la decimoctava nota, §1.
- La Regla de la pareja sale de los tamaños. $B$ no tiene prefijo de $h$ letras.
- El Conteo en un umbral pide $|X|=|Y|$. La nota lo usa siempre con tamaños iguales.

**Hecho del corte.**

- $B'$ tiene todos los prefijos de $B$. La letra nueva de $W_{c-1}$ no cambia.
- Entonces cada prefijo de $C$ conserva su servidor. Quitar una terna conserva la compatibilidad.
- La Consecuencia vale. $C$ conserva una continuación. Si gana cadena, deja de ser falla.

**Proposición J₃.**

- *La ventana.* Revisé los nueve cruces entre ternas del medio y de la cima. Comparten a lo sumo un punto.
- Ninguna pareja de la cima tiene a $g$. Las ternas de una misma palabra solo comparten su punto mayor.
- Vale $L=\{0,\dots,4\}$ y $\mu=n$. Entonces (a) y (b) son falsas.
- (c) es falsa: la letra 0 está en el medio y en la cima. (d) es falsa por la misma letra.
- *Afirmación 1.* Revisé las cinco filas de la tabla. Con $s=3$ no hay letras de 4 a $s$. La fila vale igual.
- $B^0_k$ existe: es el prefijo anterior a $[3,n]$.
- *Afirmación 2.* En el primer caso, $2\le h\le k-1$ da $u_2(C_h)=1$. En el segundo, $2\le h-1\le k-1$ da lo mismo.
- Si $B_{h-1}$ no existe, $C_{h-1}$ no tiene servidor. La contradicción sigue.
- *Afirmación 3.* En el primer caso, $j=s-4$ va de 0 a $a$. En el segundo, $j=s-5$ va de $a$ a $m$.
- $E_s$ tiene exactamente dos parejas de $E$. Con $u_2\ge2$ son $[0,4]$ y $[1,n]$. Dan $u_4=2$.
- *La reducción.* $W_{c-2}$ no tiene parejas. Entonces la reducción es única. Los cuatro pasos sobre $C^\circ$ cierran.

**Lema K₃(b).**

- El Lema de reducción vale con todo orden de partida. Todo prefijo de $C$ es prefijo de la partida.
- Bajar los rótulos conserva el orden de peso. Entonces conserva (b), $L$ y la compatibilidad.
- La ventana reducida es final, con $c^\circ=|L|+2\le9$. Tres parejas en el medio piden $c^\circ\ge7$.
- La base mira listas. Una lista con continuación que no es falla tiene cadena.

**Consecuencia K₃.**

- La ventana de $M$ es compatible: sale de un sistema de ternas.
- «Por qué contamos fallas» da la falla. El Lema K₃(b) descarta toda reducción con continuación.

**Antecedentes citados.** Leí cada enunciado en su lugar.

- La Regla de la pareja está en la vigésima nota, §4. Es parte de la prueba de la Proposición J.
- Las condiciones (a) a (d) están en su §3. La excepción de tres pasos está en su §6.
- El Lema K de la vigésima nota usa el Lema P, punto 1. El §2.3 lo dice bien.
- La comparación del §3.4 coincide con «Otras ventanas», en el §4 de la vigésima nota.
- La cota $c-2\le2(i+j)$ está en la decimoctava nota, §5.1.
- La Proposición I de la decimonovena nota, §3, tiene una sola pareja en $W_{c-1}$.

*Alcance de la nota.* Es correcto, salvo H5. Dice el modelo. Dice que no descarta la cima en tres ternas. Dice que no usa la Hipótesis U.

## 4. Qué rehice por cómputo

Programa: [revision_medio_triple.cpp](revision_tres_ternas_tres_en_el_medio/revision_medio_triple.cpp). Registro: [registro.txt](revision_tres_ternas_tres_en_el_medio/registro.txt). Una sola orden da el registro: `./revision_medio_triple ABCDEFGHIJK 9 8`.

*Método.*

- Una búsqueda en profundidad sobre los bloques de $W_c$ decide si una $B$ tiene continuación.
- Una tabla guarda, para cada conjunto de letras, las $B$ que pueden servirlo.
- La máscara de una $C$ es la intersección de las de sus prefijos.
- Una función literal aplica la definición sin tablas: (i), (ii) y el orden de Gale umbral por umbral.
- El programa no copia ni llama al control del autor.

*Validación (parte A).*

- La tabla de Gale coincide con los umbrales en todo par de subconjuntos de $\{0,\dots,7\}$.
- Con $c=7$ comparé las 120 ventanas y 54 000 disposiciones de $W_5$, con y sin parejas.
- Con $c=8$ comparé las 9570 ventanas y 6 890 400 listas.
- Con $c=9$ comparé 308 ventanas, una de cada 400, y 1 552 320 listas.
- No hubo discrepancias.

*Cifras de la nota.* Coinciden todas.

| lugar | mi cómputo | parte |
|---|---|---|
| §3.1, $c$ de 7 a 9 | 120, 9, 316; 9570, 195, 7340; 122 850, 1909, 136 512 | B |
| §3.1, $c$ de 10 a 14 | las cinco filas: finales, (b) y (c) | C |
| §3.1, listas cerradas | 6620 y 2 567 468; muertas 6304 y 2 560 128 | B |
| §3.1, forma con $c=7$ | 6 ventanas con las 36 listas; otras 3 con 36, 36 y 28 | B |
| §3.2 | todas las celdas; $n$ y $g$ con $c=7$ | B |
| §3.3 | las tres filas; ningún corte deja una falla muerta; el ejemplo | B |
| §3.4 | $c=7$: 0 con $h\le3$, 9 con $h=4,5$; $c=8$: 11, 33, 62, 73, 150, 183, 131 | E |
| §3.5 | 720, 18 y 15; 376 de 1086; 210 de 344; 3150 sin fallas | F |
| §3.6 | las seis filas; 17 ventanas; 130 excepciones; 414 disposiciones | H |
| §2.2, controles | 2 a 1200 continuaciones; 2 a 5040 con la forma; 240 a 4 838 400 pares | D |
| §2.3, base | 0, 450 y 6660 ventanas con (b), sin fallas | B, C |
| §4 | intentos 2, 4, 5 y 6, con sus ejemplos | B, G |

*Controles propios.*

- *Hecho del corte, literal.* Tomé cada falla, continuación, pareja del medio y orden. Son 2400 casos con $c=7$ y 84 372 con $c=8$.
- En todos vale $C\to B'$.
- *Proposición J₃.* Con $c$ de 8 a 11, la definición literal confirma la falla. Con 12 y 13, la confirma la búsqueda.
- La definición literal da $C^\circ=2\,0\,3\,4\,1$ muerta.
- *Excepciones de tres pasos.* La definición literal confirma las 130.
- *Ejemplos.* La definición literal confirma los ejemplos del §3.3 y de los intentos 2 y 4.

## 5. Datos del revisor que la nota no usa

Son de mi programa. Nadie los repitió.

- *(b) con $c=10$ (parte I).* Las 36 450 ventanas finales con (b) no tienen listas falla.
- Un control literal miró 114 listas de 19 ventanas, sin discrepancias.
- Si el control del autor lo confirma, el Lema K₃(b) vale con $|L|\le8$.
- Con $c=10$ vale siempre $|L|\le8$. Entonces la Consecuencia K₃ cubriría todo caso con $c=10$ y (b).
- *Revividas con parejas en $W_{c-2}$ (parte J).* Con $c=7$ no hay. Las 60 fallas con una pareja en $W_5$ no son revividas.
- Con $c=8$ hay revividas también en ventanas finales. Son 918 de 4518 fallas con una pareja en $W_6$.
- Con dos parejas en $W_6$ son 34 de 434.
- En ventanas no finales salen 210 de 344, como en el §3.5.
- *Con (b), toda disposición.* Con $c=8$ y $c=9$, ninguna disposición con parejas en $W_{c-2}$ es falla.
- Vale en ventanas finales y no finales. Cubre el hueco «No recorrimos disposiciones con parejas» del §3.5.
- *Compatibilidad (parte K).* Con (b), las ventanas finales no compatibles tampoco tienen fallas.
- Son 225 con $c=8$ y 2790 con $c=9$. Con $c=7$ no hay ventanas con (b).
- Entonces la base del Lema K₃(b) no necesita la compatibilidad.

## 6. Comparación con el registro del autor

- Abrí `medio_triple.log` al terminar mi cómputo y mi juicio.
- Toda cifra de la nota está en el registro. El desglose $10\,290=9570+720$ del §3.6 junta dos partes suyas.
- Mis cifras coinciden con el registro en todo lo que rehíce.
- Eso cubre las nueve partes, salvo las cifras por ventana de la parte 6.
- La parte 7 muestra la falla de la Proposición J₃ como primera falla revivida. Coincide con el §3.5.
- Los tiempos del §7 coinciden con el registro: 509,58 s, 0,43 s, 258,20 s y 421,8 s.
- Comparé por programa, sin leerlas, las líneas 25 a 226 de `control_medio_doble.cpp`.
- Aparecen sin cambios en el control nuevo, en las líneas 26 a 227.
- Del control vi con grep solo comentarios, el reparto en hilos y parte de `main`.
- El bloque copiado trae un reparto en 4 hilos que el control no llama. Usa uno de 2 hilos, como dice el §7.
- No corrí el control del autor.

## 7. Qué no cubrí

- Las pruebas de los resultados citados: Lema de reducción, herencia, Lema P y Paridad. Leí sus enunciados y su estado.
- Las listas de Diez puntos por capas.
- La definición literal completa con $c=9$. Ahí miré una muestra.
- El modo `prueba` del control.
- Las cifras de fallas por ventana de la parte 6 del registro. La nota no las usa.
- Los antecedentes: los busqué con grep, por nombres, cifras y ejemplos. No leí enteras todas las notas.
- El autor y el revisor son modelos de la misma empresa. Sus errores pueden coincidir.

*Búsquedas.* Usé `grep -rn --include='*.md'` en el repositorio. Estos fueron los patrones:

- los seis nombres de la nota, `'Conteo en un umbral'` y `'Separación de una palabra'`;
- `'Partir una pareja de'`, `'Hecho 1'`, `'continuación viva'` y `'\*Corte\*'`;
- `'Proposición I'`, `'2(i+j)'`, `'C10'` y `'cuatro ternas'`.

*Homónimos.* Los seis nombres no aparecen en otras notas. Los símbolos $J_3$ y $K_3$ sí aparecen, para otros objetos. Es lo que dice el aviso.

## 8. Procesador

- Apple M4, con 4 núcleos de rendimiento y 6 de eficiencia.
- Usé un solo proceso a la vez, sin hilos.
- El registro final usó 20,9 s de procesador.
- Con las pruebas previas y las compilaciones, el total fue de unos 3 minutos.
- No quedó ningún proceso abierto.

## 9. Segunda vuelta

*24 de diciembre de 2026. Claude Opus 5.5 (Anthropic), el mismo revisor independiente, a pedido de Alan Daitch. Ningún humano revisó este texto.*

El autor aplicó los hallazgos. Cambió la nota y el control, con una parte 10 nueva. Rehízo el registro entero. En esta vuelta leí la nota y el registro nuevos. Del control leí la parte 10 y la búsqueda de un paso.

### 9.1. Veredicto

- Los seis hallazgos quedaron bien aplicados.
- La reducción a mano cubre la cota nueva, $|L|\le8$.
- La base cubre todo $c^\circ$ de 7 a 10.
- Mi programa reproduce las cifras de la parte 10.
- Toda cifra nueva de la nota está en el registro o lleva su cita.
- Hay dos hallazgos nuevos, los dos menores. Son una cita confusa y frases viejas.
- No hallé errores graves ni medios.

### 9.2. Los seis hallazgos

| hallazgo | dónde quedó | juicio |
|---|---|---|
| H1 | Resumen, §1, §2.1 y §6 | bien: el hecho queda sin nombre y con sus antecedentes |
| H2 | §2.2, §3.3 y §3.6 | bien: cada sección cita sus antecedentes y dice qué es nuevo |
| H3 | §1 y §6 | bien: la Paridad tiene dos partes, cada una con su estado |
| H4 | §2.3, «Alcance» | bien: pide $c\ge11$, como exige $\lvert L\rvert\le8$ |
| H5 | §5 | bien: el cierre nuevo y «(dato, $c\le9$)» |
| H6 | §1, §2.1, §2.2, §3.3, §3.4 y §4 | bien: «corte» queda solo en la tabla del §8 |

- Los antecedentes nuevos son los de H1 y H2. La nota les atribuye lo que dicen.
- La revisión de Dos parejas en el medio, §6.3, revisa a mano el Hecho 1.
- También revisa el límite (f).

### 9.3. El Lema K₃(b) con $|L|\le8$

- La prueba a mano no cambia. Con $|L|\le8$, la ventana reducida tiene $c^\circ\le10$.
- Tres parejas en el medio piden $c^\circ\ge7$. Entonces la base es $c^\circ$ de 7 a 10.
- La parte 7 cubre $c^\circ$ de 7 a 9. La parte 10 cubre $c^\circ=10$.
- Una falla pide una continuación $B$ sin continuación en $W_c$.
- Entonces, si toda $B$ sigue, la ventana no tiene fallas. Ese paso es correcto.
- Si alguna $B$ no sigue, decide el motor de la vigésima nota, §9.
- Leí la búsqueda de un paso. Recorre los prefijos de $E$ con memoria.
- Aplica los dos modos de servir. Me parece correcta.
- *Mi cómputo (parte L).* Rehíce las cifras de la parte 10 con mi programa.
- Son 36 450 ventanas y 26 244 000 disposiciones $B$.
- De ellas, 33 416 no tienen continuación. Están en 3703 ventanas.
- Mi parte I ya daba cero listas falla en las 36 450 ventanas.
- En las tres ventanas del registro, 24, 4 y 4 disposiciones no siguen.
- Ninguna de sus listas es falla.
- Mi definición literal y mi búsqueda coinciden en esas tres ventanas.
- *Consecuencia K₃.* Con $c=10$ vale $L\subseteq\{0,\dots,7\}$. Entonces vale $|L|\le8$.
- Entonces la Consecuencia cubre todo caso con $c=10$ y (b).
- Con $c\ge11$ y $|L|\le8$, queda una letra $z\le c-3$ fuera de $L$.
- El «Alcance» del §2.3 lo dice bien.

### 9.4. Cifras nuevas y registro

- Las cifras nuevas del §2.3 están en la parte 10.
- Son 36 450, 26 244 000, 33 416, 3703, 262 800 y 40 320.
- Los tiempos del §7 coinciden con el registro.
- Son 657,07 s, 0,62 s, 332,63 s, 428,1 s y 143,2 s.
- La copia de `control_medio_doble.cpp` está en las líneas 28 a 229. Lo comprobé por programa.
- El modo `prueba` recorre una ventana de cada 100 en la parte 10. Lo dice el código.
- Busqué por programa cada número de la nota en el registro.
- Faltan solo la fecha, dos números de línea y cifras de otras notas.
- Esas cifras llevan su cita: 432, 3456 y 1674.
- Comparé por programa las partes 1 a 9 con mi registro y mi revisión.
- Faltan solo 16 cifras, de las partes 4 y 6. La nota no usa ninguna.
- Las 130 excepciones de tres pasos coinciden una a una con las mías.

### 9.5. Hallazgos nuevos

**H7 (menor). Una cita de parte confunde.**

- *Lugar.* §2.3, «La base con $c^\circ=10$», tercer punto.
- *Qué pasa.* Dice: «La búsqueda de un paso de la parte 7 mira todas las $B$».
- Sigue: «Son 26 244 000». Esa cifra está en la parte 10.
- La parte 7 da otras: 10 800 con $c=8$ y 1 177 200 con $c=9$.
- *Corrección.* Escribir: «La búsqueda de un paso, la misma de la parte 7, mira todas las $B$».

**H8 (menor). Dos frases quedan viejas con esta vuelta.**

- *Lugar.* §8, «Después de la revisión»; §2.3, «Dato de la revisión».
- *Qué pasa.* El §8 dice: «El revisor no vio la parte 10 ni el registro nuevo».
- Después de esta vuelta, eso ya no es cierto.
- El §2.3 cita solo el §5 de la revisión. Ese §5 da solo «sin fallas».
- Las cifras de las $B$ sin continuación están en el §9.3 de la revisión.
- *Corrección.* Resumir esta vuelta en el §8. En el §2.3, citar la revisión, §5 y §9.

### 9.6. Qué no cubrí y procesador

- No leí el motor del control. Mi parte I llega a la misma conclusión sin él.
- No corrí el control del autor.
- Esta vuelta usó unos 15 s de procesador, con un solo proceso.
- El registro suma una segunda corrida: `./revision_medio_triple L`.
- La fuente agrega la parte L. Las partes A a K no cambian.
- No quedó ningún proceso abierto.
